#!/usr/bin/env python3
"""Value a US company with EV / Owner Earnings (operating companies) or P/B-ROE (banks, insurers, brokers).

Usage:
    python3 tools/valuation.py industries/<industry>/<TICKER>/valuation.yaml           # print the report
    python3 tools/valuation.py industries/<industry>/<TICKER>/valuation.yaml --write   # also write valuation.md next to it

Buy price = intrinsic (fair) value x (1 - margin of safety). There is no return target: the owner dropped the old
20%-a-year test on 2026-12-29. An old `target_return` line in a valuation.yaml is ignored.

Method: methodology/03_valuation.md. Quality tests (ROE on beginning equity, retained earnings test):
methodology/08_buffett_letter_lessons.md.

Units: money in USD millions, price in USD per share, shares in millions (diluted).
"""
from __future__ import annotations

import argparse
import datetime as dt
import pathlib
import sys

import yaml

# Margin of safety by business risk. The person prefers 30% and adjusts by risk.
# [Guess] low 25% / medium 30% / high 40%; floor 25% (warning below it). Confirm with the person.
MOS_BY_RISK = {"low": 0.25, "medium": 0.30, "high": 0.40}
MOS_FLOOR = 0.25
RETAINED_HURDLE = 0.20        # each $1 retained must add at least $0.20 of yearly earnings
ROE_HURDLE = 0.15             # [Guess] warning level for average ROE on beginning equity


# ------------------------------------------------------------------ helpers
def g(d: dict | None, key: str, default=None):
    """Read a value, treating None / '' as missing."""
    if not d:
        return default
    v = d.get(key)
    return default if v is None or v == "" else v


def num(x: float | None, dp: int = 0) -> str:
    return "—" if x is None else f"{x:,.{dp}f}"


def usd(x: float | None, dp: int = 2) -> str:
    return "—" if x is None else f"${x:,.{dp}f}"


def pct(x: float | None, dp: int = 1) -> str:
    return "—" if x is None else f"{x * 100:.{dp}f}%"


def gap(price: float, target: float) -> str:
    if target <= 0:
        return "target ≤ 0"
    d = price / target - 1
    return f"price is {pct(abs(d))} {'above' if d > 0 else 'below'} the buy price"


def solve_decreasing(f, target: float, lo: float = -0.95, hi: float = 5.0) -> float | None:
    """Find x with f(x) = target where f decreases in x (bisection)."""
    if target <= 0 or f(lo) < target or f(hi) > target:
        return None
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(mid) > target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


# ------------------------------------------------- quality: ROE & retained
def quality(rows: list[dict], years: int = 5) -> dict:
    """ROE on beginning-of-year equity, payout, and the retained earnings test.

    ROE_t = net_income_t / equity_end_{t-1}   (Buffett: use equity at the start of the year)
    Retained_t = net_income_t - dividends_t - buybacks_net_t
    Retained earnings test over the window first..last:
        (net_income_last - net_income_first) / sum(Retained_t for t in first..last-1) >= 20%
    """
    rows = sorted(rows, key=lambda r: int(r["year"]))
    roe = []
    for prev, cur in zip(rows, rows[1:]):
        eq0 = g(prev, "equity_end")
        ni = g(cur, "net_income")
        if eq0 and ni is not None and eq0 > 0:
            roe.append({"year": cur["year"], "roe": ni / eq0, "equity_begin": eq0})
    recent = roe[-years:]
    roe_avg = sum(x["roe"] for x in recent) / len(recent) if recent else None

    payouts = []
    for r in rows[-years:]:
        ni = g(r, "net_income")
        if ni and ni > 0:
            payouts.append((g(r, "dividends", 0.0) + g(r, "buybacks_net", 0.0)) / ni)
    payout = sum(payouts) / len(payouts) if payouts else None

    ret_test = None
    window = rows[-(years + 1):] if len(rows) > years else rows
    if len(window) >= 3 and all(g(r, "net_income") is not None for r in window):
        retained = sum(g(r, "net_income") - g(r, "dividends", 0.0) - g(r, "buybacks_net", 0.0) for r in window[:-1])
        gain = g(window[-1], "net_income") - g(window[0], "net_income")
        earned = sum(g(r, "net_income") for r in window[:-1])
        # Below ~10% of earnings kept, the ratio is noise: the company paid out nearly everything.
        start_ni = g(window[0], "net_income")
        meaningful = retained > 0 and earned > 0 and retained / earned >= 0.10 and start_ni > 0
        ret_test = {
            "from": window[0]["year"], "to": window[-1]["year"],
            "retained": retained, "gain": gain, "kept_share": retained / earned if earned > 0 else None,
            "start_loss": start_ni <= 0,
            "return": gain / retained if meaningful else None,
        }
    return {"roe_rows": roe, "roe_avg": roe_avg, "roe_years": len(recent), "payout": payout, "retained_test": ret_test}


def quality_md(q: dict, warnings: list[str]) -> list[str]:
    L = ["## Quality: ROE on beginning equity and retained earnings\n"]
    if q["roe_rows"]:
        L.append("| Year | Equity at start | ROE (start-of-year equity) |\n|---|---|---|")
        for x in q["roe_rows"]:
            L.append(f"| {x['year']} | {num(x['equity_begin'])} | {pct(x['roe'])} |")
        L.append(f"\nAverage ROE, last {q['roe_years']} years: **{pct(q['roe_avg'])}** "
                 f"(warning below {pct(ROE_HURDLE, 0)}).")
        if q["payout"] is not None and q["payout"] > 0.9 and q["roe_avg"] is not None and q["roe_avg"] > 0.5:
            L.append("\n> ROE is inflated: the company returns almost all earnings (buybacks shrink equity). "
                     "Judge quality on return on invested or tangible capital instead, and write it in research.md.")
            warnings.append("ROE inflated by buybacks; use ROIC or return on tangible capital to judge quality.")
        if q["roe_avg"] is not None and q["roe_avg"] < ROE_HURDLE:
            warnings.append(f"Average ROE {pct(q['roe_avg'])} is below {pct(ROE_HURDLE, 0)}.")
    else:
        L.append("_No ROE: fill `equity_end` for at least two years in `history`._")
    if q["payout"] is not None:
        L.append(f"\nAverage payout (dividends + net buybacks) / net income: {pct(q['payout'], 0)}.")
    t = q["retained_test"]
    if t:
        L.append(f"\nRetained earnings test {t['from']}–{t['to']}: retained {num(t['retained'])}, "
                 f"net income grew {num(t['gain'])} → ")
        if t["return"] is None and t.get("start_loss"):
            L[-1] += "**n/a**: the window starts in a loss year, so the gain in earnings is not a fair measure."
        elif t["return"] is None and t["retained"] <= 0:
            L[-1] += ("**n/a**: the company paid out more than it earned (buybacks/dividends funded partly from cash or debt), "
                      "so nothing was retained to test.")
        elif t["return"] is None:
            L[-1] += (f"**n/a**: the company kept only {pct(t['kept_share'], 0)} of what it earned "
                      "(below 10%), so there is too little retained money to test. Paying it out is fine.")
        else:
            ok = t["return"] >= RETAINED_HURDLE
            L[-1] += (f"**{pct(t['return'])} per $1 retained** "
                      f"({'passes' if ok else 'fails'} the {pct(RETAINED_HURDLE, 0)} hurdle).")
            if not ok:
                warnings.append(f"Retained earnings earned {pct(t['return'])} per $1, below the {pct(RETAINED_HURDLE, 0)} hurdle.")
    L.append("")
    return L


# ----------------------------------------------- operating: owner earnings
def owner_earnings_row(row: dict, a: dict) -> dict:
    ni = g(row, "net_income", 0.0)
    da = g(row, "d_and_a", 0.0)
    capex = g(row, "capex", 0.0)
    mcapex = g(row, "maintenance_capex")
    if mcapex is None:
        mcapex = da * g(a, "maintenance_capex_factor", 1.0)
    wc = g(row, "maintenance_wc_increase", 0.0)
    sbc = g(row, "sbc", 0.0)
    other = g(row, "other_adjustments", 0.0)
    interest_at = 0.0
    if g(a, "add_back_interest", False):
        interest_at = g(row, "interest_expense", 0.0) * (1 - g(a, "tax_rate", 0.21))
    # SBC is NOT subtracted here: GAAP net income already includes it as an expense (it is shown for information only).
    oe = ni + da - mcapex - wc + other + interest_at
    return {
        "year": row.get("year"), "revenue": g(row, "revenue"), "ni": ni, "da": da, "capex": capex,
        "mcapex": mcapex, "wc": wc, "sbc": sbc, "other": other + interest_at, "oe": oe,
        "fcf": ni + da - capex - wc,
    }


def ev_breakdown(data: dict) -> dict:
    bs = data.get("balance_sheet") or {}
    m = data["market"]
    shares = float(m["diluted_shares_m"])
    price = float(m["price"])
    mcap = price * shares
    debt = g(bs, "short_term_debt", 0.0) + g(bs, "long_term_debt", 0.0) + g(bs, "lease_liabilities", 0.0)
    cash = g(bs, "cash", 0.0) + g(bs, "short_term_investments", 0.0)
    excess = max(0.0, cash - g(bs, "operating_cash_needed", 0.0))
    mi = g(bs, "minority_interest", 0.0)
    nonop = g(bs, "non_operating_assets", 0.0)
    claims = debt - excess + mi - nonop          # EV - market cap
    return {"price": price, "shares": shares, "mcap": mcap, "debt": debt, "excess_cash": excess,
            "mi": mi, "nonop": nonop, "claims": claims, "ev": mcap + claims}


def intrinsic_ev(oe0: float, g1: float, g2: float, gt: float, r: float) -> float:
    if r <= gt:
        raise ValueError("discount_rate must be above terminal_growth")
    pv, oe = 0.0, oe0
    for t in range(1, 11):
        oe *= 1 + (g1 if t <= 5 else g2)
        pv += oe / (1 + r) ** t
    return pv + oe * (1 + gt) / (r - gt) / (1 + r) ** 10


def ev_for_return(oe0: float, g1: float, payout: float, n: int, exit_mult: float, h: float) -> float:
    """EV today that earns h a year: receive OE x payout yearly, sell at OE_n x exit multiple. Used only to work out
    the expected return at today's price, which is shown for information and does not set the buy price."""
    pv, oe = 0.0, oe0
    for t in range(1, n + 1):
        oe *= 1 + g1
        pv += oe * payout / (1 + h) ** t
    return pv + oe * exit_mult / (1 + h) ** n


def distribution_ratio(a: dict, g1: float, warnings: list[str]) -> float:
    roic = g(a, "reinvestment_roic")
    if roic:
        return max(0.0, min(1.0, 1 - g1 / roic))
    p = g(a, "payout_ratio")
    if p is None:
        warnings.append("No reinvestment_roic or payout_ratio: using a 50% payout for the expected return.")
        return 0.5
    return float(p)


def fair_value(block: dict, computed: float, warnings: list[str]) -> float:
    """The tool's own figure, unless a full study gave a more careful fair value (`intrinsic_value_override`)."""
    fixed = g(block, "intrinsic_value_override")
    if fixed is None:
        return computed
    warnings.append(f"Fair value set by hand to {usd(float(fixed))} from the full study (this tool's own figure is {usd(computed)}). "
                    "The sensitivity table below uses the tool's own method.")
    return float(fixed)


def vs_value(price: float, iv: float) -> str:
    if iv <= 0:
        return "fair value ≤ 0"
    d = price / iv - 1
    return f"{pct(abs(d))} {'above' if d > 0 else 'below'} fair value"


def margin_of_safety(data: dict, block: dict, warnings: list[str]) -> float:
    mos = g(block, "margin_of_safety")
    if mos is None:
        mos = MOS_BY_RISK.get(data.get("risk", "medium"), 0.30)
    mos = float(mos)
    if mos < MOS_FLOOR:
        warnings.append(f"Margin of safety {pct(mos)} is below the {pct(MOS_FLOOR, 0)} floor.")
    return mos


def value_operating(data: dict) -> tuple[dict, str]:
    a = data.get("assumptions") or {}
    warnings: list[str] = []
    hist = data.get("history") or []
    rows = sorted((owner_earnings_row(r, a) for r in hist), key=lambda r: int(r["year"]))
    q = quality(hist)

    override = g(a, "normalized_owner_earnings")
    n_norm = int(g(a, "normalize_years", 3))
    if override is not None:
        oe0, how = float(override), "manual override"
    elif rows:
        take = rows[-n_norm:]
        oe0 = sum(r["oe"] for r in take) / len(take)
        how = f"average of {len(take)} years ({take[0]['year']}–{take[-1]['year']})"
    else:
        raise ValueError("Need history or assumptions.normalized_owner_earnings")
    if oe0 <= 0:
        warnings.append("Normalized owner earnings ≤ 0: EV/OE valuation does not work.")

    ev = ev_breakdown(data)
    g1 = float(g(a, "growth_1_5", 0.0))
    gt = float(g(a, "terminal_growth", 0.03))
    g2 = float(g(a, "growth_6_10", (g1 + gt) / 2))
    r = float(g(a, "discount_rate", 0.10))
    n = int(g(a, "holding_years", 5))
    exit_mult = float(g(a, "exit_ev_oe", 15))
    mos = margin_of_safety(data, a, warnings)
    payout = distribution_ratio(a, g1, warnings)

    def per_share(ev_val: float) -> float:
        return (ev_val - ev["claims"]) / ev["shares"]

    iv = fair_value(a, per_share(intrinsic_ev(oe0, g1, g2, gt, r)), warnings)
    p_mos = iv * (1 - mos)
    buy = buy_rule = p_mos
    fixed = g(a, "buy_price_override")
    if fixed is not None:
        fixed = float(fixed)
        if fixed > buy_rule:
            warnings.append(f"Manual buy price {usd(fixed)} is above the rule-based price {usd(buy_rule)}.")
        buy = fixed
    irr = solve_decreasing(lambda x: ev_for_return(oe0, g1, payout, n, exit_mult, x), ev["ev"])
    irr_fixed = g(a, "expected_return_override")  # e.g. cash-rich companies: the tool counts excess cash as received on day one
    if irr_fixed is not None:
        warnings.append(f"Expected return set by hand to {pct(float(irr_fixed))} (the tool's own figure would be {pct(irr)}).")
        irr = float(irr_fixed)

    res = {
        "ticker": data.get("ticker"), "type": "operating", "price": ev["price"], "intrinsic_value": iv,
        "buy_price": buy, "price_after_mos": p_mos,
        "expected_return_at_price": irr, "ev_oe": ev["ev"] / oe0 if oe0 > 0 else None, "owner_earnings": oe0,
        "margin_of_safety": mos, "roe_avg": q["roe_avg"], "payout": q["payout"],
        "retained_earnings_return": (q["retained_test"] or {}).get("return"),
    }

    L = [f"# {data.get('ticker')} — Valuation (EV / Owner Earnings)\n",
         f"Generated by `tools/valuation.py` on {dt.date.today().isoformat()} from `valuation.yaml` "
         f"(data as of {data.get('updated')}, source: {data.get('source', '—')}). Money in USD millions.\n"]
    body = quality_md(q, warnings)
    body.append("## Owner earnings by year\n")
    body.append("| Year | Revenue | Net income | D&A | Capex | Maint. capex | ΔWC | SBC (already in net income) | Other adj. | **Owner earnings** | FCF (actual capex) |")
    body.append("|---|---|---|---|---|---|---|---|---|---|---|")
    for x in rows:
        body.append(f"| {x['year']} | {num(x['revenue'])} | {num(x['ni'])} | {num(x['da'])} | {num(x['capex'])} | "
                    f"{num(x['mcapex'])} | {num(x['wc'])} | {num(x['sbc'])} | {num(x['other'])} | **{num(x['oe'])}** | {num(x['fcf'])} |")
    body.append(f"\nNormalized owner earnings: **{num(oe0, 1)}** ({how}).\n")
    body.append("## Enterprise value now\n")
    body.append("| Item | Value |\n|---|---|")
    body.append(f"| Price ({data['market'].get('price_date', '')}) | {usd(ev['price'])} |")
    body.append(f"| Diluted shares (m) | {num(ev['shares'], 1)} |")
    body.append(f"| Market cap | {num(ev['mcap'])} |")
    body.append(f"| + Debt and leases | {num(ev['debt'])} |")
    body.append(f"| − Excess cash | {num(ev['excess_cash'])} |")
    body.append(f"| + Minority interest | {num(ev['mi'])} |")
    body.append(f"| − Non-operating assets | {num(ev['nonop'])} |")
    body.append(f"| **EV** | **{num(ev['ev'])}** |")
    if oe0 > 0:
        body.append(f"| **EV/OE** | **{ev['ev'] / oe0:.1f}x** (OE yield {pct(oe0 / ev['ev'])}) |")
    body.append("\n## Assumptions\n")
    body.append(f"- Owner earnings growth: years 1–5 {pct(g1)}, years 6–10 {pct(g2)}, terminal {pct(gt)}")
    body.append(f"- Discount rate for intrinsic value: {pct(r)}")
    body.append(f"- Hold {n} years, exit EV/OE {exit_mult:.1f}x, share of OE paid out or kept as cash {pct(payout, 0)}")
    body.append(f"- Margin of safety {pct(mos, 0)} (risk: {data.get('risk')})\n")
    body.append("## Result\n")
    body.append("| Item | Value |\n|---|---|")
    body.append(f"| Intrinsic (fair) value per share | {usd(iv)} |")
    body.append(f"| Margin of safety | {pct(mos, 0)} |")
    if fixed is not None:
        body.append(f"| Rule-based buy price | {usd(buy_rule)} |")
        body.append(f"| **Buy price (manual)** | **{usd(buy)}** |")
    else:
        body.append(f"| **Buy price** (fair value less the margin) | **{usd(buy)}** |")
    body.append(f"| Price now | {usd(ev['price'])}: {gap(ev['price'], buy)}; {vs_value(ev['price'], iv)} |")
    body.append(f"| Expected return at today's price (information only) | {pct(irr)} |\n")
    body.append("## Sensitivity: fair value per share before the margin of safety\n")
    gs = [g1 + d for d in (-0.04, -0.02, 0.0, 0.02, 0.04)]
    rs = [x for x in (r - 0.02, r - 0.01, r, r + 0.01, r + 0.02) if x > gt + 0.02]
    body.append("| Growth yrs 1–5 \\ discount rate | " + " | ".join(pct(x) for x in rs) + " |")
    body.append("|---|" + "---|" * len(rs))
    for gg in gs:
        body.append(f"| {pct(gg)} | " + " | ".join(usd(per_share(intrinsic_ev(oe0, gg, g2, gt, x))) for x in rs) + " |")
    body.append("")
    if warnings:
        L += ["> **Warnings:**"] + [f"> - {w}" for w in warnings] + [""]
    return res, "\n".join(L + body)


# ------------------------------------------------- financials: P/B - ROE
def value_financial(data: dict) -> tuple[dict, str]:
    f = data.get("financial") or {}
    warnings: list[str] = []
    q = quality(data.get("history") or [])
    price = float(data["market"]["price"])
    bvps = float(f["bvps"])
    roe = float(f["sustainable_roe"])
    keep = float(g(f, "retention", 0.6))
    r = float(g(f, "discount_rate", 0.10))
    gt = float(g(f, "terminal_growth", 0.03))
    n = int(g(f, "holding_years", 5))
    exit_pb = float(g(f, "exit_pb", 1.2))
    mos = margin_of_safety(data, f, warnings)
    if r <= gt:
        raise ValueError("discount_rate must be above terminal_growth")

    gordon_pb = (roe - gt) / (r - gt)
    # Optional two-stage earnings model for financials that still grow fast (e.g. American Express):
    # normalised EPS grows at growth_1_5 for 5 years, growth_6_10 for 5 more, then terminal_growth.
    # Each year the company keeps only what growth needs (g / sustainable ROE) and pays out the rest.
    eps0 = g(f, "eps_normalized")
    g1 = g(f, "growth_1_5")
    two_stage = eps0 is not None and g1 is not None
    if two_stage:
        eps0, g1 = float(eps0), float(g1)
        g2 = float(g(f, "growth_6_10", (g1 + gt) / 2))
        if max(g1, g2, gt) >= roe:
            raise ValueError("growth must be below sustainable_roe")

    def model_value(roe_: float, r_: float, eps_: float | None) -> float | None:
        if not two_stage:
            return bvps * (roe_ - gt) / (r_ - gt)
        if max(g1, g2, gt) >= roe_:
            return None
        v, e = 0.0, eps_
        for t in range(1, 11):
            gr = g1 if t <= 5 else g2
            e *= 1 + gr
            v += e * (1 - gr / roe_) / (1 + r_) ** t
        return v + e * (1 + gt) * (1 - gt / roe_) / (r_ - gt) / (1 + r_) ** 10

    iv = model_value(roe, r, eps0)
    fair_pb = iv / bvps
    iv = fair_value(f, iv, warnings)
    p_mos = iv * (1 - mos)

    def price_for(x: float, roe_=roe, pb_=exit_pb) -> float:
        pv, bv = 0.0, bvps
        for t in range(1, n + 1):
            pv += bv * roe_ * (1 - keep) / (1 + x) ** t
            bv *= 1 + roe_ * keep
        return pv + bv * pb_ / (1 + x) ** n

    buy = p_mos
    irr = solve_decreasing(price_for, price)
    res = {
        "ticker": data.get("ticker"), "type": "financial", "price": price, "intrinsic_value": iv, "buy_price": buy,
        "price_after_mos": p_mos, "expected_return_at_price": irr,
        "pb": price / bvps, "bvps": bvps, "margin_of_safety": mos, "roe_avg": q["roe_avg"], "payout": q["payout"],
        "retained_earnings_return": (q["retained_test"] or {}).get("return"),
    }
    L = [f"# {data.get('ticker')} — Valuation (P/B – ROE)\n",
         f"Generated by `tools/valuation.py` on {dt.date.today().isoformat()} "
         f"(data as of {data.get('updated')}, source: {data.get('source', '—')}).\n"]
    body = quality_md(q, warnings)
    body.append("## Result\n")
    body.append("| Item | Value |\n|---|---|")
    body.append(f"| Price | {usd(price)} |")
    body.append(f"| Book value per share | {usd(bvps)} → P/B {price / bvps:.2f}x |")
    body.append(f"| Sustainable ROE / retention | {pct(roe)} / {pct(keep, 0)} → book value growth {pct(roe * keep)} |")
    body.append(f"| Discount rate / terminal growth | {pct(r)} / {pct(gt)} |")
    if two_stage:
        body.append(f"| Normalised EPS / growth yrs 1–5 / yrs 6–10 | {usd(eps0)} / {pct(g1)} / {pct(g2)} "
                    f"(payout each year = 1 − growth ÷ ROE) |")
        body.append(f"| Fair P/B (two-stage earnings model) | {fair_pb:.2f}x |")
        body.append(f"| Cross-check: one-stage P/B = (ROE − g) / (r − g) | {gordon_pb:.2f}x → {usd(bvps * gordon_pb)} |")
    else:
        body.append(f"| Fair P/B | {fair_pb:.2f}x |")
    body.append(f"| Intrinsic (fair) value per share | {usd(iv)} |")
    body.append(f"| Margin of safety | {pct(mos, 0)} |")
    body.append(f"| **Buy price** (fair value less the margin) | **{usd(buy)}** ({gap(price, buy)}; {vs_value(price, iv)}) |")
    body.append(f"| Expected return at today's price (information only; hold {n} years, exit P/B {exit_pb:.2f}x) | {pct(irr)} |\n")
    body.append("## Sensitivity: fair value per share before the margin of safety\n")
    roes = [roe + d for d in (-0.04, -0.02, 0.0, 0.02, 0.04)]
    rs = [x for x in (r - 0.02, r - 0.01, r, r + 0.01, r + 0.02) if x > gt + 0.02]
    body.append("| ROE \\ discount rate | " + " | ".join(pct(x) for x in rs) + " |")
    body.append("|---|" + "---|" * len(rs))
    for rr in roes:
        cells = [model_value(rr, x, eps0 * rr / roe if two_stage else None) for x in rs]
        body.append(f"| {pct(rr)} | " + " | ".join(usd(c) for c in cells) + " |")
    body.append("")
    if warnings:
        L += ["> **Warnings:**"] + [f"> - {w}" for w in warnings] + [""]
    return res, "\n".join(L + body)


# ------------------------------------------------------------------ main
def load(path: pathlib.Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def quality_only(data: dict) -> tuple[dict, str]:
    """For a company held or tracked without a buy price (skip_valuation: "<reason>")."""
    q = quality(data.get("history") or [])
    warnings: list[str] = []
    body = quality_md(q, warnings)
    res = {"ticker": data.get("ticker"), "type": "not_valued", "price": float((data.get("market") or {}).get("price") or 0),
           "roe_avg": q["roe_avg"], "payout": q["payout"],
           "retained_earnings_return": (q["retained_test"] or {}).get("return"), "not_valued": data["skip_valuation"]}
    L = [f"# {data.get('ticker')} — Not valued\n", f"Reason: {data['skip_valuation']}\n"]
    if warnings:
        L += ["> **Warnings:**"] + [f"> - {w}" for w in warnings] + [""]
    return res, "\n".join(L + body)


def value(path: pathlib.Path) -> tuple[dict, str]:
    data = load(path)
    if data.get("skip_valuation"):
        return quality_only(data)
    return value_financial(data) if data.get("type") == "financial" else value_operating(data)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("yaml", type=pathlib.Path, help="path to valuation.yaml")
    ap.add_argument("--write", action="store_true", help="write valuation.md next to the yaml file")
    a = ap.parse_args()
    try:
        _, md = value(a.yaml)
    except (KeyError, ValueError, TypeError) as e:
        print(f"Data error in {a.yaml}: {e}", file=sys.stderr)
        return 1
    print(md)
    if a.write:
        out = a.yaml.with_name("valuation.md")
        out.write_text(md, encoding="utf-8")
        print(f"\n→ wrote {out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())

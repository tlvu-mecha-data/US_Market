"""Buffett/Munger quality metrics from yearly financials (see sec_client.get_annual_financials).

Rules from the project brief:
- ROE matters more than EPS. ROE uses equity at the BEGINNING of the year:
      ROE_t = net_income_t / equity_(t-1)
- Retained earnings must earn at least 20 cents a year per $1 retained:
      retained = net income - dividends - (buybacks - stock issued), summed over the window
      return on retained = (avg net income, last 3 yrs - avg net income, first 3 yrs) / retained
  using 3-year averages at both ends so one odd year doesn't decide the answer.
  If a company paid out nearly everything (retained < 10% of earnings), the test is "n/a":
  it kept no capital to judge, which is fine.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

ROE_MIN_MEDIAN = 0.15    # median ROE over the window
ROE_FLOOR = 0.10         # no more than one year below this
RETAINED_MIN = 0.20      # 20 cents per $1 retained, per year
MAX_NET_DEBT_YEARS = 4.0  # net debt / average net income (non-financials)
MAX_DILUTION = 0.02      # diluted share growth per year
MIN_FCF_CONVERSION = 0.70  # free cash flow / net income, 5 yrs (non-financials)
MIN_YEARS = 7


def adjust_splits(df: pd.DataFrame) -> pd.DataFrame:
    """Old filings show pre-split share counts. Scale earlier years when the count jumps by a
    near-whole ratio (2-for-1, 3-for-1, 4-for-1 ...) or a reverse split."""
    df = df.copy()
    sh = df["diluted_shares"]
    for i in range(1, len(df)):
        a, b = sh.iloc[i - 1], sh.iloc[i]
        if not (a and b) or np.isnan(a) or np.isnan(b):
            continue
        r = b / a
        for ratio in (r, 1 / r):
            if 1.45 <= ratio <= 40 and abs(ratio - round(ratio * 2) / 2) < 0.12 * ratio:
                f = b / a
                idx = df.index[:i]
                df.loc[idx, "diluted_shares"] *= f
                for c in ("eps_diluted", "dps"):
                    df.loc[idx, c] /= f
                sh = df["diluted_shares"]
                break
    return df


def _cagr(first, last, years):
    try:
        if years <= 0 or not first > 0 or not last > 0:
            return np.nan
        return (last / first) ** (1 / years) - 1
    except (TypeError, ZeroDivisionError):
        return np.nan


def compute(df: pd.DataFrame, kind: str = "normal", window: int = 10) -> dict:
    """Return one dict of metrics and flags for a company. `kind` = normal | bank | insurer | reit."""
    out: dict = {"years": 0}
    if df is None or df.empty:
        out["data_problem"] = "no annual data in SEC filings"
        return out
    df = adjust_splits(df.sort_index())
    df = df[df["net_income"].notna()]
    eq_prev = df["equity"].shift(1)
    df = df.assign(roe=df["net_income"] / eq_prev.where(eq_prev > 0))
    # Return on capital at the beginning of the year (equity + debt), for buyback-shrunk equity
    cap_prev = (df["equity"] + df["total_debt"].fillna(0)).shift(1)
    df = df.assign(roic=df["net_income"] / cap_prev.where(cap_prev > 0))
    w = df.tail(window)
    roe = w["roe"].dropna()
    out["years"] = int(len(w))
    out["first_year"] = int(w["fiscal_year"].iloc[0])
    out["last_year"] = int(w["fiscal_year"].iloc[-1])
    out["fiscal_year_end"] = w.index[-1]
    out["roe_by_year"] = ";".join(f"{int(y)}:{r:.0%}" for y, r in zip(w["fiscal_year"], w["roe"]) if pd.notna(r))
    out["roe_median"] = roe.median() if len(roe) else np.nan
    out["roe_min"] = roe.min() if len(roe) else np.nan
    out["roe_avg_5y"] = roe.tail(5).mean() if len(roe) else np.nan
    out["roe_last"] = roe.iloc[-1] if len(roe) else np.nan
    out["roe_years_below_floor"] = int((roe < ROE_FLOOR).sum())
    out["roic_avg_5y"] = w["roic"].dropna().tail(5).mean()
    out["loss_years"] = int((w["net_income"] <= 0).sum())
    eq0 = w["equity"].iloc[-1]
    out["negative_equity"] = bool(pd.notna(eq0) and eq0 <= 0) or bool((w["equity"] <= 0).any())

    ni = w["net_income"]
    out["net_income_last"] = ni.iloc[-1]
    out["revenue_last"] = w["revenue"].iloc[-1]
    n = len(w) - 1
    out["revenue_cagr"] = _cagr(w["revenue"].iloc[0], w["revenue"].iloc[-1], n)
    out["net_income_cagr"] = _cagr(ni.head(3).mean(), ni.tail(3).mean(), n - 2)
    eps_calc = (w["net_income"] / w["diluted_shares"]).dropna()
    out["eps_cagr"] = _cagr(eps_calc.head(3).mean(), eps_calc.tail(3).mean(), len(eps_calc) - 3)

    # Retained earnings test (company level). Uses the years after the first 3 as the "retention" years
    # that produced the change between the two 3-year averages.
    div = w["dividends"].fillna(0)
    net_bb = (w["buybacks"].fillna(0) - w["stock_issued"].fillna(0)).clip(lower=0)
    retained = ni - div - net_bb
    out["payout_ratio"] = (div.tail(5).sum() / ni.tail(5).sum()) if ni.tail(5).sum() > 0 else np.nan
    out["total_payout_ratio"] = ((div + net_bb).tail(5).sum() / ni.tail(5).sum()) if ni.tail(5).sum() > 0 else np.nan
    if len(w) >= 6:
        kept = retained.iloc[1:-2].sum() if len(w) > 6 else retained.iloc[1:-1].sum()
        gain = ni.tail(3).mean() - ni.head(3).mean()
        out["retained_total"] = kept
        out["earnings_gain"] = gain
        if kept <= 0 or kept <= 0.10 * ni.sum():
            out["retained_test"] = "n/a (pays out almost everything)"
            out["retained_return"] = np.nan
        else:
            out["retained_return"] = gain / kept
            out["retained_test"] = "pass" if out["retained_return"] >= RETAINED_MIN else "fail"
        # Classic Buffett per-share version (buybacks count as retained): change in EPS / sum(EPS - DPS)
        # EPS rebuilt from net income / diluted shares so splits and odd tags don't distort it.
        eps = w["net_income"] / w["diluted_shares"]
        dps = w["dividends"].fillna(0) / w["diluted_shares"]
        out["retained_return_per_share"] = np.nan
        if eps.notna().sum() >= 6:
            e = eps.dropna()
            kept_ps = (e - dps.reindex(e.index)).iloc[1:-2].sum()
            if kept_ps > 0.10 * e.sum():
                out["retained_return_per_share"] = (e.tail(3).mean() - e.head(3).mean()) / kept_ps
    else:
        out["retained_test"] = "n/a (too few years)"
        out["retained_return"] = np.nan

    # Balance sheet and quality
    net_debt = (w["total_debt"].fillna(0) - w["cash"].fillna(0)).iloc[-1]
    out["net_debt"] = net_debt
    avg_ni = ni.tail(3).mean()
    out["net_debt_to_earnings"] = net_debt / avg_ni if avg_ni > 0 else np.nan
    ds = w["diluted_shares"].dropna()
    out["share_change_per_year"] = _cagr(ds.iloc[-6] if len(ds) >= 6 else ds.iloc[0], ds.iloc[-1],
                                         min(5, len(ds) - 1)) if len(ds) >= 2 else np.nan
    fcf5, ni5 = w["free_cash_flow"].tail(5), ni.tail(5)
    out["fcf_conversion_5y"] = fcf5.sum() / ni5.sum() if fcf5.notna().sum() >= 4 and ni5.sum() > 0 else np.nan
    gw, eq = w["goodwill"].iloc[-1], w["equity"].iloc[-1]
    out["goodwill_to_equity"] = gw / eq if pd.notna(gw) and pd.notna(eq) and eq > 0 else np.nan
    sh = df.attrs.get("shares_outstanding_latest") or w["shares_outstanding"].iloc[-1]
    out["shares_outstanding"] = sh
    out["bvps"] = eq / sh if sh and pd.notna(eq) else np.nan
    out["eps_last"] = w["eps_diluted"].iloc[-1]
    return out


def judge(m: dict, kind: str) -> tuple[str, list[str], list[str]]:
    """Return (status, fail_reasons, warnings). status: pass | fail | too_hard."""
    fails, warns = [], []
    for k in ("years", "loss_years", "roe_years_below_floor"):
        if pd.notna(m.get(k)):
            m[k] = int(m[k])
    if m.get("years", 0) < MIN_YEARS:
        return "too_hard", [f"only {m.get('years', 0)} years of data (need {MIN_YEARS})"], warns
    if m["loss_years"] > 0:
        fails.append(f"{m['loss_years']} loss year(s) in {m['years']}")
    buyback_equity = m.get("negative_equity")
    if buyback_equity:
        warns.append("equity negative or near zero from buybacks: ROE meaningless, judged on return on capital")
        if not (m.get("roic_avg_5y", 0) >= ROE_MIN_MEDIAN):
            fails.append(f"return on capital {m.get('roic_avg_5y', np.nan):.0%} < {ROE_MIN_MEDIAN:.0%}")
    else:
        if not m["roe_median"] >= ROE_MIN_MEDIAN:
            fails.append(f"median ROE {m['roe_median']:.0%} < {ROE_MIN_MEDIAN:.0%}")
        if m["roe_years_below_floor"] > 1:
            fails.append(f"ROE under {ROE_FLOOR:.0%} in {m['roe_years_below_floor']} years")
        if m["roe_median"] > 0.40 and m.get("roic_avg_5y", 1) < 0.20:
            warns.append("very high ROE comes from leverage or buybacks (return on capital much lower)")
    if m.get("retained_test") == "fail":
        fails.append(f"retained earnings earned {m['retained_return']:.0%} a year per $1 (< 20%)")
    if kind == "normal":
        if m.get("net_debt_to_earnings", 0) > MAX_NET_DEBT_YEARS:
            fails.append(f"net debt = {m['net_debt_to_earnings']:.1f} years of earnings (> {MAX_NET_DEBT_YEARS:.0f})")
        if pd.notna(m.get("fcf_conversion_5y")) and m["fcf_conversion_5y"] < MIN_FCF_CONVERSION:
            warns.append(f"free cash flow only {m['fcf_conversion_5y']:.0%} of earnings over 5 years")
    if pd.notna(m.get("share_change_per_year")) and m["share_change_per_year"] > MAX_DILUTION:
        fails.append(f"share count growing {m['share_change_per_year']:.1%} a year (dilution)")
    if pd.notna(m.get("revenue_cagr")) and m["revenue_cagr"] < 0:
        warns.append(f"revenue shrinking {m['revenue_cagr']:.1%} a year")
    if pd.notna(m.get("goodwill_to_equity")) and m["goodwill_to_equity"] > 1.0:
        warns.append("goodwill larger than equity (growth by acquisition)")
    rps = m.get("retained_return_per_share")
    if m.get("retained_test", "").startswith("n/a") and pd.notna(rps) and rps < 0.10:
        warns.append(f"buybacks/retained per share earned only {rps:.0%} a year")
    return ("pass" if not fails else "fail"), fails, warns

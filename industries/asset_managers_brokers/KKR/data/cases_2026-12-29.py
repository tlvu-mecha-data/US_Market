#!/usr/bin/env python3
"""KKR deep dive 2026-12-29: weak / base / good cases, bridge from the old price, kept-money test, insurer's own record.

Run from the repo root: python3 industries/asset_managers_brokers/KKR/data/cases_2026-12-29.py
Money in USD millions, shares in millions. Inputs and sources: ../research.md
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "tools"))
import valuation as v  # noqa: E402

PRICE, TAX = 93.94, 0.22
DEBT, CASH = 9337, 3500
SHARES = 922.2 + 37 + 5 + 21.4  # adjusted + pay shares whose price marks are met + a third of the rest + preferred as shares
SH, OWN, GA = 11940, 8902, 11985  # Strategic Holdings, own fund investments, Global Atlantic adjusted equity


def oe(fee, stock, carry, interest=350):
    return (fee - stock + carry - interest) * (1 - TAX)


def assets(k_sh=0.80, k_own=0.65, k_ga=0.70):
    return SH * k_sh + OWN * k_own + GA * k_ga


def run(o, g1, g2, ex, inv, cash=CASH, debt=DEBT, sh=SHARES, pay=0.7, price=PRICE):
    claims = debt - cash - inv
    ev = price * sh + claims
    return dict(oe=o, per_share=o / sh, value=(v.intrinsic_ev(o, g1, g2, 0.03, 0.10) - claims) / sh,
                buy20=(v.ev_for_return(o, g1, pay, 5, ex, 0.20) - claims) / sh,
                ret=v.solve_decreasing(lambda x: v.ev_for_return(o, g1, pay, 5, ex, x), ev), mult=ev / o)


def show(name, r):
    ret = "   n/a" if r["ret"] is None else f"{r['ret'] * 100:5.1f}%"
    print(f"{name:52s} OE {r['oe']:6.0f} ({r['per_share']:.2f}/sh)  value {r['value']:7.2f}  20% price {r['buy20']:6.2f}"
          f"  return {ret}  EV/OE {r['mult']:.1f}x")


B = oe(4350, 650, 450)
print(f"Base assets {assets():.0f}, a share {assets() / SHARES:.2f}; net of debt and cash {(assets() + CASH - DEBT) / SHARES:.2f}; shares {SHARES:.1f}")
show("Weak", run(oe(3700, 650, 200), 0.05, 0.04, 12, assets(0.6, 0.5, 0.2), cash=2500))
show("Base", run(B, 0.12, 0.08, 17, assets()))
show("Good", run(oe(4550, 600, 650), 0.17, 0.09, 20, assets(0.95, 0.85, 1.0), cash=5000))

print("\nBridge from the old price (20%-a-year price)")
show("Old", run(4950, 0.12, 0.08, 17, 0, 0, 0, 924, 0.25))
show("+ fees only, after stock pay, interest, tax", run(B, 0.12, 0.08, 17, 0, 0, 0, 924, 0.25))
show("+ insurer, long-held companies, own investments", run(B, 0.12, 0.08, 17, assets(), 0, 0, 924, 0.25))
show("+ debt and part of the cash", run(B, 0.12, 0.08, 17, assets(), sh=924, pay=0.25))
show("+ 986M shares", run(B, 0.12, 0.08, 17, assets(), pay=0.25))
show("+ 70% of profit is free, not 25%", run(B, 0.12, 0.08, 17, assets()))

print("\nOne thing changed from the base")
show("Interest added back (debt counted once)", run(B + 350 * (1 - TAX), 0.12, 0.08, 17, assets()))
show("Insurer worth nothing", run(B, 0.12, 0.08, 17, assets(k_ga=0)))
show("Insurer at 1.0x adjusted equity", run(B, 0.12, 0.08, 17, assets(k_ga=1)))
show("Everything it owns at full value", run(B, 0.12, 0.08, 17, assets(1, 1, 1), cash=5385))
show("Growth 9%", run(B, 0.09, 0.06, 17, assets()))
show("Growth 15%", run(B, 0.15, 0.09, 17, assets()))
show("Exit 14x", run(B, 0.12, 0.08, 14, assets()))
show("Exit 20x", run(B, 0.12, 0.08, 20, assets()))
show("Stock pay ignored", run(oe(4350, 0, 450), 0.12, 0.08, 17, assets()))
show("Company's own profit (ANI 5,394), 922M, nothing else", run(5394, 0.12, 0.08, 17, 0, 0, 0, 922, 0.25))

fre = {2015: 610.5, 2016: 537.4, 2017: 865.5, 2018: 1064.9, 2019: 1031.1, 2020: 1280.5, 2021: 1970, 2022: 2167, 2023: 2384, 2024: 3268, 2025: 3714, "TTM": 4518.5}
sbc = {2015: 186.3, 2016: 186.2, 2017: 204.3, 2018: 242.8, 2019: 207.8, 2020: 246.4, 2021: 261, 2022: 450, 2023: 503, 2024: 612, 2025: 617, "TTM": 662}
sh = {2015: 851, 2016: 841, 2017: 851, 2018: 829, 2019: 842, 2020: 857.5, 2021: 882, 2022: 885.6, 2023: 890.2, 2024: 893.8, 2025: 899, "TTM": 911}
print("\nFee profit after stock pay (asset arm):", {y: round(fre[y] - sbc[y]) for y in fre})
print("  a share:", {y: round((fre[y] - sbc[y]) / sh[y], 2) for y in fre})

gross = {2016: 1289.5, 2017: 1272.4, 2018: 1356.9, 2019: 1136.1, 2020: 1166, 2021: 2142, 2022: 2177, 2023: 1065, 2024: 1822, 2025: 1879.5}
print(f"Gains shared by clients, gross, ten-year average {sum(gross.values()) / 10:.0f}; at 25% kept {sum(gross.values()) / 40:.0f}; "
      f"last 12 months gross {1879.5 + 2205.8 - 1697.4:.0f}, kept 621")

ani = {2020: 1522.4 + 246.4, 2021: 3916, 2022: 3512, 2023: 3040, 2024: 4202, 2025: 4377.5}
allsbc = {2020: 246.4, 2021: 356, 2022: 544, 2023: 575, 2024: 746.4, 2025: 717.0}
after = {y: ani[y] - allsbc[y] for y in ani}
div = {2020: 297 + 0.53 * 276, 2021: 331 + 0.57 * 259, 2022: 444 + 0.29 * 259, 2023: 563, 2024: 612}
bb = {2020: 246 + 78, 2021: 270 + 167, 2022: 347 + 66, 2023: 290 + 42, 2024: 0 + 125}
kept = sum(after[y] - div[y] - bb[y] for y in div)
gain = after[2025] - after[2020]
print("\nCompany profit after stock pay:", {y: round(x) for y, x in after.items()})
print(f"Kept 2020-24 {kept:.0f}; yearly profit +{gain:.0f} = {gain / kept * 100:.0f} cents per $1 kept")
ga_gap = (1109.4 + 1347) * 0.8
print(f"  if the insurer's 2025 loss (-1,347 before tax) replaces its 'operating' profit (+1,109): +{gain - ga_gap:.0f} = {(gain - ga_gap) / kept * 100:.0f} cents")

ni = {2021: 452, 2022: 1212, 2023: 264, 2024: -571, 2025: -1203, "9M26": -127}
cap = {2021: 332, 2022: 498, 2023: 400, 2024: 2046, 2025: 2828, "9M26": 359}
print(f"\nGlobal Atlantic, Feb 2021 to Sept 2026: profit to owner {sum(ni.values())}, capital put in {sum(cap.values())}, "
      f"of it since 2024 {cap[2024] + cap[2025] + cap['9M26']}; loss since 2024 {ni[2024] + ni[2025] + ni['9M26']}")
g_ni = {2021: 4732.4, 2022: -521.7, 2023: 3732.3, 2024: 3076.2, 2025: 2370.5}
eq = {2020: 13716.8, 2021: 17582.2, 2022: 18807.8, 2023: 22858.7, 2024: 23651.6}
print("GAAP return on start-of-year equity", {y: f"{g_ni[y] / eq[y - 1]:.0%}" for y in g_ni})
print(f"Stock with dividends: since end 2015 {(93.94 / 12.794) ** (1 / 11) - 1:.1%} a year; since end 2021 {(93.94 / 71.42) ** (1 / 5) - 1:.1%}")
print(f"P/E on GAAP last 12 months {PRICE / (3251.5 / 897.5):.0f}x; on ANI {PRICE / 5.92:.1f}x; on our {B / SHARES:.2f}: {PRICE / (B / SHARES):.0f}x")

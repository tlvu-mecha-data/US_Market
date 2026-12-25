#!/usr/bin/env python3
"""CG deep dive 2026-12-25: weak / base / good cases, bridge from the old price, kept-money test, buybacks.

Run from the repo root: python3 industries/asset_managers_brokers/CG/data/cases_2026-12-25.py
Money in USD millions, shares in millions. Inputs and sources: ../research.md
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "tools"))
import valuation as v  # noqa: E402

PRICE, TAX = 37.11, 0.23
DEBT, CASH, SHARES = 2649, 850, 362


def oe(fee_profit, stock_pay, carry, interest=84):
    return (fee_profit - stock_pay + carry - interest) * (1 - TAX)


def run(o, g1, g2, ex, inv, cash=CASH, debt=DEBT, sh=SHARES, pay=0.8):
    claims = debt - cash - inv
    ev = PRICE * sh + claims
    return dict(oe=o, per_share=o / sh, value=(v.intrinsic_ev(o, g1, g2, 0.03, 0.10) - claims) / sh,
                buy20=(v.ev_for_return(o, g1, pay, 5, ex, 0.20) - claims) / sh,
                ret=v.solve_decreasing(lambda x: v.ev_for_return(o, g1, pay, 5, ex, x), ev), mult=ev / o)


def show(name, r):
    print(f"{name:44s} OE {r['oe']:6.0f} ({r['per_share']:.2f}/sh)  value {r['value']:6.2f}  20% price {r['buy20']:6.2f}"
          f"  return {r['ret'] * 100:5.1f}%  EV/OE {r['mult']:.1f}x")


base_oe = oe(1220, 420, 300)
show("Weak", run(oe(1050, 400, 150), 0.01, 0.02, 10, 1700))
show("Base", run(base_oe, 0.06, 0.045, 14, 2200))
show("Good", run(oe(1240, 400, 400), 0.12, 0.07, 18, 2700))

print("\nBridge from the old price (20%-a-year price)")
show("Old", run(1000, 0.06, 0.05, 16, 0, 0, 0, 370))
show("+ profit 1,000 -> base", run(base_oe, 0.06, 0.045, 16, 0, 0, 0, 370))
show("+ 362M shares", run(base_oe, 0.06, 0.045, 16, 0, 0, 0, 362))
show("+ debt, spare cash, own investments", run(base_oe, 0.06, 0.045, 16, 2200))
show("+ sale at 14x", run(base_oe, 0.06, 0.045, 14, 2200))

print("\nOne thing changed from the base")
show("Interest added back (debt counted once)", run(base_oe + 84 * (1 - TAX), 0.06, 0.045, 14, 2200))
show("Investments at zero", run(base_oe, 0.06, 0.045, 14, 0))
show("Investments at full value", run(base_oe, 0.06, 0.045, 14, 3348))
show("Net carry 200", run(oe(1220, 420, 200), 0.06, 0.045, 14, 2200))
show("Net carry 400", run(oe(1220, 420, 400), 0.06, 0.045, 14, 2200))
show("Growth 3%", run(base_oe, 0.03, 0.03, 14, 2200))
show("Growth 9%", run(base_oe, 0.09, 0.055, 14, 2200))

# company's share of gains, 2016-23 at about half, restated to about 35%
early = [625, 553, 320, 164, 246, 1530, 999, 531]
late = [366, 357]
k = 0.35 / 0.52
allyrs = [x * k for x in early] + late
print(f"\nNet carry: ten-year average as reported {sum(early + late) / 10:.0f}; at today's split {sum(allyrs) / 10:.0f}; "
      f"same without 2021-22 {(sum(allyrs) - (1530 + 999) * k) / 8:.0f}")
print(f"Multiple check: fee part {(1220 - 420 - 84) * .77:.0f} at 17x, gains part {300 * .77:.0f} at 7x = "
      f"{((1220 - 420 - 84) * .77 * 17 + 300 * .77 * 7) / base_oe:.1f}x")

fre = {2018: 350, 2019: 453, 2020: 520, 2021: 598, 2022: 834, 2023: 859, 2024: 1105, 2025: 1236}
sbc = {2018: 240, 2019: 140, 2020: 105, 2021: 163, 2022: 154, 2023: 249, 2024: 468, 2025: 375}
sh = {2018: 338.7, 2019: 347.2, 2020: 353.5, 2021: 355.4, 2022: 362.3, 2023: 361.3, 2024: 357.2, 2025: 357.4}
print("\nFee profit after stock pay:", {y: fre[y] - sbc[y] for y in fre})
print("  per share:", {y: round((fre[y] - sbc[y]) / sh[y], 2) for y in fre})

de = {2021: 5.01, 2022: 4.34, 2023: 3.24, 2024: 3.66}
dps = {2021: 1.00, 2022: 1.30, 2023: 1.40, 2024: 1.40}
bb = {2021: 161.8, 2022: 185.6, 2023: 203.5, 2024: 395.7}
gross_kept = sum(de[y] - dps[y] for y in de)
kept = gross_kept - sum(bb[y] / sh[y] for y in de)
gain = ((fre[2025] - sbc[2025]) / sh[2025] - (fre[2021] - sbc[2021]) / sh[2021]) * (1 - TAX)
print(f"\nKept 2021-24 per share {gross_kept:.2f}, after buybacks {kept:.2f}; fee profit after stock pay and tax +{gain:.2f}"
      f" = {gain / kept * 100:.0f} cents per $1")

b = [26.4, 161.8, 185.6, 203.5, 395.7, 400.0, 490.0]
n = [1.1, 3.2, 5.0, 6.5, 9.0, 7.5, 10.6]
print(f"Buybacks 2020 to Sept 2026: ${sum(b):.0f}M, {sum(n):.1f}M shares, average ${sum(b) / sum(n):.2f}")
ni = {2021: 2974.7, 2022: 1225.0, 2023: -608.4, 2024: 1020.4, 2025: 808.7}
eq = {2020: 2689.2, 2021: 5279.0, 2022: 6221.0, 2023: 5191.4, 2024: 5606.9}
roe = {y: ni[y] / eq[y - 1] for y in ni}
print("ROE on start-of-year equity", {y: f"{r:.0%}" for y, r in roe.items()}, f"average {sum(roe.values()) / 5:.0%}, 2022-25 {sum(list(roe.values())[1:]) / 4:.0%}")

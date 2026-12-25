"""Steps and cases in research.md. Run from the repo root: python3 industries/consumer_finance/BFH/data/cases_2026-12-25.py"""
import sys
sys.path.insert(0, "tools")
import valuation as v

PRICE, TBV, SHARES = 87.59, 66.95, 37.96
LOANS = 19500            # average loans expected for 2027, USD millions
PREF = 75 * 0.08625 + 135 * 0.08875 + 125 * 0.09375   # Series A, B, C (C sold Nov 3, 2026)


def normal(rev=21.8, costs=10.4, loss=7.0, growth=0.04, bad=60, loans=LOANS, tax=0.26, dil=39.0):
    """Normal profit from parts, per $100 of loans. bad = yearly after-tax set-aside for one recession in ten years."""
    pre = loans * (rev - costs - loss) / 100 - loans * growth * 0.1112
    common = pre * (1 - tax) - PREF - bad
    return round(pre), round(common), round(common / dil, 2), round(common / 2542, 3)


def run(name, book, eps, keep, exit_pb, mos=0.40):
    f = dict(bvps=book, sustainable_roe=eps / book, retention=keep, exit_pb=exit_pb, margin_of_safety=mos,
             terminal_growth=0.03, discount_rate=0.10, holding_years=5, target_return=0.20)
    f |= dict(eps_normalized=eps, growth_1_5=0.04, growth_6_10=0.03)
    d = {"ticker": "BFH", "type": "financial", "risk": "high", "market": {"price": PRICE}, "history": [], "financial": f}
    r = v.value_financial(d)[0]
    print(f"{name:42s} value {r['intrinsic_value']:6.2f}  after margin {r['price_after_mos']:6.2f}  20% price "
          f"{r['price_for_target_return']:6.2f}  buy {r['buy_price']:6.2f}  return {r['expected_return_at_price']:.1%}")
    return r


print("preferred dividends", round(PREF, 1))
for n, k in {"base": {}, "weak: loss 8%": dict(loss=8.0, bad=60), "good: loss 6.3%": dict(loss=6.3, bad=60),
             "9M 2026 as it is": dict(rev=22.05, costs=10.5, loss=6.9, growth=0, bad=0, loans=18358)}.items():
    print(f"{n:18s} pre-tax, common, EPS, return on tangible equity", normal(**k))
suit = 250 / SHARES   # [Guess] about a quarter of the claim with interest
ROE = 12.3 / TBV        # normal return on tangible equity; paying the lawsuit shrinks book and profit together
print("lawsuit guess per share", round(suit, 2), "full claim 750:", round(750 / SHARES, 2), " 900 with interest:", round(900 / SHARES, 2))
run("old study inputs", TBV, 12.0, 0.40, 1.3)
run("base before the lawsuit (or it is won)", TBV, 12.3, 0.22, 1.3)
b = run("BASE: $250M set aside for the lawsuit", TBV - suit, ROE * (TBV - suit), 0.22, 1.3)
run("lawsuit lost in full ($900M)", TBV - 900 / SHARES, ROE * (TBV - 900 / SHARES), 0.22, 1.3)
run("weak credit: 8% losses", TBV - suit, 8.62 / TBV * (TBV - suit), 0.31, 0.9)
run("good credit: 6.3% losses, suit won", TBV, 14.9, 0.18, 1.5)
run("18% cap on interest only, late fees stay", TBV - suit, 6.2 / TBV * (TBV - suit), 0.44, 0.8)

print("\nper $100 of loans: no cap, 18/15/10% cap on everything, 18/10% cap on interest only")
rows = {"interest and fees": (26.75, 15.5, 13.0, 8.5, 22.0, 15.3), "funding": (-3.44,) * 6, "partners": (-2.63, 0, 0, 0, -0.5, 0),
        "other income": (1.36,) * 6, "costs": (-10.5, -9.7, -9.5, -9.2, -10.2, -9.5), "losses": (-6.90, -6.7, -6.6, -6.5, -6.8, -6.6),
        "reserve": (0.07, 0, 0, 0, 0, 0)}
for k, x in rows.items():
    print(f"{k:20s}", *[f"{a:7.2f}" for a in x])
t = [sum(x[i] for x in rows.values()) for i in range(6)]
print(f"{'profit before tax':20s}", *[f"{a:7.2f}" for a in t])
print("in USD millions on $18.4B:", [round(a * 184) for a in t])
iv = b["intrinsic_value"]
print("weighted (68% no cap, 32% cap of 18% or less at $25):", round(.68 * iv + .32 * 25, 1), " less 40%:", round((.68 * iv + .32 * 25) * .6, 1))

ni = [516, 789, 963, 278, 214, 801, 223, 718, 277, 518]
div = [30, 116.4, 125.9, 127, 60, 42, 43, 44, 44, 42]
bb = [805.7, 553.7, 443.2, 976, 0, 0, 12, 35, 55, 313]
eq = [2010, 1658.2, 1855.3, 2332.1, 1588.3, 1521.6, 2086, 2265, 2918, 3051]
print("ROE on start equity", [f"{a/b:.0%}" for a, b in zip(ni, eq)])
print("profit", sum(ni), "dividends", sum(div), "buybacks", sum(bb), "kept", round(sum(ni) - sum(div) - sum(bb)))
print("buybacks 2016-19", round(sum(bb[:4])), "avg", round(sum(bb[:4]) / (3.8 + 2.3 + 2.2 + 6.4), 1), " 2022-9M26", 12 + 35 + 55 + 313 + 466, "avg", round(881 / 13.3, 1))
print("return on start tangible equity 22-25", [f"{a/b:.0%}" for a, b in zip([223, 718, 277, 518], [1399, 1468, 2154, 2306])], "2023 ex gains", f"{(718-465*.754)/1468:.0%}")
print("stress gate: 3% of loans", round(18850 * .03), "vs profit before provisions", round((3027 - 1442) * 365 / 273))

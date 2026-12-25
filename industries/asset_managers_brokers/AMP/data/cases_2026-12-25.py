"""AMP checks and cases, 2026-12-25. USD millions unless noted. Sources: ../research.md."""
import statistics
BUY = {2015: (13.9, 120.77), 2016: (17.5, 95.53), 2017: (9.9, 135.58), 2018: (11.3, 139.82), 2019: (13.4, 141.87), 2020: (8.4, 158.17),
       2021: (7.1, 258.29), 2022: (6.6, 282.33), 2023: (5.9, 330.94), 2024: (4.9, 453.15), 2025: (5.5, 500.18), "9M26": (4.9, 494.78)}
ADJ = [9.32, 8.48, 10.23, 14.63, 16.10, 14.08, 22.70, 23.96, 28.86, 34.35, 39.29, 44.43]   # company's adjusted EPS, as first reported; last = four quarters to Sep 2026
n = sum(a for a, _ in BUY.values()); c = sum(a * b for a, b in BUY.values())
pe = [p / e for (_, p), e in zip(BUY.values(), ADJ)]
print(f"bought {n:.1f}M shares for ${c:,.0f}M, average ${c / n:.2f}; price paid / adjusted EPS {[round(x, 1) for x in pe]}, median {statistics.median(pe):.1f}")
EPS = [7.81, 9.44, 14.20, 13.92, 12.20, 28.48, 27.70, 23.71, 33.05]; DPS = [2.92, 3.24, 3.43, 3.71, 3.95, 4.26, 4.70, 5.10, 5.58]   # 2016-24, GAAP, 2021-22 restated
kept = sum(EPS) - sum(DPS); kept25 = kept + 36.28 - 6.07
print(f"kept per share 2016-24 {kept:.1f} -> 2025 EPS: {(36.28 - 8.48) / kept:.0%}; 2016-25 {kept25:.1f} -> last four quarters $44.4: {(44.4 - 8.48) / kept25:.0%}; -> normal $38.7: {(38.7 - 8.48) / kept25:.0%}")
BB = [1725, 1698, 1470, 1628, 1940, 1438, 2029, 1978, 2127, 2448, 2907]   # net buybacks 2015-25
print(f"2025 return on start equity {3563 / 5228:.0%}; with the 2015-24 buybacks put back {3563 / (5228 + sum(BB[:-1])):.0%}")
MARKET = [-94, -214, -216, -232, -31, -591, -375, 464, 483, -608, -153, -366]; REVIEW = [-43, 48, -219, 47, -53, -16, -454, -113, 133, -99, -77, 22]   # 2014-25 pretax
print(f"annuity market effect {sum(MARKET):,} = {sum(MARKET) / 12:.0f} a year; yearly reviews {sum(REVIEW)} = {sum(REVIEW) / 12:.0f} a year")
TTM = 4877 + 3970 - 3542 + 94
normal = TTM - 28 - 150 - 230 - 400 - 130
print(f"adjusted pretax, four quarters to Sep 2026, before the yearly review {TTM:,}; normal {normal:,}; after 21% tax {normal * .79:,.0f}")
S, P = 90.4, 484.98
def ev20(oe, g, x, h=.20, p=.9, n=5):
    pv = 0
    for i in range(1, n + 1): oe *= 1 + g; pv += oe * p / (1 + h) ** i
    return pv + oe * x / (1 + h) ** n
def worth(oe, g, gt=.03, r=.10):
    pv = 0
    for i in range(1, 11): oe *= 1 + (g if i <= 5 else (g + gt) / 2); pv += oe / (1 + r) ** i
    return pv + oe * (1 + gt) / (r - gt) / (1 + r) ** 10
for name, oe, g, x, claims in [("weak", 2700, .01, 9, 2700), ("base", 3500, .04, 11, 2324), ("base, debt at its own cost", 3500, .04, 11, 0),
                               ("today's profit holds", 4160, .05, 12, 2324), ("good", 4160, .07, 13, 2324), ("price after a 2008-size fall", 2200, .04, 9, 2700)]:
    lo, hi = -.5, 1.
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev20(oe, g, x, m) > P * S + claims else (lo, m)
    print(f"{name}: worth ${(worth(oe, g) - claims) / S:.0f}, 20% price ${(ev20(oe, g, x) - claims) / S:.2f}, return at ${P} {m:.1%}")

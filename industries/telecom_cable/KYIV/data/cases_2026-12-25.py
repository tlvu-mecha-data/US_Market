"""KYIV cases, 2026-12-25. USD millions unless noted. Run: python3 cases_2026-12-25.py"""
PRICE = 12.51                      # Dec 24, 2026 close
SHARES = 230.884 + 0.801           # outstanding (231.864 issued less 0.98 treasury) + promised shares at their maximum
WARRANTS = 34                      # book value Sep 30, 2026; 7.667M at $11.50 to Aug 2030 (market: 7.667 x 4.52 = 35)

# ---- history: cash left after network, licences, rents and interest (company cash flow statements)
H = {2023: (413, 96 + 47, 28), 2024: (430, 162 + 86, 29), 2025: (558, 247 + 86, 37), "9M 2025": (406, 203, 27), "9M 2026": (491, 186, 31)}
H["TTM Q3 26"] = tuple(H[2025][i] - H["9M 2025"][i] + H["9M 2026"][i] for i in range(3))
for y, (c, x, l) in H.items(): print(f"  {y}: {c} - {x} - {l} = {c - x - l}")
print("average 2023, 2024, 2025, TTM:", sum(H[y][0] - H[y][1] - H[y][2] for y in (2023, 2024, 2025, "TTM Q3 26")) / 4)

# ---- normal owner cash
EBITDA = 649 - 477 + 550           # 12 months to Sep 2026
RENT = 100                         # lease payments due in 2026 (20-F): principal ~41 + interest ~60
REV26 = 1157 * 1.16                # middle of guidance
CAPEX = .21 * REV26                # low end of 21-24% guidance; 16-19% in 2016-23, 24% 2024, 30% 2025
LIC = 25                           # ~UAH2.7bn 2015, 3.75bn 2018, 1.4bn 2024-25 = roughly $290M in 11 years
TAX = .19 * (475 - 65)             # operating profit 475 less rent and loan interest ~65
print(f"EBITDA {EBITDA} - rent {RENT} - network {CAPEX:.0f} - licences {LIC} - tax {TAX:.0f} = {EBITDA - RENT - CAPEX - LIC - TAX:.0f}")
OC = 240


def net(share):                    # cash less debts today; cash inside Ukraine counts only in part
    return 389 * share + 47 + 41 * share - 53 - 13 - 50 - WARRANTS   # loan note, other+put, GigaCloud (Oct 2026); 96 roaming deposit = operating cash, not counted
MC = PRICE * SHARES
print(f"market value {MC:,.0f}; EV with all cash at face {MC - net(1):,.0f}; / owner cash {(MC - net(1)) / OC:.1f}x; EV/EBITDA with rents as debt {(MC - net(1) + 416) / EBITDA:.1f}x")


def worth(want, oc=OC, g=.04, mult=9, kept=.70, years=5, paid_from=None):
    """Highest price that still earns `want` a year. Owner cash stays in Ukraine and counts at `kept` in year 5,
    or is paid out each year from `paid_from` on."""
    pv = net(kept)
    for t in range(1, years + 1):
        f = oc * (1 + g) ** t
        pv += f / (1 + want) ** t if paid_from and t >= paid_from else f * kept / (1 + want) ** years
    return (pv + oc * (1 + g) ** years * mult / (1 + want) ** years) / SHARES


def ret(price, **k):
    lo, hi = -.9, 3.
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if worth(m, **k) > price else (lo, m)
    return m


CASES = {"worse war": dict(oc=190, g=-.02, mult=5, kept=.3), "base": {}, "ceasefire": dict(oc=270, g=.08, mult=12, kept=1, paid_from=3)}
for n, k in CASES.items():
    print(f"{n}: 10%/yr ${worth(.10, **k):.2f}; 20%/yr ${worth(.20, **k):.2f}; return at ${PRICE}: {ret(PRICE, **k):.1%}")
for m in (6, 8, 9, 10, 12): print(f"  sold at {m}x: 20% ${worth(.2, mult=m):.2f} return {ret(PRICE, mult=m):.1%}")
for g in (0, .02, .04, .06, .08): print(f"  growth {g:.0%}: 20% ${worth(.2, g=g):.2f} return {ret(PRICE, g=g):.1%}")
for s in (0, .3, .5, .7, 1): print(f"  kept cash counts {s:.0%}: 20% ${worth(.2, kept=s):.2f} return {ret(PRICE, kept=s):.1%}")
for o in (200, 220, 240, 260, 286): print(f"  owner cash {o}: 20% ${worth(.2, oc=o):.2f}")
for p in (.1, .2, .3): print(f"  {p:.0%} chance of losing everything: base reference ${worth(.2) * (1 - p):.2f}, ceasefire ${worth(.2, **CASES['ceasefire']) * (1 - p):.2f}")
print("all paid out from year 1, cash at face:", f"${worth(.2, kept=1, paid_from=1):.2f}", f"{ret(PRICE, kept=1, paid_from=1):.1%}")

# ---- bridge from the old price (formula of tools/valuation.py)
def tool(oc, claims, shares, g, payout, mult, h=.20, n=5):
    pv = sum(oc * (1 + g) ** t * payout / (1 + h) ** t for t in range(1, n + 1))
    return (pv + oc * (1 + g) ** n * mult / (1 + h) ** n - claims) / shares
pay = sum(1.04 ** t for t in range(1, 6)) * .7 / 1.2 ** 5 / sum((1.04 / 1.2) ** t for t in range(1, 6))
old = 175 + 368 + 94 - (436 + 135 - 100)
steps = [("old look", (318, old, 232, .06, .9, 9)),
         ("leases no longer counted twice", (318, old - 94, 232, .06, .9, 9)),
         ("tower rents, licences, tax: 318 -> 240; rents out of debt", (OC, -net(1) , SHARES, .06, .9, 9)),
         ("growth 6% -> 4%", (OC, -net(1), SHARES, .04, .9, 9)),
         ("cash inside Ukraine at 70 cents", (OC, -net(.7), SHARES, .04, .9, 9)),
         ("nothing paid out for five years", (OC, -net(.7), SHARES, .04, pay, 9))]
last = None
for n, a in steps:
    v = tool(*a); print(f"  {n}: ${v:.2f}" + ("" if last is None else f" ({v - last:+.2f})")); last = v
print("yaml: payout", round(pay, 4), "debts", 53 + 13 + 50 + WARRANTS, "cash", round(389 * .7 + 47, 1), "funds", round(41 * .7, 1))

# ---- the longest view
FXA = {2013: 7.99, 2014: 12231 / 1062, 2015: 13475 / 622, 2016: 14960 / 586, 2017: 16542 / 622, 2018: 18719 / 688, 2019: 25.8, 2020: 27.0, 2021: 27.3, 2022: 32.3, 2023: 36.6, 2024: 40.2, 2025: 41.7}
REV = {2013: 1610, 2014: 1062, 2015: 622, 2016: 586, 2017: 622, 2018: 688, 2019: 870, 2020: 933, 2021: 1055, 2022: 971, 2023: 915, 2024: 919, 2025: 1157}
for y in REV: print(y, f"UAH {REV[y] * FXA[y] / 1000:.1f}bn at {FXA[y]:.1f}")
print("hryvnia a year: end 2013", f"{(7.99 / 44.95) ** (1 / 13) - 1:.1%}", "2016 avg", f"{(FXA[2016] / 44.95) ** (1 / 10.5) - 1:.1%}", "2021 avg", f"{(27.3 / 44.95) ** (1 / 5.5) - 1:.1%}", "2023 avg", f"{(36.6 / 44.95) ** (1 / 3.5) - 1:.1%}")
print("EBITDA 2021 to TTM:", 704, EBITDA, "telecom revenue TTM ~", 1033 - (0) )
kept = 283 + 124 + 261; print("kept since end 2023:", kept, "; profit 281 ->", 90 + 85 + 77 + 99, "; cents per dollar", (351 - 281) / kept, "leaving out currency gains of 2023", (351 - (281 - 38 * .82)) / kept)
print("ROE on start equity: 2024", 283 / 887, "2025", 124 / 1080, "2025 without listing cost", 286 / 1080, "12 months", 351 / 1299)
print("most that can leave a year at EUR1M a month, $1.15:", 12 * 1.15, "a share", 12 * 1.15 / SHARES, "of profit", 12 * 1.15 / 351)

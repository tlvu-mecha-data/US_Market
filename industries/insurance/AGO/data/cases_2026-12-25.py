"""Numbers behind research.md. Run from the repo root: python3 industries/insurance/AGO/data/cases_2026-12-25.py  (USD millions, shares in millions)"""
import sys
sys.path.insert(0, "tools")
import valuation as v

PRICE, SH = 65.98, 44.0
BOOK, OPEQ, ABV = 122.91, 131.99, 192.60


def run(name, book, roe, keep, exit_pb, g, mos=0.35):
    d = {"ticker": "AGO", "type": "financial", "risk": "high", "market": {"price": PRICE}, "history": [],
         "financial": dict(bvps=book, sustainable_roe=roe, retention=keep, exit_pb=exit_pb, margin_of_safety=mos,
                           terminal_growth=g, discount_rate=0.10, holding_years=5, target_return=0.20)}
    r = v.value_financial(d)[0]
    print(f"{name:52s} EPS {book*roe:5.2f} value {r['intrinsic_value']:6.2f} after margin {r['price_after_mos']:6.2f} "
          f"20% price {r['price_for_target_return']:6.2f} buy {r['buy_price']:6.2f} return at {PRICE}: {r['expected_return_at_price']:.1%}")


print("== 1. Normal year")
loss = {2016: 295, 2017: 388, 2018: 64, 2019: 93, 2020: 203, 2021: -220, 2022: 16, 2023: 162, 2024: -26, 2025: 56}
print("reported loss expense, ten-year average", sum(loss.values()) / 10)
dev = {2015: 319, 2016: 139, 2017: 313, 2018: -5, 2019: -1, 2020: 145, 2021: -287, 2022: -125, 2023: 164, 2024: -3}
rmbs = {2015: -82, 2016: -91, 2017: -181, 2018: -69, 2019: -234, 2020: -71, 2021: -100, 2022: -143, 2023: -56, 2024: -75}
print("loss development 2015-24", sum(dev.values()), "mortgage bonds", sum(rmbs.values()), "everything else a year", (sum(dev.values()) - sum(rmbs.values())) / 10)


def year(name, premium, nii, funds, other, losses, costs=385, dac=20, interest=88, tax=0.17):
    pre = premium + nii + funds + other - losses - costs - dac - interest
    net = pre * (1 - tax)
    print(f"{name:10s} pre-tax {pre:.0f} net {net:.0f} EPS {net/SH:.2f} on book {net/SH/BOOK:.1%} on operating equity {net/SH/OPEQ:.1%}")
    return net / SH


bear = year("bear", 370, 380, 40, 15, 176)
base = year("base", 385, 390, 65, 25, 115)
bull = year("bull", 400, 400, 95, 35, 60)
print("2026 nine months, company's operating profit less one-offs, yearly rate:", round((256 - 33 - 19) / 44.5 * 4 / 3, 2))

print("== 2. Real economic gain: change in company 'adjusted book value' plus cash paid out, 2016-2025")
buy = {2016: 306, 2017: 501, 2018: 500, 2019: 500, 2020: 446, 2021: 496, 2022: 503, 2023: 199, 2024: 502, 2025: 500}
div = {2016: 70, 2017: 70, 2018: 71, 2019: 74, 2020: 69, 2021: 66, 2022: 64, 2023: 67, 2024: 68, 2025: 68}
paid = sum(buy.values()) + sum(div.values())
gain = 8424 - 8396 + paid
one = 512 + 322 + 2.25 * 103.7 + 239 + 175 + 189   # CIFG, MBIA UK, Syncora, 2017 tax law, Sound Point, Bermuda credit
print("paid out", paid, "gain", gain, "a year", gain / 10, "one-offs", round(one), "without them a year", round((gain - one) / 10), "on 8,700:", f"{(gain-one)/10/8700:.1%}")
g26 = 8466 - 8424 + 130 + 53
print("nine months 2026:", g26, "less one-offs 52, yearly", round((g26 - 52) * 4 / 3), "per share", round((g26 - 52) * 4 / 3 / SH, 2))

print("== 3. Buybacks: shares, price, book")
sh = {2015: 137.9, 2016: 128.0, 2017: 116.0, 2018: 103.7, 2019: 93.3, 2020: 77.5, 2021: 67.5, 2022: 59.0, 2023: 56.2, 2024: 50.5, 2025: 45.2}
abv = {2015: 60.87, 2025: 186.43}
bk = {2015: 43.96, 2016: 50.82, 2017: 58.95, 2018: 63.23, 2019: 71.18, 2020: 85.66, 2021: 93.19, 2022: 85.80, 2023: 101.63, 2024: 108.80, 2025: 125.32}
avgp = {2016: 28.53, 2017: 39.57, 2018: 37.76, 2019: 44.79, 2020: 28.23, 2021: 47.19, 2022: 56.79, 2023: 61.95, 2024: 81.28, 2025: 85.92}
eps = {2016: 6.56, 2017: 5.96, 2018: 4.68, 2019: 4.00, 2020: 4.19, 2021: 5.23, 2022: 1.92, 2023: 12.30, 2024: 6.87, 2025: 10.26}
dps = {2016: .52, 2017: .57, 2018: .64, 2019: .72, 2020: .80, 2021: .88, 2022: 1.00, 2023: 1.12, 2024: 1.24, 2025: 1.36}
print({y: round(avgp[y] / bk[y - 1], 2) for y in avgp}, " count", f"{45.2/137.9-1:.0%}")
print("total ABV 2015 -> 2025", 8396, 8424, " per share", f"{(186.43/60.87)**.1-1:.1%}", " book per share", f"{(125.32/43.96)**.1-1:.1%}", " total book 6,063 -> 5,663")
roe = {y: eps[y] / bk[y - 1] for y in eps}
print("ROE on start-of-year book", {y: f"{r:.1%}" for y, r in roe.items()}, "avg", f"{sum(roe.values())/10:.1%}", "5y", f"{sum(roe[y] for y in range(2021,2026))/5:.1%}")
kept = sum(eps[y] - dps[y] for y in range(2017, 2026))
print("kept dollar: EPS less dividends 2017-25", round(kept, 2), "EPS 6.56 ->", round(base, 2), "normal; per share test", round((base - 6.56) / kept, 3), "to 2025", round((10.26 - 6.56) / kept, 3))
tot = {2016: 881, 2017: 730, 2018: 521, 2019: 402, 2020: 362, 2021: 389, 2022: 124, 2023: 739, 2024: 376, 2025: 503}
print("net profit ten years", sum(tot.values()), " paid out", paid, f"{paid/sum(tot.values()):.0%}")

print("== 4. Cash that can reach holders each year")
for n, ag, re, hold in (("low", 245, 60, 45), ("base", 245, 120, 45), ("high", 270, 150, 40)):
    f = ag + re - 84 - hold
    print(n, "free", f, "per share", round(f / SH, 2), "yield", f"{f/(SH*PRICE):.1%}")

print("== 5. Run-off: write nothing new, pay out money as the insured book shrinks")
prem = [314, 297, 276, 254] + [1012 / 5] * 5 + [668 / 5] * 5 + [442 / 5] * 5 + [279 / 5] * 5 + [132 / 5] * 5
def runoff(lossrate, cost0, floor=0.35, cap=450, r=0.10, y=0.05, upfront=0):
    """equity released in step with remaining premiums; costs shrink with a floor"""
    left0 = sum(prem); left = left0
    eq = 5403 + 466 - 180   # book at par value of the bonds (AOCI back), less acquisition costs that bring no cash
    eq0, pv, tot, first10 = eq, 0, 0, 0
    eq -= upfront
    for t, p in enumerate(prem, 1):
        share = max(left / left0, floor * (1 if t < 25 else 0))
        cost = cost0 * max(share, floor)
        inv = y * (eq + 1966 * (1 if t < 10 else .5) + 3000 * left / left0)
        ni = (p + inv - cost - lossrate * left / left0 - 88 * (1 if t < 10 else .5)) * .83
        left -= p
        need = (eq0 - upfront) * max(left / left0, 0) if t < len(prem) else 0
        out = max(0, eq + ni - need)
        # what regulators let up to holders after interest and debt repayment (1,050 due by 2034)
        if t < len(prem): out = min(out, cap if t <= 10 else 1.6 * cap)
        eq = eq + ni - out
        pv += out / (1 + r) ** t; tot += out
        if t <= 10: first10 += out
    print(f"cap {cap} loss {lossrate}/yr cost {cost0} upfront hit {upfront}: total {tot/SH:6.0f} a share, first ten years {first10/SH:5.0f}, worth at 10% {pv/SH:5.1f}")
runoff(115, 250); runoff(115, 250, cap=350); runoff(115, 250, cap=236); runoff(176, 280, cap=236); runoff(176, 280, cap=236, upfront=720)

print("== 6. Thames and stress")
cut = .40 * 2400
print("40% of 2,400 =", cut, " after 25% tax", cut * .75, " a share", round(cut * .75 / SH, 2), " of book", f"{cut*.75/5403:.1%}", " years of normal profit", round(cut * .75 / SH / base, 1))
wk = {"Thames 40%": .4 * 2400, "Brightline 50%": .5 * 1100, "Puerto Rico power 50%": .5 * 412, "renewables 30%": .3 * 571, "student housing 30%": .3 * 385, "NHS hospitals 20%": .2 * 643}
s = sum(wk.values()); print({k: round(x) for k, x in wk.items()}, "sum", round(s), "after 21% tax", round(s * .79), "a share", round(s * .79 / SH, 1), "of book", f"{s*.79/5403:.0%}")
oth = .15 * (2866 + 2060 + 1923 + 1384 + 1087 + 984)
print("other six UK water names cut 15%:", round(oth), "after tax a share", round(oth * .75 / SH, 1))
print("statutory money 3,249+1,511+1,170 =", 3249 + 1511 + 1170, " insured debt with interest 449.7B =", round(449700 / (3249 + 1511 + 1170)), "to 1; below-grade par 8.02B =", round(8020 / 5930, 2), "x")
print("recoveries assumed 9M26:", f"{3054/3147:.0%}", " each 5 points short =", round(.05 * 3147))

print("== 7. Price steps")
run("old file: ROE 8%, keep 90%, exit 0.7, growth 3%", BOOK, .08, .9, .7, .03, .30)
run("normal return 4% (EPS 4.92), all paid out, no growth", BOOK, .04, 0, .7, .0, .30)
run("exit 0.55x", BOOK, .04, 0, .55, .0, .30)
run("margin 35% = BASE", BOOK, .04, 0, .55, .0, .35)
after = round(BOOK - cut * .75 / SH, 2)
run("bear: AGO pays the 40% Thames cut, weak years", after, round(bear / after, 4), 0, .45, .0)
run("bull: few losses, funds do well", BOOK, round(bull / BOOK, 4), 0, .70, .0)
run("base with 30% margin", BOOK, .04, 0, .55, .0, .30)
run("base at 5.5% return", BOOK, .055, 0, .55, .0)

print("== 8. Price to book at year end (Webull closes, unadjusted ones from the company's reports not used)")
px = {2016: 31.54, 2017: 28.69, 2018: 32.98, 2019: 42.92, 2020: 28.35, 2021: 46.02, 2022: 58.08, 2023: 71.16, 2024: 86.88, 2025: 88.13}
back, f = {}, 1.0
for y in range(2025, 2015, -1):     # Webull lowers old closes for dividends paid since; undo it roughly
    f *= 1 + (1.52 if y == 2025 else dps[y + 1]) / (px.get(y + 1, 75) if y < 2025 else 78)
    back[y] = px[y] * f / bk[y]
print({y: round(back[y], 2) for y in sorted(back)}, "average", round(sum(back.values()) / 10, 2), "now", round(PRICE / BOOK, 2))
print("Webull total return, end 2015 to Dec 24 2026:", f"{(65.98/21.66)**(1/10.98)-1:.1%} a year")

#!/usr/bin/env python3
"""ANIP fair value, 2026-12-29. US$ millions. Each part of the company is valued by itself, then added up.
Profits are after stock pay and before the write-off of purchased drug rights; the money that replaces
fading products is charged every year. Run: python3 cases_2026-12-29.py"""
TAX, DISC, YEARS = 0.27, 0.10, 10
SHARES = 23.1                       # 22.7M outstanding (Oct 29, 2026) + unvested stock; notes convert at $74.11, hedged to $114.02
DEBT = 616.9 + 300.0                # bank loan 300.6 and notes 316.3 at Sep 30, plus the new Egetis loan
CASH = 420.8 + 300.0 - 540.1 + 126 - 12.5 + 35   # Sep 30 + loan - Egetis price + its cash and voucher money - buybacks + Q4 cash [Inference]
CASH_NEEDED = 60                    # [Guess] to run the business
CGON = 15.6                         # shares held in CG Oncology
CLAIMS = DEBT - (CASH - CASH_NEEDED) - CGON

COR0, COR_PROFIT0 = 490, 95         # Cortrophin 2026 sales (company guide 480-500); profit after Merck royalty and its sales force [Inference]
UP, DOWN = 0.38, 0.45               # share of each extra (lost) dollar of sales that reaches profit: ~40% goes to Merck, ~8% to make it, rest selling
BRANDS0, EYE0 = 32, 18              # 2026 profit, older brands and Iluvien [Inference]
GEN0 = 153                          # generics and other, 2026
CORP0 = 122                         # head office, plant wear and tear
BUY_IN = 18                         # a year: purchased product rights and plant spending above wear and tear
HARM0 = 38                          # Harmony royalty a year until pitolisant copies, January 2030

def value(cor, g_gen, g_brand, eye, em_peak, em_margin, harm_end, corp_g, term, disc=DISC, detail=False):
    """cor: yearly growth of Cortrophin sales, 10 numbers. eye: yearly change. em_peak: Emcitate peak sales."""
    s, pv, f = COR0, 0.0, 0.0
    cp, first = COR_PROFIT0, None
    ramp = [.10, .28, .50, .70, .85, 1.0, 1.0, .85, .60, .45]      # US exclusivity ends about October 2033
    rows = []
    for y in range(1, YEARS + 1):
        new = s * (1 + cor[y - 1]); d = new - s
        cp += d * (UP if d > 0 else DOWN); s = new
        cp = max(cp, 0.10 * s)
        gen = GEN0 * (1 + g_gen) ** y
        br = BRANDS0 * (1 + g_brand) ** y
        ey = EYE0 * (1 + eye) ** y
        em_s = em_peak * ramp[y - 1]
        em = em_s * em_margin - max(0, 45 - 9 * (y - 1)) * (em_margin > 0) - (0 if em_margin > 0 else (45 if y <= 2 else 10 if y == 3 else 0))
        hm = HARM0 if 2026 + y < harm_end else 4
        corp = CORP0 * (1 + corp_g) ** y + BUY_IN
        pre = cp + gen + br + ey + em + hm - corp
        f = pre * (1 - TAX)
        pv += f / (1 + disc) ** y
        rows.append((2026 + y, round(s), round(cp), round(gen), round(em), round(hm), round(pre), round(f)))
    tv = f * (1 + term) / (disc - term)
    ev = pv + tv / (1 + disc) ** YEARS
    eq = max(0.0, ev - CLAIMS)     # owners can't lose more than all of it
    return (ev, eq / SHARES, rows, tv / (1 + disc) ** YEARS / ev) if detail else eq / SHARES

CASES = {   # 2026's last quarter alone runs at ~$159M (guide less nine months), so 2027 starts well above $490M
 "hit: insurers and Medicare squeeze it, as with Acthar 2018-23":
   ([.18, -.05, -.15, -.20, -.18, -.12, -.05, 0, 0, 0], .0, -.10, -.18, 60, 0, 2029, 0.0, 0.0, .25),
 "levels off: growth ends in 2029":
   ([.24, .10, .04, 0, 0, 0, 0, 0, 0, 0], .015, -.07, -.12, 130, .45, 2030, 0.02, 0.005, .40),
 "keeps growing, more slowly each year":
   ([.30, .18, .12, .08, .06, .05, .04, .03, .03, .03], .025, -.05, -.05, 220, .52, 2030, 0.03, 0.02, .25),
 "everything works, Emcitate reaches $300M":
   ([.36, .24, .16, .12, .08, .06, .05, .04, .03, .03], .035, -.04, 0.0, 300, .58, 2030, 0.03, 0.025, .10),
}
if __name__ == "__main__":
    print("claims ahead of shareholders", round(CLAIMS), "| cash after the deal", round(CASH), "| 2026 yearly profit before tax",
          COR_PROFIT0 + BRANDS0 + EYE0 + GEN0 + HARM0 - CORP0)
    tot = 0
    for k, (*a, w) in CASES.items():
        ev, v, rows, tvs = value(*a, detail=True); tot += w * v
        print(f"{k:62s} EV {ev:5.0f}  ${v:6.2f}  weight {w:.0%}  value after 2036: {tvs:.0%}")
        for r in rows[::3]: print("    year, Cortrophin sales, profit, generics, Emcitate, Harmony, pre-tax, after tax", r)
    print(f"weighted ${tot:.2f}; less 30% ${tot*.7:.2f}; less 35% ${tot*.65:.2f}; less 40% ${tot*.6:.2f}")
    for x in (.09, .11): print("weighted at", x, round(sum(w * value(*a, disc=x) for (*a, w) in CASES.values()), 1))
    def tot2(ch):
        s = 0
        for (*a, w) in CASES.values():
            a = list(a); ch(a); s += w * value(*a)
        return round(s, 1)
    print("Emcitate worth nothing in every case", tot2(lambda a: a.__setitem__(slice(4, 6), [0, 0])))
    print("generics growth 2 points lower / higher", tot2(lambda a: a.__setitem__(1, a[1] - .02)), tot2(lambda a: a.__setitem__(1, a[1] + .02)))
    print("Cortrophin growth 3 points lower / higher in 2027-31", *[tot2(lambda a: a.__setitem__(0, [g + d if i < 5 else g for i, g in enumerate(a[0])])) for d in (-.03, .03)])
    v = [value(*a) for (*a, w) in CASES.values()]
    print("weights 15/40/30/15", round(sum(x * y for x, y in zip(v, (.15, .4, .3, .15))), 1), " 35/40/20/5", round(sum(x * y for x, y in zip(v, (.35, .4, .2, .05))), 1))
    def irr(price):
        lo, hi = .04, .30
        for _ in range(60):
            m = (lo + hi) / 2
            if sum(w * value(*a, disc=m) for (*a, w) in CASES.values()) > price: lo = m
            else: hi = m
        return lo
    print("yearly return at 78.55 on the weighted cases: %.1f%%" % (100 * irr(78.55)))

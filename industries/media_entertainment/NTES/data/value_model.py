"""NetEase (NTES) value model, 2026-12-25. RMB millions in, USD per ADS out. Run: python3 value_model.py
Year-by-year check of the return, because tools/valuation.py counts all spare cash as received on day one."""
FX = 6.704                       # yuan per dollar, Dec 24, 2026 central rate
PRICE = 112.54                   # Dec 24, 2026 close

# --- shares, millions of ADS (1 ADS = 5 ordinary shares)
OUT = 3200.66 / 5                # Dec 23, 2026 share return, without treasury shares
RSU = 9.0                        # share awards still to be handed out: ~10.2M at end 2025, less a year of vesting, plus new ones [Inference]
SH = OUT + RSU

# --- cash at Sep 30, 2026 (RMB M)
GROSS = 14333 + 100907 + 260 + 67398   # cash, time deposits, long time deposits, short-term investments; NOT the 4,198 that belongs to NetEase Pay users
LOANS, AHEAD = 11877, 20213            # bank loans; paid ahead by players (service still owed)
DIV_DEC = .585 * OUT * FX              # dividend declared in November, paid in December
SPARE = (GROSS - LOANS - AHEAD - DIV_DEC) / FX          # $M
USD_PART = 11000                 # $M in dollars: 11.8B at end 2025 [Fact], less a cut for 2026 payouts above what came in [Guess]
STAKES = (18460 - 2954) / FX     # stakes at end 2025 less the Q2 2026 loss [Inference]
MINOR = 620 / FX                 # outside owners' yearly profit (Cloud Music, Youdao), last 12 months

LTM = 8319 + 12657 + 12089 + 9428      # operating profit, last 12 months to Sep 30, 2026
Q3X4 = 9428 * 4

def dcf(oe, g1, g2, gt, r=0.10):
    pv = 0
    for t in range(1, 11):
        oe *= 1 + (g1 if t <= 5 else g2)
        pv += oe / (1 + r) ** t
    return pv + oe * (1 + gt) / (r - gt) / (1 + r) ** 10

def case(name, op=40000, tax=.19, g1=.04, g2=.03, gt=.02, mult=11, usd=.9, cny=.7, stakes=.6, ahead=1.0, payout=2400, price=PRICE, show=True):
    oe0 = op * (1 - tax) / FX
    spare = SPARE + AHEAD * (1 - ahead) / FX
    share = (USD_PART * usd + (spare - USD_PART) * cny) / spare
    other = STAKES * stakes - MINOR * 11
    value = (dcf(oe0, g1, g2, gt) + spare * share + other) / SH
    oe, c = oe0, spare
    for _ in range(5):
        oe *= 1 + g1
        c += oe + c * .025 * .8 - payout               # 2.5% interest, taxed
    end = oe * mult + c * share + other
    pv = lambda r: sum(payout / (1 + r) ** t for t in range(1, 6)) + end / (1 + r) ** 5
    lo, hi = -.5, 1.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if pv(mid) > price * SH else (lo, mid)
    p20 = pv(.20) / SH
    if show:
        print(f"{name:44} op {op:6.0f} OE ${oe0:5.0f}m cash@{share:3.0%} value ${value:6.2f} -40% ${value*.6:6.2f} 20%/yr ${p20:6.2f} BUY ${min(value*.6, p20):6.2f} return at ${price} {lo:5.1%}")
    return dict(oe=oe0, share=share, other=other, value=value, p20=p20, ret=lo, buy=min(value * .6, p20), spare=spare)

def bridge():                    # from the Dec 22 look ($88.90) to the new price, one step at a time
    old = lambda op, t, g1, g2, gt, fx: dcf(op * (1 - t) / fx, g1, g2, gt)
    v = [("Old look rebuilt", (old(38000, .17, .05, .03, .03, 7.0) + 25092 - 1697 + 0 - 656) / 640 * .6)]
    v.append(("Dollar at 6.704, normal profit 40B, tax 19%", (old(40000, .19, .05, .03, .03, FX) + (GROSS - LOANS) / FX - 1000 - 656) / 640 * .6))
    v.append(("Stakes added, outside owners at 11x profit, 649M ADS", (old(40000, .19, .05, .03, .03, FX) + (GROSS - LOANS) / FX + STAKES * .6 - MINOR * 11) / SH * .6))
    v.append(("Prepaid money and December dividend off, cash at 80%", (old(40000, .19, .05, .03, .03, FX) + SPARE * .7995 + STAKES * .6 - MINOR * 11) / SH * .6))
    v.append(("Growth 4%, 3%, 2% (was 5%, 3%, 3%)", case("", show=False)["value"] * .6))
    v.append(("20% a year, cash paid out over time, exit 11x", case("", show=False)["buy"]))
    last = None
    for n, x in v:
        print(f"  {n:56} ${x:6.2f}" + (f"  {x-last:+6.2f}" if last else "")); last = x

def pfic(px):                    # cash and investments as a share of total value (market value + what it owes)
    passive = (GROSS + 4198) / FX + STAKES
    owed = (LOANS + AHEAD + 25000) / FX    # loans, paid ahead, and ~25B of other bills and accruals [Inference from the Dec 2025 balance sheet]
    return passive / (px * OUT + owed)

if __name__ == "__main__":
    print(f"ADS out {OUT:.1f}m, full {SH:.1f}m, full value ${SH*PRICE:.0f}m; LTM op {LTM}, Q3 x4 {Q3X4}")
    print(f"gross {GROSS} RMB m = ${GROSS/FX:.0f}m; spare ${SPARE:.0f}m (${SPARE/SH:.2f}/ADS); dollars {USD_PART}, yuan {SPARE-USD_PART:.0f}; stakes ${STAKES:.0f}m; minorities ${MINOR:.0f}m/yr; Dec dividend ${DIV_DEC/FX:.0f}m")
    b = case("Base")
    case("Weak", op=33000, tax=.21, g1=0, g2=0, gt=.01, mult=8, usd=.8, cny=.5, stakes=.3, payout=2200)
    case("Good", op=43500, tax=.18, g1=.07, g2=.05, gt=.03, mult=14, usd=.95, cny=.85, stakes=.8, payout=3000)
    print("-- one change at a time")
    case("Last 12 months as they are", op=LTM); case("Q3 pace all year", op=Q3X4); case("2025 result", op=35835)
    case("Growth 2%", g1=.02, g2=.02); case("Growth 6% then 4%", g1=.06, g2=.04)
    case("Exit 9x", mult=9); case("Exit 12x (old look)", mult=12); case("Exit 14x", mult=14)
    case("Tax 15% (2025)", tax=.15); case("Tax 22%", tax=.22)
    case("All cash at 60%", usd=.6, cny=.6); case("All cash in full", usd=1, cny=1)
    case("Half of prepaid money held back", ahead=.5)
    case("Pays out $4B a year", payout=4000); case("Pays out all earnings plus $2B a year", payout=7400)
    adj = b["spare"] * b["share"] + b["other"]
    print(f"at {PRICE}: (value - counted cash and stakes)/OE = {(SH*PRICE-adj)/b['oe']:.1f}x; all spare cash in full {(SH*PRICE-SPARE-b['other'])/b['oe']:.1f}x")
    bridge()
    print("cash share for the US tax test (line 50%):", {p: f"{pfic(p):.0%}" for p in (112.54, 100, 90, 82, 80, 75, 71)})

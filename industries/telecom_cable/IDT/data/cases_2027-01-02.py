"""IDT fair value, four weighted cases, business by business. USD millions unless noted. Run: python3 cases_2027-01-02.py
Each business: operating profit after stock pay -> tax -> minus what minority owners get -> minus money kept to grow. 10% rate.
Interest on cash is left out, because the free cash is counted on its own. Fiscal years end July 31."""
TAX = 0.265      # 26.8% in FY2026, 24.2% in Q1 FY2027; now paid in cash (22.2 in FY2026, about nothing before)
ROI = 0.40       # each $1 of extra yearly profit needs $2.50 kept: transfer prefunding, equipment, small deals [Guess]
SHARES = 25.2    # 24.85 outstanding Dec 2026 plus stock awards, some worth up to 4 shares each [Guess]
PRICE = 77.71    # close, Dec 31, 2026
# FY2027 operating profit [Inference]: guidance 180 (top of range) less about 24 wear and 8 stock pay = 148; split by Q1 results
S27 = {"NRS": 52, "BOSS Money": 28, "net2phone": 11, "Top-ups": 30, "Calling": 39, "Head office": -13}
OWN = {"NRS": 0.802, "net2phone": 0.90}   # IDT's share if all staff awards vest
OTHER_MIN = 3.0  # other minority holders, mostly the payout company (1.9 in FY2026)
CASH, NEEDED, STAKES = 268.0, 50.0, 5.0   # Oct 31, 2026 (a Saturday: weekly low, weekend payouts already funded), no customer money; 50 stays for holiday peaks [Guess]
NET = CASH - NEEDED + STAKES
B = ("NRS", "BOSS Money", "net2phone", "Top-ups", "Calling", "Head office")
# growth a year FY2028-31, then FY2032-36, for each business in the order of B; growth for good; weight [Guess]
CASES = [("New businesses stall, calling fades fast", ((.03,.02),(-.02,0),(.02,.02),(-.06,-.05),(-.15,-.12),(.02,.02)), .010, .25),
         ("Growth slows step by step",                ((.15,.07),(.10,.06),(.10,.06),(.03,.01),(-.08,-.08),(.03,.03)), .030, .45),
         ("Near today's pace for five years",         ((.20,.09),(.15,.08),(.15,.07),(.05,.03),(-.06,-.06),(.03,.03)), .030, .22),
         ("Everything works",                         ((.26,.12),(.22,.10),(.20,.10),(.08,.04),(-.04,-.05),(.03,.03)), .035, .08)]

def path(g, n=10):
    op, own = [], []
    for y in range(n):
        seg = {k: S27[k] * (1 + a) ** min(y, 4) * (1 + b) ** max(0, y - 4) for k, (a, b) in zip(B, g)}
        op.append(sum(seg.values()))
        own.append(sum(v * (1 - TAX) * OWN.get(k, 1) for k, v in seg.items()) - OTHER_MIN)
    return op, own

def cash(own): return [x - max(0, x - (own[i-1] if i else x)) / ROI for i, x in enumerate(own)]

def value(g, t, r=.10, skip=0):
    own = path(g)[1]; c = cash(own)[skip:]
    return sum(x / (1 + r) ** (i + 1) for i, x in enumerate(c)) + own[-1] * (1 + t) * (1 - t / ROI) / (r - t) / (1 + r) ** len(c)

def share(ev): return (ev + NET) / SHARES
def fair(r=.10): return sum(w * share(value(g, t, r)) for _, g, t, w in CASES)
def irr(g, t): return (share(value(g, t, skip=5) + sum(cash(path(g)[1])[:5])) / PRICE) ** .2 - 1   # cash piles up at no interest

if __name__ == "__main__":
    own = path(CASES[1][1])[1][0]
    print(f"FY2027: operating profit {sum(S27.values())}, owners' cash profit {own:.1f} = ${own/SHARES:.2f} a share; free cash ${NET/SHARES:.2f} a share")
    print(f"business at today's price {PRICE*SHARES-NET:.0f} = {(PRICE*SHARES-NET)/own:.1f}x")
    for n, g, t, w in CASES:
        op, o = path(g)
        print(f"{n:42s} op FY31 {op[4]:.0f} FY36 {op[9]:.0f} | owners FY31 {o[4]:.0f} | x{value(g,t)/own:.1f} | ${share(value(g,t)):.2f} | weight {w:.0%} | return {irr(g,t):+.1%}")
    print(f"weighted return {sum(w*irr(g,t) for _,g,t,w in CASES):+.1%}")
    for r in (.08, .09, .10, .11, .12): print(f"rate {r:.0%}: fair ${fair(r):.2f}, 30% off ${fair(r)*.7:.2f}")
    for k, v in (("NEEDED", 0), ("NEEDED", 100), ("NEEDED", 268), ("TAX", .22), ("ROI", .8), ("ROI", .25), ("SHARES", 24.85)):
        old = globals()[k]; globals()[k] = v; NET = CASH - NEEDED + STAKES; print(k, v, f"${fair():.2f}"); globals()[k] = old; NET = CASH - NEEDED + STAKES
    print("no minority share", end=" "); o, m = dict(OWN), OTHER_MIN; OWN.clear(); OTHER_MIN = 0; print(f"${fair():.2f}"); OWN.update(o); OTHER_MIN = m
    g = CASES[1][1]
    for x in (.05, .10, .15, .20, .25): print(f"middle case, NRS growth {x:.0%}: ${share(value(((x, x/2),)+g[1:], .03)):.2f}")
    for x in (0, -.08, -.15, -.25): print(f"middle case, calling {x:.0%}: ${share(value(g[:4]+((x, x),)+g[5:], .03)):.2f}")
    print(f"middle case, no BOSS Money at all: ${share(value(g, .03)):.2f} ->", end=" ")
    s = S27["BOSS Money"]; S27["BOSS Money"] = 0; print(f"${share(value(g, .03)):.2f}"); S27["BOSS Money"] = s

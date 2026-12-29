"""CCS weak / middle / good cases, sensitivities, slump table and the walk from the old price.
Run: python3 data/cases.py   ($ millions). Same method as MTH/data/cases.py, so the two can be compared."""
import copy, pathlib, sys
here = pathlib.Path(__file__).resolve(); sys.path.insert(0, str(here.parents[4] / "tools"))
import valuation as v
base = v.load(here.parents[1] / "valuation.yaml")
EQUITY, NOTES, OTHER = 2561.0, 1000.0, 129.5 + 44.1 + 456.0 + 160.2   # face value; 160.2 = HistoryMaker, bought 7 Oct 2026 from the bank line
CASH, OPCASH, SH = 86.1 + 33.7, 100.0, 28.6                           # 33.7 = sale money still with the closing agents
RENTALS = .9 * 241.7                                                  # three rental buildings at 90% of cost [Guess]; their loans are in OTHER
INV = 3744.0 + 160.2                                                  # land and houses, 30 Sep 2026, plus HistoryMaker
CAP = EQUITY + NOTES + OTHER - (CASH - OPCASH) - RENTALS              # money tied up in home building
TAX, INT = .25, .020                                                  # interest now being paid, % of home sales (1.8% is in cost today and still rising)

def profit(homes, price, gm, sga, fs=22, other=3):
    rev = homes * price / 1000
    return rev, (rev * (gm + INT - sga) + fs + other) * (1 - TAX), (rev * (gm - sga) + fs + other) * (1 - TAX)

def land(rev, nopat, g, target=.86, slow=(120, 60)):
    """See MTH/data/cases.py. target = dollars of land and houses per dollar of home sales after five years
    (1.04 now, 0.86 at the end of 2025, 0.82 on average 2015-25)."""
    later = CAP + target * rev * (1 + g) ** 5 - INV
    keep = g / (nopat * (1 + g) ** 5 / later)
    change = (target * rev * (1 + g) ** 5 - INV) / 5
    saved = sum((keep * nopat * (1 + g) ** t - change) / 1.1 ** t for t in range(1, 6))
    return keep, saved - sum(x / 1.1 ** t for t, x in enumerate(slow, 1)), nopat * (1 + g) ** 5 / later

def run(name, nopat, keep, extra=0, growth=.03, exitx=9, **k):
    d = copy.deepcopy(base); a = d["assumptions"]
    a.update(normalized_owner_earnings=nopat*(1-keep), growth_1_5=growth, growth_6_10=growth, payout_ratio=1.0, exit_ev_oe=exitx/(1-keep))
    d["balance_sheet"].update(non_operating_assets=extra + RENTALS, long_term_debt=NOTES, short_term_debt=OTHER, cash=CASH, operating_cash_needed=OPCASH)
    d["market"]["diluted_shares_m"] = SH
    for x, y in k.items():
        (a if x in a else d["balance_sheet"] if x in d["balance_sheet"] else d["market"])[x] = y
    r, _ = v.value_operating(d)
    print(f"{name:56s} fair {r['intrinsic_value']:6.2f}  buy {r['buy_price']:6.2f}  return {(r['expected_return_at_price'] or 0)*100:5.1f}%  kept {keep:.2f}  one-time {extra:.0f}")
    return r

def owner(net, g, pe, k_e, debt_share=.40, extra=0):
    """Cross-check from the owners' side: profit after interest, growth paid 60% by owners and 40% by new debt, sold at pe after five years."""
    new = g * (1 - debt_share) * CAP
    flows = sum((net * (1 + g) ** t - new * (1 + g) ** (t - 1)) / (1 + k_e) ** t for t in range(1, 6))
    return (flows + pe * net * (1 + g) ** 5 / (1 + k_e) ** 5 + extra) / SH

CASES = {"Weak": (9800, 350, .170, .135, .01, 8, .95, (40, 20)), "Middle": (10500, 360, .187, .129, .03, 9, .86, (120, 60)), "Good": (12000, 375, .215, .122, .035, 10, .84, (260, 130))}
if __name__ == "__main__":
    out = {}
    print("money in the business %.0f, debt %.0f, debt to capital %.1f%%" % (CAP, NOTES + OTHER, 100*(NOTES+OTHER)/(NOTES+OTHER+EQUITY)))
    for n, (h, p, gm, sga, g, x, tgt, slow) in CASES.items():
        rev, nopat, net = profit(h, p, gm, sga); k, e, roc5 = land(rev, nopat, g, tgt, slow); out[n] = (nopat, k, e, g, x)
        print(f"{n}: sales {rev:.0f} net {net:.0f} (${net/SH:.2f}/share, {net/rev*100:.1f}% of sales, ${net/(1-TAX)/h*1000:.1f}k a home pre-tax, {net/EQUITY*100:.1f}% on equity) before interest {nopat:.0f} = {nopat/CAP*100:.1f}% on {CAP:.0f}, {roc5*100:.1f}% in year 5; growth takes {k:.2f}; one-time {e:.0f}")
    print()
    for n, (nopat, k, e, g, x) in out.items(): run(n, nopat, k, e, g, x, **({"terminal_growth": .01} if n == "Weak" else {}))
    B, K, X = out["Middle"][:3]; R = 10500*.36; NET = profit(10500, 360, .187, .129)[2]
    print("--- middle case, one change at a time")
    for t in (.80, .82, .90, 1.0): k, e, _ = land(R, B, .03, t); run(f"Land and houses fall to {t:.2f} of sales", B, k, e)
    k, e, _ = land(R, B, .03, slow=(0, 0)); run("No slow start", B, k, e)
    for gm in (.165, .175, .18, .192, .197, .207):
        r2, n2, e2 = profit(10500, 360, gm, .129); k, e, _ = land(r2, n2, .03); run(f"Home margin {gm*100:.1f}% (${e2/SH:.2f} a share)", n2, k, e)
    for sg in (.12, .125, .139): r2, n2, e2 = profit(10500, 360, .187, sg); k, e, _ = land(r2, n2, .03); run(f"Overhead {sg*100:.1f}% (${e2/SH:.2f} a share)", n2, k, e)
    for x in (8, 10): run(f"Exit {x}x", B, K, X, exitx=x)
    k, e, _ = land(R, B, 0.0); run("No growth", B, k, e, 0.0, terminal_growth=0.0)
    for r in (.10, .09, .085): run(f"Discount {r}", B, K, X, discount_rate=r)
    run("Margin of safety 30%", B, K, X, margin_of_safety=.30); run("Margin of safety 35%", B, K, X, margin_of_safety=.35)
    print("--- owners' side (profit after interest)")
    for pe, ke in ((8, .12), (8, .13), (8, .14), (7, .13), (9, .13)): print(f"  P/E {pe} at exit, {ke:.0%} a year: ${owner(NET, .03, pe, ke, extra=-159):.2f}")
    print("--- slump: write-down of land and houses, after tax, off book of", round(EQUITY/28.265, 2))
    for w in (.10, .20, .25, .40, .58):
        hit = INV*w*(1-TAX); print(f"  {w:.0%}: -{hit/28.265:5.2f} a share, book {(EQUITY-hit)/28.265:5.2f}; debt to capital {(NOTES+OTHER)/(NOTES+OTHER+EQUITY-hit):.0%}")
    print("--- walk from the old study")
    st = dict(nopat=240, keep=.10, extra=-RENTALS, exitx=8.1, long_term_debt=1492, short_term_debt=0, diluted_shares_m=28.6, cash=86, operating_cash_needed=50, discount_rate=.10)
    d = dict(st, keep=0, payout_ratio=.9, exit_ev_oe=9, exitx=9); run("Old study (240, 90% paid out)", **d)
    st.update(keep=0)
    for lab, ch in (("profit before interest %.0f" % B, dict(nopat=B)), ("growth pays for land; extra land used up; slow start", dict(keep=K, extra=X - RENTALS, exitx=9)),
                    ("loans on rentals, other loans, HistoryMaker; cash", dict(long_term_debt=NOTES, short_term_debt=OTHER, cash=CASH, operating_cash_needed=OPCASH)),
                    ("rental buildings at 90% of cost", dict(extra=X)), ("9.4% on the whole company, not 10%", dict(discount_rate=.094))):
        st.update(ch); run("  " + lab, **st)
    print("--- year-end multiples")
    ye = {2015: (17.71, 21.30, 390.2, 39.9, 10.1, .34), 2016: (21.00, 21.62, 454, 49.5, 19.5, .33), 2017: (31.10, 29.50, 776, 50.3, 32.9, .40), 2018: (17.26, 30.16, 987, 96.5, 48.7, .25), 2019: (27.35, 33.07, 965, 113.0, 61.2, .15), 2020: (43.78, 33.35, 895, 206.2, 72.0, .237), 2021: (81.79, 33.76, 999, 498.5, 66.8, .222)}
    for y, (p, n, d, ni, i, t) in ye.items(): print(y, "P/E %.1f  (value+debt)/profit before interest %.1f" % (p*n/ni, (p*n+d)/(ni+i*(1-t))))

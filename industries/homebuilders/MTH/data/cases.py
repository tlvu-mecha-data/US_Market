"""MTH weak / middle / good cases, sensitivities, slump table and the walk from the old price.
Run: python3 data/cases.py   ($ millions; shares split-adjusted for the 2-for-1 of 2 Jan 2025)"""
import copy, pathlib, sys
here = pathlib.Path(__file__).resolve(); sys.path.insert(0, str(here.parents[4] / "tools"))
import valuation as v
base = v.load(here.parents[1] / "valuation.yaml")
EQUITY, NOTES, OTHER, CASH, OPCASH, SH = 5044.4, 1825, 102, 677.5, 200, 64.9
CAP = EQUITY + NOTES + OTHER - (CASH - OPCASH)      # money tied up in the business
INV = 6014.5                                        # land and houses, 30 Sep 2026
TAX = .24

def profit(homes, price, gm, sga, fs=18, other=5):
    """after tax, before all debt interest. gm = home margin after the ~1.1% of sales of interest that sits inside cost"""
    rev = homes * price / 1000
    pre = rev * (gm + .011 - sga) + fs + other
    net = (rev * (gm - sga) + fs + other - 5) * (1 - TAX)
    return rev, pre * (1 - TAX), net

def land(rev, nopat, g, target=.90, slow=(99, 50)):
    """Money for land and houses. target = dollars of land and houses per dollar of sales after five years
    (1.19 now, 0.90 in 2024, 0.80 on average in 2015-25; 0.90 fits the company's goal of 4-5 years of lots).
    Returns the share of profit growth takes in a steady state, and a one-time sum today: what five years of using up
    extra land saves, less the slow start (2027 at about the last 12 months' profit, 2028 halfway)."""
    later = CAP + target * rev * (1 + g) ** 5 - INV
    keep = g / (nopat * (1 + g) ** 5 / later)
    change = (target * rev * (1 + g) ** 5 - INV) / 5
    saved = sum((keep * nopat * (1 + g) ** t - change) / 1.1 ** t for t in range(1, 6))
    return keep, saved - sum(x / 1.1 ** t for t, x in enumerate(slow, 1)), nopat * (1 + g) ** 5 / later

def run(name, nopat, keep, extra=0, growth=.03, exitx=9, **k):
    d = copy.deepcopy(base); a = d["assumptions"]
    a.update(normalized_owner_earnings=nopat*(1-keep), growth_1_5=growth, growth_6_10=k.pop("g2", growth), payout_ratio=1.0, exit_ev_oe=exitx/(1-keep))
    d["balance_sheet"].update(non_operating_assets=extra, long_term_debt=NOTES, short_term_debt=OTHER, cash=CASH, operating_cash_needed=OPCASH)
    d["market"]["diluted_shares_m"] = SH
    for x, y in k.items():
        (a if x in a else d["balance_sheet"] if x in d["balance_sheet"] else d["market"])[x] = y
    r, _ = v.value_operating(d)
    print(f"{name:52s} fair {r['intrinsic_value']:6.2f}  buy {r['buy_price']:6.2f}  return {r['expected_return_at_price']*100:5.1f}%  kept {keep:.2f}  one-time {extra:.0f}")
    return r

if __name__ == "__main__":
    cases = {"Weak": (12500, 365, .175, .112, .01, 8, 1.10, (0, 0)), "Middle": (14000, 375, .195, .107, .03, 9, .90, (99, 50)), "Good": (15500, 390, .225, .103, .035, 10, .85, (320, 160))}
    out = {}
    for n, (h, p, gm, sga, g, x, tgt, slow) in cases.items():
        rev, nopat, net = profit(h, p, gm, sga); k, e, roc5 = land(rev, nopat, g, tgt, slow)
        out[n] = (nopat, k, e, g, x)
        print(f"{n}: sales {rev:.0f} net {net:.0f} (${net/SH:.2f}/share, {net/rev*100:.1f}% of sales, {net/EQUITY*100:.1f}% on equity) before interest {nopat:.0f} = {nopat/CAP*100:.1f}% on {CAP:.0f}, {roc5*100:.1f}% in year 5; growth takes {k:.2f}; one-time {e:.0f}")
    print()
    for n, (nopat, k, e, g, x) in out.items():
        run(n, nopat, k, e, g, x, **({"terminal_growth": .01} if n == "Weak" else {}))
    B, K, X = out["Middle"][:3]
    print("--- middle case, one change at a time")
    R = 14000 * .375
    for t in (.80, 1.0, 1.1): k, e, _ = land(R, B, .03, t); run(f"Land and houses fall to {t:.2f} of sales", B, k, e)
    k, e, _ = land(R, B, .03, slow=(0, 0)); run("No slow start: normal profit from 2027", B, k, e)
    for gm in (.175, .185, .192, .205, .215, .23):
        r2, n2, e2 = profit(14000, 375, gm, .107); k, e, _ = land(r2, n2, .03); run(f"Home margin {gm*100:.1f}% (${e2/SH:.2f} a share)", n2, k, e)
    print(f"  (normal year one {B*1.03:.0f}, last 12 months at 17.9% margin {profit(13634, 371.5, .179, .1089, 14, 5)[1]:.0f}, 2015-19 margin less today's interest 19.2%)")
    run("Exit 8x", B, K, X, exitx=8); run("Exit 10x", B, K, X, exitx=10)
    k, e, _ = land(R, B, 0.0); run("No growth", B, k, e, 0.0, terminal_growth=0.0)
    run("Discount 9%", B, K, X, discount_rate=.09)
    run("Margin of safety 35%", B, K, X, margin_of_safety=.35)
    r3, n3, e3 = profit(13634, 371.5, .184, .1089, 14, 15); k, e, _ = land(r3, n3, .02, slow=(0, 0)); run(f"Last 12 months for good, no write-offs (${e3/SH:.2f})", n3, k, e, .02)
    print("--- slump: write-down of land and houses, after tax, off book of", round(EQUITY/64.42, 2))
    for w in (.10, .25, .40, .58):
        hit = INV * w * (1-TAX) / 64.42; print(f"  {w:.0%}: -{hit:5.2f} a share, book {EQUITY/64.42-hit:5.2f}; debt to capital {1867/(1867+EQUITY-INV*w*(1-TAX)):.0%}")
    print("--- walk from the old study")
    st = dict(nopat=480, keep=.10, extra=64, exitx=10, long_term_debt=1852, short_term_debt=0, diluted_shares_m=64.6, cash=677)
    d = copy.deepcopy(st); d.update(keep=0); run("Old study (full 480, 90% paid out)", **d)
    st["keep"] = 0
    for lab, ch in (("normal profit $413M, not $480M", dict(nopat=B)), ("growth pays for land; extra land; slow start", dict(keep=K, extra=X + 64)), ("exit 9x, not 10x", dict(exitx=9)),
                    ("land partnerships not spare", dict(extra=X)), ("notes at face, loans, land financing, shares", dict(long_term_debt=NOTES, short_term_debt=OTHER, diluted_shares_m=SH, cash=CASH))):
        st.update(ch); run("  " + lab, **st)

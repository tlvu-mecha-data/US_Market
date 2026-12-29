"""SDHC weak / middle / good cases, sensitivities, deposit-loss table and the walk from the old price.
Run: python3 data/cases.py   ($ millions; every share and founder unit counted, plus unvested staff shares)"""
import copy, pathlib, sys
here = pathlib.Path(__file__).resolve(); sys.path.insert(0, str(here.parents[4] / "tools"))
import valuation as v
base = v.load(here.parents[1] / "valuation.yaml")
EQUITY, NOTES, OTHER, CASH, OPCASH, SH = 436.7, 101.4, 14.5 + 9.4, 5.9, 20, 51.8   # OTHER = lots sold but to be bought back 14.5, tax deal with founders 9.4
CAP = EQUITY + NOTES + 14.5                         # money tied up in the business (cash is all needed)
INV = 386.5 + 140.6                                 # lots, houses and lot deposits, 30 Sep 2026
TAX = .255                                          # company's own full-tax rate: 24.6% in 2025, 27.2% in 2026
INTC = .0035                                        # interest inside building costs, share of sales (9M 2026)

def profit(homes, price, gm, sga, jv=2.2, intexp=2.3):
    """after tax as if every unit were taxed. gm = home margin after interest inside cost and normal write-offs"""
    rev = homes * price / 1000
    return rev, (rev * (gm + INTC - sga) + jv) * (1 - TAX), (rev * (gm - sga) + jv - intexp) * (1 - TAX)

def land(rev, nopat, g, target=.45, slow=(26, 13)):
    """target = dollars of lots, houses and deposits per dollar of sales after five years (0.53 now, 0.45 end 2025, 0.39 end 2024).
    Returns share of profit that growth takes, and a one-time sum today (stock used up, less the slow start in 2027-28)."""
    later = CAP + target * rev * (1 + g) ** 5 - INV
    roc = nopat * (1 + g) ** 5 / later; keep = g / roc
    change = (target * rev * (1 + g) ** 5 - INV) / 5
    saved = sum((keep * nopat * (1 + g) ** t - change) / 1.1 ** t for t in range(1, 6))
    return keep, saved - sum(x / 1.1 ** t for t, x in enumerate(slow, 1)), roc

def run(name, nopat, keep, extra=0, growth=.03, exitx=9, **k):
    d = copy.deepcopy(base); a = d["assumptions"]
    a.update(normalized_owner_earnings=nopat*(1-keep), growth_1_5=growth, growth_6_10=k.pop("g2", growth), payout_ratio=1.0, exit_ev_oe=exitx/(1-keep))
    d["balance_sheet"].update(non_operating_assets=extra, long_term_debt=NOTES, short_term_debt=OTHER, cash=CASH, operating_cash_needed=OPCASH)
    d["market"]["diluted_shares_m"] = SH
    for x, y in k.items():
        (a if x in a else d["balance_sheet"] if x in d["balance_sheet"] else d["market"])[x] = y
    r, _ = v.value_operating(d)
    print(f"{name:58s} fair {r['intrinsic_value']:6.2f}  buy {r['buy_price']:6.2f}  return {r['expected_return_at_price']*100:5.1f}%  kept {keep:.2f}  one-time {extra:.0f}")
    return r

if __name__ == "__main__":
    cases = {"Weak": (3200, 312, .170, .148, .01, 8, .48, (15, 8)), "Middle": (3500, 320, .195, .140, .03, 9, .45, (26, 13)), "Good": (4000, 335, .225, .130, .04, 10, .42, (50, 25))}
    out = {}
    for n, (h, p, gm, sga, g, x, tgt, slow) in cases.items():
        rev, nopat, net = profit(h, p, gm, sga); k, e, roc5 = land(rev, nopat, g, tgt, slow)
        out[n] = (nopat, k, e, g, x)
        print(f"{n}: sales {rev:.0f} pretax {net/(1-TAX):.1f} net {net:.1f} (${net/SH:.2f}/share, {net/rev*100:.1f}% of sales, {net/EQUITY*100:.1f}% on equity) before interest {nopat:.1f} = {nopat/CAP*100:.1f}% on {CAP:.0f}, {roc5*100:.1f}% in year 5; growth takes {k:.3f}; one-time {e:.1f}; owner earnings {nopat*(1-k):.2f}; exit {x/(1-k):.2f}")
    print()
    for n, (nopat, k, e, g, x) in out.items():
        run(n, nopat, k, e, g, x, **({"terminal_growth": .01} if n == "Weak" else {}))
    B, K, X = out["Middle"][:3]; R = 3500 * .320
    print("--- middle case, one change at a time")
    for gm in (.165, .175, .185, .205, .215, .225):
        r2, n2, e2 = profit(3500, 320, gm, .140); k, e, _ = land(r2, n2, .03); run(f"Home margin {gm*100:.1f}% (${e2/SH:.2f} a share)", n2, k, e)
    for sg in (.130, .150, .154):
        r2, n2, e2 = profit(3500, 320, .195, sg); k, e, _ = land(r2, n2, .03); run(f"Overhead {sg*100:.1f}% of sales (${e2/SH:.2f})", n2, k, e)
    for t in (.35, .39, .53): k, e, _ = land(R, B, .03, t); run(f"Lots, houses, deposits at {t:.2f} of sales", B, k, e)
    k, e, _ = land(R, B, .03, slow=(0, 0)); run("No slow start: normal profit from 2027", B, k, e)
    k, e, _ = land(R, B, 0.0); run("No growth", B, k, e, 0.0, terminal_growth=0.0)
    k, e, _ = land(R, B, .06); run("Growth 6% then 3%", B, k, e, .06, g2=.03)
    run("Exit 8x", B, K, X, exitx=8); run("Exit 10x", B, K, X, exitx=10)
    run("Discount 9%", B, K, X, discount_rate=.09); run("Discount 12%", B, K, X, discount_rate=.12); run("Margin of safety 30%", B, K, X, margin_of_safety=.30)
    r3, n3, e3 = profit(3074, 326, .197, .1538); k, e, _ = land(r3, n3, .03, slow=(0, 0)); run(f"No normal year: 3,074 homes, 19.7% margin, today's overhead (${e3/SH:.2f})", n3, k, e)
    print("--- if it walks away from lots: after-tax loss off book of", round(EQUITY/50.81, 2), "a share; deposits 142.3 + fees 55.4 = 197.7")
    for lab, w in (("a quarter of deposits", 142.3*.25), ("half of deposits", 142.3*.5), ("half, with fees", 197.7*.5), ("all deposits and fees", 197.7), ("all, plus 20% of houses and lots", 197.7+386.5*.2)):
        hit = w*(1-TAX)/50.81; e2 = EQUITY-w*(1-TAX); print(f"  {lab:34s} ${w:5.0f}M  -{hit:4.2f} a share, book {EQUITY/50.81-hit:4.2f}; debt to capital {NOTES/(NOTES+e2):.0%}; equity {e2:.0f}, less goodwill and tax asset {e2-25.7-9.7:.0f} vs lender floor ~290")
    print("--- walk from the old study")
    st = dict(nopat=45, keep=.10, extra=0, exitx=9, growth=.04, g2=.03, long_term_debt=101, short_term_debt=0, diluted_shares_m=50.8, cash=6)
    d = copy.deepcopy(st); d["keep"] = 0; run("Old study (45, 90% paid out)", **d)
    st["keep"] = 0
    for lab, ch in (("normal profit built from homes", dict(nopat=B)), ("growth pays for lots; slow start", dict(keep=K, extra=X, growth=.03)),
                    ("lots to buy back, tax deal, exact debt", dict(long_term_debt=NOTES, short_term_debt=OTHER, cash=CASH)), ("unvested staff shares", dict(diluted_shares_m=SH))):
        st.update(ch); run("  " + lab, **st)

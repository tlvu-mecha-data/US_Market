"""ODC value cases, 2026-12-30. USD millions. Facts: 10-Ks FY2015-26, 10-Q Q1 FY2027 (Oct 31, 2026), Webull. Case assumptions are ours."""
SH, PRICE = 14.5, 67.59            # 10.22M Common + 4.20M Class B (unvested stock included) + a little for new grants
CASH, OPCASH = 74.3, 10.0
CLAIMS = 38.9 + 15.0 + 5.8 + 1.6 + 6.1   # notes, leases, mine/landfill closing, retiree health, deferred pay
SPARE = CASH - OPCASH
TAX = .20
def ev(nopat, roi, g1, g2, gt=.03, r=.10):
    """Each year's growth g uses up g/roi of the after-tax operating profit; only the rest reaches owners."""
    pv = 0
    n = nopat
    for i in range(1, 11):
        g = g1 if i <= 5 else g2
        n *= 1 + g; pv += n * (1 - g / roi) / (1 + r) ** i
    return pv + n * (1 + gt) * (1 - gt / roi) / (r - gt) / (1 + r) ** 10
def value(op, roi, g1, g2, cw, r=.10):
    e = ev(op * (1 - TAX), roi, g1, g2, r=r)
    return e, (e + cw * SPARE - CLAIMS) / SH
print("claims", round(CLAIMS, 1), "spare cash", SPARE)
CASES = [("weak", 42, .15, .035, .03, .5, 13), ("base", 62, .25, .05, .04, .7, 14.5), ("good", 75, .30, .07, .05, 1.0, 17)]   # last: price to after-tax operating profit in year 5
for n, op, roi, g1, g2, cw, m in CASES:
    np_ = op * (1 - TAX); e, v = value(op, roi, g1, g2, cw)
    paid = sum(np_ * (1 + g1) ** i * (1 - g1 / roi) for i in range(1, 6))
    f = (np_ * (1 + g1) ** 5 * m + SPARE + paid - CLAIMS) / SH
    print(f"{n}: op {op} after tax {np_:.1f} (${np_/SH:.2f}/sh) free first year {np_*(1-g1/roi):.1f} (${np_*(1-g1/roi)/SH:.2f}) business {e:.0f} = {e/op:.1f}x op, {e/np_:.1f}x after tax | ${v:.2f} | yr5 ${f:.0f} return {(f/PRICE)**.2-1:.1%}")
B = (62, .25, .05, .04, .7)
print("base:", value(*B)[1], "| growth free, cash full (old way)", value(62, 1e9, .05, .04, 1.0)[1], "| cash full", value(62,.25,.05,.04,1.0)[1], "| 9% rate", value(*B, r=.09)[1], "| op 68", value(68,.25,.05,.04,.7)[1], "| 1 pt margin", (value(67,.25,.05,.04,.7)[1]-value(*B)[1]), "| ROI 15%", value(62,.15,.05,.04,.7)[1], "| growth 7/5", value(62,.25,.07,.05,.7)[1])
print("lose renewable diesel: op -8 ->", value(54,.25,.05,.04,.7)[1])
print("buy", round(value(*B)[1],2), round(value(*B)[1]*.7,2))
for y,(e,d,c,n) in {2017:(126.0,12.2,32.7,15.2*.8),2026:(297.7,38.9,73.7,62*.8)}.items(): print(y,"money in the business",e+d-c,"after-tax op",n)
print("each $1/ton of price not covered: ~$0.81M")
# past multiples at Jul 31 year-ends (split-adjusted price, all shares)
H = {2017:(16.43,14.3,12.2-32.7,15.2),2018:(17.22,14.3,9.2-19.9,14.7),2019:(14.83,14.5,6.1-21.9,10.4),2020:(14.99,14.3,9.8-40.9,11.8),2021:(15.79,14.3,8.9-24.6,13.0),2022:(13.84,14.0,32.8-16.3,4.8),2023:(29.81,14.2,31.8-31.8,36.4),2024:(31.46,14.5,50.8-23.5,51.6),2025:(55.40,14.6,39.8-50.5,68.2),2026:(98.65,14.4,38.9-73.7,68.0)}
NI = {2017:10.8,2018:8.2,2019:12.6,2020:18.9,2021:11.1,2022:5.7,2023:29.6,2024:39.4,2025:54.0,2026:57.0}
for y,(p,s,nd,op) in H.items(): print(y, f"P/E {p*s/NI[y]:.1f}  EV/op {(p*s+nd)/op:.1f}")
mc = PRICE*14.42; print("now: mcap", mc, "P/E ttm", mc/55.1, "EV/op ttm", (mc+38.9-74.3)/68.15)
# kept money
div = dict(zip(range(2017,2027),[5.9,6.2,6.7,7.0,7.2,7.4,7.4,7.8,8.4,10.4])); bb = dict(zip(range(2017,2027),[.1,.2,.1,5.5,3.1,11.8,1.1,2.8,2.3,12.6]))
for a in (2017,2019,2020,2021):
    k = sum(NI[y]-div[y]-bb[y] for y in range(a,2026)); k2 = sum(NI[y]-div[y] for y in range(a,2026))
    print(f"kept {a}-25: {k:.0f}; per $: reported {(57-NI[a])/k:.2f}, normal 49 {(49-NI[a])/k:.2f}; dividends only {k2:.0f} {(49-NI[a])/k2:.2f}")
print("10y payout", (sum(div.values())+sum(bb.values()))/sum(NI.values()), sum(NI.values()), sum(div.values()), sum(bb.values()))
cfo=[26.9,10.6,26.7,42.5,13.6,9.0,49.8,60.3,80.2,80.1]; cx=[14.8,15.1,15.0,14.7,18.8,22.0,24.4,32.0,32.6,34.2]; da=[12.8,12.8,13.3,13.9,14.2,13.5,15.5,19.3,22.0,23.2]
print("10y CFO", sum(cfo), "capex", sum(cx), "D&A", sum(da), "last5 capex/D&A", sum(cx[5:]), sum(da[5:]))

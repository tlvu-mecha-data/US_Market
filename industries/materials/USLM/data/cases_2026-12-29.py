"""USLM value cases, 2026-12-29. USD millions. Facts: 10-K FY2025, 10-Q Q3 2026, Webull; case assumptions are ours.
SH, CASH, OPCASH, PRICE = 28.83, 439.2, 20.0, 102.00   # 28.78 diluted + a little for yearly share grants
SPARE = CASH - OPCASH
def ev(oe, g1, g2, gt=.03, r=.10):
    pv, c = 0, oe
    for i in range(1, 11):
        c *= 1 + (g1 if i <= 5 else g2); pv += c / (1 + r) ** i
    return pv + c * (1 + gt) / (r - gt) / (1 + r) ** 10
def ret(oe, g1, mult, cashw=1.0):
    c, cash = oe, CASH
    for _ in range(5):
        cash = cash * (1 + .035 * (1 - .216)) + c * (1 + g1) - 7; c *= 1 + g1
    v = (c * mult + cashw * cash) / SH
    return v, ((v + 1.2) / PRICE) ** .2 - 1
for n, op, oe, g1, g2, cw, m in [("weak", 110, 86, .04, .035, .5, 14), ("base", 145, 114, .06, .05, .7, 16.5), ("good", 157, 126, .08, .06, 1.0, 20)]:
    e = ev(oe, g1, g2); v = (e + cw * SPARE) / SH; f, i = ret(oe, g1, m)
    print(f"{n}: op {op} OE {oe} EV {e:,.0f} ({e/oe:.1f}x) spare cash counted {cw*SPARE:.0f} value ${v:.2f} | year-5 ${f:.0f} return {i:.1%}, cash at 70%: {ret(oe,g1,m,.7)[1]:.1%}")
# checks
print("base no cash discount", (ev(114,.06,.05)+SPARE)/SH)
ttm_op = 157.859 - 121.8 + 121.1; rev = 372.727 - 284.8 + 293.1
ebitda = ttm_op + 25.219 + (19.195 - 18.233)
print("TTM op", ttm_op, "rev", rev, "margin", ttm_op/rev, "EBITDA", ebitda, "EV/EBITDA", (PRICE*SH-CASH)/ebitda, "EV/EBIT", (PRICE*SH-CASH)/ttm_op)
for bn in (13.5, 12.9): print("Lhoist price", bn, "multiple", bn*1000/786, "USLM/share", (bn*1000/786*ebitda + CASH)/SH)
print("10% price cut hits op profit by", rev*.1, rev*.1/ttm_op)
hist = {2016:(13.66,27.87,74.7,23.48),2017:(14.0,27.94,85.0,24.23),2018:(12.98,28.04,67.2,20.0),2019:(17.53,28.11,54.3,29.25),2020:(22.29,28.24,83.6,33.87),2021:(25.34,28.33,105.4,46.42),2022:(27.84,28.41,133.4,54.78),2023:(45.74,28.52,188.0,85.42),2024:(132.16,28.6,278.0,124.92),2025:(119.48,28.67,371.1,157.86)}
m=[]
for y,(p,s,c,o) in hist.items(): x=(p*s-c)/o; m.append(x); print(y, f"EV/EBIT {x:.1f}")
print("median", sorted(m)[4:6])
cfo=[37.8,34.3,38.7,47.0,58.6,55.7,64.4,92.3,126.0,165.0]; capex=[17.7,21.3,53.8,27.1,17.1,29.9,26.8,34.3,27.4,62.7]; div=[2.8,3.0,3.0,33.1,3.6,3.6,4.5,4.6,5.7,6.9]; bb=[2.8,.2,.3,.4,.5,.6,.6,1.2,3.4,2.5]
print("CFO",sum(cfo),"capex",sum(capex),"div",sum(div),"bb",sum(bb),"cash up",371.1-59.9)
ni=[17.75,19.70+7.45,19.69,26.06,28.22,37.05,45.43,74.55,108.84,134.28]
r=sum(ni[:9])-sum(div[:9])-sum(bb[:9]); print("retained 16-24",r,"per $",(134.28-17.75)/r,"on normal profit",(124-17.75)/r)
r2=sum(ni[:6])-sum(div[:6])-sum(bb[:6]); print("16-21",r2,(45.43-17.75)/r2)
print("payout 10y",(sum(div)+sum(bb))/sum(ni))

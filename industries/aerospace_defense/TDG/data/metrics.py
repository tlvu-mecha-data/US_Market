# year: revenue, op_income, interest, net_income, total_debt, cash, equity(total sh eq), goodwill, intangibles, capex, cfo, dividends, net_stock
d = {
2017:(3504,1443,603,597,11763,651,-2951,5745,1718,71,789,2582,-369),
2018:(3811,1649,663,957,12877,2073,-1808,6223,1788,73,1022,56,58),
2019:(5223,1924,860,890,16899,1467,-2895,7820,2744,102,1015,1712,82),
2020:(5103,1723,1029,699,20066,4717,-3972,7889,2610,105,1213,1928,97),
2021:(4798,1723,1059,680,20098,4787,-2916,8568,2791,105,913,73,128),
2022:(5429,2221,1076,866,19797,3001,-3773,8641,2750,119,948,1091,-780),
2023:(6585,2867,1164,1298,19750,3472,-1984,8988,2747,139,1375,38,215),
2024:(7940,3473,1286,1714,24880,6261,-6290,10419,3446,165,2045,2038,245),
2025:(8831,4154,1572,2074,30015,2808,-9686,10612,3454,222,2038,9629,-334),
2026:(10557,4783,2008,2107,34763,2279,-10000,12946,5152,274,2187,59,-2595),
}
tax=0.23
print("yr  opm   IC(net debt+eq)  ROIC(begin,after-tax)  tangibleIC  ROTIC  netdebt/EBIT  EBIT/int  FCF")
prev=None
for y,(rev,ebit,i,ni,debt,cash,eq,gw,ia,cx,cfo,div,ns) in d.items():
    ic=debt-cash+eq; tic=ic-gw-ia
    s=f"{y} {ebit/rev:5.1%} {ic:8.0f}"
    if prev:
        pic,ptic=prev
        s+=f"  {ebit*(1-tax)/pic:6.1%}  {tic:8.0f} {ebit*(1-tax)/ptic if ptic>0 else float('nan'):7.1%}"
    else: s+=" "*25
    s+=f"  {(debt-cash)/ebit:5.1f}x  {ebit/i:4.1f}x  {cfo-cx:6.0f}"
    print(s); prev=(ic,tic)
def inc(a,b):
    A,B=d[a],d[b]
    ica=A[4]-A[5]+A[6]; icb=B[4]-B[5]+B[6]
    return (B[1]-A[1])*(1-tax)/(icb-ica),(B[1]-A[1])/(icb-ica), icb-ica
for a,b in [(2017,2026),(2021,2026),(2023,2026)]:
    r=inc(a,b); print(f"incremental {a}->{b}: added capital {r[2]:.0f}m, after-tax {r[0]:.1%}, pre-tax {r[1]:.1%}")
tot_div=sum(v[11] for v in d.values()); print("dividends paid 2017-26:",tot_div)

"""ESNT: put today's loans through a housing bust, with the same method as NMIH/data/stress_2026-12-30.py so the two compare.
$ millions. Run: python3 stress_2026-12-30.py
Facts: risk by year of writing, credit scores and reinsurance terms (Essent supplement, Sep 30 2026; scores and risk per deal Jun 30 2026);
2006-07 claims by credit score (NAIC exhibit C.2.1). Everything marked A is our assumption."""
import sys
mix_e = {'760+': .421, '740': .174, '720': .151, '700': .132, '680': .078, '<680': .044}
mix_n = {'760+': .50,  '740': .18,  '720': .14,  '700': .09,  '680': .06,  '<680': .03}
y2005 = {'760+': 6.0, '740': 7.8, '720': 9.6, '700': 11.2, '680': 12.9, '<680': 17.6}
y2006 = {'760+': 9.2, '740': 11.7, '720': 14.2, '700': 15.5, '680': 16.8, '<680': 24.7}
y2007 = {'760+': 10.6, '740': 13.5, '720': 16.4, '700': 18.0, '680': 19.7, '<680': 25.6}
rate = lambda m, y: sum(m[k]*y[k] for k in m)
SCORE = (rate(mix_e,y2006)+rate(mix_e,y2007))/(rate(mix_n,y2006)+rate(mix_n,y2007))
LTV = 1 + .048*5.5/18.0        # more loans over 95% (19.8% of risk against NMI's 15%); those lost 5.5 points more in 2007
K = SCORE*LTV                  # Essent's loss rates = NMI's x K
# --- gross risk in force Sep 30 2026 by year of writing (total 68,680; 2022-26 from the quota share table, older split by insurance in force)
TOT = 68680; r = {'2026':9692,'2025':10385,'2024':9204,'2023':7712,'2022':11290}
rest = TOT-sum(r.values()); iif = {'2021':34.888,'2020':20.915,'<=2019':14.015}
for k in iif: r[k] = rest*iif[k]/sum(iif.values())
book = {'2026':'new','2025':'new','2024':'new','2023':'mid','2022':'mid','2021':'b21','2020':'b20','<=2019':'b20'}
qs = {'2026':.25,'2025':.25,'2024':.15,'2023':.175,'2022':.20,'2021':0,'2020':.20,'<=2019':.02}   # third parties only; the share passed to its own Bermuda unit stays inside the group
S = .955                       # Jun to Sep run-off
# excess-of-loss deals: risk covered, book, quota share before it, first layer Essent keeps, cover left (Sep 30 2026)
X = {'notes 21-2':(6327*S,'b21',0,266.4,148.4),'notes 22-1':(6295*S,'mid',.17,281.2,103.9),'notes 23-1':(6296*S,'mid',.19,258.4,171.5),'notes 24-1':(6054*S,'nm',.16,248.4,179.2),
     'panel 19':(1130*S,'b20',0,209.4,29.2),'panel 22':(14213*S,'mid',.17,446.2,125.6),'panel 23':(8021*S,'mid',.175,343.9,29.8),'panel 24':(8849*S,'new',.15,324.9,58.0),
     'panel 25':(10641*S,'new',.25,342.7,80.8),'panel 26':(9600,'new',.25,292.8,67.8)}
EQ, SH, RES = 5555, 88.8, 437  # equity, shares, net reserve for mortgage claims already set aside (Sep 30 2026)
CRT = 1969                     # risk sold to Essent Re by Fannie Mae, Freddie Mac and others
def run(name, lr, years, pre, crt, inv, out=True, reins=True):
    lr = {k:v*K for k,v in lr.items()}; lr['nm'] = (lr['new']+lr['mid'])/2
    gross = sum(r[y]*lr[book[y]]/100 for y in r); q = sum(r[y]*lr[book[y]]/100*qs[y] for y in r)
    x = sum(min(max(a*lr[b]/100*(1-c)-first,0),cov) for a,b,c,first,cov in X.values())
    if not reins: q = x = 0
    kept = gross-q-x; other = CRT*crt+inv
    pbt = pre*years-(kept+other-RES); at = pbt*(1-.17); eq = EQ+at
    if out: print(f"{name:34s} gross {gross:6.0f} ({gross/TOT*100:4.1f}% of risk) quota share -{q:5.0f} bad-year cover -{x:4.0f} kept {kept:6.0f} | GSE risk {CRT*crt:4.0f} funds {inv:3.0f} | {years}y profit before claims {pre*years:5.0f} | equity left {eq:6.0f} ({eq/EQ*100:4.0f}%) = ${eq/SH:5.1f}/sh")
    return kept+other, gross
A = 800     # A: premiums 850 + GSE-risk premiums 50, less 85 lost profit commission, investment income 250, other 10, costs -187 (title and head office included), interest -33, then shrinking ~6%
C = [('Mild: homes -10 to -15%',{'new':5,'mid':3.5,'b21':1.5,'b20':1},5,850,.05,25),
     ('Base: 2006-07 at its credit mix',{'new':12.7,'mid':10,'b21':4,'b20':2},6,A,.25,100),
     ('Same, 25% worse',{'new':15.9,'mid':12.5,'b21':5,'b20':2.5},6,A,.35,150),
     ('No credit for better loans',{'new':18.2/K,'mid':16/K,'b21':8/K,'b20':4/K},6,770,.50,200),
     ('Radian/MGIC 25% of all risk',{'new':28/K,'mid':26/K,'b21':20/K,'b20':15/K},6,720,.80,200)]
if __name__ == '__main__':
    print('Essent mix, percent of risk lost: 2005 %.1f 2006 %.1f 2007 %.1f; %.3f x NMI for scores, %.3f with high loan-to-value' % (rate(mix_e,y2005),rate(mix_e,y2006),rate(mix_e,y2007),SCORE,K))
    print('risk by year:',{k:round(v) for k,v in r.items()}); print('first layers kept %.0f, cover %.0f\n' % (sum(v[3] for v in X.values()),sum(v[4] for v in X.values())))
    for c in C: run(*c)
    print('Without any outside cover (premiums paid for it, about 145 a year, kept):')
    for c in C[1:4]: run(c[0],c[1],c[2],c[3]+145,c[4],c[5],reins=False)
    n,l,y,p,g,i = C[1]
    f = TOT*(.124+.117); w = {k:sum(r[z] for z in r if book[z]==k)/TOT for k in ('new','mid','b21','b20')}
    gg = f*K*(w['new']*12.7+w['mid']*10+(w['b21']+w['b20'])*3)/100; nn = gg*.81
    print(f"\nFlorida+Texas bust only: risk {f:.0f}, gross {gg:.0f}, after quota share {nn:.0f}, after tax {nn*.83:.0f} = ${nn*.83/SH:.1f}/sh; per year over 5: {nn/5:.0f} before tax")
    # capital rule of Fannie Mae and Freddie Mac, Essent Guaranty alone: charge on late loans about 78% of risk (A, as for NMI)
    avail, req, net = 3711, 2095, 30369; npl = lambda d: net*d*.78; perf = req-npl(.0275)*.9
    print(f"room under the capital rule (Essent Guaranty alone, no help from Bermuda or the parent's 959):")
    for d in (.0275,.0393,.055,.08,.10,.12,.155):
        need = perf*(1-d)/(1-.0275)+npl(d); print(f"  defaults {d*100:4.1f}%: required {need:.0f}, held {avail} -> {avail/need*100:.0f}%; with 959 from the parent {(avail+959)/need*100:.0f}%")
    # a normal year
    base,_ = run(*C[1],out=False)
    prem, gse, inv, oth, cost, corp, intr = 850, 34, 270, 10, 135, 38, 33
    print()
    for o,ev in ((.21,40),(.25,30),(.25,20),(.30,20),(.30,15)):
        extra = (base-o*prem*6)/ev; pbt = prem*(1-o)-extra+gse+inv+oth-cost-corp-intr
        for t in (.175,.235):
            ni = pbt*(1-t); print(f"ordinary claims {o*100:.0f}% + bust once in {ev} y ({extra:.0f}/y, {extra/prem*100:.0f}% of premiums), tax {t*100:.1f}% -> profit {ni:.0f} = ${ni/88.8:.2f}/sh, {ni/EQ*100:.1f}% on equity")
    pbt = prem*.75+gse+inv+oth-cost-corp-intr; print(f"no bust ever, 25% claims: {pbt*.825:.0f} = ${pbt*.825/88.8:.2f}, {pbt*.825/EQ*100:.1f}%")

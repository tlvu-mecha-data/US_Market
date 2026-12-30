"""NMIH: put the current book through a housing bust. $ millions. Run: python3 stress_2026-12-30.py
Facts: risk in force by book, reinsurance terms (10-Q Sep 2026); 2006-07 claims by credit score (NAIC exhibit C.2.1).
Everything else is an assumption, marked A."""
# --- how badly would a 2006/2007-type book do at NMIH's credit-score mix? (NAIC: claims paid / original risk, to 2013)
mix   = {'760+': .50, '740': .18, '720': .14, '700': .09, '680': .06, '<680': .03}
y2005 = {'760+': 6.0, '740': 7.8, '720': 9.6, '700': 11.2, '680': 12.9, '<680': 17.6}   # 740 and 700 = midpoints
y2006 = {'760+': 9.2, '740': 11.7, '720': 14.2, '700': 15.5, '680': 16.8, '<680': 24.7}
y2007 = {'760+': 10.6, '740': 13.5, '720': 16.4, '700': 18.0, '680': 19.7, '<680': 25.6}
rate = lambda y: sum(mix[k]*y[k] for k in mix)
print('At NMIH score mix, percent of risk lost: 2005 %.1f  2006 %.1f  2007 %.1f' % (rate(y2005), rate(y2006), rate(y2007)))

# --- risk in force Sep 30 2026 by book; pieces that map to excess-of-loss (XOL) deals. <=2021 split by insurance in force
r21 = 15150*34797/54656; r20 = 15150*11843/54656; old = 15150-r21-r20
# quarterly new business: 2022 Q1-2 30.8 (split A 14.2/16.6), Q3 17.2, Q4 10.7; 4Q21 share of 2021 A 21%; 1Q21 A 31%; 4Q20 A 32%
P = {  # name: (risk, book, quota share ceded, XOL group)
 '2026':(10550,'new',.25,'26'), '2025':(10706,'new',.20,'25'), '2024':(8633,'new',.20,'24'),
 '2H23':(6510*.55,'mid',.20,'23b'), '1H23':(6510*.45,'mid',.20,'23a'),
 '4Q22':(10048*.18,'mid',.20,'23a'), '3Q22':(10048*.29,'mid',.20,'22c'), '2Q22':(10048*.28,'mid',.20,'22b'), '1Q22':(10048*.25,'mid',.20,'22a'),
 '4Q21':(r21*.21,'b21',.20,'22a'), '2Q-3Q21':(r21*.48,'b21',.20,None), '1Q21':(r21*.31,'b21',.20,'26b'),
 '4Q20':(r20*.32,'b20',.21,'26b'), 'rest 2020':(r20*.68,'b20',.21,None), '<=2019':(old,'b20',.35,None)}
X = {'22a':(125.2,114.7),'22b':(68.7,101.2),'22c':(96.5,65.6),'23a':(136.7,52.9),'23b':(131.7,46.6),'24':(308.5,119.6),'25':(321.0,263.0),'26':(275.3,144.0),'26b':(17.0,134.0)}
tot = sum(v[0] for v in P.values()); print('Risk in force %.0f, first layers kept %.0f, XOL cover %.0f' % (tot, sum(a for a,b in X.values()), sum(b for a,b in X.values())))

def run(name, lr, years, pre, fire=0.0):
    """lr: gross loss % of risk by book; pre: yearly profit before claims and tax once profit commission is gone."""
    gross = sum(r*lr[b]/100 for r,b,q,x in P.values())
    net = {}; un = 0
    for r,b,q,x in P.values():
        l = r*lr[b]/100*(1-q)
        if x: net[x] = net.get(x,0)+l
        else: un += l
    xol = sum(min(max(net[x]-X[x][0],0),X[x][1]) for x in net)
    before = sum(net.values())+un; kept = before-xol
    pbt = pre*years-(kept-190)            # 190 = net reserve already set aside
    at = pbt*(1-.21); eq = 2703+at
    print(f"{name:34s} gross {gross:6.0f} ({gross/tot*100:4.1f}% of risk) quota share -{gross-before:5.0f} XOL -{xol:5.0f} kept {kept:6.0f} | {years}y profit before claims {pre*years:5.0f} | after tax {at:6.0f} | equity left {eq:6.0f} ({eq/2703*100:4.0f}%) = ${eq/74.6:5.1f}/sh")
    return kept
A = 500   # A: premiums 625 less 70 lost profit commission, bonds 130, costs -125, interest -28, and shrinking a little
print()
run('Mild: prices -10 to -15%', {'new':5,'mid':3.5,'b21':1.5,'b20':1}, 5, 530)
b=run('Base bust: 2006-07 at this mix', {'new':12.7,'mid':10,'b21':4,'b20':2}, 6, A)
run('Same, 25% worse', {'new':15.9,'mid':12.5,'b21':5,'b20':2.5}, 6, A)
c=run('No credit for better loans', {'new':18.2,'mid':16,'b21':8,'b20':4}, 6, 480)
run('Radian/MGIC 25% of all risk', {'new':28,'mid':26,'b21':20,'b20':15}, 6, 450)
# --- Florida + Texas only
ft = tot*(.070+.079); sh_new=(10550+10706+8633)/tot; sh_mid=(6510+10048)/tot
g = ft*(sh_new*.127+sh_mid*.10+(1-sh_new-sh_mid)*.03); n=g*.79
print(f"\nFlorida+Texas bust: risk {ft:.0f}, gross {g:.0f}, after quota share {n:.0f}, after tax {n*.79:.0f} = ${n*.79/74.6:.1f}/sh; per year over 5: {n/5:.0f} before tax")
# --- capital test at the trough. PMIERs charge on late loans: 55/69/78/85/106% of risk for 2-3/4-5/6-11/12+ missed payments/claim (MGIC deck, 2020)
avail0, req0 = 3774, 2182                       # Sep 2026 [Fact]
npl = lambda d: tot*.79*d*.78                   # A: average charge 78%, after quota share, no extra relief from XOL
perf0 = req0-npl(.0123)*.9                      # A: what performing loans need today
for d in (.0123,.0376,.05,.08,.12):
    need = perf0*(1-d)/(1-.0123)+npl(d)
    print(f"defaults {d*100:4.1f}%: required about {need:.0f} vs available {avail0} -> {avail0/need*100:.0f}%")
# --- average over a whole cycle
prem, inv, cost, intr, tax, eq = 625, 129, 124, 28, .222, 2703
print()
for ordinary, every in ((.15,40),(.18,30),(.18,20),(.20,15)):
    extra = (b-ordinary*prem*6)/every
    lr = ordinary+extra/prem
    ni = (prem*(1-lr)+inv-cost-intr)*(1-tax)
    print(f"ordinary claims {ordinary*100:.0f}% + bust once in {every} y ({extra:.0f}/y) = {lr*100:.0f}% of premiums -> profit {ni:.0f} = ${ni/74.6:.2f}/sh, {ni/eq*100:.1f}% on equity")

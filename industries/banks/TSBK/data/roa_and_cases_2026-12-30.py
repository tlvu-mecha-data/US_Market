"""Timberland Bancorp (TSBK): ROA without one-time items, loan losses, kept-money test, stress and the three value cases.
Run: python3 roa_and_cases_2026-12-30.py   (writes roa_clean_2026-12-30.csv next to it). USD millions unless said. Fiscal years end Sep 30.
Reported figures: 10-Ks and year-end releases FY2006-26. Banks of $1-10B: FDIC totals, calendar years, on average assets."""
import csv, pathlib, statistics as s

# year: net income, reported ROA %, one-time items before tax (gain +), one-time items after tax (gain +), what they are
Y = {
2006:(8.157,1.47,0,0,""),
2007:(8.163,1.34,0,0,""),
2008:(4.005,0.61,0,-2.59,"loss on a mortgage fund -2.82 before tax, mostly not deductible"),
2009:(-0.242,-0.04,-3.55-0.39+0.51,0,"mortgage-bond write-downs -3.55; special FDIC fee -0.39; life insurance +0.51"),
2010:(-2.291,-0.32,-2.18-0.89,0,"mortgage-bond write-downs -2.18; loan-servicing write-down -0.89"),
2011:(1.089,0.15,-0.45+0.41,0,"write-downs -0.45; servicing +0.41"),
2012:(4.590,0.62,-0.21,0,"write-downs -0.21"),
2013:(4.757,0.64,0.43+0.48,-0.24,"building sale +0.43; servicing +0.48; expired tax loss -0.24"),
2014:(5.850,0.79,0,0,""),
2015:(8.292,1.07,1.53+0.30,0,"reserve release +1.53; land sale +0.30"),
2016:(10.154,1.19,-0.14+0.26,0,"debt repayment fee -0.14; card incentive +0.26"),
2017:(14.167,1.53,1.25+0.75-0.28,0,"reserve release +1.25; old interest collected +0.75; debt repayment fee -0.28"),
2018:(16.721,1.70,-0.62,-0.55,"merger -0.62; tax-law change -0.55 after tax"),
2019:(24.020,1.96,-1.38,1.03,"computer change -1.38; life insurance +1.03 (untaxed)"),
2020:(24.269,1.75,4.48+1.60+0.48,0,"home-loan sale gains above normal +4.48; COVID loan income +1.60; recoveries +0.48"),
2021:(27.583,1.64,4.40+6.13,0,"home-loan sale gains above normal +4.40; COVID loan income +6.13"),
2022:(23.600,1.27,1.91,0,"COVID loan income +1.91"),
2023:(27.118,1.50,0,0,""),
2024:(24.283,1.28,0,0,""),
2025:(29.161,1.50,0,1.04,"life insurance +1.04 (untaxed)"),
2026:(31.174,1.53,0,0,""),
}
PEER = {2006:1.23,2007:0.99,2008:-0.24,2009:-0.36,2010:0.18,2011:0.78,2012:1.14,2013:1.15,2014:1.08,2015:1.09,2016:1.00,2017:1.05,2018:1.31,
        2019:1.31,2020:1.12,2021:1.42,2022:1.31,2023:1.16,2024:1.11,2025:1.29,2026:1.46}   # 2026 = nine months, annualised
rows = []
for y, (ni, roa, pre, aft, why) in Y.items():
    t = 0.35 if y < 2018 else 0.245 if y == 2018 else 0.21   # tax on the one-time items [Guess for the exact rate]
    clean = ni - pre * (1 - t) - aft
    assets = ni / (roa / 100)
    rows.append([y, ni, roa, round(clean, 2), round(clean / assets * 100, 2), PEER[y], why])
with pathlib.Path(__file__).with_name("roa_clean_2026-12-30.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["fiscal_year", "net_income", "roa_reported_pct", "net_income_without_one_time", "roa_without_one_time_pct", "banks_1_10bn_roa_pct_calendar", "one_time_items"])
    w.writerows(rows)
for r in rows: print(r[:6])
for a, b in ((2006, 2007), (2008, 2012), (2013, 2015), (2016, 2025), (2017, 2026), (2008, 2025)):
    q = [r for r in rows if a <= r[0] <= b]
    print(a, b, "reported avg %.2f mid %.2f min %.2f | clean avg %.2f mid %.2f min %.2f | banks of its size %.2f" % (
        s.mean(r[2] for r in q), s.median(r[2] for r in q), min(r[2] for r in q),
        s.mean(r[4] for r in q), s.median(r[4] for r in q), min(r[4] for r in q), s.mean(r[5] for r in q)))

# ---- loan losses FY2008-25: set aside each year and net charge-offs, over year-end loans net of undrawn amounts (some years approximate)
SET = [3.9,10.73,10.55,6.76,3.5,2.93,0,-1.53,0,-1.25,0,0,3.70,0,.27,2.13,1.25,.85]
NCO = [.647,4.443,13.458,6.076,3.621,3.614,.709,-1.022,.098,-.977,.023,-.16,-.024,-.055,.036,.018,.054,.24]
LN  = [568,564,541,540,552,558,575,615,673,702,733,896,1025,983,1146,1318,1446,1486]
print("\nset aside FY08-25: %.2f%% simple average, %.2f%% weighted; charge-offs %.2f%% simple" % (
    100*s.mean(a/b for a,b in zip(SET,LN)), 100*sum(SET)/sum(LN), 100*s.mean(a/b for a,b in zip(NCO,LN))))
# the same bad stretch (FY2008-13) on today's mix: 77% of losses came from building and land loans
bad = sum(NCO[:6]); building = s.mean([247.0,205.4,132.3,101.7,96.1,76.3]); other = s.mean(LN[:6]) - building
rb, ro = bad*.77/6/building, bad*.23/6/other
today = 186*rb + (1545-186)*ro
print("FY08-13 net losses %.1f; a year: building+land %.1f%%, other %.2f%%; on today's mix %.1f a year = %.2f%% of loans; six such years in 18 and 0.05%% in the rest = %.2f%%" % (
    bad, rb*100, ro*100, today, today/1545*100, (6*today/1545 + 12*.0005)/18*100))

# ---- kept-money test, per share
EPS = {2016:1.43,2017:1.92,2018:2.22,2019:2.84,2020:2.88,2021:3.27,2022:2.82,2023:3.29,2024:3.01,2025:3.67,2026:3.96}
DIV = {2016:.37,2017:.50,2018:.60,2019:.78,2020:.85,2021:1.03,2022:.87,2023:1.01,2024:.95,2025:1.02,2026:1.16}
for a in (2016, 2019):
    kept = sum(EPS[y]-DIV[y] for y in range(a, 2026))
    print("kept FY%d-25 $%.2f a share, yearly profit up $%.2f: %.0f cents per dollar" % (a, kept, EPS[2026]-EPS[a], 100*(EPS[2026]-EPS[a])/kept))
print("return on start-of-year equity FY26 %.1f%%; tangible %.1f%%" % (31.174/262.6*100, 31.174/(262.6-15.5)*100))

# ---- three cases. Growth is paid for out of capital; the bank holds more capital than it needs.
SH, ASSETS, EARNING, LOANS, TBV, BV = 7.82, 2063.8, 1970, 1545, 33.54, 35.51
TANG = 276.3 - 15.13 - 0.6                       # tangible equity
HTM = 5.45*.79/SH                                # bond loss not yet in book, per share, after tax
def worth(p, c, g1, g2, gt, r):
    v, e = 0, p
    for t in range(1, 11):
        g = g1 if t <= 5 else g2
        e *= 1+g; v += (e-g*c)/(1+r)**t; c *= 1+g
    return v + (e*(1+gt)-gt*c)/(r-gt)/(1+r)**10
def case(name, nim, fees, costs, loss, g1, g2, gt, r=.10, show=True, tax=.20):
    pre = EARNING*nim+fees-costs; p = (pre-LOANS*loss)*(1-tax)
    need = .105*(ASSETS-15.7); spare = TANG-need          # capital needed: 10.5% of assets [Guess]
    full = worth(p, TANG, g1, g2, gt, r)/SH - HTM         # all of today's capital stays locked in
    freed = (worth(p-spare*.03, need, g1, g2, gt, r)+spare)/SH - HTM   # the spare part is handed out; it earned about 3% after tax in cash
    mid = (full+freed)/2
    if show: print(f"{name}: before losses {pre:.1f}, profit {p:.1f}, ROA {p/ASSETS:.2%}, EPS {p/SH:.2f}, on book {p/SH/BV:.1%}, on tangible {p/TANG:.1%}"
                   f" -> locked {full:.2f}, freed {freed:.2f}, value {mid:.2f} ({mid/(p/SH):.1f}x, {mid/TBV:.2f}x tangible book); spare ${spare/SH:.2f} a share")
    return mid
C = {"weak":(.0355,11.2,48.5,.0045,.02,.02,.02), "base":(.0382,11.7,49.0,.0030,.04,.035,.03), "good":(.0395,12.2,49.0,.0015,.05,.04,.03)}
print()
for k, a in C.items(): case(k, *a)
print("base at 9%%: %.2f, at 11%%: %.2f; with losses of 0.40%% a year: %.2f; margin +/-0.10 points: %.2f / %.2f" % (
    case("",*C["base"],r=.09,show=False), case("",*C["base"],r=.11,show=False), case("",.0382,11.7,49,.0040,.04,.035,.03,show=False),
    case("",.0392,11.7,49,.0030,.04,.035,.03,show=False), case("",.0372,11.7,49,.0030,.04,.035,.03,show=False)))
for k, a in C.items():
    lo, hi = .05, .25
    for _ in range(60):
        m = (lo+hi)/2
        lo, hi = (m, hi) if case("",*a,r=m,show=False) > 41.11 else (lo, m)
    print(f"yearly return at $41.11, {k}: {lo:.1%}")

# ---- stress
print("\nstress: 10%% of loans fail, 30%% lost = %.1f; one year before losses %.1f (normal year %.1f); reserve 18.7" % (LOANS*.03, 75.662+11.682-47.017, EARNING*.0382+11.7-49))
print("a repeat of FY2010 charge-offs (2.45%% of loans) = %.1f; FY2009-11 set aside, %.1f%% of loans over three years = %.1f against %.1f of profit before losses" % (
    LOANS*.0245, 100*sum(a/b for a,b in zip(SET[1:4],LN[1:4])), LOANS*sum(a/b for a,b in zip(SET[1:4],LN[1:4])), 3*(EARNING*.0382+11.7-49)))

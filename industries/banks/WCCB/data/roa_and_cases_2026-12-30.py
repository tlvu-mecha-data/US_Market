"""West Coast Community Bancorp (WCCB): ROA with and without one-time items, rivals, kept-money test, property test, stress and three value cases.
Run: python3 roa_and_cases_2026-12-30.py   (writes roa_clean_2026-12-30.csv and peers_fdic_roa_2026-12-30.csv next to it). USD millions unless said.
Bank figures: FDIC call reports, certificate 57591 (the bank alone). One-time items: annual reports 2006-19, releases 2020-26, Form 10 (Aug 2026), 10-Q Sep 2026."""
import csv, pathlib, statistics as s
HERE = pathlib.Path(__file__).parent

# year: net income of the bank, ROA %, one-time items before tax (gain +), after tax (gain +), what. 2026 = nine months, a yearly rate
Y = {
2006: (2.168, 1.88, 0, .687, "old tax losses used +0.7 after tax"),
2007: (.980, .67, 0, 0, ""),
2008: (.017, .01, 0, 0, ""),
2009: (.203, .08, 0, 0, "small"),
2010: (1.823, .65, .597, 0, "bond gains +0.6"),
2011: (2.429, .81, .783, 0, "bond gains +0.8"),
2012: (2.840, .84, 0, 0, ""),
2013: (3.312, .87, 0, 0, ""),
2014: (4.371, 1.01, -.145, 0, "seized property -0.1"),
2015: (5.434, 1.10, 0, 0, ""),
2016: (6.491, 1.17, .05, 0, ""),
2017: (6.758, 1.11, 0, -1.47, "tax-law change -1.5 after tax"),
2018: (11.380, 1.76, 0, 0, "tax rate cut from here on"),
2019: (12.275, 1.60, -3.342, 0, "Lighthouse merger costs -3.3"),
2020: (17.550, 1.37, -.351, 0, "merger -0.4 (pandemic loan income not published, left in)"),
2021: (21.274, 1.33, 10.5, 0, "pandemic loan income about +10.5 [our estimate from quarterly figures]"),
2022: (30.944, 1.76, 2.5, 0, "pandemic loan income about +2.5 [our estimate]"),
2023: (35.278, 2.01, 0, 0, "small, about zero together"),
2024: (30.631, 1.58, 3.8, -10.9, "1st Capital costs and first-day reserve -15.2; discount income on bought loans +3.8"),
2025: (52.270, 1.91, 9.8 - .5, 0, "discount income on bought loans +9.8; merger costs -0.5"),
2026: (46.526, 2.12, 5.40 + .912 + .521 + 1.2, .92, "discount income +5.4; loans sold +0.9; special dividends +0.5; old loan recovered +1.2; tax credit +0.9 after tax"),
}
US = dict(zip(range(2008, 2026), [-.24, -.35, .18, .76, 1.12, 1.13, 1.04, 1.03, .96, 1.01, 1.27, 1.26, 1.04, 1.34, 1.27, 1.12, 1.09, 1.25]))   # FDIC, US banks of $1-10B
US[2026] = 1.46
CA = {2008: -.20, 2009: -.20, 2010: .47, 2011: .94, 2012: 1.01, 2013: 1.0, 2014: .9, 2015: .74, 2016: .84, 2017: .8, 2018: 1.16, 2019: .89, 2020: .46, 2021: .97, 2022: .85, 2023: .08, 2024: .95, 2025: 1.05}  # FDIC, California banks
rows = []
for y, (ni, roa, pre, aft, why) in Y.items():
    t = .41 if y < 2018 else .29                      # tax on the one-time items [our assumption, near the bank's own rate]
    clean = ni - pre * (1 - t) - aft
    rows.append([y, ni, roa, round(clean, 2), round(clean / ni * roa, 2) if ni > .1 else roa, US.get(y, ""), CA.get(y, ""), why])
with (HERE / "roa_clean_2026-12-30.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["year", "bank_net_income", "roa_reported_pct", "net_income_without_one_time", "roa_without_one_time_pct", "us_banks_1_10bn_roa_pct", "california_banks_roa_pct", "one_time_items_pre_tax_unless_noted"])
    w.writerows(rows)
for r in rows: print(r[:7])
for a, b in ((2008, 2012), (2013, 2015), (2016, 2025), (2008, 2025)):
    q = [r for r in rows if a <= r[0] <= b]
    print(a, b, "reported avg %.2f mid %.2f min %.2f | clean avg %.2f mid %.2f min %.2f | US %.2f | California %.2f" % (
        s.mean(r[2] for r in q), s.median(r[2] for r in q), min(r[2] for r in q), s.mean(r[4] for r in q), s.median(r[4] for r in q), min(r[4] for r in q), s.mean(r[5] for r in q), s.mean(r[6] for r in q)))

# ---- rivals: bank-alone ROA, 2006..2025, then nine months of 2026 (FDIC)
P = {
"West Coast Community": [1.88,.67,.01,.08,.65,.81,.84,.87,1.01,1.10,1.17,1.11,1.76,1.60,1.37,1.33,1.76,2.01,1.58,1.91,2.12],
"Westamerica": [2.00,1.89,1.50,2.61,2.00,1.82,1.64,1.40,1.24,1.18,1.15,.96,1.31,1.47,1.28,1.19,1.67,2.41,2.18,1.95,1.87],
"Plumas": [1.31,1.12,.24,-1.74,.26,.27,.49,.84,1.07,1.11,1.27,1.23,1.89,1.89,1.50,1.59,1.66,1.84,1.80,1.64,1.89],
"Farmers & Merchants (Lodi)": [1.57,1.68,1.49,1.20,1.24,1.23,1.25,1.24,1.20,1.14,1.16,.97,1.47,1.64,1.47,1.39,1.45,1.71,1.68,1.73,1.77],
"Citizens Business (CVB)": [1.30,1.08,1.06,1.05,1.03,1.37,1.26,1.49,1.50,1.35,1.30,1.29,1.64,1.88,1.40,1.41,1.45,1.40,1.30,1.39,1.34],
"Heritage Bank of Commerce": [1.81,1.39,.31,-.69,-3.97,1.14,.91,.89,.96,.94,1.19,.96,1.30,1.33,.89,1.02,1.32,1.29,.84,.94,None],
"Bank of Marin": [1.38,1.39,1.29,1.21,1.18,1.22,1.29,1.01,1.14,1.02,1.20,.82,1.38,1.38,1.08,1.06,1.11,.52,-.19,-.89,1.05],
"Heritage Oaks": [1.42,1.24,.29,-.74,-1.87,.81,1.26,1.07,.62,.88,.91]+[None]*10,
"1st Capital (bought Oct 2024)": [None,-5.26,-2.08,-.45,.50,1.31,.60,.47,.45,.49,.57,.51,1.07,1.12,.64,.86,.92,.42]+[None]*3,
}
with (HERE / "peers_fdic_roa_2026-12-30.csv").open("w", newline="") as f:
    w = csv.writer(f); w.writerow(["bank", *range(2006, 2026), "2026_9m_yearly_rate"])
    for k, v in P.items(): w.writerow([k, *("" if x is None else x for x in v)])
print()
for k, v in P.items():
    f = lambda a, b: [x for x in v[a-2006:b-2005] if x is not None]
    print(f"{k:32s} 2008-12 {s.mean(f(2008,2012)):.2f} (worst {min(f(2008,2012)):.2f}) | 2016-25 " + (f"{s.mean(f(2016,2025)):.2f} worst {min(f(2016,2025)):.2f}" if len(f(2016,2025)) == 10 else "n/a") + f" | 2025 {v[19]} | 2026 {v[20]}")

# ---- loan losses
NCO = {"West Coast": [.44,.83,.33,.37,.12], "Bank of Marin": [.33,.53,.38,.49,.37], "F&M Lodi": [.56,.47,1.04,.51,.05], "Plumas": [.44,3.44,2.39,1.29,1.18], "Heritage Commerce": [.23,2.59,3.15,1.12,.56], "Heritage Oaks": [1.22,2.83,2.96,1.74,1.31]}
print("\nnet write-offs a year, 2008-12, % of loans:", {k: round(s.mean(v), 2) for k, v in NCO.items()}, "average of six %.2f" % s.mean(s.mean(v) for v in NCO.values()))
avg6 = s.mean(s.mean(v) for v in NCO.values())
print("five such years in eighteen, 0.05%% in the rest: %.2f%%; with its own record instead: %.2f%%" % ((5*avg6 + 13*.05)/18, (5*s.mean(NCO["West Coast"]) + 13*.05)/18))

# ---- kept money, per share (today's share count basis)
EPS = {2015:1.03,2016:1.21,2017:1.25,2018:2.10,2019:2.03,2020:2.06,2021:2.49,2022:3.62,2023:4.17,2024:3.28,2025:4.76}
DIV = {2016:.083,2017:.091,2018:.125,2019:.136,2020:.136,2021:.19,2022:.39,2023:.61,2024:.69,2025:.82}
kept = sum(EPS[y]-DIV[y] for y in DIV)
for what, e in (("2025", 4.76), ("last 12 months", 5.49), ("our normal year", None)):
    if e: print("kept 2016-25 $%.2f of $%.2f; profit a share up to %s: %.0f cents per dollar" % (kept, sum(EPS[y] for y in DIV), what, 100*(e-EPS[2015])/kept))
print("tangible book: 8.42 (2015) to 32.46 (Sep 2026) = %.1f%% a year, plus dividends" % ((32.46/8.42)**(1/10.75)*100-100))

# ---- today's bank
PRICE, SH, ASSETS, EARNING, LOANS, TAX = 56.94, 10.55, 2983.6, 2835, 2337.0, .289
EQ, TANG, BANKCAP = 402.6, 402.6 - 40.1 - 20.9, 389.96
print("\nper share: book %.2f, tangible %.2f; market value %.0f; price/tangible %.2f" % (EQ/10.5246, TANG/10.5246, PRICE*10.5246, PRICE/(TANG/10.5246)))
print("against tangible equity %.1f: hotels 251.1 = %.0f%%, building and land 254.1 = %.0f%%, regulators' property measure 362%% of bank capital = %.0f" % (TANG, 251.1/TANG*100, 254.1/TANG*100, 3.62*BANKCAP))
print("problem loans 133.1 = %.1f%% of loans, %.0f%% of tangible equity plus reserve" % (133.1/LOANS*100, 133.1/(TANG+36.6)*100))
print("core capital 13.33%% leaves bond losses out; with them about %.2f%%" % (13.33 - (16.2+.5)/2684*100))
print("stress: 10%% of loans, 30%% lost = %.0f; reserve 36.6" % (LOANS*.03))

RUNOFF = (14.1*(1-TAX) + 16.2) / SH                # loan discount still to come and bond losses already taken out of book, after tax, per share
PV = sum(RUNOFF/5/1.1**t for t in range(1, 6))
def value(p, c, g1, g2, gt, r):
    v, e = 0, p
    for t in range(1, 11):
        g = g1 if t <= 5 else g2
        e *= 1+g; v += (e-g*c)/(1+r)**t; c *= 1+g      # growth is paid for out of capital
    return v + (e*(1+gt)-gt*c)/(r-gt)/(1+r)**10
# margin without discount income, fees, costs without the deposit-intangible charge, yearly loan losses, growth 1-5, 6-10, after
C = {"weak": (.0435, 4.8, 64, .0060, .02, .02, .02), "base": (.0475, 5.0, 63, .0035, .04, .035, .03), "good": (.0500, 5.2, 62, .0020, .055, .045, .03)}
def case(a, r=.10):
    m, fee, cost, ll, g1, g2, gt = a
    pre = EARNING*m + fee - cost; p = (pre - LOANS*ll)*(1-TAX)
    return pre, p, value(p, TANG, g1, g2, gt, r)/SH + PV
print("discount and bond losses still to come back: $%.2f a share, worth $%.2f today" % (RUNOFF, PV))
for k, a in C.items():
    pre, p, v = case(a)
    lo, hi = .04, .3
    for _ in range(70):
        x = (lo+hi)/2; lo, hi = (x, hi) if case(a, x)[2] > PRICE else (lo, x)
    print(f"{k}: before losses {pre:.1f}, losses {LOANS*a[3]:.1f}, profit {p:.1f}, a share {p/SH:.2f}, ROA {p/ASSETS:.2%}, on tangible {p/TANG:.1%}, on book {p/EQ:.1%} | value {v:.2f} = {v/(p/SH):.1f}x profit, {v/(TANG/10.5246):.2f}x tangible, {v/38.25:.2f}x book | at 9% {case(a,.09)[2]:.2f}, 11% {case(a,.11)[2]:.2f} | return at {PRICE} {lo:.1%}")
b = C["base"]
alt = lambda **k: case(tuple(k.get(n, x) for n, x in zip(("m","fee","cost","ll","g1","g2","gt"), b)))[2]
print("base with margin 4.60%% %.2f / 4.96%% (today) %.2f; losses 0.50%% %.2f; growth 7%% then 5%% %.2f; costs +2 %.2f" % (alt(m=.046), alt(m=.0496), alt(ll=.005), alt(g1=.07, g2=.05), alt(cost=65)))
print("base: last twelve months 5.49 against normal %.2f; intangible charge would take off %.2f" % (case(b)[1]/SH, 3.95*(1-TAX)/SH))
print("stress loss %.0f against a normal year before losses %.1f" % (LOANS*.03, case(b)[0]))
n = case(b)[1]/SH; print("kept money to our normal year: %.0f cents" % (100*(n-EPS[2015])/kept))
fv = case(b)[2]; print("buy at 30%% %.2f, 35%% %.2f" % (fv*.7, fv*.65))

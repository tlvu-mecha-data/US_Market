"""Karooooo (KARO): value from subscribers, in rand, turned into dollars year by year.
Every growth year pays for its own new subscribers (device, fitting, commission, sales staff).
R million unless said. Year 0 = financial year to Feb 2027. Run: python3 cases_2026-12-30.py"""
SH = 30.8933; FX = 17.80          # rand per dollar, Dec 28-29 2026
NETDEBT = 778.0                   # Aug 31 2026: debt with leases 1,426 less cash 649
MINORITY = 43.0 + 40.0            # book minority plus the 8.5% of Logistics others own
SUBS0, SUBS_PREV = 3.09, 2.662    # millions, Feb 2027 estimate and Feb 2026
ARPU0 = 169.0                     # rand a month, FY2027 estimate (FY2026: 162)
TAX = 0.27; LEAK = 0.025          # tax; tax held back when cash moves up the group
CASES = {
 # subscriber growth 10 years | income per sub growth | churn | margin before new-subscriber cost | cost per new sub FY28, growth | rand fall | dollar discount | dollar end growth | Logistics profit after tax now, growth
 "weak": dict(g=[.11,.08,.06,.05,.04,.03,.03,.02,.02,.02], a=.005, ch=.21, m=.58, c=3000, cg=.015, fx=.045, r=.11, tg=.015, lo=30, lg=.05),
 "base": dict(g=[.15,.13,.11,.09,.08,.07,.06,.05,.04,.03], a=.025, ch=.19, m=.61, c=3000, cg=.025, fx=.030, r=.11, tg=.020, lo=38, lg=.10),
 "good": dict(g=[.17,.16,.14,.12,.11,.10,.08,.07,.06,.05], a=.040, ch=.17, m=.62, c=2900, cg=.030, fx=.020, r=.11, tg=.025, lo=42, lg=.15)}
CHANCE = {"weak": .30, "base": .50, "good": .20}

def value(k, show=False, **over):
    p = dict(CASES[k], **over)
    s, arpu, c, pv, lo, d = SUBS0, ARPU0, p["c"], 0.0, p["lo"], 0.0
    for i, g in enumerate(p["g"], 1):
        s0, s = s, s * (1 + g); arpu *= 1 + p["a"]
        rev = (s0 + s) / 2 * arpu * 12
        adds = s - s0 + p["ch"] * s0
        cost = adds * c; c *= 1 + p["cg"]
        lo *= 1 + p["lg"]
        wc = 0.03 * rev * g                       # unpaid customer bills grow with sales
        owner = ((rev * p["m"] - cost) * (1 - TAX) - wc + lo) * (1 - LEAK)
        usd = owner / (FX * (1 + p["fx"]) ** i)
        pv += usd / (1 + p["r"]) ** (i - 0.35)    # counted from Dec 2026, mid-year
        if show: print(f"  FY{2027+i}: subs {s:5.2f}m rev R{rev:6.0f} new {adds:4.2f}m cost R{cost:5.0f} owner R{owner:5.0f} = ${usd:4.0f}m")
    # (income per subscriber was flat in rand for ten years; it rose 2.5% in FY2026 and about 3% in H1 FY2027)
    # end value: subscribers then grow 1% a year, income with prices; cost only for lost subs and that 1%
    keep = ((rev * p["m"] - s * (p["ch"] + .01) * c) * (1 - TAX) + lo) * (1 - LEAK)
    end = keep / (FX * (1 + p["fx"]) ** 10) * (1 + p["tg"]) / (p["r"] - p["tg"])
    pvend = end / (1 + p["r"]) ** 9.65
    eq = pv + pvend - (NETDEBT + MINORITY) / FX
    if show: print(f"  end-year steady owner R{keep:.0f}, end value ${end:.0f}m = {end/(keep/(FX*(1+p['fx'])**10)):.1f}x, share of value {pvend/(pv+pvend):.0%}")
    return eq / SH

def mix(**o): return sum(CHANCE[k] * value(k, **o) for k in CASES)

if __name__ == "__main__":
    # what profit would be if Cartrack only replaced lost subscribers (FY2026)
    before = 2236 + 841 + 139 - 80 - 62 - 118     # adj. EBITDA + sales staff + commission write-off - other capex - software - leases
    spend = 1078 + 317 + 841
    for ch in (.17, .19, .22):
        per = spend / (0.360 + ch * 2.302)
        st = (before - per * ch * 2.662) * (1 - TAX)
        print(f"FY2026 with no growth, churn {ch:.0%}: R{per:.0f} per new sub, after tax R{st:.0f}m = R{st/SH:.1f} a share (reported R32.2)")
    for k in CASES: print(k); v = value(k, True); print(f"  ${v:.1f} a share")
    print(f"weighted ${mix():.2f}")
    b = value("base")
    for n, o in {"churn 22%": dict(ch=.22), "churn 16%": dict(ch=.16), "cost per new sub +20%": dict(c=3600), "rand falls 5% a year": dict(fx=.05), "rand steady for ten years": dict(fx=0),
                 "discount 10%": dict(r=.10), "discount 12%": dict(r=.12), "income per sub flat": dict(a=0.0), "income and cost per sub both flat": dict(a=0.0, cg=0.0), "margin 58%": dict(m=.58), "growth half as fast": dict(g=[x/2 for x in CASES["base"]["g"]])}.items():
        print(f"base, {n}: ${value('base', **o):.1f} (vs {b:.1f}); weighted ${mix(**o):.1f}")

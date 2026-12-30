"""AGM fair value, three cases. USD millions, 10.92M diluted shares. Run: python3 cases_2026-12-30.py
Owners get only what is left after the equity that growth needs. Preferred stock is treated as a cost and as capital."""
SH, R, TAX = 10.92, 0.10, 0.21
# --- from reported to a normal year ---
ttm = 206.2
nes_ttm = 101.389+101.999+117.438+113.886
steps = [("last 12 months, profit to common, as reported", ttm),
 ("one-time late interest collected in Q2 2026 (7.4 before tax)", -7.4*.79),
 ("paper gains on swaps and hedges (reported less core)", -3.1),
 ("discount on bought tax credits (7.4), about 2 a year kept", -5.4),
 ("Q3 2026 spread for a full year, less higher costs", ((113.886*4)-(nes_ttm-7.4)-3.3+1.5)*.79),
 ("full year of the new preferred stock", -(36.0-31.99)),
 ("loan losses at 60 a year, not 41 (farm crash once in 40 years inside)", -19*.79)]
t = 0
for n, v in steps:
    t += v; print(f"{n:72}{v:8.1f}{v/SH:8.2f}")
print(f"{'normal year':72}{t:8.1f}{t/SH:8.2f}   on common equity 1,237.9: {100*t/1237.9:.1f}%, without bond losses 1,306.2: {100*t/1306.2:.1f}%")
# --- cases ---
A0 = 39.9e3          # earning assets, Q3 2026 average
E0 = 1306.2          # common equity without paper losses (they fade as bonds mature); paper loss 68.3 taken off value below
def run(nes, g1, g2, gT, cost_ratio, loss_bp, eqr, prefr, prefc, fees, hit=0, show=False):
    """nes: spread % path (yr1, yr5, yr10); g1 growth yrs1-5, g2 yrs 6-10, gT after; loss_bp of assets; eqr common/assets; hit: one-off after-tax loss in yr 3"""
    A, E, pv, out = A0*1.01, E0, 0, []
    for y in range(1, 11):
        g = g1 if y <= 5 else g2
        s = nes[0]+(nes[1]-nes[0])*(y-1)/4 if y <= 5 else nes[1]+(nes[2]-nes[1])*(y-5)/5
        An = A*(1+g); av = (A+An)/2
        rev = av*s/100+av*fees/100
        pre = rev*(1-cost_ratio)-av*loss_bp/1e4
        ni = pre*(1-TAX)-av*prefr*prefc-(hit if y == 3 else 0)
        q = E0/A0+(eqr-E0/A0)*min(y, 5)/5      # riskier loans need more equity: Tier 1 fell from 15.4% to 12.9% in under three years
        En = An*q
        d = ni-(En-E)
        pv += d/(1+R)**(y-.5); out.append((y, ni/SH, d/SH, ni/E*100, s)); A, E = An, En
    niT = ni*(1+gT) if not (hit and y == 3) else ni
    dT = niT-E*gT
    tv = dT/(R-gT); pv += tv/(1+R)**9.5
    pv -= 68.3*.6           # bond losses, partly recovered in time
    if show:
        for o in out:
            if o[0] in (1, 2, 3, 5, 10): print(f"   yr{o[0]:3}: profit/share {o[1]:6.2f}, to owners {o[2]:6.2f}, return on start equity {o[3]:5.1f}%, spread {o[4]:.2f}%")
    return pv/SH
K = {"weak": dict(nes=(1.12, 1.02, .98), g1=.03, g2=.025, gT=.025, cost_ratio=.31, loss_bp=20, eqr=.0370, prefr=.0155, prefc=.066, fees=.085, hit=150),
     "base": dict(nes=(1.16, 1.12, 1.09), g1=.07, g2=.045, gT=.03, cost_ratio=.285, loss_bp=15, eqr=.0355, prefr=.0152, prefc=.062, fees=.085),
     "good": dict(nes=(1.17, 1.17, 1.15), g1=.09, g2=.06, gT=.035, cost_ratio=.275, loss_bp=11, eqr=.0340, prefr=.0150, prefc=.060, fees=.085)}
W = {"weak": .28, "base": .47, "good": .18}
BREAK, WB = 15.0, .07   # owners nearly wiped out, as at Fannie Mae and Freddie Mac in 2008 (Farmer Mac itself fell about 90% then)
tot = WB*BREAK
for n, k in K.items():
    print(n); v = run(show=True, **k); tot += W[n]*v; print(f"   value {v:.2f}, weight {W[n]:.0%}")
print(f"break: value {BREAK:.2f}, weight {WB:.0%}")
print(f"weighted {tot:.2f}; x0.70 = {tot*.7:.2f}; x0.65 = {tot*.65:.2f}")
b = K["base"]
for r in (.09, .11, .12):
    R = r; print(f"at {r:.0%}: base {run(**b):.2f}, weighted {WB*BREAK+sum(W[n]*run(**k) for n, k in K.items()):.2f}")
R = .10
for d in (-.05, .05): print(f"base spread {d:+.2f} points: {run(**{**b, 'nes': tuple(x+d for x in b['nes'])}):.2f}")
for l in (10, 20, 25): print(f"base losses {l} bp of assets: {run(**{**b, 'loss_bp': l}):.2f}")
for e in (.0327, .040): print(f"base equity need {e:.2%} of assets: {run(**{**b, 'eqr': e}):.2f}")
for g in (.0, .03, .10): print(f"base growth first five years {g:.0%}: {run(**{**b, 'g1': g}):.2f}")
print(f"price to normal profit {169.66/17.74:.1f}x; without another crash or break, base only: {K and run(**b):.2f}")
lo, hi = .05, .25
for name in ("base",):
    lo, hi = .05, .25
    for _ in range(50):
        R = (lo+hi)/2
        if run(**K[name]) > 169.66: lo = R
        else: hi = R
    print(f"yearly return at $169.66 if the {name} case comes true: {R:.1%}")
lo, hi = .05, .25
for _ in range(50):
    R = (lo+hi)/2
    if WB*BREAK+sum(W[n]*run(**k) for n, k in K.items()) > 169.66: lo = R
    else: hi = R
print(f"yearly return at $169.66 on the weighted value: {R:.1%}")

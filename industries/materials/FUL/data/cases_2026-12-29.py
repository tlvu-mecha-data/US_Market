"""FUL cases, full study 2026-12-29. USD millions; run: python3 cases_2026-12-29.py"""
NET_DEBT = 2930   # company pro forma 4.2x x 713.5 = ~2,997 at Aug 29, 2026, less ~70 of Q4 cash after capex and dividends [Inference]
OTHER = 50        # grout settlement not yet booked (~40 before tax, ~30 after) + deferred purchase payments ~20
SHARES = 54.9

def oe(ebitda, onetime=45, pension=20, upkeep=118, tax=.27, wc=20):
    """yearly cash profit for the whole firm, before interest"""
    return (ebitda - onetime - pension - upkeep) * (1 - tax) - wc

def firm(o, g1, g2, gt, r):
    v = 0; c = o
    for y in range(1, 11):
        c *= 1 + (g1 if y <= 5 else g2)
        v += c / (1 + r) ** y
    return v + c * (1 + gt) / (r - gt) / (1 + r) ** 10

def share(ev, sh=SHARES): return (ev - NET_DEBT - OTHER) / sh

CASES = {  # ebitda, growth 1-5, growth 6-10, terminal, weight
 'weak': (650, .015, .015, .02, .30),
 'base': (720, .0375, .03, .025, .45),
 'good': (740, .070, .035, .025, .25),
}
if __name__ == '__main__':
    for r in (.09, .10, .11):
        t = 0; out = []
        for n, (e, a, b, c, w) in CASES.items():
            o = oe(e); ev = firm(o, a, b, c, r); s = share(ev, 56.5 if n == 'good' else SHARES); t += w * max(s, 0)
            out.append(f'{n}: OE {o:.0f} EV {ev:.0f} = {ev/e:.1f}x EBITDA, ${s:.2f}')
        print(f'{r:.0%}', ' | '.join(out), f'| weighted ${t:.2f}')
    print('sale of the whole company, EV/EBITDA -> per share', {m: round(share(m * 720), 1) for m in (7, 8, 9, 10, 11)})
    o = oe(720); i = 212 * .74
    print('owner earnings to shareholders', round(o - i), 'per share', round((o - i) / SHARES, 2), 'EV/OE now', round((46.71 * SHARES + NET_DEBT + OTHER) / o, 1), 'EV/EBITDA', round((46.71 * SHARES + NET_DEBT + OTHER) / 720, 2))
    print('10m EBITDA = per share', round(firm(oe(730), .0375, .03, .025, .1) / SHARES - firm(oe(720), .0375, .03, .025, .1) / SHARES, 2))

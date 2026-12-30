"""AGM: 1980s farm crash test on the loans of Sept 30, 2026. USD millions. Run: python3 stress_2026-12-30.py
Books: 10-Q Sept 30, 2026 (tables 20, 22, 24). Loss rates are ours; life insurers lost 6.8% of their farm book in
1984-89 (USDA AER-725), the regulator's worst two years are 4.18% (Iowa, Minnesota, Illinois, 1983-84)."""
farm = {"crops": 7664, "permanent plantings": 2601, "livestock": 3315, "part-time": 386, "storage/processing": 1096}
infra = {"power": 4548, "renewable": 3594, "broadband": 1976}
cases = {  # farm loss % by line, infrastructure loss %, fall in yearly profit before losses, years
 "bad farm years":        (dict(zip(farm, (1.0, 3.0, 1.0, 1.0, 4.0))),  dict(zip(infra, (0.0, 1.0, 3.0))), 0.10, 4),
 "1980s, milder loans":   (dict(zip(farm, (4.0, 8.0, 4.0, 3.0, 8.0))),  dict(zip(infra, (0.0, 1.0, 3.0))), 0.25, 6),
 "1980s as insurers lost":(dict(zip(farm, (6.0, 10.0, 6.0, 5.0, 9.0))), dict(zip(infra, (0.2, 2.0, 5.0))), 0.30, 6),
 "both books at once":    (dict(zip(farm, (6.0, 10.0, 6.0, 5.0, 9.0))), dict(zip(infra, (0.5, 6.0, 15.0))), 0.40, 6),
}
PRE = 349.5        # yearly profit before loan losses, tax and preferred, Q3 2026 pace (see cases script)
PREF, TAX, CORE, MIN = 36.0, 0.21, 1910.9, 1176.3   # core capital held and legal minimum, Sept 30, 2026
COMMON = 1306.2    # common equity without paper bond losses
print(f"{'':26}{'farm':>7}{'%':>6}{'infra':>7}{'total':>7}{'2 worst yrs':>13}{'core cap low':>14}{'over min':>10}{'common after':>14}{'%':>6}")
for n, (f, i, cut, yrs) in cases.items():
    lf = sum(farm[k]*v/100 for k, v in f.items()); li = sum(infra[k]*v/100 for k, v in i.items()); L = lf+li
    p = PRE*(1-cut)
    net = lambda loss, y: (p*y-loss)*(1-TAX)-PREF*y          # no common dividend while it lasts
    two = net(0.6*L, 2); allyrs = net(L, yrs)
    low = CORE+min(two, 0)
    print(f"{n:26}{lf:7.0f}{100*lf/sum(farm.values()):6.1f}{li:7.0f}{L:7.0f}{two:13.0f}{low:14.0f}{low-MIN:10.0f}{COMMON+allyrs:14.0f}{100*(COMMON+allyrs)/COMMON:6.0f}")
# how much loss in the two worst years would use up the cushion over the legal minimum, no growth, normal profit cut 40%
p = PRE*0.6*2; need = (CORE-MIN-PREF*2)/(1-TAX)+p
print(f"loss in two years that uses up the ${CORE-MIN:.0f}M cushion: ${need:.0f}M = {100*need/(sum(farm.values())+sum(infra.values())):.1f}% of all direct loans, or {100*need/sum(farm.values()):.1f}% of the farm book")
# dearer funding: notes that mature within a year, Sept 30, 2026 (Webull copy of the 10-Q balance sheet)
for bp in (25, 50, 100):
    c = 13164*bp/1e4; print(f"new notes {bp} bp dearer against the market on the $13,164M due within a year: ${c:.0f}M before tax, ${c*(1-TAX)/10.92:.2f} a share")

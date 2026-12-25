# ADBE — Reading log

| Date | Document | Key points | Effect on thesis |
|---|---|---|---|
| 2026-12-25 | US_Market second study (`research_us_market.md`): 10-Ks FY2014–25, FY2026 8-K, 10-Qs, 2026 proxy, Form 4s | ~$44.5B of buybacks in FY2021–26 near $380 a share; old chief sold 300,000 shares in 2026; $150M settlement; order book +3.7% | Our value $254, buy $152 |
| 2026-12-17 | FY2026 results 8-K Ex. 99.1 (filed 2026-12-09) | Revenue +12%, OCF $10.45B, owner earnings $8.1B, ARR $28.1B +9.5%; FY2027 guide ARR +3%, Creativity flat | Cash flow falsifiers clean; growth falsifier 1 likely firing |
| 2026-12-17 | Owner's my-agent research file (commit 20d0cb4) | Imported to data/; trigger $257 at 12× owner earnings; floor $176 | Base of this folder |

## 2026-12-25 full deep dive (Duet)
- Read: eleven 10-Ks FY2015-FY2025 (results discussion, buybacks, purchases, legal, parts of the business section), 10-Q Aug 2026, FY2026 release in full, Q4 call and proxy through summaries, Justice Department settlement.
- Corrected from the Dec 18 note: the FTC case is settled (March 13, 2026, $75M + $75M of free services); growth 4% and a 14x sale were too hopeful after the FY2027 guide (ARR ~+3%, creative flat); profit 6,800 was cut by hand for AI, now 7,638 as earned with the risk in growth, multiple and margin of safety; shares 386M.
- Correction to `data/my_agent_research_adbe.md`: "limited barriers to entry" and "customer price sensitivity" were already in the FY2022 risk factors; only their place in the business section is new in FY2025.
- Traps: FY2020 profit holds a one-time tax gain; FY2024 holds the $1B Figma fee; FY2016 and FY2021 have 53 weeks and so will FY2027 (~$520M of sales); reported ARR is re-based for currency each December (FY2025 25.20 published, ~25.66 implied by the FY2026 growth rate); from FY2026 one segment, from FY2027 three lines of subscription sales.
- 10-K wording of what drives growth: "net new subscriptions" to FY2018-21, "migrating our customers to higher valued subscription offerings" first in FY2023.
- sec.gov is blocked from the shell; the browser opens it.
- `valuation.yaml` is edited by hand now; `make_valuations.py` skips ADBE.
- TODO mid-January 2027: FY2026 10-K (unvested shares, purchase contracts, advertising, exact share count). Mid-March 2027: Q1 FY2027, first quarter with the three lines.
- Webull's insider list hides the side on some rows: it showed neither the old chief's sales (300,000 shares in 2026) nor a director's purchase (10,000 at $194.51). Check Form 4 filings or the press.

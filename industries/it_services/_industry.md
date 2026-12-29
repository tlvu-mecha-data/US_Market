# Industry: IT services (consulting, outsourcing, government IT, IT resellers)

Wind: neutral (headwind risk from AI)  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-25 (ACN full deep dive; CTSH 2026-12-24; the rest 2026-12-18)
Valuation type: Operating (EV / owner earnings). Stock pay is a cost.

> **Verdict in one paragraph.** IT services firms sell people's time (consultants, engineers, outsourcing teams). Good ones
> earn steady 12-16% margins with little capital (ROIC 20-45%), and pay most of it out. In 2026 the market decided that AI
> coding and agents will shrink billable hours: Accenture fell from $283 to a $116 low, EPAM and Amdocs halved [Fact:
> Webull]. That fear may be partly right (we can't know yet), but it has made the best names **cheap for the first time in
> this whole project**: **Cognizant (corrected 2026-12-24: ~10% a year at $60.64, buy price $40, was $57)** and **Accenture (corrected 2026-12-25: ~6% a year at $225.76, buy price $115, was $169)**,
> then Leidos (~12%, government IT). Amdocs is cheaper still, but its largest-customer fight with T-Mobile and a 14-18%
> revenue fall guided for FY2027 make it too hard. Wind: **neutral with AI headwind risk**: demand to install AI is real,
> but price per project is likely to fall.

> Labels: **[Fact]** company filings or SEC data · **[Inference]** our own reasoning · **[Reference]** news or third party.
> Numbers: SEC EDGAR companyfacts pulled 2026-12-18 by `data/peer_metrics.py` (20 companies incl. neighbours filed in
> business_services: BAH, IT, G, EXLS) and `data/latest_quarter.py`; prices Webull close 2026-12-17. Foreign filers (INFY,
> WIT, GIB) left out.

## 1. Industry economics

| Group | Companies | Economics |
|---|---|---|
| Global consulting and outsourcing | ACN, CTSH, EPAM, G, EXLS | Margins 10-16%, capex ~1-2% of sales, pay out most profit |
| Government IT and services | LDOS, CACI, SAIC, BAH, PSN | Margins 7-12%; clearances and incumbency; budget risk |
| Resellers / infrastructure | CDW, KD, DXC, UIS, RXT | Thin margins (Kyndryl, DXC, Unisys, Rackspace shrinking or loss-making); CDW the exception |
| Telecom software and services | DOX | Long contracts with few big telecoms |

- **AI is the big unknown.** If AI tools cut the hours needed for coding, testing and support by 30-50%, revenue per client
  falls unless firms move to fixed-price or outcome pricing. Cognizant cut 2026 growth guidance twice though margins hit a
  record in Q3 2026 [Reference: Finviz]. We use modest growth (4-6%) and lower exit multiples (14-16x) for that reason.
- **Government IT**: spending cuts in 2025 (DOGE) then recovery; margins at Leidos are above their 10-year range.

## 2. Peer table

USD millions; FY = last fiscal year in SEC data. ROE on start-of-year equity (n/m when equity is negative or tiny).
| Ticker | FY | Revenue | Op. margin last | Op. margin 10y avg | Worst 10y | ROE 5y | ROIC 5y | Retained (company) | Retained per share 10y | Revenue growth 10y | Net debt/EBITDA | SBC/revenue |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ACN | 2026 | 74,183 | 15% | 15% | 14% | 30% | 45% |  | 13c | 8% | -0.2 | 3% |
| CDW | 2025 | 22,424 | 7% | 7% | 6% | 80% | 20% | 30c | 13c | 6% | 2.6 |  |
| CTSH | 2025 | 21,108 | 16% | 15% | 13% | 18% | 22% | 29c | 7c | 5% | -0.3 | 1% |
| LDOS | 2025 | 17,174 | 12% | 8% | 4% | 21% | 13% | 51c | 48c | 13% | 1.5 | 1% |
| KD | 2025 | 15,092 | 3% | -3% | -10% | -16% | -3% |  |  |  | 3.9 | 0% |
| DXC | 2025 | 12,644 | 8% | 10% | 6% | 4% | 13% |  |  | 6% | 0.8 | 1% |
| BAH | 2025 | 11,217 | 9% | 9% | 5% | 61% | 21% |  | 20c |  | 2.7 | 1% |
| CACI | 2026 | 9,568 | 10% | 8% | 7% | 13% | 10% | 5c | 12c | 10% | 4.7 | 1% |
| SAIC | 2025 | 7,262 | 7% | 7% | 5% | 22% | 11% |  | 14c | 5% | 4.2 | 1% |
| IT | 2025 | 6,497 | 16% | 15% | -0% | 183% | 42% |  | 12c | 12% | 1.0 | 2% |
| PSN | 2025 | 6,364 | 7% | 5% | 2% | 7% | 8% | 23c |  |  | 1.4 | 1% |
| EPAM | 2025 | 5,457 | 10% | 12% | 10% | 16% | 36% | 4c | 9c | 20% | -2.0 | 3% |
| G | 2025 | 5,080 | 15% | 13% | 11% | 24% | 17% | 24c | 12c |  | 0.4 | 2% |
| DOX | 2026 | 4,697 | 15% | 14% | 11% | 15% | 15% |  | 8c | 2% | 0.9 |  |
| RXT | 2025 | 2,686 | -4% | -12% | -33% | 74% | -13% |  |  |  | 52.1 | 2% |
| EXLS | 2025 | 2,088 | 15% | 12% | 6% | 22% | 25% |  | 17c |  | -0.1 | 4% |
| UIS | 2025 | 1,950 | 4% | 5% | 3% | n/m | -49% |  |  | -4% | 3.2 | 1% |
| TASK | 2025 | 1,184 | 12% | 8% | -7% | 7% | 9% | 119c |  |  | 0.2 | 3% |
| NTCT | 2025 | 859 | 13% | -3% | -45% | -3% | -2% |  |  | -1% |  | 7% |
| INOD | 2025 | 252 | 16% | 5% | -13% | 22% | 60% | 51c | 122c | 16% |  | 4% |

## 3. Deep dives (2026-12-18, lean)

| Ticker | Intrinsic | Buy price | Price 2026-12-17 | EV/OE | Expected return at price | Margin | Note |
|---|---|---|---|---|---|---|---|
| CTSH (redone 2026-12-24) | $57 | **$40** | $60.64 | 15.0x after deals | 10.5% | 30% | ~$750M a year of deals now counted |
| ACN (redone 2026-12-25) | $165 | **$115** | $225.76 | 15.9x before deals, 27.5x after | 6.4% | 30% | Best business here; ~$3.8B a year of deals now counted, ~$8B planned for FY2027 |
| LDOS | $160 | **$88** | $134.74 | 14.4x | 11.6% | 30% | Normal margin 10.5% |
| EPAM | $174 | **$104** | $149.23 | 14.8x | 9.9% | 35% | Profits flat since 2021 |
| CDW | $131 | **$67** | $180.30 | 19.8x | 3.0% | 30% | Leveraged reseller |
| CACI | $492 | **$212** | $696.85 | 24.0x | 1.9% | 30% | Debt-funded deals |

All Watch. **Watch not now:** SAIC, BAH, G, EXLS, IT (Gartner, research). **Too hard:** DOX (T-Mobile dispute, FY2027
revenue guided -14 to -18% [Reference: Finviz, Light Reading]), KD, DXC, UIS, RXT (shrinking or loss-making, leverage),
PSN (poor 10-yr returns), NTCT, TASK, INOD (one big customer, AI data labelling boom).

## 4. Method notes

- OE before interest from GAAP operating income (SBC expensed), deal amortisation added back after tax. Leidos valued on a
  10.5% normal margin (12.3% TTM). Accenture's recurring "business optimisation" costs left in as a cost.
- TODO: Leidos Q3 2026 debt (FY2025 figure used).
- 2026-12-24 (CTSH deep dive): IT services firms buy companies every year. Take that spending out of owner earnings, or count only growth without deals. ACN done 2026-12-25. TODO: redo EPAM, CACI and LDOS this way.
- Split growth into own work, deals and resold third-party products. At Cognizant 4.3% growth in 9M 2026 was only ~1.2% own work.
- 2026-12-25 (ACN deep dive): Accenture's own growth ran ~3% a year in FY2023-26 against ~8% in FY2018-22. Purchases took 5% of sales a year since FY2016 and cost ~2.1 times the sales they brought; the September 2026 security deal cost ~20 times. Its 10-Ks never give the bought part of growth; the calls do.
- 2026-12-29 (CINT full study): engineering firms compared on 12 months to Sep 2026: CI&T operating margin 10.6% and Q3 sales +15%; EPAM 10.5%, +2%; Globant 6.5%, -1%; Grid Dynamics 1.7%, +10%; Endava at a loss, -8% (March quarter). [Webull] For firms with staff in Brazil, add the payroll tax that goes from 10% of pay (2026) to 15% (2027) and 20% (2028). [Fact: CI&T 20-F] Globant and others with Brazilian staff not checked for it.

# US screen, first version (2026-12-17)

Data: SEC EDGAR annual reports (10-K XBRL), up to 10 fiscal years per company. Universe: NYSE/Nasdaq companies with net income of at least $250M in 2024 or 2025.

Tests: median ROE on beginning-of-year equity >= 15% and at most one year under 10%; no loss years; retained earnings earn >= 20 cents a year per $1 kept; net debt <= 4 years of earnings; share count not growing over 2% a year. Industry wind ratings and the known-issues list are Claude's judgement (marked guess), not data.

Read with care: numbers come straight from company XBRL tags, which are sometimes missing or mislabelled. A company with tiny or negative equity (big buybacks) shows a huge ROE; it is judged on return on capital (equity + debt) instead. Banks and insurers skip the debt and cash flow tests. Industry comes from the SEC's SIC code, so a few companies sit in odd groups (Nike under rubber and plastics, for example).

Result: 136 pass, 596 fail the numbers, 288 too hard.

## Strong tailwind industries (11 companies)

### Electrical equipment and grid

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| WWD | Woodward, Inc. | 16% | 15% | n/a (pays out almost everything) | 1.9 | medium |  |

### Internet platforms and data processing

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| FDS | FACTSET RESEARCH SYSTEMS INC | 33% | 42% | 49% | 2.0 | medium | very high ROE comes from leverage or buybacks (return on capital much lower) |
| GOOG | Alphabet Inc. | 33% | 22% | 87% | -0.8 | high | known issue: US antitrust cases on search and ad tech; remedies could change economics [guess from Claude knowledge to mid-2026 - verify] |
| META | Meta Platforms, Inc. | 31% | 29% | 54% | -0.4 | high | known issue: Regulatory and antitrust pressure; very large AI capex [guess from Claude knowledge to mid-2026 - verify] |

### Semiconductors

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| NVDA | NVIDIA CORP | >100% | 54% | >100% | -0.0 | medium | 1 late filing notice(s) in 5 years |
| TXN | TEXAS INSTRUMENTS INC | 51% | 49% | n/a (pays out almost everything) | 1.7 | high | free cash flow only 54% of earnings over 5 years; buybacks/retained per share earned only 8% a year |
| AMAT | APPLIED MATERIALS INC /DE | 48% | 46% | 73% | -0.2 | low |  |
| MPWR | MONOLITHIC POWER SYSTEMS, INC. | 37% | 21% | 92% | -1.4 | medium | free cash flow only 69% of earnings over 5 years |
| CRUS | CIRRUS LOGIC, INC. | 18% | 17% | 48% | -2.4 | medium |  |

### Specialty contractors (electrical, mechanical)

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| FIX | COMFORT SYSTEMS USA INC | 37% | 26% | 63% | -1.3 | medium |  |
| EME | EMCOR Group, Inc. | 31% | 18% | 90% | -1.1 | medium |  |

## Tailwind industries (49 companies)

### Brokers, exchanges and trading

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| SEIC | SEI INVESTMENTS CO | 28% | 29% | 29% | -0.7 | medium | 2 amended annual reports in 5 years |
| CBOE | Cboe Global Markets, Inc. | 18% | 17% | 49% | -0.9 | medium |  |

### Business services (payments, security, other)

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| MA | Mastercard Inc | >100% | >100% | n/a (pays out almost everything) | 0.7 | high | goodwill larger than equity (growth by acquisition); known issue: Interchange fee litigation and regulation risk [guess from Claude knowledge to mid-2026 - verify] |
| ALLE | Allegion plc | 53% | 59% | 27% | 2.7 | medium | very high ROE comes from leverage or buybacks (return on capital much lower) |
| V | VISA INC. | 51% | 38% | n/a (pays out almost everything) | 0.5 | medium | known issue: DOJ antitrust suit over debit card practices [guess from Claude knowledge to mid-2026 - verify] |
| PAYX | PAYCHEX INC | 46% | 44% | n/a (pays out almost everything) | 2.0 | medium | goodwill larger than equity (growth by acquisition) |
| BR | BROADRIDGE FINANCIAL SOLUTIONS, INC. | 35% | 40% | 54% | 3.2 | medium | goodwill larger than equity (growth by acquisition) |
| ACN | Accenture plc | 30% | 35% | n/a (pays out almost everything) | -0.3 | low |  |
| PYPL | PayPal Holdings, Inc. | 20% | 18% | n/a (pays out almost everything) | 0.2 | medium |  |

### Communications equipment

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| UI | Ubiquiti Inc. | >100% | >100% | n/a (pays out almost everything) | -0.9 | medium | equity negative or near zero from buybacks: ROE meaningless, judged on return on capital |
| FN | Fabrinet | 20% | 18% | 27% | -2.4 | medium | free cash flow only 49% of earnings over 5 years |

### Computers and storage

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| AAPL | Apple Inc. | >100% | >100% | n/a (pays out almost everything) | 0.2 | medium | known issue: App Store antitrust rulings and risk to Google search payments [guess from Claude knowledge to mid-2026 - verify] |
| NTAP | NetApp, Inc. | >100% | 94% | n/a (pays out almost everything) | -1.0 | medium | goodwill larger than equity (growth by acquisition) |
| HPQ | HP INC |  |  | n/a (pays out almost everything) | 1.9 | high | equity negative or near zero from buybacks: ROE meaningless, judged on return on capital; goodwill larger than equity (growth by acquisition); buybacks/retained per share earned only 3% a year |

### Credit bureaus and data

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| MCO | MOODYS CORP /DE/ | 77% | 69% | 31% | 2.2 | high | equity negative or near zero from buybacks: ROE meaningless, judged on return on capital; goodwill larger than equity (growth by acquisition) |

### Defense and navigation electronics

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| GRMN | GARMIN LTD | 20% | 20% | 24% | -1.9 | low |  |

### Defense, ships and missiles

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| LMT | LOCKHEED MARTIN CORP | 78% | >100% | n/a (pays out almost everything) | 3.1 | high | equity negative or near zero from buybacks: ROE meaningless, judged on return on capital; goodwill larger than equity (growth by acquisition) |

### Electronic components

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| APH | AMPHENOL CORP /DE/ | 32% | 29% | 46% | 1.4 | low |  |
| HUBB | HUBBELL INC | 26% | 22% | 27% | 2.6 | medium |  |

### Equipment rental and business services

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| ROL | ROLLINS INC | 37% | 34% | 71% | 1.1 | medium | goodwill larger than equity (growth by acquisition) |

### HVAC and other machinery

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| LII | LENNOX INTERNATIONAL INC | >100% | >100% | n/a (pays out almost everything) | 1.8 | medium | equity negative or near zero from buybacks: ROE meaningless, judged on return on capital |
| CW | CURTISS WRIGHT CORP | 17% | 17% | 22% | 1.4 | medium |  |

### Hospitals and care facilities

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| ENSG | ENSIGN GROUP, INC | 20% | 19% | 24% | -1.5 | medium |  |

### Insurance brokers

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| ERIE | ERIE INDEMNITY CO | 28% | 28% | 39% | -0.7 | low |  |

### Measurement and test instruments

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| MTD | METTLER TOLEDO INTERNATIONAL INC/ | >100% | >100% | n/a (pays out almost everything) | 2.5 | medium | equity negative or near zero from buybacks: ROE meaningless, judged on return on capital |
| WAT | WATERS CORP /DE/ | >100% | 38% | n/a (pays out almost everything) | 1.3 | medium | equity negative or near zero from buybacks: ROE meaningless, judged on return on capital |
| KLAC | KLA CORP | >100% | 96% | n/a (pays out almost everything) | 1.1 | low |  |
| ROK | ROCKWELL AUTOMATION, INC | 36% | 40% | n/a (pays out almost everything) | 2.6 | high | very high ROE comes from leverage or buybacks (return on capital much lower); goodwill larger than equity (growth by acquisition) |
| TT | Trane Technologies plc | 32% | 24% | n/a (pays out almost everything) | 1.1 | medium |  |
| A | AGILENT TECHNOLOGIES, INC. | 23% | 22% | n/a (pays out almost everything) | 1.2 | medium |  |

### Medical devices and supplies

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| EW | Edwards Lifesciences Corp | 31% | 24% | 60% | -1.6 | medium | free cash flow only 48% of earnings over 5 years |
| RMD | RESMED INC | 27% | 25% | 35% | -0.6 | medium | 2 amended annual reports in 5 years |
| WST | WEST PHARMACEUTICAL SERVICES INC | 24% | 18% | 25% | -1.1 | medium | free cash flow only 68% of earnings over 5 years |
| ISRG | INTUITIVE SURGICAL INC | 16% | 17% | 44% | -2.6 | medium |  |

### Networking and peripherals

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| FTNT | Fortinet, Inc. | 75% | 46% | n/a (pays out almost everything) | -0.9 | medium | equity negative or near zero from buybacks: ROE meaningless, judged on return on capital |
| CSCO | CISCO SYSTEMS, INC. | 27% | 27% | n/a (pays out almost everything) | 1.2 | medium | goodwill larger than equity (growth by acquisition) |
| LOGI | LOGITECH INTERNATIONAL S.A. | 27% | 28% | 49% | -2.7 | low |  |
| FFIV | F5, INC. | 18% | 20% | n/a (pays out almost everything) | -2.4 | medium | buybacks/retained per share earned only 9% a year |

### Other financial services (cards, exchanges)

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| AXP | AMERICAN EXPRESS CO | 35% | 34% | 40% | 0.9 | medium |  |
| SYF | Synchrony Financial | 24% | 21% | n/a (pays out almost everything) | 0.1 | medium |  |

### Property and casualty insurance

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| KNSL | Kinsale Capital Group, Inc. | 33% | 24% | 49% | 0.1 | medium |  |
| RLI | RLI CORP | 30% | 24% | 38% | 0.1 | medium |  |
| PGR | PROGRESSIVE CORP/OH/ | 27% | 26% | 46% | -0.4 | medium |  |

### Software

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| MSFT | MICROSOFT CORP | 43% | 43% | 60% | -0.3 | low |  |
| ADBE | ADOBE INC. | 38% | 33% | n/a (pays out almost everything) | -0.1 | medium | goodwill larger than equity (growth by acquisition) |
| PAYC | Paycom Software, Inc. | 31% | 35% | 43% | -0.9 | low |  |
| CDNS | CADENCE DESIGN SYSTEMS INC | 30% | 30% | 44% | -3.0 | medium |  |
| INTU | INTUIT INC. | 19% | 32% | n/a (pays out almost everything) | 0.8 | medium |  |
| VEEV | VEEVA SYSTEMS INC | 16% | 18% | 23% | -9.2 | medium |  |

## Neutral industries (69 companies)

### Apparel and textiles

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| CTAS | CINTAS CORP | 40% | 35% | n/a (pays out almost everything) | 1.2 | medium |  |
| LULU | lululemon athletica inc. | 40% | 34% | 50% | -1.1 | medium |  |

### Appliances and consumer electronics

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| AOS | SMITH A O CORP | 26% | 24% | n/a (pays out almost everything) | -0.1 | medium |  |
| AYI | ACUITY INC. (DE) | 19% | 19% | 23% | 0.1 | medium |  |

### Asset managers

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| AMP | AMERIPRISE FINANCIAL INC | 66% | 45% | n/a (pays out almost everything) | -3.5 | medium |  |
| FHI | FEDERATED HERMES, INC. | 27% | 30% | 27% | -0.7 | medium |  |
| TROW | PRICE T ROWE GROUP INC | 24% | 28% | n/a (pays out almost everything) | -1.7 | medium | buybacks/retained per share earned only 9% a year |
| HLI | HOULIHAN LOKEY, INC. | 22% | 20% | 35% | -3.2 | medium |  |

### Auto dealers and parts retail

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| ORLY | O REILLY AUTOMOTIVE INC | >100% | >100% | n/a (pays out almost everything) | 2.4 | medium | equity negative or near zero from buybacks: ROE meaningless, judged on return on capital |
| CASY | CASEYS GENERAL STORES INC | 19% | 19% | 21% | 3.2 | medium |  |
| AZO | AUTOZONE INC |  |  | n/a (pays out almost everything) | 3.4 | medium | equity negative or near zero from buybacks: ROE meaningless, judged on return on capital |

### Banks

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| AX | Axos Financial, Inc. | 19% | 18% | 22% | -1.7 | medium | 1 late filing notice(s) in 5 years |
| MBIN | Merchants Bancorp | 19% | 19% | 24% | 13.3 | medium |  |

### Beverages

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| KO | COCA COLA CO | 46% | 41% | n/a (pays out almost everything) | 2.7 | medium | very high ROE comes from leverage or buybacks (return on capital much lower) |

### Construction and mining machinery

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| DOV | DOVER Corp | 30% | 24% | 46% | 1.5 | medium | free cash flow only 67% of earnings over 5 years |

### Consumer and commercial lenders

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| SLM | SLM Corp | 34% | 24% | 40% | 2.5 | medium |  |
| ENVA | Enova International, Inc. | 21% | 18% | 28% | 19.2 | medium |  |

### Engines and farm machinery

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| DE | DEERE & CO | 32% | 31% | 30% | 1.4 | medium |  |

### Entertainment

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| NFLX | NETFLIX INC | 37% | 35% | 51% | 0.6 | medium |  |

### Fabricated metal products

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| MAS | MASCO CORP /DE/ | >100% | >100% | n/a (pays out almost everything) | 2.7 | medium | equity negative or near zero from buybacks: ROE meaningless, judged on return on capital |
| PH | Parker-Hannifin Corp | 25% | 25% | 41% | 2.7 | medium |  |
| SSD | Simpson Manufacturing Co., Inc. | 24% | 19% | 32% | -0.2 | medium |  |
| WTS | WATTS WATER TECHNOLOGIES INC | 19% | 15% | 29% | -0.7 | medium |  |

### Grocery

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| SFM | Sprouts Farmers Market, Inc. | 30% | 26% | 70% | -0.7 | medium |  |

### Home improvement retail

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| HD | HOME DEPOT, INC. | >100% | >100% | n/a (pays out almost everything) | 3.7 | high | equity negative or near zero from buybacks: ROE meaningless, judged on return on capital; goodwill larger than equity (growth by acquisition) |
| TSCO | TRACTOR SUPPLY CO /DE/ | 52% | 48% | n/a (pays out almost everything) | 1.4 | medium | free cash flow only 57% of earnings over 5 years |
| FAST | FASTENAL CO | 35% | 34% | 46% | -0.1 | medium |  |

### Homebuilders

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| IBP | Installed Building Products, Inc. | 43% | 37% | 50% | 2.2 | medium |  |
| NVR | NVR INC | 43% | 41% | 37% | -1.3 | medium |  |
| PHM | PULTEGROUP INC/MI/ | 28% | 25% | 35% | -0.7 | medium | free cash flow only 55% of earnings over 5 years |
| MHO | M/I HOMES, INC. | 24% | 19% | 23% | -1.4 | medium | free cash flow only 42% of earnings over 5 years |

### Household and personal products

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| PG | PROCTER & GAMBLE Co | 31% | 31% | n/a (pays out almost everything) | 1.9 | medium |  |

### IT services

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| CTSH | COGNIZANT TECHNOLOGY SOLUTIONS CORP | 18% | 17% | n/a (pays out almost everything) | -0.6 | medium | buybacks/retained per share earned only 8% a year |

### IT services and systems

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| VRSK | Verisk Analytics, Inc. | >100% | 35% | n/a (pays out almost everything) | 3.1 | medium | goodwill larger than equity (growth by acquisition) |
| ADP | AUTOMATIC DATA PROCESSING INC | 85% | 50% | n/a (pays out almost everything) | 0.2 | medium |  |
| JKHY | JACK HENRY & ASSOCIATES INC | 25% | 24% | 24% | 0.1 | medium |  |
| LDOS | Leidos Holdings, Inc. | 21% | 19% | 26% | 3.7 | medium | goodwill larger than equity (growth by acquisition) |

### Industrial and other distribution

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| GWW | W.W. GRAINGER, INC. | 65% | 49% | n/a (pays out almost everything) | 1.0 | medium |  |
| POOL | POOL CORP | 56% | 80% | 30% | 2.4 | medium |  |
| WSO | WATSCO INC | 27% | 20% | 49% | -0.5 | medium |  |

### Industrial machinery

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| LRCX | LAM RESEARCH CORP | 66% | 55% | n/a (pays out almost everything) | -0.3 | medium |  |
| LECO | LINCOLN ELECTRIC HOLDINGS INC | 43% | 35% | 66% | 1.9 | medium |  |
| DCI | DONALDSON Co INC | 30% | 30% | 31% | 2.6 | medium |  |
| GGG | GRACO INC | 26% | 30% | 22% | -1.2 | medium |  |

### Logistics and travel services

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| BKNG | Booking Holdings Inc. | 57% | 30% | n/a (pays out almost everything) | 0.3 | medium | equity negative or near zero from buybacks: ROE meaningless, judged on return on capital |
| EXPD | EXPEDITORS INTERNATIONAL OF WASHINGTON INC | 37% | 31% | n/a (pays out almost everything) | -1.7 | high | buybacks/retained per share earned only 10% a year; 1 late filing notice(s) in 5 years |
| CHRW | C. H. ROBINSON WORLDWIDE, INC. | 36% | 38% | n/a (pays out almost everything) | 2.0 | medium | buybacks/retained per share earned only -1% a year |

### Management consulting and services

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| IT | GARTNER INC | >100% | 54% | n/a (pays out almost everything) | 1.3 | medium | goodwill larger than equity (growth by acquisition) |
| G | Genpact LTD | 24% | 21% | 35% | 0.6 | medium |  |

### Restaurants

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| EAT | BRINKER INTERNATIONAL, INC | >100% | >100% | n/a (pays out almost everything) | 1.0 | medium | equity negative or near zero from buybacks: ROE meaningless, judged on return on capital |
| SBUX | STARBUCKS CORP | >100% | 83% | n/a (pays out almost everything) | 3.5 | high | equity negative or near zero from buybacks: ROE meaningless, judged on return on capital; buybacks/retained per share earned only -4% a year |
| TXRH | Texas Roadhouse, Inc. | 30% | 22% | >100% | -0.4 | medium |  |

### Rubber and plastics

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| DECK | DECKERS OUTDOOR CORP | 39% | 32% | 71% | -2.1 | medium |  |
| NKE | NIKE, Inc. | 33% | 34% | n/a (pays out almost everything) | 0.1 | high | buybacks/retained per share earned only 5% a year; known issue: Sales decline and turnaround under new CEO [guess from Claude knowledge to mid-2026 - verify] |
| CSL | CARLISLE COMPANIES INC | 31% | 21% | n/a (pays out almost everything) | 1.9 | medium |  |

### Specialty and title insurance

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| NMIH | NMI Holdings, Inc. | 18% | 19% | 25% | -0.1 | medium |  |

### Specialty chemicals and coatings

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| NEU | NEWMARKET CORP | 37% | 40% | 48% | 1.9 | medium |  |
| RPM | RPM INTERNATIONAL INC/DE/ | 26% | 24% | 37% | 3.4 | medium |  |

### Specialty retail

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| ULTA | Ulta Beauty, Inc. | 59% | 43% | n/a (pays out almost everything) | -0.4 | medium |  |
| DKS | DICK'S SPORTING GOODS, INC. | 45% | 29% | n/a (pays out almost everything) | -1.3 | medium | free cash flow only 66% of earnings over 5 years |
| ASO | Academy Sports & Outdoors, Inc. | 35% | 32% | 26% | 0.4 | medium |  |

### Trucking and ground transport

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| ODFL | OLD DOMINION FREIGHT LINE, INC. | 31% | 26% | 29% | -0.1 | medium |  |

### Trucks and auto parts

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| ALSN | Allison Transmission Holdings Inc | 63% | 59% | n/a (pays out almost everything) | 2.1 | high | very high ROE comes from leverage or buybacks (return on capital much lower); goodwill larger than equity (growth by acquisition) |
| GNTX | GENTEX CORP | 18% | 19% | n/a (pays out almost everything) | -0.4 | medium | buybacks/retained per share earned only 5% a year |

### Warehouse clubs and general merchandise

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| BJ | BJ's Wholesale Club Holdings, Inc. | 66% | 50% | 57% | 0.9 | high | equity negative or near zero from buybacks: ROE meaningless, judged on return on capital; free cash flow only 70% of earnings over 5 years |
| TGT | TARGET CORP | 32% | 28% | n/a (pays out almost everything) | 1.6 | medium | free cash flow only 68% of earnings over 5 years |
| COST | COSTCO WHOLESALE CORP /NEW | 32% | 29% | 44% | -1.8 | medium |  |
| DG | DOLLAR GENERAL CORP | 28% | 28% | n/a (pays out almost everything) | 2.4 | medium | buybacks/retained per share earned only 3% a year |
| WMT | Walmart Inc. | 20% | 18% | n/a (pays out almost everything) | 1.8 | medium |  |

## Headwind industries (7 companies)

### Apparel retail

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| TJX | TJX COMPANIES INC /DE/ | 63% | 59% | n/a (pays out almost everything) | -0.7 | high |  |
| ROST | ROSS STORES, INC. | 43% | 44% | 44% | -1.5 | high |  |

### Home and electronics retail

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| WSM | WILLIAMS SONOMA INC | 59% | 52% | n/a (pays out almost everything) | -1.0 | high |  |
| BBY | BEST BUY CO INC | 43% | 42% | n/a (pays out almost everything) | -0.5 | high | buybacks/retained per share earned only 4% a year |

### Packaged food

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| HSY | HERSHEY CO | 51% | 69% | 27% | 2.7 | high | very high ROE comes from leverage or buybacks (return on capital much lower) |

### Paper and packaging

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| KMB | KIMBERLY CLARK CORP | >100% | >100% | n/a (pays out almost everything) | 3.1 | high | equity negative or near zero from buybacks: ROE meaningless, judged on return on capital; revenue shrinking -1.2% a year; goodwill larger than equity (growth by acquisition); buybacks/retained per share earned only 8% a year |

### Staffing

| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |
|---|---|---|---|---|---|---|---|
| RHI | ROBERT HALF INC. | 30% | 30% | n/a (pays out almost everything) | -1.8 | high | buybacks/retained per share earned only -2% a year |

## Too hard pile and fails

884 companies. Full list with reasons: data/too_hard.csv. Most common reasons:

- 498 companies: ROE under #% in # years
- 417 companies: median ROE #% < #%
- 406 companies: # loss year(s) in #
- 267 companies: net debt = # years of earnings (> #)
- 251 companies: retained earnings earned #% a year per $# (< #%)
- 207 companies: share count growing #% a year (dilution)
- 68 companies: only # years of data (need #)
- 67 companies: return on capital #% < #%
- 50 companies: too hard industry: Judge on FFO and asset values, not ROE.
- 42 companies: too hard industry: Aging population, but results hinge on patents and trials.
- 41 companies: foreign filer (#-F/#-F), review by hand
- 28 companies: too hard industry: Commodity price taker

Well known names that did not pass, so you can judge whether the rules are too strict:

| Ticker | Name | Status | Reason |
|---|---|---|---|
| BA | BOEING CO | fail | 6 loss year(s) in 10; return on capital -11% < 15%; share count growing 6.0% a year (dilution); known issue (avoid): 737 MAX safety and quality failures, years of losses, heavy debt [guess from Claude knowledge to mid-2026 - verify] |
| AVGO | Broadcom Inc. | fail | share count growing 2.9% a year (dilution) |
| AMZN | AMAZON COM INC | fail | 1 loss year(s) in 10 |
| ORCL | ORACLE CORP | fail | return on capital 12% < 15%; net debt = 7.4 years of earnings (> 4) |
| SPGI | S&P Global Inc. | fail | share count growing 4.7% a year (dilution) |
| MSCI | MSCI Inc. | fail | net debt = 4.9 years of earnings (> 4) |
| WM | WASTE MANAGEMENT INC | fail | net debt = 8.8 years of earnings (> 4) |
| BRK-B | BERKSHIRE HATHAWAY INC | fail | 1 loss year(s) in 10; median ROE 13% < 15%; ROE under 10% in 3 years |
| CME | CME GROUP INC. | fail | median ROE 10% < 15%; ROE under 10% in 5 years |
| ICE | Intercontinental Exchange, Inc. | fail | median ROE 11% < 15%; ROE under 10% in 2 years; retained earnings earned 14% a year per $1 (< 20%); net debt = 7.1 years of earnings (> 4) |
| CRM | Salesforce, Inc. | fail | median ROE 7% < 15%; ROE under 10% in 6 years |
| SHW | SHERWIN WILLIAMS CO | fail | net debt = 4.2 years of earnings (> 4) |
| MCD | MCDONALDS CORP | fail | net debt = 4.8 years of earnings (> 4) |
| UNP | UNION PACIFIC CORP | fail | net debt = 4.5 years of earnings (> 4) |
| COKE | Coca-Cola Consolidated, Inc. | fail | 1 loss year(s) in 10; net debt = 4.7 years of earnings (> 4) |
| CPRT | COPART INC | fail | retained earnings earned 17% a year per $1 (< 20%) |
| UNH | UNITEDHEALTH GROUP INC | fail | retained earnings earned 13% a year per $1 (< 20%); known issue (avoid): 2025 DOJ investigation into Medicare Advantage billing, CEO change, guidance pulled; wait for clarity [guess from Claude knowledge to mid-2026 - verify] |
| JPM | JPMORGAN CHASE & CO | fail | median ROE 14% < 15%; ROE under 10% in 2 years |
| ELV | Elevance Health, Inc. | fail | retained earnings earned 17% a year per $1 (< 20%) |
| LLY | ELI LILLY & Co | too hard | 1 loss year(s) in 10; too hard industry: Aging population, but results hinge on patents and trials. |
| ZTS | Zoetis Inc. | too hard | numbers pass, but industry is in the too hard pile; too hard industry: Aging population, but results hinge on patents and trials. |
| BLK | BlackRock, Inc. | too hard | only 4 years of data (need 7) |
| TSLA | Tesla, Inc. | too hard | 4 loss year(s) in 10; median ROE 8% < 15%; ROE under 10% in 5 years; too hard industry: Capital heavy, EV and China price war.; known issue (avoid): Valuation far above earnings, key person and governance risk [guess from Claude knowledge to mid-2026 - verify] |

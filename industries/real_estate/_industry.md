# Industry: Real estate (REITs)

> **Rule change 2026-12-29:** the owner dropped the old 20%-a-year return test. Buy price is now fair value less the margin of safety, so buy prices here that rest on the old test are history. Current ones: `portfolio/watchlist.md`. <!-- buy-price-rule-2026-12-29 -->

Wind: neutral  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-21
Valuation type: Operating (EV / owner earnings, before interest)

> **Verdict: neutral.** REITs are bond-like: they must pay out ~90% of taxable income, so growth needs new shares or debt
> (share counts +30-110% in 5 years for PLD, O, EXR, ADC, REXR). ROE and the retained-earnings test don't fit; we use owner
> earnings before interest (net income - sale gains + 85% of D&A + interest) against EV. At 19-33x owner earnings, nothing is
> close to a 20%-a-year buy price; the best expected returns are ELS (~7%/yr), EXR, PLD and AMT (~4-5%).
> Lean study by US_Market (queue row 68d), 2026-12-21. Labels: [Fact] · [Inference] · [Reference].

## 1. Industry economics

- **Best sub-types for our rules:** land-like monopolies with little capex: manufactured-home communities (ELS, SUI), towers
  (AMT, SBAC), self-storage (PSA, EXR, CUBE), infill industrial (PLD, EGP, TRNO).
- **Weak sub-types:** offices (BXP, VNO, SLG, KRC: work-from-home), hotels (cyclical), senior housing (WELL, VTR: operator
  risk, priced at 50x+), mortgage REITs (AGNC, NLY: leverage, no moat), hospitals (MPT: tenant failures).
- **Rates:** the main swing factor; REIT values fell 2022-23 when rates rose. Debt 4-8x EBITDA is normal.
- **Wind:** neutral. Tailwinds: data centres, towers' data growth, ageing (senior housing). Headwinds: offices, retail
  bankruptcies, warehouse oversupply 2024-26.

## 2. Peer table

USD millions (FY2025); ratios 5-year averages. Source: SEC EDGAR companyfacts pulled 2026-12-21 (`data/peer_metrics_2026-12-21.csv`;
TTM details `data/ttm_2026-12-21.txt`). AVB and EQR are not found by the SEC ticker lookup; MAA and PLD XBRL facts stop at Q1 2026 (TODO).

| Ticker | Revenue FY | Net income FY | Op. margin 5y | ROE 10y | Revenue growth 5y | Revenue growth 10y | Net debt / EBITDA | Share count change 5y |
|---|---|---|---|---|---|---|---|---|
| PLD | 8,790 | 3,328 | 54% | 8% | 15% | n/m | 4.85 | 27% |
| AMT | 10,645 | 2,530 | 37% | 37% | 6% | 8% | 5.19 | 5% |
| EQIX | 9,217 | 1,350 | 17% | 6% | 9% | 13% | 4.06 | 11% |
| WELL | 10,838 | 937 | 8% | 4% | 19% | 11% | n/m | 63% |
| SPG | 6,365 | 4,624 | 50% | 71% | 7% | 2% | 6.00 | 6% |
| PSA | 4,824 | 1,784 | 62% | 21% | 11% | 7% | 3.06 | 1% |
| O | 5,749 | 1,059 | 28% | 4% | 28% | n/m | 0.02 | 78% |
| DLR | 6,113 | 1,309 | 11% | 5% | 9% | 13% | n/m | 32% |
| VICI | 4,006 | 2,775 | 88% | 10% | 27% | n/m | 4.41 | 36% |
| EXR | 3,378 | 974 | 47% | 19% | 20% | n/m | n/m | 63% |
| SBAC | 2,815 | 1,054 | 41% | -7% | 6% | 6% | 7.72 | -5% |
| CCI | 4,264 | 444 | 40% | -31% | -6% | 2% | 8.77 | 3% |
| MAA | 2,209 | 447 | 35% | 11% | 6% | 18% | n/m | 2% |
| ESS | 1,887 | 670 | 40% | 8% | 5% | 5% | n/m | -2% |
| CPT | 13 | 384 | 0% | 9% | 4% | n/m | n/m | 9% |
| INVH | 2,729 | 588 | 0% | 2% | 8% | 47% | n/m | 10% |
| ELS | 1,531 | 402 | 23% | 23% | 6% | 6% | 5.53 | 4% |
| SUI | 2,306 | 1,414 | 4% | 5% | 11% | 13% | 7.87 | 28% |
| CUBE | 1,123 | 334 | 0% | 11% | 11% | n/m | n/m | 18% |
| REXR | 1,003 | 212 | 0% | 4% | 25% | 27% | n/m | 92% |
| EGP | 721 | 257 | 0% | 12% | 15% | 12% | n/m | 34% |
| FR | 727 | 247 | 45% | 13% | 10% | n/m | 5.79 | 4% |
| TRNO | 476 | 403 | 0% | 6% | 21% | n/m | n/m | 51% |
| NNN | 926 | 390 | 64% | 8% | 7% | 7% | n/m | 9% |
| ADC | 718 | 204 | 49% | 6% | 24% | 26% | 5.70 | 112% |
| FRT | 1,279 | 411 | 43% | 12% | 9% | 6% | 5.01 | 14% |
| REG | 1,554 | 527 | 67% | 6% | 9% | n/m | 3.02 | n/m |
| KIM | 2,140 | 585 | 33% | 9% | 15% | 6% | 5.37 | 56% |
| GLPI | 1,595 | 825 | 74% | 5% | 7% | 11% | 4.70 | 27% |

## 3. Decisions (deep dives 2026-12-21, prices = Webull close 2026-12-21)

| Ticker | Price | Buy price | Intrinsic | EV/OE | Exp. return/yr | Note |
|---|---|---|---|---|---|---|
| ELS | 61.98 | **31** | 42 | 22x | ~7% | land under homes; tiny turnover |
| EXR | 155.20 | **62** | 102 | 21x | ~5% | interest estimated |
| PLD | 128.76 | **48** | 68 | 26x | ~4% | best logistics land |
| AMT | 199.07 | **64** | 108 | 23x | ~4% | towers |
| O | 58.23 | **14** | 38 | 19x | ~3% | net lease |
| EGP | 196.61 | **82** | 123 | 26x | ~3% | small-bay industrial |
| PSA | 320.59 | **95** | 148 | 25x | ~1% | |
| EQIX | 1,055.02 | **341** | 495 | 33x | ~0% | 2024 short report (yellow flag) |
| SPG | 219.53 | **46** | 119 | 22x | ~0% | best malls |

- **Too hard:** offices (BXP, VNO, SLG, KRC, DEI, CUZ, HPP), mortgage REITs (AGNC, NLY, STWD, BXMT), MPT, SVC, DHC, COLD, ARE (life-science office glut, losses), LINE.
- **Watch not now:** SBAC, CCI, VICI, GLPI, WELL, VTR, DLR, SUI, CUBE, REXR, TRNO, FR, NNN, ADC, FRT, REG, KIM, MAA, CPT, INVH, ESS, UDR.
- 2026-12-25 (MMI deep dive): for a property broker, look at overhead before the brokers' share. At MMI the share stayed near 62% for ten years while overhead rose 77% on 5% more revenue. Work out the revenue it needs to break even today, take what is owed to brokers and staff off the cash, and do not take a fall in forgivable loans to brokers for profit.
- 2026-12-25 (CHCI deep dive): for a building manager paid by its CEO's own partnership, split fees into steady ones and one-off deal fees. At Comstock the steady ones only cover costs. Read what the contract pays if it ends, above all if control changes (there: nothing).

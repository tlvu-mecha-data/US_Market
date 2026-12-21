# Industry: Life science tools and diagnostics

Wind: neutral  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-21
Valuation type: Operating (EV / owner earnings)

> **Verdict: neutral confirmed.** "Picks and shovels" for drug makers, labs and hospitals: high recurring consumables and service
> revenue, wide moats (installed base, process lock-in), but growth is mostly bought and demand swings with biotech funding, NIH
> budgets and China. After the 2020-22 COVID boom and 2023-24 bust, margins are back near normal and the stocks rallied hard in
> 2026; every name trades at 37-45x owner earnings except IQVIA (25x). Nothing is near a buy price.
> Lean study by US_Market (queue row 69), 2026-12-21. Medical labs (DGX, LH) are in Duet's healthcare_services study.
> Labels: [Fact] filings/SEC data · [Inference] ours · [Reference] third party.

## 1. Industry economics

- **How it makes money:** instruments are sold once (often at modest margin); consumables, reagents and service contracts follow
  for 10+ years (55-75% of sales recurring). Bioprocessing materials (filters, resins, media) are written into a drug's approved
  manufacturing process, so switching needs regulatory work. Trial-services firms (IQV, MEDP) sell people and data.
- **Cycle:** [Fact, SEC data] Worst operating margins in 10 years: TMO 13%, DHR 14%, A 16%, MTD 24%, WAT 25% - shallow dips, real
  businesses; revenue swung with COVID (TMO $32B → $45B → $43B). Customer funding drives orders: biotech venture money, NIH
  grants (cut in 2025 [Reference]), pharma capex (rising with US factory pledges after the 2025 tariff deals [Reference]).
- **Capital allocation:** [Fact] 5-year acquisitions: TMO $30B, DHR $17.7B, IQV $6.1B, AVTR $4.0B. 2026: TMO bought Clario
  ($8.9B), DHR Masimo ($9.9B), Waters merged with BD's biosciences/diagnostics unit. [Inference] We deduct a third of the 10-year
  average of deal spending from owner earnings.
- **Retained earnings test:** fails for almost all (TMO 2c, DHR 1c, A 7c, MTD 9c, WAT 4c per share 2020-25) because 2020-21
  COVID profits were the start point and later deals/buybacks were priced high. Only MEDP (23c) passes; IQV 19c borderline.
- **Wind:** neutral. Tailwind: biologics and GLP-1 manufacturing, US onshoring of drug plants, ageing. Headwind: NIH and
  academic budget cuts, China price cuts and local rivals, AI possibly cutting some trial and data work.

## 2. Key metrics

Recurring share of sales; organic growth; bioprocessing orders; book-to-bill and cancellations (trial firms); deal spending vs
owner earnings; China share.

## 3. Peer table

USD millions (latest fiscal year); ratios 5-year averages unless noted. ROE uses beginning-of-year equity. Source: SEC EDGAR
companyfacts pulled 2026-12-21 by `data/peer_metrics.py` (`data/peer_metrics_2026-12-21.csv`, `data/yearly_2026-12-21.csv`).
*Op. margin adj. = operating income + deal amortisation, over revenue. TECH (Bio-Techne) is not found by the SEC ticker lookup
(TODO). INCY (Incyte) is a drug maker filed here by its SEC code; it belongs with pharma_biotech.

| Ticker | Revenue FY | Net income FY | Op. margin 5y adj.* | Op. margin 10y | Worst op. margin 10y | ROE 5y (start eq.) | Return on tangible capital 5y | $ per $1 kept, per share 5y | Revenue growth 5y | Revenue growth 10y | FCF / NI 5y | Net debt / EBITDA | Acquisitions 5y ($M) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TMO | 44,556 | 6,704 | 24% | 18% | 13% | 16% | 47% | 0.02 | 7% | 10% | 1.01 | 3.33 | 30,263 |
| DHR | 24,568 | 3,614 | 29% | 20% | 14% | 11% | 83% | 0.01 | 2% | 5% | 1.19 | 2.54 | 17,651 |
| A | 7,551 | 1,457 | 24% | 20% | 16% | 22% | 45% | 0.07 | 4% | 6% | 0.97 | 0.91 | 1,912 |
| MTD | 4,026 | 869 | 29% | 21% | 24% | 540% | 97% | 0.09 | 5% | 5% | 0.99 | 1.78 | 369 |
| WAT | 3,165 | 643 | 31% | 28% | 25% | 142% | 67% | 0.04 | 6% | 4% | 0.89 | 0.92 | 1,317 |
| BIO | 2,583 | 760 | 13% | 9% | -5% | 0% | 3% | n/m | 0% | 2% | -1.37 | -1.59 | 0 |
| BRKR | 3,436 | -9 | 13% | 12% | 2% | 21% | 36% | -0.18 | 12% | 8% | 0.69 | 5.44 | 2,147 |
| RVTY | 2,856 | 241 | 30% | 18% | 11% | 10% | 49% | -0.21 | -5% | 3% | 1.10 | 3.04 | 0 |
| ILMN | 4,343 | 850 | -21% | -5% | -91% | -6% | -101% | n/m | 6% | 7% | -0.46 | 0.33 | 2,830 |
| AVTR | 6,552 | -530 | 15% | 9% | -17% | 10% | 75% | -0.34 | 0% | n/m | 1.97 | 21.83 | 4,034 |
| RGEN | 738 | 49 | 18% | 14% | -6% | 4% | 14% | -0.04 | 15% | 24% | 1.23 | -1.68 | 462 |
| QGEN | 2,090 | 425 | 20% | 17% | -2% | 11% | 26% | 0.05 | 2% | 5% | 1.29 | 0.84 | 0 |
| IQV | 16,310 | 1,360 | 19% | 10% | 6% | 21% | -104% | 0.19 | 8% | 11% | 1.55 | 4.11 | 6,098 |
| MEDP | 2,530 | 451 | 20% | 18% | 12% | 50% | -90% | 0.23 | 22% | 22% | 1.43 | n/m | 0 |
| CRL | 4,015 | -144 | 14% | 12% | 1% | 10% | 19% | -0.43 | 7% | 11% | 1.80 | 4.49 | 1,777 |
| ULS | 3,053 | 325 | 16% | 16% | 14% | 37% | 66% | n/m | 4% | n/m | 1.03 | 0.28 | 45 |
| FTRE | 2,723 | -986 | -5% | -5% | -32% | -22% | -6% | n/m | -2% | n/m | -0.42 | -1.12 | 0 |
| INCY | 5,141 | 1,287 | 18% | 12% | -16% | 19% | 50% | 0.52 | 14% | 21% | 1.16 | n/m | 0 |

## 4. Decisions (deep dives 2026-12-21, prices = Webull close 2026-12-18)

| Ticker | Price | Buy price | Intrinsic | EV/OE | Exp. return/yr | Note |
|---|---|---|---|---|---|---|
| IQV | 268.91 | **74** | 165 | 25x | ~0.6% | cheapest; debt 4x EBITDA |
| MEDP | 626.19 | **238** | 367 | 38.5x | ~0% | best grower, no debt |
| MTD | 1,666.55 | **548** | 731 | 37x | ~-1% | best quality |
| ULS | 80.22 | **26** | 37 | 40x | ~-2% | UL mark; young public company |
| WAT | 483.29 | **120** | 200 | 40x | ~-4% | BD merger, recheck after FY2026 10-K |
| TMO | 712.39 | **168** | 248 | 43x | ~-5% | largest, deal-driven |
| A | 184.58 | **53** | 77 | 40x | ~-6% | |
| DHR | 233.17 | **48** | 70 | 45x | ~-7% | Masimo deal 2026 |

- **Too hard:** ILMN (China export ban 2025, GRAIL legacy, losses 2022-24), AVTR (losses, debt), BRKR (losses 2025-26, debt
  5x), CRL (losses, FDA plan to phase out animal testing), FTRE (losses), loss-making genomic testers (NTRA, TEM, GH, GRAL).
- **Watch not now:** RVTY, QGEN, RGEN, BIO (Sartorius stake swings profit), INCY (pharma), VCYT.

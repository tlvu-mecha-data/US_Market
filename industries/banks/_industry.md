# Industry: Banks

> **Rule change 2026-12-29:** the owner dropped the old 20%-a-year return test. Buy price is now fair value less the margin of safety, so buy prices here that rest on the old test are history. Current ones: `portfolio/watchlist.md`. <!-- buy-price-rule-2026-12-29 -->

Wind: neutral  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-29 (ROA review; study 2026-12-19)
Valuation type: Financial (P/B tied to sustainable ROE, two-stage earnings model). Gates in `methodology/06_banks.md`.

> **Verdict in one paragraph.** Banks are leveraged (equity only 7-13% of assets), so management's credit discipline is
> everything; most US banks earn 9-13% on equity through a cycle, about their cost of capital. A few earn 14-19% for a
> decade with low losses: **ServisFirst** (10-yr ROE 19%, never below 16%), **East West** (16%), **Commerce** (15%),
> **First Financial** (15%, ROA 1.8%), **Cullen/Frost**, and among the giants **JPMorgan** (14% on book, ~17% on tangible
> book). In December 2026 US bank stocks entered a **bear market** (record 12-day slide on a flatter yield curve, corporate
> refinancing stress and rate worries) [Reference: StockAnalysis, FinanceFeeds, Zerohedge]: many trade near 52-week lows.
> On through-the-cycle ROE, the closest to our 20% target is **Commerce (~16%, buy $36)**; ServisFirst looked closer (~19%)
> until the full study of 2026-12-24 cut it to ~12% a year and a buy price of $25.07; then East West (~11%) and U.S. Bancorp (~13%). Citigroup and the troubled names go to the too
> hard pile. Wind **neutral**: banks grow with the economy; fintech and stablecoins nibble at payments and deposits.

> **ROA review, 2026-12-29.** Murphy's rule: judge banks on **long-term ROA**, not ROE. All 295 studied banks are compared in
> [`roa_comparison.md`](roa_comparison.md): 57 Strong, 16 Uneven, 86 Average, 97 Weak. Strong among the names below: JPM, RF, PNFP, WAL (slipping),
> FFIN, HOMB, IBOC, EWBC, SFBS, CBSH, BANF, WABC, CVBF, PB, CBU, PFBC, UNTY. BAC is now Rejected. Where text below argues from ROE, the ROA comparison wins.

> Labels: **[Fact]** company filings or SEC data · **[Inference]** our own reasoning · **[Reference]** news or third party.
> Numbers: SEC EDGAR companyfacts pulled 2026-12-19 by `data/peer_metrics.py` (43 banks; ROE on start-of-year common
> equity, preferred removed); prices Webull close 2026-12-18; book value per share Webull (Q3 2026). 339 banks are listed in
> `_companies.md`; small community banks not compared. Loan tags were too patchy in XBRL for loan growth (left blank).

## 1. Industry economics

- **How banks earn:** net interest income (loan yield minus deposit cost) + fees (cards, payments, wealth, investment
  banking) - costs - credit losses. A cheap, sticky deposit base is the main moat; conservative underwriting is the second.
- **Cycle:** credit losses spike in recessions (provisions 1.5-1.7% of loans at the worst for WFC, RF, FBP, CASH in 2020);
  2023 showed the other risk: uninsured deposits + unrealised bond losses (SVB, First Republic).
- **Retained earnings test:** almost every bank fails 20c per share, because a bank earning 12-15% on equity and keeping
  half of it can only add 12-15c per $1 kept. We read it as a warning, not a disqualifier, and rely on ROE through the cycle
  (as for utilities). Only TFC, UMBF and FBP pass, mostly from depressed starting years.
- **Gates** (`06_banks.md`): gate 1 (open consent orders, reckless growth, uninsured deposits + bond losses) → Too hard;
  gate 2 quality (ROE ≥12-15%, ROA ≥1%); gate 3 stress (10% of loans in trouble x 30% loss vs one year of pre-provision
  profit). Deep dives below pass gate 1 on a quick check; gate 3 checked roughly for SFBS only (TODO for the rest).

## 2. Peer table

USD millions. ROE = net income / common equity at start of year. Provision/loans worst = highest yearly provision as a
share of average loans where tagged. P/B = close 2026-12-18 / book value per share.

**Money-centre banks**

| Ticker | Assets FY2025 | ROE 10y avg | ROE worst | ROA 10y avg | BVPS growth 10y | EPS growth 10y | Retained per share | Provision/loans worst | Equity/assets | P/B (Q3 2026 book) |
|---|---|---|---|---|---|---|---|---|---|---|
| JPM | 4,424,900 | 13.9% | 9.6% | 1.2% | 7.1% | 12.8% | 17c |  | 8.2% | 2.17x |
| BAC | 3,411,738 | 9.3% | 6.8% | 0.9% | 5.7% | 11.3% | 13c | 0.4% | 8.9% | 1.09x |
| WFC | 2,148,631 | 11.0% | 2.0% | 1.0% | 4.5% | 4.3% | 8c | 1.6% | 7.7% | 1.34x |
| C | 2,657,202 | 7.1% | -3.3% | 0.6% | 4.2% | 2.6% | 5c | 1.2% | 7.2% | 0.87x |

**Custody banks**

| Ticker | Assets FY2025 | ROE 10y avg | ROE worst | ROA 10y avg | BVPS growth 10y | EPS growth 10y | Retained per share | Provision/loans worst | Equity/assets | P/B (Q3 2026 book) |
|---|---|---|---|---|---|---|---|---|---|---|
| BNY | 472,300 | 10.7% | 6.7% | 1.0% | 5.6% | 10.6% | 16c |  | 8.4% | 2.17x |
| STT | 366,047 | 10.2% | 7.7% | 0.9% | 6.6% | 7.7% | 12c | 0.1% | 7.6% | 1.47x |
| NTRS | 177,133 | 13.0% | 9.8% | 1.0% | 6.6% | 8.2% | 12c |  | 7.3% | 2.10x |

**Super-regionals**

| Ticker | Assets FY2025 | ROE 10y avg | ROE worst | ROA 10y avg | BVPS growth 10y | EPS growth 10y | Retained per share | Provision/loans worst | Equity/assets | P/B (Q3 2026 book) |
|---|---|---|---|---|---|---|---|---|---|---|
| USB | 692,345 | 12.4% | 9.6% | 1.2% | 4.9% | 3.9% | 7c | 1.3% | 9.4% | 1.23x |
| PNC | 573,572 | 9.7% | 5.5% | 1.0% | 6.0% | 8.4% | 12c | 0.3% | 10.6% | 1.27x |
| TFC | 547,538 | 7.3% | -2.4% | 0.9% | 8.7% | 9.5% | 21c | 0.8% | 11.9% | 0.82x |
| MTB | 213,510 | 11.1% | 8.8% | 1.3% | 4.3% | 9.0% | 12c |  | 12.3% | 0.96x |
| FITB | 214,376 | 13.3% | 7.3% | 1.2% | 5.1% | 5.8% | 8c | 0.5% | 9.3% | 1.27x |
| HBAN | 225,106 | 12.1% | 7.7% | 1.0% | 5.9% | 5.5% | 10c | 1.4% | 9.6% | 0.83x |
| RF | 158,814 | 11.4% | 7.3% | 1.2% | 5.1% | 11.9% | 15c | 1.6% | 11.1% | 1.15x |
| KEY | 184,381 | 9.9% | -1.3% | 0.9% | 2.7% | 3.8% | 9c | 0.5% | 9.7% | 1.06x |
| CFG | 226,351 | 8.0% | 5.1% | 0.9% | 4.4% | 9.6% | 11c | 1.4% | 10.7% | 0.92x |
| FCNCA | 229,698 | 25.1% | 7.9% | 1.7% | 26.7% | 31.0% | 12c | 0.2% | 9.1% | 1.01x |

**Regionals**

| Ticker | Assets FY2025 | ROE 10y avg | ROE worst | ROA 10y avg | BVPS growth 10y | EPS growth 10y | Retained per share | Provision/loans worst | Equity/assets | P/B (Q3 2026 book) |
|---|---|---|---|---|---|---|---|---|---|---|
| CBSH | 32,915 | 15.4% | 11.8% | 1.5% |  | 5.7% | 7c | 0.4% | 11.5% | 1.61x |
| CFR | 53,041 | 13.9% | 8.8% | 1.1% | 4.8% | 8.8% | 13c | 1.5% | 8.3% | 2.03x |
| WAL | 92,774 | 18.1% | 13.6% | 1.6% | 14.9% | 15.7% | 13c | 0.5% | 7.9% | 0.88x |
| EWBC | 80,435 | 16.3% | 11.3% | 1.6% | 11.5% | 13.6% | 15c | 0.3% | 11.1% | 1.72x |
| PNFP | 57,706 | 9.1% | 7.9% | 1.2% | 5.6% | 6.3% | 8c |  | 11.8% | 0.87x |
| WTFC | 71,142 | 11.0% | 7.9% | 1.0% | 9.0% | 14.6% | 15c | 0.2% | 10.2% | 1.21x |
| ZION | 88,990 | 11.9% | 6.2% | 1.0% | 4.0% | 17.5% | 16c | 0.2% | 8.0% | 1.05x |
| BOKF | 52,238 | 10.4% | 7.2% | 1.1% | 7.1% | 8.1% | 10c | 1.0% | 11.3% | 1.14x |
| FHN | 83,876 | 11.7% | 7.2% | 1.0% | 5.7% | 18.6% | 17c | 1.1% | 10.1% | 1.08x |
| SSB | 67,197 | 9.2% | 5.1% | 1.1% | 12.4% | 11.7% | 16c | 0.5% | 13.5% | 0.93x |
| UMBF | 73,094 | 12.5% | 8.4% | 1.0% | 14.3% | 19.0% | 21c | 0.9% | 10.1% | 1.11x |
| ONB | 72,152 | 9.6% | 5.3% | 1.1% | 11.4% | 11.6% | 17c | 0.1% | 11.5% | 0.96x |
| PB | 38,463 | 7.8% | 6.3% | 1.3% | 5.0% | 3.4% | 5c |  | 19.8% | 0.76x |
| BPOP | 75,348 | 11.4% | 2.1% | 1.0% | 6.5% | 3.6% | 6c | 1.1% | 8.3% | 1.31x |
| FBP | 19,133 | 12.4% | 3.8% | 1.3% | 4.6% | 35.9% | 24c | 1.7% | 10.3% | 1.73x |

**Small and mid-size**

| Ticker | Assets FY2025 | ROE 10y avg | ROE worst | ROA 10y avg | BVPS growth 10y | EPS growth 10y | Retained per share | Provision/loans worst | Equity/assets | P/B (Q3 2026 book) |
|---|---|---|---|---|---|---|---|---|---|---|
| FFIN | 15,446 | 14.9% | 13.0% | 1.8% | 8.0% | 8.7% | 13c | 0.4% | 12.4% | 1.97x |
| GBCI | 31,978 | 10.8% | 6.3% | 1.2% | 9.4% | 2.6% | 5c | 0.2% | 13.2% | 1.17x |
| CVBF | 15,631 | 10.8% | 8.9% | 1.4% | 6.8% | 5.0% | 9c | 0.3% | 14.7% | 1.09x |
| WABC | 5,960 | 13.9% | 8.9% | 1.6% | 5.7% | 7.0% | 11c |  | 15.7% | 1.54x |
| BANF | 14,839 | 14.3% | 9.9% | 1.5% | 10.3% | 13.0% | 15c | 0.1% | 12.5% | 1.69x |
| CASH | 7,254 | 18.0% | 11.9% | 1.9% | 12.2% | 35.3% | 17c | 1.7% | 11.3% | 1.61x |
| SFBS | 17,727 | 19.1% | 15.8% | 1.5% | 14.8% | 15.5% | 14c | 0.5% | 10.4% | 1.86x |
| HOMB | 22,882 | 11.6% | 8.5% | 1.7% | 9.5% | 9.1% | 13c | 0.0% | 18.8% | 1.12x |
| SBCF | 20,842 | 8.5% | 5.7% | 1.0% | 11.3% | 9.1% | 8c | 0.3% | 13.0% | 0.91x |
| FCF | 12,343 | 10.7% | 7.0% | 1.2% | 6.4% | 10.1% | 13c | 0.9% | 12.6% | 1.16x |
| CBU | 17,303 | 10.0% | 8.5% | 1.3% | 3.3% | 6.1% | 11c | 0.2% | 11.6% | 1.37x |

## 3. Deep dives (2026-12-19, lean)

Big banks first (JPM, BAC, WFC, USB, PNC), then the best regional and small/mid compounders. All Watch.

| Ticker | Intrinsic | Buy price | Price 2026-12-18 | P/B | Expected return at price | Margin | Note |
|---|---|---|---|---|---|---|---|
| SFBS | $39 | **$25.07** | $35.71 (Dec 24) | 1.92x | 11.7% | 35% | Full study 2026-12-24 (was $31.32); 65% uninsured, watch list doubled |
| UNTY | $71 | **$40.88** | $53.40 (Dec 24) | 1.41x | 13.5% | 35% | Full study 2026-12-24 (was $46.77); orders of 2000 and 2020 ended, watch loans doubled, new CEO April 2027 |
| PFBC | $121 | **$67.16** | $89.27 (Dec 24) | 1.34x | 12.9% | 35% | Full study 2026-12-25 (was $77.09); 32 cents of cost per dollar, but $213M of late loans, one borrower at 21% of equity, CEO 85 |
| CBSH | $47 | **$33.82** | $45.22 (Dec 24) | 1.61x | 12.6% | 25% | Full study 2026-12-25 (was $36.36); no loss in 2008-10, ROE flattered by bond losses, FineMark paid in shares at a full price |
| UMBF | $152 | **$88.04** | $115.79 (Dec 24) | 1.16x | 13.3% | 35% | Full study 2026-12-25 (was $92.79); low loan losses for 20 years, fast-growing fund fees, but 65% uninsured and $8 a share of bond losses outside book |
| EWBC | $136 | **$79.44** | $114.85 (Dec 24) | 1.74x | 10.8% | 30% | Full study 2026-12-25 (was $88.70); ROE 11-19% for ten years, strong capital, but 55% uninsured, 9.4% of 2007 loans lost in 2008-10, China risk through customers |
| IBOC | $71 | **$40.65** | $58.72 (Dec 24) | 1.09x | 11.5% | 30% | Full study 2026-12-25 (was $44.71); no loss year since 2005, deposits at 1.4%, 25% capital, but loans that stopped paying $140M to $337M in nine months (one unnamed affordable-housing borrower group), profit flat since 2023, chief is 83 |
| ITUB | $5.36 | **$3.49** | $6.97 (Dec 24) | 1.89x | 20.1% (in reais) | 35% | Full study 2026-12-25 (was $5.30); best large bank in Brazil, late loans 2.0%, 19-22% on equity every year but 2020, but the falling real kept dollar profit flat for ten years; bank tax up from April 2027 |
| USB | $68 | **$40.85** | $53.56 (Dec 24) | 1.69x (1.40x before the bond loss) | 12.8% | 30% | Full study 2026-12-25 (was $40.99); no loss in 2008-09, problem loans falling, but EPS +3.9% a year, 52% uninsured, $6.49 a share of bond losses outside book, card cap risk |
| FFIN | $24 | **$17.04** | $25.11 (Dec 29) | 1.96x | 9.8% | 30% | Full study 2026-12-30 (was $17.93); ROA 1.80% over ten years and 1.75% in 2008-12, best record in Texas, but $21.6M fraud in 2025, weak loans up 16% in a year, 33% of deposits uninsured and unsecured, new CEO. Second look 2026-12-30: value holds (`second_look_LKFN_FFIN_2026-12-30.md`) |
| WABC | $52 | **$36.40** | $52.66 (Dec 29) | 1.54x | 7.9% | 30% | Full study 2026-12-30 (was $36.65); ROA 1.53% over ten years and best of its rivals in 2008-12, deposits cost 0.26%, but share of local deposits 5.3% to 3.9% in ten years, loans only 11% of assets, $2.6B of company bonds, CEO 70 with no named successor |
| TSBK | $39 | **$27.08** | $41.11 (Dec 29) | 1.16x | 9.6% | 30% | Full study 2026-12-30 (was $31.47); ROA 1.53% over ten years, best near home, but 0.20% in 2008-12 with government money and private regulator agreements; lead over US banks nearly gone; $6 a share of spare capital earning little |
| BANF | $83 | **$58.10** | $98.66 (Dec 29) | 1.66x | 8.9% | 30% | Full study 2026-12-30 (was $66.82); ROA 1.49% over ten years and the smallest loan losses of its rivals, 18.6% core capital, but 0.9% in 2009-16 when rates were near zero, one $35M problem loan, price of Spirit Bank (Oct 2026) not published |
| CATY | $60 | **$42.00** | $54.18 (Dec 29) | 1.17x | 10.8% | 30% | Full study 2026-12-30 (was $42.13); ROA 1.44% over ten years, 1.30% with normal loan losses, loss in 2009 and 58% new shares below book; low costs, safer loan mix now, but expensive deposits (43% time deposits) and half the loans in commercial property |
| HOMB | $24.65 | **$17.25** | $25.62 (Dec 29) | 1.13x | about 9.7% | 30% | Full study 2026-12-30 (was $19.49); ROA 1.72% over ten years, among the best, and 16.7% core capital, but 1.01% in 2008-12 with a losing 2010 without gains on failed banks, 14 cents per kept dollar, single borrowers up to $289M, building loans 17% of loans, chief aged 79 with no named successor |
| GABC | $36 | **$25.45** | $41.58 (Dec 29) | 1.35x | 10.6% | 30% | Full study 2026-12-30 (was $29.61); ROA 1.40% over ten years and about 1% in 2009-10, first in five small home counties, but 88% more shares in ten years for purchases, 10 cents per kept dollar, watched farm loans up from 9% to 16%, no spare capital after bond losses |
| SRCE | $64 | **$44.56** | $75.84 (Dec 29) | 1.38x | 10.9% | 30% | Full study 2026-12-30 (was $55.77); ROA 1.40% over ten years, 54.5% of deposits in South Bend's county, 16% core capital and fewer shares, but half the loans are on aircraft, trucks, machines and solar, where losses come all at once (6.4% of aircraft loans in 2002), margin at a 26-year high, $39M of car and truck loans not paying with almost no reserve |
| BSVN | $49 | **$31.85** | $51.05 (Dec 29) | about 1.6x after Century | about 10% | 35% | Full study 2026-12-30 (was $34.48); ROA 2.15% over ten years, second of 31 banks, but loan losses twice the better rivals', eight control failures in 2025 not yet fixed, large single borrowers, Century purchase cut tangible value per share about 18%. No purchase before the March 2027 annual report |
| SYBT | $56.50 | **$39.55** | $65.25 (Dec 29) | 1.60x | about 9% | 30% | Full study 2026-12-30 (was $43.70); very good: ROA 1.46% over ten years and 1.20% in 2008-12, four purchases that raised value per share, wealth fees. But no gain in Louisville deposit share on its own, 41% of deposits above the insured limit, late loans doubled to $51M in nine months, $9.5M of card fees goes from 2028 |
| WCCB | $57 | **$37.30** | $56.94 (Dec 29) | 1.49x | about 10% | 35% | Full study 2026-12-30 (was $40.98); ROA 1.56% over ten years and 2.12% in 2026 (about 1.8% without purchase income and gains), but 0.48% in 2008-12, investor property and building loans at 362% of bank capital, hotels 74% of tangible equity, 53% of deposits uninsured, one quake-prone area |
| WFC | $85 | **$56** | $78.40 | 1.34x | 11.3% | 30% | Asset cap lifted 2025 |
| PNC | $198 | **$138** | $199.09 | 1.27x | 10.5% | 30% | Ordinary ROE |
| BAC | $47 | none (was $32) | $47.23 (Dec 28) | 1.10x | 9.9% | 30% | **Rejected 2026-12-29**: ROA 0.86% in a middle year, 1%+ in only 3 of 10 years |
| CFR | $120 | **$81** | $129.90 | 2.03x | 8.1% | 25% | Rate-sensitive |
| JPM | $261 | **$185** | $304.23 | 2.17x | 7.6% | 25% | Best big bank |

**Watch not now:** MTB, FITB, HBAN, RF, CFG, BNY, STT, NTRS, WTFC, BOKF, BANF, WABC, CVBF, HOMB, CBU, PB, SSB, ONB,
BPOP, FBP, FCNCA (SVB purchase gain inflates history).
**Too hard:** C (open 2020 consent orders on risk controls, 10-yr ROE 7%), KEY and TFC (losses or near-zero ROE in a bad
year, bond-book losses), ZION and WAL (2023 deposit runs; WAL heavy uninsured/mortgage-warehouse deposits; WAL has since moved
to Watch, $52.36, see `WAL/research.md`), FLG (former NYCB,
losses), small banks with big office-property books,
NPB (one program lending to mortgage companies grew ~4x in under three years on thin capital; reference $12.31, see `NPB/research.md`),
OZK (large construction loans grew 13-27% a year in 2022-24, one loan at 16% of common equity, untested company loans; reference $33.48,
see `OZK/research.md`),
AX (property and company loans doubled in three years, 42% of the bank's loans go to other lenders and funds, first large losses in September 2026;
reference $52.54, see `AX/research.md`),
BCS (two UK regulator reviews of its capital numbers reported open, £65B lent to funds and other lenders, investment bank over half the capital;
reference $14.42, see `BCS/research.md`),
CASH (solar project loans from 11% to 70% of term loans in three years, stopped loans tripled, controls failed five times in eight years;
reference $47.77, see `CASH/research.md`),
MBIN (private agreement with the FDIC and Indiana on loan concentration since June 2025, $124M of write-offs in 2025 partly from borrower fraud, unknown loans to Pedcor;
reference $29.11, see `MBIN/research.md`),
FNB (two court consent orders on fair lending until February 2029, loss on its own headquarters tower not sized; reference $10.14, see `FNB/research.md`).

## 4. Method notes

- `type: financial`, two-stage model: eps_normalized = through-the-cycle ROE x today's book per share, growth 4-8%,
  exit P/B 1.1-2.2x set from ROE. Book value is not yet reduced for unrealised losses on held-to-maturity bonds
  (TODO for BAC, CFR; FFIN checked 2026-12-30, its loss is already in book: methodology says deduct them; this would lower buy prices, mainly BAC. Done for USB on 2026-12-25).
- Custody banks (BNY, STT, NTRS) are fee businesses; better valued later with asset managers.

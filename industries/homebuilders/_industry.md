# Industry: Homebuilders

> **Rule change 2026-12-29:** the owner dropped the old 20%-a-year return test. Buy price is now fair value less the margin of safety, so buy prices here that rest on the old test are history. Current ones: `portfolio/watchlist.md`. <!-- buy-price-rule-2026-12-29 -->

Wind: neutral  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-21 (Duet industry study). Plain-English doc: https://claude.ai/artifact/KGTvjdJajFVm1p2ja8S9MS
Valuation type: Operating (EV / owner earnings) on normal mid-cycle margins; P/B against normal ROE as a cross-check.

> Prices: Webull close 2026-12-21. Labels: [Fact] filings or Webull figures, [Inference] ours, [Reference] news. SEC data site
> not reachable from Duet; deep dives check key lines in the 10-K.

## The short answer

Builders are in a downturn and most sit near 52-week lows; several trade below book (KBH 0.60x, MTH 0.70x, LEN 0.69x, MHO
0.87x). Berkshire bought Taylor Morrison at $72.50 cash (~$6.8B, closed 24 Jul 2026) [Fact: BRK Q3 2026 10-Q]. Earnings are still
falling (LEN Q4 FY2026 home gross margin 12.2%, orders -20% [Fact: LEN deep dive]), so value on normal mid-cycle earnings, not
the 2021-23 boom or today's slump. Best businesses: NVR (land-light, ROE 33-53% every year 2018-25) and PHM (best margins); DHI
the scale leader. A rough screen puts several mid-size builders (MHO, KBH, MTH, GRBK) above 20%/yr if ROE returns to normal;
unproven, deep dives test it.

## 1. Industry economics

- **How they make money:** buy or option land, build, sell; gross margin ~18-22% normal, 25%+ boom, ~12% slump. Mortgage and
  title arms add a little and fund rate buy-downs.
- **Cycle:** mortgage rates, jobs, resale inventory. Long-run US undersupply since 2008 [Reference]; affordability is the
  constraint now; incentives rise when sales slow.
- **Advantage:** low land risk (NVR options nearly all lots), scale (DHI, LEN), low debt (most large builders ~10-20% debt to
  capital), buybacks below value.
- **What does not last:** boom margins; debt-funded growth (DFH, HOV history).
- **Wind: neutral**, confirmed.

## 2. Key metrics

Home gross margin and incentives; orders and cancellations; lots owned vs optioned; debt to capital; ROE through the cycle;
price to book vs normal ROE.

## 3. Peer table (Webull, 2026-12-21)

Latest fiscal year: FY2026 for DHI, TOL, LEN, CVCO, SKY; FY2025 for the rest. Normal ROE = average of 2019 and latest [Inference].

| Ticker | Price | P/B | P/E TTM | ROE 2019 | ROE latest | Normal ROE | Book/share CAGR 2019-latest | Rough return if normal ROE (screen) |
|---|---|---|---|---|---|---|---|---|
| DHI | 128.23 | 1.51 | 12.7 | 16.6% | 11.9% | 14.3% | 17.7% | ~14% |
| PHM | 112.00 | 1.58 | 12.0 | 19.8% | 17.7% | 18.7% | 21.3% | ~24% |
| NVR | 4,834.72 | 3.72 | 13.3 | 42.3% | 33.2% | 37.8% | 13.6% (buybacks above book) | ~11% (EPS basis) |
| TOL | 128.60 | 1.35 | 10.8 | 11.9% | 13.4% | 12.7% | 14.9% | ~12% |
| LEN | 62.88 | 0.69 | 11.9 | 12.6% | 3.8% | 8.2% | n/a | ~10% (deep dive ~8%) |
| MTH | 54.76 | 0.70 | 12.4 | 13.5% | 8.8% | 11.1% | 19.0% | ~22% |
| KBH | 37.70 | 0.60 | 10.6 | 12.0% | 10.8% | 11.4% | 15.9% | ~27% |
| MHO | 112.44 | 0.87 | 10.7 | 13.7% | 13.2% | 13.5% | 21.7% | ~25% |
| GRBK | 47.52 | 1.01 | 7.6 | 11.5% | 17.2% | 14.4% | 24.5% | ~24% |
| CVCO | 650.08 | 4.38 | 27.5 | 13.9% | 17.6% | 15.7% | 13.6% | negative |
| SKY | 92.28 | 3.14 | 27.5 | loss | 13.3% | ~13% | 21.7% | negative |
| FOR | 19.08 | 0.51 | 6.9 | | | check | | check |
| CCS | 41.97 | 0.46 | 11.2 | | | check | | check |
| LGIH | 33.38 | 0.36 | 11.0 | | | check | | check |

Screen method [Inference]: normal ROE earned from now, 80% kept, exit at fair P/B = (ROE - 3%) / (10% - 3%) after 5 years.
Optimistic: earnings are still falling and incentives may keep "normal" below 2019. NVR on EPS (~$400 normal, 6% growth, exit 15x).

## 4. Verdict

Best business: **NVR**. Most interesting on price: mid-size builders near or below book (**MHO, KBH, MTH**) if margins hold.
Deep dives (Duet, rows 75a-75j): DHI, PHM, NVR, TOL, MTH, KBH, MHO, GRBK, CVCO, FOR; backups CCS, SKY.
**Watch not now:** LGIH (0.36x book; check debt and falling prices), SDHC (IPO 2024). **Too hard:** HOV, DFH, micro/foreign
listings (ONEG, BXBL, FBGL, SPHL, LRE, LGPS). Not homebuilders here: IBP (building_construction), ECG (contractor).

## 5. Companies in this folder

| Ticker | Status | Buy price | Research |
|---|---|---|---|
| MHO | Watch | $72.28 | [research](MHO/research.md) (full deep dive 2026-12-25: price $115.21, ~9%/yr; net debt ~2% of capital; profit per home halved since 2024; replaces $101 / $96.61) |
| GRBK | Watch | $23.49 | [research](GRBK/research.md) (full deep dive 2026-12-26: price $49.00, ~5%/yr; margin 34% to 28% as cheap 2020-21 land runs out; ten years of owned lots; replaces $36.48) |
| FOR | Watch | $14.78 | [research](FOR/research.md) (full study 2026-12-29: price $19.40, fair value $24.64; average business; no cash to owners since 2017; replaces $20.75) |
| MTH | Watch | $33.67 | [research](MTH/research.md) (full study 2026-12-29: price $56.58, fair value $48.10; average business, sixth of nine on returns; home margin 28.6% to 17.4%; $1.19 of land and houses per $1 of sales; replaces $59.50) |
| TOL | Watch | $94 | [research](TOL/research.md) (2026-12-21: price $128.60, ~12%/yr; luxury, net debt/cap 10.9%) |
| PHM | Watch | $84 | [research](PHM/research.md) (2026-12-21: price $112.00, ~12%/yr; best margins of the large builders) |
| NVR | Watch | $3,455 | [research](NVR/research.md) (2026-12-21: price $4,834.72, ~11%/yr; land-light, best business) |
| DHI | Watch | $86 | [research](DHI/research.md) (2026-12-21: price $128.23, ~10%/yr) |
| KBH | Watch | $16.56 | [research](KBH/research.md) (2026-12-21: price $37.70, ~10%/yr; GM 16.5%, debt/cap 35.7%, MOS 40%) |
| CVCO | Watch | $322 | [research](CVCO/research.md) (2026-12-21: price $650.08, ~1%/yr; great factory-built business, 27.5x) |
| CCS | Watch | $19.44 | [research](CCS/research.md) (2026-12-29 full study: price $42.86, fair value $32.40, range $14–$85; average business with debt at 41% of capital; home margin 24.5% to 15.0%, overhead ~14% of sales; replaces $40.81) |
| SKY | Watch | $53.73 | [research](SKY/research.md) (2026-12-22: price $92.28, ~4.4%/yr; factory-built, CVCO rival, net cash) |
| LGIH | Too hard | — | [research](LGIH/research.md) (2026-12-22: 0.36x book but ~10 years of owned land on debt; cash flow negative 2022-25) |
| SDHC | Too hard | $4.09 (reference only) | [research](SDHC/research.md) (2026-12-29 full study: price $6.76, fair value $6.82, range $1.29–$18.45; quick and land-light, but overhead of 15.4% of sales takes nearly all of a 16.3% home margin) |
| LEN | Watch | $34 | [research](LEN/research.md) (2026-12-21: ROE ~4% FY2026, gross margin 12.2% Q4 vs 21–25% at DHI/PHM/NVR; 20c test fails) |

## 6. Deep dive results (2026-12-21)

All ten picks done, all Watch, none at its buy price yet. Closest: **MHO** (buy $101 vs $112.44, ~17%/yr), then GRBK and FOR (~14%/yr). Best businesses: NVR and CVCO, but neither is cheap. Every builder fails the 20-cent test on this cycle (GRBK and CVCO borderline).

Extra names from section 4 done 2026-12-22 (Duet): CCS Watch $8.72 (~8%/yr), SKY Watch $53.73 (~4.4%), LGIH Too hard, SDHC Watch $4.56 (~11.5%). The study has no unpicked names left (HOV, DFH stay too hard).

- 2026-12-25 (MHO full deep dive): MHO is no longer the closest builder to a buy ($72.28 against $115.21). Checks for the other builders here, whose studies were not redone: leave 2024 out of normal margins as well as 2021–23; take the land money that growth needs out of profit; compare the price per lot under contract over the years; put buyer help in dollars per home; add back note interest that sits inside building costs before adding the debt; and don't count land joint ventures as spare.
- 2026-12-26 (GRBK full deep dive): lots are now in glut where they were scarce. Zonda's lot index went from an all-time low in 2022 to balanced in 2026; Atlanta (130) and Austin are "significantly oversupplied". Builders that own their land carry that risk; those that option it don't. New homes listed against monthly sales (HomesUSA, November): Dallas 6.1 months, Houston 9.5, Austin 9.2. For builders that develop their own land, compare the lots owned at the end of 2021 with homes delivered since, to see how much cheap land is left. When profit is already after minority owners, don't take their stake off the value again.
- 2026-12-29 (FOR full study): the cheapest book value here goes with the lowest return on land. Forestar made 7.4% before tax on its land in FY2026 (13.3% at best) and has paid no cash to owners. For companies that develop land: compare interest incurred with interest charged to cost, look at cash in December as well as September, and value growth after paying for the land. The median lot under a new home fell in 2025 for the first time since 2019 (NAHB).
- 2026-12-29 (MTH full study): of nine builders, average return on equity in 2020–25 was highest at NVR (~38%), Green Brick (27%), Pulte (27%) and D.R. Horton (26%), then M/I (24%), **Meritage (22%)**, LGI (21%), Century (20%) and KB Home (17%); figures other than MHO, GRBK and MTH are Webull's. A price below book is not cheap when a normal year earns 7% on it. Two checks for the other builders: compare margins **before** the interest that sits inside building costs (it fell from 2.3% to 1.1% of sales at Meritage since 2019, which hides part of the drop), and follow land and houses per $1 of home sales (0.76 in 2019, 1.19 now). In a slump the share of lots owned matters as much as debt: 17% in 2006, 69% now.
- 2026-12-29 (SDHC full study): **options on land don't make a small builder safe or cheap to run.** NVR and Smith Douglas both own almost no land, but overhead is 5.7% of sales at NVR and 15.4% here, against 11–14% at most others. Checks for land-light builders: count lot deposits, not only lots and houses, as money tied up ($0.39 per $1 of sales at the end of 2024, $0.53 now); read how much of the deposits can't be refunded and what walking away costs on top; and compare home margin less overhead, not home margin alone. NVR lost more deposits in 2006–08 (~$601M) than it held at the end of 2005 and lived because it started from a 27.8% margin. For companies with founder units, value all shares and units together and look for a tax deal with the founders. United Homes, the closest twin, was sold in 2026 at 0.54x sales and about 1.2x book.
- 2026-12-29 (CCS full study): **debt decides how much a point of margin matters.** One point is worth ~$15 of a $32 value at Century and ~$8.70 of $48 at Meritage. Century's own debt figure (36.8% of capital) leaves out loans on rental buildings and a $160M purchase made a week after the quarter ended; with both it is 41%. Overhead is what separates the cheap-home builders now: KB Home 9.4% of sales, Meritage 10.9%, M/I 11.3%, LGI 14.0%, Century 14.1%, Smith Douglas 15.4%. Buyer help, last quarter: Century ~13% of the price (~$45,000 a home), Smith Douglas 7.4%, M/I $32,700 a home, Green Brick $44,000. **KB Home guides to a home margin of 11.2–12.8% for its quarter to February,** the first hard number for the winter. Marks from builders sold this year: Beazer ~0.8x book, United Homes ~1.2x.

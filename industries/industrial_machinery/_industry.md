# Industry: Machinery

> **Rule change 2026-12-29:** the owner dropped the old 20%-a-year return test. Buy price is now fair value less the margin of safety, so buy prices here that rest on the old test are history. Current ones: `portfolio/watchlist.md`. <!-- buy-price-rule-2026-12-29 -->

Wind: tailwind  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-18
Valuation type: Operating (EV / owner earnings). **Cyclical:** value on margins normalised over a full cycle, never on 2023–2026 peaks.

> **Verdict in one paragraph.** Machinery is a **mild tailwind, strongly cyclical** industry. The best businesses here are not
> the big equipment makers but the **niche "consumables and replacement parts" companies**: Graco (paint and fluid pumps),
> Lincoln Electric (welding wire), Donaldson (filters), Snap-on (mechanics' tools), Illinois Tool Works (hundreds of small
> niches). They earn 15–28% operating margins through the cycle, never lost money in ten years, and most of what they sell is
> used up and re-bought. The giants (Caterpillar, Deere, Parker-Hannifin) are excellent too, with ROE of 25–35%, but their
> profits swing hard with mining, farm and construction cycles, and Caterpillar and Cummins were bid up as "AI power" stocks
> and are now falling (CAT −47%, CMI −40% from their highs). **At today's prices nothing in the group is near a 20%-a-year
> buy price**: the best expected return is Snap-on at ~7.5% a year. We put ten names on Watch with buy prices and wait for a
> recession or a cycle panic, which is when machinery stocks historically get cheap.

> Labels: **[Fact]** company filings or SEC data · **[Inference]** our own reasoning · **[Reference]** news or third party, not
> verified in filings. Numbers: SEC EDGAR companyfacts pulled 2026-12-18 by `data/peer_metrics.py` (12 years of 10-K data,
> 59 companies) and `data/latest_quarter.py` (TTM and latest balance sheet); prices Webull close 2026-12-17. Fiscal years are
> labelled by the calendar year they end in (DE ends ~1 Nov, PH June, DCI July, MWA Sept, TTC Oct).

## 1. Industry economics

### What is in the folder

| Group | Main companies | What they sell | Cycle |
|---|---|---|---|
| Heavy equipment (construction, mining, farm, engines) | CAT, DE, CMI, CNH, AGCO, TEX, ALG, LNN | Excavators, mining trucks, tractors, combines, engines and gensets, plus parts and service and a captive finance arm | Deep: CAT's operating margin fell to 3% in 2016, AGCO and CNH lost money |
| Motion and flow components | PH, IR, DOV, ITT, RBC, TKR, RRX, GTES, IEX, CR, XYL, PNR | Hydraulics, pumps, valves, compressors, bearings, motors | Medium |
| Consumables and niche equipment | ITW, GGG, NDSN, LECO, DCI, SNA, ESAB, KAI, WTS | Fluid-handling pumps, dispensers, welding consumables, filters, hand tools | Mild: worst 10-year margins 9–22% |
| Water infrastructure | MWA, ZWS, FELE, BMI, XYL, WTS | Hydrants, valves, meters, drainage, pumps | Mild, follows city budgets |
| Specialty vehicles | FSS, ALG, OSK (filed in autos) | Street sweepers, sewer trucks, mowers | Mild (cities) |
| Instruments and automation | AME, ROK, VLTO, FTV, EMR | Test instruments, factory automation, water quality | Medium |
| Conglomerates in transition | HON, MMM, SWK | Many products; HON is splitting into three, MMM paid ~$10B+ for PFAS and earplug claims | n/a |

### How the money is made and what decides who wins

- **The installed base pays.** A Caterpillar mining truck or a Graco paint sprayer runs for 10–20 years and needs parts,
  filters, wire, tips and service the whole time. Companies where most sales are this "razor blade" stream (Donaldson filters,
  Lincoln welding wire, Graco parts, Snap-on tools) have the steadiest profits in the peer table below. [Inference from the
  worst-year columns; Donaldson and Lincoln disclose replacement / consumable shares in their 10-Ks: TODO: need exact figures]
- **Small, critical, cheap parts.** A pump or filter is a tiny share of the customer's cost, but if it fails, the line stops.
  Buyers pay for reliability and the brand the engineer specified. That is why ITW, Graco and Nordson keep 24–28% margins
  while makers of whole machines earn 6–17%. [Fact: SEC data, 10-year operating margins in the table]
- **Dealers and distribution are the moat for heavy equipment.** CAT's and Deere's independent dealer networks stock parts and
  fix machines within hours; a new competitor cannot copy that quickly. [Inference]
- **Captive finance arms** (Cat Financial, John Deere Financial, Snap-on Credit) lend to customers. They add steady profit but
  also tens of billions of debt; we value them inside owner earnings and deduct only the industrial debt. [Fact: CAT Q3 2026 and
  DE Q4 FY2026 releases show the debt split by segment]
- **Costs:** steel, copper, labour, tariffs. Strong brands passed on 2021–23 inflation; weak ones (SWK, MIDD) saw margins
  collapse. [Fact: SEC margins]

### Supply, demand and the cycle

- **Tailwinds (10-year):** US factory building and reshoring, the infrastructure law's road and water spending, replacement
  of old water pipes (MWA, ZWS), mining for copper and other energy-transition metals (CAT Resource Industries), and power
  generation for data centres (CAT and CMI gensets and gas engines; CAT's Power & Energy segment sales +18% in Q3 2026).
  [Fact: CAT Q3 2026 release; Inference for the rest]
- **But the cycle is turning in places:**
  - Farm: Deere's FY2026 net income was $4.86B vs $10.17B at the FY2023 peak; FY2027 outlook $4.5–5.25B. [Fact: Deere
    8-K 25 Nov 2026]
  - AI power: Caterpillar fell ~8% on 11 Dec 2026 after an AI data-centre project paused, and trades ~47% below its $1,069
    52-week high; Cummins missed Q3 2026 sales and is ~40% below its high. [Reference: 247wallst 2026-12-11, StockStory Q3 2026;
    Fact: Webull 52-week highs]
  - Caterpillar itself is at a record: Q3 2026 sales +17%, operating margin 20.4% vs a 10-year average of 14%, record
    backlog. [Fact: CAT 8-K 2026-10-29] Records are where cyclicals are most dangerous to buy. [Inference]
- **Verdict on wind:** tailwind for demand (keep the folder's tag), **neutral for shareholders at today's prices**, because the
  good names already price in growth and peak margins. [Inference]

## 2. Key metrics for this industry

1. **Worst operating margin and ROE in 10 years** (how bad the bad years get; rule 8).
2. **Operating margin through the cycle** (10-year average), not this year's.
3. **ROIC** (operating income after 22% tax ÷ start-of-year debt + equity − cash), because heavy buybacks make ROE meaningless
   at ITW, OTIS, LECO.
4. **Retained earnings test**, two ways: company (NI − dividends − net buybacks) and per share (ΔEPS ÷ Σ(EPS − DPS)) over 10
   years. The per-share test is fairer for heavy buyers and across a cycle. [Same method as earlier industry studies]
5. **Share count trend** and **net debt / EBITDA**.

## 3. Peer table

USD millions unless noted; ratios from SEC EDGAR 10-K data pulled 2026-12-18 (`data/peer_metrics_2026-12-18.csv`). ROE uses
start-of-year equity. Market cap = Webull close 2026-12-17 × latest diluted shares. Net debt for CAT, DE, SNA includes their
finance arms' debt. "—" = not meaningful (negative equity, loss year, or tags missing).

| Ticker | Mkt cap $B | Revenue FY | Op margin 5y | Op margin 10y | Worst op margin 10y | ROIC 5y | ROE 10y (start eq.) | Worst ROE 10y | $ per $1 retained, company 5y | $ per $1 retained, per share 10y | Revenue growth 10y/yr | FCF / NI 5y | Share count 5y | Net debt / EBITDA | P/E last FY |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CAT | 269.0 | 67,589 | 17% | 14% | 3% | 20% | 36% | -0% | 1.03 | 0.21 | 3.7% | 0.99 | -14% | 2.0 | 30 |
| DE | 166.1 | 47,704 | 19% | 17% | 11% | 24% | 32% | 19% | -0.11 | 0.10 | 6.0% | 0.85 | -14% | 0.7 | 34 |
| HON | 70.8 | 37,442 | 22% | 20% | 16% | 21% | 29% | 8% | — | 0.04 | -0.3% | 0.94 | -10% | 2.3 | n/m |
| PH | 119.0 | 21,499 | 21% | 18% | 14% | 14% | 24% | 16% | 0.35 | 0.21 | 6.6% | 1.12 | -2% | 1.7 | 33 |
| MMM | 98.3 | 24,948 | 8% | 16% | -43% | 12% | 45% | -48% | — | -0.12 | -1.9% | 1.38 | -7% | 1.2 | 30 |
| EMR | 89.5 | 18,982 | 16% | 16% | 12% | 10% | 32% | 10% | 0.03 | 0.06 | 2.7% | 0.51 | -7% | 2.9 | 33 |
| ITW | 79.3 | 16,044 | 25% | 24% | 22% | 28% | 75% | 39% | — | 0.14 | 1.8% | 0.84 | -8% | 2.1 | 26 |
| CMI | 60.4 | 33,670 | 10% | 10% | 5% | 19% | 25% | 8% | 0.18 | 0.15 | 5.8% | 0.68 | -7% | 0.8 | 21 |
| AME | 54.7 | 7,401 | 25% | 24% | 21% | 13% | 18% | 15% | 0.14 | 0.11 | 6.4% | 1.11 | 0% | 0.8 | 37 |
| WAB | 48.4 | 11,167 | 14% | 13% | 8% | 7% | 10% | 4% | 0.69 | 0.17 | 12.9% | 1.41 | -10% | 2.1 | 41 |
| ROK | 43.6 | 8,989 | 19% | 19% | 15% | 21% | 67% | 20% | — | 0.17 | 4.3% | 1.01 | -4% | 1.3 | 31 |
| IR | 33.2 | 7,651 | 15% | 13% | 2% | 7% | 6% | -9% | 0.76 | 0.31 | 13.7% | 1.51 | 5% | 2.1 | 57 |
| VLTO | 28.8 | 5,503 | 23% | 23% | 22% | 28% | 44% | 26% | 0.02 | — | — | 1.04 | 2% | 0.5 | 31 |
| DOV | 27.0 | 8,093 | 16% | 15% | 12% | 13% | 25% | 13% | 0.10 | 0.05 | 1.5% | 0.67 | -5% | 1.3 | 25 |
| OTIS | 27.0 | 14,431 | 15% | 14% | 13% | 228% | -7% | -35% | — | — | — | 1.07 | -9% | 3.1 | 20 |
| XYL | 23.1 | 9,035 | 11% | 11% | 8% | 10% | 13% | 9% | 0.40 | 0.15 | 9.5% | 0.97 | 35% | 0.6 | 24 |
| FTV | 21.3 | 4,159 | 16% | 15% | 10% | 5% | 20% | 6% | — | -0.03 | -3.9% | 1.61 | -7% | 2.4 | 37 |
| SNA | 18.0 | 5,156 | 25% | 24% | 22% | 20% | 21% | 18% | 0.20 | 0.12 | 3.7% | 0.98 | -3% | -0.3 | 18 |
| ITT | 17.9 | 3,938 | 17% | 15% | 9% | 20% | 15% | 3% | 0.22 | 0.08 | 4.7% | 0.71 | -8% | -0.8 | 37 |
| NDSN | 17.9 | 3,076 | 26% | 24% | 16% | 15% | 23% | 16% | 0.14 | 0.11 | 5.5% | 1.18 | -5% | 2.1 | 31 |
| IEX | 17.1 | 3,458 | 22% | 22% | 20% | 15% | 19% | 13% | 0.08 | 0.08 | 5.5% | 1.08 | -1% | 1.6 | 35 |
| RBC | 16.7 | 1,871 | 19% | 18% | 19% | 8% | 11% | 8% | — | — | 12.1% | 1.11 | — | 1.5 | 58 |
| SWK | 14.8 | 15,130 | 3% | 8% | 1% | 3% | 10% | -3% | — | -0.14 | 3.1% | 0.14 | -6% | 4.3 | 37 |
| CNH | 14.3 | 18,095 | 11% | 7% | 3% | 53% | 17% | -8% | 0.18 | 0.04 | -3.5% | 1.29 | -7% | — | 28 |
| LECO | 14.3 | 4,233 | 16% | 15% | 11% | 28% | 36% | 21% | 0.64 | 0.20 | 5.3% | 0.97 | -7% | 1.2 | 28 |
| CR | 13.0 | 2,305 | 13% | 12% | 0% | 13% | 20% | 13% | -0.08 | — | — | 0.12 | -1% | 1.4 | 36 |
| GGG | 11.7 | 2,237 | 28% | 25% | 9% | 32% | 31% | 6% | 0.17 | 0.08 | 5.7% | 0.88 | -2% | -0.9 | 22 |
| WTS | 11.7 | 2,438 | 17% | 14% | 10% | 22% | 16% | 10% | 0.24 | 0.31 | 5.2% | 1.00 | -1% | -0.4 | 34 |
| RRX | 11.2 | 5,934 | 10% | 10% | 6% | 6% | 7% | -1% | 0.68 | 0.04 | 5.4% | 2.33 | 63% | 5.1 | 40 |
| PNR | 10.8 | 4,176 | 18% | 16% | 13% | 14% | 18% | 7% | 0.17 | 0.21 | -1.0% | 0.96 | -1% | 1.7 | 17 |
| DCI | 10.2 | 3,886 | 14% | 14% | 13% | 23% | 29% | 21% | 0.29 | 0.15 | 5.8% | 0.92 | -8% | 1.5 | 22 |
| TTC | 9.2 | 4,850 | 11% | 12% | 9% | 20% | 35% | 20% | — | 0.09 | 7.3% | 1.05 | -11% | 1.1 | 24 |
| ZWS | 7.7 | 1,696 | 13% | 12% | 8% | 9% | 15% | 7% | — | 0.14 | -1.8% | 1.86 | 39% | 0.6 | 39 |
| FSS | 7.5 | 2,180 | 14% | 12% | 8% | 15% | 17% | 11% | 0.24 | 0.18 | 11.0% | 0.79 | -0% | 1.2 | 30 |
| TKR | 7.5 | 4,582 | 13% | 13% | 9% | 11% | 16% | 10% | 0.01 | 0.06 | 4.8% | 0.88 | -8% | 2.1 | 26 |
| SPXC | 7.3 | 2,265 | 12% | 10% | 3% | 11% | 20% | -19% | 0.10 | — | 3.8% | 0.71 | 6% | 0.3 | 30 |
| AGCO | 7.0 | 10,082 | 7% | 6% | -1% | 16% | 14% | -9% | 0.25 | 0.19 | 3.0% | 0.76 | -1% | 1.9 | 10 |
| MIDD | 6.8 | 3,201 | 19% | 18% | 13% | 10% | 17% | -8% | -1.39 | -0.17 | 5.8% | 1.64 | -5% | 2.9 | — |
| GTES | 6.0 | 3,443 | 13% | 12% | 8% | 7% | 13% | 3% | 0.33 | — | — | 1.35 | -11% | 2.1 | 24 |
| ESE | 5.8 | 1,322 | 15% | 11% | 6% | 9% | 11% | 7% | 0.13 | 0.10 | 8.8% | 0.92 | -1% | -0.3 | 40 |
| BMI | 4.6 | 917 | 18% | 16% | 13% | 31% | 17% | 10% | 0.29 | — | 9.3% | 1.17 | 101060% | — | 32 |
| ESAB | 4.5 | 2,843 | 14% | 14% | 10% | 12% | 13% | 9% | 0.06 | — | — | 1.03 | 2% | 2.1 | 20 |
| FELE | 4.5 | 2,131 | 12% | 12% | 10% | 17% | 15% | 12% | 0.13 | 0.08 | 8.7% | 0.98 | -3% | 0.2 | 31 |
| AZZ | 3.8 | 1,650 | 15% | 12% | 6% | 11% | 12% | -8% | 0.38 | 0.41 | 6.4% | 1.43 | 16% | 1.5 | 12 |
| TEX | 3.8 | 5,421 | 10% | 7% | -3% | 20% | 14% | -9% | 0.21 | 0.10 | 0.8% | 0.77 | -5% | 2.9 | 17 |
| MWA | 3.5 | 1,475 | 14% | 14% | 9% | 16% | 17% | 11% | 0.37 | — | 6.3% | 0.91 | -1% | -0.3 | 16 |
| KAI | 3.2 | 1,052 | 16% | 15% | 11% | 15% | 15% | 11% | 0.10 | 0.10 | 10.4% | 1.21 | 2% | 1.2 | 32 |
| CXT | 3.0 | 1,657 | 12% | 11% | 6% | 15% | 18% | 9% | -0.12 | -0.07 | -4.9% | 1.28 | -1% | 2.6 | 21 |
| SXI | 2.7 | 892 | 17% | 14% | 9% | 15% | 12% | 4% | 0.26 | 0.11 | 1.7% | 0.69 | -2% | 1.5 | 26 |
| GRC | 1.8 | 682 | 12% | 12% | 8% | 12% | 10% | 3% | 0.38 | 0.25 | 5.3% | 1.50 | 1% | 2.2 | 34 |
| EPAC | 1.7 | 652 | 16% | 10% | -14% | 18% | 4% | -45% | — | 4.38 | -5.5% | 1.19 | -14% | 0.1 | 19 |
| ALG | 1.7 | 1,604 | 10% | 10% | 8% | 12% | 13% | 10% | 0.10 | 0.08 | 6.2% | 0.80 | 2% | -0.6 | 16 |
| HLIO | 1.5 | 839 | 12% | 13% | 7% | 7% | 10% | 2% | 0.12 | 0.02 | 15.4% | 1.26 | 3% | 2.3 | 31 |
| TNC | 1.3 | 1,204 | 8% | 7% | 3% | 12% | 13% | -2% | 0.06 | 0.03 | 4.0% | 0.75 | -0% | 1.5 | 31 |
| LNN | 0.9 | 636 | 13% | 11% | 1% | 18% | 12% | 1% | 0.09 | 0.12 | 2.1% | 0.84 | -5% | -0.8 | 17 |
| PSIX | 0.8 | 722 | 8% | 3% | -9% | 26% | -297% | -1769% | 0.79 | — | 7.1% | 0.37 | 1% | 0.5 | 7 |
| OFLX | 0.2 | 98 | 23% | 23% | 17% | 73% | 35% | 18% | -0.13 | -0.03 | 0.5% | 0.91 | 0% | — | 14 |
| TAYD | — | 42 | 18% | 13% | -10% | 26% | 10% | 1% | 0.27 | 0.11 | 1.6% | 0.79 | — | — | 23 |

Notes on odd numbers: OTIS has negative equity (spun from UTC with debt), so ROE and ROIC are meaningless. MMM's 2023 loss is
the PFAS and earplug settlements. PSIX's ROE swings come from tiny equity after losses. CNH's ROIC uses only industrial
capital tags and is overstated. [Fact: SEC data; Inference]

## 4. Who passes

| Group | Names | Why |
|---|---|---|
| **Deep dives done (Watch)** | Big: CAT, DE, ITW, PH. Quality mid-caps: GGG, LECO, SNA, DCI. Small/mid growers: MWA, FSS | ROE ≥ 15% most years, never a loss in 10 years (CAT and DE: profitable at the trough), honest records, strong brands |
| **Watch, not now** (good, study later) | NDSN, AME, IEX, ROK, DOV, PNR, WTS, ITT, CMI, OTIS, TTC, VLTO, KAI, BMI, ESE, RBC | Good businesses, but retained money earned only 8–15c per $1 (big acquisitions at high prices: NDSN, AME, IEX, RBC), or the cycle is at a peak (CMI), or negative equity (OTIS). WTS goes to the building products study (plumbing). |
| **Too hard** | MMM, HON, SWK, MIDD, PSIX, RRX, CNH, AGCO, TEX, HY, CMCO, SYM, FTV, GTES, EMR, small loss-makers | MMM: PFAS and earplug liabilities. HON: splitting into three companies, wait for clean numbers. SWK: margins 1–8%, retained −14c. MIDD: 2025 loss and impairments, break-up. PSIX: restated accounts, auditor change [Reference], ROE swings. RRX, GTES: debt 2–5× EBITDA and low ROE. CNH, AGCO, TEX, HY: weak, deeply cyclical farm and lift makers. SYM: losses. EMR: portfolio rebuilt by deals, ROIC 10%. |

## 5. Deep-dive results (2026-12-18)

| Ticker | Price | Normal OE ($m) | EV/OE | Intrinsic | 20%-a-year price | **Buy price** | Expected return now |
|---|---|---|---|---|---|---|---|
| CAT | $569.64 | 8000 | 33.5x | $275.47 | $178.42 | **$165.28** | -6.0% |
| DE | $613.52 | 6000 | 28.7x | $343.80 | $219.99 | **$206.28** | -2.9% |
| ITW | $271.24 | 3100 | 27.9x | $148.14 | $98.63 | **$98.63** | -0.5% |
| PH | $928.69 | 3750 | 34.2x | $440.32 | $266.88 | **$266.88** | -4.9% |
| GGG | $69.30 | 490 | 23.5x | $48.69 | $36.14 | **$34.08** | 4.0% |
| LECO | $256.41 | 540 | 28.0x | $143.77 | $90.54 | **$90.54** | -2.1% |
| SNA | $339.24 | 1000 | 17.6x | $300.62 | $209.37 | **$209.37** | 7.5% |
| DCI | $86.19 | 465 | 24.5x | $54.92 | $33.56 | **$33.56** | 0.8% |
| MWA | $22.01 | 165 | 20.8x | $17.54 | $10.78 | **$10.78** | 2.4% |
| FSS | $121.83 | 255 | 31.5x | $68.11 | $38.99 | **$38.99** | -3.4% |

How to read it: "Expected return now" assumes owner earnings grow from the normal-cycle base and the stock ends year 5 at a
normal 15–18× EV/OE. Today these stocks trade at 18–34× normal earnings, so most of the expected return is eaten by the
multiple falling back. [Inference] Snap-on is the closest (17.6×). All ten are **Watch** with the buy prices above (CAT and
DE at 40% margin of safety for deep cycles; the rest 30%).

**What would make them buys:** a recession or a capital-goods slump like 2015–16 or 2020, when CAT, DE and PH fell 40–50%
and quality names like ITW, GGG, DCI 25–35% [Inference from price history: TODO: need exact drawdowns]. The Watch list is
built for that day.

## 6. Method notes and guesses

- Normal margins and OE bases are written in `data/assumptions.yaml` (one line per company); `data/make_valuations.py`
  writes each `valuation.yaml` from it plus SEC history. All are [Inference/Guess].
- Exit multiples 15–18× EV/OE, growth 4–7%, discount 10%, maintenance capex 1.1× depreciation.
- CAT and DE: finance-arm debt is not deducted (matched by receivables); their profit is inside OE.
- The retained test by company over 2020/21–2025/26 flatters CAT (2020 trough start) and punishes DE (FY2021 near-peak
  start). The 10-year per-share test is the fairer one for cyclicals: CAT 21c, PH 21c, LECO 20c pass; DE 10c, SNA 12c,
  DCI 15c, ITW 14c, GGG 8c fail (they buy back stock at 20–30× earnings). Rule 5 says pay it out instead; ITW and SNA mostly do.

# Industry: Building products and construction

> **Rule change 2026-12-29:** the owner dropped the old 20%-a-year return test. Buy price is now fair value less the margin of safety, so buy prices here that rest on the old test are history. Current ones: `portfolio/watchlist.md`. <!-- buy-price-rule-2026-12-29 -->

Wind: tailwind  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-18
Valuation type: Operating (EV / owner earnings). **Cyclical:** value on margins normalised over a full cycle.

> **Verdict in one paragraph.** Two very different businesses live in this folder. **Building products** (HVAC, roofing,
> ceilings, water heaters, decking) are branded, specified products where 60–80% of demand is **repair and replacement**
> [Reference: company 10-Ks], so profits are steadier than housing starts suggest: Trane, Lennox, Armstrong and Carlisle earn
> 15–27% margins and ROE of 25%+. **Contractors** (EMCOR, Comfort Systems, IES, Sterling) earned 3–7% margins for a decade,
> then 10–16% in the 2023–26 data-centre and factory boom; their returns on capital are excellent because they need little
> capital, but the margin is the thing that can halve. The tailwind is real for commercial and data-centre HVAC and
> electrical work, and for re-roofing; **new-home building is a headwind right now** (residential HVAC and insulation volumes
> fell in 2025–26). After a sharp sell-off (contractors −29% to −69% from their highs, Lennox −41%, Watsco −39%), the
> cheapest quality names on normal margins are **Lennox (~5.6% a year expected)** and **Watsco (~3%)**; nothing is near a
> 20%-a-year price. Ten names go on Watch.

> Labels: **[Fact]** company filings or SEC data · **[Inference]** our own reasoning · **[Reference]** news or third party, not
> verified in filings. Numbers: SEC EDGAR companyfacts pulled 2026-12-18 by `data/peer_metrics.py` (46 companies, 12 years)
> and `data/latest_quarter.py`; prices Webull close 2026-12-17. IESC fiscal year ends September, ROAD September.

## 1. Industry economics

### What is in the folder (and neighbours studied here)

| Group | Companies | What they sell | Who decides |
|---|---|---|---|
| HVAC equipment | TT, CARR, JCI, LII, AAON | Heating, cooling, chillers, controls, data-centre cooling | Contractors and engineers; homeowners replace when units fail |
| HVAC distribution | WSO, FERG, POOL (filed in business_services) | Stock and deliver equipment and parts to contractors | Contractors buy from the nearest branch with stock |
| Building envelope and interiors | CSL, OC, AWI, JHX (James Hardie + AZEK), MAS, FBIN, TREX, MHK, TILE, AOS, WTS, SSD, WMS, LPX, UFPI | Roofing, insulation, ceilings, siding, faucets, decking, water heaters, valves, connectors, drainage pipe, wood | Specifying architects, roofers, plumbers, big-box retailers |
| Specialty contractors | EME, FIX, IESC, PWR, MTZ, DY, PRIM, MYRG, AGX, LMB | Electrical, mechanical, plumbing, utility and telecom work | Owners (data-centre builders, factories, utilities) |
| Heavy / civil construction and engineering | STRL, ROAD, GVA, TPC, FLR, KBR, J, ACM | Site work, roads, bridges, engineering design | Governments and large owners, often fixed-price bids |
| Home builders' suppliers and installers | BLDR, IBP | Lumber, trusses, installed insulation | Home builders |

### How the money is made and what decides who wins

- **Repair and replacement is the base.** Most HVAC units, roofs and water heaters are replaced, not newly installed; the
  owner has no choice when a unit fails in July. [Reference: Watsco and Carlisle 10-Ks describe replacement as the majority]
  Volumes still swing (2025–26 saw a residential HVAC slump after a refrigerant-change pre-buy; Carrier's residential sales
  fell ~40% in Q4 2025 [Reference: ACHR News]), but the base comes back.
- **Specification and distribution are the moats.** Engineers name Trane chillers and Armstrong ceilings in drawings;
  contractors install what their distributor stocks. Lennox sells direct to contractors through its own ~250 stores. Watsco
  is the largest HVAC distributor with ~700 branches [Reference]. [Inference: why their margins are 2–3× smaller rivals']
- **Contractors are people businesses.** They own little equipment, so ROIC is high (EME 48%, FIX 40%, IESC 48% 5-year), but
  they bid for work and carry fixed-price risk. Margins tripled in 2023–26 because data-centre owners paid for speed and
  certainty. [Fact: SEC margins; Inference for the cause]
- **Costs:** steel, copper, aluminium, refrigerants, asphalt, labour. Branded makers passed inflation through; weak ones
  (MHK, WHR, JELD) did not. [Fact: SEC margins]

### Tailwind or headwind

- **Tailwind:** data centres, factories (reshoring), commercial HVAC upgrades (efficiency rules, refrigerant change),
  ageing US housing stock (median home ~40 years old [Reference]), re-roofing, and infrastructure spending. [Inference]
- **Headwind now:** new-home building and residential HVAC volumes (high mortgage rates); contractors' data-centre pipeline
  after the AI pause (FIX fell sharply after its Q3 2026 report [Reference: Motley Fool 2026-10-23]). Stocks vs 52-week
  highs: STRL −69%, DY −68%, AGX −56%, IESC −55%, FIX −42%, LII −41%, WSO −39%, EME −29%, TT −22%. [Fact: Webull]
- **Verdict:** keep **tailwind** for the folder (commercial, repair, data-centre work); treat housing-linked names as neutral.

## 2. Key metrics for this industry

Operating margin through the cycle (10-year average and worst year), share of repair/replacement, ROIC, retained earnings
test (company and per share), net debt / EBITDA, and for contractors: backlog and gross margin on new work.

## 3. Peer table

USD millions unless noted; SEC EDGAR 10-K data pulled 2026-12-18 (`data/peer_metrics_2026-12-18.csv`). ROE uses start-of-year
equity. Market cap = Webull close 2026-12-17 × latest diluted shares. "—" = not meaningful (negative equity, losses, missing
tags; MAS and LII have tiny or negative equity from buybacks, so their ROE is huge or negative and ROIC is the measure).

| Ticker | Mkt cap $B | Revenue FY | Op margin 5y | Op margin 10y | Worst op margin 10y | ROIC 5y | ROE 10y (start eq.) | Worst ROE 10y | $ per $1 retained, company 5y | $ per $1 retained, per share 10y | Revenue growth 10y/yr | FCF / NI 5y | Share count 5y | Net debt / EBITDA | P/E last FY |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PWR | 98.7 | 28,480 | 5% | 5% | 4% | 10% | 11% | 6% | 0.19 | 0.16 | — | 1.41 | 4% | 2.7 | 96 |
| TT | 87.7 | 21,322 | 17% | 15% | 12% | 24% | 26% | 12% | 1.20 | 0.22 | 4.8% | 0.96 | -7% | 0.7 | 30 |
| JCI | 85.9 | 25,666 | 9% | 8% | 5% | 6% | 13% | 3% | — | 0.33 | 2.1% | 0.78 | -15% | 2.0 | 30 |
| FERG | 47.6 | 30,762 | 9% | 9% | 8% | 34% | 36% | 33% | -0.26 | — | — | 0.98 | -9% | 1.2 | 26 |
| FIX | 42.8 | 9,102 | 10% | 9% | 6% | 40% | 29% | 15% | 0.51 | 0.39 | 19.1% | 1.21 | -4% | -0.6 | 42 |
| CARR | 42.4 | 21,747 | 13% | 15% | 10% | 15% | 28% | 10% | -0.13 | — | — | 0.56 | -2% | 3.1 | 29 |
| EME | 30.8 | 16,986 | 8% | 6% | 3% | 48% | 22% | 6% | 0.78 | 0.27 | 9.7% | 1.10 | -19% | — | 24 |
| CSL | 17.2 | 5,020 | 21% | 17% | 11% | 17% | 23% | 11% | — | 0.13 | 3.5% | 0.97 | -21% | 1.5 | 23 |
| J | 17.1 | 15,777 | 6% | 5% | 2% | 9% | 9% | 4% | — | 0.05 | 3.7% | 1.17 | -10% | 2.7 | 43 |
| MAS | 16.2 | 7,562 | 16% | 16% | 15% | 53% | -469% | -1385% | — | 0.13 | 0.6% | 1.15 | -20% | 1.6 | 20 |
| MTZ | 14.7 | 14,299 | 2% | 3% | -1% | 5% | 15% | -2% | 0.11 | 0.20 | 13.0% | 2.82 | 7% | 2.1 | 37 |
| JHX | 13.1 | 4,836 | 16% | 16% | 9% | 23% | -10% | -123% | -0.18 | -0.09 | 10.8% | 0.78 | 22% | 4.5 | 127 |
| LII | 12.2 | 5,195 | 17% | 15% | 12% | 51% | -159% | -2713% | 0.45 | 0.19 | 4.1% | 0.79 | -8% | 1.2 | 15 |
| WTS | 11.7 | 2,438 | 17% | 14% | 10% | 22% | 16% | 10% | 0.24 | 0.31 | 5.2% | 1.00 | -1% | -0.4 | 34 |
| OC | 10.9 | 10,103 | 14% | 12% | -2% | 16% | 12% | -10% | — | -0.27 | 6.6% | 1.63 | -23% | 4.6 | — |
| ACM | 10.6 | 15,096 | 5% | 4% | 2% | 16% | 8% | -6% | — | 0.18 | — | 1.79 | -13% | 1.8 | 36 |
| WSO | 10.5 | 7,239 | 11% | 10% | 8% | 29% | 23% | 18% | 0.31 | 0.47 | 5.8% | 1.03 | 8% | -0.3 | 23 |
| STRL | 9.8 | 2,490 | 12% | 9% | -1% | 33% | 22% | -10% | 0.35 | 0.36 | 14.8% | 1.71 | 10% | -0.2 | 34 |
| WMS | 8.9 | 3,050 | 21% | 17% | -6% | 26% | 30% | -50% | 0.28 | 0.21 | 9.0% | 0.99 | 10% | 1.7 | 21 |
| AOS | 8.6 | 3,830 | 17% | 18% | 10% | 33% | 24% | 13% | — | 0.14 | 4.2% | 1.06 | -13% | -0.0 | 16 |
| MHK | 8.3 | 10,785 | 4% | 7% | -3% | 4% | 8% | -6% | — | -0.03 | 2.9% | 1.83 | -13% | 1.0 | 22 |
| FLR | 8.1 | 15,503 | 0% | 0% | -5% | 24% | 2% | -54% | 0.40 | — | -1.5% | 0.12 | 16% | 3.6 | — |
| AWI | 7.7 | 1,621 | 25% | 26% | 23% | 24% | 38% | -27% | 1.05 | 0.19 | 7.2% | 0.67 | -9% | 0.5 | 25 |
| SSD | 7.6 | 2,333 | 21% | 19% | 14% | 29% | 19% | 11% | 0.15 | 0.16 | 11.4% | 0.76 | -5% | -0.2 | 22 |
| POOL | 7.4 | 5,289 | 14% | 13% | 10% | 33% | 74% | 32% | 0.10 | 0.11 | 8.4% | 0.89 | -9% | 1.8 | 18 |
| IESC | 7.4 | 4,478 | 10% | 8% | 3% | 48% | 26% | -6% | 0.44 | 0.33 | 20.5% | 0.61 | -4% | — | 14 |
| AAON | 7.3 | 1,442 | 15% | 16% | 10% | 22% | 23% | 13% | 0.07 | 0.09 | 14.9% | 0.60 | 3% | — | 68 |
| GVA | 6.9 | 4,424 | 4% | 2% | -4% | 10% | 4% | -13% | 2.06 | 1.20 | 6.4% | 1.22 | 16% | 1.7 | 34 |
| IBP | 5.7 | 2,971 | 13% | 11% | 7% | 25% | 38% | 26% | 0.54 | 0.24 | 16.2% | 1.05 | -8% | 1.3 | 22 |
| FBIN | 5.5 | 4,463 | 15% | 14% | 11% | 11% | 20% | 12% | -0.63 | 0.02 | -0.3% | 0.92 | -14% | 3.6 | 18 |
| BLDR | 5.3 | 15,191 | 12% | 10% | 4% | 32% | 51% | 10% | — | 0.07 | 15.6% | 1.19 | -5% | 3.1 | 12 |
| DY | 5.3 | 5,546 | 6% | 4% | 2% | 11% | 17% | 4% | 0.38 | 0.16 | — | 0.71 | -8% | 3.3 | 19 |
| TREX | 5.2 | 1,174 | 24% | 24% | 22% | 35% | 42% | 21% | 0.04 | 0.09 | 10.3% | 0.40 | -8% | — | 27 |
| TPC | 5.0 | 5,543 | 0% | 1% | -8% | 2% | -2% | -21% | — | — | — | -3.35 | 5% | -1.2 | 62 |
| AGX | 4.9 | 945 | 10% | 9% | -23% | -104% | 17% | -11% | 0.88 | 0.35 | — | 2.08 | -11% | — | 36 |
| LPX | 4.8 | 2,708 | 25% | 21% | -1% | 52% | 37% | -0% | -0.93 | 0.06 | 3.6% | 0.78 | -38% | 0.2 | 33 |
| MYRG | 4.7 | 3,658 | 4% | 3% | 2% | 17% | 13% | 5% | 0.27 | 0.18 | — | 0.99 | -7% | -0.4 | 40 |
| KBR | 4.5 | 7,786 | 7% | 6% | 1% | 12% | 14% | -16% | — | 0.27 | 4.3% | 2.38 | -9% | 2.2 | 11 |
| GFF | 4.3 | 1,848 | 9% | 8% | -7% | 10% | 58% | -24% | — | 0.89 | 2.3% | 2.51 | -15% | 2.1 | 14 |
| ROAD | 4.2 | 3,674 | 7% | 7% | 3% | 10% | 14% | 5% | 0.39 | — | — | 1.16 | 9% | 3.8 | 29 |
| UFPI | 4.1 | 6,320 | 8% | 7% | 5% | 27% | 19% | 9% | 0.03 | 0.08 | 8.2% | 1.01 | -5% | -1.4 | 14 |
| PRIM | 3.8 | 7,575 | 5% | 5% | 3% | 14% | 14% | 6% | 0.18 | 0.22 | — | 0.91 | 13% | -0.1 | 14 |
| TILE | 1.7 | 1,387 | 9% | 8% | -4% | 12% | 13% | -20% | 0.69 | 0.13 | 3.3% | 1.35 | 1% | 0.5 | 15 |
| WHR | 1.3 | 15,524 | 4% | 5% | -5% | 7% | 14% | -31% | — | -1.01 | -2.9% | 4.46 | -11% | 5.0 | 4 |
| APOG | 0.9 | 1,405 | 7% | 7% | 2% | 14% | 14% | 1% | — | 0.02 | 33.3% | 1.39 | -18% | 1.4 | 17 |
| LMB | 0.7 | 647 | 5% | 4% | 0% | 24% | 12% | -4% | 0.27 | — | — | 1.30 | 50% | 0.4 | 17 |

Not in the table: BLD (TopBuild) and AMWD were not found in the SEC ticker list (TopBuild's ticker lookup failed; TODO:
check); JELD and QXO are loss-makers.

**Kitchen cabinets (added 2026-12-29).** American Woodmark (AMWD) merged into MasterBrand on May 28, 2026 and no longer trades. Operating margins:
MasterBrand 10.8% (2017), 11.2% (2023), 4.3% (2025); Woodmark 8-10% in normal years, 1.9% in FY2022; Howdens (UK, own depots, no debt) 14.7% in 2025.
Low barriers, two big home-center customers and imports keep returns ordinary. MasterBrand is Too hard for now because of its debt
(`MBC/research.md`). [Fact: 10-Ks and Howdens' results; Inference]

## 4. Who passes

| Group | Names | Why |
|---|---|---|
| **Deep dives done (Watch)** | Big: TT, LII, CSL, EME, FIX. Small/mid growers: WSO, IESC, STRL, IBP, AWI | ROIC 17–51%, profitable every year in 10 (STRL from 2017), retained earnings tests pass on the company basis |
| **Watch, not now** | AOS, SSD, WMS, WTS, AAON, POOL, FERG, PWR, MYRG, PRIM, DY, ROAD, AGX, LMB, TREX, UFPI, JCI | Good but: per-share retained test below 20c (AOS, SSD, POOL, TREX, UFPI), low ROE (PWR 11%, JCI 13%), heavy acquisition debt (ROAD, DY), or record margins with short records (AGX, LMB) |
| **Too hard** | CARR, OC, MHK, WHR, JHX, FBIN, BLDR, LPX, MAS (equity negative but fine business; parked), FLR, TPC, KBR, GVA, J, ACM, MTZ, TILE, APOG, GFF | CARR: big portfolio changes and 2026 loss; OC: 2025 loss on write-downs; MHK, WHR: low ROE, falling margins; JHX: AZEK deal and shareholder revolt [Reference], ROE negative; FBIN, BLDR, LPX: housing-cycle earnings with weak retained tests; FLR, TPC, KBR, GVA: fixed-price project losses; J, ACM: engineering with ROE under 10%; MTZ: margins 2–3%; GFF: equity tiny after buybacks, mixed business |

## 5. Deep-dive results (2026-12-18)

| Ticker | Price | Normal OE ($m) | EV/OE | Intrinsic | 20%-a-year price | **Buy price** | Expected return now |
|---|---|---|---|---|---|---|---|
| TT | $389.80 | 3000 | 29.8x | $223.85 | $155.66 | **$155.66** | -0.6% |
| LII | $343.69 | 640 | 20.7x | $266.34 | $175.28 | **$175.28** | 5.6% |
| CSL | $397.48 | 720 | 25.0x | $241.13 | $144.18 | **$144.18** | 0.6% |
| EME | $681.35 | 1020 | 29.2x | $412.60 | $259.23 | **$259.23** | -3.4% |
| FIX | $1,209.93 | 700 | 58.4x | $417.53 | $273.80 | **$273.80** | -15.8% |
| WSO | $276.32 | 460 | 24.4x | $198.42 | $139.42 | **$139.42** | 3.1% |
| IESC | $183.33 | 275 | 26.9x | $126.65 | $71.17 | **$71.17** | -2.4% |
| STRL | $318.27 | 240 | 41.3x | $143.04 | $80.14 | **$80.14** | -10.9% |
| IBP | $209.39 | 275 | 23.2x | $140.99 | $80.55 | **$80.55** | 0.8% |
| AWI | $176.81 | 335 | 23.7x | $120.29 | $81.42 | **$81.42** | 2.6% |

All ten are **Watch**. Contractors (IESC, STRL) get 40% margin of safety: their normal margin is the most uncertain number
in this study, and IES is a controlled company. Watsco gets 25% (low risk: distribution, no real debt, steady margins).

## 6. Method notes and guesses

- Assumptions in `data/assumptions.yaml`; `data/make_valuations.py` writes each `valuation.yaml` from SEC history.
- Normal margins: TT 16.5%, LII 16%, CSL 18%, EME 7%, FIX 9%, WSO 9%, IESC 8%, STRL 11%, IBP 11%, AWI 25% [Guess, each
  between the 10-year average and today's record]. If data-centre margins prove permanent, contractors' buy prices roughly
  double; that is the main thing to re-check after FY2026 10-Ks.
- FIX revenue base ($10.5B) is a guess: its TTM revenue tag did not compute cleanly. TODO: check from the Q3 2026 10-Q.

Kitchen appliances: Hamilton Beach against SharkNinja, Helen of Troy, Newell, Spectrum, De'Longhi and SEB (2026-12-30): see [HBB](HBB/research.md), section 6. Full study: ordinary business, well run; buy $16.38, fair value $25.20.

# Industry: Electrical equipment and grid gear

Wind: tailwind  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-18
Valuation type: Operating (EV / owner earnings). **Cyclical:** value on margins normalised over a full cycle, never on 2025–2026 margins.

> **Verdict in one paragraph.** The tailwind is real and confirmed for **grid and power equipment** (transformers, switchgear,
> utility hardware, gas turbines, data-centre power and cooling): US power use is setting records, utilities plan about
> $1.3 trillion of spending in 2026–30, transformers are 30% short of demand, and order books are the biggest these companies
> have ever had (GE Vernova $197B, Eaton Electrical backlog +46%, Powell backlog 2.1× a year's sales). But this is a **cyclical
> industry near the top of its cycle**: margins at Hubbell, Eaton and Powell are far above their 10-year averages, the AI
> data-centre build is in its fourth year, and the stocks fell 20–35% from their highs in Nov–Dec 2026 on exactly that fear.
> The rest of the folder (solar, hydrogen, home batteries) is a **policy-driven headwind** with poor or no profits.
> **Deep dives: Hubbell first, then Eaton. Among smaller names: Powell Industries.** Later: Vertiv, GE Vernova (after its
> first clean year, FY2026 10-K), and Modexus (ex-Modine) once its new shape has a full year of numbers.
> Solar, hydrogen, fuel cells, storage and a few troubled names go to the too hard pile.

> Labels: **[Fact]** company filings or SEC data · **[Inference]** our own reasoning · **[Reference]** news or third party, not
> verified in filings. Numbers: SEC EDGAR companyfacts pulled 2026-12-18 by `data/peer_metrics.py`; prices Webull close
> 2026-12-17. Fiscal years labelled by the calendar year they end in (ENS, NXT, MOD, AMSC end in March: "FY2026" = year to
> March 2026; the script's CSV labels those one year earlier).

## 1. Industry economics

### The businesses in this folder

| Group | Companies | What they sell | Who buys |
|---|---|---|---|
| Grid and utility hardware | HUBB (63% utility), PLPC, part of ETN, GEV Electrification (incl. Prolec GE transformers) | Connectors, insulators, arresters, poles hardware, meters, transformers, substations | Electric utilities, which recover the cost in their regulated rates |
| Power distribution in buildings and data centres | ETN, NVT, POWL, FPS, VRT, part of HUBB, AYI (lighting and controls) | Switchgear, breakers, busway, UPS, enclosures, cooling, lighting | Data-centre builders, factories, LNG and oil plants, commercial buildings |
| Power generation equipment | GEV (gas turbines, wind), BE (fuel cells), GNRC (standby generators), ENS (industrial batteries) | Turbines and service contracts, on-site power, back-up power | Utilities, independent power producers, data centres, homeowners |
| Solar and storage | FSLR, NXT, ARRY, SHLS, ENPH, SEDG, RUN, FLNC, JKS, CSIQ | Panels, trackers, inverters, home solar leases, battery systems | Solar developers and homeowners, driven by tax credits |
| Hydrogen and other new tech | PLUG, FCEL, BLDP, NPWR, AMSC, EAF (graphite electrodes) | Fuel cells, electrolysers, superconductor wire, grid controls | Mostly subsidy-driven projects |
| Filed here but really other industries | EMR (now mostly automation software and valves), WWD (mostly aerospace), LFUS (electronic fuses), FELE (water pumps) | | Compare them in `industrial_machinery`, `aerospace_defense`, `tech_hardware` instead |

[Inference from 10-K business descriptions; HUBB 63% utility share is [Fact: Hubbell 10-K 2025, Item 1].]

### How the money is made and what decides who wins

- **Mostly made-to-order products with a long life and a small share of the buyer's project cost.** A switchgear line-up or a
  utility connector is a few percent of a data centre's or a power line's cost, but if it fails the whole asset stops. Buyers
  care about reliability, delivery date and being on the approved list more than price. [Inference]
- **Specifications and approved-vendor lists are the moat.** Utilities and engineers write named products into standards; a new
  supplier must be tested and approved, which takes years. Distributors (e.g. WESCO) stock the brands contractors know. This is
  why Hubbell and Eaton keep 15–20% operating margins while contractors who install the same gear (Quanta, PWR) earn ~5%
  [Fact: SEC data, 5-year operating margins: HUBB 18%, ETN 17%, PWR 5%].
- **Installed base and service.** Gas turbines earn most of their lifetime profit from service contracts over 20–30 years; GE
  Vernova reports separate equipment and services backlogs (TODO: need the services share from the FY2025 10-K). Vertiv and Eaton
  also sell service on UPS and cooling. Service income is the steady part of a cyclical industry. [Inference]
- **Costs:** copper, steel and electrical steel, aluminium, plus skilled labour. Tight supply in 2022–2026 let makers raise
  prices faster than costs (transformer prices +77% since 2019) [Reference: Wood Mackenzie, Aug 2025]. That is part of why
  margins are at records, and it will reverse when capacity catches up. [Inference]
- **Low-cost producer matters in the down years.** Rule 8 of the repo: cyclicals are acceptable only if they stay profitable and
  keep a strong balance sheet in a downturn. Our bad-year column shows Hubbell never dropped below 12% operating margin or 15% ROE
  in ten years; Eaton's worst was 11% margin in 2020; Powell lost money in FY2017–18 [Fact: SEC data].

### Supply, demand and the cycle

- **Demand is real:** US electricity use hit a record 4,195 billion kWh in 2025 and the EIA expects 4,269 in 2026 and 4,399 in
  2027 (+3.0%), with commercial use (where data centres sit) passing residential for the first time
  [Reference: Reuters on EIA STEO, July 2026]. Investor-owned utilities plan about **$1.3 trillion of capital spending in
  2026–30** [Reference: S&P Global Market Intelligence, Apr 2026]. Power transformers run a ~30% supply deficit with US demand
  +116% since 2019; 80% of US power transformers are imported [Reference: Wood Mackenzie, Aug 2025]; lead times up to four
  years [Reference: pv magazine USA, May 2026].
- **Order books confirm it:** GE Vernova Q3 2026 orders $29B (+96% organic), backlog $197B, gas turbine backlog plus slot
  reservations 122 GW [Fact: GEV 8-K, Q3 2026]. Eaton Q3 2026 sales +28% (organic +19%), Electrical backlog +46%,
  Electrical book-to-bill 1.2 [Fact: Eaton 8-K, Q3 2026]. Powell FY2026 book-to-bill 2.0, backlog $2.7B (+96%) against
  $1.26B of revenue [Fact: Powell 8-K, Q4 FY2026]. Vertiv Q3 2026 sales +61% to $4.31B, organic orders more than doubled
  [Reference: Vertiv Q3 2026 release headline].
- **But it is a cycle, and the market has started to price the top:**
  - Margins are at records. Hubbell's operating margin was 12–15% from 2014 to 2022 and 19–21% in 2023–2025; Powell's was
    0–4% from FY2015 to FY2022 and 21% in FY2026 [Fact: SEC data]. When lead times shrink, pricing power goes. [Inference]
  - The data-centre build is "near the fourth year of the upcycle"; one bank sees global data-centre installations growing
    +81% in 2027 but only +24% in 2028 [Reference: JPMorgan note, Nov 2026, via KuCoin News].
  - Politics and customers: after the Nov 2026 election, talk of pauses on new data-centre approvals (Texas) and SoftBank's
    $3.7B charge and change in how it buys turbines hit the group; GE Vernova and Vertiv fell 12% in a week
    [Reference: TIKR, Nov 2026]. Prices on 2026-12-17 vs 52-week highs: GEV −33%, VRT −50%, ETN −30%, HUBB −24%, POWL −49%
    [Fact: Webull].
  - Customers are ordering years early to secure slots. Some of today's backlog is "double ordering" that can be cancelled;
    Powell's own release warns that backlog "may be canceled or modified" [Fact: Powell 8-K]. [Inference: watch cancellations.]
- **History says these booms end badly for gear makers who expand at the top.** Generac's EPS went $8.30 (2021) → $3.27
  (2023) after the pandemic generator boom; First Solar lost money in 4 of the last 10 years [Fact: SEC data].

### Regulation and policy that matter

- **Utility rate cases** decide how fast utilities can spend; rising power bills are now a political issue. [Inference]
- **Tariffs and the US ban on Chinese bulk-power equipment** protect US-made gear but raise input costs. [Reference: Wood Mackenzie]
- **Solar and wind tax credits** were cut back by the 2025 budget law (projects must start building by mid-2026 or be in
  service by end-2027 for the main credits); manufacturing credits (45X) still prop up FSLR and ENS profits. [Reference; TODO:
  need exact 45X amounts from FSLR and ENS 10-Ks]. This is why solar is a headwind / too hard. [Inference]

### Wind call, with evidence

| Part of the folder | Call | Why |
|---|---|---|
| Grid, utility hardware, power distribution, data-centre power | **Tailwind (confirmed), cyclical** | Record demand, $1.3T utility capex, transformer shortage, record backlogs (above). Risk: peak margins, AI capex slowdown after 2027. |
| Gas turbines | **Tailwind, very cyclical** | 3-maker oligopoly (GE Vernova, Siemens Energy, Mitsubishi) sold out into 2029–30 [Reference]; the 2017–19 bust nearly broke GE Power. |
| Lighting, back-up generators, pumps, batteries | Neutral | Follow construction, storms and industry, not the grid build. |
| Solar, home solar, storage, hydrogen, fuel cells | **Headwind** (policy) | Tax credits shrinking, Chinese oversupply, most companies lose money (peer table). |

## 2. Key metrics to compare companies in this industry

- Organic growth, orders and book-to-bill, backlog in months of sales
- Operating margin **through the cycle** (10-year average and worst year), not the latest year
- Share of revenue from utilities vs data centres vs oil & gas (concentration)
- Service / aftermarket share
- ROE on start-of-year equity and $ earned per $1 retained (per share, for buyers back of stock)

## 3. Peer table

USD millions; data 2026-12-18 (SEC EDGAR 10-K facts). ROE = net income ÷ equity at the start of the year. Retained test
(per share) = rise in diluted EPS ÷ sum of (EPS − dividends per share) over the window; ≥ 20% passes. Free cash flow / NI over
5 years. "Bad year" = worst operating margin / worst ROE in the last 10 years. P/E = price ÷ last full-year diluted EPS.
EV/EBIT(norm) = enterprise value ÷ (10-year average operating margin × last revenue × 78%), a rough cycle-normal multiple, **not**
a valuation.

### 3a. The big companies (understand the industry here)

| Ticker | Last FY | Revenue | Op. margin 5y / 10y | Bad-year margin | ROE 5y / 10y | Bad-year ROE | Retained test 5y / 10y | Net debt / EBITDA | FCF / NI | Mkt cap $B | P/E | EV/EBIT(norm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HUBB | FY2025 | 5,845 | 18% / 16% | 12% | 26% / 22% | 15% | **26% / 22%** | 1.5× | 0.99 | 22.6 | 25.9 | 34 |
| ETN | FY2025 | 27,448 | 17% / 18% | 11% | 18% / 16% | 9% | **32% / 19%** | 1.5× | 0.86 | 128.9 | 31.7 | 36 |
| VRT | FY2025 | 10,230 | 13% / 12% | 4% | 28% / n/a | −5% | 77% / n/a | 0.6× | 1.49 | 73.3 | 55.8 | 75 |
| GEV | FY2025 | 38,068 | 1% / n/a | −10% | n/a (4 yrs) | −4% | n/a | net cash 8.8B | 0.98 | 213.1 | 45.5* | n/a |
| AYI | FY2026 (Aug) | 4,642 | 14% / 13% | 11% | 19% / 18% | 13% | 14% / 11% | 0.1× | 1.25 | 9.2 | 18.1 | 20 |
| NVT | FY2025 | 3,893 | 16% / 14% | 2% | 16% / 12% | −2% | 46% / n/a | 2.0× | 0.92 | 19.4 | 27.9 | 47 |
| EMR | FY2026 (Sep) | 18,982 | 16% / 16% | 12% | 39%** / 32% | 10% | 3% / 6% | 2.9× | 0.51 | 87.5 | 33.3 | 44 |
| WWD | FY2026 (Sep) | 4,357 | 15% / 14% | 10% | 16% / 15% | 8% | 26% / 17% | 1.0× | 0.77 | 21.1 | 38.1 | 47 |
| PWR (neighbour) | FY2025 | 28,480 | 5% / 5% | 4% | 13% / 11% | 6% | 16% / 16% | 2.7× | 1.41 | 98.3 | 96 | 90 |

\* GE Vernova's 2025 net income of $4.9B includes a **$2.9B tax benefit** (valuation allowance release); adjusted EBITDA margin
was 8.4% [Fact: GEV Q4 2025 release]. Excluding it, P/E is ~110×. \*\* Emerson's ROE is inflated by the 2023 gain on selling
Copeland (net income $13.2B that year) [Fact: SEC data].

### 3b. Small and mid caps (where Murphy expects the best candidates)

| Ticker | Last FY | Revenue | Op. margin 5y / 10y | Bad-year margin | ROE 5y / 10y | Bad-year ROE | Retained test 5y / 10y | Net debt / EBITDA | Revenue growth 5y | Mkt cap $B | P/E |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **POWL** | FY2026 (Sep) | 1,256 | 16% / 11% | −5% | 28% / 14% | −3% | **40% / 41%** | net cash 861M | 22%/yr | 6.0 | 27.4 |
| ENS | FY2026 (Mar) | 3,751 | 10% / 13% | 6% | 15% / 14% | 9% | 16% / 12% | 1.2× | 5%/yr | 4.8 | 17.6 |
| FELE | FY2025 | 2,131 | 12% / 12% | 10% | 17% / 15% | 12% | 8% / 8% | 0.2× | 11%/yr | 4.4 | 31.0 |
| PLPC | FY2025 | 669 | 10% / 9% | 6% | 13% / 11% | 6% | 3% / 10% | net cash | 7%/yr | 1.3 | 38.2 |
| GNRC | FY2025 | 4,209 | 12% / 14% | 7% | 17% / 26% | 6% | −11% / 4% | 1.9× | 11%/yr | 13.4 | 84.6 |
| FPS | FY2026 | 1,420 | 13% (2 yrs) | n/a | n/a (IPO Feb 2026) | n/a | n/a | 1.9× | n/a | 7.2 | n/a |
| MOD (Modexus; neighbour) | FY2026 (Mar) | 3,181 | 9% / 6% | −5% | 25% / 11% | −43% | 48% / 20% | 0.9× | 12%/yr | 13.5 | 112 |
| AEIS (neighbour) | FY2025 | 1,799 | 9% / 12% | 2% | 14% / 21% | 5% | 2% / 25% | net cash | 5%/yr | 9.4 | 60.6 |
| VICR (neighbour) | FY2025 | 453 | 11% / 8% | −3% | 11% / 9% | −5% | 38% / n/a | net cash | 9%/yr | 6.8 | 56.2 |
| LYTS (neighbour) | FY2026 (Jun) | 689 | 6% / 4% | −6% | 13% / 6% | −12% | 17% / 30% | 4.4× | 17%/yr | 0.5 | 21.0 |

### 3c. Solar, storage, hydrogen (for the record)

| Ticker | Revenue | Op. margin 5y / 10y | Bad-year margin | ROE 5y | Note |
|---|---|---|---|---|---|
| FSLR | 5,219 | 24% / 13% | −20% | 12% | Losses in 4 of 10 years; profit propped by 45X credits; FCF ≈ 0 over 5 years (capex 29% of revenue) |
| NXT | 3,559 | 17% / 17% | 5% | 26% | Best of the solar group (net cash $1.1B, P/E 19.7) but US demand hangs on the tax-credit cliff |
| ENPH | 1,473 | 15% / 14% | −19% | n/a | Revenue down from $2.3B (2023); SBC 15% of revenue |
| SEDG, ARRY, RUN, SHLS | 475–2,957 | −64% to 15% | | | Losses, dilution (ARRY, RUN shares +26–29% in 5 yrs) or negative equity |
| FLNC | 2,334 | −6% | −24% | −17% | Losing money, gross margin 3–7% |
| BE | 2,024 | −7% / −14% | −116% | n/a | First real profits only in 2025–26; shares +73% in 5 years; P/E 131× TTM |
| PLUG | 710 | −173% | | −50% | Losses every year, shares +41% in 5 years, price $1.07 |
| AMSC | 299 | −6% / −11% | | 2% | FY2026 profit mostly a tax benefit; material weakness in internal control reported again in 2026 [Reference: AMSC 10-K/10-Q] |

[Fact: all numbers from SEC data via `data/peer_metrics.py` unless marked.]

## 4. Verdict: who is the best business here and why

### Ranking of business quality (not price)

1. **Hubbell (HUBB): best business in the folder.** Ten years with ROE never below 15% (average 22%) and operating margin never
   below 12%, retained earnings test passes on both windows (22–26 cents per $1), debt modest (1.5× EBITDA), free cash flow =
   net income. 63% of sales go to utilities, which spend on the grid under regulated rates, so it depends less on the AI build
   than Vertiv or Eaton. Weakness: margins are at a record 21% vs 13–15% before 2023, so normal earnings are lower than today's;
   bolt-on acquisitions every year ($2.3B in 5 years). P/E 26 on peak margins. [Fact: SEC data, Hubbell 10-K] [Inference]
2. **Eaton (ETN): the best large, diversified name.** ROE 16–22% and margins 17–19% in normal years, worst year 2020 still 11%
   margin; retained test 19% (10 years, just under) and 32% (5 years); shares falling. Biggest exposure to data centres
   (Electrical backlog +46%), plus aerospace. Price: P/E 32 even after a 30% fall. [Fact: SEC data, Eaton 8-K Q3 2026]
3. **Vertiv (VRT): fastest grower, shortest record.** Pure data-centre power and cooling; sales $4.4B (2020) → $10.2B (2025),
   Q3 2026 +61%. But only five profitable years since its 2020 SPAC listing, shares +27% in 5 years, ROE high partly because
   equity was thin, and the technology is shifting (liquid cooling, 800-volt DC power) with a few hyperscaler customers.
   Deep dive done 2026-12-18 (Duet): **Watch, buy price $75** (intrinsic $125 on an 18% normal margin; price $190). [Fact: SEC data] [Inference]
4. **GE Vernova (GEV): great position, not enough clean history.** One of three gas-turbine makers worldwide, a huge service
   base and $197B backlog. But only four years as a separate company, operating margin was negative until 2024, 2025 profit is
   60% tax benefit, and the wind segment is weak. Wait for the FY2026 10-K (Feb 2027) for the first clean year, then deep dive.
5. **nVent (NVT), Acuity (AYI): good, not great.** nVent: ROE 12% (10y) and 16% (5y); buys growth (goodwill $2.7B vs equity
   $3.7B). Acuity: steady 18–19% ROE and the cheapest big name (P/E 18), but lighting is a neutral-wind business and it fails
   the retained test (11–14 cents per $1).
6. **Emerson, Woodward, Littelfuse, Franklin Electric** are filed here by SIC code but earn most of their profit elsewhere
   (automation software, aerospace, electronic fuses, water pumps). Compare them in their own industries; suggest moving them via
   `screen/industry_overrides.csv` (not done here).

### Small and mid caps

- **Powell Industries (POWL): the best small/mid candidate.** Custom switchgear and power rooms for LNG, oil & gas, utilities and
  now data centres. No debt and $861M cash, ROE 34–43% in FY2024–26, retained test 41 cents per $1 over 10 years, 2.1 years of
  sales in backlog. **Big warning:** it is the most cyclical name in the table: operating margin was 0–4% for FY2015–22 and it
  lost money in FY2017–18. The deep dive must value it on normal margins (10-year average 11%), not 21%, and check how much of
  the backlog is one-off LNG mega-projects. [Fact: SEC data, Powell 8-K] [Inference]
- **Modexus (MOD, ex-Modine): later.** Data-centre cooling grew fast; 5-year ROE 25%, retained test 48% (5y) and 20% (10y). But
  the company just spun its old vehicle business into Gentherm (Nov 2026) and renamed itself, so the past numbers are a different
  company. Revisit after the first full year in its new shape. Filed in `industrial_machinery`. [Reference: Modine 8-K/425]
- **EnerSys (ENS): watch, not now.** Cheapest on normal earnings (P/E 17.6, EV/EBIT(norm) 14) but fails the retained test
  (12–16 cents) and recent profits include 45X manufacturing credits (TODO: need amount from 10-K).
- **Preformed Line Products (PLPC): watch, not now.** Grid hardware with a family owner and net cash, but ROE only 11–13% and
  retained test 3–10 cents. Earnings jumped in 2026 (TTM EPS $11.9 vs $7.14 in FY2025) [Fact: Webull]; check if that lasts.
- **Forgent (FPS): too new.** Switchgear and transformer maker, IPO Feb 2026 at $27 raising $1.5B, still controlled by its
  private-equity owner [Reference: Renaissance Capital, Bloomberg]. Needs two annual reports.
- **Generac (GNRC): not now.** EPS fell from $8.30 (2021) to $2.69 (2025); retained test negative; the data-centre generator
  push is new. Filed as a cyclical with a falling record.
- **Gone:** Atkore (conduit) bought by Prysmian for $3.8B and Thermon (heat tracing) agreed to be bought by CECO for $2.2B
  [Reference: Bloomberg Law, 2026]. Both left the US list. The fact that buyers paid up for these shows private value in the space.

### Suggested deep dives (each in its own thread)

| Order | Ticker | Why |
|---|---|---|
| 1 | **HUBB** | Best 10-year record; grid (utility) exposure is the steadiest part of the tailwind |
| 2 | **ETN** | Best large diversified name; data-centre and utility leader |
| 3 | **POWL** | Best small/mid: debt-free, high returns, huge backlog; must normalise for the cycle |
| Later | VRT | After HUBB/ETN; check durability through a data-centre slowdown |
| Later | GEV | After FY2026 10-K (first year without big one-offs) |
| Later | MOD | After a full year as Modexus |

All of these trade on peak-cycle earnings. Expect buy prices well below today's prices; the value is in having the work done
before the cycle turns. [Inference]

### Too hard (added to `portfolio/too_hard.md`)

FSLR, NXT, ENPH, SEDG, ARRY, RUN, SHLS (solar: policy-driven demand), FLNC (storage, losses), BE, PLUG, FCEL, BLDP, NPWR
(fuel cells and hydrogen: losses and dilution), AMSC (repeated material weakness, long loss record), EAF (graphite electrodes,
losses), VICR (earnings lumpy, few large customers and patent fights). Micro caps and shells (FXHO, RAYA, TRNR, MKDW, SCWO, NTWO,
INIO, EROC, ACCV) not studied.

## 5. Companies in this folder

| Ticker | Status | Buy price | Research |
|---|---|---|---|
| HUBB | **Watch** (deep dive 2026-12-18) | $120 | [research](HUBB/research.md) |
| ETN | **Watch** (deep dive 2026-12-18): great franchise at record margins; normal owner earnings ~$4.9B, EV/OE 31× | **$115** | [ETN/research.md](ETN/research.md) |
| POWL | Watch (deep dive 2026-12-18) | $50.62 | [research](POWL/research.md) |
| VRT, GEV | Later deep dive | | |
| AYI, NVT, ENS, PLPC, FPS, GNRC | Watch, not now | | |
| EMR, WWD, LFUS, FELE | Belong to other industries | | |
| FSLR, NXT, ENPH, SEDG, ARRY, RUN, SHLS, FLNC, BE, PLUG, FCEL, BLDP, NPWR, AMSC, EAF | Too hard | | |

## Sources

- SEC EDGAR companyfacts (all tickers), pulled 2026-12-18; script `industries/electrical_equipment/data/peer_metrics.py`,
  outputs `data/peer_metrics_2026-12-18.csv`, `data/yearly_2026-12-18.csv`.
- GE Vernova 8-K Q3 2026 press release (sec.gov, 2026-10-28); GE Vernova Q4/FY2025 release (gevernova.com).
- Eaton 8-K Q3 2026, Exhibit 99 (sec.gov). Powell Industries 8-K Q4 FY2026, Exhibit 99.1 (sec.gov, 2026-11-16).
- Hubbell 10-K FY2025, Item 1 (segment shares).
- [Reference] Reuters via The Star, "US power use to beat record highs in 2026 and 2027", 2026-07-08 (EIA STEO).
- [Reference] S&P Global Market Intelligence, "US utility capex forecast near $1.3T in 2026–30", Apr 2026.
- [Reference] Wood Mackenzie, "Transformer troubles", 2025-08-13; pv magazine USA, 2026-05-11 (lead times).
- [Reference] TIKR, "GE Vernova sinks, Vertiv down in a week as data center backlash hits AI power", Nov 2026; KuCoin News on
  JPMorgan note, 2026-11-11.
- [Reference] Bloomberg Law on Prysmian/Atkore and CECO/Thermon; Renaissance Capital on Forgent IPO; Modine/Modexus 8-K.

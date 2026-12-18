# Industry: Railroads, trucking, logistics, parcel and airlines (transportation)

Wind: neutral  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-18 (Duet). Plain-English doc: https://claude.ai/artifact/LqFxYaxCsREQdWfpXhEaLT
Valuation type: Operating (EV / owner earnings). **Most of this industry is cyclical**: value trucking, LTL, forwarders and
shipping on earnings normalised over a whole freight cycle, never on a boom year (2021–22) or the 2023–25 freight recession.

> **Verdict in one paragraph.** The wind is **neutral, confirmed**. US freight volume grows about as fast as the economy, and
> nothing structural lifts it the way data centres lift utilities. Inside the industry the economics split sharply. **Railroads
> are the best businesses**: four or five companies own track nobody can rebuild, operating margins of 32–40% every year for
> ten years, never a loss. But they fail our retained-earnings test (5–15 cents per $1 kept), because most of what they keep
> goes back into track, cars and locomotives just to stand still, and earnings grow ~5–9% a year. **Less-than-truckload (LTL)
> carriers** come next: terminal networks take decades to build, and Old Dominion earns 25–27% margins through the cycle. **Asset-light
> forwarders and brokers** (Expeditors, C.H. Robinson) earn high ROE on little capital but have thin, swinging margins. **Truckload,
> airlines and most shipping** are commodity businesses that lose money in bad years. The freight recession that began in 2022
> turned in Q3 2026 on the supply side (carriers leaving, tender rejections 14.5% vs 5.3% a year earlier) [Reference]. Prices
> already reflect much of the recovery for LTL and are at 22–30× earnings for the railroads, so **nothing in the deep-dive list
> looks close to a buy price**. **Deep dives, big first: Union Pacific, Canadian National, Canadian Pacific Kansas City, CSX,
> Old Dominion, Expeditors, J.B. Hunt. Small/mid: Saia, GATX, Matson.**

> Labels: **[Fact]** company filings or financial data · **[Inference]** our own reasoning · **[Reference]** news or third
> party, not verified in filings. **Data note:** SEC EDGAR (data.sec.gov) could not be reached from the Duet workspace on
> 2026-12-18, so the peer table uses **Webull annual statements** (income statement + indicators, FY2016–FY2025; FedEx to
> FY2026, Hub Group only to FY2024) pulled 2026-12-18, prices Webull intraday 2026-12-18 (~10:45 ET). Files: `data/webull_A|B|C_2026-12-18.csv`,
> `data/prices_webull_2026-12-18.csv`, `data/metrics.py`, `data/peer_metrics_2026-12-18.csv`. Each deep dive must check its
> company's key lines against the 10-K (rule: the 10-K wins). **CP and CNI report in Canadian dollars**: ratios are fine, but
> compare their prices with USD earnings (TTM P/E column), not the FY P/E.

## 1. Industry economics

### The businesses in this folder

| Group | Companies | What they sell | Moat? |
|---|---|---|---|
| Class I railroads | UNP, NSC (being bought by UNP), CSX, CNI, CP (CPKC) | Hauling bulk (coal, grain, chemicals), cars and containers long distances | **Yes.** Duopolies in the East (CSX, NSC) and West (UNP, BNSF of Berkshire); track cannot be duplicated |
| Less-than-truckload (LTL) | ODFL, SAIA, XPO, ARCB, TFII (TForce), FDXF (FedEx Freight, spun off June 2026) | Many small shipments pooled through terminal networks | **Some.** Terminals near cities are hard to get; service quality wins price |
| Truckload | KNX, WERN, SNDR, MRTN, HTLD, PAMT, CVLG | Full trailers point to point | **No.** Anyone with a truck and a licence can enter; rates follow spot markets |
| Intermodal | JBHT, HUBG | Containers on trains for the long haul, trucks at the ends | **Some** for JBHT (its container fleet and BNSF partnership) |
| Brokers and forwarders (asset-light) | CHRW, EXPD, LSTR, RXO, GXO (contract warehousing) | Arranging freight on other people's trucks, ships and planes | **Weak to some.** Scale and customer relationships; few assets |
| Parcel | UPS, FDX | Small packages door to door | **Some.** Dense national networks, but Amazon built its own |
| Lessors and water | GATX (railcars), MATX (Jones Act ocean to Hawaii/Alaska/Guam, plus China–US expedited), KEX (inland tank barges) | Leasing and protected shipping lanes | **Some.** Jones Act shuts out foreign ships; railcar leases are long |
| Airlines | DAL, UAL, AAL, LUV, ALK, JBLU and others | Seats | **No.** Brief look only: lost money heavily in 2020–21 |

[Inference from 10-K business descriptions and `_companies.md`.]

### How the money is made

1. **Railroads: toll roads with heavy upkeep.** A railroad's costs are mostly fixed (track, crews, fuel), so a few extra
   carloads go straight to profit. Since ~2017 all Class I railroads adopted "precision scheduled railroading": fewer, longer
   trains, fewer workers and locomotives. Margins rose (UNP operating margin 36%→40%) [Fact: Webull], but volumes stayed flat
   because service got worse and freight moved to trucks [Inference]. Profit grows from **price rises above inflation plus
   buybacks**, not from volume. Revenue grew only ~4–6% a year for the four US/Canadian railroads with stable footprints over 5 years [Fact].
2. **Why railroads fail the retained-earnings test.** UNP kept about $40 per share over FY2017–FY2025 and EPS rose ~$5 (13 cents
   per $1 kept); CSX 8c, CNI 8c [Fact: computed from Webull]. Railroads spend 15–20% of revenue on capex every year, most of it
   to replace rail, ties and locomotives [Inference: typical capex ratio; check in 10-K]. So the high ROE (UNP 43%) is partly
   a result of debt-funded buybacks shrinking equity, not of high returns on new money. [Inference] They are great at
   **keeping** their franchise, not at **growing** it. Our 20-cent rule flags this: their owner earnings should be valued
   as a slow-growing annuity.
3. **LTL: the network is the moat.** An LTL carrier needs hundreds of terminals near customers; zoning makes new ones near
   cities very hard. When Yellow went bankrupt in 2023, its terminals were auctioned and Saia and XPO were among the biggest buyers [Reference].
   ODFL's margin has not fallen below 16% in ten years and was 25–31% from 2021 to 2025 [Fact]. Pricing has risen every year
   even in the freight recession [Reference: CCJ, Q3 2026]. The catch: tonnage fell two years in a row to mid-2026 [Reference].
4. **Truckload and brokers: commodity cycles.** Spot rates rose ~50% in Q3 2026 as carriers left the market (Knight-Swift, Schneider,
   Covenant, TFI shrank fleets 4–12%) [Reference: FreightWaves SONAR via Yahoo Finance, Nov 2026]. When rates rise, asset-heavy
   truckers gain and brokers get squeezed (they pay more for trucks than their contracts allow). Knight-Swift earned ROE of 1%
   in 2025 [Fact]. These businesses cannot be predicted 5–10 years out [Inference] → mostly too hard.
5. **Parcel: Amazon left.** UPS finished cutting Amazon volume in Q2 2026; US daily volume −3.3% in Q3 2026 but revenue per
   package +6.1% [Reference: The Conveyor, Q3 2026]. UPS pays out ~100% of earnings as dividends (FY2025 EPS $6.56, dividend
   $6.56) [Fact: Webull] while it shrinks — a payout that cannot rise without growth [Inference]. FedEx spun off FedEx Freight
   (FDXF) in June 2026 [Fact: FDXF listed]; its FY2026 numbers still include Freight.

### Regulation and events that matter

- **UNP–NSC merger.** Union Pacific agreed to buy Norfolk Southern (shareholders approved Nov 2025). The Surface Transportation
  Board's schedule pushes a final decision into **Q2 2027**; 54 parties asked for conditions; nine state attorneys general asked
  for a thorough review; on 2026-12-11 the board ordered both railroads to re-check support letters after two people said
  letters in their names were not theirs [Reference: WOWT/1011now 2026-12-11; FreightWaves]. [Inference] This is the biggest
  single uncertainty for UNP: big debt, integration risk (past rail mergers caused service meltdowns, e.g. UP–SP 1997), and
  conditions the board may impose. **NSC is not a deep dive** (its price follows the deal terms).
- **CSX** changed CEO in 2025 under activist pressure [Reference]; Q2 2026 called "solid progress" [Reference: Railway Age].
- **CPKC** (CP) owns the only railroad joining Canada, the US and Mexico since buying Kansas City Southern in 2023, which issued
  shares (+35% share count over 5 years) and loaded goodwill (ROE fell to 9%) [Fact: Webull]. Trade policy with Mexico and
  Canada (USMCA review 2026) is its key risk [Inference].
- **Truck capacity:** stricter enforcement on drivers and the 2027 EPA engine rule keep new truck supply slow [Reference].

### Tailwind or headwind for the next 10 years

**Neutral, confirmed.** [Inference] Freight volume tracks industrial production and consumer goods; reshoring and the
Mexico trade lane help railroads and cross-border LTL a little; trucks gain share from rail when rail service is poor;
autonomous trucks are a long-run threat to rail's cost edge and to truckload labor, timing unknown. Airlines stay a headwind
business for owners (capital-heavy, unionised, price wars).

## 2. Key metrics to compare companies in this industry

- **Operating ratio** (operating costs ÷ revenue; lower is better). Railroads 60–64%, ODFL ~73–75%, Saia ~85–89%, truckload 90–100%+.
- Revenue per carload / per hundredweight (LTL yield), tonnage per day
- Capex ÷ revenue and whether capex is replacement or growth
- Return on invested capital through a cycle; worst-year margin
- For brokers: gross margin per load (net revenue), headcount productivity

## 3. Peer table

Webull annual data, pulled 2026-12-18; prices 2026-12-18 intraday. ROE = diluted EPS ÷ book value per share at the start
of the year. "Cents earned per $1 kept" = (EPS last − EPS first) ÷ sum of (EPS − dividend) over the window. Includes one-off
2017 tax-reform gains in EPS (big for rails, KNX, GATX, MATX) — the 9-year window starts at FY2016 to avoid them.
Airlines' 5-year figures start from the 2020 pandemic loss, so their retained test is not meaningful. UPS book value was near zero
2015–2020, so its 5-year ROE is not meaningful. HUBG has no FY2025 report yet (see red flags).

| Ticker | Group | Market cap $B | Revenue last FY $M | Operating margin: last / 5y / worst of 10y | ROE (start equity): last / 5y avg | Cents earned per $1 kept: 5y / 9y | Revenue growth a year, 5y | Share count change, 5y | P/E last FY / TTM | From 52-week high |
|---|---|---|---|---|---|---|---|---|---|---|
| UNP | Rail | 168.1 | 24,510 | 40% / 40% / 36% | 43% / 46% | 14c / 13c | 5% | -12% | 24 / 22 | -10% |
| CNI | Rail (CAD) | 71.3 | 17,304 | 38% / 40% / 35% | 23% / 24% | 12c / 8c | 5% | -13% | n/m / 21 | -9% |
| CP | Rail (CAD) | 76.8 | 15,078 | 37% / 38% / 35% | 9% / 15% | 6c / 9c | 14% | 35% | n/m / 29 | -9% |
| CSX | Rail | 88.3 | 14,092 | 32% / 38% / 30% | 23% / 29% | 5c / 8c | 6% | -19% | 31 / 25 | -10% |
| NSC | Rail | 71.7 | 12,180 | 36% / 34% / 23% | 20% / 20% | 15c / 11c | 4% | -12% | 25 / 27 | -10% |
| ODFL | LTL | 34.9 | 5,496 | 25% / 27% / 16% | 24% / 31% | 9c / 7c | 6% | -11% | 35 / 30 | -33% |
| SAIA | LTL | 8.4 | 3,234 | 11% / 15% / 6% | 11% / 21% | 7c / 10c | 12% | 1% | 33 / 30 | -36% |
| XPO | LTL | 22.0 | 8,157 | 8% / 6% / 2% | 19% / 27% | 11c / 8c | 6% | 29% | 71 / 44 | -19% |
| ARCB | LTL | 2.7 | 4,010 | 2% / 6% / 1% | 5% / 18% | -0c / 4c | 6% | -13% | 47 / 96 | -30% |
| TFII | LTL + truckload | 7.5 | 7,885 | 7% / 10% / 4% | 12% / 25% | 3c / -4c | 16% | -8% | 25 / 21 | -44% |
| JBHT | Intermodal | 20.7 | 11,999 | 7% / 8% / 7% | 15% / 22% | 5c / 5c | 4% | -8% | 36 / 31 | -26% |
| HUBG | Intermodal | 1.3 | 3,946 | 4% / 6% / 2% | 7% / 13% | 1c /  | 1% | -9% | 12 / 12 | -61% |
| KNX | Truckload | 9.6 | 7,470 | 3% / 8% / 3% | 1% / 6% | -22c / -4c | 10% | -5% | 146 / 63 | -28% |
| WERN | Truckload | 1.6 | 2,974 | 0% / 6% / 0% | -1% / 10% | -39c / -9c | 5% | -13% |  /  | -44% |
| LSTR | Broker | 5.0 | 4,757 | 3% / 6% / 3% | 12% / 34% | -5c / 0c | 3% | -10% | 45 / 31 | -35% |
| CHRW | Broker | 17.0 | 16,233 | 5% / 4% / 3% | 33% / 36% | 8c / 6c | 0% | -11% | 30 / 26 | -30% |
| EXPD | Forwarder | 26.0 | 11,069 | 10% / 10% / 10% | 37% / 38% | 7c / 10c | 3% | -20% | 34 / 26 | -4% |
| UPS | Parcel | 94.0 | 88,661 | 9% / 11% / 9% | 33% / n/m | 26c / 12c | 1% | -2% | 17 / 21 | -9% |
| FDX | Parcel | 70.9 | 94,720 | 6% / 6% / 3% | 16% / 16% | -2c / 8c | 2% | -11% | 16 / 19 | -27% |
| GATX | Railcar leasing | 6.2 | 1,740 | 30% / 28% / 23% | 13% / 11% | 22c / 7c | 8% | 1% | 19 / 16 | -13% |
| MATX | Ocean (Jones Act) | 5.8 | 3,344 | 15% / 22% / 6% | 17% / 43% | 12c / 13c | 7% | -26% | 14 / 11 | -19% |
| KEX | Barges | 6.5 | 3,364 | 15% / 8% / -19% | 11% / 5% | 84c / 21c | 9% | -6% | 20 / 18 | -20% |
| DAL | Airline | 53.4 | 63,364 | 9% / 8% / -73% | 32% / 37% | 128c / 14c | 30% | 3% | 11 / 16 | -15% |
| UAL | Airline | 34.4 | 59,070 | 8% / 6% / -41% | 26% / 16% | 150c / 14c | 31% | 18% | 10 / 10 | -24% |


## 4. Verdict: who is the best business here and why

**Ranking of business quality** [Inference from the table and section 1]:

1. **Union Pacific**: best railroad margins (40% operating, 36% even in its worst year), ROE 43%. Fails the 20-cent test (13–14c).
   Pending NSC merger is the main risk.
2. **Canadian National**: 38–40% margins, ROE 23–24%, coast-to-coast Canada plus a line to the Gulf; cheapest railroad on TTM
   earnings (~21×). Fails the 20-cent test (8–12c).
3. **Canadian Pacific Kansas City**: the only three-country network; margins 37–38%; ROE now low (9%) because of the KCS deal;
   growth higher (revenue +14% a year over 5 years, mostly the acquisition).
4. **CSX**: eastern duopoly with NSC; margins slipped from 38% to 32% in 2025 (service and project problems [Reference]).
5. **Old Dominion**: best LTL by far (margin 25%+, ROE 24–31%), but tonnage fell two years and the stock is still ~30× earnings.
6. **Expeditors**: asset-light forwarder, margin never below 10% in 10 years, ROE 37%, no debt [Inference: check 10-K],
   share count −20% in 5 years.
7. **J.B. Hunt**: intermodal leader, steady 7–8% margin; dedicated fleet business weakening in 2026 [Reference].
8. **Saia** (small/mid grower): revenue +12% a year, bought Yellow terminals, margins recovering; ROE fell to 11% after heavy
   capex; stock −36% from its high.
9. **GATX** (small/mid): railcar lessor, 23%+ margins every year, only one passing the retained test on 5 years (22c; 7c on 9 years).
10. **Matson** (small/mid): Jones Act protected lanes plus an expedited China–US service that swings with ocean rates; ROE
    43% avg over 5 years but boosted by 2021–22; share count −26% in 5 years.

**Close to a buy price?** None. On simple math (earnings yield + growth), the railroads offer ~8–12% a year at today's prices,
well short of 20% [Inference]. Cheapest on earnings: GATX (~16× TTM), Matson (~11× TTM but on boom-level China rates), CNI (~21× TTM).

**Watch, not now:** NSC (being bought), C.H. Robinson (ROE 33–36% but margin 3–5% and revenue flat 5 years), UPS (payout ~100%,
volume shrinking), FedEx and FedEx Freight (wait for clean post-spin years), XPO (ROE good, but 44–71× earnings and 29% more
shares in 5 years), Landstar (asset-light, ROE 34% avg, earnings down 4 years), Kirby (barges, recovering from 2020–21
impairments), TFI International (stock −44%, ROE fell to 12%, US LTL turnaround).

**Too hard:** Hub Group (accounting error, restated reports for 2023–2024, Nasdaq delisting notice, no FY2025 annual report yet
[Reference: FreightWaves, Yahoo Finance 2026]); airlines (DAL, UAL, AAL, LUV, ALK, JBLU, ULCC, ALGT: operating margin fell to
−73% and −41% in 2020, unpredictable); truckload carriers (KNX, WERN, SNDR, MRTN, HTLD, PAMT, CVLG: ROE near zero in 2025,
commodity pricing); ArcBest (margin 2%, retained test ~0c); car rental (CAR, HTZ: losses); dry-bulk and tanker shipping
(commodity rates, mostly foreign filers).

## 5. Companies in this folder

| Ticker | Status | Buy price | Research |
|---|---|---|---|
| GCT | Hold (Murphy owns shares; GigaCloud, mostly a logistics business) | $51 | `GCT/research.md` |

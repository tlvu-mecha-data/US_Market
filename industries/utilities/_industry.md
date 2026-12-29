# Industry: Utilities (electric, gas, water)

> **Rule change 2026-12-29:** the owner dropped the old 20%-a-year return test. Buy price is now fair value less the margin of safety, so buy prices here that rest on the old test are history. Current ones: `portfolio/watchlist.md`. <!-- buy-price-rule-2026-12-29 -->

Wind: tailwind  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-18
Valuation type: Operating (EV / owner earnings), with a P/B-versus-earned-ROE cross-check like banks (see section 2).
For a regulated utility, owner earnings ≈ net income (upkeep spending is close to depreciation); growth spending is new
capital raised from lenders and shareholders, so dilution must be counted.

> **Verdict in one paragraph.** The tailwind is real: after 15 flat years, US power use is growing again (EIA expects
> +3.1% in 2027, led by data centres), utilities plan a record $1.4 trillion of spending through 2030, and the biggest grid
> (PJM) has paid the maximum allowed capacity price three auctions in a row. **But a regulated utility is a toll road with a
> government-set toll.** Regulators let it earn about **9.8% on its equity** (2026 average), so every new dollar invested earns
> roughly 10 cents. Across 47 regulated utilities the median **return on new equity over 10 years was 9%**, and **none passed
> our 20-cent retained earnings test for utility reasons** (the three that passed did it with a plastic-pipe factory, a
> Caribbean water business and land sales). At today's prices (median P/E 20×, dividend yield 3.3%) a utility offers about
> 3% dividend plus 5–7% growth, i.e. roughly **9–11% a year, half of Murphy's 20% target**. So utilities are a
> **"wait for a panic" industry**: great businesses to know well, buy only when fear (a wildfire, a bad rate case, a market
> crash) knocks 40–50% off. **Deep dives suggested: NextEra (NEE, best record, merging with Dominion) and WEC Energy (the
> steadiest), then the mid-caps Atmos Energy (ATO) and American States Water (AWR).** Constellation (CEG) is worth one study
> later as a cyclical low-cost nuclear producer. Wildfire-exposed (PCG, EIX, HE), scandal-hit (FE) and merchant power
> companies with heavy debt (VST, NRG, TLN) go to the too hard pile.

> Labels: **[Fact]** company filings or SEC data · **[Inference]** our own reasoning · **[Reference]** news or third party, not
> verified in filings.

## 1. Industry economics

### How a utility makes money

| Type | Companies | How it earns | What protects it |
|---|---|---|---|
| Regulated electric | NEE (Florida Power & Light), SO, DUK, AEP, XEL, WEC, CMS, ETR, AEE, mid-caps | A state commission sets prices so the utility can recover its costs plus an **allowed return on equity** on its **rate base** (the plant and wires it has built, less depreciation) | A legal monopoly in its territory. Nobody else may string wires to your house. |
| Wires only (transmission and distribution) | EXC, ED, PEG, ES, CNP, PPL, FE | Same formula, but they buy power for customers at cost and only earn on the network | Same monopoly, less fuel risk, but the bill still carries the power price, so voters blame them |
| Regulated gas | ATO, NI, OGS, SR, NJR, SWX, CPK, NWN, UTL | Same formula on pipes and meters | Monopoly, but competes with electricity for heating; some states (NY, CA, MA) push to stop new gas hook-ups |
| Water | AWK, WTRG, AWR, CWT, HTO, MSEX, YORW, ARTNA | Same formula; growth by fixing old pipes and **buying small town water systems** | Monopoly; water has no substitute, but bills are small and politically sensitive |
| Power producers (unregulated) | CEG, VST, NRG, TLN | Sell electricity and **capacity** (a promise to be available) at market prices, plus long contracts with data centres | Only being a low-cost producer (nuclear, efficient gas). Profits swing with power prices. |
| Renewables and yieldcos | CWEN, ORA, XIFR, BEP | Long contracts for wind, solar, geothermal | Contracts, but high debt and a cost of capital close to their returns |

[Inference from the companies' 10-K business sections.]

**The formula in one line:** earnings ≈ allowed ROE × equity share of rate base × rate base. A utility grows earnings by
growing its rate base (building), not by selling more power. More demand helps because it justifies building and spreads
fixed costs over more kilowatt-hours, which keeps bills down and regulators calm. [Inference]

### Supply, demand and cycles

- **Demand is growing for the first time in a generation.** EIA expects total US electricity use of ~4,250 billion kWh in
  2026 (+1.3%) and +3.1% in 2027; commercial use, which includes data centres, +5.3% in 2027 and likely above residential
  use for the first time on record; residential use flat (+0.5% a year) [Reference: EIA STEO May 2026 via Utility Dive].
  EIA's earlier outlook put load growth at 1.9% (2026) and 2.5% (2027) and said data centres drive the growth
  [Reference: EIA Today in Energy, March 2026].
- **Supply is short in the biggest market.** PJM (13 states from Illinois to Virginia) cleared its 2028/29 capacity auction
  at the price cap of $325/MW-day for the third time running and still came up ~6,800 MW short of its reliability target;
  without the cap the price would have been ~$555. Constellation, Vistra and Talen together cleared ~29% of the capacity
  (~$2.24B, $1.30B and $1.21B of capacity revenue) [Reference: Power Magazine, July 2026]. This is the money behind the
  power producers' profits, and it is capped by a FERC-approved collar only through 2029/30.
- **Regulated utilities are not cyclical** in earnings (ROE rarely moves more than 2 points a year for the clean names, see
  "Worst ROE"), but their **share prices move with interest rates**, because investors compare the dividend with bond yields.
  The bad years are rate shocks (2022) and disasters (wildfires, storms). [Inference]

### What decides cost and competitive advantage

There is no competition inside a territory, so the "moat" question becomes: **how good is the deal with the regulator?**
[Inference]

1. **Regulatory climate.** States differ: Florida, Wisconsin, Michigan, Texas (for gas and wires), Georgia and Indiana have
   given forward-looking test years, formula rates or quick recovery of spending; New York, California (outside wildfire
   fund rules), Connecticut, Arizona and Maine have been harder. The gap shows up as **earned ROE minus allowed ROE**
   ("regulatory lag"). WEC, CMS and NEE earn at or above their allowed returns year after year (10-year ROE 12–15%, worst year
   ≥ 8%) [Fact: SEC data]; ES, PPL and AVA have not.
2. **Cost of capital.** A utility raises new debt and shares every year (median net debt 5.3× EBITDA, capex 2.4× depreciation,
   shares +1.5% a year) [Fact: SEC data, table below]. A higher credit rating and P/E make that growth cheaper.
3. **Hazard exposure.** One wildfire can wipe out years of profit: PG&E went bankrupt in 2019; Hawaiian Electric's 2023 Maui
   fire cut its book value per share by half; Edison faces ~2,000 lawsuits from ~38,000 plaintiffs over the January 2025 Eaton
   fire and has booked $1.8B of gross losses so far [Reference: Utility Dive, 30 Oct 2026].

### Regulation and policy that matter

- **Allowed ROE:** 9.80% electric and 9.82% gas on average in the first nine months of 2026, down slightly from 9.84% and
  9.86% in 2025 [Reference: S&P Global Market Intelligence / RRA, 11 Dec 2026]. That is the ceiling on what a new dollar can
  earn for long.
- **Affordability is now politics.** Utilities asked for a record **$31 billion** of rate increases in 2025, more than double
  2024; residential power prices rose 7% in 2025; Georgia voters removed all incumbent utility commissioners in November 2025
  [Reference: Fortune, 29 Jan 2026, citing PowerLines]. Bills are up ~40% since 2021 [Reference: Fortune, 14 Apr 2026].
  Governors have stepped into rate cases and mergers in 2026 [Reference: S&P Global, 6 Oct 2026]. This is the main risk to the
  tailwind: if bills rise too fast, regulators cut allowed returns or make data centres pay more (large-load tariffs).
- **Capital plans:** at least **$1.4 trillion** of investor-owned utility spending planned through 2030, up from $1.1 trillion
  a year earlier; largest: Duke $103B, NextEra $94B, Southern $81B, PG&E ~$74B; nearly half on wires, ~30% on new plants
  [Reference: Fortune, 14 Apr 2026, citing PowerLines].
- **Consolidation:** NextEra agreed in 2026 to merge with Dominion (0.8138 NEE share per D share; Dominion holders 25.5%;
  close in 12–18 months; promises EPS growth above 9% a year and rate base growth ~11% a year through 2032, plus $2.25B of bill
  credits) [Reference: Nasdaq/Zacks, May 2026]. Other deals: Constellation bought Calpine (closed Jan 2026); NRG bought LS
  Power assets ($6.4B cash plus shares, Jan 2026); Blackstone is buying TXNM ($61.25 cash); American Water is buying Essential
  Utilities (0.305 AWK share each); Black Hills and NorthWestern combined (now Bright Horizon Energy, HZN); Portland General is
  buying PacifiCorp's Washington assets ($1.9B) [Reference: Hudson Labs deal list, Dec 2026].
- **Wildfire law:** California's fund (AB 1054) covers part of utility losses; the Legislature did not pass the governor's
  liability-limit proposal in September 2026 and Edison's shares fell 23% [Reference: Utility Dive, 30 Oct 2026].

### Tailwind or headwind for the next 10 years

**Tailwind for demand and investment, confirmed. Neutral for shareholder returns.** [Inference]

- For: data centres, factories returning, electric heating and cars; old grid that must be replaced anyway; a 20% capacity
  shortfall in PJM; every big utility raised its spending plan and growth target in 2025–26.
- Against: the extra profit is capped by the allowed ROE (~9.8%), and growth must be funded by new shares and debt; voters
  are angry about bills, so allowed returns may drift down; wildfires and storms are getting costlier; data-centre forecasts
  may prove too high (utilities have an incentive to over-forecast); gas utilities face a slow electrification headwind.
- What a Buffett reader takes from this: Berkshire Hathaway Energy keeps all its earnings because utilities can absorb huge
  sums at fair returns, not high ones; and the 2023 Berkshire letter warned that PacifiCorp's wildfire losses showed the
  "regulatory compact" can break [Reference: Berkshire Hathaway 2023 shareholder letter]. Good place for big money, rarely a
  20%-a-year stock.

## 2. Key metrics to compare companies in this industry

- **Earned ROE vs allowed ROE** (regulatory lag); we use ROE on start-of-year equity from the holding company accounts
- **Return on new equity** = (net income, last 3 years average − first 3 years average) ÷ (equity, last 3 years average −
  first 3 years average). This counts every new dollar, whether kept from profit or raised by selling shares. **For utilities
  this is the fair version of the 20-cent retained earnings test**, because they pay out ~62% and raise the rest of their
  equity from new shares. The per-share test (ΔEPS ÷ sum of EPS − dividends) flatters them: it ignores the money raised from
  new shares, and because they keep only ~⅓ of earnings, a small EPS change gives a huge ratio.
- **Rate base growth** (proxy: net plant growth; TODO: need each company's rate base from its investor deck for deep dives)
- **Book value per share growth** (what the owner's stake compounds at) and **share count growth** (dilution)
- **Funding need:** capex ÷ depreciation, net debt ÷ EBITDA (rating agencies watch funds from operations ÷ debt; TODO for deep
  dives)
- **Hazard exposure:** wildfire, hurricane, coal ash, nuclear
- **P/B vs earned ROE** (like banks): a utility earning 10% on book is worth about book × (ROE − g) ÷ (required return − g)

## 3. Peer table

USD millions. Source: SEC EDGAR companyfacts and companyconcept (10-K facts), pulled 2026-12-18; prices, market values and
dividend yields from Webull, close 2026-12-17. Script: `data/peer_metrics.py` → `data/peer_metrics_2026-12-18.csv`,
`data/yearly_2026-12-18.csv`; smoothed tests in `data/smoothed_2026-12-18.csv`; tables built by `data/make_tables.py`.
Definitions as in the payments study, plus:

- **ROE** = net income of year t ÷ equity at the end of year t−1. 5y / 10y = averages.
- **Return on new equity 10y** and **Retained, per share 10y** use 3-year averages at both ends (FY2014–16 vs FY2023–25 for
  most). Hurdle: **≥ 20%**. n/m = distorted by a spin-off, sale, big write-off or one-off gain (see notes).
- **EPS growth/yr 10y** also uses 3-year averages at both ends.
- **P/E last FY** = Webull price ÷ last fiscal-year diluted EPS (SEC). "—" = data not in SEC tags (TODO from 10-K).

**Summary across 47 regulated utilities:** median 10-year ROE **9.7%**, median return on new equity **9.2%**, median payout
62%, capex 2.4× depreciation, net debt 5.3× EBITDA, EPS growth 5.6% a year, P/E 20×, dividend yield 3.3% [Fact: SEC data and
Webull, computed by `make_tables.py`]. Only 3 of 47 reach 20% on new equity (OTTR, CWCO, PCYO), each for a non-utility reason.

### Big regulated utilities (market value over ~$12B)

| Ticker | Market value | Last FY | Net income | ROE 5y | ROE 10y | Worst ROE 10y | Return on new equity 10y | Retained, per share 10y | EPS growth/yr 10y | Book value/share growth 10y | Shares/yr 10y | Payout 5y | Capex ÷ depreciation 5y | Net debt ÷ EBITDA | P/E last FY | Div. yield | P/B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NEE | $170.6B | FY2025 | 6,835 | 14% | 15% | 8% | 15% | 21% | 9.8% | 8.1% | 1.4% | 66% | — | 6.2× | 25× | 3.1% | 2.8 |
| SO | $106.8B | FY2025 | 4,341 | 12% | 12% | 3% | 17% | 43% | 5.2% | 3.5% | 1.9% | 79% | 1.9× | 5.3× | 23× | 3.3% | 2.5 |
| DUK | $97.7B | FY2025 | 4,968 | 8% | 7% | 3% | 19% | n/m | 5.2% | 1.3% | 0.9% | 85% | 1.9× | 5.5× | 20× | 3.5% | 1.8 |
| AEP | $67.3B | FY2025 | 3,580 | 11% | 10% | 3% | 14% | 24% | 7.3% | 4.9% | 0.9% | 43% | — | 5.6× | 19× | 3.1% | 2.0 |
| D | $56.8B | FY2025 | 2,998 | 9% | 10% | -1% | 4% | n/m | -1.1% | 5.1% | 3.5% | 95% | — | 7.2× | 19× | 4.1% | 1.9 |
| SRE | $51.5B | FY2025 | 1,837 | 8% | 9% | 2% | 7% | 15% | 5.8% | 7.8% | 1.8% | 65% | 3.4× | — | 29× | 3.3% | 1.6 |
| XEL | $49.8B | FY2025 | 2,018 | 11% | 11% | 10% | 9% | 13% | 5.6% | 6.4% | 1.4% | 61% | 2.6× | 6.0× | 23× | 3.1% | 1.9 |
| ETR | $49.5B | FY2025 | 1,758 | 11% | 9% | -6% | n/m | n/m | n/m | 3.0% | 1.9% | 62% | 2.1× | 5.3× | 26× | 2.6% | 2.5 |
| EXC | $44.8B | FY2025 | 2,768 | 8% | 8% | 4% | n/m | n/m | n/m | 0.8% | 1.5% | 65% | 2.2× | 5.6× | — | 3.9% | 1.5 |
| ED | $42.3B | FY2025 | 2,023 | 9% | 9% | 6% | 10% | 14% | 4.8% | 4.2% | 1.8% | 59% | 2.1× | 4.6× | 20× | 3.1% | 1.6 |
| WEC | $37.6B | FY2025 | 1,558 | 12% | 12% | 11% | 13% | 17% | 6.5% | 7.5% | 3.3% | 70% | 2.3× | 5.9× | 24× | 3.6% | 2.6 |
| PEG | $36.3B | FY2025 | 2,111 | 9% | 10% | -4% | n/m | 26% | 5.4% | 3.2% | -0.1% | 83% | — | — | 17× | 3.7% | 2.1 |
| PCG | $32.5B | FY2025 | 2,593 | 7% | -7% | -61% | 10% | — | 5.8% | 4.7% | 2.0% | 4% | — | — | 12× | 2.0% | 0.9 |
| AEE | $29.6B | FY2025 | 1,456 | 11% | 11% | 7% | 12% | 17% | 7.0% | 5.5% | 1.0% | 57% | 2.6× | 5.5× | 20× | 2.8% | 2.1 |
| DTE | $27.9B | FY2025 | 1,462 | 12% | 12% | 7% | n/m | 11% | 4.4% | 2.1% | 1.4% | 63% | — | 6.2× | 19× | 3.7% | 2.2 |
| ATO | $27.7B | FY2026 | 1,427 | 10% | 11% | 9% | 9% | 16% | 9.3% | 10.3% | 4.7% | 47% | 4.8× | 4.0× | 19× | 2.7% | 1.8 |
| CNP | $26.1B | FY2025 | 1,052 | 12% | 13% | -9% | 13% | n/m | n/m | 4.5% | 3.9% | 44% | 3.1× | 6.3× | 25× | 2.5% | 2.2 |
| ES | $26.0B | FY2025 | 1,692 | 7% | 8% | -3% | -4% | -25% | -4.3% | 3.0% | 1.4% | 99% | 2.5× | 5.2× | 15× | 4.6% | 1.6 |
| FE | $25.8B | FY2025 | 1,020 | 10% | 4% | -50% | n/m | n/m | n/m | -2.8% | 2.9% | 97% | 2.3× | 6.8× | 25× | 4.2% | 2.0 |
| PPL | $24.7B | FY2025 | 1,181 | 3% | 9% | -11% | -16% | n/m | -5.7% | -0.2% | 1.0% | 207% | 2.2× | 5.3× | 21× | 3.5% | 1.6 |
| EIX | $24.4B | FY2025 | 4,459 | 11% | 8% | -3% | n/m | n/m | 4.6% | 1.3% | 1.5% | 68% | 2.1× | 3.9× | 5× | 5.9% | 1.4 |
| CMS | $21.6B | FY2025 | 1,071 | 15% | 15% | 11% | 11% | 14% | 6.5% | 7.8% | 0.8% | — | — | 6.1× | 19× | 3.3% | 2.2 |
| NI | $20.4B | FY2025 | 930 | 10% | 7% | -1% | 10% | n/m | 3.9% | 0.2% | 3.8% | 57% | 2.6× | 5.4× | 22× | 2.8% | 2.1 |
| EVRG | $19.2B | FY2025 | 856 | 9% | 9% | 7% | 10% | 26% | 9.5% | 10.4% | 1.0% | 69% | 2.2× | 5.5× | 22× | 3.5% | 1.8 |
| LNT | $18.0B | FY2025 | 810 | 11% | 11% | 10% | 11% | 15% | 6.1% | 5.7% | 1.4% | 65% | 2.4× | 6.2× | 22× | 3.1% | 2.3 |
| PNW | $12.0B | FY2025 | 617 | 9% | 10% | 8% | 7% | 8% | 2.8% | 3.6% | 0.9% | 69% | 2.3× | 5.2× | 20× | 3.8% | 1.6 |

### Power producers (unregulated, sell power at market prices)

| Ticker | Market value | Last FY | Net income | ROE 5y | ROE 10y | Worst ROE 10y | Return on new equity 10y | Retained, per share 10y | EPS growth/yr 10y | Book value/share growth 10y | Shares/yr 10y | Payout 5y | Capex ÷ depreciation 5y | Net debt ÷ EBITDA | P/E last FY | Div. yield | P/B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CEG | $94.2B | FY2025 | 2,319 | 13% | 13% | -1% | n/m | — | — | — | — | 20% | 0.7× | 1.0× | 36× | 0.6% | 2.9 |
| VST | $46.0B | FY2025 | 944 | 14% | 11% | -15% | n/m | n/m | n/m | -0.1% | -2.6% | 58% | 1.0× | 4.6× | 62× | 0.7% | 7.2 |
| NRG | $22.3B | FY2025 | 864 | 46% | -15% | -360% | n/m | n/m | — | -12.0% | -4.7% | 36% | 0.5× | 3.6× | 26× | 1.8% | 4.2 |
| TLN | $16.9B | FY2025 | -219 | -51% | -51% | -207% | n/m | — | — | -16.1% | -11.4% | — | 0.7× | 32.4× | — | 0.0% | 11.7 |

### Mid and small electric utilities

| Ticker | Market value | Last FY | Net income | ROE 5y | ROE 10y | Worst ROE 10y | Return on new equity 10y | Retained, per share 10y | EPS growth/yr 10y | Book value/share growth 10y | Shares/yr 10y | Payout 5y | Capex ÷ depreciation 5y | Net debt ÷ EBITDA | P/E last FY | Div. yield | P/B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HZN | $10.4B | FY2025 | 292 | 9% | 9% | 5% | 11% | 22% | n/m | 5.1% | 4.6% | 64% | 2.6× | 5.5× | 19× | 3.7% | 1.5 |
| OGE | $10.2B | FY2025 | 471 | 13% | 11% | -4% | 8% | 9% | 3.0% | 3.9% | 0.1% | 61% | 2.1× | 4.2× | 21× | 3.5% | 2.0 |
| IDA | $8.0B | FY2025 | 323 | 10% | 10% | 9% | 8% | 9% | 4.0% | 4.8% | 0.8% | 60% | 3.4× | 5.3× | 23× | 2.6% | 1.9 |
| TXNM | $6.5B | FY2025 | 151 | 8% | 7% | 4% | 7% | 20% | 5.8% | 4.1% | 2.2% | 78% | 2.8× | 6.1× | 40× | 2.9% | 1.8 |
| POR | $5.3B | FY2025 | 306 | 9% | 8% | 6% | 6% | 8% | 2.7% | 4.2% | 2.9% | 69% | 2.2× | 4.1× | 16× | 5.0% | 1.2 |
| AVA | $3.0B | FY2025 | 193 | 7% | 8% | 7% | 3% | -2% | -0.5% | 3.1% | 2.5% | 82% | 1.9× | 0.6× | 15× | 5.5% | 1.1 |
| OTTR | $3.0B | FY2025 | 276 | 22% | 17% | 10% | 22% | 25% | 17.8% | 9.9% | 1.2% | 28% | 2.5× | 1.4× | 11× | 3.2% | 1.6 |
| MGEE | $2.8B | FY2025 | 136 | 11% | 11% | 11% | 9% | 10% | 5.1% | 5.9% | 0.5% | 51% | — | — | 20× | 2.7% | 1.9 |
| HE | $1.4B | FY2025 | 126 | -4% | 3% | -61% | n/m | — | — | -5.5% | 4.8% | — | 1.3× | 3.3× | 11× | 0.0% | 0.8 |

### Gas utilities

| Ticker | Market value | Last FY | Net income | ROE 5y | ROE 10y | Worst ROE 10y | Return on new equity 10y | Retained, per share 10y | EPS growth/yr 10y | Book value/share growth 10y | Shares/yr 10y | Payout 5y | Capex ÷ depreciation 5y | Net debt ÷ EBITDA | P/E last FY | Div. yield | P/B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UGI | $6.9B | FY2026 | 692 | 6% | 13% | -25% | 10% | 6% | 2.2% | 3.9% | 2.1% | 129% | 1.6× | 3.6× | 10× | 4.7% | 1.3 |
| NFG | $6.4B | FY2026 | 665 | -703% | -344% | -3350% | n/m | n/m | n/m | 5.2% | 1.1% | 40% | 2.2× | 2.7× | 10× | 3.3% | 1.6 |
| SWX | $5.9B | FY2025 | 440 | 5% | 7% | -7% | 5% | n/m | 1.0% | 5.0% | 4.3% | 105% | 2.3× | 3.6× | 13× | 3.2% | 1.4 |
| NJR | $5.2B | FY2026 | 368 | 15% | 14% | 7% | 15% | 20% | 7.5% | 6.6% | 1.5% | 53% | — | 5.0× | 14× | 3.9% | 2.0 |
| OGS | $5.2B | FY2025 | 264 | 9% | 9% | 8% | 9% | 14% | 6.7% | 4.8% | 1.2% | 62% | — | — | 19× | 3.3% | 1.5 |
| SR | $4.7B | FY2025 | 272 | 9% | 8% | 3% | 8% | 12% | 4.0% | 2.9% | 4.6% | 63% | 2.8× | 6.3× | 18× | 4.4% | 1.4 |
| MDU | $3.8B | FY2025 | 190 | 10% | 10% | 3% | n/m | n/m | n/m | -1.7% | 0.6% | 44% | 2.7× | 5.3× | 19× | 3.3% | 1.3 |
| CPK | $3.2B | FY2025 | 140 | 11% | 12% | 10% | 7% | 12% | 7.9% | 11.5% | 4.4% | 43% | 3.7× | 4.8× | 22× | 2.3% | 1.9 |
| NWN | $2.0B | FY2025 | 113 | 8% | 7% | -7% | 12% | n/m | n/m | 1.8% | 4.4% | 75% | 2.8× | 5.8× | 17× | 4.2% | 1.3 |
| UTL | $1.0B | FY2025 | 50 | 10% | 10% | 9% | 8% | 13% | 5.0% | 5.7% | 1.8% | 60% | — | — | 18× | 3.5% | 1.6 |
| RGCO | $0.2B | FY2026 | 14 | 3% | 7% | -32% | 12% | n/m | 5.2% | 4.1% | 3.5% | 220% | 2.2× | 5.0× | 18× | 3.8% | 2.1 |

### Water utilities

| Ticker | Market value | Last FY | Net income | ROE 5y | ROE 10y | Worst ROE 10y | Return on new equity 10y | Retained, per share 10y | EPS growth/yr 10y | Book value/share growth 10y | Shares/yr 10y | Payout 5y | Capex ÷ depreciation 5y | Net debt ÷ EBITDA | P/E last FY | Div. yield | P/B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AWK | $30.6B | FY2025 | 1,111 | 13% | 11% | 8% | 11% | 16% | 8.6% | 6.7% | 0.7% | 51% | 3.4× | 5.7× | 27× | 2.3% | 2.6 |
| WTRG | $13.3B | FY2025 | 616 | 10% | 10% | 7% | 8% | 18% | 5.7% | 9.2% | 4.2% | 61% | — | 6.1× | 21× | 3.1% | 1.9 |
| AWR | $3.5B | FY2025 | 130 | 15% | 14% | 11% | 15% | 18% | 8.4% | 6.9% | -0.1% | 57% | 4.5× | 3.1× | 27× | 2.4% | 3.1 |
| CWT | $3.1B | FY2025 | 128 | 9% | 9% | 4% | 8% | 15% | 8.1% | 7.3% | 2.0% | 53% | — | 4.9× | 23× | 2.7% | 1.6 |
| HTO | $2.7B | FY2025 | 103 | 7% | 8% | 3% | 5% | 6% | 2.2% | 8.6% | 5.1% | 58% | — | 6.3× | 19× | 3.1% | 1.2 |
| MSEX | $1.1B | FY2025 | 43 | 10% | 10% | 8% | — | 12% | 6.5% | — | 1.0% | 56% | — | 4.4× | 24× | 2.7% | 2.0 |
| YORW | $0.5B | FY2025 | 20 | 11% | 11% | 9% | 8% | 12% | 5.4% | 6.8% | 1.0% | 56% | 4.3× | 5.6× | 22× | 3.0% | 1.7 |
| CWCO | $0.4B | FY2025 | 18 | 9% | 7% | 1% | 31% | 34% | 16.6% | 3.4% | 0.7% | 36% | 0.9× | -4.9× | 22× | 2.2% | 1.8 |
| ARTNA | $0.3B | FY2025 | 23 | 9% | 10% | 9% | 8% | 12% | 5.1% | 5.1% | 1.3% | 59% | 3.9× | 4.2× | 14× | 4.2% | 1.2 |
| PCYO | $0.2B | FY2026 | 14 | 9% | 8% | -2% | 29% | 31% | n/m | 7.6% | 0.0% | — | 0.2× | 0.1× | 15× | 0.0% | 1.4 |
| GWRS | $0.2B | FY2025 | 3 | 13% | 12% | -13% | -56% | — | -19.1% | 7.1% | 3.6% | 140% | 3.0× | 5.9× | 60× | 4.6% | 2.1 |

### Renewables and yieldcos

| Ticker | Market value | Last FY | Net income | ROE 5y | ROE 10y | Worst ROE 10y | Return on new equity 10y | Retained, per share 10y | EPS growth/yr 10y | Book value/share growth 10y | Shares/yr 10y | Payout 5y | Capex ÷ depreciation 5y | Net debt ÷ EBITDA | P/E last FY | Div. yield | P/B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CWEN | $6.6B | FY2025 | 169 | 5% | 3% | -1% | 3% | — | 2.1% | 4.4% | 2.1% | 57% | 0.4× | 10.0× | — | 6.0% | 3.4 |
| ORA | $5.4B | FY2025 | 124 | 5% | 7% | 3% | 2% | 2% | 1.4% | 8.5% | 2.7% | 28% | 2.3× | 5.7× | 44× | 0.5% | 2.1 |

Notes:
- **NEE:** FY2025 EPS $3.30; Webull's trailing EPS is $5.56, so 2026 includes large non-recurring items (TODO: need the Q3
  2026 10-Q split). TODO: need Florida Power & Light's earned and allowed ROE from the 10-K. Its capex tag is a custom one, so
  capex ÷ depreciation is blank.
- **EXC** spun off Constellation (CEG) in Feb 2022; **DTE** spun off DT Midstream in 2021; **PEG** sold its fossil plants in
  2022; **PPL** sold its UK business (2021) and bought Rhode Island Energy; **D** sold its gas pipelines and gas utilities
  (2020–24); **NI** spun off Columbia Pipeline (2015); **MDU** spun off Knife River (2023) and Everus (2024); **SWX** spun off
  Centuri. These distort 10-year growth and the retained tests, so they are n/m.
- **EIX:** FY2025 EPS $11.55 includes one-off recoveries tied to the 2017–18 wildfires; not a normal year. **PCG:** losses
  2017–2020 (bankruptcy). **ETR, CNP:** large losses in base years (2015–16) make growth rates meaningless.
- **FE:** equity barely grew after big losses in 2016–18 (sold its power plants), so return on new equity is meaningless.
- **OTTR:** most of 2022–25 profit came from its PVC pipe factories (plastics segment net income $29M in Q3 2026 alone vs
  $27M from the electric utility) [Fact: OTTR Q3 2026 release]. The utility part earns like a normal utility.
- **CEG, VST, NRG, TLN:** short history (CEG listed 2022), losses in 2021 (Texas freeze), negative or tiny equity after
  buybacks (NRG, VST, TLN). ROE is not meaningful; judge them on normalised cash earnings in a deep dive.
- **ATO, NJR, NFG, UGI, SR** have September fiscal years (FY2026 = year to Sept 2026).

## 4. Verdict: who is the best business here and why

### The honest answer for our rules

Regulated utilities are good, durable businesses with legal monopolies, but **by design they fail the 20-cent retained earnings
test**: the regulator sets the return near 10%. They also rarely offer 20% a year at normal prices. We still want the best ones
on the watchlist with buy prices, because utility shares do crash in panics (2008–09, March 2020, PCG 2019, EIX January 2025
and September 2026), and a top utility bought at 40–50% below fair value can return 20% a year for a few years plus a growing
dividend. [Inference]

### Best businesses (deep dive next, each in its own thread) — the big names first

1. **NextEra Energy (NEE)** — the best long record among the giants: 10-year ROE 15% (worst year 8%), return on new equity
   15%, EPS growth ~10% a year (3-year averages), book value per share +8% a year [Fact: SEC data]. Owns Florida Power & Light
   (largest US utility by customers, a constructive regulator) and the largest renewables developer. 2026 news: merging with
   Dominion (Virginia, the world's biggest data-centre market), promising >9% EPS growth through 2032 [Reference]. Questions
   for the deep dive: how much of the growth is the riskier renewables arm; what the Dominion deal costs NEE owners (new shares
   for a utility earning ~9%); Florida hurricanes. P/E 25× FY2025 EPS (15× trailing, which includes one-offs).
2. **WEC Energy (WEC)** — the steadiest utility in the table: ROE never below 10.8% in ten years, ~12% average, EPS
   $2.59 → $4.81 (2014–2025) with almost no down years, book value per share +7.5% a year [Fact: SEC data]. Wisconsin is a
   constructive regulator, and Microsoft's data centre campus is in its territory [Reference]. Questions: share count +3.3% a
   year (the 2015 Integrys purchase paid in shares; new equity issues since 2025); Illinois commission staff concerns about
   its capital structure [Reference: S&P Global, May 2026]; holdco debt. P/E 24× FY2025, yield 3.6%.
   - **Close alternatives:** CMS Energy (ROE 15%, steady 6–7% EPS growth, Michigan; higher holdco leverage) and Southern
     (largest Southeast data-centre load, but the Vogtle nuclear overruns are the cautionary tale). Study one of them later
     for comparison if NEE and WEC deep dives go well.

### Mid-size and smaller growers (Murphy's preferred hunting ground) — after the big two

3. **Atmos Energy (ATO, $28B)** — the purest growth story among regulated gas utilities: EPS +9.3% a year (3-year averages),
   FY2026 EPS $8.49, FY2027 guidance $9.05–9.25, dividend +9% for FY2027, capex ~$4.5B in FY2027 [Reference: ATO FY2026
   release, Nov 2026]; book value per share +10% a year, among the lowest debt of the big names (4.0× EBITDA) [Fact: SEC data]. Texas
   regulators recover pipe-replacement spending quickly. Weak points: return on new equity only 9% and shares +4.7% a year
   (it funds growth with new shares); long-run risk that homes switch from gas to electric heat.
4. **American States Water (AWR, $3.5B)** — water and electric utility in California plus a growing business running water
   and sewer systems on US military bases under 50-year contracts. Best returns among water utilities (10-year ROE 14%, return
   on new equity 15%, no share dilution), net debt only 3.1× EBITDA [Fact: SEC data]. Questions: California regulation, the
   military contract growth, P/E 27× (dear).
   - Also interesting: **American Water (AWK)**, the largest water utility (EPS +8.6% a year), after its Essential Utilities
     merger closes; **New Jersey Resources (NJR)** (ROE 14%, P/E 14×, but includes an energy trading arm); **IDACORP (IDA)**
     (fast load growth in Idaho from chip plants and data centres [Reference], but ROE only ~10%).

### Special case: power producers

- **Constellation Energy (CEG)** — the largest US nuclear fleet, now plus Calpine's gas plants. Nuclear is the low-cost,
  carbon-free, always-on supply that data centres want (20-year contracts with Microsoft and Meta [Reference]). Under rule 8 a
  low-cost cyclical can be fine if valued on **normalised** earnings, and its debt is low (1.0× EBITDA) [Fact: SEC data]. But
  today's profits rest on capped PJM capacity prices and on contract prices nobody can check for 2031. P/E 36× FY2025 EPS.
  Worth a deep dive later, after the four above.

### Rejected (poor returns, no red flag)

ES (return on new equity negative over 10 years; offshore wind write-downs [Reference]), PPL (EPS lower than 2014), AVA
(return on new equity 3%), SWX and UGI (non-utility businesses dragged results), ORA and CWEN (returns 2–5% on equity), POR and
PNW (ROE 8–10%, EPS growth ~3% a year). [Fact: SEC data; reasons are Inference]

### Not investable now (being bought)

TXNM (Blackstone, $61.25 cash), WTRG (by American Water, in shares), D (merging into NEE: study it as part of NEE).
[Reference: deal list above]

### Too hard pile (reasons in `portfolio/too_hard.md`)

| Ticker | Reason group | Short reason |
|---|---|---|
| PCG | management / unpredictable cash flow | Two bankruptcies (2001, 2019); pleaded guilty to 84 counts of involuntary manslaughter for the 2018 Camp Fire [Reference]; 10-year ROE −7%; wildfire liability not capped. |
| EIX | unpredictable cash flow | Eaton fire (Jan 2025): ~2,000 lawsuits, 38,000 plaintiffs, $1.8B gross losses booked so far; California did not pass a liability cap in 2026 and shares fell 23% [Reference: Utility Dive, Oct 2026]. Cheap (P/E ~7×) for a reason we can't size. |
| HE | unpredictable cash flow | 2023 Maui wildfire; dividend suspended; book value per share −5.5% a year for 10 years; 10-year ROE 3% [Fact: SEC data]. |
| FE | management | Ohio HB6 bribery scandal: deferred prosecution agreement and $230M federal fine (2021) [Reference: DOJ]; former CEO and SVP re-indicted on state charges in June 2026 after a mistrial [Reference: Ohio AG]. Rule 7. |
| OTTR | regulation / policy | Its high returns come from PVC pipe, not the utility; it agreed in May 2026 to pay $73.5M to settle two of three class actions alleging PVC pipe price-fixing, with the end-user class still pending [Reference: Bloomberg Law; OTTR 8-K]; plastics profit falling (−33% in Q3 2026). Look again when the case ends and plastics profit normalises. |
| VST, NRG | leverage / unpredictable cash flow | Merchant power: losses in 2021 (Texas freeze; VST lost $1.3B in both 2021 and 2022) [Fact: SEC data]; debt-funded buybacks left equity tiny (P/B 7× and 4×); profits depend on capped capacity prices. |
| TLN | leverage | Emerged from bankruptcy in 2023; FY2025 loss $219M; net debt ~32× EBITDA after acquisitions; P/B 12× [Fact: SEC data / Webull]. |
| CWEN, XIFR | leverage | Yieldcos: net debt ~10× EBITDA (CWEN), ROE 3%; XIFR (ex-NextEra Energy Partners) cut its distribution [Reference]. |
| OKLO, NNE, ONEN, HDRN, FISN, NFE, CDZI, GWRS, PCYO, small renewables | unpredictable cash flow | Pre-revenue nuclear start-ups, loss-making LNG/water developers, or companies too small and lumpy (PCYO's profit is land sales) to forecast. |

### What the industry teaches (for later industries)

- A tailwind does not help shareholders when a regulator caps the return. Ask "who keeps the extra profit?" In payments it was
  the networks; in power it is mostly customers (through regulated prices) and, for now, the unregulated nuclear and gas
  owners in PJM and Texas.
- When a company raises new shares every year, test **return on all new equity**, not only on retained earnings.
- Brazil (from CIG): a hydro licence renewed on "quota" terms keeps the plant but loses the free-market price. Network spending sits in
  "contract assets", not in plant, and earns only after the next five-year price review. Take the real's fall and payout tax off first.

## 5. Companies in this folder

| Ticker | Status | Buy price | Research |
|---|---|---|---|
| NEE | Deep dive suggested (1st) | — | this file |
| WEC | Watch (2026-12-18) | $48 | [WEC/research.md](WEC/research.md) |
| ATO | Watch (deep dive 2026-12-18; fuller 10-K review same day) | $61 | [ATO/research.md](ATO/research.md) |
| AWR | Watch (deep dive 2026-12-18) | $32.92 | [AWR/research.md](AWR/research.md) |
| CEG | Watch (deep dive 2026-12-18) | $62.86 | [CEG/research.md](CEG/research.md) |
| NJR | Watch (deep dive 2026-12-18) | $27.10 | [NJR/research.md](NJR/research.md) |
| IDA | Watch (deep dive 2026-12-18) | $50.25 | [IDA/research.md](IDA/research.md) |
| CIG | Watch, wait, close to Too hard (full deep dive 2026-12-25; Brazil, state-controlled) | $0.86 | [CIG/research.md](CIG/research.md) |
| CMS, SO, AWK | Watch, not now (compare after the deep dives) | — | this file |
| D, TXNM, WTRG | Being acquired | — | this file |
| ES, PPL, AVA, SWX, UGI, ORA, CWEN, POR, PNW | Rejected for now (poor returns) | — | this file |
| PCG, EIX, HE, FE, OTTR, VST, NRG, TLN, CWEN, XIFR, small names | Too hard | — | `portfolio/too_hard.md` |

## Sources

- SEC EDGAR companyfacts and companyconcept APIs (data.sec.gov), 10-K facts for 62 companies, pulled 2026-12-18.
- Webull: prices, market values, dividend yields, trailing EPS, close 2026-12-17.
- [EIA Today in Energy: load growth forecast (March 2026)](https://www.eia.gov/TODAYINENERGY/detail.php?id=67344)
- [Utility Dive: commercial electricity use to pass residential, EIA STEO (May 2026)](https://www.utilitydive.com/news/data-centers-electricity-residential-rates-eia/820342/)
- [Power Magazine: PJM 2028/29 capacity auction](https://www.powermag.com/pjms-2028-2029-capacity-auction-falls-short-of-reliability-standard-for-second-straight-year/)
- [S&P Global: modest decline in authorized ROEs (11 Dec 2026)](https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/12/modest-decline-in-authorized-roes-for-us-electric-gas-utilities)
- [S&P Global: utilities feeling election season heat (6 Oct 2026)](https://www.spglobal.com/market-intelligence/en/news-insights/articles/2026/10/utilities-feeling-election-season-heat-as-data-center-opposition-mounts-106022959)
- [Fortune: record $31B utility rate hike requests (29 Jan 2026)](https://fortune.com/2026/01/29/record-utility-rate-hike-requests-31-billion-public-outcries/)
- [Fortune: US utility spending jumps to $1.4 trillion (14 Apr 2026)](https://fortune.com/2026/04/14/us-utility-spending-jumps-to-1-4-trillion-amid-ai-construction-boom/)
- [Nasdaq: Dominion to merge with NextEra (May 2026)](https://www.nasdaq.com/articles/dominion-energy-merge-nextera-form-utility-behemoth)
- [Hudson Labs: utilities M&A 2026](https://hudson-labs.com/research/utilities-ma-2026-sector-deals-and-key-transactions)
- [Utility Dive: Edison wildfire reform and Q3 2026 (30 Oct 2026)](https://www.utilitydive.com/news/wildfire-reform-sce-edison-international-earnings/873322/)
- [Atmos Energy FY2026 results (Nov 2026)](https://finviz.com/news/416123/atmos-energy-corporation-reports-earnings-for-fiscal-2026-initiates-fiscal-2027-guidance)
- [Otter Tail Q3 2026 results](https://finviz.com/news/413748/otter-tail-corporation-announces-third-quarter-results-and-affirms-the-midpoint-of-annual-earnings-guidance)
- [Bloomberg Law: Otter Tail $73.5M antitrust settlements (May 2026)](https://news.bloomberglaw.com/antitrust/otter-tail-agrees-to-pay-73-5-million-in-antitrust-settlements)
- [DOJ: FirstEnergy deferred prosecution agreement](https://www.justice.gov/usao-sdoh/pr/firstenergy-charged-federally-agrees-terms-deferred-prosecution-settlement)
- [Ohio AG: former FirstEnergy executives re-indicted (June 2026)](https://ohioattorneygeneral.gov/Media/News-Releases/June-2026/Former-FirstEnergy-Executives-Reindicted-on-Public)

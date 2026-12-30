# Industry study: industrial and specialty distribution (part of `business_services`)

> **Rule change 2026-12-29:** the owner dropped the old 20%-a-year return test. Buy price is now fair value less the margin of safety, so buy prices here that rest on the old test are history. Current ones: `portfolio/watchlist.md`. <!-- buy-price-rule-2026-12-29 -->

Wind: neutral (tailwind pockets: water infrastructure, data-centre electrical, reshoring; headwind pockets: housing, pools)
Updated: 2026-12-18 (Duet)
Valuation type: Operating (EV / owner earnings)
Scope: companies that buy from makers and sell to contractors and factories from a branch network: MRO and industrial
supplies (GWW, FAST, MSM, AIT, DSGR, GIC, DXPE), plumbing, HVAC, water and landscape (FERG, WSO, CNM, SITE, POOL),
electrical and datacom (WCC), chemicals (HWKN), auto and industrial parts (GPC), metals service centres (RS). Food,
tech and healthcare distributors (SYY, USFD, SNX, ARW, AVT, MCK) are not in this study. Waste, staffing and the rest of
`business_services` stay unowned in the queue.

Claude Doc: https://claude.ai/artifact/ASNq753Vx3SLPc5Lb1XQxe

Numbers: Webull annual indicators and prices pulled 2026-12-18 (SEC EDGAR was blocked from this session), in
`data/inputs_webull_dist.py`, `data/prices_2026-12-18.csv`, computed by `data/distribution_metrics.py` into
`data/distribution_metrics_2026-12-18.csv`. All [Reference] until each deep dive checks the 10-K.

## 1. How distributors make money

- **The job.** A distributor buys millions of parts from thousands of makers, keeps them in stock near the customer and
  delivers today. The customer is a contractor or a plant that loses far more money from a stopped job than it saves by
  shopping around for a $20 part. So the customer pays for **availability, speed and fewer suppliers**, not for the lowest
  price. [Inference]
- **The money.** Gross margin 20–45% (higher on small orders of many items: Fastenal ~45%, Grainger ~39%; lower on big
  bulky items: Wesco ~21%, Core & Main ~27%) [Reference: company reports]. After branch, truck and sales costs the net
  margin is 3–16% (table below). What makes the good ones rich is not margin but **turnover**: inventory and receivables
  turn over several times a year, so a 7% net margin can still give 25–60% ROE. [Fact: table]
- **Price inflation helps.** When makers raise prices (tariffs in 2025–26, metals, copper), distributors pass them on and
  earn their percentage on a bigger number; their own stock also becomes worth more. Deflation hurts the same way.
  Example: Fastenal Q3 2026 sales +15.5%, helped by pricing; Grainger Q3 2026 +14.9% daily organic with "continued price
  inflation as cost increases were passed". [Reference: inddist.com, Oct–Nov 2026]
- **Cycle.** Sales follow industrial production and construction. In a recession volume falls 5–15% and the branch costs
  stay, so profit falls more. But inventory turns into cash, so cash flow often **rises** in a downturn (Grainger, Wesco and
  Pool all had their best cash years right after demand peaked). [Fact: ocf per share in data file]

## 2. What makes a lasting advantage here

1. **Local density.** More branches and trucks in one city than anyone else means faster delivery at lower cost per
   order. Hard to copy because the first years of a new branch lose money. (Watsco, Pool, Ferguson, Core & Main.)
2. **Being built into the customer's plant.** Fastenal's vending machines and onsite stores, Grainger's KeepStock, MSC's
   vending: the distributor manages the stock inside the plant, so switching costs the customer real work. [Inference]
3. **Scale buying and own brands.** Biggest buyer gets the best rebates and can import its own brand from Asia (Fastenal,
   Pool, Grainger). Smaller rivals cannot match the price and margin together.
4. **Technical help.** Applied Industrial and DXP sell bearings, pumps and automation that need an engineer to choose and
   fit; that service keeps customers. Weaker moat than density, but real.
5. **Roll-up skill.** Most of these markets are still shared with thousands of family firms. The best roll-ups (Pool,
   Watsco, Ferguson, SiteOne, Core & Main) buy them at 5–8× profit and add them to their network. This works only while
   they keep paying low prices; the retained-earnings test catches it when they do not.

Main threats to the moat: **Amazon Business and online catalogues** for small, simple orders (hurts MSC, Global Industrial
more than Fastenal or Grainger, which also run their own online arms: Zoro and MonotaRO for Grainger); **makers selling
direct** to big customers; **big customers squeezing price** (Fastenal's gross margin fell 50bp in Q3 2026 partly from a
shift to larger customers [Reference]).

## 3. Main risks

- Industrial recession (all names; worst for DXPE, MSM, AIT, WCC which serve factories and oil and gas).
- Housing and remodelling slump: hits Pool (new pools fell sharply since 2022), SiteOne, Watsco, Ferguson residential.
- Price deflation after 2026's tariff-driven inflation: 2026 sales and profits are flattered by pass-through. We value on
  **normal** earnings, not 2026.
- Debt-funded roll-ups paying too much (SiteOne, DXP, Core & Main, QXO).
- Customer concentration: low for all of these (thousands of contractors). Supplier concentration: Watsco (Carrier),
  Pool (a few pump and heater makers).
- Two special cases: Genuine Parts plans to split into an auto company and an industrial company (Motion) in early 2027,
  and booked an $825m pension charge in Q4 2025 [Reference: Yahoo Finance, Feb 18 2026]; Core & Main cut its 2025 outlook
  in September 2025 and fell ~19% that day [Reference: Seeking Alpha, Sep 2025].

**Wind: neutral.** Long-term demand grows with the economy plus share gains from small rivals. Pockets of tailwind: water
pipes and meters (federal water money, old pipes: CNM, FERG), electrical and datacom for data centres (WCC), reshoring
of factories (FAST, GWW, AIT). Pockets of headwind: new housing and pools (POOL, SITE). [Inference]

## 4. Peer table (Webull, 2026-12-18)

Per-share figures. ROE uses start-of-year book value. "Kept $1 → profit" = EPS gained per $1 of book value added per share
(a rough proxy; the deep dive runs the repo's standard test with dividends and buybacks). Price = Dec 17 close.

| Ticker | Years | ROE 5y (start eq.) | Worst ROE | Kept $1 → profit, 5y | Kept $1 → profit, all yrs | Net margin 5y | Worst net margin | Loss years | P/E normal EPS | Price | Off 52-wk high |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GWW | 10 | 66% | 33% | 51c | 53c | 10.0% | 5.6% | 0 | 35.0 | $1,401.25 | −8% |
| POOL | 10 | 56% | 32% | 11c | 27c | 9.9% | 5.8% | 0 | 18.4 | $199.25 | −26% |
| GIC | 10 | 46% | 19% | 3c | — | 6.4% | −4.3% | 1 | 22.2 | $44.32 | −12% |
| FERG | 10 | 38% | 22% | 56c | 43c | 6.5% | 4.8% | 0 | 24.4 | $239.01 | −11% |
| FAST | 7 | 35% | 32% | 33c | 36c | 15.5% | 14.8% | 0 | 43.9 | $51.84 | −8% |
| CNM | 6 | 30% | 26% | 31c | 31c | 5.1% | 1.2% | 0 | 17.1 | $37.53 | −37% |
| WSO | 10 | 30% | 20% | 19c | 19c | 7.2% | 4.3% | 0 | 24.5 | $276.32 | −39% |
| AIT | 10 | 26% | 3% | 28c | 24c | 8.0% | 0.7% | 0 | 26.9 | $290.40 | −22% |
| GPC | 10 | 24% | −1% | 7c | — | 4.0% | −0.2% | 1 | 14.5 | $115.74 | −21% |
| MSM | 10 | 20% | 14% | 2c | −2c | 7.1% | 5.3% | 0 | 25.0 | $115.16 | −13% |
| RS | 10 | 20% | 7% | 14c | 12c | 8.3% | 3.5% | 0 | 24.7 | $395.20 | −13% |
| HWKN | 10 | 20% | −2% | 15c | 22c | 7.5% | −1.8% | 1 | 35.8 | $143.38 | −17% |
| SITE | 10 | 17% | 8% | 3c | 19c | 4.6% | 1.9% | 0 | 28.2 | $112.74 | −33% |
| WCC | 10 | 15% | 3% | 32c | 17c | 3.2% | 0.8% | 0 | 23.3 | $314.74 | −19% |
| DXPE | 10 | 15% | −8% | 53c | 28c | 3.4% | −2.9% | 1 | 32.7 | $163.34 | −21% |
| TRNS | 10 | 10% | 2% | −2c | 0c | 4.5% | 1.6% | 0 | 81.4 | $105.84 | −7% |

Data notes: FAST keeps 2019–2025 only (2019 split not adjusted before 2019 in Webull). CNM keeps FY2021–26 (IPO 2021).
GIC 2018 includes a gain on selling its European business, so its all-years figure is not meaningful. GPC 2025 EPS
($0.47) carries the pension charge. POOL's ROE is high partly because buybacks shrank its book value; its kept-$1 figure is
low over 5 years because 2021–22 was a COVID peak. DSGR (Distribution Solutions Group, ex-Lawson) is not on Webull: TODO
data from its 10-K.

## 5. Rough buy prices (study level, not deep-dive prices)

Method [Inference]: normal EPS (between the 5-year average and 2026, see notes) used as owner earnings, run through the same
formulas as `tools/valuation.py`: intrinsic value at 10% discount rate; 20%-a-year price over a 5-year hold; buy price =
the lower of intrinsic × (1 − margin of safety) and the 20%-a-year price. Net debt is not subtracted (EPS is after interest),
so levered names (CNM, WCC, DXPE, SITE) will come out lower in their deep dives. Watsco came out at $139 here vs $139.42 in
its deep dive, so the method lines up.

| Ticker | Normal EPS | Growth yrs 1–5 | Intrinsic | 20%-a-year price | **Rough buy price** | Price | Fall needed |
|---|---|---|---|---|---|---|---|
| POOL | $10.80 | 6% | $189 | $129 | **$129** | $199.25 | 35% |
| CNM | $2.20 | 7% | $41 | $23 | **$23** (deep dive 2026-12-18: $10.58 after Harrington debt) | $37.53 | 38% (72% vs deep dive) |
| GPC | $8.00 | 3% | $118 | $68 | **$68** | $115.74 | 41% |
| WSO | $11.30 | 6% | $198 | $139 | **$139** (deep dive $139.42) | $276.32 | 50% |
| FERG | $9.80 | 6% | $172 | $110 | **$110** | $239.01 | 54% |
| GIC | $2.00 | 4% | $31 | $19 | **$19** (full study 2026-12-29: $22.41, 20% rule dropped) | $44.32 | 57% |
| AIT | $10.80 | 7% | $200 | $117 | **$117** | $290.40 | 60% |
| MSM | $4.60 | 4% | $72 | $45 | **$45** | $115.16 | 61% |
| WCC | $13.50 | 5% | $223 | $117 | **$117** | $314.74 | 63% |
| SITE | $4.00 | 7% | $74 | $40 | **$40** | $112.74 | 65% |
| GWW | $40.00 | 7% | $742 | $493 | **$493** | $1,401.25 | 65% |
| RS | $16.00 | 3% | $235 | $126 | **$126** | $395.20 | 68% |
| HWKN | $4.00 | 7% | $74 | $45 | **$45** | $143.38 | 69% |
| FAST | $1.18 | 8% | $23 | $15 | **$15** | $51.84 | 71% |
| DXPE | $5.00 | 5% | $83 | $43 | **$43** | $163.34 | 74% |
| TRNS | $1.30 | 6% | $23 | $12 | **$12** | $105.84 | 89% |

Reading: the market already prices the best distributors (Grainger 35×, Fastenal 44× normal earnings) as if they will
grow fast for a long time. Our 20% target needs much lower prices. Pool and Core & Main are the closest because housing
and the 2025 guide cuts already knocked them down 26–37% from their highs.

## 6. Verdict: who is the best business here

**Grainger** has the best economics: ROE 66% on start equity, 51–53c of new profit per $1 kept, two engines (high-touch
North America and the online Zoro/MonotaRO arm). **Fastenal** has the steadiest: net margin 14.8–15.7% every year in the
data, no debt to speak of, and onsite/vending lock-in. **Ferguson** is the best of the building-side names (56c per $1
kept over 5 years). **Pool** is the best niche franchise (most branches and own brands in a small market), now at its
cheapest in years but with soft new-pool demand and a new CEO. All are priced well above our buy prices.

## 7. Picks for deep dives (queue rows 63a–63j, Duet, to do)

Big quality names first, then small/mid growth names:

1. **GWW** Grainger: best returns in the industry; ~65% above buy price, priced for a boom year.
2. **FAST** Fastenal: steadiest margins and onsite lock-in; ~71% above, 44× normal earnings.
3. **FERG** Ferguson: largest US plumbing/HVAC/water distributor, 56c per $1 kept; ~54% above.
4. **POOL** Pool Corp: niche leader, closest of the big names (~35% above $129); check the standard retained test.
5. **AIT** Applied Industrial: bearings, fluid power and automation, ROE 26%, 28c; ~60% above.
6. **WCC** Wesco: electrical and data-centre networking, thin margins and debt; ~63% above.
7. **MSM** MSC Industrial: falling ROE and a failing kept-$1 test (2c); deep dive to see if it is fixable or too hard.
8. **CNM** Core & Main (small/mid growth): water pipes and meters, ROE 30%, 31c; ~38% above $23, but check debt.
9. **SITE** SiteOne (small/mid growth): landscape supply roll-up, margins down from 2021–22; ~65% above.
10. **DXPE** DXP Enterprises (small/mid growth): pumps and industrial MRO roll-up, 53c per $1 kept over 5 years but debt and an
    energy-linked cycle (a loss in 2020); ~74% above.

Hawkins (HWKN, water-treatment chemicals) is already queued from the chemicals study as row 67h, so it is not repeated here.

**Watch, not now:** RS (metals service centre, steel price cycle; fits `materials` thinking), GIC (family-controlled, kept-$1
test 3c over 5 years; full study 2026-12-29: good, fair value $32.02, buy $22.41), DSGR (no data yet), EVI (tiny).
**Later:** GPC after its split into two companies (early 2027). **Too hard:** QXO (losses, acquisitions of Beacon and
others still being digested), TRNS (mostly calibration services, profit fell to $0.57 EPS in FY2026).
**Already done:** WSO (building_construction deep dive, Watch at $139.42).

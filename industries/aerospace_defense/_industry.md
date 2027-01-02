# Industry: Aerospace and defense

> **Rule change 2026-12-29:** the owner dropped the old 20%-a-year return test. Buy price is now fair value less the margin of safety, so buy prices here that rest on the old test are history. Current ones: `portfolio/watchlist.md`. <!-- buy-price-rule-2026-12-29 -->

Wind: tailwind  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-18
Valuation type: Operating (EV / owner earnings). **Commercial aerospace is cyclical** (air travel fell ~60% in 2020): value on
normal margins and normal flying, never on 2025–2026 peak spare-parts pricing. Defense primes: value on steady margins, but
haircut the payout (see the January 2026 executive order below).

> **Verdict in one paragraph.** The tailwind is **confirmed for commercial aerospace parts and engines** and **real but
> politically fragile for defense**. The money in this industry is made in the **aftermarket**: engine makers and sole-source
> part makers sell the original part at a thin margin or a loss, then earn 25–45% margins for 20–30 years on spare parts and
> repairs. Airlines have an 18,000-plane order book (about ten years of production), Airbus and Boeing cannot build fast
> enough, so old planes keep flying and need more parts. That is why the best businesses here are **TransDigm (45% operating
> margin), HEICO (never below 20% in 10 years), Howmet and GE Aerospace**. Defense budgets are rising sharply (FY2027 request
> $1.5 trillion including $350B through reconciliation), but primes earn ~10% margins on cost-plus and fixed-price contracts,
> take big losses on fixed-price development programs, and since January 2026 face an executive order that can bar dividends
> and buybacks for contractors the Pentagon judges slow. Boeing, the drone and space start-ups and FTAI go to the too hard pile.
> **Deep dives, big first: GE Aerospace, HEICO, TransDigm, General Dynamics, RTX, Howmet. Small/mid: Woodward, BWX
> Technologies.** Later: Loar (needs more years), StandardAero (IPO 2024), Lockheed Martin and Northrop Grumman (after the
> buyback rule is clearer). Nearly everything trades on peak earnings (P/E 30–58× for the best names); expect buy prices far
> below today's prices.

> Labels: **[Fact]** company filings or financial data · **[Inference]** our own reasoning · **[Reference]** news or third
> party, not verified in filings. **Data note:** SEC EDGAR (data.sec.gov) could not be reached from the Duet workspace on
> 2026-12-18, so the peer table uses **Webull annual statements** (income statement + indicators, 10 fiscal years) pulled
> 2026-12-18, prices Webull intraday 2026-12-18 (~10:00 ET). Files: `data/webull_*.csv`, `data/metrics.py`,
> `data/peer_metrics_2026-12-18.csv`. Each deep dive must check its company's key lines against the 10-K (rule: the 10-K wins).
> `data/peer_metrics.py` is the SEC version of the script, ready to rerun where SEC is reachable.

## 1. Industry economics

### The businesses in this folder

| Group | Companies | What they sell | Who pays |
|---|---|---|---|
| Engine makers (big three worldwide) | GE (with Safran as CFM), RTX's Pratt & Whitney, Rolls-Royce (UK, not listed here) | Jet engines, then 20–30 years of spare parts and overhauls | Airlines and lessors; engine shop visits |
| Sole-source and proprietary parts | TDG, HEI, LOAR, WWD (fuel and flight controls), CW, MOG-A (actuators), part of RTX (Collins) | Thousands of small engineered parts, often the only certified source; HEICO and Loar also sell cheaper FAA-approved copies (PMA) | Airlines (aftermarket) and Boeing/Airbus (original equipment) |
| Castings, forgings, metals, composites | HWM, CRS, ATI, HXL, DCO | Turbine blades, fasteners, nickel and titanium alloys, carbon fibre | Engine and plane makers |
| Repair and parts distribution | SARO, AIR, FTAI | Engine overhauls, used parts, engine leasing | Airlines, lessors, US government |
| Plane makers | BA, TXT (Cessna, Bell), GD (Gulfstream) | Airliners, business jets, helicopters | Airlines, companies, rich owners |
| Defense primes | LMT, NOC, GD, RTX (Raytheon), LHX, HII, BA Defense | Fighter jets, missiles, submarines, ships, satellites, radios | US government (and allies via foreign military sales) |
| Defense mid-tier and electronics | BWXT (naval nuclear reactors), DRS, TDY, KTOS, AVAV, MRCY | Reactors, sensors, drones, electronics | US government |
| New and speculative | RKLB, JOBY, ACHR, BETA, LUNR, RDW, FLY, KRMN | Rockets, flying taxis, space hardware | Mostly losses; funded by share sales |
| Filed elsewhere but belongs here | WWD (in `electrical_equipment`), CW and MOG-A (in `industrial_machinery`, US_Market's), HXL, CRS, ATI (in `materials`) | | Compare with aerospace peers |

[Inference from 10-K business descriptions and the folder list in `_companies.md`.]

### How the money is made

1. **Commercial aftermarket: the profit engine.** An engine is sold to Boeing or Airbus at a low margin or a loss; the maker
   then sells spare parts and overhauls for the 25–30-year life of the engine. GE Aerospace has "the industry's largest
   fleet, 80,000 engines", and its Commercial Engines & Services segment earned a **27.9% margin in Q3 2026** with services
   revenue +26% so far in 2026 [Fact: GE Aerospace Q3 2026 webcast, 2026-10-20]. New-engine service (LEAP) is still less
   profitable than the old CFM56 fleet; GE expects LEAP service margins to catch up "starting in 2028 and beyond" [Fact: same].
   [Inference] This is a razor-and-blades business with a 30-year blade.
2. **Sole-source parts: the best economics in US industry.** TransDigm makes proprietary parts where it is usually the only certified
   supplier; once a part is designed into a plane it cannot be swapped without costly re-certification, so price rises stick.
   TransDigm's operating margin has been 34–45% every year for 10 years [Fact: Webull financials]. HEICO does the opposite
   trick: it sells FAA-approved copies (PMA parts) of other makers' spares at a discount, and has kept margins at 20–23% for
   10 years while growing revenue 20% a year [Fact: Webull]. Both buy small part makers constantly. [Inference]
3. **Original equipment (new planes and engines):** lower margins, big swings. Boeing's operating margin over 10 years
   averages ~0% with a worst year of −22% (737 MAX groundings, 2020) [Fact: Webull]. Even good suppliers earn less on new
   parts than on spares. [Inference]
4. **Defense contracts:** the US government pays either **cost-plus** (costs + a fee, ~8–12% margin, low risk) or
   **fixed-price** (the contractor eats overruns). The big primes' operating margins sit at 10–12% almost every year (LMT,
   GD, NOC; worst years 6–10%) [Fact: Webull]. Returns on equity look high (LMT 79%) only because buybacks shrank equity;
   the per-share retained earnings test is **weak for all primes: 5–11 cents per $1** [Fact: our calculation]. Fixed-price
   development programs have produced repeated multi-billion charges (e.g. Boeing tankers, Lockheed classified programs, the
   B-21 at Northrop) [Reference: company 10-K/8-K charges, to verify in each deep dive]. [Inference] Defense primes are steady
   but not great compounders.

### Supply, demand and the cycle

- **Commercial demand far above supply.** 18,000 aircraft on order, nearly 60% of the flying fleet (historical norm 30–40%),
  about ten years of work at current rates. Airbus + Boeing delivered 1,393 planes in 2025; ~1,532 expected in 2026.
  Bottlenecks: Pratt & Whitney engines (Airbus A320), Boeing 737 wing production. Retirements are running at 586 a year
  (2021–26) vs 758 (2015–20) because airlines keep old planes flying; CFM56 and V2500 engine maintenance peaks in 2027–28;
  engine shop-visit demand exceeded GE's capacity by 40%+ in 2026 [Reference: Universe Space Tech, 2026-12-11].
  [Inference] Old planes flying longer = more spare parts = the best possible setting for TDG, HEI, GE, RTX, SARO.
- **But it is a cycle.** In 2020 air travel collapsed and aftermarket sales fell hard [Inference]; HEICO's EPS fell
  only from $2.39 (FY2019) to $2.29 (FY2020) and $2.21 (FY2021) [Fact: Webull], while Howmet's worst-year margin was 4% and
  Boeing's −22%. When new-plane production finally catches up (late 2020s), retirements rise and spare-parts pricing power
  fades. [Inference] Value on normal, not 2026, margins.
- **Defense budgets are rising fast.** FY2027 request: **$1.5 trillion for national defense** ($1.15T discretionary + $350B
  reconciliation), up ~24% in real terms (discretionary) on FY2026; Congress must still pass it (60 Senate votes for the
  discretionary rise; midterms may delay) [Reference: CSIS, "Unpacking the $1.5 Trillion FY 2027 Defense Budget Topline"].
  Munitions, missile defense and shipbuilding are the priorities [Reference: White House FY2027 fact sheet]. A war supplemental
  for operations against Iran ($80–100B) was being discussed [Reference: CSIS].

### Regulation and policy that matter

- **Executive order, January 2026 ("Prioritizing the Warfighter in Defense Contracting"):** defense contractors judged by
  the Secretary of Defense to be underperforming ("insufficient prioritization, investment, or production speed") may be barred
  from paying dividends or buying back stock, with 15 days to submit a board-approved remediation plan; new contracts must tie
  executive pay to on-time delivery and capacity, not free cash flow or EPS [Reference: USNI News 2026-01-08; Federal Register
  2026-01-13]. [Inference] This hits exactly the owner-earnings payout that makes LMT, NOC, GD and HII attractive to
  shareholders. Each defense deep dive must check whether the company has been flagged.
- **Pentagon scrutiny of spare-parts prices.** The DoD Inspector General has twice found TransDigm earned "excess profit" on
  sole-source spares sold to the military; TransDigm refunded some money [Reference: DoD IG reports 2019 and 2021; TODO: verify
  in TDG 10-K risk factors]. Defense is a small share of TDG's sales but the risk is political. [Inference]
- **FAA certification** protects incumbents (a new part or engine takes years to certify) and approves HEICO's PMA parts.
  [Inference]
- **Tariffs and export licences** affect titanium, nickel and parts flows and sales to China (COMAC). [Reference]

### Wind call, with evidence

| Part of the folder | Call | Why |
|---|---|---|
| Commercial aftermarket (engines, sole-source parts, castings, repair) | **Tailwind (confirmed), cyclical** | 18,000-plane backlog, fewer retirements, shop visits above capacity, GE services +26% in 2026. Risk: peak pricing, a travel shock. |
| New commercial planes | Tailwind in demand, poor economics | Boeing has lost money most years since 2019; supply chain problems. |
| Defense primes | **Tailwind in budget, headwind in policy** | Budget +24% real, but 10% margins, fixed-price losses, and the 2026 order on dividends and buybacks. |
| Defense mid-tier (reactors, electronics) | Tailwind | Navy submarines and munitions are top priorities; check contract mix. |
| Space, drones, flying taxis | Too hard | Losses, share sales, unproven demand. |

## 2. Key metrics to compare companies in this industry

- **Aftermarket share of revenue and profit** (the more, the better and steadier)
- Operating margin **through the cycle** (10-year average and the 2020–21 worst year)
- Sole-source / proprietary share of sales; pricing on spares
- Commercial vs defense mix; fixed-price vs cost-plus share for defense
- Backlog (years of sales), book-to-bill
- ROE on start-of-year equity and $ earned per $1 retained (per share); ROIC for companies with negative equity (TDG)
- Net debt / EBITDA (TDG runs ~5–6×) and acquisition spending

## 3. Peer table

USD millions; data Webull annual statements, pulled 2026-12-18. ROE = diluted EPS ÷ book value per share at the start of the
year (per-share proxy for net income ÷ start equity). Retained test (per share) = rise in diluted EPS ÷ sum of (EPS − dividends
per share) over the window; ≥ 20% passes. "Worst-year" = lowest of the last 10 years. P/E = price ÷ trailing-12-month EPS
(Webull). Price Webull intraday 2026-12-18.

**Read with care [Inference]:** GE's history before 2024 includes GE HealthCare and GE Vernova (spun off 2023–24), so its 5y
and 10y numbers are not comparable; only FY2024–25 describe GE Aerospace. RTX (UTC/Raytheon merger 2020), HWM (split from
Arconic 2020), LHX (L3/Harris merger 2019, fiscal year change) and DRS (RADA merger 2022) also have broken histories. RTX's
146% 5y retained figure comes from a depressed 2020 base. TDG and BA have negative equity (ROE not meaningful). TDG pays large
special dividends that Webull does not record, so its retained test is understated. Webull's GD dividend for FY2022 ($2.52)
looks wrong (TODO: check 10-K).

### 3a. The big companies (understand the industry here)

| Ticker | Last FY | Revenue | Op. margin last / 5y / 10y | Worst-year margin (10y) | ROE (start equity) last / 5y avg | Worst-year ROE | Retained test 5y / 9y | Revenue growth 5y | Shares change 5y | Mkt cap $B | Price | P/E (TTM) | Off 52-wk high |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GE | FY2025 | 45,855 | 17% / 4% / 0% | -18% | 45% / 16% | -41% | 27% /  | -10%/yr | -2% | 345.6 | 334.44 | 38.6 | -14% |
| RTX | FY2025 | 88,603 | 10% / 8% / 8% | -3% | 11% / 7% | -5% | 146% / -11% | 9%/yr | -0% | 268.1 | 198.64 | 32.3 | -12% |
| BA | FY2025 | 89,463 | 5% / -4% / 0% | -22% |  /  | -188% |  /  | 9%/yr | 34% | 122.1 | 154.11 | 16.4 | -39% |
| LMT | FY2025 | 75,048 | 10% / 11% / 12% | 10% | 79% / 79% | 54% | -5% / 5% | 3%/yr | -17% | 135.9 | 588.37 | 20.9 | -13% |
| GD | FY2025 | 52,550 | 10% / 10% / 11% | 10% | 19% / 19% | 18% | 11% / 10% | 7%/yr | -5% | 97.6 | 361.07 | 21.2 | -9% |
| NOC | FY2025 | 41,954 | 11% / 11% / 11% | 6% | 28% / 35% | 14% | 9% / 11% | 3%/yr | -14% | 78.1 | 549.60 | 17.3 | -28% |
| LHX | FY2025 | 21,865 | 10% / 9% / 9% | 6% | 8% / 8% | 6% | 25% /  | 4%/yr | -13% | 48.5 | 260.41 | 24.3 | -30% |
| TDG | FY2026 | 10,557 | 45% / 44% / 42% | 34% |  /  |  | 20% / 16% | 17%/yr | -1% | 68.5 | 1255.13 | 35.3 | -14% |
| HWM | FY2025 | 8,252 | 25% / 19% / 12% | 4% | 33% / 21% | -8% | 35% / 55% | 9%/yr | -8% | 96.7 | 243.28 | 47.7 | -21% |
| HEI | FY2025 | 4,485 | 23% / 22% / 22% | 20% | 19% / 16% | 15% | 17% /  | 20%/yr | 3% | 48.4 | 345.98 | 57.6 | -8% |
| TXT | FY2025 | 14,799 | 7% / 7% / 7% | 3% | 13% / 13% | 6% | 18% / 5% | 5%/yr | -21% | 13.3 | 78.65 | 14.2 | -22% |
| HII | FY2025 | 12,484 | 5% / 5% / 8% | 5% | 13% / 19% | 13% | -4% / 3% | 6%/yr | -3% | 11.8 | 299.85 | 16.1 | -34% |
| TDY | FY2025 | 6,115 | 19% / 17% / 16% | 11% | 9% / 10% | 9% | 10% / 11% | 15%/yr | 25% | 30.5 | 662.59 | 30.3 | -5% |

### 3b. Small and mid caps (where Murphy expects the best candidates) and neighbours filed in other folders

| Ticker | Last FY | Revenue | Op. margin last / 5y / 10y | Worst-year margin (10y) | ROE (start equity) last / 5y avg | Worst-year ROE | Retained test 5y / 9y | Revenue growth 5y | Shares change 5y | Mkt cap $B | Price | P/E (TTM) | Off 52-wk high |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WWD | FY2026 | 4,357 | 17% / 13% / 12% | 9% | 22% / 16% | 8% | 26% / 18% | 14%/yr | -7% | 21.3 | 364.31 | 38.4 | -19% |
| BWXT | FY2025 | 3,198 | 13% / 15% / 16% | 13% | 30% / 36% | 30% | 6% / 11% | 9%/yr | -4% | 12.4 | 135.74 | 33.3 | -44% |
| LOAR | FY2025 | 496 | 21% / 21% / 21% | 16% | 6% / 3% | -1% |  /  | /yr |  | 7.4 | 78.83 | 125.8 | -4% |
| SARO | FY2025 | 6,063 | 9% / 7% / 7% | 5% | 12% / 3% | -3% |  /  | /yr |  | 9.5 | 28.91 | 27.6 | -16% |
| AIR | FY2026 | 3,308 | 9% / 6% / 5% | 2% | 14% / 7% | 0% | 35% / 27% | 15%/yr | 9% | 4.4 | 108.64 | 22.1 | -29% |
| FTAI | FY2025 | 2,507 | 31% / 10% / 5% | -29% | 580% / 329% | -20% |  /  | 47%/yr | 21% | 19.4 | 189.49 | 38.4 | -41% |
| DRS | FY2025 | 3,648 | 10% / 12% / 11% | -27% | 11% / 24% | -33% | 20% / 30% | 117%/yr | 503% | 9.9 | 37.21 | 27.4 | -26% |
| KTOS | FY2025 | 1,347 | 2% / 2% / 2% | -5% | 1% / -0% | -23% |  / 801% | 12%/yr | 39% | 6.2 | 33.07 | 270.6 | -75% |
| AVAV | FY2026 | 1,977 | -16% / -8% / -3% | -33% | -17% / -6% | -29% |  /  | 38%/yr | 101% | 6.8 | 134.68 |  | -67% |
| ATRO | FY2025 | 862 | 5% / 1% / 2% | -20% | 11% / -6% | -30% |  /  | 11%/yr | 18% | 3.2 | 74.73 | 23.0 | -21% |
| DCO | FY2025 | 825 | -4% / 4% / 5% | -4% | -5% / 10% | -5% | -33% / -20% | 6%/yr | 25% | 2.3 | 154.01 | 46.2 | -27% |
| CW | FY2025 | 3,498 | 18% / 17% / 16% | 12% | 20% / 17% | 12% | 19% / 14% | 8%/yr | -10% | 17.8 | 489.76 | 32.7 | -39% |
| MOG-A | FY2026 | 4,523 | 11% / 8% / 7% | 0% | 22% / 15% | 1% | 26% / 23% | 10%/yr | -1% |  |  |  |  |
| CRS | FY2026 | 3,124 | 22% / 12% / 8% | -18% | 28% / 13% | -16% | 86% / 55% | 16%/yr | 4% | 15.9 | 320.10 | 28.2 | -49% |
| HXL | FY2025 | 1,894 | 9% / 9% / 13% | 1% | 7% / 6% | 1% | 26% / -10% | 5%/yr | -5% | 5.9 | 78.59 | 35.2 | -29% |

(MOG-A price not returned by Webull under that symbol; Moog is filed in `industrial_machinery`.) Space and flying-taxi names
(RKLB, JOBY, ACHR, BETA, LUNR, RDW, FLY, KRMN, EVEX) lose money every year; not tabled.

## 4. Verdict: who is the best business here and why

### Ranking of business quality (not price)

1. **TransDigm (TDG): best economics in the folder, heaviest debt.** Operating margin 34–45% every year for 10 years
   (42% average), revenue +17% a year for 5 years, EPS $10.39 (FY2021) → $35.56 (FY2026) [Fact: Webull]. Negative equity
   (book value −$183 per share) because it borrows to pay special dividends and buy companies, so judge it on return on
   tangible capital and debt, not ROE. Risks: ~5–6× debt, Pentagon pricing scrutiny, acquisitive. [Inference]
2. **HEICO (HEI): best record and the model "mid-size grower".** Operating margin never below 20% in 10 years, ROE 15–19%
   every year, revenue +20% a year for 5 years, EPS more than doubled since FY2020 [Fact: Webull]. Family-run (Mendelson
   family), buys small niche companies. Retained test 17 cents per $1 (just under our 20-cent bar) because of goodwill from
   acquisitions. P/E 58×: almost certainly too expensive today. [Fact/Inference]
3. **GE Aerospace (GE): biggest aftermarket franchise.** 80,000-engine fleet, CES margin 28%, 2026 free cash flow guided at
   $9.1–9.4B [Fact: GE Q3 2026 webcast]. FY2025 ROE 45% on start equity [Fact: Webull], but only two clean years as a pure
   aerospace company. P/E 39×.
4. **Howmet (HWM): castings and fasteners with pricing power.** Operating margin rose from 12% (FY2020) to 25% (FY2025), ROE
   33%, retained test 35 cents per $1 (5y) [Fact: Webull]. The question for the deep dive is how much of the margin is
   peak-cycle pricing. P/E 48×.
5. **General Dynamics (GD): the steadiest defense name.** Operating margin 10–11% every single year, ROE never below 18%,
   Gulfstream business jets plus submarines and combat vehicles [Fact: Webull]. Fails the retained test (10–11 cents) like
   all primes. P/E 21×; 9% below its high.
6. **RTX: three businesses (Pratt & Whitney engines, Collins parts, Raytheon missiles).** 10-year margin 8% held down by
   merger costs and the Pratt GTF engine powder-metal recall (2023) [Reference]; ROE 7–11%. Big aftermarket and missile
   tailwinds; the deep dive must separate Collins/Pratt aftermarket from the rest.
7. **Lockheed Martin (LMT) and Northrop Grumman (NOC): good, not great.** 10–12% margins, high ROE from buybacks, retained test
   5–11 cents, EPS flat or falling 2020–25 at LMT [Fact: Webull]. Most exposed to the January 2026 payout order. Later.
8. **L3Harris (LHX), Teledyne (TDY), Textron (TXT), Huntington Ingalls (HII): fail our bar.** ROE 8–13% and retained test
   3–18 cents [Fact: Webull]. Teledyne is a fine operator but goodwill-heavy (ROE 9–10%). Watch, not now.

### Small and mid caps

- **Woodward (WWD): best small/mid candidate (filed in `electrical_equipment`).** Fuel systems and flight controls for
  engines and planes, big aftermarket. Margin 9% (worst) → 17% (FY2026), ROE 22%, retained test 26 cents (5y), revenue +14%
  a year, shares −7% [Fact: Webull]. P/E 38×.
- **BWX Technologies (BWXT): steady monopoly, weak retained test.** Sole supplier of Navy nuclear reactors; operating margin
  13–16% every year, ROE 30%+ [Fact: Webull]. But EPS grew slowly (retained test 6 cents 5y, 11 cents 9y). 44% below its
  high. Worth a deep dive because the business is very predictable. [Inference]
- **Loar (LOAR): HEICO-like, too new.** 21% margins but only four years of data, IPO 2024, P/E 126× [Fact: Webull]. Later.
- **StandardAero (SARO): engine repair, too new.** IPO 2024, private-equity owned, 7% margins, ROE 3% (5y) [Fact: Webull].
  Later.
- **AAR (AIR): improving, thin margins.** 5–9% margin, ROE 7% average; not now.
- **Curtiss-Wright (CW) and Moog (MOG-A): strong (CW ROE 17–20%, never below 12%), but filed in `industrial_machinery`,
  which US_Market is studying now.** Left to US_Market to avoid double work. Carpenter (CRS) and Hexcel (HXL) belong to
  `materials`.
- **Leonardo DRS (DRS):** about 72% owned by Italy's Leonardo (Webull shows 76M of 267M shares outstanding to the public);
  history broken by the RADA merger. Not now.

### Suggested deep dives (each in its own thread, Duet)

| Order | Ticker | Why |
|---|---|---|
| 1 | **GE** | Biggest engine aftermarket; learn how the industry's profit engine works |
| 2 | **HEI** | Best 10-year record; mid-size grower Murphy likes |
| 3 | **TDG** | Best margins in US industry; must handle negative equity and debt |
| 4 | **GD** | Steadiest defense prime; learn the defense side and the payout order |
| 5 | **RTX** | Engines + parts + missiles; separate the good parts from the merger noise |
| 6 | **HWM** | Castings and fasteners; check how much margin is peak pricing |
| 7 | **WWD** | Best small/mid: aftermarket-heavy, passes the retained test |
| 8 | **BWXT** | Navy reactor monopoly; very predictable, check reinvestment returns |
| Later | LOAR, SARO | After two to three more annual reports |
| Later | LMT, NOC | After the dividend/buyback order is clearer (who gets flagged) |

### Too hard (added to `portfolio/too_hard.md`)

BA (losses, negative equity, shares +34% in 5 years), FTAI (equity tiny, profits swung from losses, ROE meaningless; short-seller
report 2025 [Reference]), KTOS, AVAV, ATRO, DCO (low or negative returns, dilution: AVAV shares +101% in 5 years, KTOS +39%)
[Fact: Webull], and the space/flying-taxi start-ups (RKLB, JOBY, ACHR, BETA, LUNR, RDW, FLY, EVEX: losses, share sales).
Micro caps and shells not studied.

## 5. Companies in this folder

| Ticker | Status | Buy price | Research |
|---|---|---|---|
| GE, HEI, TDG, GD, RTX, HWM | Deep dive queued (Duet) | | |
| WWD | Watch (Duet deep dive 2026-12-18; filed in electrical_equipment) | $112 | [WWD/research.md](WWD/research.md) |
| BWXT | Watch (Duet deep dive 2026-12-18) | $50 | [BWXT/research.md](BWXT/research.md) |
| OPXS | Watch (Duet full study 2026-12-29; micro-cap, average business) | $3.87 | [OPXS/research.md](OPXS/research.md) (price $7.26, fair value $6.45; orders on hand down 36%, new periscope rival) |
| CDRE | Too hard (US_Market full study 2027-01-01; governance) | reference $11.91 | [CDRE/research.md](CDRE/research.md) (price $30.52, fair value $19.84; fees to the CEO's own firm, growth bought) |
| LOAR, SARO, LMT, NOC | Later | | |
| LHX, TDY, TXT, HII, AIR, DRS | Watch, not now | | |
| BA, FTAI, KTOS, AVAV, ATRO, DCO, RKLB, JOBY, ACHR, BETA, LUNR, RDW, FLY, EVEX | Too hard | | |

## Sources

- Webull annual income statements and financial indicators, 10 fiscal years, pulled 2026-12-18 (files in `data/`); Webull
  snapshot prices 2026-12-18.
- GE Aerospace Q3 2026 earnings webcast transcript, 2026-10-20 (geaerospace.com).
- [Reference] CSIS, "Unpacking the $1.5 Trillion FY 2027 Defense Budget Topline" (csis.org).
- [Reference] USNI News, "Trump Executive Order Puts Pressure on Defense Companies, Seeks to Halt Stock Buybacks",
  2026-01-08; Federal Register Vol. 91 No. 8, 2026-01-13 (the order).
- [Reference] Universe Space Tech, "A queue of 18,000 aircraft", 2026-12-11 (backlog, deliveries, retirements, shop visits).
- [Reference] White House FY2027 topline fact sheet (April 2026).
- TODO: need 10-K checks for TDG (DoD pricing, specials), RTX (GTF charge), LMT/NOC (fixed-price charges), GD (FY2022 DPS).

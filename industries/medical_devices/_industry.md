# Industry: Medical devices and equipment

> **Rule change 2026-12-29:** the owner dropped the old 20%-a-year return test. Buy price is now fair value less the margin of safety, so buy prices here that rest on the old test are history. Current ones: `portfolio/watchlist.md`. <!-- buy-price-rule-2026-12-29 -->

Wind: tailwind  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-18
Valuation type: Operating (EV / owner earnings). Mostly steady, not cyclical; watch one-off gains, acquisition charges and
amortisation, which make reported EPS jumpy at the big acquirers.

> **Verdict in one paragraph.** The tailwind is real but **slower than the industry's reputation**: an ageing population and
> more procedures keep demand growing every year, FDA approval and surgeon training keep newcomers out, and the best companies
> sell a machine once and then the disposables used in every procedure for years. 2026 was a hard year: growth slowed, estimates
> were cut and the group trades at a discount to the market [Reference: EY/MD+DI, 2026-12-11], because of GLP-1 weight-loss
> drugs (fewer bariatric operations), the end of enhanced ACA subsidies, Medicare competitive bidding for diabetes devices
> (from 2027), China's volume-based buying and tariffs. That makes this a good time to do the work. **Best businesses:
> Intuitive Surgical and ResMed**, then Stryker, Abbott, Boston Scientific (fallen 55%) and Dexcom. **Among small and mid caps:
> LeMaitre Vascular, UFP Technologies, iRadimed and Utah Medical.** Most big acquirers (Medtronic, Becton Dickinson, Zimmer,
> Baxter) earn only 5–9% on equity and go to "watch" or "too hard".

> Labels: **[Fact]** company filings or SEC data · **[Inference]** our own reasoning · **[Reference]** news or third party, not
> verified in filings. **Numbers:** SEC EDGAR (data.sec.gov) could not be reached from this session on 2026-12-18, so the peer
> table uses the **Webull connector** (annual financial indicators, 10 years, pulled 2026-12-18) — treat them as [Reference]
> until each deep dive checks them against the 10-K. Script and inputs: `data/peer_metrics_webull.py`, output
> `data/peer_metrics_2026-12-18.csv`. Prices: Webull, 2026-12-18 intraday. Fiscal years labelled by the year they end in
> (MDT ends April, BDX/STE September, RMD June).

## 1. Industry economics

### The businesses in this folder

| Group | Companies | What they sell | Who pays |
|---|---|---|---|
| Robotic and surgical systems | ISRG, SYK (Mako), MDT (Hugo), GMED | A robot or navigation system, then instruments, accessories and service for every procedure | Hospitals, out of their reimbursement for the procedure |
| Implants | SYK, ZBH, GMED, MDT, BSX, EW, ABT, PEN, INSP, LMAT | Hips, knees, spine hardware, heart valves, stents, pacemakers, grafts, nerve stimulators | Hospitals and surgery centres; set by Medicare and insurer payment per procedure |
| Diabetes and home devices | DXCM, PODD, ABT (FreeStyle Libre), RMD, MDT (diabetes) | Glucose sensors, insulin pumps and pods, sleep-apnoea machines and masks | Insurers, Medicare and pharmacies, paid per month of supply |
| Hospital consumables | BDX, BAX, MMSI, TFX, UTMD, IRMD, STE | Syringes, catheters, IV sets, infusion pumps, sterilisation | Hospital purchasing, often through group purchasing contracts |
| Imaging and capital equipment | GEHC, STE (equipment), part of BDX | Scanners, monitors, sterilisers, then service contracts | Hospital capital budgets (cyclical with hospital finances) |
| Suppliers to device and drug makers | WST, UFPT | Drug packaging (vial stoppers, syringe parts); custom medical foams, films and components | Pharma and device companies |

[Inference from company descriptions.]

### How the money is made and what decides who wins

- **Razor and blades is the best model.** Intuitive places a robot, then sells instruments for every operation and a service
  contract; Dexcom and Abbott sell a sensor every 10–15 days; Insulet a pod every 3 days; ResMed a mask and tubing on a schedule;
  West a stopper for every vial. Once a surgeon is trained or a patient is on a system, switching is slow. This shows in the
  numbers: ISRG net margin never below 21% in 10 years, RMD 13%, WST 9%, while capital-equipment and commodity-consumable makers
  run 2–10%. [Fact: Webull indicators] [Inference]
- **Reimbursement sets the price.** Most devices are paid inside a procedure payment (Medicare DRG / outpatient rates) or as a
  monthly supply. A new device wins only when it gets its own payment code or saves the hospital money. A rate cut or a bidding
  programme hits the whole category at once. [Inference]
- **Regulation is the moat.** New high-risk devices need FDA approval with clinical trials (PMA); lower-risk ones a 510(k)
  clearance. This takes years and money, which protects leaders, but recalls and FDA warning letters can stop a product line.
  [Inference]
- **Big companies grow by buying.** Stryker, Boston Scientific, Abbott, Medtronic, Becton Dickinson, Zimmer and STERIS buy
  constantly. That loads the balance sheet with goodwill, so their return on book equity looks low (5–16%) even when the
  businesses inside are good. Compare them on growth per share and free cash flow, not only on ROE. [Inference]
- **Research spending is a cost of staying in the game** (newer generations of valves, sensors, robots every few years). The
  winners spend steadily and keep growing organic sales; laggards buy growth. [Inference]

### Tailwinds and headwinds in 2026

- **Tailwinds:** ageing population; procedures moving to cheaper surgery centres (cardiac procedures in surgery centres are a
  growth area [Reference: EY/MD+DI 2026-12-11]); robotics still early outside the US; diabetes and sleep apnoea still
  under-diagnosed. [Inference]
- **GLP-1 weight-loss drugs:** US bariatric operations down high single digits at Intuitive [Reference: Webull news, 2026];
  investors fear fewer sleep-apnoea and diabetes patients over time — ResMed's numbers so far do not show it (FY2026 EPS up,
  ROE 26%). [Fact: Webull] [Inference]
- **Insurance:** enhanced ACA subsidies expired, slowing deferrable US procedures in 2026 [Reference: Webull news].
- **Medicare competitive bidding** for glucose monitors and insulin pumps, with monthly rental payments, proposed June 2025, no
  earlier than 2027 [Reference: MedTech Dive]; coverage for glucose monitors is getting stricter [Reference: EY/MD+DI]. Hits
  DXCM, PODD, ABT diabetes.
- **China:** volume-based buying cuts prices sharply; local robot makers compete with Intuitive [Reference: Webull news].
- **Tariffs:** the largest device makers lose about $200–500M of earnings a year [Reference: PwC via MedTech Dive]; up to $2.6B
  of tariff refunds possible after the February 2026 Supreme Court ruling; a Section 232 probe of devices pending since
  Sept 2025 [Reference: MedTech Dive].
- **Competition shifts fast in cardiology:** Boston Scientific led the new pulsed-field ablation market, but US growth fell to
  3% in Q2 2026 as rivals arrived, guidance was cut to 5–6% organic, and Watchman US procedures fell [Reference: Trefis
  2026-09-17]. The stock is down ~55% from its high. [Fact: Webull price]

### Wind call

**Tailwind confirmed, slower than before.** Demand grows every year with age and procedures; 2026's problems are mostly prices
and policy, not demand. The best names are 15–30% below their highs, so buy prices may come into reach. [Inference]

## 2. Key metrics to compare companies in this industry

- Organic sales growth (excluding acquisitions and currency) and procedure growth
- Share of revenue that is recurring (consumables, instruments, service, sensors) vs one-time capital sales
- Gross margin and net margin through 10 years, worst year
- ROE on start-of-year equity (low at acquirers because of goodwill) and $ earned per $1 retained (per share)
- Recalls, FDA warning letters, lawsuits (product liability)
- Exposure to Medicare bidding, China volume buying, tariffs

## 3. Peer table

Data: Webull annual financial indicators, pulled 2026-12-18 [Reference until checked in the 10-K]. ROE = diluted EPS ÷ book
value per share at the start of the year. **Retained proxy** = rise in EPS ÷ rise in book value per share over the window
(EPS gained per $1 of book added). It is **not** the repo's standard retained test (which needs dividends per share) and is
distorted by buybacks (MDT, BDX, ALGN) and stock-paid acquisitions (BSX, GMED); each deep dive runs the standard test.
OCF/NI = operating cash flow ÷ net income, 5 years. P/E = price ÷ last full-year diluted EPS.

### 3a. The big companies (understand the industry here)

| Ticker | Last FY | ROE 5y / 10y | Worst ROE | Retained proxy 5y / 10y | Net margin 5y / 10y | Worst margin | Debt/assets | OCF/NI | Mkt cap $B | P/E | vs 52-wk high |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ISRG | 2025 | 16% / 16% | 11% | 22% / 17% | 27% / 27% | 21% | 0.12 | 1.1 | 144 | 52.6 | −31% |
| SYK | 2025 | 16% / 17% | 11% | 18% / 12% | 13% / 14% | 8% | 0.53 | 1.4 | 111 | 34.6 | −25% |
| ABT | 2025 | 21%* / 16% | 2% | 11% / 17% | 19%* / 13% | 2% | 0.39 | 1.3 | 181 | 28.0 | −17% |
| MDT | FY2026 | 9% / 8% | 6% | n/m (buybacks) | 13% / 13% | 10% | 0.46 | 1.6 | 115 | 25.0 | −12% |
| BSX | 2025 | 8% / 13% | −1% | 37% / 15% | 10% / 12% | −1% | 0.44 | 1.9 | 66 | 23.5 | −55% |
| EW | 2025 | 31%* / 28% | 11% | 5% / 7% | 37%* / 28% | 17% | 0.25 | 0.9 | 61 | 58.0 | −2% |
| BDX | FY2026 | 6% / 5% | 1% | negative | 8% / 8% | 2% | 0.51 | 2.2 | 56 | 50.6 | −7% |
| GEHC | 2025 | 20% (3 yrs) | 12% | n/a | 10% | 8% | 0.71 | 1.1 | 35 | 17.2 | −13% |
| RMD | FY2026 | 26% / 24% | 16% | 28% / 25% | 24% / 20% | 13% | 0.27 | 1.0 | 34 | 23.0 | −13% |
| DXCM | 2025 | 23% / 15% | −30% | 32% / 36% | 14% / 7% | −12% | 0.57 | 1.9 | 30 | 38.7 | −14% |
| WST | 2025 | 23% / 20% | 13% | 12% / 17% | 19% / 16% | 9% | 0.26 | 1.3 | 26 | 54.9 | −15% |
| STE | FY2026 | 7% / 9% | 2% | 12% / 16% | 8% / 9% | 2% | 0.33 | 3.2 | 24 | 31.3 | −7% |
| ZBH | 2025 | 5% / 6% | −3% | n/m | 9% / 8% | −5% | 0.45 | 3.0 | 20 | 29.5 | −7% |

\* Abbott's 2024 EPS ($7.67) includes a one-off tax benefit (2025 EPS $3.73); Edwards' 2024 net margin (77%) includes the gain
on selling its critical-care unit. Both lift the 5-year averages. [Reference: Webull; TODO: need amounts from 10-K]

### 3b. Small and mid caps (where Murphy expects the best candidates)

| Ticker | Last FY | ROE 5y / 10y | Worst ROE | Retained proxy 5y / 10y | Net margin 5y / 10y | Worst margin | Debt/assets | Mkt cap $B | P/E | vs 52-wk high | EPS growth 5y |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LMAT | 2025 | 13% / 15% | 8% | 17% / 16% | 18% / 17% | 12% | 0.36 | 1.8 | 31.2 | −33% | 19%/yr |
| UFPT | 2025 | 18% / 14% | 8% | 22% / 19% | 11% / 9% | 5% | 0.35 | 2.4 | 36.0 | −8% | 38%/yr |
| IRMD | 2025 | 22% / 17% | 1% | 68% / 26% | 25% / 20% | 2% | 0.13 | 1.1 | 50.6 | −17% | 74%/yr (from a low 2020) |
| UTMD | 2025 | 13% / 14% | 10% | 6% / 1% | 32% / 31% | 21% | 0.03 | 0.2 | 20.0 | −9% | 3%/yr |
| GMED | 2025 | 8% / 10% | 3% | 16% / 11% | 13% / 15% | 4% | 0.14 | 10.3 | 19.9 | −23% | NuVasive deal 2023 |
| PODD | 2025 | 24% / 11% | −42% | 27% / 20% | 9% / 3% | −8% | 0.53 | 9.9 | 41.0 | −52% | profitable only since 2021 |
| ALGN | 2025 | 14% / 32% | 10% | n/m (buybacks) | 12% / 21% | 10% | 0.35 | 10.1 | 25.5 | −28% | EPS falling |
| PEN | 2025 | 5% / 4% | −3% | 26% / 15% | 5% / 4% | −3% | 0.22 | 12.8 | 72.0 | −10% | |
| MMSI | 2025 | 8% / 5% | −1% | 24% / 11% | 7% / 5% | −1% | 0.41 | 5.2 | 40.9 | −8% | |
| INSP | 2025 | first profits 2024–25 | | | | losses 2016–23 | 0.14 | 1.6 | 11.4 | −58% | |
| TMDX | 2025 | first profits 2024–25 | | | | losses to 2023 | 0.56 | 3.2 | 19.1 | −39% | |

Not in the table: BAX (losses, $25.54), SOLV (3M spin-off 2024, short record), COO (contact lenses and fertility, $58.10),
GKOS and PRCT (losses). [Fact: Webull prices 2026-12-18]

## 4. Verdict: who is the best business here and why

### Ranking of business quality (not price)

1. **Intuitive Surgical (ISRG): best business in the folder.** Net margin 21–31% every year for 10 years, almost no debt,
   cash flow ≥ earnings, retained proxy 17–22 cents per $1 even with large cash holdings. Every robot placed sells instruments
   and service for years. Risks: GLP-1 fewer bariatric cases, ACA subsidy expiry, China price cuts and local robots, Medtronic
   Hugo and others coming. Price: P/E 53 after a 31% fall — the deep dive must show what 20%/yr needs. [Fact: Webull] [Inference]
2. **ResMed (RMD): best mix of quality and price.** ROE 16–26% every year, net margin up to 24%, retained proxy 25–28 cents,
   P/E 23. Masks and supplies recur. The GLP-1 fear is the reason for the discount; the deep dive must test it. [Fact: Webull]
3. **Stryker (SYK): best big acquirer.** ROE 11–19% with heavy goodwill, steady 8–14% margins, Mako robot for knees and hips.
   P/E 35. Retained proxy 12–18 cents (below 20, partly from deal goodwill). [Fact: Webull] [Inference]
4. **Abbott (ABT): diversified, Libre sensor leader.** 10-year ROE 16%, margins 13% (5y lifted by a one-off). Diagnostics,
   nutrition and generics too. Exposed to glucose-monitor bidding. P/E 28 on lower 2025 EPS. [Fact: Webull] [Inference]
5. **Boston Scientific (BSX): fallen leader, check if the moat broke.** Best organic grower of the big names until 2025;
   2026 brought pulsed-field ablation competition and a guidance cut, shares −55%. P/E 23.5. ROE 8–13% (goodwill). Deep dive:
   is this a temporary share loss or permanent? [Reference: Trefis] [Inference]
6. **Dexcom (DXCM): strong but exposed.** Sensor every 10–15 days; ROE 23% (5y) but losses as late as 2017–18 and a sensor
   quality recall/warning history to check (TODO: need FDA record); Medicare bidding from 2027. [Fact: Webull] [Inference]
7. **West Pharmaceutical (WST) and Edwards (EW): excellent, expensive.** WST ROE 20–23%, P/E 55; EW ROE 28% (10y), P/E 58,
   price near its high. Later.
8. **Medtronic, STERIS, GE HealthCare: steady but low returns or short history.** MDT ROE 8% (10y), dividend yield 3.1%;
   STE ROE 7–9%; GEHC only three years separate, debt/assets 0.71. Watch, not now.
9. **Becton Dickinson, Zimmer Biomet, Baxter: weakest.** ROE 5–6% for 10 years, EPS falling at BDX, losses at BAX. Too hard /
   not now (see below).

### Small and mid caps

- **LeMaitre Vascular (LMAT): best small/mid candidate.** Vascular grafts, patches and shunts for surgeons; net margin
  12–18% every year, ROE 13–15%, retained proxy 16–17 cents, EPS +19%/yr for 5 years, dividend 1.3%. Shares −33% from the high,
  P/E 31. [Fact: Webull] [Inference]
- **UFP Technologies (UFPT):** custom foam and film parts for device makers (wound care, wearables, surgical); EPS +38%/yr,
  ROE 14–18%, retained proxy 19–22 cents. Customer concentration to check (TODO: need 10-K customer share). P/E 36.
- **iRadimed (IRMD):** MRI-safe infusion pumps and monitors, near monopoly niche, no debt, margin 20–25%, ROE 17–22%.
  Small ($1.1B). P/E 51 — likely a watch price. [Fact: Webull] [Inference]
- **Utah Medical (UTMD):** high margins (31%; 37% before write-offs and lawyers, 51% in 2022), no debt, but shrinking: biggest customer lost, Filshie clip fading. Nothing earned on kept money since 2015 (full study 2026-12-30).
  Cheap (P/E 20). Deep dive mainly to set a price; may end in "watch". [Fact: Webull] [Inference]
- **Later:** Inspire Medical (INSP, −58%) and TransMedics (TMDX) — only two profitable years; Insulet (PODD, −52%, cause not
  checked: TODO) — profitable only since 2021 and exposed to Medicare bidding. Revisit after FY2026 10-Ks.
- **Watch, not now:** Globus (GMED, NuVasive merger muddies the record), Penumbra (PEN, ROE 4–5%), Merit Medical (MMSI, ROE 5–8%),
  Align (ALGN, EPS falling), Cooper (COO, no data pulled).

### Suggested deep dives (each in its own thread)

| Order | Ticker | Why |
|---|---|---|
| 1 | **ISRG** | Best business; razor-blade model, no debt; 31% below high |
| 2 | **RMD** | Best quality for the price (P/E 23); test the GLP-1 fear |
| 3 | **SYK** | Best big acquirer; robots in orthopaedics |
| 4 | **ABT** | Diversified leader; Libre sensors |
| 5 | **BSX** | −55%: is the cardiology moat damaged or is this a chance? |
| 6 | **DXCM** | Sensor razor-blade; Medicare bidding and quality record |
| 7 | **LMAT** | Best small/mid on margins; full study done 2026-12-29: wait, growth is mostly price |
| 8 | **UFPT** | Fast-growing supplier; check customer concentration |
| 9 | **IRMD** | Niche leader, no debt; full study done 2026-12-29: very good business, twice its fair value |
| 10 | **UTMD** | Very profitable, but shrinking; full study 2026-12-30: buy $28.09 |
| Later | INSP, TMDX, PODD | After FY2026 10-Ks (short profit record) |
| Later | WST, EW | Excellent but expensive |

### Too hard (added to `portfolio/too_hard.md`)

BAX (net losses in recent years [Fact: Webull]; TODO: need 10-K for causes), BDX (10-year ROE 5%, EPS down
10%/yr for 5 years), ZBH (10-year ROE 6%, worst year a loss). TFX, XRAY, ENOV, IART, GKOS, PRCT and micro caps not studied.

## 5. Companies in this folder

| Ticker | Status | Buy price | Research |
|---|---|---|---|
| ISRG | Watch (deep dive 2026-12-18) | $203 (price $410.22) | [research](ISRG/research.md) |
| SYK | Watch (deep dive 2026-12-18) | $150 | `SYK/research.md` |
| ABT | Watch (deep dive 2026-12-18) | $51 (price $103.69) | [research](ABT/research.md) |
| LMAT | Watch (full ten-year study 2026-12-29) | $39.02 (price $74.13) | [research](LMAT/research.md) |
| ELMD | Watch (full study 2026-12-29) | $13.34 (price $24.79) | [research](ELMD/research.md) |
| IRMD | Watch (full study 2026-12-29) | $31.52 (price $87.63) | [research](IRMD/research.md) |
| UTMD | Watch (full study 2026-12-30; good but shrinking) | $28.09 (price $71.40) | [research](UTMD/research.md) |
| RMD, BSX, DXCM, UFPT | Queued for deep dive (Duet) | | |
| INSP, TMDX, PODD, WST, EW | Later deep dive | | |
| MDT, STE, GEHC, GMED, PEN, MMSI, ALGN, COO | Watch, not now | | |
| BAX, BDX, ZBH | Too hard | | |

## Sources

- Webull connector, `get_financial_indicators` (annual, 10 periods) for 24 tickers and `get_stock_snapshot` prices, pulled
  2026-12-18; inputs typed into `data/peer_metrics_webull.py`, output `data/peer_metrics_2026-12-18.csv`. SEC EDGAR was not
  reachable from this session; deep dives must check every number in the 10-K.
- [Reference] EY / MD+DI medtech outlook, 2026-12-11 (2026 slowdown, discount, VBP, bidding, surgery-centre growth, M&A).
- [Reference] MedTech Dive: tariff costs (PwC estimate), Supreme Court IEEPA ruling and refunds, Section 232 device probe;
  CMS competitive bidding proposal for CGMs and insulin pumps (June 2025).
- [Reference] Trefis, Boston Scientific, 2026-09-17 (pulsed-field ablation competition, guidance cut, Watchman).
- [Reference] Webull news on Intuitive Surgical, July 2026 (52-week low, bariatric decline, ACA subsidies, China);
  Bloomberg 2026-01-14 (surgical robot rivalry).

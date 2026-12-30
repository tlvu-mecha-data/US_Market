# Industry: Tech hardware (computers, storage, components, networking, instruments)

Wind: neutral  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-18
Valuation type: Operating (EV / owner earnings, on normal margins). Stock pay is a cost.

> **Verdict in one paragraph.** Most hardware is a tough, cyclical business (contract makers earn 3-5% margins, PC and
> server makers 5-7%, storage swings from losses to 35% margins). A few companies have built real moats: **Apple**
> (ecosystem), **Amphenol** (connectors, 19-26% margins every year, excellent acquirer), **Motorola Solutions** (public-safety
> radio), **Arista** (cloud networking software), **Garmin** (niche devices, no debt), **Keysight** (test equipment), and the
> small growers **Fabrinet**, **Ubiquiti** and **Napco**. The AI data-centre boom of 2024-26 lifted many of them to record
> margins and prices; we value them on **normal margins**, and then **none is close to our buy price**: expected returns at
> today's prices run from about -13% (Arista) to +4% (Napco) a year. Wind stays **neutral**: AI networking and optics are a
> tailwind now but cyclical; PCs, phones and printers are mature.

> Labels: **[Fact]** company filings or SEC data · **[Inference]** our own reasoning · **[Reference]** news or third party.
> Numbers: SEC EDGAR companyfacts pulled 2026-12-18 by `data/peer_metrics.py` (46 companies) and `data/latest_quarter.py`;
> prices Webull close 2026-12-17. Small loss-makers (batteries, EV chargers, lidar, quantum) not compared.

## 1. Industry economics

| Group | Companies | Economics |
|---|---|---|
| Devices and PCs | AAPL, DELL, HPQ, HPE, SMCI, LOGI, GRMN, SN | Apple and Garmin earn 25-33%; PC/server makers 5-7% with thin moats |
| Storage | WDC, STX, SNDK, NTAP, P (Pure) | Disk/flash makers are deeply cyclical (losses in 2023, ~35% margins in 2026); NetApp steadier |
| Components and contract makers | APH, TEL, GLW, JBL, FLEX, CLS, SANM, PLXS, FN, TTMI, VSH | Amphenol stands out; contract makers live on 3-10% margins |
| Networking and comms | CSCO, ANET, MSI, CIEN, LITE, COHR, UI, FFIV | Software-heavy gear (Arista, Motorola, F5) earns 24-44%; optics cyclical |
| Instruments | KEYS, ZBRA, TRMB, OSIS | Test and measurement: good margins, cyclical spending |

- **Cycle.** AI data-centre spending (servers, switches, optics, connectors, storage) drove 2024-26; in December 2026 AI
  capex stocks fell sharply after a pause in data-centre orders [Reference: machinery study context]. Storage and optics fell
  50% from their 2026 highs (STX, WDC, FN, LITE, CIEN) [Fact: Webull 52-week range].
- **What makes a moat here:** software inside the box (Arista EOS, Motorola command centre), an installed base with service
  contracts, ecosystem lock-in (Apple), or a cost edge plus decentralised culture (Amphenol, Ubiquiti).

## 2. Peer table

USD millions; FY = last fiscal year in SEC data. ROE on start-of-year equity (n/m when equity is negative or tiny).
Retained (company) = growth in net income / earnings kept, 5 years; per share = (EPS_last - EPS_first) / sum(EPS - DPS), 10 years.
| Ticker | FY | Revenue | Op. margin last | Op. margin 10y avg | Worst 10y | ROE 5y | ROIC 5y | Retained (company) | Retained per share 10y | Revenue growth 10y | Net debt/EBITDA | SBC/revenue |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AAPL | 2026 | 478,834 | 33% | 29% | 24% | 175% | 89% |  | 16c | 8% | 0.1 | 3% |
| DELL | 2025 | 113,538 | 7% | 3% | -4% | -127% | 25% |  |  | 8% | 1.8 | 1% |
| CSCO | 2026 | 63,325 | 24% | 25% | 21% | 27% | 30% |  | 13c | 3% | 0.8 | 6% |
| HPQ | 2026 | 60,527 | 5% | 7% | 5% | -290% | 84% |  | 6c | 2% | 1.2 | 1% |
| HPE | 2026 | 46,739 | 10% | 4% | -1% | 9% | 4% | 25c | 18c | 4% | 2.1 | 2% |
| SMCI | 2026 | 39,063 | 7% | 7% | 3% | 37% | 62% | 33c | 34c | 33% | -1.2 | 1% |
| JBL | 2026 | 35,954 | 5% | 4% | 2% | 47% | 39% |  | 19c | 7% | 0.7 |  |
| FLEX | 2025 | 27,914 | 5% | 3% | 1% | 20% | 15% | 23c | 12c | 1% | 0.7 | 1% |
| APH | 2025 | 23,095 | 25% | 21% | 19% | 32% | 24% | 39c | 27c | 15% | 0.6 | 1% |
| TEL | 2026 | 19,885 | 20% | 16% | 4% | 22% | 16% | 63c | 13c | 6% | 0.8 | 1% |
| GLW | 2025 | 15,629 | 15% | 12% | 4% | 10% | 7% | 148c | 37c | 6% | 2.0 | 2% |
| SANM | 2026 | 14,525 | 5% | 4% | 2% | 13% | 19% | 12c | 14c | 8% | 0.5 | 1% |
| WDC | 2026 | 12,919 | 34% | 11% | -9% | 38% | 12% | 116c | 114c | -0% | -0.1 | 2% |
| CLS | 2025 | 12,391 | 8% | 6% | 4% | 28% | 26% | 56c |  |  | 0.1 | 1% |
| STX | 2026 | 12,195 | 34% | 15% | -5% | -211% | 35% | 262c |  | 1% | 0.4 | 2% |
| MSI | 2025 | 11,682 | 26% | 21% | 17% | n/m | 39% | 61c | 27c | 7% | 2.6 | 3% |
| ANET | 2025 | 9,006 | 43% | 36% | 13% | 35% | 149% | 39c | 26c | 27% |  | 5% |
| GRMN | 2025 | 7,246 | 26% | 24% | 21% | 20% | 23% | 19c | 23c | 10% |  | 2% |
| KEYS | 2026 | 7,157 | 24% | 17% | -10% | 22% | 21% | 29c | 16c | 9% | -0.2 | 3% |
| COHR | 2026 | 7,118 | 12% | 6% | -1% | 2% | 4% | 23c | 122c | 24% | 0.9 | 3% |
| CIEN | 2026 | 6,466 | 15% | 9% | 4% | 11% | 11% |  | 24c | 10% | 0.8 | 4% |
| SN | 2025 | 6,399 | 14% | 11% | 9% | 22% | 21% | 27c |  |  | -0.0 | 1% |
| NTAP | 2025 | 6,237 | 27% | 19% | 11% | 120% | 135% |  | 25c | 1% | -0.6 | 6% |
| ZBRA | 2025 | 5,396 | 13% | 12% | 2% | 19% | 13% | -8c | 15c | 4% | 2.7 | 3% |
| PLXS | 2026 | 4,965 | 5% | 5% | 4% | 12% | 13% | 14c | 12c | 7% | -0.2 | 1% |
| LOGI | 2025 | 4,841 | 16% | 14% | 9% | 26% | 72% |  |  | 9% |  | 2% |
| FN | 2026 | 4,641 | 10% | 9% | 7% | 20% | 27% | 26c | 20c | 17% |  | 1% |
| P | 2025 | 3,663 | 3% | -4% | -30% | 4% | 1% |  |  | 24% |  | 13% |
| TRMB | 2025 | 3,587 | 16% | 12% | 8% | 15% | 7% | 2c | 7c | 5% | 1.4 | 4% |
| FFIV | 2026 | 3,417 | 24% | 21% | 15% | 18% | 24% |  | 9c | 6% |  | 8% |
| UI | 2026 | 3,274 | 36% | 33% | 26% | n/m | 104% | 24c | 24c | 17% |  | 0% |
| VSH | 2025 | 3,069 | 2% | 11% | 0% | 11% | 16% | -26c | 8c | 3% | 1.5 | 1% |
| LITE | 2026 | 3,014 | 17% | 6% | -32% | -129% | 14% |  |  | 13% | 0.8 | 6% |
| TTMI | 2025 | 2,906 | 9% | 6% | 1% | 5% | 6% | -0c | 24c | 3% | 1.1 | 1% |
| BHE | 2025 | 2,659 | 3% | 3% | 1% | 5% | 7% | 18c | -27c | 0% | -0.9 | 1% |
| AEIS | 2025 | 1,799 | 9% | 12% | 2% | 14% | 14% | 3c | 25c | 21% | -1.0 | 3% |
| OSIS | 2026 | 1,786 | 12% | 10% | 3% | 17% | 15% | 57c | 16c | 8% | 2.5 | 1% |
| ESE | 2026 | 1,322 | 14% | 11% | 6% | 12% | 9% | 13c | 10c | 9% | -0.3 | 1% |
| OMCL | 2025 | 1,185 | 0% | 3% | -3% | 2% | 2% |  | -14c | 9% |  | 4% |
| NOVT | 2025 | 981 | 10% | 11% | 9% | 11% | 9% | 4c | 3c | 10% | -0.8 | 3% |
| BELFA | 2025 | 675 | 16% | 6% | -15% | 19% | 17% | 22c |  | 2% | 1.0 | 1% |
| OLED | 2025 | 651 | 38% | 38% | 23% | 17% | 41% | 14c | 12c | 13% | -2.2 | 4% |
| CTS | 2025 | 541 | 15% | 14% | 9% | 8% | 17% |  | 20c | 4% |  |  |
| DGII | 2026 | 535 | 15% | 9% | 1% | 6% | 7% | 31c | 13c | 10% | 0.3 | 3% |
| VICR | 2025 | 453 | 18% | 8% | -3% | 11% | 16% | 45c |  | 7% |  |  |
| NSSC | 2026 | 202 | 23% (30% without a lawsuit charge) | 18% | 7% | 26% | 37% | 28c | 22c | 9% |  | 0% |

## 3. Deep dives (2026-12-18, lean)

Big companies first (AAPL, CSCO, APH, MSI, ANET, GRMN, KEYS), then small and mid-size growers (FN, UI, NSSC). All Watch.

| Ticker | Intrinsic | Buy price | Price 2026-12-17 | EV/OE | Expected return at price | Margin | Note |
|---|---|---|---|---|---|---|---|
| AAPL | $158 | **$118** | $328.73 | 36.9x | -1.2% | 25% | Best moat; priced for it |
| CSCO | $58 | **$39** | $125.22 | 35.1x | -6.5% | 25% | Slow grower at a record price |
| APH | $28 | **$19** | $77.40 | 47.1x | -7.5% | 30% | Best operator; AI peak margins |
| MSI | $227 | **$159** | $552.97 | 39.8x | -3.9% | 25% | Public-safety radio moat |
| ANET | $70 | **$49** | $219.67 | 84.6x | -13.2% | 30% | Dearest |
| GRMN | $166 | **$121** | $273.16 | 31.6x | -1.0% | 25% | Steady, no debt |
| KEYS | $150 | **$105** | $330.58 | 38.3x | -5.8% | 30% | Cyclical test equipment |
| FN | $272 | **$163** | $393.01 | 36.3x | -0.2% | 40% | Optics contract maker, NVIDIA concentration |
| UI | $320 | **$192** | $786.14 | 49.4x | -9.1% | 40% | Founder owns ~93% |
| NSSC | $27 | **$19** | $31.18 (Dec 29) | 21.0x | 9.1% | 30% | **Full study 2026-12-29:** good, not very good. Radio fees very good, locks and alarms about break-even; the old value missed a one-time $16M lawsuit charge |

**Watch not now:** TEL (good, 18% margins, retained 15c), NTAP, FFIV, LOGI, OLED, ZBRA, CLS, JBL, OSIS, ESE, SN.
**Too hard:** storage makers WDC, STX, SNDK (boom-bust memory cycle); SMCI (late 10-K and accounting probe 2024, 6% margin
contract-like economics); DELL, HPQ (negative equity, thin margins, mature PCs); HPE (Juniper deal, 5% margins); LITE (TTM
loss $6.9bn); COHR, CIEN (cyclical optics, poor 10-yr returns); VSH, TTMI, BHE, MEI, XRX, small loss-makers.

## 4. Method notes

- OE before interest from GAAP operating income (SBC expensed), deal amortisation added back after tax, capex above 1.1x
  D&A deducted unless clearly growth (Fabrinet Building 10, Garmin factories: half counted as growth).
- Normal margins used where 2025-26 was above the 10-yr range: APH 21% (26% TTM), ANET 38% (44%), KEYS 21% (24%), UI 33%
  (46%); CSCO trimmed ~5%. Apple, Motorola, Garmin, Fabrinet, Napco taken at TTM.
- TODOs: Apple non-current marketable securities (~$70bn used), Amphenol Q3 2026 debt, Arista Q3 2026 securities,
  Garmin long-term securities. None changes the decision (all far above buy prices).

## 5. Lessons from full deep dives

- 2026-12-25 (OLED deep dive): OLED light emitters. Phones are about two thirds converted, so growth needs laptops, tablets and cars. Chinese emitter makers (Summer Sprout first) now sell to all five big Chinese panel makers and earn a 76% gross margin. Profit under licence-plus-material contracts holds catch-up gains that rise when customers are expected to buy less; take them out. OLED: buy $41.53 (was $59.77).
- 2026-12-25 (ERIC deep dive): mobile network gear. Five makers hold 95% of a ~$35B market that fell a fifth in 2022-24 and is seen growing 1% a year to 2030. Patents are about a third of Ericsson's profit; catch-up payments come often and are never sized. Job-cut costs came in all eleven years, so they are a normal cost. Dear memory chips (AI demand) squeeze equipment makers with multi-year prices in 2027: check this for NOK, CIEN, CSCO and others too. ERIC: buy $5.52 (was $8.23). NOK's old study turned euros at ~1.17 dollars; the ECB rate on Dec 24, 2026 was 1.0695, so its numbers need the same check.

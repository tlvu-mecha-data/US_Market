# Industry: Insurance (P&C, life, reinsurance, brokers)

> **Rule change 2026-12-29:** the owner dropped the old 20%-a-year return test. Buy price is now fair value less the margin of safety, so buy prices here that rest on the old test are history. Current ones: `portfolio/watchlist.md`. <!-- buy-price-rule-2026-12-29 -->

Wind: neutral  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-24 (Chinese brokers added; rest 2026-12-18)
Valuation type: Financial (P/B tied to ROE, two-stage earnings model) for insurers; Operating (EV / owner earnings) for brokers.

> **Verdict in one paragraph.** Insurance is a float business: good only where underwriting is disciplined, and the US
> market is now past the top of a hard cycle. 2023-25 gave record profits (Progressive ROE 44%, Travelers EPS $38 in the
> latest 12 months), and since 2025-26 prices are falling (US commercial rates about -5% in Q3 2026; brokers' organic growth
> slowing, Brown & Brown 1.2%) [Reference: Insurance Business, Insurance Insider]. So we value every insurer on
> **through-the-cycle ROE**, not on today's earnings. The best businesses: **Progressive** (auto, 10-yr ROE 27%), **Kinsale**
> (E&S, ROE 22-41%, fast grower), **RLI** (ROE 22%), **Arch Capital** (book value per share +15%/yr for 10 years), and
> **Marsh McLennan** among brokers. Only **Arch (~16%/yr expected, buy $86 vs $99.71)** and **Kinsale (~16%/yr, buy $247 vs
> $403.56)** are anywhere near our 20% target. Brokers are wonderful but dear (Marsh EV/OE ~24x, Gallagher ~36x). Life
> insurers mostly fail the retained earnings test and have balance sheets we can't see through; they go to the too hard pile.
> Wind stays **neutral**: steady demand, but price cycles and rising catastrophe and lawsuit costs (social inflation).

> Labels: **[Fact]** company filings or SEC data · **[Inference]** our own reasoning · **[Reference]** news or third party.
> Numbers: SEC EDGAR companyfacts pulled 2026-12-18 by `data/peer_metrics.py` (54 companies) and `data/broker_extras.py`;
> prices Webull close 2026-12-17; book value per share from Webull (Q3 2026). Foreign filers left out.

## 1. Industry economics

| Group | How they make money | What decides who wins |
|---|---|---|
| P&C insurers (auto, home, commercial) | Premiums now, claims later: underwriting profit (combined ratio below 100) + investment income on the float | Lowest cost, best pricing data, discipline to shrink when prices are low |
| Specialty / E&S (KNSL, RLI, ACGL, WRB, PLMR, SKWD) | Hard-to-place risks at higher rates and freedom of pricing | Underwriting skill, cost; these earn the highest ROEs |
| Reinsurers (RNR, EG, AXS) | Insure the insurers' catastrophes | Capital and models; very cyclical |
| Life and supplemental (MET, PRU, AFL, GL, PRI) | Spread on long-term savings, mortality and health risk | Long-dated liabilities, interest rates, opaque reserves |
| Brokers (MRSH, AON, AJG, WTW, BRO) | Commissions and fees as a % of premiums; no underwriting risk | Scale, client relationships, roll-up skill. Asset-light, ROE 15-30% |
| Title and mortgage (FNF, FAF, ESNT, MTG, RDN, NMIH) | Title: fee per house sale; mortgage insurers: credit risk on low-deposit loans | Housing turnover; house prices |

- **Cycle.** P&C pricing runs in multi-year cycles. Hard market 2019-2024; softening in 2025-26 (property and reinsurance
  first, commercial casualty still rising on lawsuit costs) [Reference]. Earnings fall back toward normal over 2-3 years.
- **Key measures** (`methodology/03_valuation.md` §6): combined ratio through the cycle, reserve development, book value per
  share growth, ROE on start-of-year equity, retained earnings test. XBRL has no combined ratio; the loss ratio below is
  claims incurred / premiums earned from SEC tags (rough, tags differ by company).
- **Wind: neutral** [Inference]: premiums grow with the economy and inflation; headwinds are climate (catastrophe losses),
  social inflation, and in the long run self-driving cars for personal auto; AI may squeeze broker fees.

## 2. Peer table

USD millions; FY2015-FY2025 10-K data. ROE = net income / equity at the start of the year. BVPS growth = book value per
diluted share. Retained per share = (EPS 2025 - EPS 2015) / sum(EPS - DPS) over the years; blank = short or broken history.
P/B = Webull close 2026-12-17 / book value per share Q3 2026.

**P&C and reinsurance**

| Ticker | Revenue FY2025 | Rev growth 10y | ROE avg 10y | ROE worst | BVPS growth 10y | Retained per share (10y) | Loss ratio avg | P/B |
|---|---|---|---|---|---|---|---|---|
| PGR | 87,671 | 15% | 27% | 4% | 15% | 51c | 73% | 3.79x |
| ALL | 67,685 | 7% | 15% | -5% | 9% | 42c | 44% | 1.94x |
| CB | 59,402 | 12% | 12% | 6% | 8% | 15c | 57% | 1.84x |
| TRV | 48,828 | 6% | 13% | 9% | 7% | 16c | 66% | 2.67x |
| HIG | 28,368 | 6% | 11% | -19% | 5% | 24c | 69% | 1.76x |
| AIG | 26,775 | -7% | 3% | -9% | 1% | 42c | 76% | 0.98x |
| ACGL | 19,929 | 18% | 16% | 8% | 15% | 22c | 56% | 1.42x |
| EG | 17,496 | 12% | 10% | -2% | 8% | 8c | 71% | 1.01x |
| MKL | 15,513 | 11% | 10% | -1% | 10% | 14c | 60% | 1.20x |
| WRB | 14,708 | 7% | 16% | 9% | 4% |  | 62% | 2.77x |
| RNR | 12,848 | 24% | 12% | -16% | 9% | 33c | 64% | 1.13x |
| CINF | 12,631 | 9% | 14% | -4% | 10% | 18c | 66% | 1.66x |
| AFG | 8,174 | 3% | 17% | 10% | 1% | 45c | 62% | 2.52x |
| THG | 6,594 | 3% | 11% | 2% | 4% | 22c | 65% | 2.30x |
| AXS | 6,564 | 5% | 7% | -6% | 3% | 28c | 68% | 1.13x |
| MCY | 5,992 | 7% | 11% | -24% | 3% | 78c | 76% | 1.47x |
| SIGI | 5,337 | 10% | 12% | 7% | 9% | 14c | 67% | 1.70x |
| WTM | 3,735 | 24% | 12% | -7% | 12% | 26c | 35% | 0.89x |
| RLI | 1,882 | 9% | 22% | 8% | 8% | 28c | 49% | 3.30x |
| KNSL | 1,874 | 37% | 26% | 12% |  |  | 57% | 4.73x |
| SKWD | 1,417 | 27% | 17% | 9% | 16% | 28c | 63% | 2.15x |
| PLMR | 876 | 40% | 17% | 3% | 29% | 35c | 22% | 4.47x |
| HCI | 901 | 12% | 18% | -18% | 14% | 58c | 54% | 2.01x |
| UVE | 1,604 | 11% | 19% | -5% | 9% | 24c | 69% | 1.90x |
| AMSF | 317 | -2% | 17% | 10% | -6% |  | 57% | 1.30x |
| SAFT | 1,264 | 5% | 11% | 2% | 3% | 38c | 65% | 1.79x |
| HG | 2,906 | 21% | 20% | -2% | 12% | 35c | 60% | 1.16x |

**Life, supplemental, retirement**

| Ticker | Revenue FY2025 | Rev growth 10y | ROE avg 10y | ROE worst | BVPS growth 10y | Retained per share (10y) | Loss ratio avg | P/B |
|---|---|---|---|---|---|---|---|---|
| MET | 77,084 | 2% | 8% | 1% | -4% | 0c | 100% | 2.52x |
| PRU | 60,774 | 1% | 8% | -3% | 0% | -5c | 111% | 1.24x |
| RGA | 23,698 | 9% | 10% | 4% | 8% |  | 92% | 1.37x |
| AFL | 17,164 | -2% | 18% | 12% | 10% | 8c | 61% | 1.92x |
| GL | 5,994 | 5% | 21% | 10% | 9% | 12c | 65% | 1.60x |
| PRI | 3,292 | 9% | 28% | 19% | 13% | 20c | 41% | 2.77x |
| UNM | 13,076 | 2% | 12% | 5% | 6% | 2c | 81% | 1.06x |
| PFG | 15,626 | 3% | 14% | 6% | 5% | 3c | 129% | 1.70x |
| CNO | 4,487 | 2% | 10% | -6% | 2% | 5c | 90% | 2.00x |

**Brokers and services**

| Ticker | Revenue FY2025 | Rev growth 10y | ROE avg 10y | ROE worst | BVPS growth 10y | Retained per share (10y) | Loss ratio avg | P/B |
|---|---|---|---|---|---|---|---|---|
| MRSH | 26,981 |  | 28% | 22% | 10% | 17c |  | 6.66x |
| AON | 17,181 | 6% | -30% | -485% | 7% | 18c |  | 6.65x |
| AJG | 13,942 | 10% | 13% | 7% | 16% | 16c |  | 2.94x |
| WTW | 9,708 | 10% | 13% | -1% | 17% | 20c |  | 4.07x |
| BRO | 5,902 | 14% | 15% | 12% | 18% | 14c |  | 1.85x |
| ERIE | 4,067 | 10% | 29% | 22% |  |  |  | 5.18x |
| RYAN | 3,051 | 26% | 13% | 10% |  |  |  | 25.62x |
| CRVL | 959 |  | 30% | 22% | 13% | 14c |  | 9.89x |
| GSHD | 365 | 31% | 8% | -111% |  |  |  |  |

**Title, mortgage, specialty**

| Ticker | Revenue FY2025 | Rev growth 10y | ROE avg 10y | ROE worst | BVPS growth 10y | Retained per share (10y) | Loss ratio avg | P/B |
|---|---|---|---|---|---|---|---|---|
| FNF | 14,445 | 8% | 17% | 8% |  |  | 11% | 1.52x |
| ORI | 9,136 | 5% | 14% | 8% | 6% | 34c | 41% | 1.53x |
| FAF | 7,452 | 4% | 12% | 3% | 8% | 12c |  | 1.10x |
| AIZ | 12,814 | 2% | 12% | 5% | 6% | 19c | 31% | 2.43x |
| ESNT | 1,261 | 14% | 19% | 12% | 17% | 11c | 4% | 0.99x |
| MTG | 1,214 | 2% | 16% | 10% | 16% | 3c | 3% | 1.05x |
| RDN | 1,197 | 0% | 14% | 4% | 13% | 12c | 6% | 1.00x |
| NMIH | 706 | 29% | 18% | 5% | 17% | 20c | 4% | 1.02x |
| AGO | 1,110 | -7% | 8% | 2% | 11% | 6c | 17% | 0.52x |

## 3. Who passes our rules

- **Pass (ROE ≥ 15% through the cycle and retained test ≥ 20c):** PGR, RLI, KNSL, PLMR, SKWD, HG; brokers MRSH,
  ERIE, CRVL; life PRI (full study Dec 25, 2026: ~17c without the 2023 accounting lift, so just short); mortgage NMIH. Near: ACGL (15.8% over ten years without the tax credit, 13% normal; 14c on normal profit), ALL (volatile), WRB (history broken by splits), AFG, ESNT, MTG.
- **Fail retained test:** CB (15c), TRV (16c), MKL (14c), EG (8c), most life insurers (MET 0c, PRU -5c, UNM 2c, PFG 3c,
  CNO 5c, AFL 8c, GL 12c), title FAF (12c), mortgage MTG (3c, buybacks at book).
- **Low returns:** AIG (10-yr ROE 3%), AXS (7%), EG (10%), HIG (11%), MCY, SAFT, CNO.

### Chinese online insurance brokers (added 2026-12-24, RMB m, FY2025 20-Fs)

| Ticker | Revenue | Growth | Net margin | Operating cash ÷ profit | Marketing ÷ revenue | Service fees ÷ revenue | P/E TTM | Call |
|---|---|---|---|---|---|---|---|---|
| YB | 4,373 | +33% | 30% | 114% | 51% | 67% | 2.6 | Too hard, reference $16.64 |
| WDH | 3,978 | +43% | 14% | 43% | 28% (45% in 9M 2026) | 25% (37% in Q3 2026) | 4.6 | Too hard, reference $0.77 |
| HUIZ | 1,582 | +27% | 0.2% | n/m | 14% | small | 5.2 | Too hard |

These bear no underwriting risk. All depend on bought internet traffic and on fees from insurers, and share one risk: the Chinese regulator
bans commissions disguised as technical service fees (notices of 30 Sep 2025 and 19 Aug 2026; expense rules from 1 Jan 2027), on top of
online marketing rules (30 Sep 2026) and a draft on online insurance. Look at the group again after the first half of 2027.

## 4. Deep dives (2026-12-18, lean)

Big companies first to learn the industry, then the small and mid-size growers.

| Ticker | Type | Intrinsic | Buy price | Price 2026-12-17 | Expected return at price | Margin | Note |
|---|---|---|---|---|---|---|---|
| PGR | P&C auto | $223 | **$156** | $225.81 | 11.4% | 30% | Best franchise; priced for peak margins |
| CB | P&C global | $306 | **$214** | $352.82 | 7.6% | 25% | ROE only 13-16% |
| TRV | P&C commercial | $242 | **$170** | $377.51 | 1.3% | 30% | TTM EPS double normal |
| ACGL | Specialty + reinsurance + mortgage | $93 | **$64** | $103.32 (Dec 24) | 7.8% | 30% | Full deep dive 2026-12-25 (was $86): normal ROE 13%, not 15%; preferred out of book |
| RLI | Specialty | $39 | **$28** | $61.85 (Dec 29) | about 8% | 30% | Full study 2026-12-30 (was $54): 30 years of underwriting profit, but property is 30% of premiums and 83% of 2025 insurance profit; equity about $16 a share after December's $3.18 |
| NMIH | Mortgage | $42 | **$27** | $37.87 (Dec 29) | about 10.7% | 35% | Full study 2026-12-30 (was $46): fewest defaults of six, never through a housing bust; normal about $4.00 a share, not $5.10 |
| ESNT | Mortgage | $57 | **$40** | $64.86 (Dec 29) | about 9% | 30% | Full study 2026-12-30 (was $80): sturdiest of six in the bust test, but its 2022-24 loans cost more than NMI's; normal about $5.70 a share, not $7.32 |
| KNSL | E&S | $352 | **$247** | $403.56 | 15.9% | 30% | **Best grower** |
| PLMR | Earthquake / specialty | $131 | **$79** | $167.52 | 9.5% | 40% | Quake concentration |
| MRSH | Broker | $142 | **$83** | $205.65 | 3.3% | 25% | EV/OE 23.7x |
| AJG | Broker | $108 | **$56** | $275.30 | -5.5% | 30% | EV/OE 36x; retained 5c |
| BRO | Broker | $50 | **$25** | $71.37 | 3.3% | 30% | Organic growth 1.2% |

All Watch. Rule: buy the one that falls furthest below its buy price. ACGL is no longer the closest (buy cut to $63.97 on 2026-12-25); KNSL is next.

- **2026-12-30 (ESNT full study):** same test as NMIH. A repeat of 2006-07 leaves ESNT about 101% of its equity and NMIH 86%; the Fannie/Freddie capital rule bites at about 10% of loans in default for ESNT and 5.5% for NMIH. Claims to date on loans of 2022 / 2023 / 2024, % of premiums: ESNT 21 / 26 / 27, NMIH 18 / 17 / 17. Price against a normal year with a bust in it: ESNT 11.4 times, NMIH 9.5. ESNT also moves into Lloyd's and casualty reinsurance (about $320M of premium in 2026). Buy $40.21, see `ESNT/research.md`.
- **2026-12-30 (NMIH full study):** six mortgage insurers side by side. Claims without gains from old reserves, nine months 2026: NMIH 23% of premiums, MGIC 23%, Radian 24%, Arch about 24%, Essent and Enact about 32%. Equity per $100 insured: Essent $2.22, Enact 1.89, Radian 1.63, MGIC 1.58, NMIH 1.18. Loans of 2022-24 are the first without a jump in home prices behind them. In 2007-12 MGIC lost 123% of its starting equity and Radian 94%; three insurers stopped. **MTG, RDN and ACT still use the short Dec 22 method (12% return, no charge for a bust), so their buy prices may be too high;** the test to reuse is `NMIH/data/stress_2026-12-30.py`. NMIH: buy $27.31, see `NMIH/research.md`.
- **2026-12-30 (RLI full study):** specialty insurers now live on property. RLI's property combined was 57 in 2025 against 87 over ten years; its casualty, 60% of premiums, costs 102-104 before old-claim gains. Property prices fall 15-20%, umbrella and truck prices rise. Combined 2022-24: Kinsale 77, Arch 81, RLI 86, Berkley 90, Markel 95. Test for any insurer with several lines: work out each line's own normal combined ratio, and take special dividends paid after the last report out of book value. Umbrella claims of 2023 already stand above the first estimate at RLI; check the same table at Kinsale, Berkley and Skyward. RLI: buy $27.62, see `RLI/research.md`.
- **2026-12-29 (AMSF full study):** workers' comp prices fall about 5% a year into 2027 while costs per claim rise 4%; new claims alone cost 102% of premiums in 2025 (NCCI), hidden by about 10 points of old-claim releases. AMSF and EIG were level on new claims alone in 2024 (102 and 100). Test for any insurer: in the 10-K claims table add up "IBNR plus expected development" over ten years and follow it; AMSF went from +$99M to -$19M. AMSF: buy $10.84, see `AMSF/research.md`.
- **2026-12-29 (FNF full study):** title insurers side by side, average before-tax title margin 2015-25: FNF 14.9%, FAF 11.8%, ORI 8.3%, STC 7.6%. Interest was 27% of FNF's 2025 title profit and 70% of FAF's, so test each on normal short-term rates. FNF: buy $34.73, see `FNF/research.md`.
- **2026-12-25 (ACGL deep dive):** the other rows still use the lean Dec 18 method: ROE near recent hard-market levels, plus a growth stage, plus book value from Webull that can include preferred stock. Check each for the same three faults before calling it close. For reinsurers, look at 2013-17: ACGL, one of the best, earned only 5.7-11.7% then.

**Watch not now:** ALL, WRB, CINF, AFG, MKL, SKWD, HG, ERIE, CRVL, WTW, AON (negative-to-thin equity), RYAN, PRI, AFL, GL,
FNF, FAF, ORI, AIZ. **Mortgage insurers ESNT, MTG, RDN, NMIH** trade at ~1.0x book with ROE 14-19%: cheapest group on
paper; next candidates for a deep dive (risk: US house prices, credit cycle).

**Too hard:** life insurers with opaque, long-dated balance sheets and failed retained tests (MET, PRU, CRBG, LNC, BHF, JXN,
GNW, EQH, FG, VOYA, CNO, UNM); AIG (decade of restructuring, ROE 3%); Florida/California homeowner cat writers (HCI, UVE,
HRTG, SLDE, AII, ACIC, MCY); loss-making insurtechs (LMND, ROOT, HIPO, GSHD negative equity); MBIA (MBI); AGO (guarantees
bonds; a 40% write-off proposed at Thames Water could cost ~3 years of normal profit, buybacks nearly stopped; reference $31.96,
see `AGO/research.md`).

## 5. Method notes

- Insurers valued with `type: financial` two-stage model: eps_normalized = normal ROE x today's book value per share, grows
  at `growth_1_5`, pays out what growth doesn't need. Normal ROE = between the 10-yr average and the worst year, never the
  2024-26 peak. Exit P/B ≈ 13-15x year-5 earnings.
- Brokers valued on EV / owner earnings before interest (all debt in EV): operating income + deal amortisation, taxed 25%,
  less a third of the 10-yr average acquisition spend; organic growth only. Fiduciary cash excluded. Broker owner earnings
  for 2026 are estimates scaling FY2025 for deals that closed in 2025 (TODO: refresh after FY2026 10-Ks, Feb 2027).

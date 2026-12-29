# Industry: Managed care, providers and distributors (healthcare services)

> **Rule change 2026-12-29:** the owner dropped the old 20%-a-year return test. Buy price is now fair value less the margin of safety, so buy prices here that rest on the old test are history. Current ones: `portfolio/watchlist.md`. <!-- buy-price-rule-2026-12-29 -->

Wind: neutral  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-18
Valuation type: Operating (EV / owner earnings); insurers also checked on ROE (start-of-year equity)

Claude Doc (same text, easier to read): https://claude.ai/artifact/DyV6mAFiJ7Wc6EpdoHZbwV

Duet, 2026-12-18. Wind: **neutral** (confirmed). Scope: health insurers (managed care), pharmacy benefit managers, drug distributors, hospitals, rehab and nursing homes, home care, dialysis, and the two big labs (Quest, Labcorp, listed under life_science_tools in this repo). Medical device makers are left out (done in medical_devices).

Numbers: Webull financial data (diluted GAAP earnings per share, book value per share), prices are the Dec 17, 2026 close from Webull. SEC data was not used here, so the deep dives should check key lines in the 10-K. Labels: [Fact] with source, [Inference] ours, [Reference] news, not checked in filings.

## 1. The short version

- This is a huge, steady-demand industry (people need care in good times and bad, and the population is ageing), but **the government sets a large part of the prices**. Medicare, Medicaid and the ACA exchanges decide what many of these companies get paid, and they can change the rules every year. That is why the industry is neutral, not tailwind.
- The best businesses here are the ones with **scale that is hard to copy and a small, steady cut of a very large flow of money**: drug distributors (McKesson), the biggest hospital chain in its local markets (HCA), and local operators that are better run than everyone else (Ensign in nursing homes, Encompass in rehab hospitals).
- 2025–2026 was a bad stretch for insurers (medical costs ran far above plan in Medicare Advantage and Medicaid) and a mixed one for hospitals (ACA subsidies expired, so more uninsured patients). Some prices have fallen a lot, but **only Universal Health Services and DaVita are within about 30% of a rough buy price**, and both carry real risks.

## 2. How each part makes money

**Health insurers (UnitedHealth, Elevance, Cigna, Humana, Centene, Molina, CVS/Aetna).** They collect a fixed premium per member (from employers, or from the government for Medicare Advantage and Medicaid) and pay the members' medical bills. They keep the difference: usually 85–90 cents of each premium dollar goes to care (the "medical cost ratio"), and the profit margin is only 3–6% of revenue [Fact: Webull net margins UNH 2.7–6.2%, ELV 2.8–4.4%, CI 1.4–5.3%, 2020–2025]. Because the margin is so thin, a 2-point jump in medical costs can wipe out a year's profit growth, which is what happened in 2024–2025. Advantage: size (better prices from doctors and hospitals), data, and owning other parts of the chain. UnitedHealth owns Optum (doctors, data, PBM); Cigna owns Express Scripts; CVS owns Aetna and Caremark.

**Pharmacy benefit managers (Express Scripts in Cigna, Optum Rx in UnitedHealth, Caremark in CVS).** They run drug plans for employers and insurers: negotiate rebates with drug makers, set up pharmacy networks, process claims. They earn fees and keep part of the rebates and price spreads. Three firms handle about 80% of US prescriptions [Reference: KFF]. Advantage: scale. Risk: politics. Congress passed PBM reform in the spending law of Feb 3, 2026 (Part D pay rules start Jan 1, 2028), and Express Scripts and Caremark settled the FTC insulin case in 2026 with changes to pricing and rebates; Optum Rx's deal is expected to follow [Reference: Mintz PBM update, Fall 2026]. Profits from rebates and spreads are likely to shrink over time [Inference].

**Drug distributors (McKesson, Cencora, Cardinal Health).** They buy drugs from makers and deliver them to pharmacies, hospitals and clinics every day. They keep only about 1% of revenue as profit, but they need very little capital (suppliers fund the inventory), so returns on the money invested are very high [Fact: Webull net margins MCK 0.9–1.2%, COR 0.5–1.0%]. Three firms have over 90% of the market [Reference]. Advantage: scale and logistics nobody can rebuild. Specialty drugs and GLP-1 weight-loss drugs push volumes up. Risk: opioid settlements (being paid over about 18 years), drug-price laws, and big customers (CVS, Walgreens) moving business. Their book value is near zero or negative because of buybacks and opioid charges, so ROE is not useful; owner earnings are.

**Hospitals (HCA, Universal Health Services, Tenet, Community Health).** They get paid per stay or procedure: well by employer insurance, less by Medicare, least by Medicaid, and often not at all by the uninsured. Profit depends on the patient mix. Advantage: being the biggest system in a city (HCA's strategy), which gives better prices from insurers and keeps doctors loyal. Risks: Medicaid cuts in the 2025 tax law, ending of the extra ACA subsidies (HCA cut its 2026 profit guide to $6.3–6.7B in July 2026, partly from patients losing ACA coverage [Reference: Healthcare Dive, July 14, 2026]), state "supplemental" Medicaid payments that the 2025 law starts to cut back from 2028 [Reference], labor costs, and lawsuits.

**Rehab hospitals, nursing homes and home care (Encompass, Ensign, Addus, National HealthCare, PACS, Pennant).** Paid mostly by Medicare and Medicaid per day or per visit. Margins are modest, so the winners are the operators who run each building better than local rivals. Ensign buys struggling nursing homes and fixes them; Encompass builds rehab hospitals where demand is growing. Demand grows with the number of people over 80, which rises fast this decade [Inference]. Risk: Medicaid rates, staffing rules, fraud probes (PACS).

**Dialysis (DaVita, Fresenius).** Kidney-failure patients need treatment three times a week; Medicare pays a fixed rate per treatment, private insurers pay much more, and nearly all profit comes from the privately insured minority [Reference]. Two firms do most US dialysis. Risk: patient numbers have been flat to falling (more deaths since COVID, and GLP-1 drugs may slow kidney disease over time), and laws on how private plans pay.

**Labs (Quest, Labcorp).** Paid per test by insurers and Medicare. Two big national players with route networks and hospital outreach deals. Steady but slow; Medicare lab fee cuts (PAMA) have been delayed year after year. Labcorp also runs drug-trial services.

## 3. What makes a lasting advantage here

1. **Local scale**, not just national size: being number 1 or 2 in a city (HCA hospitals, Ensign clusters).
2. **Low-cost, very large networks** that would cost a fortune to copy (distributors, PBMs, labs).
3. **Operator culture** that keeps improving each site (Ensign, Encompass).
4. **Not depending on one government program.** A company with mostly Medicaid revenue can lose a lot in one budget.

## 4. Main risks across the industry

- **Government payment rules** (Medicare Advantage rates and risk scoring, Medicaid cuts, ACA subsidies, PBM reform). These can change every year.
- **Investigations and lawsuits.** UnitedHealth won dismissal of the 15-year-old $2.1B Medicare Advantage overpayment case on Dec 14, 2026, but still faces other Justice Department scrutiny of its Medicare business [Reference: news of Dec 14, 2026]. Behavioral hospitals (UHS, Acadia) face large jury verdicts; PACS had accounting problems.
- **Medical cost spikes** for insurers (2024–2025 showed how fast profits can fall).
- **Debt.** Hospitals, dialysis and distributors use a lot of debt and buybacks; negative book values make ROE meaningless, so we value them on owner earnings.

## 5. Quick numbers (Webull, 2020–2025)

ROE uses start-of-year equity (EPS ÷ last year's book value per share). Rough return = earnings yield + growth we assume; "20% price" = ttm EPS ÷ (20% − growth). These are first-pass figures to rank the list, not buy prices. GAAP EPS understates Cigna, McKesson, Cencora and Labcorp (big amortization), so their gaps are a bit too large here.

| Ticker | Price Dec 17 | P/E (ttm) | ROE 2025 (start equity) | EPS 2020 → 2025 | Rough return now | Rough 20% price | Fall needed |
|---|---|---|---|---|---|---|---|
| UNH | $349.16 | 19.9 | 13% | 16.03 → 13.23 | ~10%/yr (deep dive) | $206 (deep dive 2026-12-19) | ~41% |
| CI | $253.76 | 11.2 | 15% | 22.96 → 22.18 | ~15% | ~$161 | ~36% |
| ELV | $366.95 | 15.6 | 14% | 17.98 → 25.21 | ~12% | ~$168 | ~54% |
| MCK | $1,030.89 | 26.5 | n/a (negative book) | FY21 −28.26 → FY26 38.37 | ~14% | ~$389 | ~62% |
| COR | $349.36 | 19.5 | n/a (tiny book) | FY21 7.39 → FY26 17.95 | ~14% | ~$163 | ~53% |
| HCA | $483.70 | 16.0 | n/a (negative book) | 10.93 → 28.33 | ~15% | ~$274 | ~43% |
| DGX | $271.33 | 27.1 | 14% | 10.48 → 8.74 | ~11% | ~$77 | ~72% |
| LH | $381.89 | 31.3 | 11% | 15.88 → 10.46 | ~11% | ~$102 | ~73% |
| UHS | $182.51 | 7.6 | 23% | 10.99 → 23.10 | ~18% | ~$159 | ~13% |
| DVA | $162.87 | 12.0 | n/a (negative book) | 6.31 → 9.84 | ~16% | $69 (deep dive 2026-12-18) | ~58% |
| ENSG | $194.11 | 28.9 | 18% | 3.06 → 5.84 | ~7%/yr (deep dive) | $101 (deep dive 2026-12-19) | ~48% |
| EHC | $126.56 | 19.8 | 27% | 2.85 → 5.53 | ~16% | ~$71 | ~44% |
| ADUS | $118.69 | 19.8 | 10% | 2.08 → 5.22 | ~16% | ~$67 | ~44% |
| CHE | $515.33 | 24.6 | 24% | 19.48 → 18.34 | ~9% | ~$139 | ~73% |
| CVS | $78.27 | 9.1 | 9% | n/a | ~15% | ~$54 | ~31% |
| OPCH | $31.45 | 22.6 | 15% | −0.04 → 1.27 | ~14% | ~$14 | ~56% |

## 6. The 10 picks for deep dives (in order)

Big quality names first, to learn how the industry works, then small and mid-size growth names.

1. **UNH, UnitedHealth.** The largest and most complete company in US healthcare (insurance plus Optum). Profits fell from $23.86 to $13.23 a share (2023 to 2025) on cost spikes; the question is how much comes back and what the open probes cost. Price needs a ~58% fall on today's earnings, less if earnings recover.
2. **CI, Cigna.** Cheapest big name (P/E ~11). Most profit now from Express Scripts and its specialty pharmacy, little Medicare Advantage exposure after selling it to HCSC. Risk: PBM reform. Needs ~36% fall on GAAP earnings (less on adjusted).
3. **MCK, McKesson.** Best drug distributor: steady, very high return on invested money, shares cut by buybacks, growing in cancer and specialty care. Priced richly; needs ~62% fall.
4. **HCA, HCA Healthcare.** Best hospital operator, number 1 or 2 in most of its cities, EPS up 2.6x since 2020. ACA subsidy loss and Medicaid cuts are the near-term hit. Needs ~43% fall.
5. **DGX, Quest Diagnostics.** Steadiest of the two labs, simple business, low debt. Slow growth; priced high (needs ~72% fall). In the list to understand labs; Labcorp later.
6. **UHS, Universal Health Services.** Closest to a buy price (P/E 7.6, rough return ~18%/yr, needs ~13% fall). But part of the recent profit jump comes from state supplemental Medicaid payments that the 2025 law cuts back from 2028, the behavioral hospitals carry large lawsuit verdicts, and the founding family controls the votes. The deep dive must normalise earnings.
7. **DVA, DaVita.** Berkshire Hathaway owns about 45% [Reference]. P/E 12; share count shrinking fast from buybacks. Needs ~31% fall. Risks: flat patient numbers, heavy debt, negative book value.
8. **ENSG, Ensign Group.** The best small/mid compounder in the industry: EPS up from $3.06 to $5.84 (2020–2025), ROE 15–23% every year, little debt outside leases, owns its real estate. Needs ~51% fall on ttm EPS; a high grower may justify a bit less.
9. **EHC, Encompass Health.** Largest inpatient rehab hospital chain, ROE 27% in 2025, EPS doubled since 2022, Medicare-heavy but steady rules. Needs ~44% fall.
10. **ADUS, Addus HomeCare.** Small home-care company, EPS up 2.5x since 2020, low debt. ROE only ~10% because of acquisition goodwill, and most revenue is Medicaid (the risk). Needs ~44% fall.

**Watch not now:** ELV (steady, EPS flat at about $25 since 2021, after UNH and CI), COR and CAH (after MCK), LH (after DGX; deep dive done 2026-12-21: Watch, buy $132 vs $380.49, ~1%/yr, see `LH/research.md`), CHE (Chemed: VITAS hospice plus Roto-Rooter, EPS flat 5 years), OPCH, NHC, USPH, PGNY, CON, HSIC, THC (cheap on gains from hospital sales, heavy debt).

**Too hard:** HUM (Medicare Advantage only, star ratings swings, P/E 42), CNC and MOH (Medicaid/ACA losses), OSCR, ALHC, CLOV, AGL (losses), CVS (retail decline, Aetna swings, heavy debt; cheap but too many moving parts), PACS (accounting problems, probes [Reference]), ACHC (federal probe of admissions, big losses), CYH (debt), BKD, SGRY, TDOC, HIMS (depends on copied GLP-1 drugs, legal risk).

## 7. Sources

- Webull financial indicators and snapshots (pulled 2026-12-18).
- UnitedHealth case dismissal, Dec 14, 2026: https://stockanalysis.com/news/unitedhealth-wins-dismissal-doj-medicare-fraud-case/
- HCA guidance cut, July 14, 2026: https://www.healthcaredive.com/news/hca-cuts-2026-earnings-ACA-coverage-losses/825147/
- PBM reform and FTC settlements, Fall 2026: https://www.mintz.com/insights-center/viewpoints/2026-10-01-pbm-policy-and-legislative-update-fall-2026

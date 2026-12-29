# Industry: Pharma and biotech

Wind: neutral  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-21
Valuation type: Operating (EV / owner earnings)

> **Verdict: neutral confirmed.** Ageing populations and new drug classes (obesity, long-acting HIV, gene editing) keep demand
> growing, but every drug is a wasting asset (patents), and since 2022 US prices are under political pressure: Medicare price
> talks (Inflation Reduction Act), the 2025 most-favoured-nation (MFN) deals with the White House, and tariff threats.
> Most companies are **Too hard** by rule 2. The ones worth owning have either many products (JNJ, ABBV), a lifelong
> franchise (GILD in HIV, VRTX in cystic fibrosis), or no US price law at all (animal health: ZTS, IDXX).
> Lean study by US_Market (queue row 68), 2026-12-21. Labels: [Fact] filings/SEC data · [Inference] ours · [Reference] third party.

## 1. Industry economics

- **How it makes money:** patents give 10-13 years of effective monopoly on each drug; gross margins 70-98%; most cost is R&D
  (15-30% of sales) and selling. After patent expiry, small-molecule sales fall ~80-90% within 1-2 years, biologics ~50-70% over
  3-5 years. [Inference] So a drug maker is a melting ice cube that must keep refilling: own R&D or buying biotechs.
- **Buying pipeline is a real, recurring cost.** [Fact, SEC data] 10-year average acquisitions: JNJ $10.4B/yr, PFE $10.4B, BMY
  $7.4B, ABBV $5.9B, GILD $5.1B + $1.2B bought-in R&D, AMGN $4.7B. [Inference] We deduct a third of that every year from owner
  earnings (same rule as brokers), and we ignore "adjusted EPS" that hides the cost.
- **Cyclicality:** low. Drug demand doesn't care about recessions; animal health is mildly cyclical (vet visits fell 2024-26).
- **Policy (the key risk):** [Reference] Medicare negotiated prices started Jan 2026 for the first 10 drugs (Eliquis, Jardiance,
  Xarelto, Januvia, Enbrel, Imbruvica, Stelara ...), 15 more in 2027; in late 2025 most big companies signed MFN deals (lower
  Medicaid and cash prices via TrumpRx, US factory pledges) in exchange for tariff relief. [Inference] Net effect: US price growth
  ends; volume and new drugs have to carry growth.
- **Patent cliff 2026-2030:** [Reference] ~$200-300B of industry sales lose exclusivity: Keytruda (MRK, 2028), Eliquis (BMY/PFE,
  2028), Opdivo (BMY, 2028), Darzalex (JNJ, ~2029), Ibrance, Xtandi, Ocrevus. BMY and PFE face the steepest falls (PFE has
  guided to lower 2027 sales [Reference, Fierce Pharma]).
- **Wind for 10 years:** neutral. Tailwind for obesity (LLY), HIV prevention (GILD), animal health (ZTS, IDXX: pet humanisation,
  no price law); headwind for companies living on one old blockbuster.

## 2. Key metrics

Sales by drug and patent expiry; share of sales from drugs launched in the last 5 years; deal spending vs owner earnings;
op. margin with deal amortisation and bought-in R&D added back (but a deal allowance deducted); litigation (talc, opioids, IRS).

## 3. Peer table

USD millions (latest fiscal year, mostly FY2025); ratios 5-year averages. ROE uses beginning-of-year equity. Source: SEC EDGAR
companyfacts pulled 2026-12-21 by `data/peer_metrics.py` (`data/peer_metrics_2026-12-21.csv`, yearly rows in
`data/yearly_2026-12-21.csv`). *Op. margin adj. = operating income + deal amortisation + bought-in R&D, over revenue.
Biotechs with few profit years show odd ratios (n/m). Foreign filers (NVO, AZN, NVS, SNY, GSK, ...) are not in SEC XBRL data.

| Ticker | Revenue FY | Net income FY | Gross margin 5y | Op. margin 5y adj.* | ROE 5y (start eq.) | $ per $1 kept, per share 5y | Revenue growth 5y | EPS growth 5y | FCF / NI 5y | SBC / revenue | Net debt / EBITDA |
|---|---|---|---|---|---|---|---|---|---|---|---|
| JNJ | 94,193 | 26,804 | 69% | 30% | 32% | 0.25 | 3% | 15% | 0.82 | 1% | 0.88 |
| LLY | 65,179 | 20,640 | 80% | 32% | 92% | 0.55 | 22% | 28% | 0.93 | 1% | 1.23 |
| MRK | 65,011 | 18,254 | 74% | 30% | 35% | 0.44 | 9% | 21% | 0.99 | 1% | 1.37 |
| PFE | 62,579 | 7,771 | 66% | 28% | 19% | -0.06 | 8% | -4% | 1.12 | 1% | 3.25 |
| ABBV | 61,160 | 4,226 | 68% | 39% | 72% |  | 6% | -3% | 2.83 | 2% | 3.93 |
| BMY | 48,194 | 7,054 | 75% | 32% | 15% |  | 3% |  | 3.42 | 1% | 2.41 |
| AMGN | 36,751 | 7,711 | 69% | 39% | 108% | 0.14 | 8% | 3% | 1.39 | 1% | 3.19 |
| GILD | 29,443 | 8,510 | 78% | 35% | 26% | 1.31 | 4% | 132% | 1.82 | 3% | 1.67 |
| REGN | 14,343 | 4,505 | 0% | 37% | 29% | 0.05 | 11% | 6% | 0.89 | 7% | -1.61 |
| VRTX | 12,001 | 3,953 | 87% | 33% | 21% | 0.10 | 14% | 8% | 0.95 | 6% |  |
| BIIB | 9,891 | 1,293 | 77% | 19% | 14% | -0.27 | -6% | -19% | 1.22 | 3% | 0.95 |
| ZTS | 9,467 | 2,673 | 71% | 39% | 52% | 0.15 | 7% | 12% | 0.79 | 1% | 1.68 |
| IDXX | 4,304 | 1,059 | 60% | 30% | 96% | 0.13 | 10% | 14% | 0.87 | 1% | 0.18 |
| TEVA | 17,258 | 1,410 | 49% | 6% | -4% |  | 1% |  | -1.43 | 1% | 4.19 |
| VTRS | 14,300 | -3,515 | 37% | 15% | -3% |  | 4% |  | -3.53 | 1% | 96.53 |
| OGN | 6,216 | 187 | 59% | 24% | -269% | -0.62 | -1% | -39% | 1.03 | 1% | 7.44 |
| ALNY | 3,714 | 314 | 84% | -15% | 119% |  | 50% |  | 0.36 | 9% |  |
| BMRN | 3,221 | 349 | 77% | 11% | 4% | -0.51 | 12% | -17% | 1.51 | 6% | -1.96 |
| UTHR | 3,183 | 1,335 | 90% | 47% | 19% | 0.17 | 16% | 19% | 0.85 | 5% |  |
| NBIX | 2,860 | 479 | 98% | 19% | 14% | 0.04 | 22% | 2% | 1.69 | 8% |  |
| EXEL | 2,320 | 783 | 96% | 24% | 17% | 0.38 | 19% | 51% | 1.31 | 5% |  |
| RPRX | 2,378 | 771 | 0% | 53% | 7% | 0.11 | 2% | 6% | 3.62 | 12% | 5.32 |
| JAZZ | 4,268 | -356 | 0% | 21% | 1% |  | 13% |  | 87.85 | 7% | -10.21 |
| HALO | 1,397 | 317 | 82% | 50% | 230% | 0.13 | 39% | 23% | 1.23 | 4% | 4.18 |
| CORT | 761 | 100 | 98% | 20% | 22% | -0.01 | 17% | -1% | 1.34 | 11% |  |
| ELAN | 4,715 | -232 | 56% | 8% | -4% |  | 8% |  | -0.84 | 1% | 7.61 |
| ACAD | 1,072 | 391 | 94% | -3% | 5% | 4.54 | 19% |  | 0.22 | 5% |  |
| SUPN | 1,239 | 210 | 82% | 4% | 258% |  | 7% |  | -4.33 | 2% | 0.46 |
| LNTH | 1,542 | 234 | 59% | 23% | 25% | 0.31 | 35% |  | 1.43 | 6% | 0.55 |
| ADMA | 510 | 147 | 45% | 18% | 8% | 2.60 | 65% |  | -0.32 | 4% | -0.08 |
| ANIP | 883 | 78 | 0% | 15% | -3% |  | 33% |  | -24.36 | 4% | 0.12 |
| HRMY | 868 | 159 | 79% | 31% | 44% | 0.35 | 40% |  | 1.58 | 5% |  |
| TGTX | 616 | 447 | 87% | -32% | 15% |  | 427% |  | 6.42 | 10% | 0.37 |
| KRYS | 389 | 205 | 0% | -13% | -2% | 5.31 |  |  | -0.65 | 14% |  |
| PAHC | 1,518 | 100 | 31% | 10% | 18% | 0.33 | 13% | 13% | 0.23 | 0% | 2.67 |
| COLL | 781 | 63 | 56% | 43% | 23% | 0.16 | 20% | 18% | 4.54 | 5% |  |
| LGND | 268 | 124 | 0% | 18% | 5% | 0.62 | 10% |  | 1.94 | 17% |  |
| PBH | 1,089 | 190 | 56% | 25% | 10% | 0.04 | 3% | 4% | 1.63 | 1% | 2.73 |
| AMPH | 720 | 98 | 50% | 26% | 20% | 0.19 | 16% | 132% | 1.05 | 4% | 1.97 |

## 4. What we learn

- [Inference] **Big, diversified, honest** beats "cheap": PFE (P/E low, yield 6.6%) and BMY (12x) look cheap because 2027-30 sales
  will fall; we can't say what they'll earn in 2031 → Too hard.
- [Fact] Retained earnings test: JNJ 25c, LLY 55c, MRK 44c per share pass; AMGN 14c, VRTX 10c, ZTS 15c, IDXX 13c fail - the
  last three mostly because of buybacks at high prices or idle cash, not bad businesses.
- [Inference] Animal health is the best corner for our rules: no Medicare law, loyal vets, ROE 50-60%. ZTS fell ~38% in 2026
  on weaker vet visits and is the only big name near a buy price. **Corrected 2026-12-25 (full study):** rivals took share too, the buy price is
  now $36.76, and it is no longer near.
- [Inference] Small/mid profitable biotechs (NBIX, EXEL, HALO, CORT, TGTX, ADMA, KRYS, ACAD) mostly have 1-2 drugs and few profit
  years: Watch not now at best.

## 5. Decisions (deep dives 2026-12-21, prices = Webull close 2026-12-18)

| Ticker | Price | Buy price | Intrinsic | EV/OE | Exp. return/yr | Note |
|---|---|---|---|---|---|---|
| ZTS | 84.35 (Dec 24) | **36.76** | 62 | 16.8x | ~4% | Full deep dive Dec 25: US pet sales -10% in 2026, rivals taking share, main patents end 2030-33 |
| UTHR | 561.23 | **334** | 514 | 19x | ~5% | PAH niche, Yutrepia competition |
| VRTX | 524.96 | **233** | 333 | 33x | ~2% | CF monopoly |
| ABBV | 285.17 | **113** | 216 | 22x | ~1.5% | Humira replaced |
| LLY | 1,315.00 | **534** | 947 | 40x | ~0% | best business, priced for it |
| GILD | 156.56 | **56** | 107 | 23x | ~-1% | HIV franchise |
| IDXX | 710.73 | **232** | 310 | 47x | ~-1% | wonderful, too dear |
| JNJ | 254.11 | **93** | 154 | 26x | ~-2% | talc tail |
| AMGN | 475.54 | **132** | 274 | 24.5x | ~-3% | biosimilars, IRS dispute |
| MRK | 136.02 | **33** | 72 | 25x | ~-6% | Keytruda 2028; near Too hard |

- **Too hard:** PFE, BMY (patent cliffs 2026-28, falling sales), BIIB (Alzheimer's bets, MS decline), TEVA, VTRS, OGN, PRGO,
  BHC, ELAN, JAZZ (losses, debt or generics price wars), MRNA (losses), all pre-revenue biotech (rule 2). ANIP since 2026-12-29
  (one ACTH drug that insurers doubt, plus the debt-funded Egetis purchase; `ANIP/research.md`).
- **Watch not now:** REGN (Eylea biosimilars, Dupixent strong), NBIX, EXEL, HALO (royalties, negative equity), RPRX (royalty
  model, Up-C), CORT, ADMA, PAHC, PBH, AMPH, LNTH, HRMY, ACAD, TGTX, KRYS, LGND.

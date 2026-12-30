# Banks compared on long-term ROA

Updated: 2026-12-29 (US_Market). Rule from Murphy, 2026-12-28: judge a bank on **ROA, not ROE**, compare it with other banks,
and check that it keeps a good ROA over time. How to use it: `methodology/06_banks.md`, gate 2.

## Result

- **295 studied banks; 256 have a long enough record to judge.** The middle bank earns 1.08% on assets in a middle year; the best quarter earns 1.28% or more.
- **Strong 57 · Uneven 16 · Average 86 · Weak 97** · too short to judge 34 · not comparable 5.
- **US_Market studies (9): one decision and one price changed.** BAC: Watch → **Rejected** (last of the 14 US banks over $100B). FBNC: buy price
  **$33.10 → $25.86**, because the old one needed 1.43% on assets and the bank has averaged 1.10%. JPM, FFIN: Strong. PNC, WFC, CFR, BANR, FBK: Average; buy prices unchanged, since
  each rests on an ROA no more than 10% above what the bank has kept.
- **Duet studies: nothing changed here.** Two lists for Duet are below.

## For Duet: Watch names that are Weak on ROA (91)

**Murphy decided on 2026-12-29: Duet checks each one, no mass rejection.** For each bank: has something lasting changed that will lift ROA to 1% or more? If the
write-up can show it, keep Watch; if not, Rejected. They stay on Watch until checked. Queue row: `BANK-ROA-2`.
ASB, ASRV, AUB, AUBN, BBT, BBVA, BCML, BFST, BHB, BKU, BMO, BMRC, BNS, BOTJ, BPOP, BWFG, CBAN, CBFV, CCBG, CFBK, CFFN, CFG, CHMG, CLBK, CM, CNOB, COFS, CPF, CUBI, CZWI, DCOM, EBC, EQBK, FCCO, FISI, FMBM, FNRN, FRAF, FUNC, FUSB, FXNC, HFBL, HSBC, HTB, ING, ISBA, ISTR, KB, KEY, LOB, LYG, MCB, MCHB, MFG, MGYR, MPB, MSBI, MUFG, MYFW, NWBI, NWG, OBMT, OCFC, ORRF, OVBC, PEBK, PGC, PROV, QNBC, RBKB, RMBI, RVSB, RY, SAN, SBCF, SFBC, SFST, SHBI, SHG, SMBK, SMFG, TFSL, TRMK, TRST, UBS, UMBF, VLY, WF, WNEB, WSBC, ZION

## For Duet: buy prices that need a higher ROA than the bank has kept (61)

The normal profit in the valuation ÷ latest total assets is more than 10% above both the middle year and the ten-year average. It may still be right (a merger,
bonds sold at a loss, higher rates), but the study should say why. Numbers in `data/roa_summary.csv`, column `roa_in_valuation`.
ABCB, ACNB, ASRV, AUB, BBT, BHB, BWFG, BY, CBAN, CCBG, CHMG, CLBK, CMTV, CVBF, CZWI, EBC, EQBK, ESQ, FCAP, FCCO, FISI, FNRN, FUNC, FUSB, FXNC, GABC, HOMB, HTB, HWC, IBOC, ISBA, ISTR, MCB, MCHB, MGYR, MPB, NBTB, NIC, ORRF, OSBC, OVLY, PEBK, PEBO, PRK, QCRH, QNBC, RBCAA, RBKB, RRBI, SHBI, SRCE, STBA, SYBT, TCBK, TOWN, UBSI, UMBF, UNTY, VABK, WABC, WCCB

## How it was measured

- **ROA** = net income before preferred dividends ÷ average of opening and closing total assets, fiscal years 2016-2025 [Fact: SEC structured data from
  10-K, 20-F and 40-F filings; code in `data/roa_history.py`]. Checked against the ratio printed in the FY2025 10-K: BAC 0.89% (ours 0.91%, they use daily
  averages), FBNC 0.89% (0.90%), CFR 1.24%.
- **Middle year** = median of the ten years. "2026 so far" = the year to date, scaled to a full year; not used for the group.
- **Slipping** = the latest figure is more than a fifth below the bank's own middle year.
- The cut-offs are ours, chosen from how these banks are spread [Inference]. Several banks sit close to a line (BPOP, ZION, KEY, TRMK, AUB), so read the numbers, not only the word.
- **2008-10 is mostly missing**: SEC structured data starts around 2009-10. The 2010-15 column shows the slow years after the crisis. Check 2008-10 by hand before buying.
- Other sources: TOWN, IBN and WCCB from Webull's copy of the accounts; OZK and PFBC from FDIC call reports, bank level. HOMB, HWC, NWBI and SYBT use profit after preferred dividends in some years.
- PNFP is Pinnacle's own record before the Synovus merger. BANC is PacWest's record before 2023. FCNCA's 2023 holds the gain on buying Silicon Valley Bank; PNC's 2020 holds the sale of BlackRock.
- Several foreign banks have no 2025 figure in the SEC data, so their record stops at 2024. Foreign ROA is in local currency, and foreign accounting (IFRS) shows larger assets for banks with big trading books.
- Rank = place by middle year among judged banks of the same group. Prices are the last ones in the repo (mostly the December 28 close).

To refresh: `python3 industries/banks/data/roa_history.py` (downloads, about a minute), then `python3 industries/banks/data/roa_summary.py`.

<!-- TABLES -->

### Foreign

| Rank | Ticker | Long-term ROA | Middle year | ROA, 10-yr avg | Worst year | Years at 1%+ | 2023-25 avg | 2026 so far | 2010-15 avg | Status | Buy price | Price | Study by |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  | KSPI | n/c | 12.70% | 12.65% | 10.97% (2025) | 4 of 4 | 13.03% |  |  | watch | $74.35 | $89.20 | Duet |
|  | BMA | n/c | 6.98% | 6.04% | -0.34% (2018) | 7 of 8 | 7.12% |  |  | too hard |  | $60.13 | Duet |
|  | BBAR | n/c | 3.55% | 3.62% | -0.75% (2018) | 6 of 8 | 3.07% |  |  | too hard |  | $10.27 | Duet |
| 1 | BAP | Uneven | 2.27% | 1.96% | 0.16% (2020) | 8 of 9 | 2.18% |  |  | watch | $177.13 | $344.14 | Duet |
| 2 | BCH | Strong | 1.84% | 1.96% | 0.93% (2020) | 8 of 9 | 2.40% |  |  | watch | $20.48 | $37.30 | Duet |
| 3 | HDB | Strong | 1.78% | 1.79% | 1.46% (2025) | 10 of 10 | 1.79% |  | 1.53% | watch | $11.26 | $28.08 | Duet |
|  | IFS | Short | 1.71% | 1.55% | 0.48% (2020) | 6 of 7 | 1.32% |  |  | watch | $34.70 | $46.93 | Duet |
| 4 | ITUB | Strong | 1.56% | 1.48% | 0.82% (2020) | 8 of 9 | 1.48% |  |  | watch | $3.49 | $6.91 | Duet |
| 5 | AVAL | Uneven, slipping | 1.54% | 1.46% | 0.70% (2024) | 7 of 9 | 0.71% |  |  | watch | $1.95 | $3.30 | Duet |
| 6 | CIB | Uneven | 1.51% | 1.45% | 0.13% (2020) | 8 of 9 | 1.78% |  |  | watch | $56.70 | $81.21 | Duet |
| 7 | BSBR | Strong, slipping | 1.46% | 1.46% | 0.90% (2023) | 9 of 10 | 1.03% |  |  | watch | $2.46 | $4.79 | Duet |
| 8 | NTB | Strong | 1.44% | 1.41% | 1.03% (2020) | 10 of 10 | 1.61% |  |  | watch | $32.89 | $51.56 | Duet |
| 9 | BSAC | Strong | 1.34% | 1.32% | 0.85% (2023) | 9 of 10 | 1.20% |  |  | watch | $16.76 | $30.99 | Duet |
| 10 | BBD | Strong | 1.28% | 1.24% | 0.78% (2023) | 8 of 10 | 0.92% |  |  | watch | $1.57 | $2.51 | Duet |
| 11 | IBN | Average | 1.25% | 1.28% | 0.36% (2019) | 6 of 9 | 1.97% |  |  | watch | $16.46 | $37.10 | Duet |
| 12 | BLX | Average | 1.16% | 1.12% | 0.16% (2018) | 6 of 9 | 1.74% |  | 1.25% | watch | $34.81 | $49.76 | Duet |
| 13 | RY | Weak | 0.91% | 0.87% | 0.74% (2023) | 0 of 9 | 0.81% |  |  | watch | $95.82 | $182.86 | Duet |
| 14 | BBVA | Weak | 0.86% | 0.88% | 0.29% (2020) | 3 of 10 | 1.29% |  |  | watch | $12.15 | $23.25 | Duet |
| 15 | BNS | Weak | 0.80% | 0.73% | 0.54% (2023) | 0 of 9 | 0.55% |  |  | watch | $40.02 | $80.29 | Duet |
| 16 | CM | Weak | 0.78% | 0.74% | 0.53% (2023) | 0 of 9 | 0.67% |  |  | watch | $54.83 | $104.19 | Duet |
| 17 | SHG | Weak | 0.71% | 0.68% | 0.60% (2020) | 0 of 9 | 0.65% |  |  | watch | $43.46 | $63.74 | Duet |
| 18 | BMO | Weak | 0.71% | 0.70% | 0.36% (2023) | 1 of 9 | 0.50% |  |  | watch | $76.24 | $148.68 | Duet |
| 19 | ING | Weak | 0.68% | 0.71% | 0.25% (2020) | 1 of 10 | 0.61% |  |  | watch | $16.80 | $29.38 | Duet |
| 20 | KB | Weak | 0.66% | 0.66% | 0.57% (2022) | 0 of 9 | 0.66% |  |  | watch | $69.87 | $107.12 | Duet |
| 21 | SAN | Weak | 0.63% | 0.54% | -0.51% (2020) | 0 of 10 | 0.76% |  |  | watch | $6.75 | $11.38 | Duet |
| 22 | WF | Weak | 0.58% | 0.56% | 0.40% (2020) | 0 of 9 | 0.58% |  |  | watch | $42.41 | $67.64 | Duet |
| 23 | HSBC | Weak | 0.52% | 0.52% | 0.14% (2016) | 0 of 10 | 0.80% |  |  | watch | $40.71 | $78.22 | Duet |
| 24 | LYG | Weak | 0.50% | 0.46% | 0.16% (2020) | 0 of 10 | 0.55% |  |  | watch | $2.93 | $4.77 | Duet |
| 25 | UBS | Weak | 0.48% | 0.61% | 0.11% (2017) | 1 of 10 | 0.91% |  |  | watch | $19.95 | $44.20 | Duet |
| 26 | NWG | Weak | 0.45% | 0.34% | -0.65% (2016) | 0 of 10 | 0.72% |  |  | watch | $11.08 | $15.28 | Duet |
| 27 | SMFG | Weak | 0.33% | 0.30% | 0.11% (2020) | 0 of 9 | 0.29% |  |  | watch | $10.83 | $22.05 | Duet |
| 28 | BCS | Weak | 0.33% | 0.31% | -0.06% (2017) | 0 of 10 | 0.42% |  |  | too hard |  | $21.02 | Duet |
| 29 | MUFG | Weak | 0.26% | 0.22% | -0.02% (2022) | 0 of 10 | 0.25% |  | 0.39% | watch | $8.75 | $18.99 | Duet |
| 30 | MFG | Weak | 0.20% | 0.18% | -0.05% (2022) | 0 of 10 | 0.19% |  | 0.42% | watch | $4.00 | $9.36 | Duet |
|  | INTR | Short | 0.15% | 0.40% | -0.19% (2021) | 1 of 5 | 1.04% |  |  | too hard |  | $4.07 | Duet |
|  | SUPV | n/c | -1.30% | -0.10% | -3.00% (2018) | 3 of 8 | 2.86% |  |  | too hard |  | $5.61 | Duet |

### No filed record

| Rank | Ticker | Long-term ROA | Middle year | ROA, 10-yr avg | Worst year | Years at 1%+ | 2023-25 avg | 2026 so far | 2010-15 avg | Status | Buy price | Price | Study by |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  | AGBK | Short |  |  |  |  |  |  |  | too hard |  | $4.98 | Duet |
|  | FCBM | Short |  |  |  |  |  |  |  | watch | $5.17 | $12.35 | Duet |
|  | FRBT | Short |  |  |  |  |  |  |  | too hard |  | $18.83 | Duet |
|  | PBAM | Short |  |  |  |  |  |  |  | watch | $48.43 | $77.23 | Duet |
|  | PICS | Short |  |  |  |  |  |  |  | too hard |  | $5.03 | Duet |
|  | VRSA | Short |  |  |  |  |  |  |  | watch | $5.78 | $19.46 | Duet |

### US $10-100B

| Rank | Ticker | Long-term ROA | Middle year | ROA, 10-yr avg | Worst year | Years at 1%+ | 2023-25 avg | 2026 so far | 2010-15 avg | Status | Buy price | Price | Study by |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | OZK | Strong | 1.99% | 1.93% | 1.15% (2020) | 10 of 10 | 2.01% |  | 2.30% | too hard |  | $44.21 | Duet |
| 2 | HOMB | Strong | 1.82% | 1.72% | 1.11% (2017) | 10 of 10 | 1.87% | 2.09% | 1.51% | watch | $18.43 | $25.77 | Duet |
| 3 | MBIN | Strong | 1.79% | 1.74% | 1.14% (2025) | 10 of 10 | 1.61% | 1.67% |  | too hard |  | $43.80 | Duet |
|  | CBC | Short | 1.77% | 1.77% | 1.59% (2024) | 2 of 2 | 1.77% | 2.23% |  | watch | $13.29 | $34.12 | Duet |
| 4 | FFIN | Strong | 1.76% | 1.80% | 1.53% (2023) | 10 of 10 | 1.63% | 1.91% | 1.66% | watch | $17.04 | $25.11 | US_Market, full study Duet |
| 5 | IBOC | Strong | 1.75% | 1.87% | 1.14% (2016) | 10 of 10 | 2.63% | 2.48% | 1.09% | watch | $40.65 | $58.88 | Duet |
| 6 | BANF | Strong | 1.68% | 1.54% | 1.03% (2016) | 10 of 10 | 1.69% | 1.77% | 0.92% | watch | $66.83 | $98.03 | Duet |
| 7 | WAL | Strong, slipping | 1.68% | 1.58% | 1.04% (2024) | 10 of 10 | 1.07% | 1.00% | 0.96% | watch | $52.36 | $63.86 | Duet |
| 8 | AX | Strong | 1.65% | 1.67% | 1.46% (2020) | 10 of 10 | 1.84% | 1.71% | 1.40% | too hard |  | $80.82 | Duet |
| 9 | EWBC | Strong | 1.59% | 1.56% | 1.18% (2020) | 10 of 10 | 1.68% | 1.78% | 1.17% | watch | $79.44 | $114.99 | Duet |
| 10 | SFBS | Strong | 1.55% | 1.55% | 1.35% (2023) | 10 of 10 | 1.43% | 1.91% | 1.22% | watch | $25.07 | $35.75 | Duet |
| 11 | CBSH | Strong | 1.51% | 1.48% | 1.10% (2016) | 10 of 10 | 1.63% | 1.81% | 1.19% | watch | $33.82 | $45.24 | Duet |
| 12 | FBP | Uneven | 1.48% | 1.29% | 0.55% (2017) | 7 of 10 | 1.66% | 1.97% | -0.29% | watch | $13.05 | $21.42 | Duet |
| 13 | PRK | Strong | 1.44% | 1.42% | 1.12% (2017) | 10 of 10 | 1.56% | 1.88% | 1.11% | watch | $98.29 | $155.74 | Duet |
| 14 | CATY | Strong | 1.41% | 1.43% | 1.17% (2017) | 10 of 10 | 1.38% | 1.48% | 0.97% | watch | $38.31 | $54.41 | Duet |
| 15 | OFG | Uneven | 1.40% | 1.28% | 0.68% (2019) | 6 of 10 | 1.72% | 1.85% | 0.52% | watch | $29.20 | $43.08 | Duet |
| 16 | SYBT | Strong | 1.39% | 1.45% | 1.21% (2017) | 10 of 10 | 1.41% | 1.63% | 1.27% | watch | $39.55 | $65.25 | Duet, full study |
| 17 | CVBF | Strong | 1.37% | 1.42% | 1.28% (2017) | 10 of 10 | 1.34% | 1.32% | 1.28% | watch | $13.70 | $19.48 | Duet |
| 18 | NIC | Strong | 1.31% | 1.28% | 0.71% (2023) | 8 of 10 | 1.28% | 1.50% | 0.96% | watch | $86.98 | $144.50 | Duet |
| 19 | PB | Strong | 1.31% | 1.32% | 1.10% (2023) | 10 of 10 | 1.24% | 1.24% | 1.39% | watch | $39.30 | $62.76 | Duet |
| 20 | ABCB | Strong | 1.30% | 1.30% | 1.00% (2017) | 9 of 10 | 1.33% | 1.33% | 0.58% | watch | $44.21 | $69.58 | Duet |
| 21 | WSFS | Strong | 1.30% | 1.31% | 0.73% (2017) | 8 of 10 | 1.32% | 1.61% | 0.81% | watch | $45.87 | $68.81 | Duet |
| 22 | FCF | Uneven | 1.29% | 1.21% | 0.79% (2017) | 7 of 10 | 1.33% | 1.39% | 0.58% | watch | $10.43 | $17.95 | Duet |
| 23 | BANC | Uneven, slipping | 1.28% | 0.14% | -4.76% (2023) | 6 of 10 | -1.25% | -0.33% | 0.78% | watch | $8.35 | $14.70 | Duet |
| 24 | FFBC | Strong | 1.28% | 1.27% | 1.02% (2020) | 10 of 10 | 1.35% | 1.43% | 0.95% | watch | $19.82 | $26.59 | Duet |
| 25 | UBSI | Strong | 1.28% | 1.25% | 0.90% (2017) | 9 of 10 | 1.31% | 1.52% | 1.04% | watch | $25.80 | $41.66 | Duet |
| 26 | CBU | Strong | 1.27% | 1.29% | 0.84% (2023) | 9 of 10 | 1.08% | 1.38% | 1.16% | watch | $33.23 | $53.52 | Duet |
| 27 | EFSC | Strong | 1.25% | 1.28% | 0.87% (2020) | 9 of 10 | 1.29% | 1.02% | 0.81% | watch | $38.79 | $52.29 | Duet |
| 28 | GBCI | Average | 1.25% | 1.22% | 0.68% (2024) | 7 of 10 | 0.77% | 1.19% | 0.98% | watch | $23.36 | $39.99 | Duet |
| 29 | FRME | Average, slipping | 1.22% | 1.28% | 1.10% (2024) | 10 of 10 | 1.18% | 0.94% | 0.81% | watch | $24.85 | $33.25 | Duet |
| 30 | NBHC | Average, slipping | 1.19% | 1.07% | 0.31% (2017) | 7 of 10 | 1.26% | 0.46% | 0.22% | too hard |  | $30.84 | Duet |
| 31 | BANR | Average | 1.18% | 1.07% | 0.62% (2017) | 7 of 10 | 1.14% | 1.18% | 0.52% | watch | $43.92 | $61.01 | US_Market |
| 32 | SSB | Average | 1.17% | 1.08% | 0.45% (2020) | 8 of 10 | 1.23% | 1.33% | 0.94% | watch | $52.93 | $88.23 | Duet |
| 33 | FBK | Average | 1.14% | 1.17% | 0.73% (2020) | 5 of 10 | 0.89% | 1.42% |  | watch | $29.33 | $44.84 | US_Market |
| 34 | CFR | Average | 1.14% | 1.14% | 0.87% (2020) | 8 of 10 | 1.17% | 1.31% | 1.09% | watch | $80.55 | $129.33 | US_Market |
| 35 | HWC | Average | 1.14% | 1.02% | -0.14% (2020) | 7 of 10 | 1.26% | 1.03% | 0.71% | watch | $40.38 | $51.25 | Duet |
| 36 | WAFD | Average | 1.13% | 1.08% | 0.79% (2024) | 6 of 10 | 0.94% | 0.97% | 1.04% | too hard |  | $23.57 | Duet |
| 37 | UCB | Average, slipping | 1.12% | 1.09% | 0.60% (2017) | 6 of 10 | 0.94% | 0.28% | -0.67% | watch | $21.18 | $30.45 | Duet |
| 38 | FHN | Average, slipping | 1.09% | 1.05% | 0.47% (2017) | 7 of 10 | 1.08% | 0.72% | 0.33% | watch | $12.76 | $20.44 | Duet |
| 39 | FHB | Average | 1.09% | 1.09% | 0.87% (2020) | 6 of 10 | 1.02% | 1.15% |  | watch | $15.70 | $21.39 | Duet |
| 40 | NBTB | Average | 1.09% | 1.11% | 0.91% (2017) | 7 of 10 | 1.04% | 1.34% | 0.98% | watch | $29.69 | $44.82 | Duet |
| 41 | COLB | Average | 1.08% | 1.22% | 0.83% (2023) | 8 of 10 | 0.93% | 1.26% | 0.98% | watch | $17.37 | $25.84 | Duet |
| 42 | TOWN | Average | 1.08% | 1.09% | 0.84% (2016) | 6 of 10 | 0.93% |  |  | watch | $20.49 | $31.17 | Duet |
| 43 | BOKF | Average | 1.07% | 1.09% | 0.72% (2016) | 8 of 10 | 1.09% | 1.24% | 1.11% | watch | $71.56 | $113.23 | Duet |
| 44 | SFNC | Average | 1.07% | 0.76% | -1.55% (2025) | 5 of 10 | -0.11% | 1.01% | 0.88% | watch | $11.18 | $17.94 | Duet |
| 45 | INDB | Average | 1.07% | 1.14% | 0.72% (2021) | 6 of 10 | 1.05% | 1.35% | 0.89% | watch | $47.10 | $69.71 | Duet |
| 46 | PFS | Average | 1.06% | 1.04% | 0.60% (2024) | 5 of 10 | 0.90% | 1.20% | 0.89% | watch | $14.12 | $19.30 | Duet |
| 47 | ONB | Average | 1.06% | 1.06% | 0.59% (2017) | 9 of 10 | 1.11% | 1.36% | 0.91% | watch | $15.18 | $21.37 | Duet |
| 48 | FNB | Average | 1.05% | 1.00% | 0.75% (2017) | 6 of 10 | 1.07% | 1.15% | 0.94% | too hard |  | $15.16 | Duet |
| 49 | RNST | Average | 1.04% | 1.01% | 0.59% (2020) | 5 of 10 | 0.92% | 1.26% | 0.78% | watch | $22.72 | $33.48 | Duet |
| 50 | FBNC | Average | 1.04% | 1.10% | 0.63% (2024) | 6 of 10 | 0.81% | 1.54% | 0.37% | watch | $25.86 | $54.84 | US_Market |
| 51 | HOPE | Average, slipping | 1.04% | 0.91% | 0.35% (2025) | 6 of 10 | 0.53% | 0.70% | 0.97% | watch | $7.07 | $10.71 | Duet |
| 52 | BOH | Average | 1.04% | 1.00% | 0.63% (2024) | 5 of 10 | 0.74% | 1.04% | 1.18% | watch | $33.76 | $58.77 | Duet |
| 53 | FULT | Average | 1.03% | 1.00% | 0.74% (2020) | 6 of 10 | 1.08% | 1.26% | 0.90% | watch | $13.65 | $20.16 | Duet |
| 54 | HTH | Average | 1.02% | 1.26% | 0.65% (2022) | 6 of 10 | 0.80% | 0.83% | 0.65% | watch | $19.82 | $31.22 | Duet |
| 55 | WTFC | Average | 1.02% | 1.02% | 0.72% (2020) | 5 of 10 | 1.17% | 1.28% | 0.66% | watch | $91.57 | $131.30 | Duet |
| 56 | FIBK | Average | 1.02% | 1.01% | 0.76% (2024) | 6 of 10 | 0.89% | 1.06% | 0.84% | watch | $21.69 | $31.27 | Duet |
| 57 | BUSE | Average | 1.01% | 1.03% | 0.90% (2025) | 5 of 10 | 0.94% | 1.24% | 0.81% | watch | $16.46 | $24.88 | Duet |
| 58 | BPOP | Weak | 0.99% | 1.00% | 0.26% (2017) | 5 of 10 | 0.92% | 1.34% | 0.80% | watch | $91.52 | $131.46 | Duet |
| 59 | TRMK | Weak | 0.98% | 0.95% | 0.40% (2022) | 5 of 10 | 1.11% | 1.25% | 1.07% | watch | $23.72 | $37.91 | Duet |
| 60 | CNOB | Weak | 0.97% | 1.05% | 0.67% (2025) | 5 of 10 | 0.77% | 1.03% | 0.97% | watch | $17.31 | $26.61 | Duet |
| 61 | AUB | Weak | 0.97% | 1.04% | 0.82% (2017) | 4 of 10 | 0.92% | 1.48% | 0.82% | watch | $22.78 | $32.89 | Duet |
| 62 | WSBC | Weak | 0.96% | 1.04% | 0.76% (2020) | 4 of 10 | 0.90% | 1.29% | 0.93% | watch | $21.54 | $31.44 | Duet |
| 63 | LOB | Weak | 0.96% | 1.45% | 0.43% (2019) | 4 of 10 | 0.70% | 0.78% |  | watch | $16.99 | $28.26 | Duet |
| 64 | ASB | Weak | 0.96% | 0.83% | 0.29% (2024) | 3 of 10 | 0.61% | 1.08% | 0.61% | watch | $17.78 | $25.92 | Duet |
| 65 | ZION | Weak | 0.95% | 0.98% | 0.72% (2020) | 4 of 10 | 0.89% | 1.42% | 0.40% | watch | $41.96 | $56.40 | Duet |
| 66 | UMBF | Weak | 0.95% | 0.97% | 0.80% (2016) | 3 of 10 | 0.97% | 1.50% | 0.77% | watch | $88.04 | $115.51 | Duet |
|  | FSUN | Short | 0.95% | 0.96% | 0.49% (2019) | 3 of 7 | 1.16% | 0.42% |  | too hard |  | $32.88 | Duet |
| 67 | NWBI | Weak | 0.94% | 0.88% | 0.53% (2016) | 3 of 10 | 0.82% | 1.22% | 0.78% | watch | $6.92 | $12.79 | Duet |
|  | BHRB | Short | 0.93% | 1.00% | 0.62% (2024) | 2 of 4 | 0.92% | 1.04% |  | watch | $38.62 | $64.19 | Duet |
| 68 | MCHB | Weak | 0.92% | 0.78% | -0.29% (2023) | 5 of 10 | 0.43% | 0.92% | 1.31% | watch | $7.95 | $12.58 | Duet |
| 69 | VLY | Weak | 0.91% | 0.89% | 0.62% (2024) | 3 of 10 | 0.80% | 1.10% | 0.80% | watch | $7.00 | $12.35 | Duet |
| 70 | SBCF | Weak | 0.90% | 0.98% | 0.71% (2016) | 4 of 10 | 0.80% | 0.97% | 0.31% | watch | $14.65 | $27.71 | Duet |
| 71 | CUBI | Weak | 0.89% | 0.98% | 0.73% (2018) | 3 of 10 | 0.99% | 1.13% | 0.88% | watch | $51.24 | $72.06 | Duet |
| 72 | BKU | Weak | 0.83% | 0.94% | 0.49% (2023) | 3 of 10 | 0.64% | 0.79% | 1.32% | watch | $25.64 | $37.74 | Duet |
| 73 | EBC | Weak | 0.82% | 0.74% | 0.16% (2020) | 3 of 8 | 0.63% | 1.21% |  | watch | $9.94 | $18.52 | Duet |
| 74 | OCFC | Weak | 0.79% | 0.84% | 0.51% (2025) | 3 of 10 | 0.68% | 0.24% | 0.85% | watch | $9.76 | $15.89 | Duet |
| 75 | DCOM | Weak | 0.75% | 0.77% | 0.21% (2024) | 2 of 10 | 0.56% | 0.96% | 0.79% | watch | $19.12 | $33.92 | Duet |
| 76 | BBT | Weak | 0.66% | 0.23% | -4.09% (2020) | 0 of 10 | 0.57% | 1.02% | 0.61% | watch | $17.69 | $27.51 | Duet |
| 77 | CLBK | Weak | 0.57% | 0.55% | -0.11% (2024) | 1 of 9 | 0.24% |  |  | watch | $2.52 | $9.98 | Duet |
| 78 | TFSL | Weak | 0.56% | 0.56% | 0.46% (2023) | 0 of 10 | 0.48% | 0.57% | 0.33% | watch | $1.53 | $14.02 | Duet |
| 79 | AMTB | Weak | 0.53% | 0.51% | -0.16% (2024) | 1 of 9 | 0.24% | 0.87% |  | too hard |  | $100.00 | Duet |

### US over $100B

| Rank | Ticker | Long-term ROA | Middle year | ROA, 10-yr avg | Worst year | Years at 1%+ | 2023-25 avg | 2026 so far | 2010-15 avg | Status | Buy price | Price | Study by |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | RF | Strong | 1.30% | 1.24% | 0.80% (2020) | 8 of 10 | 1.31% | 1.47% | 0.52% | watch | $17.49 | $24.56 | Duet |
| 2 | JPM | Strong | 1.29% | 1.21% | 0.96% (2020) | 8 of 10 | 1.38% | 1.49% | 0.87% | watch | $184.94 | $311.42 | US_Market |
| 3 | PNFP | Strong | 1.26% | 1.25% | 0.94% (2024) | 8 of 10 | 1.12% | 1.22% | 0.81% | watch | $68.41 | $87.28 | Duet |
| 4 | MTB | Average | 1.25% | 1.28% | 1.03% (2020) | 10 of 10 | 1.31% | 1.40% | 1.17% | watch | $134.02 | $191.84 | Duet |
| 5 | USB | Average | 1.23% | 1.18% | 0.81% (2023) | 6 of 10 | 0.95% | 1.22% | 1.47% | watch | $40.85 | $53.47 | Duet |
| 6 | PNC | Average | 1.18% | 1.26% | 1.01% (2023) | 10 of 10 | 1.10% | 1.31% | 1.21% | watch | $137.62 | $203.13 | US_Market |
| 7 | FITB | Average | 1.17% | 1.24% | 0.76% (2020) | 9 of 10 | 1.13% | 0.95% | 1.15% | watch | $27.18 | $47.21 | Duet |
| 8 | FCNCA | Average | 1.12% | 1.68% | 0.70% (2016) | 7 of 10 | 3.11% | 1.03% | 0.76% | watch | $1,308.39 | $1,999.53 | Duet |
| 9 | TFC | Average | 1.04% | 0.96% | -0.19% (2023) | 5 of 10 | 0.57% | 0.93% | 0.94% | watch | $30.12 | $42.79 | Duet |
| 10 | HBAN | Average | 1.04% | 1.05% | 0.70% (2020) | 6 of 10 | 1.02% | 1.03% | 0.98% | watch | $10.69 | $13.48 | Duet |
| 11 | WFC | Average | 1.04% | 0.96% | 0.17% (2020) | 8 of 10 | 1.02% | 1.07% | 1.31% | watch | $56.10 | $79.61 | US_Market |
| 12 | KEY | Weak | 0.96% | 0.89% | -0.09% (2024) | 4 of 10 | 0.47% | 1.14% | 0.92% | watch | $12.53 | $18.15 | Duet |
| 13 | CFG | Weak | 0.91% | 0.91% | 0.61% (2020) | 4 of 10 | 0.74% | 1.01% |  | watch | $31.04 | $55.81 | Duet |
| 14 | BAC | Weak | 0.86% | 0.92% | 0.68% (2020) | 3 of 10 | 0.87% | 0.97% | 0.28% | rejected |  | $47.23 | US_Market |

### US under $10B

| Rank | Ticker | Long-term ROA | Middle year | ROA, 10-yr avg | Worst year | Years at 1%+ | 2023-25 avg | 2026 so far | 2010-15 avg | Status | Buy price | Price | Study by |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BSVN | Strong | 2.05% | 2.27% | 1.00% (2019) | 9 of 9 | 2.20% | 2.07% |  | watch | $33.39 | $51.36 | Duet |
|  | NECB | Short | 2.03% | 1.97% | 1.09% (2021) | 6 of 6 | 2.53% | 1.91% |  | too hard |  | $26.17 | Duet |
| 2 | MCBS | Strong | 1.99% | 2.15% | 1.49% (2023) | 8 of 8 | 1.65% | 1.97% |  | watch | $19.80 | $30.13 | Duet |
| 3 | CASH | Strong | 1.86% | 1.77% | 0.93% (2018) | 8 of 10 | 2.33% | 2.54% | 0.87% | too hard |  | $64.39 | Duet |
| 4 | ESQ | Uneven | 1.81% | 1.78% | 0.66% (2016) | 8 of 10 | 2.53% | 1.60% |  | watch | $68.97 | $114.49 | Duet |
| 5 | PKBK | Strong | 1.81% | 1.68% | 1.10% (2017) | 10 of 10 | 1.49% | 2.12% | 1.06% | too hard |  | $28.16 | Duet |
| 6 | PFBC | Strong | 1.77% | 1.73% | 1.23% (2017) | 10 of 10 | 2.02% |  | 0.84% | watch | $67.16 | $88.87 | Duet |
| 7 | TBBK | Uneven | 1.73% | 1.38% | -2.01% (2016) | 8 of 10 | 2.55% | 2.62% | 0.06% | watch | $29.12 | $45.97 | Duet |
| 8 | CHCO | Strong | 1.69% | 1.67% | 1.34% (2017) | 10 of 10 | 1.91% | 1.98% | 1.49% | watch | $73.42 | $123.12 | Duet |
| 9 | PLBC | Strong | 1.59% | 1.58% | 1.17% (2017) | 10 of 10 | 1.72% | 1.85% | 0.57% | watch | $35.65 | $51.70 | Duet |
| 10 | CBNK | Uneven | 1.56% | 1.48% | 0.69% (2017) | 8 of 9 | 1.49% | 1.43% |  | too hard |  | $35.19 | Duet |
| 11 | LKFN | Strong | 1.53% | 1.51% | 1.28% (2017) | 10 of 10 | 1.46% | 1.58% | 1.18% | watch | $31.08 | $51.87 | Duet, full study and second look |
| 12 | UNTY | Strong | 1.51% | 1.51% | 0.97% (2017) | 9 of 10 | 1.74% | 1.99% | 0.55% | watch | $40.88 | $53.37 | Duet |
| 13 | TSBK | Strong | 1.51% | 1.54% | 1.19% (2016) | 10 of 10 | 1.41% | 1.52% | 0.49% | watch | $29.40 | $41.18 | Duet |
| 14 | BFC | Strong | 1.50% | 1.46% | 0.87% (2017) | 8 of 9 | 1.66% | 1.76% |  | watch | $57.34 | $117.39 | Duet |
| 15 | FCBC | Strong | 1.50% | 1.40% | 0.90% (2017) | 9 of 10 | 1.53% | 1.95% | 0.98% | watch | $19.39 | $37.00 | Duet |
|  | CBK | Short | 1.49% | 1.49% | 1.36% (2024) | 2 of 2 | 1.49% | 1.74% |  | watch | $19.25 | $29.93 | Duet |
| 16 | RBCAA | Strong | 1.48% | 1.43% | 0.92% (2017) | 9 of 10 | 1.62% | 2.02% | 1.73% | watch | $41.37 | $74.91 | Duet |
|  | FSBC | Short | 1.47% | 1.54% | 1.19% (2024) | 6 of 6 | 1.33% | 1.56% |  | watch | $23.72 | $37.27 | Duet |
| 17 | SRCE | Strong | 1.44% | 1.40% | 1.08% (2016) | 10 of 10 | 1.58% | 2.00% | 1.11% | watch | $50.78 | $75.92 | Duet |
| 18 | HBT | Strong | 1.42% | 1.52% | 1.07% (2020) | 8 of 8 | 1.45% | 1.60% |  | watch | $19.54 | $32.01 | Duet |
| 19 | CTBI | Strong | 1.41% | 1.42% | 1.21% (2016) | 10 of 10 | 1.44% | 1.61% | 1.17% | watch | $39.95 | $61.10 | Duet |
|  | BVFL | Short | 1.39% | 1.40% | 1.25% (2022) | 4 of 4 | 1.46% | 1.20% |  | watch | $7.39 | $20.27 | Duet |
| 20 | FSBW | Strong, slipping | 1.38% | 1.47% | 1.07% (2025) | 10 of 10 | 1.17% | 0.81% | 1.13% | watch | $28.60 | $38.90 | Duet |
| 21 | GABC | Strong | 1.37% | 1.40% | 1.32% (2018) | 10 of 10 | 1.43% | 1.76% | 1.21% | watch | $25.95 | $41.62 | Duet |
| 22 | WABC | Strong | 1.37% | 1.56% | 0.92% (2017) | 9 of 10 | 2.20% | 1.89% | 1.51% | watch | $34.07 | $52.72 | Duet |
| 23 | RBB | Uneven, slipping | 1.36% | 1.26% | 0.67% (2024) | 8 of 10 | 0.84% | 1.08% |  | watch | $14.00 | $21.95 | Duet |
| 24 | WCCB | Strong | 1.36% | 1.45% | 1.10% (2016) | 9 of 9 | 1.71% |  |  | watch | $33.77 | $57.31 | Duet |
| 25 | EGBN | Uneven, slipping | 1.36% | 0.97% | -1.28% (2025) | 7 of 10 | -0.27% | 0.62% | 1.15% | too hard |  | $28.64 | Duet |
| 26 | SPFI | Strong | 1.33% | 1.31% | 0.98% (2019) | 7 of 8 | 1.35% | 1.47% |  | watch | $24.40 | $36.85 | Duet |
|  | BPRN | Short | 1.33% | 1.14% | 0.48% (2024) | 3 of 5 | 0.92% | 0.84% |  | watch | $15.06 | $39.58 | Duet |
| 27 | ACNB | Uneven | 1.30% | 1.15% | 0.70% (2017) | 7 of 10 | 1.31% | 1.84% | 0.91% | watch | $32.53 | $57.77 | Duet |
| 28 | STBA | Uneven | 1.30% | 1.20% | 0.24% (2020) | 9 of 10 | 1.43% | 1.50% | 1.09% | watch | $30.60 | $44.05 | Duet |
| 29 | NRIM | Uneven | 1.29% | 1.31% | 0.86% (2017) | 7 of 10 | 1.41% | 1.70% | 1.10% | watch | $14.11 | $21.06 | Duet |
|  | CBNA | Short | 1.28% | 1.21% | 0.73% (2023) | 2 of 3 | 1.21% | 1.84% |  | watch | $25.98 | $51.94 | Duet |
| 30 | BY | Uneven | 1.28% | 1.21% | 0.63% (2020) | 7 of 10 | 1.33% | 1.64% |  | watch | $24.18 | $33.54 | Duet |
| 31 | IBCP | Strong | 1.28% | 1.22% | 0.77% (2017) | 8 of 10 | 1.23% | 1.22% | 0.84% | watch | $23.81 | $31.94 | Duet |
| 32 | THFF | Strong | 1.27% | 1.25% | 0.91% (2024) | 8 of 10 | 1.18% | 1.59% | 1.14% | watch | $41.80 | $65.69 | Duet |
| 33 | FMNB | Strong | 1.27% | 1.26% | 0.90% (2024) | 9 of 10 | 1.01% | 1.17% | 0.79% | watch | $9.16 | $12.64 | Duet |
| 34 | CZFS | Average | 1.25% | 1.17% | 0.67% (2023) | 8 of 10 | 0.93% | 1.35% | 1.43% | too hard |  | $72.06 | Duet |
| 35 | MBWM | Average | 1.24% | 1.26% | 0.98% (2017) | 9 of 10 | 1.46% | 1.39% | 0.91% | watch | $32.01 | $51.99 | Duet |
| 36 | QCRH | Average | 1.23% | 1.23% | 0.94% (2016) | 7 of 10 | 1.35% | 1.48% | 0.57% | watch | $61.36 | $85.84 | Duet |
| 37 | CMTV | Average | 1.23% | 1.19% | 0.89% (2016) | 8 of 10 | 1.22% | 1.51% | 0.79% | watch | $22.97 | $48.10 | Duet |
|  | GDOT | n/c | 1.21% | 1.73% | -1.73% (2025) | 6 of 10 | -0.70% | 0.97% | 7.94% | too hard |  | $10.36 | Duet |
| 38 | TCBK | Average | 1.21% | 1.19% | 0.87% (2017) | 8 of 10 | 1.20% | 1.43% | 0.78% | watch | $31.33 | $44.85 | Duet |
| 39 | GSBC | Average | 1.20% | 1.25% | 1.05% (2016) | 10 of 10 | 1.15% | 1.11% | 1.00% | watch | $47.14 | $67.97 | Duet |
| 40 | OSBC | Average | 1.20% | 1.11% | 0.43% (2021) | 6 of 10 | 1.45% | 1.62% | -0.02% | watch | $13.91 | $21.39 | Duet |
| 41 | RRBI | Average | 1.19% | 1.20% | 1.09% (2024) | 8 of 8 | 1.18% | 1.45% |  | watch | $49.20 | $91.19 | Duet |
| 42 | GCBC | Average | 1.19% | 1.19% | 0.90% (2024) | 9 of 10 | 1.04% | 1.56% | 1.01% | watch | $17.83 | $31.73 | Duet |
| 43 | WTBA | Average | 1.18% | 1.09% | 0.61% (2024) | 7 of 10 | 0.69% | 1.11% | 1.19% | watch | $12.33 | $25.11 | Duet |
| 44 | PCB | Average | 1.18% | 1.30% | 0.88% (2020) | 7 of 9 | 1.08% | 1.31% |  | watch | $17.83 | $25.13 | Duet |
| 45 | NKSH | Average | 1.18% | 1.12% | 0.44% (2024) | 7 of 10 | 0.75% | 1.15% | 1.55% | watch | $14.79 | $33.47 | Duet |
| 46 | PEBO | Average | 1.18% | 1.13% | 0.76% (2020) | 7 of 10 | 1.26% | 1.25% | 0.68% | watch | $23.11 | $32.56 | Duet |
| 47 | TFIN | Average, slipping | 1.17% | 1.10% | 0.28% (2024) | 6 of 10 | 0.49% | 0.59% | 2.02% | too hard |  | $100.00 | Duet |
| 48 | HBCP | Average | 1.17% | 1.22% | 0.89% (2017) | 9 of 10 | 1.21% | 1.25% | 0.80% | watch | $39.64 | $56.65 | Duet |
| 49 | CIVB | Average | 1.17% | 1.16% | 0.77% (2018) | 8 of 10 | 1.01% | 1.41% | 0.51% | watch | $16.74 | $24.53 | Duet |
| 50 | FNLC | Average | 1.16% | 1.19% | 0.89% (2024) | 9 of 10 | 1.00% | 1.22% | 0.94% | watch | $21.98 | $31.58 | Duet |
| 51 | SMBC | Average | 1.16% | 1.26% | 1.00% (2017) | 9 of 10 | 1.12% | 1.45% | 1.34% | watch | $41.09 | $58.80 | Duet |
| 52 | SBFG | Average | 1.16% | 1.12% | 0.84% (2024) | 6 of 10 | 0.90% | 1.08% | 0.22% | watch | $13.82 | $27.14 | Duet |
| 53 | CCB | Average, slipping | 1.15% | 1.14% | 0.67% (2017) | 8 of 9 | 1.17% | -0.44% |  | too hard |  | $35.62 | Duet |
| 54 | FBIZ | Average | 1.15% | 1.07% | 0.67% (2017) | 6 of 10 | 1.20% | 1.40% | 0.77% | watch | $45.52 | $65.60 | Duet |
| 55 | WASH | Average | 1.14% | 0.98% | -0.40% (2024) | 7 of 10 | 0.36% | 0.98% | 1.08% | watch | $19.47 | $32.77 | Duet |
| 56 | FMAO | Average | 1.14% | 1.08% | 0.72% (2023) | 7 of 10 | 0.83% | 1.26% | 0.96% | watch | $18.30 | $31.14 | Duet |
| 57 | AROW | Average, slipping | 1.14% | 1.08% | 0.70% (2024) | 8 of 10 | 0.81% | 0.81% | 1.09% | watch | $21.41 | $33.47 | Duet |
| 58 | SBSI | Average | 1.13% | 1.13% | 0.81% (2025) | 7 of 10 | 0.99% | 1.21% | 1.04% | watch | $20.98 | $28.65 | Duet |
| 59 | BSRR | Average | 1.12% | 1.11% | 0.89% (2017) | 6 of 10 | 1.06% | 1.35% | 0.79% | watch | $23.10 | $35.48 | Duet |
|  | OBT | Short | 1.12% | 1.15% | 0.70% (2020) | 5 of 6 | 1.32% | 1.86% |  | watch | $21.87 | $33.87 | Duet |
| 60 | ALRS | Average | 1.12% | 0.96% | 0.30% (2023) | 5 of 9 | 0.34% | 1.59% |  | watch | $17.54 | $29.20 | Duet |
|  | NPB | Short | 1.11% | 1.06% | 0.71% (2023) | 2 of 3 | 1.06% | 1.06% |  | too hard |  | $13.73 | Duet |
| 61 | CWBC | Average, slipping | 1.10% | 1.06% | 0.26% (2024) | 8 of 10 | 0.79% | 0.69% | 0.71% | watch | $13.99 | $22.06 | Duet |
| 62 | OVLY | Average | 1.10% | 1.12% | 0.81% (2016) | 7 of 10 | 1.39% | 1.13% | 0.87% | watch | $19.15 | $30.31 | Duet |
| 63 | CFFI | Average | 1.09% | 1.03% | 0.44% (2017) | 6 of 10 | 0.93% | 1.13% | 1.19% | watch | $62.21 | $95.58 | Duet |
|  | AMAL | Short | 1.09% | 1.04% | 0.81% (2021) | 4 of 7 | 1.21% | 1.39% |  | watch | $29.60 | $41.90 | Duet |
| 64 | CZNC | Average | 1.09% | 1.16% | 0.82% (2025) | 7 of 10 | 0.93% | 1.31% | 1.52% | watch | $11.88 | $24.36 | Duet |
| 65 | TMP | Average | 1.09% | 1.05% | 0.12% (2023) | 6 of 10 | 0.98% | 1.28% | 1.00% | watch | $43.86 | $84.95 | Duet |
| 66 | PFIS | Average | 1.09% | 0.98% | 0.19% (2024) | 7 of 10 | 0.70% | 1.21% | 1.13% | watch | $39.94 | $59.30 | Duet |
|  | COSO | Short | 1.09% | 1.09% | 1.04% (2024) | 2 of 2 | 1.09% | 1.27% |  | watch | $16.33 | $25.44 | Duet |
| 67 | CAC | Average | 1.08% | 1.08% | 0.72% (2017) | 7 of 10 | 0.90% | 1.30% | 0.94% | watch | $32.81 | $53.82 | Duet |
| 68 | HBNC | Average | 1.08% | 0.69% | -2.11% (2025) | 5 of 10 | -0.44% | 1.64% | 0.95% | watch | $10.66 | $17.65 | Duet |
| 69 | HAFC | Average | 1.08% | 1.06% | 0.59% (2019) | 6 of 10 | 0.96% | 1.18% | 0.86% | watch | $18.35 | $27.70 | Duet |
| 70 | FCAP | Average | 1.07% | 1.10% | 0.94% (2016) | 8 of 10 | 1.15% | 1.50% | 0.97% | watch | $30.07 | $65.08 | Duet |
| 71 | NWFL | Average | 1.07% | 0.94% | -0.01% (2024) | 5 of 10 | 0.65% | 1.24% | 1.16% | watch | $19.54 | $30.38 | Duet |
| 72 | FDBC | Average | 1.05% | 1.04% | 0.75% (2023) | 7 of 10 | 0.87% | 1.13% | -113.30% | watch | $32.73 | $58.73 | Duet |
| 73 | FMBH | Average | 1.05% | 1.05% | 0.87% (2016) | 6 of 10 | 1.06% | 1.35% | 0.84% | watch | $26.78 | $42.55 | Duet |
| 74 | BWB | Average | 1.05% | 1.15% | 0.68% (2024) | 6 of 9 | 0.82% | 1.13% |  | watch | $11.50 | $19.09 | Duet |
| 75 | VABK | Average | 1.04% | 1.08% | 0.71% (2021) | 7 of 10 | 1.13% | 1.71% |  | watch | $22.54 | $44.51 | Duet |
| 76 | HFWA | Average | 1.04% | 1.02% | 0.61% (2024) | 6 of 10 | 0.81% | 0.96% | 0.82% | watch | $12.88 | $24.09 | Duet |
| 77 | LARK | Average | 1.04% | 1.04% | 0.47% (2017) | 6 of 10 | 0.94% | 1.34% | 0.83% | watch | $18.61 | $28.37 | Duet |
| 78 | UVSP | Average | 1.03% | 1.01% | 0.55% (2016) | 6 of 10 | 1.00% | 1.13% | 0.92% | watch | $23.09 | $35.09 | Duet |
| 79 | LCNB | Average | 1.01% | 0.98% | 0.59% (2024) | 6 of 10 | 0.73% | 1.14% | 1.05% | watch | $9.79 | $18.06 | Duet |
| 80 | BMRC | Weak | 1.00% | 0.69% | -0.94% (2025) | 5 of 10 | -0.22% | 0.96% | 1.09% | watch | $14.36 | $23.60 | Duet |
| 81 | UBCP | Weak | 1.00% | 1.01% | 0.79% (2017) | 5 of 10 | 0.99% | 0.83% | 0.67% | too hard |  | $15.63 | Duet |
| 82 | PEBK | Weak | 0.99% | 1.03% | 0.86% (2016) | 3 of 10 | 1.04% | 1.19% | 0.62% | watch | $25.00 | $37.86 | Duet |
| 83 | COFS | Weak | 0.99% | 0.95% | 0.70% (2019) | 4 of 10 | 0.89% | 1.23% | 0.87% | watch | $20.40 | $30.97 | Duet |
|  | USCB | Short | 0.99% | 0.95% | 0.72% (2020) | 3 of 6 | 0.91% | 1.29% |  | watch | $12.48 | $17.00 | Duet |
| 84 | MCB | Weak | 0.98% | 0.96% | 0.41% (2016) | 5 of 10 | 1.00% | 1.26% |  | watch | $59.47 | $82.12 | Duet |
| 85 | CCNE | Weak | 0.97% | 1.00% | 0.77% (2020) | 5 of 10 | 0.95% | 1.33% | 0.96% | too hard |  | $28.81 | Duet |
| 86 | BFST | Weak | 0.97% | 0.90% | 0.40% (2017) | 5 of 10 | 1.04% | 1.13% |  | watch | $19.03 | $28.12 | Duet |
| 87 | OVBC | Weak | 0.97% | 0.94% | 0.76% (2017) | 3 of 10 | 0.92% | 0.87% | 0.90% | watch | $15.12 | $37.65 | Duet |
| 88 | TRST | Weak | 0.96% | 1.01% | 0.79% (2024) | 4 of 10 | 0.91% | 1.05% | 0.86% | watch | $26.86 | $48.34 | Duet |
| 89 | BWFG | Weak | 0.96% | 0.88% | 0.29% (2020) | 4 of 10 | 0.83% | 1.41% |  | watch | $35.52 | $61.06 | Duet |
| 90 | BHB | Weak | 0.95% | 0.96% | 0.62% (2019) | 4 of 10 | 1.02% | 1.28% | 0.99% | watch | $20.54 | $35.01 | Duet |
| 91 | CPF | Weak | 0.94% | 0.89% | 0.59% (2020) | 3 of 10 | 0.84% | 1.16% | 0.20% | watch | $19.24 | $32.94 | Duet |
| 92 | FNRN | Weak | 0.93% | 0.94% | 0.73% (2016) | 5 of 10 | 1.11% | 1.16% | 0.54% | watch | $7.98 | $14.86 | Duet |
| 93 | SFBC | Weak | 0.93% | 0.87% | 0.47% (2024) | 3 of 10 | 0.64% | 0.81% | 0.79% | watch | $14.68 | $43.75 | Duet |
| 94 | FISI | Weak | 0.92% | 0.85% | -0.68% (2024) | 3 of 10 | 0.46% | 1.31% | 0.94% | watch | $23.71 | $35.21 | Duet |
| 95 | FMBM | Weak | 0.91% | 0.86% | 0.22% (2023) | 3 of 10 | 0.54% | 1.08% | 0.92% | watch | $14.59 | $43.74 | Duet |
|  | BCAL | Short | 0.91% | 0.89% | 0.17% (2024) | 2 of 4 | 0.95% | 1.39% |  | watch | $12.05 | $19.99 | Duet |
| 96 | BCML | Weak | 0.91% | 0.88% | 0.42% (2017) | 2 of 9 | 0.97% | 0.12% |  | watch | $10.37 | $27.12 | Duet |
| 97 | CHMG | Weak | 0.91% | 0.86% | 0.44% (2017) | 3 of 10 | 0.78% | 1.48% | 0.78% | watch | $42.53 | $69.63 | Duet |
| 98 | CCBG | Weak | 0.91% | 0.90% | 0.38% (2017) | 4 of 10 | 1.27% | 1.50% | 0.18% | watch | $25.24 | $44.19 | Duet |
| 99 | FUNC | Weak | 0.90% | 0.91% | 0.40% (2017) | 4 of 10 | 1.02% | 1.25% | 0.31% | watch | $26.35 | $38.34 | Duet |
| 100 | SHBI | Weak | 0.89% | 0.88% | 0.24% (2023) | 2 of 10 | 0.64% | 1.11% | -0.13% | watch | $12.61 | $19.53 | Duet |
| 101 | FXNC | Weak | 0.89% | 0.94% | 0.41% (2024) | 4 of 10 | 0.66% | 1.14% | 0.27% | watch | $14.78 | $26.27 | Duet |
| 102 | AUBN | Weak | 0.88% | 0.83% | 0.14% (2023) | 2 of 10 | 0.51% | 0.93% | 0.86% | watch | $11.53 | $29.10 | Duet |
| 103 | QNBC | Weak | 0.88% | 0.85% | 0.56% (2023) | 2 of 10 | 0.65% | -0.57% | 0.94% | watch | $24.97 | $40.71 | Duet |
| 104 | SFST | Weak | 0.88% | 0.93% | 0.35% (2023) | 4 of 10 | 0.48% | 0.96% | 0.52% | watch | $31.51 | $52.59 | Duet |
|  | LSBK | Short | 0.87% | 0.87% | 0.72% (2024) | 1 of 2 | 0.87% | 1.18% |  | watch | $5.08 | $18.91 | Duet |
| 105 | HFBL | Weak | 0.87% | 0.85% | 0.55% (2024) | 1 of 10 | 0.70% | 1.18% | 0.97% | watch | $12.03 | $21.20 | Duet |
| 106 | SMBK | Weak | 0.86% | 0.78% | 0.36% (2017) | 1 of 10 | 0.74% | 1.07% | 0.08% | watch | $22.24 | $39.92 | Duet |
| 107 | CFBK | Weak | 0.86% | 0.99% | 0.29% (2017) | 4 of 10 | 0.79% | 1.05% | -0.84% | watch | $18.70 | $30.80 | Duet |
| 108 | FCCO | Weak | 0.84% | 0.85% | 0.59% (2017) | 2 of 10 | 0.79% | 1.28% | 0.61% | watch | $16.76 | $29.27 | Duet |
| 109 | CFFN | Weak | 0.83% | 0.63% | -1.03% (2023) | 2 of 10 | 0.02% | 0.88% | 0.73% | watch | $4.18 | $6.94 | Duet |
|  | NBBK | Short | 0.83% | 0.69% | 0.24% (2023) | 0 of 4 | 0.65% | 1.08% |  | watch | $10.48 | $20.29 | Duet |
| 110 | RVSB | Weak | 0.83% | 0.89% | 0.24% (2024) | 4 of 10 | 0.55% | 0.50% | 0.02% | watch | $1.65 | $6.23 | Duet |
| 111 | PGC | Weak | 0.83% | 0.80% | 0.47% (2020) | 1 of 10 | 0.59% | 0.82% | 0.62% | watch | $21.74 | $37.11 | Duet |
| 112 | BOTJ | Weak | 0.82% | 0.77% | 0.49% (2017) | 0 of 10 | 0.88% | 1.19% | 0.55% | watch | $11.80 | $23.75 | Duet |
| 113 | FRAF | Weak | 0.81% | 0.80% | 0.19% (2017) | 2 of 10 | 0.76% | 1.27% | 0.75% | watch | $25.18 | $64.99 | Duet |
| 114 | MPB | Weak | 0.81% | 0.85% | 0.64% (2017) | 2 of 10 | 0.88% | 1.05% | 0.67% | watch | $20.68 | $29.66 | Duet |
| 115 | CBFV | Weak | 0.80% | 0.70% | -0.78% (2020) | 2 of 10 | 0.92% | 1.14% |  | watch | $14.29 | $35.78 | Duet |
| 116 | ISBA | Weak | 0.79% | 0.81% | 0.58% (2020) | 1 of 10 | 0.81% | 1.00% | 0.85% | watch | $15.44 | $33.15 | Duet |
| 117 | MSBI | Weak | 0.78% | 0.55% | -1.77% (2025) | 3 of 10 | -0.16% | 1.23% |  | watch | $12.46 | $26.09 | Duet |
| 118 | ORRF | Weak | 0.77% | 0.87% | 0.49% (2016) | 4 of 10 | 1.06% | 1.57% | -0.00% | watch | $26.57 | $36.77 | Duet |
|  | CPBI | Short | 0.75% | 0.65% | 0.38% (2023) | 0 of 3 | 0.65% | 0.95% |  | watch | $3.81 | $20.20 | Duet |
| 119 | CZWI | Weak | 0.74% | 0.72% | 0.31% (2017) | 1 of 10 | 0.76% | 0.77% | 0.00% | watch | $9.86 | $20.35 | Duet |
|  | TCBX | Short | 0.73% | 0.82% | 0.52% (2021) | 2 of 6 | 1.04% | 1.27% |  | watch | $24.61 | $33.65 | Duet |
| 120 | CBAN | Weak | 0.73% | 0.76% | 0.63% (2017) | 0 of 10 | 0.78% | 1.08% | 0.38% | watch | $10.67 | $17.25 | Duet |
| 121 | ISTR | Weak | 0.73% | 0.74% | 0.33% (2021) | 1 of 10 | 0.72% | 1.33% |  | watch | $15.97 | $24.83 | Duet |
| 122 | RMBI | Weak | 0.72% | 0.52% | -1.53% (2019) | 0 of 8 | 0.69% | 0.44% |  | watch | $4.19 | $13.52 | Duet |
| 123 | HTB | Weak | 0.72% | 0.76% | 0.25% (2018) | 4 of 10 | 1.23% | 1.51% | 0.16% | watch | $23.65 | $39.26 | Duet |
| 124 | EQBK | Weak | 0.70% | 0.51% | -1.88% (2020) | 3 of 10 | 0.58% | 1.35% |  | watch | $26.66 | $41.70 | Duet |
| 125 | OBMT | Weak | 0.67% | 0.84% | 0.47% (2024) | 3 of 10 | 0.56% | 0.66% | 0.54% | watch | $8.33 | $18.62 | Duet |
| 126 | MGYR | Weak | 0.64% | 0.61% | 0.19% (2016) | 2 of 10 | 0.91% | 1.21% | 0.18% | watch | $9.79 | $21.25 | Duet |
| 127 | PROV | Weak | 0.60% | 0.55% | 0.18% (2018) | 0 of 10 | 0.58% | 0.52% | 1.07% | watch | $4.86 | $17.50 | Duet |
|  | CARE | Short | 0.60% | 0.43% | -1.10% (2020) | 1 of 6 | 0.58% | 3.43% |  | watch | $11.93 | $25.64 | Duet |
| 128 | WNEB | Weak | 0.59% | 0.64% | 0.28% (2016) | 1 of 10 | 0.53% | 0.72% | 0.44% | watch | $3.91 | $12.13 | Duet |
| 129 | MYFW | Weak | 0.55% | 0.62% | 0.18% (2023) | 1 of 9 | 0.30% | 0.73% |  | watch | $8.31 | $27.92 | Duet |
| 130 | RBKB | Weak | 0.54% | 0.45% | -0.67% (2024) | 0 of 9 | 0.15% | 0.76% |  | watch | $3.80 | $12.46 | Duet |
| 131 | FUSB | Weak | 0.51% | 0.47% | -0.07% (2017) | 0 of 10 | 0.70% | 0.65% | 0.03% | watch | $6.54 | $16.45 | Duet |
| 132 | KRNY | Weak | 0.46% | 0.40% | -1.10% (2024) | 0 of 10 | -0.08% | 0.52% |  | rejected |  | $7.45 | Duet |
| 133 | ASRV | Weak | 0.38% | 0.35% | -0.24% (2023) | 0 of 10 | 0.13% | 0.71% | 0.44% | watch | $2.02 | $4.77 | Duet |
|  | ECBK | Short | 0.38% | 0.42% | 0.30% (2024) | 0 of 5 | 0.40% | 0.80% |  | watch | $3.32 | $20.67 | Duet |
|  | PDLB | Short | 0.33% | 0.31% | -1.51% (2022) | 1 of 6 | 0.48% | 1.37% |  | too hard |  | $19.39 | Duet |
|  | SRBK | Short | 0.26% | -0.07% | -1.30% (2024) | 0 of 4 | -0.19% | 0.36% |  | watch | $1.46 | $18.01 | Duet |
|  | AVBC | Short | 0.16% | 0.16% | -0.12% (2025) | 0 of 2 | 0.16% | 1.04% |  | watch | $8.57 | $19.94 | Duet |
|  | AVBH | Short | 0.05% | 0.05% | -0.80% (2025) | 0 of 2 | 0.05% | 1.30% |  | watch | $20.29 | $32.35 | Duet |
|  | WSBK | Short | -0.00% | -0.00% | -0.10% (2025) | 0 of 2 | -0.00% | 0.45% |  | watch | $1.50 | $14.59 | Duet |

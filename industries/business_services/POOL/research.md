# POOL — Pool Corporation: research

> **Current buy price: $109.57** (2026-12-29: fair value $156.52 less a 30% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

Lean deep dive, 2026-12-18 (Duet thread). Numbers in USD. Plain-English doc: https://claude.ai/artifact/RzbwbrfTfWXmS2m2M1fPmb

## Decision

**Watch. Buy price $99.97 (≈ $100) vs $199.25 close 2026-12-17** (~$203 intraday 12-18). Expected return at today's price
~6%/yr. Retained earnings test fails. Risk medium, 30% margin of safety. Full numbers: `valuation.md`.

## Business

- [Fact: Q4 2025 call, Feb 2026] Largest US wholesale distributor of swimming pool supplies, equipment, chemicals and
  building materials (~450 sales centres), plus own/exclusive brands. 2025 pool product mix: maintenance ~64%,
  renovation/remodel ~22%, new construction ~14%. Building materials 12% of sales.
- [Inference] Moat = scale and branch density: biggest buyer from a few pump/heater/filter makers, nearest stock for
  thousands of small contractors. Maintenance demand follows the installed base (~5.5m in-ground pools [Reference]), not the
  economy. New construction and remodel follow housing and rates.

## Cycle

- [Fact: Q4 2025 call] ~60,000 new US pools in 2025 (mid-single-digit decline), about half the pandemic peak and ~40% below
  2022; 2026 assumed flat. New construction cut 2025 sales by ~2–3%.
- [Fact: Webull, checked vs releases] Sales $3.20B (2019) → $6.18B (2022 peak) → $5.29B (2025). Net margin 5.8–8.2%
  (2016–19), 12% (2021–22), 7.7% (2025).
- [Fact: Q3 2026 8-K] 9M 2026 sales $4.47B (+4%, mostly ~3% price), net income $364.4M (−3%), diluted EPS $10.02 (+1%),
  gross margin 29.3%. 2026 EPS guide $10.66–10.96 (incl. $0.21 CEO transition costs).

## Quality

| Year | Equity at start ($M) | Net income ($M) | ROE on start equity |
|---|---|---|---|
| 2021 | 640 | 651 | 102% |
| 2022 | 1,071 | 748 | 70% |
| 2023 | 1,235 | 523 | 42% |
| 2024 | 1,313 | 434 | 33% |
| 2025 | 1,274 | 406 | 32% |

ROE is flattered by buybacks keeping equity small ($1.19B equity vs ~$7.2B market value). [Inference]

**20-cent test — fails.**
- Repo standard (2020–2025, `valuation.py`): kept $786M, net income +$40M → **5c per $1**.
- Per share 2016–2025 (EPS − DPS kept, buybacks counted as kept): $63.61 kept, EPS +$7.38 → **12c**.
- Company totals 2016–2025 (buybacks as payout): $882M kept, NI +$257M → 29c, but this window starts before COVID and the
  kept money includes the ~$790M Heritage Pool Supply purchase (2021) funded with debt.
- [Inference] Recent failure is mostly the fall from the 2021–22 peak, not bad spending; still, money kept since 2020 has not
  raised profit.

## Capital allocation, debt

- [Fact: Q4 2025 release] 2025 buybacks $341M + dividends ~$185M > operating cash flow $366M; debt +$249M to ~$1.2B.
  Leverage 1.67x EBITDA (target 1.5–2x).
- [Fact: Q1 2026 10-Q] $800M revolver + $500M term loan (amortises from Sep 2027, due Sep 2029), $90M term facility (due Sep
  2029), $300M receivables facility (to be refinanced). $271M buyback authorisation left (Apr 2026).
- [Fact: Q3 2026 8-K] Debt ~$1.2B at Sep 30 2026 (+$105M y/y); 9M 2026 buybacks $198M, dividends $140M; quarterly dividend
  raised 4% to $1.30.

## Issues

- **CEO change** [Fact: 8-K 2026-05-04]: Peter Arvan stepped down May 4 2026 after nine years; John Watwood (ex Motion
  Industries/GPC, joined Jan 2026) CEO; chair John Stokely made executive chair; no reason given; investor day postponed.
- **FTC** [Fact: FTC 2011 complaint, 2012 final consent order]: charged with pressuring manufacturers not to supply new
  distributors; settled with an order banning it. [TODO: the brief mentioned a 2023 FTC case; I could not confirm one. Q1
  2026 10-Q says no pending matter is expected to be material.] Private damages suits followed in 2012 [Reference].
- Housing and interest-rate exposure for new pools and remodels; supplier concentration (a few equipment makers).
- No dishonesty red flags found.

## Valuation (see `valuation.md`)

- Normal owner earnings $390M [Inference]: ~7.5% net margin on ~$5.4B sales (2026 guide ≈ $10.8 × 36M shares ≈ $390–395M
  net income) + D&A ~$45M − upkeep capex ~$50M.
- Growth 6%/yr (price 2–3%, installed base and share 1–2%, buybacks). Exit 17x EV/OE, 10% discount rate.
- Intrinsic $156.52; after 30% MOS $109.57; 20%-a-year price $99.97 → **buy price $99.97**. EV/OE today 21.5x.
- Recovery case (8% growth): $111.49 at 17x, $130.68 at 20x. Today's price needs ~25x held.

## Review

Q4 2026 results (late Feb 2027) and FY2026 10-K; or price below ~$130.

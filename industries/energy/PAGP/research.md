# Plains GP Holdings, L.P. (Class A) (PAGP) — research

> **Current buy price: $13.78** (2026-12-29: fair value $21.20 less a 35% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

Updated: 2026-12-23 · Outcome: **Watch**, buy price **$5.01** · price $26.1 (Dec 22 close) · intrinsic $21.20 · 3.5% a year at today's price · Industry: energy

Lean deep dive (Duet, from the gap queue, over-$300M industrials/business services). Numbers: Webull annual statements FY2020-2025, Q3 2026 balance sheet, Webull price; equity = Webull book value per unit x units

## Business and record
- Duet 2026-12-23 (gap queue): PAGP owns the general partner and LP interests of Plains All American (PAA); each Class A share is economically about one PAA unit [Reference], so this file reuses the PAA valuation (owner earnings, debt, 708M units) with the PAGP price. PAGP pays a 1099 instead of a K-1 and trades ~7% above PAA ($26.19 vs $24.51 on Dec 23). PAA notes: Lean deep dive 2026-12-22 (Duet mid/small cap lane). Crude oil pipelines, terminals and storage, mostly in the Permian; sold its Canadian NGL business to Keyera and bought Epic Crude [Reference]. Q3 2026 debt 9,920, preferred 800, minority interest 3,190, cash 879. Distribution ~$1.64 a year.

## Valuation
- [Inference] Owner earnings normalized ~$2100M; EV/OE 15.1x (OE yield 6.6%). Growth 3% a year for 5 years, then 0%; exit 11x; margin of safety 35%.
- Method: Input for tools/valuation.py. USD millions; price USD/unit; units millions (PAA units, including those PAGP holds). OE basis: [Inference] MLP, little entity tax. 2025 operating profit 1,434 (still including the NGL business sold to Keyera in early 2026 [Reference]) less ~$250M NGL profit plus ~$150M from Epic Crude (bought 2025) = ~1,330; reported maintenance capex (~$250M [Reference]) is far below depreciation (953), so the gap is credited (cross-check: EBITDA ~2.45B after the NGL sale, less ~250 maintenance and ~50 tax): OE ~2,100 before interest, of which ~330 a year goes to the minority partners (Plains Oryx) carried below as minority interest.

## Verdict
**Watch at $5.01.**

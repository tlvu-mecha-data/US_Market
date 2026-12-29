# GCT — GigaCloud Technology Inc. (Class A)

> **Current buy price: $56.65** (2026-12-29: fair value $94.41 less a 40% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | transportation (logistics) [Guess: 95% of service revenue is logistics; see below] |
| Exchange | Nasdaq |
| Updated | 2026-12-17 |
| Status | **Hold** (101 shares, cost ~$36.41; short 1× $55 call to 2028-01-21; see `portfolio/holdings.md`) |
| Intrinsic value (USD/share) | $94 (this repo's tool, base case) · owner's 12× trigger range $53–72 (2026-11-05) |
| Old buy price, before 2026-12-29 (USD/share) | **$51** (20%-a-year price; the 40% MOS price is $57) |
| Risk / margin of safety | high / 40% (founder holds 71.1% of votes; China-linked supply chain; tariffs; HFCAA) |
| ROE on start-of-year equity (3y avg) | 41.8% |
| $ earned per $1 retained (2022–2025) | $0.52 (passes $0.20; starts from a weak FY2022, so flattered) |

> Labels: **[Fact]** with a source in company filings · **[Inference]** our own reasoning · **[Reference]** third party, not verified.

## Where the research lives

The full analysis is the owner's own file from the my-agent repo, copied unchanged to
[`data/my_agent_research_gct.md`](data/my_agent_research_gct.md) (841 lines; rebuilt from filings 2026-08-28, Q3 2026
read 2026-11-05). Start with its header, §8 (verdict) and §9 (Q3 2026). No new 10-Q or 10-K since 2026-11-05;
the next is FY2026, ~late February 2027.

## 0. Thesis summary (from the owner's file)

- **How it makes money [Fact, 10-K FY2025]:** a B2B marketplace for large furniture plus the logistics behind it.
  Platform commission is only 1.5% of revenue; 95% of "service revenue" is last-mile delivery, warehousing and freight.
  ~42% of revenue is "off-platform": selling its own inventory on Amazon, Wayfair, Walmart and others.
- **Why it is good:** ROIC 25% with leases capitalised, capex 0.6% of revenue, no debt, $417M net cash,
  share count −11% in 18 months, SBC low.
- **Management:** founder controls 71.1% of votes; pay and incentives not yet read (DEF 14A).
- **Biggest risks:** drift from marketplace to wholesale (falsifier #1), falling take rate, cash conversion,
  tariffs and China exposure, HFCAA.
- **Decision of record (2026-09-01):** hold to the call's expiry, 2028-01-21.

## 1. Latest quarter (Q3 2026, 10-Q filed 2026-11-05) — from the owner's file §9

- Revenue +27.3%, gross margin 24.85% (+169 bp), net income +36.1%, diluted shares −4.7%.
- ⭐ Falsifier #1 reversed: off-platform 46.8% → 42.5% of revenue, down in dollars too.
- ⚠️ Cash conversion broke: 9-month operating cash flow −34% while net income +33% ($88.6M working-capital swing:
  inventory and prepayments). TTM owner earnings $123.6M vs $177.8M in FY2025.
- ⚠️ SBC 9-month $12.5M vs $4.6M (+171%).

## 2. Valuation

**Owner's trigger** (12× owner earnings + net cash $417.2M, ÷ 35.62M shares): **$53.34** on TTM, **$71.62** on FY2025.
Spot $66.46 (2026-12-17 close) sits inside that range, at **~13× EV / normalised owner earnings**.

**This repo's tool** (`valuation.md`): owner earnings $150.7M = midpoint of TTM and FY2025 [Guess, the owner's file says the
right base depends on Q4 cash conversion], growth 8% [Guess], exit 12×, 60% of owner earnings returned, discount 10%,
MOS 40% (high risk):

| | Per share |
|---|---:|
| Intrinsic value | $94 |
| After 40% margin of safety | $57 |
| Highest price for 20% a year | **$51** |
| **Buy price** | **$51** |
| Expected return at $66.46 | ~11% a year |

Operating leases ($474.7M) are left out of EV because warehouse rent is already a cost inside owner earnings
(the owner's §9 method). Including them would lower every figure above.

**The covered call [Inference]:** at $66.46 the short $55 call is ~$11.5 in the money. If assigned, 100 shares go at $55
(+ the $8.29/share premium received = $63.29, the owner's "call ceiling"). The stock is now above both the ceiling and
the TTM-based trigger.

## 3. Falsifiers (owner's file §9-vi, status 2026-11-05)

| # | Threshold | Q3 2026 | Status |
|---|---|---:|---|
| 1 | Off-platform > 50% of revenue | 42.5% | Reversed, 7.5 pt away |
| 2 | 1P revenue growth < 0% two quarters | +9.1% | Improved |
| 3 | Service gross margin < 10% two quarters | 15.3% | Improved |
| 4 | Commission ÷ 3P GMV < 2.10% | FY2025 2.31% | Annual; FY2026 10-K |
| 5 | S&M > 9% of revenue, full year | 8.55% (9M) | ⚠️ 0.45 pt from the line |
| 6 | Lease-adjusted ROIC < 15% | FY2025 25.2% | Annual |
| 7 | FCF ÷ net income < 70%, trailing 4 quarters | 80.4% | ⚠️ 9-month alone 57% |
| proposed | Operating cash flow < 60% of net income, trailing 4 quarters | | Owner's file suggests adding it |

## 4. Open items

- TODO: FY2026 10-K (~Feb 2027): does operating cash flow convert back (sets the owner-earnings base)?
- TODO: DEF 14A — what the founder is paid to maximise.
- Concentration: GCT and ADBE together were ~72% of equities in the owner's files (2026-09-01).

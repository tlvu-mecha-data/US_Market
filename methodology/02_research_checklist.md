# 02 — Research checklist for one company

Funnel: stop as soon as you hit a reason for Too hard or Rejected. Don't waste time.

## Step 0 — Quick screen (≤ 30 minutes)

- [ ] Can I say what the company sells, to whom, in 3 sentences? No → **Too hard**.
- [ ] 10-year history (SEC EDGAR): revenue, net income, operating cash flow, capex, SBC, debt, diluted shares, equity.
- [ ] Average ROE on **beginning-of-year equity** over 5 years ≥ ~15%, without heavy debt?
- [ ] Retained earnings test: each $1 retained over 5 years added ≥ $0.20 of yearly earnings?
- [ ] Cumulative operating cash flow over 5–10 years ≥ ~80% of cumulative net income (profits turn into cash)?
- [ ] Diluted share count falling or flat? Rising fast (SBC, acquisitions paid in stock) is a warning.
- [ ] Obvious red flags (`04_red_flags.md`)? Yes → **Too hard**.

## Step 1 — The business

- [ ] Revenue and operating profit by segment, product and geography (10-K Item 1, Item 7 and segment note).
- [ ] Value chain: key inputs, suppliers, customers, channels. Customer and supplier concentration (10-K risk factors).
- [ ] Revenue drivers: volume × price. What does the company control?
- [ ] Cost structure: fixed vs variable, operating leverage.
- [ ] Capital needs: working capital, maintenance vs growth capex.
- [ ] Industry: size, growth, competition, market share, barriers to entry, regulation. **Tailwind or headwind?**

## Step 2 — Quality and moat (against peers)

- [ ] ROIC, ROE (beginning equity), gross and operating margin for 10 years vs 3–5 peers (`industries/<industry>/_industry.md`).
- [ ] What is the moat? What numbers prove it (steadier margins, higher ROIC, rising share)?
- [ ] Is the moat widening or narrowing?
- [ ] Cyclicals: position on the cost curve; results in bad years (2008–09, 2015–16, 2020, 2022–23 by industry).

## Step 3 — Management and governance

- [ ] Who runs it, who controls it? Insider ownership (proxy statement DEF 14A), insider buying and selling (Form 4).
- [ ] **Honesty:** compare past guidance and shareholder letters with what happened. Do they admit mistakes?
- [ ] **Pay:** proxy statement — is pay high vs profit? Do bonuses reward per-share value, or adjusted EBITDA and size?
- [ ] **SBC** as a share of revenue and of free cash flow; net dilution after buybacks.
- [ ] **Capital allocation for 10 years:** where did the cash go (reinvestment, acquisitions, dividends, buybacks, debt paydown)?
      Were buybacks done below intrinsic value? Did acquisitions earn their cost of capital (look for goodwill write-downs)?
- [ ] Related-party transactions (proxy statement), dual-class shares, poison pills.
- [ ] Auditor opinion, auditor changes, restatements, material weaknesses (10-K Item 9A), SEC comment letters.

## Step 4 — Financials and owner earnings

- [ ] Owner earnings for 5–10 years (`03_valuation.md`): net income + D&A − maintenance capex − ΔWC ± one-offs (SBC is already a cost inside GAAP net income; don't add it back, don't deduct it twice).
- [ ] Earnings quality: one-off gains, "adjusted" vs GAAP gap, capitalised costs, pension assumptions.
- [ ] Balance sheet: net debt / EBITDA, debt maturities, leases, off-balance-sheet items, can it survive 2 bad years?
- [ ] Receivables, inventory, goodwill and "other assets" growing faster than revenue?

## Step 5 — Invert

- [ ] List 5 ways this investment could lose money permanently.
- [ ] Bad case: how far could owner earnings fall? Does the company survive without issuing shares?
- [ ] Policy, technology, customer and controlling-shareholder risks.

## Step 6 — Valuation and decision

- [ ] Fill `valuation.yaml`, run `tools/valuation.py` → intrinsic value, expected return, buy price, ROE and retained earnings test.
- [ ] Compare EV/OE now with the company's own history and with peers.
- [ ] Pabrai checklist (`07_pabrai_checklist.md`) before buying.
- [ ] Decision: **Watch / Hold / Too hard / Rejected** → update `portfolio/` and `portfolio/decision_log.md`.

## Documents to read (priority order)

1. 10-K filings for 5–10 years (Items 1, 1A, 7, 8 and the notes), the latest 10-Q.
2. Shareholder letters and annual reports (5 years).
3. Proxy statements (DEF 14A): pay, ownership, related parties.
4. 8-K filings: acquisitions, management changes, restatements. Form 4: insider trades.
5. Earnings call transcripts and investor day decks.
6. Third party: analyst reports, press, forums. **Reference only; verify.**

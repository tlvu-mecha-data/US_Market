---
name: portfolio-review
description: Regular review of the watchlist and holdings - update prices, check which tickers reached the buy price, flag new 10-K/10-Q filings and company events. Use when asked "how is the portfolio", "anything at its buy price", or for a weekly / quarterly review.
---

# Portfolio review

1. List tickers with `status` watch or hold: `grep -l "status: \(watch\|hold\)" industries/*/*/valuation.yaml`.
2. Update prices: Webull connector first — `mcp__Webull__get_stock_snapshot` with all tickers comma-separated (≤100 per call),
   category US_STOCK; if `trade_status` is RTH (market open) use `pre_close`, else `close`, dated the last completed session;
   pipe `TICKER PRICE DATE` lines into `python3 tools/prices.py set-many "Webull close"`. Fallback: `python3 tools/prices.py fetch --all` (Yahoo). If it fails, use a close price from a reliable public source with
   `python3 tools/prices.py set`, or say clearly that prices are stale.
3. For each ticker, check for a **new 10-K / 10-Q / 8-K / proxy** since `updated` (EDGAR submissions). If there is one: read it,
   log it in `notes.md`, judge the effect on the thesis, update `valuation.yaml` (skill `valuation`).
4. Run `python3 tools/portfolio.py`.
5. Report:
   - Tickers at the buy price (✅) or within 10% of it, with the thesis and risks restated.
   - News that changes a thesis or intrinsic value.
   - Holdings far above intrinsic value.
   - Data older than 6 months that needs a revaluation.
6. Commit: `Portfolio review <date>`.

---
name: research-company
description: Deep research on one US listed company the repo's value investing way (owner mindset, peer comparison, management check, ROE on start-of-year equity, retained earnings test, owner earnings, EV/OE valuation). Use when asked to research, analyse or judge a ticker.
---

# Research a company

Input: ticker (and industry if known). Follow the order and **stop early** when the company lands in Too hard or Rejected.

1. **Set up the folder.** If `industries/*/<TICKER>/` doesn't exist → pick the industry by where most profit comes from
   (`industries/README.md`) and run `python3 tools/new_company.py <TICKER> <industry> "<Name>"`. Read `methodology/` if not
   read yet in this session.
2. **Gather data** per `methodology/05_data_sources.md`:
   - 10 years of annual financials from SEC EDGAR companyfacts (use the screening code in `screen/` if it has a fetch helper),
     checked against the latest 10-K for net income, equity, D&A, capex, SBC, diluted shares.
   - Primary documents: 10-K (Items 1, 1A, 7, 8, 9A), proxy statement, shareholder letters, recent 8-Ks and Form 4s.
   - Log every document read in `notes.md`.
3. **Quick screen** (Step 0 of `methodology/02_research_checklist.md`; for a bank use 10-year ROA against other banks, `methodology/06_banks.md`, instead of ROE): ROE on start-of-year equity, retained earnings test,
   cash conversion, dilution, red flags. Serious flag or can't understand it → add to `portfolio/too_hard.md` and
   `portfolio/decision_log.md`, set `status: too_hard` and `too_hard_reason`, stop and report why.
4. **Write `research.md`** sections 1–5. Required:
   - [Fact] / [Inference] / [Reference] labels; cite a document for every important number and claim.
   - Peer table with ≥ 3 industry peers; update the peer table in `industries/<industry>/_industry.md` too.
   - Guidance vs results, capital allocation history, SBC and dilution, related parties, pay.
   - Invert section: at least 5 ways to lose money.
5. **Value** with the `valuation` skill.
6. **Decide** (Watch / Hold / Too hard / Rejected), write section 0 (summary) and section 7. Set `status` in `valuation.yaml`,
   run `python3 tools/portfolio.py`, add an entry to `portfolio/decision_log.md`. Update `industries/industry_status.yaml`
   if this was a suggested ticker.
7. Commit: `<TICKER>: first research, <decision>` (with the generated files).

Report to the person: decision, 3–5 main reasons, biggest risk, buy price, and anything **not verified** that needs data.

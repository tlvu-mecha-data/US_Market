# screen/

Buffett/Munger first-pass screen of US-listed companies from SEC EDGAR data.

    pip install pandas requests
    python3 -m screen.run_screen            # ~6 minutes first run, cached after
    python3 -m screen.sec_client KO         # print 10+ years of financials for one ticker

- `sec_client.py` - the repo's SEC client. `get_annual_financials(ticker)` returns one row per fiscal year.
- `industries.py` - SIC code -> industry, wind rating (tailwind/headwind) and too-hard flag. Ratings are judgement calls; edit them.
- `metrics.py` - ROE on beginning-of-year equity, return on retained earnings, debt, dilution, cash conversion; pass/fail rules at the top.
- `known_issues.csv` - hand-kept list of companies with known problems (`avoid` sends them to the too hard pile).
- `REPORT.md` - latest results, tailwind industries first.

Outputs: `data/screen_results.csv` (all companies), `data/too_hard.csv` (fails + too hard, with reasons), `data/industries.csv` (industry map with counts).
Raw SEC downloads are cached in `data/sec/` (not committed). Set `SEC_USER_AGENT="Your Name you@example.com"` to identify yourself to the SEC.

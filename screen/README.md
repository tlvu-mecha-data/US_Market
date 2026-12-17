# screen/

Tools that pull SEC EDGAR data and sort the US market into the industry folders.

    pip install pandas requests
    python3 -m screen.classify_all     # sort every NYSE/Nasdaq company into industries/ (about 20 min first run, cached after)
    python3 -m screen.sec_client KO    # print 10+ years of financials for one ticker

- `sec_client.py` - the repo's SEC client. `get_annual_financials(ticker)` returns one row per fiscal year.
- `classify_all.py` - writes `data/company_industries.csv`, `industries/<folder>/_companies.md`, `industries/_unassigned.md` and `screen/INDUSTRY_MAP.md`.
- `industries.py` - SEC industry code (SIC) -> sub-industry -> folder.
- `industry_overrides.csv` - hand fixes where the SEC code misleads (put a company where most profit comes from). Edit and re-run.
- `metrics.py`, `run_screen.py`, `known_issues.csv` - ROE (beginning-of-year equity) and retained-earnings calculations, kept for the per-industry reviews. Not used as a pass/fail screen.

Raw SEC downloads are cached in `data/sec/` (not committed). Set `SEC_USER_AGENT="Your Name you@example.com"` to identify yourself to the SEC.

---
name: industry-comparison
description: Build or update an industry analysis and the peer table (margins, ROIC, ROE on start-of-year equity, retained earnings test, leverage, cash conversion, SBC, EV/OE) to find the best business in a US industry and confirm its tailwind or headwind. Use to study an industry, screen candidates in it, or before deep research on a company.
---

# Industry comparison

1. Open `industries/<industry>/_industry.md`. New industry: create the folder from `templates/industry.md` and add it to
   `industries/README.md`.
2. Section 1 "Industry economics": how it makes money, supply and demand, cycles, cost drivers, regulation. **Confirm or change
   the wind** (tailwind / neutral / headwind) with evidence, and update `Wind:` plus the README table.
3. List the listed US companies of real size in the industry; note multi-industry companies.
4. Pull 5–10 years of data (SEC EDGAR; use the screening output in `data/` if present). Fill the peer table: gross and operating
   margin, ROIC, ROE on start-of-year equity, $ earned per $1 retained, net debt / EBITDA, CFO / net income, SBC / revenue,
   industry KPIs (section 2), EV/OE now and its history. **Write the date of the data.** Cyclicals: add a bad-year column.
5. Section 4 "Verdict": rank business quality with numbers; suggest 1–3 names for deep research (`research-company`);
   obvious red flags → propose adding to `portfolio/too_hard.md`.
6. Update `industries/industry_status.yaml` (status, date, best, suggested) and `portfolio/research_queue.md`.
7. Commit: `Industry <industry>: peer table`.

Remember: compare only **within the industry** and with the company's **own history**.

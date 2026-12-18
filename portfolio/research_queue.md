# Research queue

Order: tailwind industries first, then neutral, then headwind. Within an industry, the companies that pass the screen
(ROE on start-of-year equity, retained earnings test, no red flags) go first.

## Two workers, one queue (Murphy, 2026-12-18)

Research runs without stopping, until usage runs out, split between two workers so nothing is done twice:

- **US_Market**: Murphy's Claude Code project. It owns **whole industries** (the industry study and every company in it). It
  works until its 5-hour usage limit, then carries on after the reset.
- **Duet**: Murphy's us-market channel in Claude Duet. It runs up to three company deep dives at a time, on industries it owns.

Rules for both workers:

1. **Check this file before starting anything.** Only start rows whose Owner is you. Never start a row the other worker owns.
2. Before starting, set the row's Status to `in progress` and push; when finished, set `done`, strike the ticker through and
   write "Done <date>: <decision>, buy price $X" in the Why column. Pull the latest copy right before every edit.
3. Take your open rows in priority order. Inside an industry: big companies first (to learn how it works), then small and
   mid-size companies with good growth (Murphy's preferred hunting ground).
4. When an **industry study** row is done, the study **replaces the provisional company rows** of that industry with its own
   picks, same Owner. Companies it sends to the too hard pile leave the queue.
5. When a worker has no open rows left, it takes the **next unowned industry** in the order below, writes its name as Owner on
   that row, pushes, and only then starts.
6. Rows marked `later` wait for the event named in the row.

Industry order for what is left (most predictable cash flows first, our rule 2) [Inference: chosen 2026-12-18; Murphy can
change it]. Tailwind: aerospace_defense (Duet), industrial_machinery (US_Market), medical_devices (Duet), building_construction
(US_Market), software (US_Market), internet_platforms, semiconductors (Duet). Then neutral in the order of `industries/README.md`
(tech_hardware, it_services, banks, insurance, asset_managers_brokers, pharma_biotech, healthcare_services, life_science_tools,
beverages, retail, restaurants_leisure, apparel_luxury, transportation, business_services, energy, real_estate, homebuilders,
conglomerates), then headwind (food_household, autos, materials, telecom_cable, media_entertainment). Industries with no owner
below are free for whichever worker runs out first (rule 5).

| Priority | Ticker | Industry | Wind | Owner | Status | Why it is in the queue | Added |
|---|---|---|---|---|---|---|---|
| 2 | ~~MCO~~ | financial_data_exchanges | tailwind | US_Market | done | Done 2026-12-17: Watch, buy price $152 | 2026-12-17 |
| 3 | ~~SPGI~~ | financial_data_exchanges | tailwind | US_Market | done | Done 2026-12-17: Watch, buy price $169 | 2026-12-17 |
| 4 | ~~MSCI~~ | financial_data_exchanges | tailwind | US_Market | done | Done 2026-12-17: Watch, buy price $182 | 2026-12-17 |
| 5 | ~~TW~~ | financial_data_exchanges | tailwind | US_Market | done | Done 2026-12-17: Watch, buy price $47 | 2026-12-17 |
| 6 | ~~CBOE~~ | financial_data_exchanges | tailwind | US_Market | done | Done 2026-12-17: Watch, buy price $147 | 2026-12-17 |
| 7 | ~~BR~~ | financial_data_exchanges | tailwind | US_Market | done | Done 2026-12-17: Watch, buy price $94 | 2026-12-17 |
| 8 | ~~MORN~~ | financial_data_exchanges | tailwind | US_Market | done | Done 2026-12-18: Watch, buy price $98 | 2026-12-17 |
| 9 | ~~NDAQ~~ | financial_data_exchanges | tailwind | US_Market | done | Done 2026-12-18: Watch, buy price $34 | 2026-12-17 |
| — | ~~FICO~~ | financial_data_exchanges | tailwind | US_Market | done | Deep dive 2026-12-18: Watch at $209 (high risk); revisit after Q1 FY2027 results and lenders' 2027 pricing choices | 2026-12-18 |
| 10 | ~~HUBB~~ | electrical_equipment | tailwind | US_Market | done | Done 2026-12-18: Watch, buy price $120 (valued on normal 19% margin); review on FY2026 10-K (mid-Feb 2027) | 2026-12-18 |
| 12 | ~~POWL~~ | electrical_equipment | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $51 (valued on normal 15% margin; price $166) | 2026-12-18 |
| 13 | ~~NEE~~ | utilities | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $32.50 (20%-a-year price $41); review after Dominion merger orders Jan 2027 | 2026-12-18 |
| 11 | ~~ETN~~ | electrical_equipment | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $115 | 2026-12-18 |
| 14 | ~~WEC~~ | utilities | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $48 (20%-a-year price $67–70); review after FY2026 results and the ICC ruling on the Illinois settlement | 2026-12-18 |
| 15 | ~~ATO~~ | utilities | tailwind | US_Market | done | Done 2026-12-18 by US_Market (finished before the split; Duet can stop): Watch, buy price $66.14 (price $163). Duet finished a fuller 10-K review the same day: Watch, buy price $61 (EPS normalised for FY2026 one-offs, 30% margin for the ~$17B financing need); $61 now stands | 2026-12-18 |
| 16 | ~~AWR~~ | utilities | tailwind | US_Market | done | Done 2026-12-18 by US_Market (finished before the split; a Duet deep dive on AWR also ran the same day, so it was done twice): Watch, buy price $32.92 (price $90) | 2026-12-18 |
| 17 | ~~VRT~~ | electrical_equipment | tailwind | Duet | done | Done 2026-12-18 by Duet: Watch, buy price $75 (intrinsic $125; price $190). Great business at a boom; normal margin 18% vs 24% now | 2026-12-18 |
| 18 | ~~CEG~~ | utilities | tailwind | US_Market | done | Done 2026-12-18 by US_Market (finished before the split): Watch, buy price $62.86 on normalised EPS (price $268) | 2026-12-18 |
| 18a | ~~NJR~~ | utilities | tailwind | US_Market | done | Done 2026-12-18: Watch, buy price $27.10 (price $51; best expected return of the utilities, ~10%/yr) | 2026-12-18 |
| 18b | ~~IDA~~ | utilities | tailwind | US_Market | done | Done 2026-12-18: Watch, buy price $50.25 (price $136) | 2026-12-18 |
| 19 | ~~(industry study)~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-18: tailwind confirmed for commercial aftermarket; defense budget up but Jan 2026 order can bar dividends/buybacks. Picks below replace the provisional rows | 2026-12-18 |
| 20 | ~~GE~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $102 (intrinsic $157; price $331.85). Best aftermarket franchise, priced for the boom; review after FY2026 10-K (late Jan 2027) | 2026-12-18 |
| 21 | ~~HEI~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $92 (intrinsic $131; HEI $344, HEI.A ~$253). Best record in the industry, priced for the boom; prefer Class A (same profits, 1/10 vote, ~27% cheaper); review after Q1 FY2027 | 2026-12-18 |
| 22 | ~~TDG~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $478 (intrinsic $839; price $1,252). Best margins in the folder; judged on ROIC (21%) and return on capital added (23c pre-tax) as equity is negative; net debt 5.8× EBITDA; review at Q1 FY2027 (Feb 2027) | 2026-12-18 |
| 23 | ~~GD~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $200 (intrinsic $305; price $359.28). Steadiest prime, net debt $2.6B, backlog $220B; not named under the Jan 2026 payout order so far, submarines years late; review on FY2026 10-K (late Jan 2027) | 2026-12-18 |
| 24 | ~~RTX~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $80 (intrinsic $123; price $196.59). 30x normal owner earnings; merger goodwill keeps ROE 7-13%; GTF recall to 2027-28; named under the Jan 2026 payout order, no buybacks in 2026; review on FY2026 10-K (late Jan 2027) | 2026-12-18 |
| 25 | ~~HWM~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $58 (intrinsic $90; price $240.92). Strong casting moat, adj. EBITDA margin 21–23% (2020–23) → ~32% (2026); valued on a normal 27%; Arconic/Grenfell legacy; review on FY2026 10-K (mid-Feb 2027) | 2026-12-18 |
| 26 | ~~WWD~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $112 (intrinsic $161; price $361.25). Normal 15% margin vs record 16.6%; services boom partly tariff pre-buying; capex peak (Spartanburg); retained test ~18c per share; debt doubled for buybacks | 2026-12-18 |
| 26a | ~~BWXT~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $50 (intrinsic $72; price $133.09). Navy reactor monopoly, margin 13–17%, but retained test ~8c (fails); 35x normal owner earnings; medical sale (up to $800M) closed Dec 2026; review on FY2026 10-K (late Feb 2027) | 2026-12-18 |
| 27 | ~~(industry study)~~ | medical_devices | tailwind | Duet | done | Done 2026-12-18: tailwind confirmed, slower (GLP-1, ACA subsidies, Medicare bidding, China, tariffs). Best: ISRG, RMD. Deep dives rows 28–37; later INSP, TMDX, PODD, WST, EW; too hard BAX, BDX, ZBH. Numbers from Webull (SEC blocked), check in 10-K | 2026-12-18 |
| 28 | ~~ISRG~~ | medical_devices | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $203 (intrinsic $290; price $410). Best business in the folder, price pays for years of growth; review on FY2026 10-K and the settlement terms | 2026-12-18 |
| 29 | ~~RMD~~ | medical_devices | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $148 (intrinsic $223; price $237). GLP-1 fear not in the numbers; margins at a record with Philips out of the US; review on Q2 FY2027 results and Philips' US return | 2026-12-18 |
| 30 | ~~SYK~~ | medical_devices | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $150 (intrinsic $290; price $290.88). Serial acquirer: deals earn ~11–12% after tax; 2026 cyberattack and guide cut; review on FY2026 10-K (late Jan 2027) | 2026-12-18 |
| 31 | ~~ABT~~ | medical_devices | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $51 (intrinsic $98; price $103.69). Good not great: ROE ~15–17%, retained test 15c; Libre slowing, $21B Exact Sciences buy, NEC suits; review on FY2026 results and nutrition spin terms | 2026-12-18 |
| 32 | ~~BSX~~ | medical_devices | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $21 (intrinsic $43; price $45.34). Ablation lead was a head start, rivals caught up; Watchman demand fell after CHAMPION-AF; ROE 8%, deals earn 12–14c per $1; Penumbra adds ~$11B debt; review on FY2026 results (early Feb 2027) | 2026-12-18 |
| 33 | ~~DXCM~~ | medical_devices | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $36 (intrinsic $60; price $79.50). ROE 25–40%, buybacks ~90% of profit; FDA warning letter not closed, Medicare bidding prices from 2028, Libre price pressure; review on FY2026 results | 2026-12-18 |
| 34 | ~~LMAT~~ | medical_devices | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $47 (intrinsic $68; price $78.37). Niche vascular leader, net cash, operating ROE ~25–29% (GAAP ROE ~13–17%, cash-heavy), retained test 22c; growth leans on price (7 of 12 pts); FDA warning letter (Artegraft) reinspection pending; review on FY2026 results (late Feb 2027) | 2026-12-18 |
| 35 | ~~UFPT~~ | medical_devices | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $129 (intrinsic $228; price $319.39). Good sticky supplier, ROE 19–21% since 2022, 21c per $1 kept; Intuitive + Stryker = 46% of sales, Intuitive contract being renegotiated; ~31× owner earnings; review on FY2026 10-K (late Feb 2027) | 2026-12-18 |
| 36 | ~~IRMD~~ | medical_devices | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $38 (price $87.67; ~46x owner earnings, near-monopoly MRI pumps, no debt) | 2026-12-18 |
| 37 | ~~UTMD~~ | medical_devices | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $31 (intrinsic ~$48; 20%-a-year price $40; price $69.59). Debt-free, ~31% operating margin, but sales shrinking since 2022 (Filshie clip −33% in Q3 2026, two big customers lost) and retained test fails (~3c); bought back 22% of shares since 2021 incl. $75 tender Oct 2026; review on FY2026 results and 2027 Filshie trials | 2026-12-18 |
| 40 | ~~(industry study + all companies)~~ | industrial_machinery | tailwind | US_Market | done | Done 2026-12-18: study + 10 deep dives, all Watch: CAT $165, DE $206, ITW $99, PH $267, GGG $34, LECO $91, SNA $209, DCI $34, MWA $11, FSS $39. Watch not now: NDSN, AME, IEX, ROK, DOV, PNR, ITT, CMI, OTIS, TTC, VLTO, KAI, BMI, ESE, RBC (WTS moves to building_construction). Too hard: MMM, HON, SWK, MIDD, PSIX, RRX, CNH, AGCO, TEX | 2026-12-18 |
| 41 | ~~(industry study + all companies)~~ | building_construction | tailwind | US_Market | done | Done 2026-12-18: study + 10 deep dives, all Watch: TT $156, LII $175, CSL $144, EME $259, FIX $274, WSO $139, IESC $71, STRL $80, IBP $81, AWI $81. Watch not now: AOS, SSD, WMS, WTS, AAON, POOL, FERG, PWR, MYRG, PRIM, DY, ROAD, AGX, LMB, TREX, UFPI, JCI. Too hard: CARR, OC, MHK, WHR, JHX, FBIN, BLDR, LPX, FLR, TPC, KBR, GVA, MTZ | 2026-12-18 |
| 42 | ~~(industry study + all companies)~~ | software | tailwind | US_Market | done | Done 2026-12-18: study + 10 deep dives, all Watch: MSFT $269, ADBE $158, INTU $197, CRM $60, ADP $144, PAYX $59, VEEV $94, CHKP $103, PAYC $109, PCTY $70. Watch not now: ORCL, CDNS, SNPS, ROP, PTC, TYL, MANH, FTNT, QLYS, SSNC, BSY, GEN, WDAY, NOW, ADSK, OTEX, CCSI, NTNX. Too hard: SNOW, CRWD, NET, ZS, DDOG, TEAM, HUBS, OKTA, TWLO, PLTR, PANW, DOCU, PEGA, DBX, TTWO | 2026-12-18 |
| 50 | ~~(industry study + all companies)~~ | internet_platforms | tailwind | US_Market | done | Done 2026-12-18: study + 8 deep dives, all Watch: GOOGL $136, META $308, AMZN $73, BKNG $113, ABNB $64, MELI $680, EXPE $102, CARG $25. YELP too hard. Watch not now: EBAY, APP, UBER, DASH, RDDT, MTCH, PINS | 2026-12-18 |
| 52 | ~~(gaps)~~ | payments + financial_data_exchanges | tailwind | US_Market | done | Done 2026-12-18: JKHY Watch, buy price $82; WEX, PAY, CASS watch not now; EVTC too hard; MKTX being bought by ICE. No gaps left in financial_data_exchanges | 2026-12-18 |
| 53 | (industry study + all companies) | insurance | neutral | US_Market | done | Study + 10 deep dives, all Watch (ACGL closest, KNSL best grower); mortgage insurers next | 2026-12-18 |
| 54 | (industry study + all companies) | tech_hardware | neutral | US_Market | done | Study + 10 deep dives, all Watch; none near buy price (NSSC closest ~4%/yr) | 2026-12-18 |
| 55 | (industry study + all companies) | it_services | neutral | US_Market | done | Study + 6 deep dives, all Watch; CTSH ~2% above its $57 buy price, ACN ~14%/yr | 2026-12-18 |
| 51 | ~~(industry study)~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: tailwind confirmed for the long run, cyclical peak now (memory +345% in 2026). Steadiest economics in foundry and equipment. Picks below; numbers from Webull (SEC blocked), check in 10-K | 2026-12-18 |
| 51a | ~~TSM~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $206 per ADR (intrinsic $382; price $357). Best business in chips, priced for the 2026 peak (net margin 51% vs ~40% normal); 40% margin of safety for Taiwan; review on Q4 2026 results and 2027 capex (mid-Jan 2027) | 2026-12-18 |
| 51b | ~~ASML~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $645 (intrinsic $922; price $1,396.20). EUV monopoly, no loss year, retained test 117c; valued on normal €40B sales, not 2026's €44.5B peak-ish year; review after FY2026 results (late Jan 2027) and MATCH Act | 2026-12-18 |
| 51c | ~~KLAC~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $63 (intrinsic $99; price $147.23). Best economics of the tool makers, priced for the boom (EV/OE 39× normal); China 30–35% of sales; review on Q2 FY2027 results (late Jan 2027) | 2026-12-18 |
| 51d | ~~LRCX~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $103 (intrinsic $155; price $199.65). Etch/deposition leader, ROE 66%, retained test 99c; valued on normal $27B sales × 28% vs ~$34B boom run rate; China 35%, memory 46%; review on Q2 FY2027 (late Jan 2027) | 2026-12-18 |
| 51e | ~~AMAT~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $149 (intrinsic $252; price $326.57). Broadest tools, ROE 37–56% every year, but 2026 looks like the peak (Q1 FY27 guide ~$44B/yr); China 27%; ~$252M export penalty Feb 2026; review on Q1 FY2027 results (mid-Feb 2027) | 2026-12-18 |
| 51f | ~~NVDA~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Too hard (CEO probe, material weaknesses, boom-peak earnings), reference buy price $47 | 2026-12-18 |
| 51g | ~~TXN~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $100 (intrinsic $144; price $288.60). Best analog business, margin 25–44% every year; valued on normal $21B × 33%, 2026 is a restocking boom; retained test 74c over 10y but ~11c since 2021 (300 mm fab build not paid off yet); China ~20% with anti-dumping probe; review on Q4 2026 results (late Jan 2027) | 2026-12-18 |
| 51h | ~~AVGO~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $135 (intrinsic $224; price $389). Great business (ROE 45% avg, ~44c per $1 of new capital) priced for the AI boom; top 5 customers ~50% of revenue, $57B debt, EU VMware complaint; 40% margin of safety; review on Q1 FY2027 results (Mar 2027) | 2026-12-18 |
| 51i | ~~NVMI~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $140 (intrinsic $216; price $322.49). Fab measurement tools, revenue +20%/yr, ROE 23–30% since 2021, retained test 35c; ~$1.05B net cash; valued on normal ~$1.0B revenue × 27% op margin = EV/OE 41×; Israel, China export rules, few customers (35% MOS); review on Q4 2026 results (mid-Feb 2027) | 2026-12-18 |
| 51j | ~~MPWR~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $427 (intrinsic $657; price $1,483.59). Revenue +24.5%/yr 2016–25, no debt, ROE 27% avg, 78c per $1 kept; AI boom (Q3 +63%), 88× normal owner earnings; FY2024 restated + material weakness, investor suit over Nvidia; review on FY2026 10-K (Feb 2027) | 2026-12-18 |
| 51k | ~~CAMT~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $45 (price $92.46); China 49% of sales, AI-packaging boom | 2026-12-18 |
| 51l | ~~TER~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $82 (intrinsic $127; price $255.20). Two-player chip-test niche, net cash, ROE 28% avg (18–53%); valued on normal $4.2B × 22% vs 2026E $5.2B AI boom; one customer 19%, top five 44%, Taiwan 36%; retained test ~28c on normal earnings; review on Q4 2026 results (late Jan 2027) | 2026-12-18 |
| 51m | ~~CRUS~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $67 (intrinsic $112; price $108.25). No debt, never a loss, ROE 18% avg, retained test 63c; but Apple ~91% of sales, sales +2.6%/yr; 40% margin of safety; review on Q3 FY2027 results (early Feb 2027) | 2026-12-18 |
| 51n | ~~NVEC~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $35 (intrinsic $50 incl. ~$9/share cash; price $83.12). Operating margin 60–67% every year, no debt, ROE 26% avg on equity that is ~75% cash; sales flat 10 years ($28M→$26M), dividends 117% of earnings so cash fell $85M→$44M (cut likely if sales stay flat); record H1 FY2027 +36% then Sep qtr −8%; new CEO Aug 2026; review on Q3 FY2027 (late Jan 2027) | 2026-12-18 |
| 51o | ~~ADI~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $129 (intrinsic $185; price $362.86). Free cash flow 29–39% of revenue, never a loss, pays out ~100% of FCF; but ROE 8% avg (goodwill + intangibles $35B > equity) and the Maxim deal (~$25.6B in shares) earns ~11–12c per $1 (fails 20c); valued on normal $14.5B revenue, FY2026 $15.2B is a boom (EV/OE 37×); review on Q1 FY2027 results (Feb 2027) and FY2026 10-K | 2026-12-18 |
| 51p | ~~QCOM~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $73 (intrinsic $122; price $168.01). Patent royalties 72% margin + chips, but phones shrinking (Apple own modems, Q4 handsets −26%, Counterpoint −20% 2026); retained test fails since FY2021 (~$13B kept, normal profit down); ~22× normal owner earnings; high risk, 40% MOS; review on Q1 FY2027 results (early Feb 2027) | 2026-12-18 |
| 51q | ~~NXPI~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $111 (intrinsic $179; price $269.43). Leading car-chip maker, ROE 22–43% since 2021, but retained test ~19c per share 2021→2026E (~7c from 2022); valued on normal $13.5B × 20.5% + interest = EV/OE 25×; $11B debt, buybacks partly borrowed, VSMC/ESMC fab JVs not producing yet, China, new CEO; review on Q4 2026 results (early Feb 2027) | 2026-12-18 |
| 51r | ~~MU~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $156 (intrinsic $305; close $859.81, ~$770 on 12-18 after results). Memory at a record peak: revenue $37B FY25 → $133B FY26 → $64B in Q1 FY27; valued on normal ~$100B revenue × 15% owner earnings; retained test 10c mid-cycle (fails); DRAM price-fixing class action survived dismissal; $19B buyback at ~$765; 45% MOS; review on Q2 FY2027 (late Mar 2027) | 2026-12-18 |
| 60 | ~~(industry study)~~ | consumer staples: beverages + food_household (packaged food, household/personal, tobacco) + retail food & drug part only (WMT, COST, BJ, PSMT, DG, DLTR, KR, ACI, SFM, CASY and other grocers) | neutral/headwind | Duet | done | Done 2026-12-18: packaged food headwind (volumes ~-2%, GLP-1, SNAP limits, per news), beverages neutral, staples retail neutral (scale winners gain). Webull screen of 65 tickers; BF-B missing. Study: industries/food_household/_industry.md; 10 picks below | 2026-12-18 |
| 60a | KO | beverages | neutral | Duet | queued | Benchmark: concentrate model, net margin 24%, ROE 46%, retained 42c (5y); P/E 27.5 | 2026-12-18 |
| 60b | PG | food_household | headwind | Duet | queued | Best household brands; ROE 30%, net margin 18%, retained 27c, no loss year; P/E 26 | 2026-12-18 |
| 60c | PEP | beverages | neutral | Duet | queued | ROE 52% but net margin 10%, retained 17c; EPS -42% from peak 2025; P/E 17, -16% from high | 2026-12-18 |
| 60d | PM | food_household | headwind | Duet | queued | Net margin 25%, EPS +7%/yr, IQOS/ZYN growth; negative equity, judge on ROIC; P/E 26.5 | 2026-12-18 |
| 60e | COST | retail | neutral | Duet | queued | No EPS fall in 10y, ROE 32%, EPS +13%/yr; P/E 47, study for the price to wait for | 2026-12-18 |
| 60f | MNST | beverages | neutral | Duet | queued | Almost no debt, net margin ~21%, ROE ~24%, retained ~48c; P/E 41 | 2026-12-18 |
| 60g | CASY | retail | neutral | Duet | queued | Small/mid: ROE 19% every year (worst 16%), EPS +18%/yr, retained 20c; P/E 36.5 | 2026-12-18 |
| 60h | SFM | retail | neutral | Duet | in progress | Small/mid: ROE 31%, retained 40c, P/E 9 after -49%; comps guided negative 2026 (news); closest to a buy price, decide normal EPS ($2.50 2023 vs $5.31 2025) | 2026-12-18 |
| 60i | FIZZ | beverages | neutral | Duet | queued | Small/mid: LaCroix, ROE 45%, never a loss; retained only 3c (pays specials), founder ~75% control (check proxy); P/E 20 | 2026-12-18 |
| 60j | INGR | food_household | headwind | Duet | in progress | Small/mid: steadier ingredients maker, ROE 15%, retained 25c; P/E 9.7, -29% from high; needs 35-40% MOS | 2026-12-18 |
| 61 | ~~(industry study)~~ | transportation | neutral | Duet | done | Done 2026-12-18: neutral confirmed. Railroads best (margins 32–40%) but fail the 20-cent test (5–15c); LTL next; truckload, airlines too hard. None near a buy price. Picks below; watch not now: NSC (being bought by UNP), CHRW, UPS, FDX, FDXF, XPO, LSTR, KEX, TFII; too hard: HUBG (restatement, delisting notice), airlines, truckload, ARCB, CAR, HTZ. Numbers from Webull (SEC blocked), check in 10-K | 2026-12-18 |
| 61a | ~~UNP~~ | transportation | neutral | Duet | done | Done 2026-12-18: Watch, buy price $87 ($278.78 close 12-17). Fails 20c (9c; 15c per share); ~31x owner earnings; NSC purchase adds debt to ~$67B, decision mid-2027 | 2026-12-18 |
| 61b | ~~CNI~~ | transportation | neutral | Duet | done | Done 2026-12-18: Watch, buy price $42 (intrinsic $60; price $118.01). Margins 35–42%, ROE 20–26%, never a loss; but retained test ~7c per $1, payout ~103% with debt doubled to C$22.8B, ~27.6× normal owner earnings (~2%/yr expected); labour (USW dispute, contract ends Dec 31) and tariff risk; reports in CAD (1.4449); review on Q4 2026 results (late Jan 2027) | 2026-12-18 |
| 61c | CP | transportation | neutral | Duet | queued | Only Canada–US–Mexico railroad (CPKC); ROE 9% after KCS goodwill; trade-policy risk; reports in CAD | 2026-12-18 |
| 61d | CSX | transportation | neutral | Duet | queued | Eastern duopoly; margin 38% to 32% in 2025; new CEO 2025 | 2026-12-18 |
| 61e | ODFL | transportation | neutral | Duet | queued | Best LTL (margin 25%+, ROE 24–31%); tonnage turned Sep 2026; ~30x earnings | 2026-12-18 |
| 61f | EXPD | transportation | neutral | Duet | queued | Asset-light forwarder, margin never below 10%, ROE 37%, shares -20% in 5y | 2026-12-18 |
| 61g | JBHT | transportation | neutral | Duet | queued | Intermodal leader, steady 7–8% margin; dedicated weakening 2026 | 2026-12-18 |
| 61h | SAIA | transportation | neutral | Duet | queued | Small/mid grower: revenue +12%/yr, Yellow terminals; ROE fell to 11% on capex; -36% from high | 2026-12-18 |
| 61i | GATX | transportation | neutral | Duet | done | Done 2026-12-18: Watch, buy price $72 vs $175.11 (Dec 17). Leveraged railcar lessor: debt 4.3x equity, guarantees GABX $2.96B loan on 30% stake; ROE 7-14%, ~3.6%/yr expected; retained test 35c (2020-25) but ~7c (2016-25) | 2026-12-18 |
| 61j | MATX | transportation | neutral | Duet | queued | Small/mid: Jones Act lanes + China–US expedited (swings with ocean rates); ~11x TTM on boom rates | 2026-12-18 |
| 62 | ~~(industry study)~~ | retail (all except the consumer staples part in row 60) | neutral | Duet | done | Done 2026-12-18: neutral confirmed; best: ORLY, AZO, HD, TJX, ROST, ULTA, WSM, TSCO; small/mid BOOT, BKE, WINA. Later: LOW, FIVE, OLLI, DKS, TGT. Too hard: KSS, M, AAP, CVNA, CHWY, RH, BBWI. Numbers from Webull (SEC blocked), check in 10-K | 2026-12-18 |
| 62a | HD | retail | neutral | Duet | in progress | Best big-box business; housing slump now, value on normal years | 2026-12-18 |
| 62b | ORLY | retail | neutral | Duet | queued | Steadiest margins (12-15% every year) and EPS +17%/yr; negative equity, check debt vs cash flow | 2026-12-18 |
| 62c | AZO | retail | neutral | Duet | queued | Same model as ORLY, cheaper (P/E 19); compare the two | 2026-12-18 |
| 62d | TJX | retail | neutral | Duet | queued | Off-price leader, ROE 63%, trade-down tailwind | 2026-12-18 |
| 62e | ROST | retail | neutral | Duet | queued | Off-price #2, US only, 22% below high | 2026-12-18 |
| 62f | ULTA | retail | neutral | Duet | queued | Best specialty returns (ROA 21%, ROE 60%), beauty loyalty | 2026-12-18 |
| 62g | WSM | retail | neutral | Duet | queued | Margin 13.5%, ROA 22%, 33% below high; tariff and furniture-cycle test | 2026-12-18 |
| 62h | TSCO | retail | neutral | Duet | queued | Needs-based rural chain, 35% below high | 2026-12-18 |
| 62i | BOOT | retail | neutral | Duet | queued | Small/mid: EPS +34%/yr, little debt, P/E 17; western-fashion risk | 2026-12-18 |
| 62j | BKE | retail | neutral | Duet | in progress | Small/mid: margin 10-18% every year, P/E 9; nearest to a buy price on rough maths; slow growth | 2026-12-18 |
| 62k | WINA | retail | neutral | Duet | queued | Small: royalty franchisor (resale stores), ~50% margins; set a price | 2026-12-18 |
| later | INSP, TMDX, PODD | medical_devices | tailwind | Duet | later | Only 2–5 profitable years; wait for FY2026 10-Ks (PODD −52%, cause not checked) | 2026-12-18 |
| later | LOAR, SARO | aerospace_defense | tailwind | Duet | later | IPOs 2024: wait for 2–3 more annual reports | 2026-12-18 |
| later | LMT, NOC | aerospace_defense | tailwind | Duet | later | Good, not great (retained test 5–11c); wait until it is clear who the Jan 2026 dividend/buyback order flags | 2026-12-18 |
| later | GEV | electrical_equipment | tailwind | Duet | later | Wait for FY2026 10-K (2025 profit was 60% tax benefit) | 2026-12-18 |
| later | MOD | industrial_machinery | tailwind | US_Market | later | Now Modexus (data-centre cooling) after Nov 2026 spin-off; wait for a full year | 2026-12-18 |
| later | CMS or SO | utilities | tailwind | Duet | later | Utilities study: one of them for comparison if NEE and WEC deep dives go well | 2026-12-18 |
| later | FICO | financial_data_exchanges | tailwind | US_Market | later | Policy shock Sept 2026 (FHFA); revisit after FY2027 H1 | 2026-12-17 |
| later | ADI, QCOM, NXPI | semiconductors | tailwind | Duet | later | Good big names; after the leaders | 2026-12-18 |
| later | ONTO, PLAB, POWI, SIMO, AEIS | semiconductors | tailwind | Duet | later | Small/mid with lower returns or more checks; after the picks above | 2026-12-18 |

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
| 56 | (industry study + all companies) | banks | neutral | US_Market | done | Study + 10 deep dives, all Watch; SFBS closest (~19%/yr, buy $31.32), CBSH ~16% | 2026-12-19 |
| 57 | (industry study + all companies) | asset_managers_brokers | neutral | US_Market | done | Study + 10 deep dives, all Watch; TROW closest (~16%/yr, buy $85), FHI ~14% | 2026-12-19 |
| 51 | ~~(industry study)~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: tailwind confirmed for the long run, cyclical peak now (memory +345% in 2026). Steadiest economics in foundry and equipment. Picks below; numbers from Webull (SEC blocked), check in 10-K | 2026-12-18 |
| 51a | ~~TSM~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $206 per ADR (intrinsic $382; price $357). Best business in chips, priced for the 2026 peak (net margin 51% vs ~40% normal); 40% margin of safety for Taiwan; review on Q4 2026 results and 2027 capex (mid-Jan 2027) | 2026-12-18 |
| 51b | ~~ASML~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $645 (intrinsic $922; price $1,396.20). EUV monopoly, no loss year, retained test 117c; valued on normal €40B sales, not 2026's €44.5B peak-ish year; review after FY2026 results (late Jan 2027) and MATCH Act | 2026-12-18 |
| 51c | ~~KLAC~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $63 (intrinsic $99; price $147.23). Best economics of the tool makers, priced for the boom (EV/OE 39× normal); China 30–35% of sales; review on Q2 FY2027 results (late Jan 2027) | 2026-12-18 |
| 51d | ~~LRCX~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $103 (intrinsic $155; price $199.65). Etch/deposition leader, ROE 66%, retained test 99c; valued on normal $27B sales × 28% vs ~$34B boom run rate; China 35%, memory 46%; review on Q2 FY2027 (late Jan 2027) | 2026-12-18 |
| 51e | ~~AMAT~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Watch, buy price $149 (intrinsic $252; price $326.57). Broadest tools, ROE 37–56% every year, but 2026 looks like the peak (Q1 FY27 guide ~$44B/yr); China 27%; ~$252M export penalty Feb 2026; review on Q1 FY2027 results (mid-Feb 2027) | 2026-12-18 |
| 51f | ~~NVDA~~ | semiconductors | tailwind | Duet | done | Done 2026-12-18: Watch $47 (Murphy's call; our view too hard: CEO probe, material weaknesses, boom-peak earnings) | 2026-12-18 |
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
| 60a | ~~KO~~ | beverages | neutral | Duet | done | Done 2026-12-18: Watch, buy price $35.50 ($92.79 close 12-17). ~31x normal owner earnings, ~4%/yr expected; ROE 46%, 20c test passes (46-68c); issue: IRS tax case ~$15B if lost (appeal pending), GLP-1 slows sugary soda | 2026-12-18 |
| 60b | ~~PG~~ | food_household | headwind | Duet | done | Done 2026-12-18: Watch, buy price $81 (intrinsic $126; close $171.90, ~3%/yr at 20x exit, ~8% if 27x holds). ROE 31% every year FY2021–26; pays out ~96% so 20c test n/a (dividend-only ~18–21c, borderline); EV/OE 26.7x; FY2027 core EPS flat to +3% (cost headwinds, ~$2B restructuring, new CEO); no red flags; MOS 25% | 2026-12-18 |
| 60c | ~~PEP~~ | beverages | neutral | Duet | done | Done 2026-12-18: Watch, buy price $56.76 (intrinsic $87; close $136.47 12-17). ~22x normal owner earnings, ~6%/yr expected; ROE 52% but falling, 20c test fails (18c); NA snack volume -2% 2025, CEO may be replaced (WSJ Dec 12), Elliott pushing bottler review, GLP-1 drag; review on Q4 2026 results (early Feb 2027) | 2026-12-18 |
| 60d | ~~PM~~ | food_household | headwind | Duet | done | Done 2026-12-18: Watch, buy price $83 (intrinsic $129; close $178.92 12-17). ~23.6x normal owner earnings, ~4.6%/yr expected (exit 17x), ~11% if multiple holds; equity negative, ~38% return on capital; pays out ~95%, 20c test ~18c counting the ZYN debt; issues: $41B net debt, currency, ZYN price war with Velo, Canada RBH write-downs; review on Q4 2026 results (early Feb 2027) | 2026-12-18 |
| 60e | ~~COST~~ | retail | neutral | Duet | done | Done 2026-12-18: Watch, buy price $427 (intrinsic $569; close $1,019.70, ~0%/yr at 30x exit, ~10% if ~50x holds). ROE 26-34% on start equity FY2020-26; passes 20c test (44c FY2021-26, ~32c FY2019-26 after specials); EV/OE 49.7x; Q1 FY2027 helped by $0.26 one-off tariff refunds; no red flags; MOS 25% | 2026-12-18 |
| 60f | ~~MNST~~ | beverages | neutral | Duet | done | Done 2026-12-18: Watch, buy price $18.61 ($43.81 close 12-17). ~38x owner earnings, ~6%/yr expected; ROE 24% (equity ~45% cash), 20c test passes (29c); no debt; risks: price, can and tariff costs, energy drink rules | 2026-12-18 |
| 60g | ~~CASY~~ | retail | neutral | Duet | done | Done 2026-12-18: Watch, buy price $237 (intrinsic $355; price $752.97). Inside 62% / fuel 35% of gross profit; CEFCO $1.145B paid with debt (net debt ~1.2× EBITDA); ROE 18–20% every year; retained test 23c (pass), ~17c with normal fuel margin; EV/OE ~41×, expected ~−2%/yr; review Q3 FY2027 (Mar 2027) | 2026-12-18 |
| 60h | ~~SFM~~ | retail | neutral | Duet | done | Done 2026-12-18: Watch, buy price $35.50 (intrinsic $62; price $47.36). Comps +11.7% → −0.9%, transactions −3.3%, FY2026 guide cut twice (EPS ~$4.80), price reset Jan 2027, CEO change; 2024–25 margin 6.5–7.8% was a peak, valued on normal 5.25% EBIT margin (~$355m OE, EV/OE 12.7×); ROE 23%+ every year, retained test 37c (pass); expected ~13%/yr; MOS 35%; review on FY2026 results (late Feb 2027) | 2026-12-18 |
| 60i | ~~FIZZ~~ | beverages | neutral | Duet | done | Done 2026-12-18: Watch, buy price $17.83 ($34.82 close 12-17). ~19.5x owner earnings, ~6%/yr expected; ROE ~45% (specials shrink equity), 20c test ~40c over FY2019-26 but pays out nearly all; flat volume, aluminum squeeze, founder ~90 controls 73% and gets 1% of sales fee | 2026-12-18 |
| 60j | ~~INGR~~ | food_household | headwind | Duet | done | Done 2026-12-18: Watch, buy price $51 (close $84.42, ~9%/yr); fails 20c over 10y (17c); Argo plant problems, pending Tate & Lyle buy (~$5.0B, debt ~3x EBITDA) | 2026-12-18 |
| 61 | ~~(industry study)~~ | transportation | neutral | Duet | done | Done 2026-12-18: neutral confirmed. Railroads best (margins 32–40%) but fail the 20-cent test (5–15c); LTL next; truckload, airlines too hard. None near a buy price. Picks below; watch not now: NSC (being bought by UNP), CHRW, UPS, FDX, FDXF, XPO, LSTR, KEX, TFII; too hard: HUBG (restatement, delisting notice), airlines, truckload, ARCB, CAR, HTZ. Numbers from Webull (SEC blocked), check in 10-K | 2026-12-18 |
| 61a | ~~UNP~~ | transportation | neutral | Duet | done | Done 2026-12-18: Watch, buy price $87 ($278.78 close 12-17). Fails 20c (9c; 15c per share); ~31x owner earnings; NSC purchase adds debt to ~$67B, decision mid-2027 | 2026-12-18 |
| 61b | ~~CNI~~ | transportation | neutral | Duet | done | Done 2026-12-18: Watch, buy price $42 (intrinsic $60; price $118.01). Margins 35–42%, ROE 20–26%, never a loss; but retained test ~7c per $1, payout ~103% with debt doubled to C$22.8B, ~27.6× normal owner earnings (~2%/yr expected); labour (USW dispute, contract ends Dec 31) and tariff risk; reports in CAD (1.4449); review on Q4 2026 results (late Jan 2027) | 2026-12-18 |
| 61c | ~~CP~~ | transportation | neutral | Duet | done | Done 2026-12-18: Watch, buy price $27.63 (intrinsic $42; close $87.98 12-17). Best-run railroad (core OR 59.9% 2025) and only Canada–US–Mexico network, but KCS bought with ~262m new shares + debt: goodwill+intangibles ~C$22B, ROE on start equity ~37% → 9% (8.6% 2025); 20c test fails (~6c per share, 14c company totals); ~32x normal owner earnings, ~1%/yr expected (~11% if multiple holds); debt C$25.8B rising to fund C$3.4B buybacks 9M 2026 (~3.2x EBITDA); issues: USMCA/tariffs, Mexico SAT C$528m + CRA KCS tax disputes, UP–NS merger rival; review on Q4 2026 results (late Jan 2027) | 2026-12-18 |
| 61d | ~~CSX~~ | transportation | neutral | Duet | done | Done 2026-12-18: Watch, buy price $8 vs $47.20 (Dec 17). Eastern duopoly, never a loss; margin 32% in 2025 (tunnel + hurricane work, new CEO Angel), 39% Q3 2026; ROE 23-31% flattered by $26.7B buybacks and debt $11.3B->$18.8B; fails 20c test (6c, 10c per share); ~40x owner earnings ($2.6B), ~-6%/yr expected (generous case ~+7%); UP-NSC merger rival, no CSX partner | 2026-12-18 |
| 61e | ~~ODFL~~ | transportation | neutral | Duet | done | Done 2026-12-18: Watch, buy price $87 ($167.68 close 12-17). ~29x normal owner earnings, ~8%/yr expected; 20c test 30c on repo formula, 12c per share counting buybacks as kept; no issues | 2026-12-18 |
| 61f | ~~EXPD~~ | transportation | neutral | Duet | done | Done 2026-12-18: Watch, buy price $84 vs $199.37 (Dec 17). Debt-free forwarder, ROE 24-53%, net margin 6.5-8.6%; fails 20c test (~10c: kept money goes to buybacks at 20-30x); 2026 boom (AI air freight, congestion) TTM EPS $7.88 vs $5.95; ~1.7%/yr expected | 2026-12-18 |
| 61g | ~~JBHT~~ | transportation | neutral | Duet | done | Done 2026-12-18: Watch, buy price $86 vs $219.34 (Dec 17). Intermodal #1, never a loss, debt ~$1.1B; net margin 4.7-6.5%; ROE 14-15% in 2024-25 (31% peak); fails 20c test (~7c: capex well above D&A earned little, rest went to buybacks at 25-35x); ~31x normal owner earnings ($700m), ~0%/yr expected; Sep 2026 driver-cost warning, law-firm investigation only | 2026-12-18 |
| 61h | ~~SAIA~~ | transportation | neutral | Duet | done | Done 2026-12-18: Watch, buy price $182 (intrinsic $285; price $308.14 close 12-17). ~24x normal owner earnings, ~7.5%/yr expected; ROE 22–29% 2021–23 but 11% in 2025; 20c test fails (8c 2020–25): $1.15B Yellow-era terminal spend 2024–25 not paying off yet (profit $355M→$255M); OR 87.6% vs ODFL ~72%; unconfirmed data-theft claim Dec 2026; review on Q4 2026 results (early Feb 2027) | 2026-12-18 |
| 61i | GATX | transportation | neutral | Duet | done | Done 2026-12-18: Watch, buy price $72 vs $175.11 (Dec 17). Leveraged railcar lessor: debt 4.3x equity, guarantees GABX $2.96B loan on 30% stake; ROE 7-14%, ~3.6%/yr expected; retained test 35c (2020-25) but ~7c (2016-25) | 2026-12-18 |
| 61j | ~~MATX~~ | transportation | neutral | Duet | done | Done 2026-12-18: Watch, buy price $83 vs $194.88 (Dec 17). Jones Act home lanes + China expedited; profit swings with China rates and tariffs; normal OE ~$340m, ~18x; ~0%/yr expected; retained test ~19c 2016-25 (borderline fail) | 2026-12-18 |
| 62 | ~~(industry study)~~ | retail (all except the consumer staples part in row 60) | neutral | Duet | done | Done 2026-12-18: neutral confirmed; best: ORLY, AZO, HD, TJX, ROST, ULTA, WSM, TSCO; small/mid BOOT, BKE, WINA. Later: LOW, FIVE, OLLI, DKS, TGT. Too hard: KSS, M, AAP, CVNA, CHWY, RH, BBWI. Numbers from Webull (SEC blocked), check in 10-K | 2026-12-18 |
| 62a | ~~HD~~ | retail | neutral | Duet | done | Done 2026-12-18: Watch, buy price $179 (close $330.11, ~7.5%/yr); SRS/GMS purchases not paid off yet (13c per $1 of new capital) | 2026-12-18 |
| 62b | ~~ORLY~~ | retail | neutral | Duet | done | Done 2026-12-18: Watch, buy price $40 (intrinsic $57; price $87.10). Op margin 18.9–21.9% every year, return on capital 39–77%, 81c per $1 reinvested; equity negative from debt-funded buybacks (ROE not usable); EV/OE 27×, ~4–10%/yr expected; capex doubled since 2021; review on FY2026 results (early Feb 2027) | 2026-12-18 |
| 62c | ~~AZO~~ | retail | neutral | Duet | done | Done 2026-12-18: Watch, buy price $1,634 (intrinsic $2,978; price $2,962.94). Equity negative (ROE not usable); return on capital 41–105%, down to 53% FY2026; 20c test 39c over FY2017–26 (pass) but ~9c FY2022–26 (fail) as hubs/DCs/foreign stores ramp; EV/OE 18.5× vs ORLY 27×, ~8%/yr expected; debt $9.3B at 2.5× EBITDAR; review on Q2 FY2027 (early Mar 2027) | 2026-12-18 |
| 62d | ~~TJX~~ | retail | neutral | Duet | done | Done 2026-12-18: Watch, buy price $72 (intrinsic $102; price $138.80 close 2026-12-17). ROE 56–70% on start equity every normal year, 69c per $1 retained; pays out ~85%, debt $1.9B vs cash $4.6B; EV/OE 27×, ~5%/yr expected (11% if multiple holds); Marmaxx comps slowed to +2%; review on FY2027 results (late Feb 2027) | 2026-12-18 |
| 62e | ~~ROST~~ | retail | neutral | Duet | done | Done 2026-12-18: Watch, buy price $110 ($198.21; ~7%/yr; 44c per $1 retained) | 2026-12-18 |
| 62f | ~~ULTA~~ | retail | neutral | Duet | done | Done 2026-12-18: Watch, buy price $362 (intrinsic $521; price $620.21 close 12-17). Largest US beauty chain, no long-term debt, ROE 36–81% on start equity, 75c per $1 retained FY2017–26 (pass) but profit flat FY2023–26 (SG&A up); EV/OE 22×, ~7%/yr expected; Target shop-in-shops ended Aug 2026, Space NK bought for $387M; review on fiscal 2026 results (Mar 2027) | 2026-12-18 |
| 62g | ~~WSM~~ | retail | neutral | Duet | done | Done 2026-12-18: Watch, buy price $87 (intrinsic $129; close $180.30 12-17). ~22x normal owner earnings, ~1%/yr expected (exit 15x), ~9% only if 18% margins and multiple hold; no debt, ROE 51-68%, 20c test passes (46c); margin 18% vs 8-9% pre-2020, normalised at 15.5%; $197m one-off IEEPA tariff refunds in 2026; Section 232 furniture tariffs, housing slump; review on fiscal 2026 results (mid-Mar 2027) | 2026-12-18 |
| 62h | ~~TSCO~~ | retail | neutral | Duet | done | Done 2026-12-18: Watch, buy price $18.91 (intrinsic $32.52; close $35.70 12-17). Needs-based rural chain, never a loss, op margin 8.9–10.3% 2016–25, ROE 48–54% flattered by $4.5B buybacks; profit flat since 2022 and down in 2026 (guide cut in July: EPS $1.78–1.88 vs $2.06; comps flat, freight, price cuts, Amazon/Walmart rural push); 20c test 24c 2016–25 but ~6c since 2021 (fail); ~19x normal owner earnings, ~6.6%/yr expected; 75 Petsense closures, VIP Petcare bought May 2026 (price not disclosed); no honesty issues; review on Q4 2026 results (late Jan 2027) | 2026-12-18 |
| 62i | ~~BOOT~~ | retail | neutral | Duet | done | Done 2026-12-18: Watch, buy price $90 (price $139.87, ~9%/yr); comps stalled to ~1%, passes 20c (21c); review after Q3 FY2027 (Feb 2027) | 2026-12-18 |
| 62j | ~~BKE~~ | retail | neutral | Duet | done | (replaced Dec 24 by DD-BKE: buy $25.89) Done 2026-12-18: Watch, buy price $35 ($39.81 close 2026-12-17, ~15.6%/yr now); pays out ~100%, no debt; risk: post-COVID margins | 2026-12-18 |
| 62k | ~~WINA~~ | retail | neutral | Duet | done | Done 2026-12-18: Watch, buy price $120.39 (intrinsic $171.99; 20%/yr price $139.80; close $245.41 12-17, ~6.9%/yr now). Royalty franchisor (Plato's Closet etc.), 1,398 stores (+~2%/yr), royalties +5.9%/yr 2021-25, net margin ~48%, capex ~$0.2m; equity negative (debt-funded buybacks/specials) so ROE n/m, runs on ~zero capital; 20c test n/a (paid out >100%), ~36c on money put back 2021-25 (pass); 23x owner earnings; stock -47% from Feb high on EPS misses + marketing push; $60m debt due ~30 months; option dilution; no red flags | 2026-12-18 |
| 63 | ~~(industry study)~~ | business_services: industrial and specialty distribution only (FAST, GWW, MSM, AIT, CNM, FERG, SITE, POOL, WCC, DSGR, GIC, DXPE and others; WSO done in building_construction) | neutral | Duet | done | Done 2026-12-18: neutral wind (water, data centres, reshoring help; housing and pools hurt). GWW best economics (ROE 66%, 51c), FAST steadiest (net margin ~15%), FERG best building-side (56c). None near a buy price; closest POOL (~$129 vs $199.25, 35% fall) and CNM (~$23 vs $37.53, 38% fall). Watch not now: RS, GIC, DSGR, EVI; later GPC (split early 2027); too hard QXO, TRNS; HWKN already row 67h. Study: `industries/business_services/_distribution.md`; Webull numbers (SEC blocked), check in 10-K | 2026-12-18 |
| 63a | ~~GWW~~ | business_services | neutral | Duet | done | Done 2026-12-19: Watch, buy price $561 vs $1,401.25 (~0%/yr at 20x exit, ~8% at 30x); passes 20c (72c 2020-25, ~39c 2022-26E); 34x OE, 2026 lifted by tariff pricing | 2026-12-18 |
| 63b | ~~FAST~~ | business_services | neutral | Duet | done | Done 2026-12-19: Watch, buy price $18.66 vs $51.84 (~-4%/yr at 20x exit, ~4% at 30x); passes 20c (41c 2020-25, 42c 2016-25); 43x OE, 2026 helped by tariff refunds and rebate timing | 2026-12-18 |
| 63c | ~~FERG~~ | business_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $111 (intrinsic $175; close $239.01 12-17). Largest US plumbing/HVAC/water distributor, ROE 33–42% on start equity, net margin 6–7%; 20c test fails narrowly (dollar test n/a, 88% paid out; ~19c per share FY2020–25, ~10c FY2022–2026E, buybacks partly borrowed); ~24x owner earnings (~$2.15B), ~4.4%/yr expected; net debt 1.0x → 1.7x EBITDA after $1.6B FloWorks (closed Aug 2026), buybacks paused; housing ~half of US sales; review on calendar 2026 results (late Feb 2027) | 2026-12-18 |
| 63d | ~~POOL~~ | business_services | neutral | Duet | done | Done 2026-12-18: Watch, buy price $99.97 (intrinsic $157; close $199.25 12-17). Largest pool supply distributor; maintenance ~64% of pool sales, new pools ~60k (half of 2021 peak); ROE 32% on start equity (buybacks keep book small); 20c test fails (5c 2020-25, 12c per share 2016-25); ~21.5x owner earnings, ~6%/yr expected; debt ~$1.2B (1.7x) partly funding buybacks; CEO Arvan out May 2026 (Watwood in); FTC 2012 consent order (old); review on Q4 2026 results (late Feb 2027) | 2026-12-18 |
| 63e | ~~AIT~~ | business_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $157 vs $290.85 (12-18 close; ~5.4%/yr at 18x exit). Industrial MRO and engineered-systems distributor, ROE 22-30% on start equity, almost no debt; 20c test passes on dollars (28c FY2021-26, weak base) but ~18c per share; ~24x OE ($450M); ES orders >+30%, FY27 guide EPS $11.70-12.20 | 2026-12-18 |
| 63f | ~~WCC~~ | business_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $141 (intrinsic $322; close $320.06 12-18). Largest US electrical, datacom and utility distributor; ~18.5x unlevered normal owner earnings (~$1.15B), ~6.7%/yr expected; ROE 14-25% on start equity, net margin ~3%; 20c test fails (~12c from 2021, ~13-18c per share; tool 30c starts from 2020 merger year); issues: data-centre boom ~25% of sales from few buyers, debt $6.0B (2.8x), weak cash (2025 FCF $54M), ERP costs ~$120M/yr excluded from adjusted; medium-high risk, 35% MOS; doc https://claude.ai/artifact/1Uq6pEoxM3mp23fFwF2wEB; review on FY2026 results (Feb 2027) | 2026-12-18 |
| 63g | ~~MSM~~ | business_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $43.62 (intrinsic $67; price $118.07). Pays out ~99% of profit, so the kept-$1 test is n/a; profit per share flat 9 years ($4.05 → $3.98), margin ~13% → 9.5%; 24.8x owner earnings, ~−2 to +2%/yr; $41.8M Digital Core write-off, reclassification lawsuit; review on Q1 FY2027 (early Jan 2027) | 2026-12-18 |
| 63h | ~~CNM~~ | business_services | neutral | Duet | done | Done 2026-12-18: Watch, buy price $10.58 (intrinsic $33; close $37.53 12-17). Largest US waterworks distributor (~19% share), ROE 22-32%; 20c test 46c from 2020 low but ~3c since FY2022 peak (fails); $2.05B Harrington buy (~15.8x EBITDA before synergies) with $1.25B debt + $750M 7% CD&R preferred, leverage ~3.3x; TRA owed $680M; ~6%/yr expected; review on FY2026 results (late Mar 2027) | 2026-12-18 |
| 63i | ~~SITE~~ | business_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $41.93 (intrinsic $72; close $111.42 12-18). Largest US landscape supply distributor (690+ branches, roll-up); ROE 30% (2020-21) down to ~10% on start equity; 20c test fails (2.8c tool 2020-25, ~6c from 2019, ~10c pre-tax); ~23x unlevered owner earnings (~$235M), ~0.6%/yr expected at 16x exit (~7.7% if 23x holds); issues: housing slump (Q3 volume ~-5%, 2026 EBITDA guide cut to $425-440M, 2027 'challenging'), adj. EBITDA margin ~12% (2021) to 8.8%, goodwill+intangibles ~45% of equity, $177M buybacks at ~$110 in 9M 2026, net debt $523M (1.2x) + $488M op leases; 35% MOS; doc https://claude.ai/artifact/1CUzqoUhsQBsriqNDuQEXe; review on FY2026 results (mid-Feb 2027) | 2026-12-18 |
| 63j | ~~DXPE~~ | business_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $53.45 (intrinsic $116; close $164.47 12-18). Pump and MRO roll-up at record margins (adj EBITDA 11.6%); 23x normal unlevered OE, ~1%/yr expected (4% at 18x exit); kept-$1 test fails on all capital (~15c after tax 2019 → TTM; per share 22c but debt $238M → $840M); $840M term loan SOFR+3.25% to 2030; energy cycle (2020 loss); 2023 material weaknesses, FY2020 restatement; founder CEO since 1996; review on FY2026 results (late Feb 2027) | 2026-12-18 |
| 64 | ~~(industry study)~~ | restaurants (restaurants part of restaurants_leisure; travel and leisure stay unowned) | neutral | Duet | done | Done 2026-12-18: neutral confirmed. Franchisors (MCD, YUM, DPZ, WING, QSR) best on capital but negative equity, judge by ROIC/ROA and per-share 20c test (MCD, DPZ ~11c, YUM ~3c fail); operators CMG, TXRH, DRI ~21c borderline. Only ARCO near a buy price (~15% above). Watch not now: SBUX, EAT, YUMC, CAVA, SHAK, CAKE, LOCO, FWRG, PTLO; too hard: PZZA, JACK, DIN, BLMN, CBRL, PLAY, SG, KRUS, RRGB, NDLS. Study: industries/restaurants_leisure/_industry.md; Webull numbers (SEC blocked), check in 10-K | 2026-12-18 |
| 64a | ~~MCD~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-21: Watch, buy price $138 (intrinsic $184; close $282.60 12-18). ~95% franchised landlord+franchisor, 45,000+ stores; ~23.7x unlevered owner earnings (~$10.2B); ~7%/yr expected; 20c test fails (~17c per share 2019-25, ~11c counting +$8B debt); return on assets ~15%, ROIC ~25%; issues: US comps -0.2% Q3 2026, low-income squeeze, ~$42B debt, growth leans on low-royalty licensed markets; low risk, 25% MOS; review on Q4 2026 results (Feb 2027) | 2026-12-21 |
| 64b | ~~YUM~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-21: Watch, buy price $60.51 (vs $165.65; ~3%/yr; 20c test ~9-12c fails; Pizza Hut sold Aug-Sep 2026, Taco Bell US -4% after food-safety event, IRS claim ~$4B+ unverified) | 2026-12-21 |
| 64c | ~~DPZ~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-19: Watch, buy price $151 (intrinsic $232; close $361.44 12-17). ~22x unlevered owner earnings (~$750m), ~6.5%/yr expected; ROIC ~95% but 20c test fails (~11c per share, buybacks at 25-35x); US same-store sales +0.4% YTD 2026; $4.9B debt, ~$1.33B due within 12 months; review on FY2026 10-K (late Feb 2027) | 2026-12-18 |
| 64d | CMG | restaurants_leisure | neutral | Duet | done | Done 2026-12-21: Watch, buy $18.13 vs $35.73 (~8%/yr, 31x OE), 20c test borderline 18-21c per share; margins falling, traffic back to +0.8% Q3 2026, Aug 2026 jalapeno salmonella. industries/restaurants_leisure/CMG | 2026-12-21 |
| 64e | ~~TXRH~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-21: Watch, buy price $94 (intrinsic $138; close $182.68 12-18). Company-owned steakhouses, no debt, ROE ~30%; ~28.6x owner earnings (~$420m), ~4%/yr expected; 20c test passes ~25c per share 2019-25 (~19c after tax on new capital, borderline); issues: beef costs, traffic +0.7% Q3 2026 and Q4-to-date comps +1.5%, franchise buy-ins ~$14m per store. industries/restaurants_leisure/TXRH | 2026-12-21 |
| 64f | ~~DRI~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-21: Watch, buy price $109 (intrinsic $174; close $245.37 12-18). Olive Garden/LongHorn, ~2,233 company-owned restaurants; ~23.4x unlevered owner earnings (~$1,375m), ~3.8%/yr expected; ROE ~45% (buybacks), ~24% after tax on capital; 20c test passes ~25-30c per share FY2019-26, ~20c after tax on new capital (borderline, Ruth's Chris and Chuy's bought with debt); issues: mature casual dining, produce/delivery costs, LongHorn slowing, $900m notes due 2027, Uber Eats shift. industries/restaurants_leisure/DRI | 2026-12-21 |
| 64g | ~~QSR~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-21: Watch, buy price $35 (intrinsic $54; close $78.68 12-18). ~23x unlevered owner earnings (~$2.1B), ~7.6%/yr expected; 20c test borderline (~20c per share on adjusted EPS 2019-25, ~7c GAAP, ~11c counting +$1.8B net debt); GAAP ROE ~33% on thin equity; issues: 4.0x net leverage ($12.6B net debt), Popeyes comps negative 2025-26, BK US recovery bought with up to $550m remodel money, 3G (~21%) selling units, ~18% adjusted tax rate; medium-high risk, 35% MOS; doc https://claude.ai/artifact/CyM8GzHXP7P2Wxz3YfkiYS; review on Q4 2026 results (Feb 2027) | 2026-12-18 |
| 64h | ~~WING~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-21: Watch, buy price $54 (intrinsic $90; close $150.90 12-17). ~35x unlevered owner earnings (~$145m), ~7%/yr expected; 20c test passes (~59c per share 2020-25, ~49c pre-tax on new operating capital); return on operating capital ~47% pre-tax; issues: US same-store sales down 6 quarters (-5.4% Q3 2026, 2026 guide -6.5% to -7%), AUV $2.06m to $1.85m, wings ~57% of purchases, one distributor, ~4.5x debt/EBITDA with ~$720m of 2.8-3.7% notes to refinance, buybacks at ~$242 avg; high risk, 40% MOS; review on Q4 2026 results (Feb 2027) | 2026-12-18 |
| 64i | ~~BROS~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-18: Watch, buy price $14.51 (intrinsic $26.30; close $32.51 12-17). Drive-thru coffee, 1,273 shops, +15-20%/yr; ~42x 2026 owner earnings (~$150m unlevered, 25% tax on all units, 178.0m fully exchanged shares); ~4%/yr expected; 20c test passes narrowly (28c from 2023, 20c from 2022); ROE 13% (2025) rising; issues: visits +0.4% Q3 2026 and guidance cut, 2027 cannibalization, McDonald's/7 Brew, $974m TRA, founder control, capex > owner earnings; high risk, 40% MOS; review on Q4 2026 results (Feb 2027) | 2026-12-18 |
| 64j | ~~ARCO~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-18: Watch, buy price $2.23 (intrinsic $8.39; close $6.39 12-17). McDonald's operator in Latin America, ~9x normal profit (~$150m), ROE 23-64% on small currency-shrunk equity; 20c test borderline fail (18c from 2019, ~12c counting +$0.5B debt); ~7%/yr expected in USD (profit reinvested, grows ~6%/yr in dollars); new MFA 2025-2044, royalty 6% then 6.25% (2035), 6.5% (2040); issues: BRL/ARS/MXN vs dollar debt, Argentina, Staton controls vote; high risk, 40% MOS; review on FY2026 results (Mar 2027) | 2026-12-18 |
| 65 | ~~(industry study)~~ | healthcare_services (managed care, PBMs, drug distributors, hospitals, post-acute and home care, dialysis, outpatient) + medical labs DGX, LH from life_science_tools; device makers excluded | neutral | Duet | done | Done 2026-12-18: neutral confirmed (government sets much of the pay; insurer costs spiked 2024–25; ACA subsidy loss and Medicaid cuts hit hospitals). Best: ENSG, MCK, HCA, EHC. Closest to a buy price: UHS (~13% fall needed), DVA (~31%). Picks below; later: ELV, COR, CAH, LH, CHE, OPCH; too hard: HUM, CNC, MOH, CVS, PACS, ACHC, CYH. Study: industries/healthcare_services/_industry.md. Numbers from Webull, check in 10-K | 2026-12-18 |
| 65a | ~~UNH~~ | healthcare_services | neutral | Duet | done | Done 2026-12-19: Watch, buy price $206 (close $349.16; ~10%/yr expected; fails 20c test, ~5c on 2026 guide, ~10c on 2027; open DOJ Medicare probe; 2027 adj EPS guide > $23.50; 40% MOS) | 2026-12-19 |
| 65b | ~~CI~~ | healthcare_services | neutral | Duet | done | Done 2026-12-18: Watch, buy price $167 (intrinsic $374; close $253.76 12-17). ~12x unlevered owner earnings (~$27/share), ~12.8%/yr expected; ROE 7-19% (avg 12%, goodwill-heavy); paid out 137% of profit 2020-25; 20c test fails (~16c per share on adjusted EPS, GAAP EPS fell); total adjusted profit only ~3%/yr, per-share growth from buybacks; issues: Express Scripts rebate-to-fee shift (2027-28, PBM profit -22% Q3 2026), PBM reform, FTC insulin deal, politics; high risk, 40% MOS; review on Q4 2026 results (Feb 2027) | 2026-12-18 |
| 65c | ~~MCK~~ | healthcare_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $557 (intrinsic $874; close $1,058.97 12-18). Drug distributor, ~25.6x unlevered owner earnings (~$5.3bn from FY2027 adj. guide $45.60-46.40), ~6%/yr expected at 18x exit (~12.8% if 25.6x holds, bear ~-1%); ROE n/a (negative equity, payouts 121% of profit FY22-26); 20c test fails per share (~16c, buybacks at 15-25x), passes on capital used (~63c); issues: opioid liabilities ~$5.1bn to ~2038 (counted as debt), drug-price laws, big customers (CVS to 2032), oncology deals (Precision Medicine $2.25bn, Option Care ~49%), Med-Surg split, debt $9.2bn; 30% MOS; review Q3 FY2027 (Feb 2027). Doc: https://claude.ai/artifact/7dLGvL6gNVNgM3C5pFrhgw | 2026-12-21 |
| 65d | ~~HCA~~ | healthcare_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $170 (intrinsic $262; close $490.26 12-18). Largest hospital operator; ~23x unlevered owner earnings after an assumed state-payment cut (~$6.6bn; ~20x with no cut), ~3%/yr expected (2-6% per share, ~7% if no cut); ROE n/a (negative equity, payouts 125% of profit); return on capital ~21-23%; 20c test fails per share (~17c 2019-25, buybacks at 13-17x), passes on capital used (~39c); Medicaid supplemental/directed program revenue $6.2bn gross 2025, net est. ~1/4-1/3 of pre-tax profit (vs UHS ~3/4), law phases down from 2028; issues: ACA subsidy loss (uninsured 8.5%->10.5%), Medicaid work rules 2027, debt $50.5bn ~3.2x, NC AG Mission Health suit to trial; 35% MOS; review Q4 2026 results/2027 guide (late Jan 2027). Doc: https://claude.ai/artifact/CQE8A2cB4VwriZoyKfK28F | 2026-12-18 |
| 65e | ~~DGX~~ | healthcare_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $94 (intrinsic $186; close $271.81 12-18). Largest US lab; ~24.4x unlevered owner earnings (~$1.45bn, 2026 adj. guide $11.25-11.35), ~0.5%/yr expected at 16x exit (~8-9% if 24x holds, bear ~-5%); ROE ~14-16% outside COVID (goodwill-heavy); 20c test fails (~19c classic 2018-25, ~10c per share, ~14c on capital used; COVID windfall spent on $3.4bn buybacks 2021-22); issues: Medicare PAMA cuts up to 15%/yr delayed to Mar 2027 (House passed delay through 2027), Oct 2026 Quanum data breach + 7 class actions, revenue per test -4.2% Q3 2026, debt $5.55bn; 30% MOS; review Q4 2026 results (Feb 2027). Doc: https://claude.ai/artifact/5RYP8Z3NgVRkJvQSZEPxAM | 2026-12-21 |
| 65f | ~~UHS~~ | healthcare_services | neutral | Duet | done | Done 2026-12-18: Watch, buy price $74 (intrinsic $212; close $182.51 12-17). ~13.6x normal owner earnings after the 2025 law's cut; ~7%/yr expected (2% if state payments halved, 13% if no cut). State Medicaid supplemental payments ~$1.36B pre-tax = ~3/4 of pre-tax profit (ROE ~5% without them; 22% reported 2025); law cuts $360-400M/yr by 2032 (company worst case), 2027 loses $175-200M one-offs. 20c test fails (17c per share 2018-25). Issues: psychiatric-hospital verdicts (Pavilion, Cumberland, Nevada), Miller family 91% of vote, debt $5.7B (+$1B in 2026, Talkspace $835M). High risk, 40% MOS; review on Q4 2026 results/2027 guide (Feb 2027) | 2026-12-18 |
| 65g | ~~DVA~~ | healthcare_services | neutral | Duet | done | Done 2026-12-18: Watch, buy price $69 (close $162.87; ~12%/yr expected; 20c test n/a classic, ~35c on capital; debt 3.4x, HHS kidney plan, past settlements, 40% MOS). Berkshire ~45% | 2026-12-18 |
| 65h | ~~ENSG~~ | healthcare_services | neutral | Duet | done | Done 2026-12-19: Watch, buy price $101 (intrinsic $168; close $194.11 12-17). Nursing-home roll-up, 418 operations, owns 189 properties; ~29x unlevered owner earnings (~$394m), ~7%/yr expected (bear ~-1%, bull ~12%); ROE 26% (2020) to 19% (2025); 20c test fails narrowly (~16c 2020-25, ~18c from 2019, ~13c on capital used); issues: Hunterbrook and Muddy Waters short reports June 2026 (staffing, "license rental", FCA exposure claim), past $48m (2013) and ~$47m settlements, ~69% government payers; high risk, 40% MOS; Too hard if a regulator acts; review on Q4 2026 results (Feb 2027) | 2026-12-19 |
| 65i | ~~EHC~~ | healthcare_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $54 (intrinsic $120; close $126.56 12-17). Inpatient rehab hospitals, 173 hospitals; ~21x unlevered owner earnings (~$730m after JV partners), ~4.7%/yr expected at 16x exit (~12% if 21x holds, bear ~-3%); ROE ~27% 2023-25; 20c test passes (26c 2021-25; ~19-22c per share); issues: ~82% Medicare + MA, MedPAC wants -7% (for-profit margin 24.6%), CMS gave +2.3% FY2027, audits, $48m FCA settlement 2019, HealthSouth past; 35% MOS; review Q4 2026 results (Feb 2027), FY2028 IRF rule | 2026-12-18 |
| 65j | ADUS | healthcare_services | neutral | Duet | done | Small: home care, EPS 2.5x since 2020, low debt; ROE ~10% (goodwill), Medicaid-heavy; ~44% fall needed | 2026-12-18 |
| 67 | ~~(industry study)~~ | materials: chemicals only (specialty chemicals, industrial gases, coatings; packaging, metals and mining stay unowned) | headwind | Duet | done | Done 2026-12-18: headwind for commodity chemicals (too hard), neutral for gases and best specialty/coatings. Picks below; none near a buy price (NEU ~8%/yr, RPM ~7%/yr closest). Study: `industries/materials/_chemicals.md` | 2026-12-18 |
| 67a | ~~LIN~~ | materials | neutral | Duet | done | Done 2026-12-19: Watch, buy price $207 (intrinsic $276; close $492.24 12-17). ~32x normal owner earnings (~$7.9B unlevered), ~2.7%/yr expected; 20c test passes per share (~32c GAAP 2021–25, ~23c adjusted 2021–26E; whole company paid out ~118%, debt $14B→$27B); ROE 18–19% GAAP, understated by $39B merger goodwill; Russia liabilities $1.8B; review on FY2026 results (early Feb 2027). `industries/materials/LIN/` | 2026-12-18 |
| 67b | ~~SHW~~ | materials | headwind | Duet | done | Done 2026-12-21: Watch, buy price $120 (intrinsic $172; close $336.50 12-17). ~33x owner earnings (~$2.9B), ~3.6%/yr expected; 20c test fails per share (9-10c 2020-25, ~13c 2016-25), ~17-20c on capital added; paid out ~98% of profit, ~$2.4B buybacks in 9M 2026 partly debt-funded, debt $11.8B; soft housing/DIY demand into 2027; lead-pigment suits (2019 California $305M shared). `industries/materials/SHW/` | 2026-12-21 |
| 67c | ~~ECL~~ | materials | headwind | Duet | done | Done 2026-12-21: Watch, buy price $108 (intrinsic $155; close $302.02 12-18). ~39x owner earnings (~$2.55B incl. CoolIT), ~2.8%/yr expected; 20c test borderline (~24c reported EPS, ~17c adjusted per share 2021-25; ~18c on capital added 2020-25); CoolIT data-center cooling bought Jul 2026 for $4.6B with $5.0B new debt (debt $8.2B→$13.2B); 2026 adj. EPS guide cut to $8.10-8.20. `industries/materials/ECL/` | 2026-12-21 |
| 67d | ~~APD~~ | materials | neutral | Duet | done | Done 2026-12-21: Watch, buy price $100 (intrinsic $185; close $289.32 12-18). Gas moat (on-site ~half of sales, 15-20 yr contracts) but ~25x unlevered owner earnings (~$3.05B), ~1.6%/yr expected at an 18x exit (~8% if 25x holds); 20c test fails (~17c per share on adjusted EPS before $24.63/share after-tax write-offs FY2025-26; ~7-11c on all capital added); debt $3.3B (2019) to $17.8B; NEOM green ammonia (APD one-third, sole buyer/marketer with Yara) not yet running; no buybacks; FY2027 adj. EPS guide $14.15-14.50; high risk, 35% MOS. `industries/materials/APD/` | 2026-12-18 |
| 67e | ~~RPM~~ | materials | headwind | Duet | done | Done 2026-12-18: Watch, buy price $39.86 ($98.88 close Dec 17); ~3.7%/yr; fails 20c test (10–12c 2021–26, ~15c over 10 yrs); growth leans on bolt-on deals, FCF lags profit, construction soft; 2020 SEC $2M disclosure penalty (old). `industries/materials/RPM/` | 2026-12-18 |
| 67f | ~~PPG~~ | materials | headwind | Duet | done | Done 2026-12-21: Watch, buy price $56 (intrinsic $92; close $115.92 12-18). ~19x owner earnings (~$1.70B), ~6.5%/yr expected; 20c test fails (~8.5c GAAP and ~0c adjusted per share 2021-25, ~10c on capital added; ~25c only from the COVID 2020 base); sales flat ~$15.9B 2021-25, adj. EPS $7.59 (2021) to $7.58 (2025), 2026 guide $7.90-8.10; net debt $5.2B (~2x); Industrial segment profit -14% Q3 2026; legacy asbestos/environmental reserves TODO. `industries/materials/PPG/` | 2026-12-18 |
| 67g | ~~NEU~~ | materials | headwind | Duet | done | Done 2026-12-18: Watch, buy price $445 ($691.28 close Dec 17); ~10%/yr; 20c test mixed (39c 2021–26, ~13c over 10 yrs per share); no red flags. `industries/materials/NEU/` | 2026-12-18 |
| 67h | ~~HWKN~~ | materials | headwind | Duet | done | Done 2026-12-21: Watch, buy price $57 (intrinsic $85; close $143.14 12-18). ~33x owner earnings (~$97M), ~1.6%/yr expected (~9% if the multiple holds); ROE 18-22% on start equity, NI +15%/yr FY2017-26 via bolt-on water-treatment deals; 20c test fails narrowly (19c tool, ~15c per share, ~14c on capital added; FY2026 deals $167M not yet fully earning); debt $149M to $244M FY2026, now $229M (1.2x EBITDA); food/nutrition profit -17% FY2026; Q2 FY2027 EPS +23%; review on FY2027 results (~May 2027). `industries/materials/HWKN/` | 2026-12-18 |
| 67i | ~~BCPC~~ | materials | headwind | Duet | done | Done 2026-12-21: Watch, buy price $72.75 (intrinsic $112; close $162.51 12-18). ~27x pro forma owner earnings (~$228M unlevered incl. Dec 2026 deals), ~5.4%/yr expected (~10-11% if the multiple holds); ROE 11.5-13.5% on start equity (goodwill ~$980M); 20c test fails (~15c per share, 19c tool, ~18c on capital); Dec 2026 deals: Innophos nutraceuticals $200M + Everwell $725M (+$85M earnout) at ~15.4x EBITDA, debt to ~2.6x; review on FY2026 results (late Feb 2027). `industries/materials/BCPC/` | 2026-12-18 |
| 67j | ~~ODC~~ | materials | headwind | Duet | done | Done 2026-12-21: Watch, buy price $31.66 (intrinsic $53; close $68.96 12-21). Cat litter + absorbent clays from own mines (40+ yrs reserves), net cash; ROE 3.5% (FY2022) to 20-26% FY2023-26 after price rises; 20c test passes (~32c dividends-only FY2021-26, ~21-26c on fairer base/normal profit; tool 57c); ~21.5x owner earnings (~$46M normal), ~1.5%/yr expected (exit 16x), ~7% if multiple holds; issues: margins near decade highs and slipping (Q1 FY2027 GM 27.2%, freight +26%/t, NI -12%), Walmart 18%, big litter rivals, Class B family control; 30% MOS; doc https://claude.ai/artifact/4UAsXWtSaEH4o2PHzmksvF; review on Q2 FY2027 results (~early Mar 2027). `industries/materials/ODC/` | 2026-12-18 |
| 68 | (industry study + all companies) | pharma_biotech (big pharma, profitable biotech, animal health; pre-revenue biotech goes to too hard as a group) | neutral | US_Market | done | Study + 10 deep dives, all Watch; ZTS closest (~15%/yr, buy $64), UTHR ~5% | 2026-12-21 |
| 68a | (industry study + all companies) | life_science_tools (lab tools, drug-trial services, testing; labs DGX/LH stay with Duet's healthcare_services) | neutral | US_Market | done | Study + 8 deep dives, all Watch; none near (IQV cheapest at 25x OE, buy $74) | 2026-12-21 |
| 68b | (industry study + all companies) | apparel_luxury (apparel, footwear, handbags; department stores stay in retail) | neutral | US_Market | done | Study + 8 deep dives, all Watch; DECK ~4% above buy price, LULU ~19% above ($90.66 vs $76), NKE ~14%/yr | 2026-12-21 |
| 68c | (industry study + all companies) | energy (oil and gas producers, integrated, midstream pipelines, refiners, services, royalties; REI is a holding, stays as is) | neutral | US_Market | done | Study + 9 deep dives, all Watch at mid-cycle; none near (EPD ~6%/yr, EOG ~2%) | 2026-12-21 |
| 68d | (industry study + all companies) | real_estate (REITs and real estate services) | neutral | US_Market | done | Study + 9 deep dives, all Watch; none near (ELS ~7%/yr best) | 2026-12-21 |
| 68e | (industry study + all companies) | conglomerates (BRK-B, L, IEP) | neutral | US_Market | done | Overlap: Duet owns the study (row 74). US_Market deep dives done before the overlap was seen: BRK-B Watch $275, L Watch $54, IEP too hard (Duet rows 74a/74b can reuse) | 2026-12-21 |
| 68f | (industry study + all companies) | media_entertainment: streaming, studios, TV networks, music, games publishers, live events, advertising agencies | headwind | US_Market | done | Done 2026-12-21: 9 Watch (NFLX $47.89 closest ~14%/yr, OMC $34.86, WMG $14.27, DIS $58.18, NWSA $13.70, FOXA $35.09, TKO $81.15, FWONA $35.50, NYT $35.38); SIRI, LYV too hard | 2026-12-21 |
| 66 | (industry study) | business_services: business and environmental services only (waste WM, RSG, WCN, CLH, CWST, GFL; uniforms CTAS, UNF; pest ROL; auctions CPRT, RBA; equipment rental URI, MGRC, HRI; APG, FTDR, SCI, ABM and small/mid growth names). Distribution is row 63; staffing, education, consulting and outsourcing stay unowned | neutral | Duet | done | Done 2026-12-18: study in industries/business_services/_study_environmental_services.md. All 10 picks trade at 18-45x earnings, ~10-12%/yr now; closest SCI and CPRT (need ~50% fall). Left out UNF (FTC suit on Cintas deal), RBA, CWST, GFL, URI (cyclical), APG, ABM | 2026-12-18 |
| 66a | ~~WM~~ | business_services | neutral | Duet | done | Done 2026-12-19: Watch, buy price $108 (intrinsic $162; price $235.20). Landfill moat, core price +5.8%, ROE 21-40%; 25.5x unlevered owner earnings (~$4.6B); expected ~6%/yr (~11% if 25x holds); 20c test ~17-19c per share (fails narrowly), ~14c counting $9.1B new debt (Stericycle); review on FY2026 10-K | 2026-12-19 |
| 66b | ~~RSG~~ | business_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $101 (intrinsic $148; price $240.87). Landfill moat, core price +5.3%, ROE 12% (2020) → 19% (2024-26); 28.3x unlevered owner earnings (~$3.1B); expected ~3.7%/yr (~10% if 28x holds); 20c test ~21c (10y) / 19.5c (5y) per share, at the hurdle; ~10-12c counting $5.9B new debt; review on FY2026 10-K | 2026-12-21 |
| 66c | ~~CTAS~~ | business_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $89 (intrinsic $129; price $223.62). Uniform rental leader, route density moat, op. margin 16% (FY20) → 23% (FY26), organic +9.3% Q2 FY27, ROE 40-43% on start equity; 41x unlevered owner earnings (~$2.25B FY27E); expected ~-0.6%/yr (~12% if 40x holds); 20c test ~19-21c per share (at the hurdle; kept money mostly buys back stock at 30-45x); debt ~$2.7B flat; FTC + 7 states + DC suing to block UniFirst ($5.5B); review on Q3 FY27 (late Mar 2027) and FY27 10-K | 2026-12-18 |
| 66d | WCN | business_services | neutral | Duet | done | Done 2026-12-21: Watch, buy $59 vs $169.62 (Dec 18), ~32x owner earnings, ~1.7%/yr (~11% if multiple holds); 20c test fails (~13-17c, ~9c with debt); Chiquita Canyon lawsuits open. industries/business_services/WCN/research.md | 2026-12-21 |
| 66e | ~~ROL~~ | business_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $15 (intrinsic $22; price $38.06 12-21). Pest control (Orkin), capex <1% of sales, ROE 32-40% on start equity; ~32x unlevered owner earnings (~$585M), ~-0.3%/yr expected (~9% if multiple holds); 20c test passes (~31c, ~21c counting added debt); issues: AI search cutting home leads (residential organic +2.3% Q3 2026), op. margin -140bp, TTM profit flat, acquisitions ~40% of cash, FTC non-compete order 2026; review on Q4 2026 results (Feb 2027) | 2026-12-21 |
| 66f | ~~CPRT~~ | business_services | neutral | Duet | done | Done 2026-12-19: Watch, buy price $19.85 (intrinsic $28.35; price $32.57). Wide-moat salvage auctions, no debt; but US units −4.4% (Q1 FY27), profit −19%, CEO change (Adair back), $1.9B cash buy of near break-even ACV Auctions; 21.3x owner earnings, ~8.7%/yr; 20c test fails on totals (8.5c FY21–26, idle cash) but ~24c on capital put to work. `industries/business_services/CPRT/` | 2026-12-18 |
| 66g | ~~SCI~~ | business_services | neutral | Duet | done | Done 2026-12-18: Watch, buy price $32.50 (intrinsic $64; price $72.58). Steady funeral/cemetery leader, ROE 22-46% on small equity, ~$18B preneed backlog; but slow growth, debt-funded buybacks (debt ~3.8x EBITDA), retained test ~15c per share (fails), $7.6B trusts tied to markets; ~8%/yr at today's price; review on FY2026 10-K (mid-Feb 2027) | 2026-12-18 |
| 66h | ~~CLH~~ | business_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $114 (intrinsic $183; price $285.27). Scarce hazardous waste incinerators/landfills, PFAS upside; but 2026 lifted by base oil shortage (SKSS +209% in Q3) and a ~$120M emergency job, debt-funded deals (debt $1.6B → $2.9B), no dividend; 28.8x owner earnings, ~2.4%/yr (11% if multiple holds); 20c test fails per share (~15c 2021–25, ~11c counting debt). `industries/business_services/CLH/` | 2026-12-18 |
| 66i | ~~FTDR~~ | business_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $39.50 (intrinsic $65; price $88.46 12-21, $89.60 close 12-18). Largest US home warranty company (American Home Shield, 2-10), prepaid, capex ~1% of sales; members +1%, retention 79.7%; EBIT margin 8.6% (2022) to 20.6% TTM, swings with claims costs; no dividend, all cash to buybacks ($1B new authorization) and the debt-funded 2-10 deal; debt $1.15B; ~20.7x owner earnings (~$340M normalised), ~3%/yr expected (~10% if multiple holds); 20c test fails (~13-19c per share). Doc https://claude.ai/artifact/S7pDiwAPgnjkzCebi5iSz7; review on FY2026 results (late Feb 2027) | 2026-12-18 |
| 66j | ~~MGRC~~ | business_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $41.18 (intrinsic $97; price $123.83 12-21, $122.98 close 12-18). Modular classroom/office, storage and test-equipment rental; ROE ~13%; 20c test fails (12-17c); ~21x owner earnings (~$175M unlevered); ~1%/yr expected (~8% if 21x holds); debt $618M rising (2026 capex raised to $270-290M for TRS data-center demand); modular sales down, revenue guide cut; new CEO Apr 2026 (internal). Research in industries/business_services/MGRC | 2026-12-21 |
| 66k | LQDT | business_services | neutral | Duet | to do | From environmental services study: backup pick: small surplus-goods auctions, ~10%/yr growth; rough buy ~$17 vs $32.78 | 2026-12-18 |
| 69 | ~~LEN~~ | homebuilders | neutral | Duet | done | Done 2026-12-21: Watch, buy price $34 (intrinsic $90; price $61.98). Q4 FY2026 EPS $0.06, home gross margin 12.2% (Q1 FY27 guide ~11%) vs 21-25% at DHI/PHM/NVR; ROE 3.8% FY2026; normal owner earnings ~$1.75B (10.4x EV), ~8%/yr expected (bear -3%, bull 16%); 20c test fails (14.5c per share FY2019-24, ~3-6c on normal earnings); volume-first + land-light (97% optioned, Millrose) squeezes margins; payouts 171% of FY2026 profit. Rest of homebuilders still unowned. `industries/homebuilders/LEN/` | 2026-12-21 |
| 69e | ~~(industry study)~~ | energy: oil and gas | neutral | Duet | done | Stopped 2026-12-21 by Duet: US_Market finished the energy study and 9 deep dives (row 68c), so Duet did not duplicate it | 2026-12-21 |
| 70 | ~~(industry study)~~ | restaurants_leisure: travel and leisure part (hotels, casinos and betting, cruise lines, theme parks, ski, fitness, leisure products like toys and boats) | neutral | Duet | done | Done 2026-12-21: neutral. Hotel brand owners (MAR, HLT) best economics but ~79% above rough buy prices and fail 20c per share (~11c); cruise and attractions capital and debt heavy; casinos have license moats but leases/debt. Closest: MAT (~38% above, backup), CHDN and BYD (~47%), PLNT (~50%, passes 28c), LVS (~54%). Watch not now: H, CHH, WH, IHG, CCL, NCLH, RRR, WYNN, MTN, PRKS, LTH, OSW, BC, MBUU, MCFT; too hard: MGM, CZR, PENN, BALY, FUN, DKNG, FLUT, RSI, TNL, HGV, VAC, LIND, SPHR, MSG cos. Study: industries/restaurants_leisure/_industry_travel_leisure.md; doc https://claude.ai/artifact/1EU1NxZtaQjC4AfYqwc4FF; Webull numbers (SEC blocked) | 2026-12-21 |
| 70a | ~~MAR~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-21: Watch, buy price $127 (intrinsic $182; close $401.12 12-21). 10,241 hotels / 1.83m rooms, fee model; ~35x unlevered owner earnings (~$3.45B on 2026 adj. EPS guide $12.07-12.14, less recurring key money), ~2%/yr expected at a 22x exit (~10% if 35x holds); 20c test fails (~19c per share 2019-25, ~11c counting +$6.1B debt); ROA ~10%, ROIC ~29%; equity -$5.1B, debt $16.8B (~2.7x adj. EBITDA); Q3 2026 RevPAR +6.5%, net rooms +4.6%; medium risk, 30% MOS; doc https://claude.ai/artifact/6HQikde2H9LrZGYWDvTESF; review on Q4 2026 results (Feb 2027) | 2026-12-21 |
| 70b | ~~HLT~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-21: Watch, buy price $118 (intrinsic $168; close $351.77 12-21). 9,494 hotels / 1.39m rooms, fee model, net units +6% (2026 guide 6-7%); ~36x unlevered owner earnings (~$2.55B), ~2%/yr expected at a 22x exit (~11% if 36x holds); 20c test fails (~18c per share 2019-25, ~10c counting +$3.3B debt; ~25c on TTM EPS); ROA ~9%, ROIC ~38%; equity -$6.6B, debt $13.5B (~3.3x adj. EBITDA); medium risk, 30% MOS; doc https://claude.ai/artifact/YRFC26QzJTTp7UoiVrGA9R; review on Q4 2026 results (Feb 2027) | 2026-12-21 |
| 70c | ~~RCL~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-21: Watch, buy price $111 (20%-a-year price at 15x exit; intrinsic $243; close $318.11 12-21). Record year: 2026 adj. EPS guide $17.85-17.95, but Q3 net yields only +0.6% cc; ~22x unlevered owner earnings on a below-peak ~$4.9B, ~2.6%/yr expected; 20c test fails over the cycle (2020-22 losses $13.2B, shares +28%); ROE ~56% on shrunk equity; debt $22.4B; high risk, 40% MOS; doc https://claude.ai/artifact/7SE1qTsRmVNr6Fp48WnpJg; review on Q4 2026 results (late Jan 2027) | 2026-12-21 |
| 70d | ~~VIK~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-21: Watch, buy price $41.58 (20%-a-year price at 18x exit; intrinsic $79; close $96.44 12-21). Premium river/ocean cruises; 2027 bookings +17% at +8% per PCD, capacity +15%; Q3 2026 hit by European river low water (~$100m); ~29x unlevered owner earnings (~$1.63B), ~3%/yr expected; ROA ~10%, ROIC ~40% (customer deposits ~$4.9B); 20c test not meaningful (listed 2024); founder control; medium-high risk, 35% MOS; doc https://claude.ai/artifact/LABibADybWaDYZYQbYhL1K; review on Q4 2026 results (Mar 2027) | 2026-12-21 |
| 70e | ~~LVS~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-21: Watch, buy price $4.53 (20%-a-year price at 14x exit; ~$10 if owner earnings ~$2.55B; intrinsic $25; close $35.58 12-21). Macao (75.56% of Sands China) + Marina Bay Sands; Q3 2026 adj. property EBITDA -17%, margins down in both markets; ~19x unlevered owner earnings (~$2.15B) incl. ~$4B Sands China minority in EV, ~3%/yr expected; 20c test fails (continuing EPS $3.32 2019 -> $2.35 2025); equity ~0, debt $15.4B, debt-funded buybacks; high risk, 40% MOS; doc https://claude.ai/artifact/4WdP2ciG3aL48o7ZmEwSCs; review on Q4 2026 results (late Jan 2027) | 2026-12-21 |
| 70f | ~~CHDN~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-21: Watch, buy price $41.13 (20%-a-year price at 14x exit; intrinsic $118; close $93.29 12-21). Kentucky Derby + HRM venues (KY, VA) + regional casinos + TwinSpires; ~14x unlevered owner earnings (~$0.79B), ~10%/yr expected (best in the group so far); 20c test fails (~15c per share 2019-25, ~5c counting ~$3.7B new debt); net bank leverage 3.8x; Q3 2026 adj. EBITDA +1%, Virginia HRM tax change; medium-high risk, 35% MOS; doc https://claude.ai/artifact/N8C1cHbqs8h3F5vwmCgkLR; review on Q4 2026 results (Feb 2027) | 2026-12-21 |
| 70g | ~~BYD~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-21: Watch, buy price $33.70 (20%-a-year price at 11x exit; intrinsic $84; close $77.02 12-21). Regional + Las Vegas locals casinos; ~12x unlevered owner earnings (~$0.66B), ~7%/yr expected; 20c test passes (~25c per share 2019-24, debt down; weak 2019 base, EPS flat since 2022); diluted shares -9%/yr since 2021; FanDuel stake sold 2025 (~$1.4B gain); Q3 2026 revenue and EBITDAR flat; debt $2.7B (~2x EBITDAR) plus leases; medium risk, 30% MOS; doc https://claude.ai/artifact/7fNQeDTPFWcNzXNA7UmgMg; review on Q4 2026 results (Feb 2027) | 2026-12-21 |
| 70h | ~~PLNT~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-21: Watch, buy price $30.50 (20%-a-year price at 16x exit; intrinsic $64; close $53.76 12-21). Low-price gym franchisor + ~corporate clubs (Sunshine 2022, Be-Fit Portugal Q3 2026); ~17x unlevered owner earnings (~$0.37B), ~12%/yr expected (closest in the group, ~43% above); 20c test fails (~16-19c per share, ~7c counting new debt; revises study's rough 28c); SSS +1.5% Q3 2026, 2026 outlook raised after May cut; securitised debt ~$2.5B (~4.3x adj. EBITDA), equity -$0.6B; medium-high risk, 35% MOS; doc https://claude.ai/artifact/TNnZKJGBL6WAgByPdTsohY; review on Q4 2026 results (late Feb 2027) | 2026-12-21 |
| 70i | ~~HAS~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-21: Watch, buy price $50.70 (20%-a-year price at 15x exit; intrinsic $84, upside case ~$101/$62). Magic (WotC ~49% margin) + toys; ~19x unlevered owner earnings (~$0.9B normalized), ~5%/yr expected (~8.7% if 2026 level holds); 20c test fails in substance (nothing retained, dividends 194% of EPS, net debt/share $3.5 to $14.8, eOne/digital write-offs ~$3.6B 2022-2025); 2026 near peak (record Magic, ~$55m tariff refunds); net debt ~$2.1B; medium-high risk, 35% MOS; doc https://claude.ai/artifact/7WCaSSFgUu1WU6EXbC92Sz |
| 70j | ~~MCRI~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-21: Watch, buy price $62.19 (20%-a-year price at 14x exit; intrinsic $95). Two owned casinos (Atlantis Reno, Black Hawk CO), no bank debt, cash $137m; ~15.6x unlevered owner earnings (~$120m), ~6.6%/yr expected; ROE ~17% (5-yr avg); 20c test borderline (~19.6c per share 2016-TTM, ~16.6c counting the ~$80m PCL judgment liability under appeal); growth slowed to +2.4% Q3 2026; medium risk, 30% MOS; doc https://claude.ai/artifact/WLF6C9bceXfY2d9FBpFNij |
| 70k | ~~MAT~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-21: Watch, buy price $4.58 (20%-a-year price at 11x exit; intrinsic $12.30; revises the study's rough $8.50, which used TTM GAAP P/E with one-offs and left out $1.8B net debt). Toy maker, sales flat ~$5.4B since 2016, adj. operating profit falling (~$739m 2024 to $500-570m 2026 guide); ~13x unlevered owner earnings (~$460m), ~5%/yr expected; 20c test fails (~11c); Barbie -13%, Fisher-Price -12% 9M 2026; medium-high risk, 35% MOS; doc https://claude.ai/artifact/RDuyMM5BqXb3m5SEWc3agJ |
| 71 | ~~(industry study)~~ | telecom_cable: wireless carriers, cable and fiber broadband, satellite and small carriers (towers stay in real_estate) | headwind | Duet | done | Done 2026-12-21: headwind confirmed (cable losing broadband to fixed wireless and fiber). Picks: TMUS, VZ, T, CMCSA, CHTR, AMX, IDT, SPOK, CALX, TDS; Comcast closest (rough buy $22 vs $26.23); best small/mid IDT (rough $45 vs $79.14). industries/telecom_cable/_industry.md | 2026-12-21 |
| 71a | ~~TMUS~~ | telecom_cable | headwind | Duet | done | Done 2026-12-21: Watch, buy price $75 (intrinsic $149; price $168.55). Best US wireless operator, ~16x unlevered owner earnings (~$16.5B after ~$4B/yr spectrum allowance), ~7.6%/yr; ROE 11% 5y avg (17.8% 2025), 20c test ~21c per share (Sprint merger); account churn up 2026, phone churn no longer reported; Deutsche Telekom controls. industries/telecom_cable/TMUS/research.md | 2026-12-21 |
| 71b | ~~VZ~~ | telecom_cable | headwind | Duet | done | Done 2026-12-21: Watch, buy price $10 on the EV method (intrinsic $33; price $50.18); levered cross-check ~$33. ~16x unlevered owner earnings (~$23B), ~4.6%/yr on the whole business (~11-12% for shareholders while debt is cheap); 20c test fails (-1.7c, EPS flat 10 yrs); ROE 21.5% falling; debt ~$166B; Frontier closed Jan 2026. industries/telecom_cable/VZ/research.md | 2026-12-21 |
| 71c | ~~T~~ | telecom_cable | headwind | Duet | done | Done 2026-12-21: Watch, buy price $2.83 on the EV method (intrinsic $15; price $23.57); shareholder cross-check ~$12-15 (~11%/yr levered). ~16x unlevered owner earnings (~$20.5B after ~$4B/yr spectrum allowance), ~5.3%/yr on the whole business; ROE 10.7% 5y avg; 20c test fails (EPS $2.10 2016 vs ~$2.40 adj. 2026 guide); net debt $149.8B (3.13x) after EchoStar spectrum; fiber leader (39M+ locations). industries/telecom_cable/T/research.md | 2026-12-21 |
| 71d | ~~CMCSA~~ | telecom_cable | headwind | Duet | done | Done 2026-12-21: Watch, buy price $13 on the EV method (intrinsic $35; price $26.23); shareholder cross-check ~$22-23 (~17-18%/yr levered, closest big name). ~9x unlevered owner earnings (~$18.5B), ~10.6%/yr on the whole business; ROE 16.6% 5y avg; 20c test fails (~3-6c per share); broadband -144k in Q3 2026; NBCUniversal + Sky spin-off planned ~mid-2027. industries/telecom_cable/CMCSA/research.md | 2026-12-21 |
| 71e | ~~CHTR~~ | telecom_cable | headwind | Duet | done | Done 2026-12-21: Too hard (leverage). Debt principal $108.6B (~4.1x pro forma EBITDA) after debt-funded Cox purchase (Aug 2026); internet -233k and pro forma EBITDA -4% in Q3 2026; $6.3B impairment; ~15x unlevered owner earnings (~$12.5B); business worth less than debt + minority claims at -1% growth, no buy price. Added to portfolio/too_hard.md. industries/telecom_cable/CHTR/research.md | 2026-12-21 |
| 71f | ~~AMX~~ | telecom_cable | headwind | Duet | done | Done 2026-12-21: Watch, buy price $13.81 per ADR (intrinsic $34.40; price $24.82). Latin America leader; ~13x unlevered owner earnings (~USD 7.8B / MXN 140B, leases treated as rent), ~9.5%/yr before currency moves; ROE ~17% ex-2021 gain; 20c test 19.9c (just misses); 40% margin for peso, country, Slim control. Money converted from MXN at 18.0. industries/telecom_cable/AMX/research.md | 2026-12-21 |
| 71g | ~~IDT~~ | telecom_cable | headwind | Duet | done | Done 2026-12-21: Watch, buy price $53 (intrinsic $91; price $79.14). No debt, $268M cash; ROE 26% FY2022-26; 20c test passes from FY2022 (~24c per share, ~31c total; FY2021 base tax-boosted); ~19x unlevered owner earnings (~$95M), ~9%/yr; NRS +27%, BOSS Money +10%, net2phone +8%; Jonas family control. industries/telecom_cable/IDT/research.md | 2026-12-21 |
| 71h | ~~SPOK~~ | telecom_cable | headwind | Duet | done | Done 2026-12-21: Watch, buy price $6.55 (intrinsic $9.36; price $10.91). Hospital paging (units -7%/yr) + messaging software (bookings -28%); no debt; ~8.7x owner earnings (~$24M) shrinking ~4%/yr; ~3.8%/yr expected; ROE 6% 5y avg (fails); pays $1.25 dividend above EPS $0.75, cut likely. industries/telecom_cable/SPOK/research.md | 2026-12-21 |
| 71i | ~~CALX~~ | telecom_cable | headwind | Duet | done | Too hard (unpredictable cash flow); reference buy $16 vs $36.05 | 2026-12-21 |
| 71j | ~~TDS~~ | telecom_cable | headwind | Duet | done | Too hard (special situation: fiber build burns ~$450M/yr); no buy price | 2026-12-21 |
| 72 | ~~(industry study)~~ | materials: packaging and containers only (paper/containerboard packaging, plastic and flexible packaging, metal cans and closures, glass, industrial packaging; chemicals done, metals and mining stay unowned) | headwind | Duet | done | Done 2026-12-21: headwind for paper/containerboard and commodity plastics, neutral for cans, dispensing and labels. None near a buy price; cheapest decent: SLGN, SON (~10%/yr rough), AVY (~9%). Study: industries/materials/_packaging.md. Too hard: IP, SW, GPK, OI, AMBP, MAGN, MATV, PACK, CLW, SLVM. Backups GEF, REYN. Webull data (SEC blocked), check in 10-K | 2026-12-21 |
| 72a | ~~PKG~~ | materials | headwind | Duet | done | Done 2026-12-21: Watch, buy price $55.69 (intrinsic $112; close $227.71 12-21). Best-run US box maker (10 mills, 5.8M tons, 91 box plants), op. margin 11-17% every year, ROE 15-38%; ~27x unlevered owner earnings (~$890M), ~-3%/yr expected at a 16x exit (~7.6% if 27x holds); 20c test fails over the cycle (~10-13c per share, 19c from the 2020 trough); Greif mills $1.8B debt-funded Sep 2025, debt ~$4.0B; special items every year; review on FY2026 results (late Jan 2027). `industries/materials/PKG/` | 2026-12-21 |
| 72b | ~~AVY~~ | materials | neutral | Duet | done | Done 2026-12-21: Watch, buy price $66.23 (intrinsic $137; close $172.46 12-21). Label-materials leader + largest RFID inlay maker, op. margin ~10-11%, ROE 24-49% on small (buyback-shrunk) equity; ~19.6x unlevered owner earnings (~$860M), ~4.3%/yr expected at a 16x exit (~10% if 19.6x holds); 20c test fails (~15c per share FY2016-25, ~6c from FY2019; adj EPS flat ~$9-10 since 2021 despite ~$1.8B deals + ~$1.8B buybacks); debt $3.6B (~2.5x EBITDA); RFID logistics down; review on FY2026 results (late Jan/early Feb 2027). `industries/materials/AVY/` | 2026-12-21 |
| 72c | ~~CCK~~ | materials | neutral | Duet | done | Done 2026-12-21: Watch, buy price $22.48 (intrinsic $79; close $118.41 12-21). Beverage-can oligopoly (cans ~73% of sales, volumes +6% Q3 2026), metal passed through; ~19.7x unlevered owner earnings (~$1,060M) counting minority stakes at ~$1.8B, pension and asbestos; ~2.9%/yr expected at a 15x exit (~12% if 19.7x holds, leverage amplifies); 20c test fails (~9-13c per share; Signode earns ~5% on its price); debt $5.9B (~2.6x EBITDA), $2.5B buyback to 2029; review on FY2026 results (early Feb 2027). `industries/materials/CCK/` | 2026-12-21 |
| 72d | ~~BALL~~ | materials | neutral | Duet | done | Done 2026-12-21: Watch, buy price $17.94 (intrinsic $45; close $62.71 12-21). Largest can maker, pure cans since the 2024 aerospace sale; NA comparable margin ~10.6% vs EMEA ~12.6%, SA ~13.2%; ~19.7x unlevered owner earnings (~$1,220M), ~3.4%/yr expected at a 15x exit (~12% if 19.7x holds); 20c test borderline (~14-19c continuing, tool 12.6c); debt ~$7.3B (~3.2x EBITDA, +$1.2B in 2025 for buybacks); $475M UK pension buy-out charge 2026; FY2025 10-K not read (TODO); review on FY2026 results (early Feb 2027). `industries/materials/BALL/` | 2026-12-21 |
| 72e | ~~ATR~~ | materials | neutral | Duet | done | Done 2026-12-21: Watch, buy price $54.37 (intrinsic $94; close $132.52 12-21). Pharma devices (nasal pumps, inhaler valves, stoppers) ~46% of sales / ~69% of segment EBITDA, FDA filings lock in the device; beauty and closures ordinary; ~23.3x unlevered owner earnings (~$420M), ~3.2%/yr expected at an 18x exit (~9.4% if 23.3x holds); ROE 12-16%; 20c test borderline (tool 21.6c from 2020 trough, ~12-14c per share on fair bases); 2026 op. income -6.5% on sales +7.6%, Russia written off ($58M); debt ~$1.4B (~1.5x EBITDA); review on FY2026 results (early Feb 2027). `industries/materials/ATR/` | 2026-12-21 |
| 72f | ~~AMCR~~ | materials | headwind | Duet | done | Done 2026-12-21: Watch, buy price $5.19 (intrinsic $27, high risk 40% MOS; close $40.60 12-21). World's largest consumer packager after the all-stock Berry merger (Apr 2025); FY2026 FCF $1,229M, ~17.2x unlevered owner earnings (~$2,000M); ~3.7%/yr expected at a 13x exit (~15% if 17.2x holds; ~$15.6B net claims make it swing); 20c test n/a (pays out ~100% of GAAP NI, GAAP EPS $3.01 FY2021 → $2.38 FY2026); debt ~$14.8B (~3.9x EBITDA), goodwill+intangibles $18.7B; review on Jul-Dec 2026 10-K/T (~Feb 2027). `industries/materials/AMCR/` | 2026-12-21 |
| 72g | ~~SLGN~~ | materials | neutral | Duet | done | Done 2026-12-21: Watch, buy price $21.89 (intrinsic $31 less 30%; 20% price below zero at a 13x exit because of ~$4.1B net debt; close $37.42 12-21). Largest US food-can maker (>50% of units, pass-through to 2032 with Nestle 14%) + dispensing; ~16.1x unlevered owner earnings (~$505M), cheapest in the folder; ~3.2%/yr expected at a 13x exit (~14% if 16.1x holds); 20c test fails clearly (~7-9c per share, tool -2c: NI $359M 2021 → $288M 2025 despite ~$1.7B of deals); debt ~$4.5B; Trivium deal mid-2027 (~$2.3B cash, keeps 60%); review on FY2026 results (late Jan 2027). `industries/materials/SLGN/` | 2026-12-21 |
| 72h | ~~SON~~ | materials | headwind | Duet | done | Watch, buy $1.21 (high risk; intrinsic ~$40, less 40% $24). Close $43.75; ~13.7x unlevered OE ~$650M; ~3.7%/yr (~15% if multiple holds); fails 20c (~8-11c); $856M write-down Q3 2026; debt ~$4.3B (~3.4x EBITDA); new CEO Jan 2027 | 2026-12-21 |
| 72i | ~~TRS~~ | materials | headwind | Duet | done | Watch, buy $27.95 (intrinsic ~$40 less 30%; 20% price $31.61). Close $38.16; net cash ~$760M after aerospace sale (~56% of market cap), so ~13.5x OE ~$50M for the business left; ~9.3%/yr; fails 20c on what is left; Norris Cylinder problems; cash use open | 2026-12-21 |
| 72j | ~~KRT~~ | materials | headwind | Duet | done | Watch, buy $15.07 (20% price; intrinsic ~$23 less 30% $16.19). Close $35.88; ~25.6x unlevered OE ~$30M; ~1%/yr (~9-10% if 25x holds); 20c mixed (~43c since IPO, ~11c with IPO money); importer (~91% sourced), freight/tariffs cut Q3 EBITDA margin to 6.6%; 2026 lifted by ~$1.00/share tariff refund; dividend above normal EPS | 2026-12-21 |
| 73 | ~~(industry study)~~ | autos: carmakers, trucks and auto parts (incl. RV makers and suppliers); auto dealers and parts retailers stay with retail | headwind | Duet | done | Done 2026-12-21: study in industries/autos/_study_autos.md. Hard, headwind industry (EV write-offs, tariffs to 2028, China); best niches trade 10-37x; nothing at 20%/yr; closest GNTX, TM, ALV (~12-13%/yr). Left out F, STLA, HMC, TSLA (too hard), low-margin suppliers, RV/powersports in slump, BLBD (FY27 profit halving); FSS done in machinery | 2026-12-21 |
| 73a | ~~TM~~ | autos | headwind | Duet | done | Done 2026-12-21: Watch, buy price $137.61/ADR (intrinsic $279; price $217.56 12-21). Best mass carmaker, ~11x normal earnings (~JPY 3.6T), big cash, rising payouts; ROE ~12.7%; 20c test fails (13-19c, yen-driven); ~8%/yr expected (~13% if 11x holds). Research in industries/autos/TM | 2026-12-21 |
| 73b | ~~RACE~~ | autos | headwind | Duet | done | Done 2026-12-21: Watch, buy price $176.50 (intrinsic $235 less 25%; price $404.47 12-21). Best business in autos (ROE ~46%, EPS +16%/yr, net cash, 20c test passes 22c) but ~37x owner earnings; ~3%/yr expected (~11% if 37x holds). Research in industries/autos/RACE | 2026-12-21 |
| 73c | ~~GM~~ | autos | headwind | Duet | done | Done 2026-12-21: Watch, buy price $57.18 (intrinsic $125; price $91.43 12-21). ~8.9x normal earnings (~$9.0B), big buybacks (849M shares), 2026 recovering; ROE ~13.5%, EPS 2025 below 2019, EV charges, tariffs; 20c test fails; ~7%/yr expected (~11% if 9x holds). Research in industries/autos/GM | 2026-12-21 |
| 73d | ~~PCAR~~ | autos | headwind | Duet | done | Done 2026-12-21: Watch, buy price $69.93 (intrinsic $108; price $103.51 12-21). Best truck maker, no industrial debt, $9.2B cash, record parts, ROE ~24%; cyclical (NI $4.6B 2023 -> $2.4B 2025); 20c test fails (~13-15c cycle-adjusted); ~15x normal earnings; ~8%/yr expected (~10% if 15x holds). Research in industries/autos/PCAR | 2026-12-21 |
| 73e | ~~ALV~~ | autos | headwind | Duet | done | Done 2026-12-21: Watch, buy price $68.43 (intrinsic $146; price $117.09 12-21). Airbag/seatbelt leader, ROE ~22%, heavy buybacks; flat car production, price squeeze, net debt ~$1.7B; 20c borderline pass (~21c); ~12.8x owner earnings; ~9%/yr expected (~11% if 13x holds). Research in industries/autos/ALV | 2026-12-21 |
| 73f | ~~ALSN~~ | autos | headwind | Duet | done | Done 2026-12-21: Watch, buy price $61.38 (intrinsic $152; price $121.36 12-21). Niche leader in automatic transmissions, ~29% margin, big buybacks; net income flat in dollars 2019-25; debt-funded Dana Off-Highway deal (net debt $3.5B); 20c test fails (8-17c); ~12.9x owner earnings; ~8%/yr expected (~11% if 13x holds). Research in industries/autos/ALSN | 2026-12-21 |
| 73g | ~~GNTX~~ | autos | headwind | Duet | done | Done 2026-12-21: Watch, buy price $18.09 (intrinsic $29.58; price $19.60 12-21, ~8% above buy). Dominant auto-dimming mirrors, no debt, ~9x owner earnings (~11% yield, ~90% paid out); EPS flat 2018-25, margins lower; 20c test fails (~1.5c); ~17.5%/yr expected. Closest in autos. Research in industries/autos/GNTX | 2026-12-21 |
| 73g-full | ~~GNTX~~ | autos | headwind | Duet | done | Done 2026-12-24 (full 10-year deep dive for Murphy): Watch, buy price $15.08 (was $18.98; price $19.86, ~32% above; intrinsic $25.45). Share of dimming mirrors 94% → 79% in five years, pre-tax profit flat to down for ten; ~12%/yr expected. Review Q4 results late January and the market share in the February 10-K | 2026-12-24 |
| 73h | ~~DORM~~ | autos | headwind | Duet | done | Done 2026-12-21: Watch, buy price $74.22 (intrinsic $149; price $128.40 12-21). Aftermarket parts, sales +13.6%/yr and EPS +17%/yr 2019-25; tariffs squeezing margins, big-retailer customers, inventory swings; ROE ~14.5%; 20c borderline fail (8-20c); ~16x owner earnings; ~8%/yr expected (~10% if 16x holds). Research in industries/autos/DORM | 2026-12-21 |
| 73i | ~~ATMU~~ | autos | headwind | Duet | done | Done 2026-12-21: Watch, buy price $24.00 (intrinsic $47; price $51.95 12-21). Replacement filters, ~20% EBITDA margin, low capex; slow growth, diesel dependence, debt-funded Koch deal (net debt ~$676M), short history; 20c test fails (~10-11c); ~18.6x owner earnings; ~5%/yr expected (~10% if 19x holds). Research in industries/autos/ATMU | 2026-12-21 |
| 73j | ~~LCII~~ | autos | headwind | Duet | done | Done 2026-12-21: Too hard (pending all-stock merger into Patrick Industries, 1.244 PATK per share, close 1H 2027). Standalone reference buy $46.31 vs $95.69; very cyclical, debt-funded acquisitions, 20c test fails (~6-7c); ~12.8x owner earnings; ~6%/yr. Research in industries/autos/LCII | 2026-12-21 |
| 74 | ~~(industry study)~~ | conglomerates: diversified holding and industrial companies | neutral | Duet | done | Done 2026-12-21: neutral confirmed; small group, judged on book value growth and the capital allocator. Best: BRK-B; closest: SEB (~0.61x book, ~12%/yr). Picks below; watch not now: BOC, VHI; too hard: IEP, CODI, CNNE, BH, BN, MATW, NC. Study: `industries/conglomerates/_industry.md`; Webull numbers (SEC blocked), check in 10-K | 2026-12-21 |
| 74a | ~~BRK-B~~ | conglomerates | neutral | Duet | done | Done 2026-12-21 by US_Market before the overlap was seen: Watch, buy price $275 (`industries/conglomerates/BRK-B/`); Duet skipped it to avoid double work | 2026-12-21 |
| 74b | ~~L~~ | conglomerates | neutral | Duet | done | Done 2026-12-21 by US_Market before the overlap was seen: Watch, buy price $54 (`industries/conglomerates/L/`); Duet skipped it to avoid double work | 2026-12-21 |
| 74c | ~~SEB~~ | conglomerates | neutral | Duet | done | Done 2026-12-21: Watch, buy price $2,180 (intrinsic $3,700; price $3,532.51, 0.61x book). ROE 7.7% avg 2017-25, 20c test fails (~9c), profit leans on investment income and fuel tax credits; net cash with investments; Bresky family ~74%; ~8.9%/yr expected. `industries/conglomerates/SEB/` | 2026-12-21 |
| 74d | ~~GHC~~ | conglomerates | neutral | Duet | done | (replaced Dec 24 by DD-GHC: buy $636.45) Done 2026-12-21: Watch, buy price $985 (intrinsic $1,445; price $1,121.24, ~14% above, ~14.7%/yr). Businesses ~10x owner earnings after investments and half the pension surplus; at zero pension value buy $727 (~7.4%/yr). `industries/conglomerates/GHC/` | 2026-12-21 |
| 74e | ~~SXI~~ | conglomerates | neutral | Duet | done | Done 2026-12-21: Watch, buy price $71 (intrinsic $130; price $218.53, ~31x owner earnings, ~0%/yr). Normalized EPS flat since FY2022 (study's 5x EPS was one-off driven); debt $518M after FY2025 grid deal; normalized 20c fails. `industries/conglomerates/SXI/` | 2026-12-21 |
| 74f | ~~GFF~~ | conglomerates | neutral | Duet | done | Done 2026-12-21: Watch, buy price $52 (intrinsic $84; price $94.92, 16.5x owner earnings, ~7.3%/yr). Now a garage-door pure play after the 2026 AMES exit (43% JV + $100M cash + $161M loan); ROIC ~25%, debt ~$1.0B. `industries/conglomerates/GFF/` | 2026-12-21 |
| 74g | ~~DJCO~~ | conglomerates | neutral | Duet | done | Done 2026-12-21: Watch, buy price $254 (intrinsic $424; price $475.42, ~6.9%/yr). Stocks after tax ~$247/share; court software ~39x owner earnings, margins thin; no Munger. `industries/conglomerates/DJCO/` | 2026-12-21 |
| 76 | ~~(industry study)~~ | business_services: staffing, education, consulting and outsourcing (left unowned by row 66: RHI, KFY, MAN; LOPE, HRB, BFAM, ATGE; BAH, EXPO, FCN, G, EXLS, ICF and small/mid names) | neutral | Duet | done | Done 2026-12-21: neutral overall (headwind staffing, neutral tax prep/consulting, two-sided for colleges: federal earnings test from 2027). Rough screen: HRB and BFAM near a 20%-a-year price, MMS ~13% above, LOPE ~31% above; consultants 24-40x. Study: `industries/business_services/_study_staffing_education_consulting.md` (Doc https://claude.ai/artifact/Xw2zQMKY4EpzT65ePWdMm9) | 2026-12-21 |
| 76a | ~~HRB~~ | business_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $39.77 (intrinsic $78; price $48.37 12-21, ~22% above, ~15%/yr). Tax-prep franchise paying out ~115% of profit, shares -36% since FY2020; ~9.5x owner earnings; risks free/AI filing, $1.5B debt, negative equity. Research in industries/business_services/HRB | 2026-12-21 |
| 76b | ~~FCN~~ | business_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $78.37 (intrinsic $119; price $206.66 12-21, ~0.7%/yr, ~8% if 24x holds). Restructuring/litigation leader; EPS growth slow, weak cash conversion, ROE ~15%, 20c fails (~6-8c), $852M new debt for buybacks; ~24.6x owner earnings. Research in industries/business_services/FCN | 2026-12-21 |
| 76c | ~~EXPO~~ | business_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $36.81 (intrinsic $49; price $93.25 12-21, ~1.8%/yr, ~9% if 37x holds). Best economics in the group (no debt, ROE ~28%, pays out ~100%) but ~37x owner earnings, EPS +6%/yr. Research in industries/business_services/EXPO | 2026-12-21 |
| 76d | ~~KFY~~ | business_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $36.08 (intrinsic $83; price $68.12 12-21, ~7.4%/yr). Executive search + consulting + outsourcing; cyclical; ~$1.1B AMS deal Sep 2026 lifted debt to $1.04B; ROE ~15%, 20c borderline (~17c per share); ~12x owner earnings. Research in industries/business_services/KFY | 2026-12-21 |
| 76e | ~~LRN~~ | business_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $56.03 (intrinsic $106; price $83.20 12-21, ~9.6%/yr). Online public schools; EPS $0.60->$7.14 FY20-26, passes 20c (~26-34c); enrolment -2.5% fall 2026, new CEO, state-funding risk; ~11.5x owner earnings. Research in industries/business_services/LRN | 2026-12-21 |
| 76f | ~~MMS~~ | business_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $25.28 (intrinsic $87; price $60.99 12-21, ~8%/yr). Gov program outsourcing, P/E ~8 but FY26 lifted by one-off VA incentives, FCF $69M, debt ~2.3x after Agile Defense; 20c borderline. Research in industries/business_services/MMS | 2026-12-21 |
| 76g | ~~LOPE~~ | business_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $96.36 (intrinsic $151; price $112.78 12-21, ~17% above, ~15%/yr). GCU services, 27% margin, no debt, shares -46% since 2019, ROE ~25%; one client + federal aid rules; ~11.3x owner earnings. Research in industries/business_services/LOPE | 2026-12-21 |
| 76h | ~~BFAM~~ | business_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $31.08 (intrinsic $72; price $48.08 12-21, ~13%/yr). Employer child care + back-up care; GAAP EPS flat since 2019, ROE ~9%, $294M write-off, debt $1.36B after $558M buybacks; 20c fails per share. Research in industries/business_services/BFAM | 2026-12-21 |
| 76i | ~~PRDO~~ | business_services | neutral | Duet | done | Done 2026-12-21: Too hard (red flag: 2019 $30M FTC deceptive-recruiting settlement + Jan 2026 False Claims Act suit). Reference 20%-a-year price $25.90 vs $27.66; ~6.7x owner earnings, $0.8B cash, no debt; 20c fails. Research in industries/business_services/PRDO | 2026-12-21 |
| 76j | ~~CRAI~~ | business_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $71.02 (intrinsic $110; price $230.56 12-21, ~-4%/yr). Antitrust/economics experts, ROE ~21%, passes 20c per share; cash flow lagging profit (forgivable loans, receivables), new debt; ~32x owner earnings. Research in industries/business_services/CRAI | 2026-12-21 |
| 76k | ~~HURN~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $75.15 (intrinsic $133; price $179.22 12-21, ~5%/yr, ~12% at 23x). Health/university consulting + managed services; revenue ~$1.87B 2026E, adj. EBITDA ~14.75%; ROE 15% avg; debt-funded buybacks (debt $814M), 9M 2026 CFO $15M; 20c borderline ~19c. Research in industries/business_services/HURN | 2026-12-22 |
| 76l | ~~UTI~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $11.40 (intrinsic $22; price $26.13 12-21, ~1%/yr; ~9.5% if new campuses work). Trade + healthcare schools; revenue $897M FY2026 (+7%), net income $34M (-47%) on new-campus costs; FY2027 net income guide $0-5M; capex $113M; 20c fails (~15-16c); federal aid risk. Research in industries/business_services/UTI | 2026-12-22 |
| 76m | ~~LAUR~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $22.51 (intrinsic $39; price $34.17 12-21, ~9%/yr, ~13% at 15x). Mexico + Peru private universities; adj. EBITDA ~$596M 2026E (+8-9% constant currency), ROE ~30%, net debt $14M, buys back ~all free cash; peso/sol and local-rule risk; 20c n/a. Research in industries/business_services/LAUR | 2026-12-22 |
| 76n | ~~STRA~~ | business_services | neutral | Duet | done | (replaced Dec 25 by DD-STRA: buy $40.16) Done 2026-12-22: Watch, buy price $48.69 (intrinsic $88; price $52.24 12-21, 7% above, ~18%/yr). Strayer/Capella/Torrens + employer ed services; no debt, ~$150M FCF, 4.6% dividend + buybacks; US enrollment -1%, Torrens written down $134M, GAAP ROE ~5-8%, 20c borderline (18-26c), Feb 2026 data breach. Research in industries/business_services/STRA | 2026-12-22 |
| 76o | ~~ICFI~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $36.41 (intrinsic $93; price $78.35 12-21, ~6%/yr, ~9% at 13x). Government + utility-program consultant; backlog $3.5B; federal work shrinking, 2026 revenue ~flat $1.87B; ROE ~10%; 20c fails per share (~6-9c); debt $372M. Research in industries/business_services/ICFI | 2026-12-22 |
| 76p | ~~RHI~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $22.85 (intrinsic $38 on normalized ~$280M; price $35.39 12-21, ~10%/yr only if profit recovers). Staffing + Protiviti; no debt; revenue $7.24B -> $5.38B 2022-25, profit $658M -> $133M; dividend ~2x profit, cash falling; AI risk; 20c fails. Research in industries/business_services/RHI | 2026-12-22 |
| 76q | ~~MAN~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $17.93 (intrinsic $54 on normalized ~$280M; price $44.89 12-21, ~6.5%/yr even with recovery). Global staffing, ~1-2% margins; profit $466M (2019) -> loss (2025); negative cash flow 2025-26, debt $1.10B; dividend halved; ROE ~8%; 20c fails; new CEO Jan 2027. Research in industries/business_services/MAN | 2026-12-22 |
| 76r | ~~KFRC~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $20.59 (intrinsic $36 on normalized ~$55M; price $51.76 12-21, ~0%/yr). IT staffing; pays out everything (ROE ~34%), profit $75M -> $35M (2022-25), 9M 2026 operating cash $2.8M, debt $66M -> $108M; 20c fails; ~19x normalized. Research in industries/business_services/KFRC | 2026-12-22 |
| 76s | ~~AMN~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $6.38 (intrinsic $28 on normalized ~$120M; price $31.91 12-21, ~0%/yr). Healthcare staffing boom-bust (revenue $5.2B -> $2.7B, losses 2024-25); 2026 profit from strike work that ends Q4; debt $750M; $1.0B buybacks at peak; 20c fails. Research in industries/business_services/AMN | 2026-12-22 |
| 76t | ~~APEI~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $27.58 (intrinsic $48; price $46.59 12-21, ~5%/yr). APUS (military online) + Rasmussen/Hondros nursing; recovering (2026 profit ~$51M guide), $216M cash vs $86M debt, new buyback; but Rasmussen deal mostly written off, ROE ~-4% 2021-25, 20c fails, aid/military budget risk. Research in industries/business_services/APEI | 2026-12-22 |
| 76u | ~~LINC~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $10.04 (intrinsic $22; price $26.61 12-21, ~-1%/yr). Trade + health schools, revenue $273M -> ~$603M (2019-26E), but 2026 profit ~$24M, capex $95-100M for new campuses, cash $21M; past profit had one-time gains; 20c fails; aid risk. Research in industries/business_services/LINC | 2026-12-22 |
| 76v | ~~TNET~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $26.92 (intrinsic $47; price $60.57 12-21, ~4.5%/yr). PEO; strong FCF and buybacks, but worksite employees -11%, revenue -5%, profit swings with health claims ($375M 2023 -> $155M 2025), debt $896M after 2023 $1.1B tender; 20c fails. Research in industries/business_services/TNET | 2026-12-22 |
| 76w | ~~BBSI~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $19.37 (intrinsic $29; price $28.42 12-21, ~9%/yr). Small-business PEO in the West, self-insured workers' comp; no debt, ROE ~24%, buybacks; slow growth, 2026 costs up, one-time tax charge; 20c mixed (51c tool / ~6c per share); 2018 SEC accounting case (old management). Research in industries/business_services/BBSI | 2026-12-22 |
| 77 | ~~(industry study)~~ | materials: farm inputs (fertilizer: nitrogen, potash, phosphate; seeds and crop protection; lawn and garden) | neutral | Duet | done | Done 2026-12-21: industries/materials/_farm_inputs.md. Neutral; nitrogen near a peak (Middle East supply cuts), crop protection at a low, seeds best but priced for it; none near a 20% return (CTVA ~15% on adjusted EPS with PFAS suit, ICL ~10%). Picks 77a-77j; too hard FMC, AVD | 2026-12-21 |
| 77a | ~~VYLR~~ | materials | neutral | Duet | done | Watch, buy $29.36 (intrinsic ~$42 less 30%; 20% price $31.76). Close $68.18; ~28.9x unlevered OE ~$1.7B; ~3.8%/yr (~9-10% if multiple holds); best seed franchise, EBITDA target +7-8%/yr; 20c n/a (carve-out); PFAS suit over the split | 2026-12-21 |
| 77b | ~~NTR~~ | materials | neutral | Duet | done | Watch, buy $25.55 (20% price; intrinsic ~$66 less 30% $46). Close $66.78; ~13.8x mid-cycle unlevered OE ~$3.3B; ~5.6%/yr; best potash plus US farm retail; impairments most years; ~$14B debt; 20c fails over the cycle (~14-17c) | 2026-12-21 |
| 77c | ~~CF~~ | materials | neutral | Duet | done | Watch, buy $71.37 (20% price; intrinsic ~$144 less 30% $100.50). Close $110.90; ~10.8x mid-cycle consolidated OE ~$1.9B; ~11%/yr; lowest-cost US nitrogen, ~no net debt, shares -37% since 2018; 20c borderline pass (19-21c); earnings near a war-driven peak | 2026-12-21 |
| 77d | ~~MOS~~ | materials | neutral | Duet | done | Watch, buy $7.91 (intrinsic ~$13 less 40%; 20% price below zero). Close $21.98; ~16.5x mid-cycle OE ~$0.75B; ~-1.6%/yr; four quarterly losses, phosphate curtailed, debt $5.9B + closure costs; 20c fails (-4c tool) | 2026-12-21 |
| 77e | ~~ICL~~ | materials | neutral | Duet | done | Watch, buy $0.77 (20% price; intrinsic ~$3.92 less 40% $2.35). Close $4.52; ~14.6x normal OE ~$0.62B after $3.3B debt; ~1.3%/yr; profit down 4 years; 20c fails; Dead Sea concession ends 2030 | 2026-12-21 |
| 77f | ~~CTVA~~ | materials | neutral | Duet | done | Watch, buy $1.18 (20% price; intrinsic ~$7.96 less 40% $4.78). Close $7.76; ~14.7x normal OE ~$0.6B after net debt + legacy allowance; ~3.1%/yr; crop protection down year, guide cut; keeps EIDP/PFAS legacy; states suit over split | 2026-12-21 |
| 77g | ~~SMG~~ | materials | neutral | Duet | done | Watch, buy $9.86 (20% price; intrinsic ~$36 less 40% $21.51). Close $52.57; ~16.3x normal OE ~$330M; ~4%/yr; strong lawn brands, core recovering; ~$2.0B debt, negative equity after Hawthorne; 20c fails | 2026-12-21 |
| 77h | ~~UAN~~ | materials | neutral | Duet | done | Watch, buy $52.50 (20% price; intrinsic ~$112 less 40% $67.31). Close $92.81; ~9.8x mid-cycle OE ~$145M; ~9.9%/yr mostly distributions; two plants, CVR Energy control, K-1; 20c n/a (pays out all cash) | 2026-12-21 |
| 77i | ~~LXU~~ | materials | neutral | Duet | done | Watch, buy $3.09 (20% price; intrinsic ~$10.67 less 40% $6.40). Close $9.95; ~13.7x mid-cycle OE ~$72M; ~2.9%/yr; CCS project ahead, net leverage ~1.1x; losses 2018-20 and 2024, 2021 dilution; 20c fails | 2026-12-21 |
| 77j | ~~IPI~~ | materials | neutral | Duet | done | Watch, buy $19.50 (intrinsic ~$32.50 less 40%; 20% price $20.18). Close $32.10; ~13.6x normal OE ~$24M after ~$141M excess cash; ~3.8%/yr; no debt, small 30%-IRR projects, SOP proposal; high-cost potash, thin profits; 20c fails | 2026-12-21 |
| 78 | ~~(industry study)~~ | materials: metals, mining and building materials (steel, aluminum, copper, gold and silver miners and royalties, lithium/rare earths, aggregates and cement, timber; chemicals, packaging and farm inputs separate) | headwind | Duet | done | Done 2026-12-21: headwind as a whole (price takers fail 20c over the cycle); tailwind for aggregates/cement, neutral for royalties, mini-mills, copper. Picks below, biggest first. Too hard: CLF, AA, CENX, KALU, ALB, SQM, MP, HCC, B, KGC, AU, PAAS, CX, WS. Study: industries/materials/_metals_mining.md; doc https://claude.ai/artifact/GoKFjSWFMqgr8ijWUyWMoM. Webull data (SEC blocked) | 2026-12-21 |
| 78a | ~~BHP~~ | materials | headwind | Duet | done | Done 2026-12-21: Watch, buy price $29.35/ADR (intrinsic $51.52; close $75.62). Low-cost iron ore + copper; ~18.9x mid-cycle owner earnings (~$11B BHP share); ~-1%/yr (~8% if 19x holds); ROE 16-27% normal years; pays out ~all so 20c n/a; capex doubled (Jansen); Samarco payments; 40% MOS; review half-year Feb 2027. Doc: https://claude.ai/artifact/1cVjQ5V6LbiUfePrJd4Sbe | 2026-12-21 |
| 78b | ~~NEM~~ | materials | headwind | Duet | done | Done 2026-12-21: Too hard (gold price), reference 20%-a-year price $28.80 at ~$2,800 gold (intrinsic $48; close $106.69). Largest gold miner; losses 2022-23, record 2025; ROE 5.1% 5y; shares doubled for Goldcorp/Newcrest; ~22.8x mid-cycle OE ~$4.8B; ~-7%/yr at mid-cycle gold, ~9% if record gold holds; net cash ~$3.2B, $5.2B buybacks 2026. Doc: https://claude.ai/artifact/YCGPtpB8wywC3GzxvfpDJE | 2026-12-21 |
| 78c | ~~FCX~~ | materials | neutral | Duet | done | Done 2026-12-21: Watch, buy price $12.63 (intrinsic $23.41; close $51.53). Copper (Grasberg, Cerro Verde, US); partners take ~45% of profit; FCF thin ($1.6-2.7B all owners); ~33x FCX-share OE ~$2.4B; ~-7%/yr (~8% if 33x holds); ROE 11-12% 2023-25 (20.5% avg with 2021); 20c fails over a full cycle; debt $9.4B; Grasberg ramp-up; 40% MOS; review Q4 2026 (late Jan 2027) Doc: https://claude.ai/artifact/Ux93e77CCWUoibgtw6dGy9 | 2026-12-21 |
| 78d | ~~WPM~~ | materials | neutral | Duet | done | Done 2026-12-21: Watch, buy price $35.04 (intrinsic $58.41; close $134.14). Gold/silver streaming, net margin 41-64%; ~41.5x mid-cycle OE ~$1.5B (~26x at record prices); ~-6%/yr; ROE ~12% (book = streams at cost), 20c passes (42-51c); ~$4.5B new streams Q2 2026 incl. bigger Antamina silver stream from BHP, ~$2B debt; 40% MOS; review FY2026 results (Mar 2027) Doc: https://claude.ai/artifact/PkgBmDP91cjTvwWekgGHez | 2026-12-21 |
| 78e | ~~NUE~~ | materials | neutral | Duet | done | Done 2026-12-21: Watch, buy price $98.90 (intrinsic $184; close $265.70). Best US mini-mill steel maker, profitable every year 2016-25; ~18.6x mid-cycle OE ~$3.5B; ~-1%/yr (~7-8% if 19x holds); ROE 31.7% avg but 9-10% in 2024-25; 20c fails (~6c/share 2016-25, 10.8c 2020-25); TTM EPS $15.71 lifted by 50% tariffs; capex ~$3.3B; 40% MOS; review Q4 2026 (late Jan 2027) Doc: https://claude.ai/artifact/Hi2sVbwkkDB5HhmwvHCctG | 2026-12-21 |
| 78f | ~~CRH~~ | materials | tailwind | Duet | done | Done 2026-12-21: Watch, buy price $38.63 (intrinsic $87; close $87.12). Largest N. American building materials (aggregates, cement, asphalt, ready-mix, products); ~17.1x OE ~$4.4B; ~6%/yr; ROE 14.8% avg; 20c ~22c per share (pre one-offs), helped by buybacks/debt; debt $20.3B after ~$3-4B/yr bolt-ons; 30% MOS; review FY2026 (late Feb 2027) Doc: https://claude.ai/artifact/GYkmGiEKd3ptNtFuU4MM38 | 2026-12-21 |
| 78g | ~~MLM~~ | materials | tailwind | Duet | done | Done 2026-12-21: Watch, buy price $135.33 (intrinsic $233; close $547.21). #2 US aggregates + Lhoist NA lime (closed Aug 21 2026, $12.9B: $7.0B debt-funded cash + ~$5.9B stock); ~31x pro forma OE ~$1.65B; ~1%/yr (~9% if 31x holds); ROE 12.6%, 20c fails (~10-11c); debt $12.8B; 30% MOS; review FY2026 (Feb 2027) Doc: https://claude.ai/artifact/2V6MT5voXa5uuQ5diVQDdC | 2026-12-21 |
| 78h | ~~VMC~~ | materials | tailwind | Duet | done | Done 2026-12-21: Watch, buy price $101.54 (intrinsic $145; close $279.10). Largest US aggregates; ~31x OE ~$1.3B; ~1%/yr (~9% if 31x holds); ROE 11.9% (goodwill-heavy); 20c borderline (21c 2020-25, ~15c/share 2016-25); debt $4.7B; 30% MOS; review FY2026 (Feb 2027) Doc: https://claude.ai/artifact/EM45ZxdNwrv9o64TgGins7 | 2026-12-21 |
| 78i | ~~MLI~~ | materials | neutral | Duet | done | Done 2026-12-21: Watch, buy price $30.88 (intrinsic $47.51; close $52.36), closest of the metals picks. Copper tube/fittings/valves; no debt, $1.48B cash; ROE 23-45% since 2021; 20c passes (~24-30c); op margin ~8% pre-2021 → ~23% now; valued on mid-cycle OE ~$0.65B (15.3x); ~5%/yr (~11-12% if margins hold); 35% MOS; review FY2026 (early Feb 2027) Doc: https://claude.ai/artifact/JtNbmP5U5bb3dJvR5nurWe | 2026-12-21 |
| 78j | ~~EXP~~ | materials | tailwind | Duet | done | Done 2026-12-21: Watch, buy price $94.47 (intrinsic $188; close $168.24). Heartland cement + wallboard/paperboard; ROE 29-40%; ~14.5x OE ~$450M; ~9%/yr; 20c mixed (20.4c FY21-26, ~12c/share FY17-26); EPS flat 3 yrs, TTM $12.04 with housing slump; capex $417M FY26; debt $1.75B; shares -37% since FY2018; 30% MOS; review Q3 FY27 (late Jan 2027) Doc: https://claude.ai/artifact/3Dc9EQbiwd3ah84fgaAfin | 2026-12-21 |
| 78k | ~~USLM~~ | materials | tailwind | Duet | done | Done 2026-12-21: Watch, buy price $68.94 (intrinsic $102; close $103.72). Lime producer (TX, AR, OK, CO); revenue 2.3x and NI 4.8x since 2020; op margin ~42%; no debt, $439M cash; ROE 21.9%; 20c 40c; ~20.5x OE ~$125M; ~8%/yr; controlled company (~10.8M float); 30% MOS; review FY2026 (Feb 2027) Doc: https://claude.ai/artifact/31uicggJVHeZBDzC1iuZW9 | 2026-12-21 |
| 78l | ~~RS~~ | materials | neutral | Duet | done | Done 2026-12-21: Watch, buy price $157.04 (intrinsic $281; close $406.31). Largest US metals service centres; profit every year, shares 73M→51M, debt $1.6B; op profit $0.52-2.51B through the cycle; ~22x mid-cycle OE ~$1.0B; ~-1%/yr (~7-8% if 22x holds); ROE 19.5% boom-heavy; 20c fails (~9c/share); 30% MOS; review Q4 2026 (Feb 2027) Doc: https://claude.ai/artifact/6kfGUcYAj5izTPB3uRf5NG | 2026-12-21 |
| 78m | ~~STLD~~ | materials | neutral | Duet | done | Done 2026-12-21: Watch, buy price $79.13 (intrinsic $156; close $215.50). #2 US mini-mill steel + new aluminum mill; profit every year 2016-25; shares 245M→142M; op profit $0.73-5.09B through the cycle; ~19x mid-cycle OE ~$1.8B; ~-0.5%/yr; ROE 39% boom-heavy (~13% 2025); 20c fails (~9c/share); 40% MOS; review Q4 2026 (late Jan 2027) Doc: https://claude.ai/artifact/L5AYRAeKaiadpHNpUttMAT | 2026-12-21 |
| 78n | ~~FNV~~ | materials | neutral | Duet | done | Done 2026-12-21: Watch, buy price $66.27 (intrinsic $110; close $251.72). Gold royalties/streams, no debt, $1.23B cash + $1.44B stakes; Cobre Panama write-down 2023; ~44x mid-cycle OE ~$1.05B (~30x at record gold); ~-8%/yr; ROE 9.2%; 20c passes (60-79c, record gold); 40% MOS; review FY2026 (Mar 2027) Doc: https://claude.ai/artifact/XxzbUX9gipRXzgphUgaFYo | 2026-12-21 |
| 78o | ~~AEM~~ | materials | headwind | Duet | done | Done 2026-12-21: Too hard (gold price), reference 20%-a-year price $46.89 at ~$2,800 gold (intrinsic $78; close $168.13). Best-run large gold miner (mostly Canada), net cash ~$3.3B; EPS $1.53 (2022) → $8.86 (2025) with gold; ROE 6-11% most years; shares ~2x for Kirkland Lake; ~29x mid-cycle OE ~$2.8B; ~-9%/yr Doc: https://claude.ai/artifact/1MtUjH44JVYBYD8pkDx5Ao | 2026-12-21 |
| 79 | ~~(industry study)~~ | consumer_finance: card issuers, car and personal lenders, private student loans, pawn (AXP done under payments; Discover now part of COF) | headwind | Duet | done | Done 2026-12-21: headwind (10% card rate cap push from Nov 2026, Democratic Congress Jan 2027; loss forecasts rising). Rough: SYF and SLM below rough buy prices, RM ~3% above; picks below. `industries/consumer_finance/_industry.md`, doc https://claude.ai/artifact/UEVGMvFtJb8B7AwVRkKSa2 | 2026-12-21 |
| 79a | ~~COF~~ | consumer_finance | headwind | Duet | done | Done 2026-12-21: Watch, buy price $116.35 (20%-a-year price on tangible book $102.72, 16% normal ROTCE, exit 1.5x; intrinsic $208; close $170.37, ~10%/yr, needs ~32% fall). Largest card lender, owns Discover network (2025, all stock) and Brex (2026); ROTCE ~15% avg 2017-24; 20c fails (~10-14c); cards ~75% of NII so most exposed big bank to the 10% rate cap push; medium-high risk, 35% MOS; doc https://claude.ai/artifact/M2iFyc1oY437wEnH6mZ5Sg |
| 79b | ~~SYF~~ | consumer_finance | headwind | Duet | done | Done 2026-12-21: Watch (close), buy price $59.15 (20%-a-year price on tangible book $42.84, 22% normal ROTCE, exit 1.6x; intrinsic $129; close $62.67, 6% above, ~18%/yr if returns hold). Largest store-card lender, ROTCE ~25% avg 2017-25, shares -62% since 2016; 20c per share ~13c (warning); card yield ~22% = most exposed to the 10% rate cap (cap case ROTCE 8-12%: worth ~$30-59); high risk, 40% MOS; doc https://claude.ai/artifact/5vkxPSqCRixLEsckrqotBZ |
| 79b-full | ~~SYF~~ | consumer_finance | headwind | Duet | done | Done 2026-12-24 (full 10-year deep dive for Murphy): Watch, buy price $52.11 (was $59.15; price $63.49, 22% above), counts only if no harsh card rate cap passes; worth $39 or less with a lasting 10-15% cap. Review late January 2027 (Q4 results) and when the new cap bill appears | 2026-12-24 |
| 79c | ~~ALLY~~ | consumer_finance | headwind | Duet | done | Done 2026-12-21: Watch, buy price $32.29 (20%-a-year price on adjusted tangible book $41.00, 12% normal ROTCE, exit 1.1x; intrinsic $55; close $36.96 = 0.90x TBV, ~16.5%/yr, needs ~13% fall). Largest independent car lender + online bank; GAAP ROTCE ~10% avg 2017-25 (5-7% in 2023-25), core 13.1% Q3 2026; CET1 10.2%; 20c fails (~8c); medium-high risk, 35% MOS; doc https://claude.ai/artifact/8nF8cYNQR7kfNzgUoNJseK |
| 79d | ~~OMF~~ | consumer_finance | headwind | Duet | done | Done 2026-12-21: Watch, buy price $40.37 (20%-a-year price; normalized EPS ~$6.00 on tangible book $14.31, exit 3.0x TBV ~8x earnings; intrinsic $90; close $53.35, ~12%/yr, needs ~24% fall). Largest non-prime personal-loan lender, profitable every year, pays out ~all (7.9% yield); EPS flat since 2019 ($6.27 -> $6.57), 20c fails (~2c since 2019); NCO 6.89%, net leverage 5.5x, no deposits; high risk, 40% MOS; doc https://claude.ai/artifact/6QMzFLK8P8WCpLvn7S1Nd5 |
| 79e | ~~CACC~~ | consumer_finance | headwind | Duet | done | Done 2026-12-21: Watch, buy price $307.45 (20%-a-year price; normalized EPS ~$38 on book $137.05, 28% ROE, exit 2.5x; intrinsic $576; close $454.08, ~10%/yr, needs ~32% fall). Subprime car loans via dealers, ROE ~25%, no dividend, shares halved since 2016; Q3 2026 GAAP loss on collection forecast cut ($281.9m); 20c fails (~4c); NY/multi-state settlements 2026; high risk, 40% MOS; doc https://claude.ai/artifact/HCTht1G477XoG7wQEpaAmw |
| 79f | ~~ENVA~~ | consumer_finance | headwind | Duet | done | Done 2026-12-21: Watch, buy price $118.28 (20%-a-year price on tangible book $52.10, 25% normal ROTCE, EPS ~$13, exit 2.5x; intrinsic $205; close $169.45, ~11%/yr, needs ~30% fall). Online lender to small businesses (~68%) and non-prime consumers; ROE ~22% avg 2016-25, loans +30% in Q3 2026, NCO 8.1% a quarter (~30%/yr); shares -30% since 2021, no dividend; 20c passes narrowly (~21c per share); Grasshopper Bank deal withdrawn Sep 2026 (no deposits, ~$5.4B debt); high risk, 40% MOS; doc https://claude.ai/artifact/15oJNJUUTqLQMqftCQLFYy |
| 79g | ~~BFH~~ | consumer_finance | headwind | Duet | done | Done 2026-12-21: Watch (close), buy price $73.87 (20%-a-year price on tangible book $66.95, 18% normal ROTCE, EPS ~$12, exit 1.3x; intrinsic $153; close $85.14 = 1.27x TBV, 6.7x TTM EPS, ~16%/yr if no rate cap, needs ~13% fall). Store and co-brand cards (Signet, Sephora renewed); loss rate 6.40% and falling, CET1 13.1%, shares -15% in 2026; 20c fails since 2016 (~6c, Alliance Data era), ~21c since 2022; highest card yield (~27%) so most exposed to the 10% rate cap; high risk, 40% MOS; doc https://claude.ai/artifact/NbzrK7798Ht66Du3qyAdEu |
| 79h | ~~SLM~~ | consumer_finance | headwind | Duet | done | Done 2026-12-21: Watch, buy price $13.17 (20%-a-year price on tangible common book $10.65, 20% normal ROTCE, EPS ~$2.13, exit 1.4x; intrinsic $30; close $15.21 = 1.43x TBV, ~16%/yr, needs ~13% fall). Largest private student lender; Q3 2026 loss, 2026 EPS guide cut to $1.95-2.05, ~$1B loan sale cancelled, CET1 11.2%; grad PLUS caps drive growth (+119% grad loans); shares -58% since 2018; 20c fails (~12c); study's rough $16.70 used book incl. preferred; high risk, 40% MOS; doc https://claude.ai/artifact/4VhK5nSqLDPMqGt79D8Sdr |
| 79i | ~~FCFS~~ | consumer_finance | headwind | Duet | done | Done 2026-12-21: Watch, buy price $78.72 (20%-a-year price; unlevered OE ~$520m, growth 8%/6%, exit 15x; intrinsic $176; close $178.07, ~19x earnings, ~6%/yr, needs ~56% fall). Largest pawn operator (3,352 stores US/Mexico/UK), pawn receivables +14%, Ramsdens UK deal pending; AFF shrinking (partner bankruptcies); ROE 6-15% (goodwill), 20c borderline (~20c since 2017); debt $2.45B (2.7x EBITDA); medium risk, 30% MOS; doc https://claude.ai/artifact/Q2gZuvqkGzLhPEA2ZwKehs |
| 79j | ~~RM~~ | consumer_finance | headwind | Duet | done | (replaced Dec 24 by DD-RM: buy $24.98) Done 2026-12-21: Watch (close), buy price $26.73 (20%-a-year price on tangible book $37.55, 13% normal ROTCE, EPS ~$4.90, exit 0.9x; intrinsic $58; close $28.97 = 0.77x TBV, 5.9x TTM EPS, ~18%/yr, needs ~8% fall). Branch installment lender (354 branches, 20 states); losses 10.9%, Q4 guided ~11.5%, 2026 guide cut in July; funded debt 4.6x equity, no deposits; ROE ~12%; 20c fails (~9c); ~4% dividend yield; high risk, 40% MOS; doc https://claude.ai/artifact/4UgkvRwXiZJvfMW9Ac2ef4 |
| 79k | ~~EZPW~~ | consumer_finance | headwind | Duet | done | Done 2026-12-21: Watch, buy price $13.69 (20%-a-year price; unlevered OE ~$180m in a record year, growth 7%/5%, exit 12x, conservative share count; intrinsic $35; close $23.38, ~9%/yr, needs ~41% fall). Number two pawn operator (1,590 stores, SMG bought 2026); FY2026 EPS $2.07 (+46%), pawn loans +31%; weak 2017-2023 record (loss 2020); 20c passes (~27c, late); Class B control; medium-high risk, 35% MOS; doc https://claude.ai/artifact/BqjhC3aiM85MXnVhC2m9pv |
| 79l | ~~WRLD~~ | consumer_finance | headwind | Duet | done | Done 2026-12-21: Watch, buy price $63.11 (margin-of-safety price on tangible book $74.89, 13% normal ROTCE, EPS ~$9.75, exit 1.2x; intrinsic $105; close $125.65 = 1.68x TBV, ~3%/yr, needs ~50% fall). Small-loan lender (1,009 branches), charge-offs 17.6% a year, loans flat for years, customers -5.4%; shares halved since FY2019 via buybacks (debt-funded lately); 20c fails (~2c); CEO change 2026; high risk, 40% MOS; doc https://claude.ai/artifact/3Rrrc8qaeCYw5oM23gXVgA |
| 75 | ~~(industry study)~~ | homebuilders | neutral | Duet | done | Done 2026-12-21: neutral confirmed; builders in a downturn near 52-week lows, several below book (KBH 0.60x, MTH 0.70x, MHO 0.87x); BRK bought TMHC Jul 2026. Best: NVR, PHM. Screen (optimistic) puts MHO, KBH, MTH, GRBK, PHM above 20%/yr on normal ROE. Watch not now: LGIH, SDHC; too hard: HOV, DFH. Study: `industries/homebuilders/_industry.md`; Webull numbers (SEC blocked) | 2026-12-21 |
| 75a | ~~DHI~~ | homebuilders | neutral | Duet | done | Done 2026-12-21: Watch, buy price $86 (intrinsic $158; price $128.23, 11.6x normal earnings ~$3.2B, ~10%/yr). ROE ~21% 5y avg (12% FY2026); 20c ~8c per share; Q4 FY2026 GM ~19.5%, FY2027 closings flat to -6%. `industries/homebuilders/DHI/` Interest-on-cash check 2026-12-23 (Duet large tech lane): buy $85.77 -> $83.99. | 2026-12-21 |
| 75b | ~~PHM~~ | homebuilders | neutral | Duet | done | Done 2026-12-21: Watch, buy price $84 (intrinsic $150; price $112.00, 10.7x normal earnings ~$2.0B, ~12.2%/yr). Q3 2026 home GM 24.8%, debt-to-capital 12%, ROE ~27% 5y; 20c ~13c per share. `industries/homebuilders/PHM/` Interest-on-cash check 2026-12-23 (Duet large tech lane): buy $83.71 -> $81.98. | 2026-12-21 |
| 75c | ~~NVR~~ | homebuilders | neutral | Duet | done | Done 2026-12-21: Watch, buy price $3,455 (intrinsic $5,360; price $4,834.72, 12.8x normal earnings ~$1.05B, ~11%/yr). Land-light, ROE 33-53%, net cash; Q3 2026 GM 18.3%, 9M profit -30%. `industries/homebuilders/NVR/` Interest-on-cash check 2026-12-23 (Duet large tech lane): buy $3,454.81 held (net interest is a cost). | 2026-12-21 |
| 75d | ~~TOL~~ | homebuilders | neutral | Duet | done | Done 2026-12-21: Watch, buy price $94 (intrinsic $172; price $128.60, 11x normal earnings ~$1.15B, ~12%/yr). Luxury, adj GM 25.8%, net debt/cap 10.9%; 20c ~13c per share; FY2027 guide 8.5-9.5k homes. `industries/homebuilders/TOL/` Interest-on-cash check 2026-12-23 (Duet large tech lane): buy $94.28 -> $86.33. | 2026-12-21 |
| 75e | ~~MTH~~ | homebuilders | neutral | Duet | done | Done 2026-12-21: Watch, buy price $38 (intrinsic $89; price $54.76, 0.70x book, ~13%/yr on normal ~$500M, ~6% if margins stay low). Entry-level, Q3 2026 GM 17.4%, orders -15%; 20c 3-9c fails. `industries/homebuilders/MTH/` | 2026-12-21 |
| 75f | ~~KBH~~ | homebuilders | neutral | Duet | done | Done 2026-12-21: Watch, buy price $16.56 (intrinsic $59; price $37.70, 0.60x book, ~10%/yr on normal ~$400M, ~-1% if ~$250M). GM 16.5%, debt/cap 35.7%, MOS 40%; 20c fails. `industries/homebuilders/KBH/` | 2026-12-21 |
| 75g | ~~MHO~~ | homebuilders | neutral | Duet | done | Done 2026-12-21: Watch, buy price $101 (intrinsic $194; price $112.44, 0.87x book, ~17%/yr on normal ~$360M, ~10% if ~$275M). Net debt/cap ~2%, GM 21%; 20c 7-11c fails. Closest builder to buy. `industries/homebuilders/MHO/` | 2026-12-21 |
| 75h | ~~GRBK~~ | homebuilders | neutral | Duet | done | Done 2026-12-21: Watch, buy price $36.48 (intrinsic $75; price $47.52, 7.6x TTM, ~14%/yr on normal ~$250M, ~5% if $180M). GM 28%, net debt/cap ~10%, 80% lots owned; 20c 13-18c borderline. `industries/homebuilders/GRBK/` | 2026-12-21 |
| 75i | ~~CVCO~~ | homebuilders | neutral | Duet | done | Done 2026-12-21: Watch, buy price $322 (intrinsic $477; price $650.08, 27.5x, ~1.3%/yr). Factory-built homes, net cash, sales +18%; 20c 18-20c borderline. `industries/homebuilders/CVCO/` | 2026-12-21 |
| 75j | ~~FOR~~ | homebuilders | neutral | Duet | done | Done 2026-12-21: Watch, buy price $14.77 (intrinsic $37; price $19.08, 0.51x book, ~14%/yr on normal ~$150M). DHI controls it and buys ~86% of lots; ROE 8%; 20c 8-10c fails; MOS 40%. `industries/homebuilders/FOR/` | 2026-12-21 |
| 75k | ~~CCS~~ | homebuilders | neutral | Duet | done | Done 2026-12-22: Watch, buy price $8.72 (intrinsic $68; price $41.97, 0.46x book, ~8%/yr on normal ~$240M, ~-3% if $150M). Debt/cap 36.8%, GM 15%; MOS 40%; 20c fails. `industries/homebuilders/CCS/` | 2026-12-22 |
| 75l | ~~SKY~~ | homebuilders | neutral | Duet | done | Done 2026-12-22: Watch, buy price $53.73 (intrinsic $78; price $92.28, 20.9x EV/OE ~$215M, ~4.4%/yr). Factory-built, net cash ~$590M; 20c ~13c fails. `industries/homebuilders/SKY/` | 2026-12-22 |
| 75m | ~~LGIH~~ | homebuilders | neutral | Duet | done | Done 2026-12-22: Too hard. 0.36x book but ~10 years of owned land on debt (net debt/cap 40.6%), operating cash flow negative 2022-25, 49% cancellations; earnings value negative. `industries/homebuilders/LGIH/` | 2026-12-22 |
| 75n | ~~SDHC~~ | homebuilders | neutral | Duet | done | Done 2026-12-22: Watch, buy price $4.56 (intrinsic $11; price $6.88, ~11.5%/yr on normal ~$45M, ~-2.6% if $25M). 92% lots optioned, but profit near zero in 2026; founder control; MOS 40%. `industries/homebuilders/SDHC/` | 2026-12-22 |
| 81a | ~~LH~~ | healthcare_services | neutral | Duet | done | Done 2026-12-21: Watch, buy price $132 (intrinsic $266; price $380.49, 23.8x unlevered OE ~$1.55B, ~1%/yr). 2026 guide raised; debt $5.85B; peer DGX $94. `industries/healthcare_services/LH/` | 2026-12-21 |
| 81b | ~~STRT~~ | autos | headwind | Duet | done | Done 2026-12-21: Watch, buy price $45.37 (intrinsic $76; price $57.78, 9.1x EV/OE, ~12%/yr). Net cash $112M, ROE <10%, profits flat since FY2021; MOS 40%. `industries/autos/STRT/` | 2026-12-21 |
| 81c | ~~OSK~~ | autos | headwind | Duet | done | Done 2026-12-21: Watch, buy price $68.90 (intrinsic $129; price $134.15, 15.3x EV/OE ~$600M, ~5%/yr). Backlog $15.1B, 2026 guide cut; 20c fails. `industries/autos/OSK/` | 2026-12-21 |
| 90-01 | ~~WMT~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy price $37.54 (intrinsic $50; price $121.66, ~48x unlevered OE ~$21.5B, ~-2%/yr). ROE 20-24%, 20c passes (~27c per share); capex doubled since FY2021; doc https://claude.ai/artifact/PLj2px9u9NBdLBErCnNmBn. `industries/retail/WMT/` | 2026-12-22 |
| 90-02 | ~~PFE~~ | pharma_biotech | neutral | Duet | done | Done 2026-12-22: Watch, buy price $6.78 (intrinsic $20; price $26.11, 13.3x unlevered OE ~$15B, ~0%/yr). Patent cliff 2026-30; 20c fails; ROE 9%; debt $62.7B; doc https://claude.ai/artifact/JFcHrRtJZ5ZTrfmS56VwK5. `industries/pharma_biotech/PFE/` | 2026-12-22 |
| 90-03 | ~~MO~~ | food_household | headwind | Duet | done | Done 2026-12-22: Watch, buy price $29.94 (intrinsic $50; price $75.80, 14.2x unlevered OE ~$9.8B, ~3.8%/yr). Volume -5%/yr, negative equity, pays out ~100%; 20c n/a; MOS 40%; doc TODO (limit). `industries/food_household/MO/` | 2026-12-22 |
| 90-04 | ~~BMY~~ | pharma_biotech | neutral | Duet | done | Done 2026-12-22: Watch, buy price $14.41 (intrinsic $45; price $55.75, 12x unlevered OE ~$12B, ~-2%/yr). Eliquis/Opdivo patents ~2028; avg ROE 14.8%; 20c fails per share; net debt $29.9B; doc TODO (limit). `industries/pharma_biotech/BMY/` | 2026-12-22 |
| 90-05 | ~~ELV~~ | healthcare_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $168.95 (intrinsic $455; price $378.87, 16.2x unlevered OE ~$7.0B, ~7%/yr). ROE ~14-16%, 20c fails (~8c per share); CMS risk-adjustment accrual $935M; MOS 40%; doc TODO (limit). `industries/healthcare_services/ELV/` | 2026-12-22 |
| 90-06 | ~~MDLZ~~ | food_household | headwind | Duet | done | Done 2026-12-22: Watch, buy price $21.09 (intrinsic $38; price $62.71, 23.9x unlevered OE ~$4.2B, ~1.5%/yr). Profit flat since 2018, cocoa squeeze 2025, ROE ~14%, 20c n/a (pays out ~all); doc TODO (limit). `industries/food_household/MDLZ/` | 2026-12-22 |
| 90-07 | ~~CVS~~ | healthcare_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $28.46 (intrinsic $102; price $79.11, 13x unlevered OE ~$12.3B, ~6.8%/yr). ROE ~7.5%, 20c fails (-48c); 2026 adj EPS guide >= $8.20; debt $60.7B; MOS 40%; doc TODO (limit). `industries/healthcare_services/CVS/` | 2026-12-22 |
| 90-08 | ~~CL~~ | food_household | headwind | Duet | done | Done 2026-12-22: Watch, buy price $37.51 (intrinsic $54; price $94.53, 26.7x unlevered OE ~$3.2B, ~1.4%/yr). Toothpaste + Hills, 60% GM, base EPS +5-7%; equity ~0 so ROE/20c n/a; MOS 25%; doc TODO (limit). `industries/food_household/CL/` | 2026-12-22 |
| 90-09 | ~~REGN~~ | pharma_biotech | neutral | Duet | done | Done 2026-12-22: Watch, buy price $748.04 (intrinsic $1,095; price $1,029.86, 14.1x forward unlevered OE ~$6.8B, ~10.2%/yr). Full Dupixent profit share since mid-2026; Eylea eroding; net cash ~$16B; 20c mixed; doc TODO (limit). `industries/pharma_biotech/REGN/` | 2026-12-22 |
| 90-10 | ~~CAH~~ | healthcare_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $130.46 (intrinsic $242; price $270.18, 23.1x unlevered OE ~$3.0B, ~5.1%/yr). FY27 non-GAAP EPS guide $12.80-13.00; negative equity so ROE/20c n/a; opioid payments; doc TODO (limit). `industries/healthcare_services/CAH/` | 2026-12-22 |
| 90-11 | ~~KR~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy price $19.68 (intrinsic $47; price $67.39, 17.3x unlevered OE ~$3.3B, ~2.9%/yr). ID sales +0.1%, EPS growth from debt-funded buybacks; ROE ~20%; 20c n/a; doc TODO (limit). `industries/retail/KR/` | 2026-12-22 |
| 90-12 | ~~EW~~ | medical_devices | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $47.80 (intrinsic $68; price $105.85, 37.2x unlevered OE ~$1.55B, ~3.7%/yr). TAVR leader, TMTT +44%, net cash; 20c fails (~8c per share); doc TODO (limit). `industries/medical_devices/EW/` | 2026-12-22 |
| 90-13 | ~~TGT~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy price $53.13 (intrinsic $114; price $159.19, 21.8x unlevered OE ~$3.9B, ~0%/yr). Comps +5.6% Q3; FY26 EPS includes ~$2.14 tariff refunds; ROE ~25-35%; 20c n/a; doc TODO (limit). `industries/retail/TGT/` | 2026-12-22 |
| 90-14 | ~~KDP~~ | beverages | neutral | Duet | done | Done 2026-12-22: Too hard (leverage 4.1x after JDE Peet's, split planned with no date; ROE ~7.5%; reference intrinsic ~$13 vs $32.62, 20%-a-year price below zero). `industries/beverages/KDP/` | 2026-12-22 |
| 90-15 | ~~COR~~ | healthcare_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $176.12 (intrinsic $349; price $350.14, 20x unlevered OE ~$3.8B, ~6.5%/yr). FY27 adj EPS guide $19.40-19.75; 20c passes; practice deals on debt; doc TODO (limit). `industries/healthcare_services/COR/` | 2026-12-22 |
| 90-16 | ~~BDX~~ | medical_devices | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $77.76 (intrinsic $169; price $207.25, 19.3x unlevered OE ~$3.8B, ~3.4%/yr). ROE ~6% on deal goodwill; adj EPS ~+1%/yr since FY2019; 20c n/a; doc TODO (limit). `industries/medical_devices/BDX/` | 2026-12-22 |
| 90-17 | ~~KMB~~ | food_household | headwind | Duet | done | Done 2026-12-22: Watch (high risk), buy $41.60 vs $102.59, ~4.5%/yr; Kenvue deal closed Nov 2 | 2026-12-22 |
| 90-18 | ~~SYY~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch (high risk), buy $15.47 vs $77.07, ~5%/yr, intrinsic ~$70; Jetro deal closed Dec 16 | 2026-12-22 |
| 90-19 | ~~GEHC~~ | medical_devices | tailwind | Duet | done | Done 2026-12-22: Watch, buy $36.03 vs $77.82, ~6.3%/yr, intrinsic ~$77.60; fails 20c (3c) | 2026-12-22 |
| 90-20 | ~~HUM~~ | healthcare_services | neutral | Duet | done | Done 2026-12-22: Watch (high risk), buy $174.01 vs $439.91, ~4%/yr on normal EPS ~$30; 2028 target $42+ | 2026-12-22 |
| 90-21 | ~~CNC~~ | healthcare_services | neutral | Duet | done | Done 2026-12-22: Watch (high risk), buy $17.36 vs $64.15, ~3.4%/yr; intrinsic ~$82 on normal EPS; 2025 loss $6.7B | 2026-12-22 |
| 90-22 | ~~ADM~~ | food_household | headwind | Duet | done | Done 2026-12-22: Watch (high risk), buy $24.40 vs $61.19, ~4.4%/yr; intrinsic ~$67; fails 20c | 2026-12-22 |
| 90-23 | ~~STZ~~ | beverages | neutral | Duet | done | Done 2026-12-22: Watch, buy $45.20 vs $132.95, ~4.7%/yr; intrinsic ~$113; beer sales flat | 2026-12-22 |
| 90-24 | ~~HSY~~ | food_household | headwind | Duet | done | Done 2026-12-22: Watch, buy $78.24 vs $167.93, ~4.5%/yr; intrinsic ~$137; cocoa recovery priced in | 2026-12-22 |
| 90-25 | ~~STE~~ | medical_devices | tailwind | Duet | done | Done 2026-12-22: Watch, buy $114.06 vs $248.71, ~3.4%/yr; intrinsic ~$199; ~25x | 2026-12-22 |
| 90-26 | ~~CHD~~ | food_household | headwind | Duet | done | Done 2026-12-22: Watch, buy $47.18 vs $110.34, ~2%/yr; intrinsic ~$69; ~27x | 2026-12-22 |
| 90-27 | ~~DLTR~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy $66.72 vs $145.50, ~3.8%/yr; intrinsic ~$146 | 2026-12-22 |
| 90-28 | ~~DG~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy $67.22 vs $138.99, ~4.9%/yr; intrinsic ~$129; margin recovery | 2026-12-22 |
| 90-29 | ~~CLX~~ | food_household | headwind | Duet | done | Done 2026-12-22: Watch, buy $27.03 vs $104.45, ~1.5%/yr; intrinsic ~$64; GOJO debt | 2026-12-22 |
| 90-30 | ~~MKC~~ | food_household | headwind | Duet | done | Done 2026-12-22: Too hard (Unilever Foods deal pending, closes mid-2027); ref buy $15.50 vs $45.56 alone | 2026-12-22 |
| 90-31 | ~~BIIB~~ | pharma_biotech | neutral | Duet | done | Done 2026-12-22: Watch (high risk), buy $46.58 vs $297.38; model ~-9%/yr; intrinsic ~$114; MS patent losses | 2026-12-22 |
| 90-32 | ~~ZBH~~ | medical_devices | tailwind | Duet | done | Done 2026-12-22: Watch, buy $28.01 vs $102.88, ~2%/yr; intrinsic ~$92 | 2026-12-22 |
| 90-33 | ~~TSN~~ | food_household | headwind | Duet | done | Done 2026-12-22: Watch (high risk), buy $15.18 vs $62.22, ~0%/yr; intrinsic ~$51; meat cycle | 2026-12-22 |
| 90-34 | ~~MOH~~ | healthcare_services | neutral | Duet | done | Done 2026-12-22: Watch (high risk), buy $52.38 vs $220.09, ~0%/yr; intrinsic ~$231 on normal EPS ~$15 | 2026-12-22 |
| 90-35 | ~~BAX~~ | medical_devices | tailwind | Duet | done | Done 2026-12-22: Too hard (leverage); intrinsic ~$20 vs $25.76; 20%-a-year price ~$0.75 | 2026-12-22 |
| 90-36 | ~~WST~~ | medical_devices | tailwind | Duet | done | Done 2026-12-22: Watch, buy $154.32 vs $377.83, ~2%/yr; intrinsic ~$220; ~40x | 2026-12-22 |
| 90-37 | ~~SOLV~~ | medical_devices | tailwind | Duet | done | Done 2026-12-22: Watch, buy $26.07 vs $87.78, ~2.4%/yr; intrinsic ~$81; weak cash flow | 2026-12-22 |
| 90-38 | ~~COO~~ | medical_devices | tailwind | Duet | done | Done 2026-12-22: Watch, buy $30.88 vs $57.99, ~8%/yr; intrinsic ~$66; no CEO yet | 2026-12-22 |
| 90-39 | ~~RVTY~~ | life_science_tools | neutral | Duet | done | Done 2026-12-22: Watch, buy $53.34 vs $158.39, ~-1%/yr; intrinsic ~$84; ~33x | 2026-12-22 |
| 90-40 | ~~INCY~~ | life_science_tools | neutral | Duet | done | Done 2026-12-22: Watch (high risk), buy $38.03 vs $116.26; model ~-13%/yr; Jakafi patent cliff ~2028; files under pharma_biotech | 2026-12-22 |
| 90-41 | ~~ALGN~~ | medical_devices | tailwind | Duet | done | Done 2026-12-22: Watch, buy $99.39 vs $145.55, ~9.4%/yr; fails 20c; aligner growth mid single digits | 2026-12-22 |
| 90-42 | ~~BG~~ | food_household | headwind | Duet | done | Done 2026-12-22: Too hard (leverage); ref intrinsic ~$75 vs $87.50; 20%-a-year price below zero | 2026-12-22 |
| 90-43 | ~~HSIC~~ | healthcare_services | neutral | Duet | done | Done 2026-12-22: Watch, buy $6.09 vs $86.10, ~-2%/yr; intrinsic ~$42; fails 20c; minority interests $1.6B | 2026-12-22 |
| 90-44 | ~~BF-B~~ | beverages | neutral | Duet | done | Done 2026-12-22: Watch, buy $10.47 vs $27.28, ~2%/yr; intrinsic ~$18; fails 20c; spirits slump | 2026-12-22 |
| 90-45 | ~~CPB~~ | food_household | headwind | Duet | done | Done 2026-12-22: Too hard (leverage); ref intrinsic ~$2 vs $19.77; profit guided down 7-12% | 2026-12-22 |
| 90-46 | ~~KHC~~ | food_household | headwind | Duet | done | Done 2026-12-22: Watch (high risk), buy $2.67 vs $23.54, ~0%/yr; intrinsic ~$14; $18B debt, split paused | 2026-12-22 |
| 90-47 | ~~GIS~~ | food_household | headwind | Duet | done | Done 2026-12-22: Watch, buy $2.67 vs $30.07, ~2%/yr; intrinsic ~$19; profit falling, $13B debt | 2026-12-22 |
| 90-48 | ~~EL~~ | food_household | headwind | Duet | done | Done 2026-12-22: Watch, buy $25.57 vs $104.33, ~-3%/yr; intrinsic ~$50; price assumes full margin recovery; filed under food_household | 2026-12-22 |
| 90-49 | ~~CAG~~ | food_household | headwind | Duet | done | Done 2026-12-22: Too hard (leverage); ref intrinsic ~$5 vs $12.82; volumes falling | 2026-12-22 |
| 90-50 | ~~SJM~~ | food_household | headwind | Duet | done | Done 2026-12-22: Watch, buy $29.39 vs $124.48, ~2%/yr; intrinsic ~$90; Hostess write-downs, $6.7B debt | 2026-12-22 |
| 90-51 | ~~TAP~~ | beverages | neutral | Duet | done | Done 2026-12-22: Too hard (shrinking volumes with debt); ref intrinsic ~$21 vs $36.48 | 2026-12-22 |
| 90-52 | ~~HRL~~ | food_household | headwind | Duet | done | Done 2026-12-22: Watch, buy $7.40 vs $18.41, ~4.5%/yr; intrinsic ~$15; fails 20c; volumes falling | 2026-12-22 |
| 90-53 | ~~LW~~ | food_household | headwind | Duet | done | Done 2026-12-22: Watch, buy $2.78 vs $50.07, ~-2%/yr; intrinsic ~$28; fries overcapacity, $3.9B debt | 2026-12-22 |
| 90-54 | ~~MRNA~~ | pharma_biotech | neutral | Duet | done | Done 2026-12-22: Too hard (no steady profit); what-if intrinsic ~$79 vs $245.66; cancer vaccine not yet approved | 2026-12-22 |
| 90-55 | ~~VTRS~~ | pharma_biotech | neutral | Duet | done | Done 2026-12-22: Too hard (debt plus shrinking generics); ref intrinsic ~$9.60 vs $19.59 | 2026-12-22 |
| 90-56 | ~~CRL~~ | life_science_tools | neutral | Duet | done | Done 2026-12-22: Watch, buy $92.03 vs $350.07, ~-3%/yr; intrinsic ~$168; price ~32x owner earnings | 2026-12-22 |
| 90-57 | ~~MDT~~ | medical_devices | tailwind | Duet | done | Done 2026-12-22: Watch, buy $42.13 vs $92.70, ~4.6%/yr | 2026-12-22 |
| 90-58 | ~~NTRA~~ | healthcare_services | neutral | Duet | done | Done 2026-12-22: Too hard (no profit yet); what-if ~$132 vs $325.06 | 2026-12-22 |
| 90-59 | ~~RVMD~~ | pharma_biotech | neutral | Duet | done | Done 2026-12-22: Too hard (just launched); what-if ~$207 vs $174.10 | 2026-12-22 |
| 90-60 | ~~INSM~~ | pharma_biotech | neutral | Duet | done | Done 2026-12-22: Too hard (fast launch, no profit); what-if ~$194 vs $170.12 | 2026-12-22 |
| 90-61 | ~~ROIV~~ | pharma_biotech | neutral | Duet | done | Done 2026-12-22: Too hard (almost no sales); what-if ~$44 vs $42.00 | 2026-12-22 |
| 90-62 | ~~GH~~ | healthcare_services | neutral | Duet | done | Done 2026-12-22: Too hard (losses); what-if ~$103 vs $177.04 | 2026-12-22 |
| 90-63 | ~~ALNY~~ | pharma_biotech | neutral | Duet | done | Done 2026-12-22: Watch (high risk), buy $113.75 vs $173.27, ~10%/yr; intrinsic ~$198; TTR outlook cut | 2026-12-22 |
| 90-64 | ~~SMMT~~ | pharma_biotech | neutral | Duet | done | Done 2026-12-22: Too hard (one unapproved drug); what-if ~$36 vs $22.51 | 2026-12-22 |
| 90-65 | ~~BBIO~~ | pharma_biotech | neutral | Duet | done | Done 2026-12-22: Too hard (not yet profitable, heavy debt); what-if ~$130 vs $88.71 | 2026-12-22 |
| 90-66 | ~~JAZZ~~ | pharma_biotech | neutral | Duet | done | Done 2026-12-22: Watch (high risk), buy $75.95 vs $239.32, ~1.6%/yr; intrinsic ~$207 | 2026-12-22 |
| 90-67 | ~~TEM~~ | healthcare_services | neutral | Duet | done | Done 2026-12-22: Too hard (losses); what-if ~$78 vs $71.22 | 2026-12-22 |
| 90-68 | ~~MDGL~~ | pharma_biotech | neutral | Duet | done | Done 2026-12-22: Too hard (one drug, first profitable quarter); what-if ~$681 vs $459.97; recheck after 2 more profitable quarters | 2026-12-22 |
| 90-69 | ~~CART~~ | retail | neutral | Duet | done | Done 2026-12-22: Too hard (pending DoorDash deal at ~$65, close late 2027-1H 2028); standalone ref ~$47 vs $56.33 | 2026-12-22 |
| 90-70 | ~~ELAN~~ | pharma_biotech | neutral | Duet | done | Done 2026-12-22: Watch (high risk), buy $9.60 vs $26.85, ~2.6%/yr; $3.0B net debt, fails 20c | 2026-12-22 |
| 90-71 | ~~BMNR~~ | unassigned | neutral | Duet | done | Done 2026-12-23: Too hard (profit moves with the price of ether it holds; loss -$13.11 a share last 12 months) | 2026-12-23 |
| 90-72 | ~~CLSK~~ | unassigned | neutral | Duet | done | Done 2026-12-23: Too hard (bitcoin miner; profit moves with the bitcoin price; loss -$3.74 a share last 12 months) | 2026-12-23 |
| 90-73 | ~~MARA~~ | unassigned | neutral | Duet | done | Done 2026-12-23: Too hard (profit follows crypto prices; losses); market value ~$1.8B | 2026-12-23 |
| 90-74 | ~~CORZ~~ | unassigned | neutral | Duet | done | Done 2026-12-23: Too hard (profit follows crypto prices; losses); market value ~$3.5B | 2026-12-23 |
| 90-75 | ~~RIOT~~ | unassigned | neutral | Duet | done | Done 2026-12-23: Too hard (profit follows crypto prices; losses); market value ~$6.5B | 2026-12-23 |
| 90-76 | ~~CIFR~~ | unassigned | neutral | Duet | done | Done 2026-12-23: Too hard (profit follows crypto prices; losses); market value ~$3.0B | 2026-12-23 |
| 90-77 | ~~HUT~~ | unassigned | neutral | Duet | done | Done 2026-12-23: Too hard (profit follows crypto prices; losses); market value ~$6.8B | 2026-12-23 |
| 90-78 | ~~SBET~~ | unassigned | neutral | Duet | done | Done 2026-12-23: Too hard (profit follows crypto prices; losses); market value ~$1.0B | 2026-12-23 |
| 90-79 | ~~BTBT~~ | unassigned | neutral | Duet | done | Done 2026-12-23: Too hard (profit follows crypto prices; losses); market value ~$0.2B | 2026-12-23 |
| 90-80 | ~~HIVE~~ | unassigned | neutral | Duet | done | Done 2026-12-23: Too hard (profit follows crypto prices; losses); market value ~$0.4B | 2026-12-23 |
| 90a | ~~TSLA~~ | autos | headwind | Duet | done | Done 2026-12-22: Too hard (price rests on robotaxi/robots/AI; car profit shrinking, capex >$25B; generous-case reference buy $31.65 (interest fix; was $46.86) vs $391.54, ~-19%/yr). Research: industries/autos/TSLA/ | 2026-12-22 |
| 90b | ~~LOW~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy price $98.49 (intrinsic $161; price $215.68, 19.8x EV/OE ~$7.8B, ~6%/yr; $37.5B debt, negative equity, flat sales). Research: industries/retail/LOW/ | 2026-12-22 |
| 90c | ~~SBUX~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Watch, buy price $39.95 (intrinsic $57; price $103.44, ~33x EV/OE ~$3.75B on FY2027 guide, ~1%/yr; turnaround comps +6%, margins still low, dividend > profit). Research: industries/restaurants_leisure/SBUX/ | 2026-12-22 |
| 90d | ~~DASH~~ | internet_platforms | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $90.97 (intrinsic $152; price $175.56, ~49x EV/OE ~$1.5B, ~7%/yr; profitable only since 2024, heavy stock pay). Research: industries/internet_platforms/DASH/ | 2026-12-22 |
| 90e | ~~CCL~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Watch, buy price $10.85 (intrinsic $27; price $31.09, 15.5x EV/OE ~$4.2B, ~5.5%/yr; $23.1B debt, shares doubled since 2019). Research: industries/restaurants_leisure/CCL/ | 2026-12-22 |
| 90f | ~~F~~ | autos | headwind | Duet | done | Done 2026-12-22: Watch, buy price $4.54 (interest fix; was $5.16) (intrinsic $12.28; price $12.50, ~11.4x normalised OE ~$5B, ~1%/yr; GAAP far below adjusted profit for years). Research: industries/autos/F/ | 2026-12-22 |
| 90g | EBAY | internet_platforms | tailwind | Duet | handed over | Also queued by the Duet tech lane (row T35); left to that lane to avoid double work | 2026-12-22 |
| 90h | ~~GPC~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $37.21 (intrinsic $72; price $116.81, ~20x EV/OE ~$1.0B, ~1%/yr; auto margins falling, splitting into GPC and Motion Q1 2027). Research: industries/business_services/GPC/ | 2026-12-22 |
| 90i | ~~NCLH~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Too hard (leverage: debt $15.1B ~5.5x EBITDA, ~64% of EV; intrinsic ~$18 vs $19.24, no price returns 20%/yr). Research: industries/restaurants_leisure/NCLH/ | 2026-12-22 |
| 90j | ~~APTV~~ | autos | headwind | Duet | done | Done 2026-12-22: Watch, buy price $19.95 (intrinsic $57; price $37.59, ~10x EV/OE ~$1.1B, ~9%/yr; just spun off wiring business EDS, weak cash flow vs adjusted profit). Research: industries/autos/APTV/ | 2026-12-22 |
| 90k | ~~WYNN~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Too hard (leverage: debt $10.7B ~6x EBITDA, negative equity, Macau policy risk; intrinsic ~$78 vs $81.34, 20%/yr price ~$3). Research: industries/restaurants_leisure/WYNN/ | 2026-12-22 |
| 90l | ~~BBY~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy price $51.09 (intrinsic $78; price $91.88, ~14x EV/OE ~$1.4B, ~5%/yr; little debt, pays out all, sales falling since FY2021). Research: industries/retail/BBY/ | 2026-12-22 |
| 90m | ~~LKQ~~ | autos | headwind | Duet | done | Done 2026-12-22: Too hard (Europe ERP failure, guidance withdrawn, new CEO; intrinsic ~$17 vs $18.68 on ~$0.6B normal OE, 20%/yr price ~$3.5). Research: industries/autos/LKQ/ | 2026-12-22 |
| 90n | ~~MGM~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Too hard (lease leverage ~$24B + debt $5.9B, Q3 2026 loss; intrinsic ~$32 vs $33.13, 20%/yr price ~$12). Research: industries/restaurants_leisure/MGM/ | 2026-12-22 |
| 90o | ~~KMX~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy price $18.42 (intrinsic $32; price $58.92, ~23x normal OE ~$0.42B, ~-2%/yr; profit down ~75% since FY2021, Carvana competition). Research: industries/retail/KMX/ | 2026-12-22 |
| 90p | ~~CZR~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Too hard (leverage: debt $24.7B incl. VICI leases, interest > operating profit, losses most years; business worth less than its debt on our numbers vs $29.50). Research: industries/restaurants_leisure/CZR/ | 2026-12-22 |
| 90q | ~~BWA~~ | autos | headwind | Duet | done | Done 2026-12-22: Watch, buy price $22.34 (intrinsic $45; price $49.49, ~12.7x EV/OE ~$0.9B, ~2.6%/yr; repeated EV write-downs, core products in long decline). Research: industries/autos/BWA/ | 2026-12-22 |
| 90r | ~~MHK~~ | building_construction | neutral | Duet | done | Done 2026-12-22: Watch, buy price $71.24 (intrinsic $146; price $134.43, ~12.7x EV/OE ~$0.7B, ~6%/yr; low debt but ROE ~5-7%, flat sales). Research: industries/building_construction/MHK/ | 2026-12-22 |
| 91a | ~~BABA~~ | internet_platforms | see industry | Duet | done | Done 2026-12-22: Too hard (AI capex race, FCF -RMB79B in 6 months, new shares issued, quick-commerce war, VIE risk; reference 20%/yr price ~$47.80 (interest fix; was $50.54) vs $84.72). Research: industries/internet_platforms/BABA/ | 2026-12-22 |
| 91b | ~~SONY~~ | media_entertainment | see industry | Duet | done | Done 2026-12-22: Watch, buy price $13.97 (intrinsic $22; price $26.23, ~20x EV/OE ~$7.4B, ~4.4%/yr; strong franchises, ~no net debt). Research: industries/media_entertainment/SONY/ | 2026-12-22 |
| 91c | ~~PDD~~ | internet_platforms | see industry | Duet | done | (replaced Dec 24 by DD-PDD: Too hard, reference $44.70) Done 2026-12-22: Watch, buy price $82.39 (intrinsic $148; price $87.74, ~6.5% above, ~7x EV/OE ~$11.5B, ~17%/yr; passes 20c; China/VIE, Temu trade rules, no payouts). Research: industries/internet_platforms/PDD/ Annual-report check 12-22: buy $82.39 held. | 2026-12-22 |
| 91d | ~~CVNA~~ | retail | see industry | Duet | done | Done 2026-12-22: Too hard (family control, related-party loan sales, 2022 near-failure; ~51x OE; generous-case reference buy ~$46 vs $81.05). Research: industries/retail/CVNA/ | 2026-12-22 |
| 91e | ~~SE~~ | internet_platforms | see industry | Duet | done | Done 2026-12-22: Watch, buy price $55.06 (intrinsic $92; price $75.74, ~23x EV/OE ~$1.85B, ~12%/yr; young profit, TikTok Shop competition, fintech credit risk). Research: industries/internet_platforms/SE/ Annual-report check 12-22: buy $55.06 held. | 2026-12-22 |
| 91f | ~~HMC~~ | autos | see industry | Duet | done | Watch $22.87 (price $34.96) | 2026-12-22 |
| 91g | ~~JD~~ | internet_platforms | see industry | Duet | done | Watch $25.71 (price $26.25) Annual-report check 12-22: buy $25.71 → $20.66. | 2026-12-22 |
| 91h | ~~SN~~ | building_construction | see industry | Duet | done | Watch $58.10 (price $253.36) | 2026-12-22 |
| 91i | ~~CPNG~~ | internet_platforms | see industry | Duet | done | Too hard (thin, unpredictable profit; data leak fallout) | 2026-12-22 |
| 91j | ~~TCOM~~ | internet_platforms | see industry | Duet | done | (replaced Dec 24 by DD-TCOM: buy $29.63) Watch $38.89 (interest fix; was $42.19) (price $42.29, ~9% above buy) Annual-report check 12-22: figures confirmed; buy $38.89 after the consumer lane's interest fix. | 2026-12-22 |
| 91k | ~~RIVN~~ | autos | see industry | Duet | done | Too hard (never profitable) | 2026-12-22 |
| 91l | ~~HTHT~~ | restaurants_leisure | see industry | Duet | done | Watch $32.43 (price $52.57) | 2026-12-22 |
| 91m | ~~LI~~ | autos | see industry | Duet | done | Too hard (EV price war, losses) | 2026-12-22 |
| 91n | ~~FLUT~~ | restaurants_leisure | see industry | Duet | done | Too hard (leverage, regulation) | 2026-12-22 |
| 91o | ~~ONON~~ | apparel_luxury | see industry | Duet | done | Watch $25.90 (price $28.50) | 2026-12-22 |
| 91p | ~~STLA~~ | autos | see industry | Duet | done | Too hard (cash burn, rising debt) | 2026-12-22 |
| 91q | ~~DKNG~~ | restaurants_leisure | see industry | Duet | done | Too hard (no proven earnings) | 2026-12-22 |
| 91r | ~~XPEV~~ | autos | see industry | Duet | done | Too hard (losses every year) | 2026-12-22 |
| 91s | ~~AS~~ | apparel_luxury | see industry | Duet | done | Watch $12.67 (price $30.50) | 2026-12-22 |
| 91t | ~~ARMK~~ | restaurants_leisure | see industry | Duet | done | Watch $8.41 (price $60.52) | 2026-12-22 |
| 91u | ~~MGA~~ | autos | see industry | Duet | done | Watch $23.05 (price $60.42) | 2026-12-22 |
| 92a | ~~VFS~~ | autos | see industry | Duet | done | Too hard (sells below cost, negative equity) | 2026-12-22 |
| 92b | ~~EDU~~ | business_services | see industry | Duet | done | (replaced Dec 24 by DD-EDU: buy $34.63) Watch $40.99 (interest fix; was $45.43) (price $45.15, ~10% above buy; checked vs 6-K) | 2026-12-22 |
| 92c | ~~NIO~~ | autos | see industry | Duet | done | Too hard (losses every year) | 2026-12-22 |
| 92d | ~~GIL~~ | apparel_luxury | see industry | Duet | done | Watch $6.05 (price $34.46) | 2026-12-22 |
| 92e | ~~TAL~~ | business_services | see industry | Duet | done | Watch $11.55 (interest fix; was $12.45) (price $9.97, below buy; checked vs 6-K) | 2026-12-22 |
| 92e-full | ~~TAL~~ | business_services | see industry | US_Market | done | Done 2026-12-24 (full deep dive for Murphy): Watch, buy price $8.43 (was $10.74; price $9.97, 18% above). Review after Q3 FY2027 results, late January | 2026-12-23 |
| 92f | ~~VIPS~~ | internet_platforms | see industry | Duet | done | Watch $11.10 (interest fix; was $11.87) (price $11.50, ~4% above buy; checked vs 6-K) Annual-report check 12-22: figures confirmed; buy $11.10 after the consumer lane's interest fix. | 2026-12-22 |
| 92g | ~~ATAT~~ | restaurants_leisure | see industry | Duet | done | Watch $28.95 (interest fix; was $29.70) (price $38.02) | 2026-12-22 |
| 92h | ~~BIRK~~ | apparel_luxury | see industry | Duet | done | Watch $18.49 (price $26.92) | 2026-12-22 |
| 92i | ~~MNSO~~ | retail | see industry | Duet | done | (replaced Dec 24 by DD-MNSO: buy $6.74) Watch $8.71 (price $9.76) | 2026-12-22 |
| 92j | ~~ZGN~~ | apparel_luxury | see industry | Duet | done | Watch $1.58 (price $9.91) | 2026-12-22 |
| 92k | ~~SRAD~~ | media_entertainment | see industry | Duet | done | Too hard (short-seller claims on illegal-market revenue) | 2026-12-22 |
| 92l | ~~GLBE~~ | internet_platforms | see industry | Duet | done | Watch $18.00 (interest fix; was $19.42) (price $38.54) | 2026-12-22 |
| 92m | ~~SGHC~~ | restaurants_leisure | see industry | Duet | done | Watch $7.35 (price $11.23) | 2026-12-22 |
| 92n | ~~HSAI~~ | autos | see industry | Duet | done | Too hard (thin profit, lidar prices falling, DoD 1260H list) | 2026-12-22 |
| 92o | ~~MBLY~~ | autos | see industry | Duet | done | Too hard (no owner earnings after stock pay, Intel control) | 2026-12-22 |
| 92p | ~~MMYT~~ | restaurants_leisure | see industry | Duet | done | Watch $14.33 (price $56.13, ~47x OE) | 2026-12-22 |
| 92q | ~~IHG~~ | restaurants_leisure | see industry | Duet | done | Watch $70.05 (price $172.53, ~34x OE) | 2026-12-23 |
| IM-01 | ~~BA~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-22: Too hard (reference 20%/yr price $50.13 vs $161.18 12-21, ~1%/yr). Losses 2019-2024 and 9M 2026; 2025 profit only from ~$9.7B asset-sale gain; debt $45.9B vs cash $20.7B; output set by FAA, 777X 2027. Research in industries/aerospace_defense/BA | 2026-12-22 |
| IM-02 | ~~HON~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Too hard (agrees with 2026-12-18 industry study), reference buy price $95.05 (intrinsic $136; price $229.60 12-21, 28.1x EV/OE ~$2.9B, ~2.9%/yr). Now an automation company after the Solstice (2025) and Aerospace (2026) spin-offs; Q3 organic +7%, backlog ~$19B; whole-company profit flat 2019-25, fails 20c. Research in industries/industrial_machinery/HON | 2026-12-22 |
| IM-03 | ~~LMT~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $285.32 (intrinsic $436; price $609.81 12-21, 22.0x EV/OE ~$7.4B, ~4.5%/yr). Record $292B backlog, 2026 EPS guide $30.35-30.75; EPS flat 2019-25, 20c ~10c; no buybacks in 2026 (executive orders); F-35 Lot 20 funding gap. Research in industries/aerospace_defense/LMT | 2026-12-22 |
| IM-04 | ~~SO~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $38.65 (intrinsic $55; price $92.14 12-21, 2.55x book, ~19.6x 2026 EPS $4.70, ~5-7%/yr). 21 GW data-center contracts, capex $81B+; debt $72.6B, rates frozen in GA/AL to 2029; GAAP ROE ~12%; 20c 44c company totals. Research in industries/utilities/SO | 2026-12-22 |
| IM-05 | ~~DUK~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $49.08 (intrinsic $70; price $125.64 12-21, 1.77x book, ~18.6x 2026 EPS $6.75, ~7-8%/yr). 5-7% EPS growth to 2030; ROE ~10% adjusted, GAAP 7.7%; debt $89.8B; dividends above GAAP profit most years. Research in industries/utilities/DUK | 2026-12-22 |
| IM-06 | ~~MMM~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Too hard (agrees with 2026-12-18 industry study), reference buy price $66.44 (intrinsic $111; price $185.23 12-21, 23.7x EV/OE ~$5.0B incl. ~$9B settlement PV, ~1.7%/yr). Turnaround: 2026 adj EPS $9.10-9.15, margin 26%; but PFAS/earplug payments for years, no growth since 2019, equity $4.1B; fails 20c. Research in industries/industrial_machinery/MMM | 2026-12-22 |
| IM-07 | ~~JCI~~ | building_construction | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $71.29 (intrinsic $109; price $141.57 12-21, 26.3x EV/OE ~$3.6B FY27, ~5.3%/yr). Turnaround: FY26 adj EPS $5.16 (+37%), backlog $23.0B (+43%, data-center cooling), FY27 guide $6.15-6.30; passes 20c per share (~45-55c); restructuring every year, AFFF tail. Research in industries/building_construction/JCI | 2026-12-22 |
| IM-08 | ~~UPS~~ | transportation | neutral | Duet | done | Done 2026-12-22: Watch, buy price $41.90 (intrinsic $76; price $112.34 12-21, 19.1x EV/OE ~$6.5B incl. pension, ~3.3%/yr). 2026 adj EPS ~$7.28 vs $13.20 in 2022; largest-customer volume cut done; dividend ~87% of adj profit; debt $26.1B; fails 20c. Research in industries/transportation/UPS | 2026-12-22 |
| IM-09 | ~~EMR~~ | electrical_equipment | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $71.73 (intrinsic $107; price $162.60 12-21, 25.7x EV/OE ~$3.95B, ~3%/yr). Focused automation after Copeland sale and AspenTech/NI buys; margin 28%, FY27 adj EPS ~$7.25, FCF $3.8-3.9B; goodwill+intangibles $26.5B; 20c ~19c GAAP per share. Research in industries/electrical_equipment/EMR | 2026-12-22 |
| IM-10 | ~~NOC~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $259.96 (intrinsic $405; price $566.83 12-21, 22.7x EV/OE ~$4.2B, ~4.7%/yr). Backlog $109.6B (+20%), 2026 adj EPS guide $29.35-29.75; FCF below profit (B-21/Sentinel capex); fixed-price B-21; 20c ~10c. Research in industries/aerospace_defense/NOC | 2026-12-22 |
| IM-11 | ~~VST~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Too hard (matches 2026-12-18 study), reference buy price $61.94 (intrinsic $145; price $148.67 12-21, 15.1x EV/OE ~$5.0B normalised, ~7.1%/yr). Merchant power + Texas retail; 2027 EBITDA guide $7.7-8.5B, FCF before growth $4.3-5.1B, 98% hedged; debt ~$24B after Cogentrix; Uri loss 2021. Research in industries/utilities/VST | 2026-12-22 |
| IM-12 | ~~AXON~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Too hard (reference 20%/yr price ~$164 vs $445.76 12-21, ~-1.6%/yr). Revenue +30%, ARR +40%, bookings $15.8B; but stock pay ~$580M/yr leaves ~$0.3B owner earnings on $36B, FCF negative 9M 2026. Research in industries/industrial_machinery/AXON | 2026-12-22 |
| IM-13 | ~~CARR~~ | building_construction | tailwind | Duet | skipped | Skipped 2026-12-22: already in the too hard pile from the 2026-12-18 industry study (see portfolio/too_hard.md); no new deep dive Revisited 2026-12-22 (Duet): still Too hard after a ~$3.1B write-down in Q3 2026 (Viessmann goodwill); reference buy price $16.88 vs $49.87 (Dec 22), ~22x EV/OE ~$2.3B. Write-up in industries/building_construction/CARR. | 2026-12-22 |
| IM-14 | ~~NSC~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard (pending Union Pacific takeover: 1 UNP + $88.82 cash; deal value ~$371 vs $321.37 at 12-21 closes, 15.6% gap; STB accepted revised application May 2026, no decision date). Standalone 20%/yr price $82.46 (26.6x EV/OE). Research in industries/transportation/NSC | 2026-12-22 |
| IM-15 | ~~AEP~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $51.74 (intrinsic $74; price $124.05 12-21, 2.06x book, ~19x 2026 op EPS ~$6.55, ~7%/yr). Target 9-11% EPS growth to 2031 on a $100B capex plan (rate base +13%/yr); debt $49B; ROE ~11%; 20c 35c company totals. Research in industries/utilities/AEP | 2026-12-22 |
| IM-16 | ~~PWR~~ | building_construction | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $276.46 (intrinsic $396; price $662.64 12-21, 39.4x EV/OE ~$2.7B, ~1.5%/yr). Grid contractor, backlog $63.7B, 2026 revenue guide ~$41.5B, adj EPS ~$18.1 (GAAP ~$12.8); thin margins, stock-paid deals; 20c 16-30c. Research in industries/building_construction/PWR | 2026-12-22 |
| IM-17 | ~~LNG~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $215.34 (intrinsic $361; price $315.28 12-21, 12.3x normalised DCF ~$5.3B, ~9.9%/yr). Largest US LNG exporter, mostly long fixed-fee contracts; 2026 DCF guide $6.05-6.55B; buybacks ~$1.8B 9M; debt $23.9B; spot margins may fade. Research in industries/energy/LNG Filing check 12-22: buy $215.34 → $215.34. | 2026-12-22 |
| IM-18 | ~~OKE~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $15.91 (intrinsic $56; price $91.18 12-21, 18.7x EV/OE ~$5.1B, ~2.5%/yr). Midstream NGL/gas/products; 2026 EBITDA $8.55B, EPS $6.30, 4.7% dividend; debt $28.5B + $9.1B minority; growth via share-funded deals, nothing retained. Research in industries/energy/OKE | 2026-12-22 |
| IM-19 | ~~SRE~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $38.18 (intrinsic $55; price $78.05 12-21, 1.53x book, ~14.9x 2026 adj EPS ~$5.25, ~7.8%/yr). Oncor Texas growth, $64.9B capex plan, selling 45% of Sempra Infrastructure to KKR; California risk; ROE ~10%; fails 20c. Research in industries/utilities/SRE | 2026-12-22 |
| IM-20 | ~~PSX~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $62.07 (mid-cycle intrinsic $120; price $248.60 12-21, 22.7x mid-cycle EV/OE ~$5.0B, ~-5%/yr mid-cycle). Refining boom: Q3 2026 EPS $14.08, net debt $12.7B; EPS 2018 $11.79 vs 2025 $10.79; fails 20c. Research in industries/energy/PSX | 2026-12-22 |
| IM-21 | ~~D~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $27.16 (intrinsic $39; price $65.48 12-21, 1.95x book, ~18x 2026 op EPS ~$3.62, ~3%/yr). Virginia data-center load, CVOW offshore wind; dividend cut 2020 and frozen; operating EPS below 2019-20; ROE ~11%; fails 20c. Research in industries/utilities/D | 2026-12-22 |
| IM-22 | ~~LHX~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $147.28 (intrinsic $241; price $272.31 12-21, 19.1x EV/OE ~$3.2B, ~7.7%/yr). Record backlog $53.2B, book-to-bill 3.2x, 2026 GAAP EPS $12.25-12.35, FCF $3.0B; merger-built, goodwill heavy, missile unit IPO planned; fails 20c. Research in industries/aerospace_defense/LHX | 2026-12-22 |
| IM-23 | ~~SLB~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $15.00 (mid-cycle intrinsic $27; price $45.76 12-21, 21.8x mid-cycle EV/OE ~$3.65B, ~-1%/yr). Oilfield services leader; Q3 2026 EPS ex charges $0.64 (-7%); ~$25B write-offs 2019-20; buybacks $1.76B 9M; fails 20c. Research in industries/energy/SLB | 2026-12-22 |
| IM-24 | ~~CMI~~ | industrial_machinery | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $290.80 vs $440.11 (~10.5%/yr; EV/OE 17.3x on normalized margin; 20c borderline ~18c, market value passes). Risk: cyclical trucks, record margin leans on data-center generators Filing check 12-22: buy $290.80 → $290.80. | 2026-12-22 |
| IM-25 | ~~EXC~~ | utilities | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $20.93 vs $43.38 (~7.6%/yr; P/B 1.49x on ~10% ROE). Risk: low allowed ROEs, tough Maryland/Illinois regulators, $53B debt | 2026-12-22 |
| IM-26 | ~~URI~~ | business_services | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $399.63 vs $1,107.24 (~1.7%/yr; EV/OE 24x; 20c fails ~15c on EPS, market value passes). Risk: construction cycle, constant fleet spending, $14.7B debt | 2026-12-22 |
| IM-27 | ~~PEG~~ | utilities | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $35.53 vs $73.77 (~6%/yr; P/B 2.12x on ~12% ROE; no new equity needed). Risk: merchant nuclear profit swings, NJ bill politics, $25.6B debt | 2026-12-22 |
| IM-28 | ~~VLO~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $114.40 vs $360.98 (~-5%/yr on mid-cycle margins; EV/OE 22.7x). Risk: 2026 boom margins ($39/bbl) on Middle East supply shock; profits swing from losses to $11.5B | 2026-12-22 |
| IM-29 | ~~AME~~ | industrial_machinery | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $99.08 vs $241.49 (~1.9%/yr; EV/OE 28.9x; fails 20c ~10.5c on EPS). Risk: growth relies on acquisitions; goodwill+intangibles $16.7B of $22.4B assets | 2026-12-22 |
| IM-30 | ~~OXY~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $10.40 vs $50.98 (~-2%/yr at ~$70 oil; EV/OE 17.4x incl. $8.3B Berkshire preferred). Risk: oil prices high on supply shock; debt and preferred ahead of common | 2026-12-22 |
| IM-31 | ~~XEL~~ | utilities | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $31.10 vs $78.22 (~4.9%/yr; P/B 1.95x on ~10.5% ROE; fails 20c ~12-18c). Risk: wildfire liability (Marshall, Smokehouse Creek), heavy new-share funding | 2026-12-22 |
| IM-32 | ~~ROK~~ | industrial_machinery | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $189.81 vs $398.02 (~3.6%/yr; EV/OE 27.3x; 20c fails/borderline 12-19c). Risk: factory spending cycle, competition | 2026-12-22 |
| IM-33 | ~~OTIS~~ | industrial_machinery | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $32.77 vs $69.71 (~6.7%/yr; EV/OE 19.9x; fails 20c ~14c). Risk: China new equipment falling, negative equity, $8.3B debt | 2026-12-22 |
| IM-34 | ~~BKR~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $20.33 vs $48.08 (~5%/yr; EV/OE 18.2x). Risk: debt $18.3B after ~$14B all-cash Chart deal; oilfield half cyclical | 2026-12-22 |
| IM-35 | ~~PCG~~ | utilities | tailwind | Duet | skipped | Skipped 2026-12-22: already in the too hard pile from the 2026-12-18 industry study (see portfolio/too_hard.md); no new deep dive Revisited 2026-12-23 (Duet): still Too hard (wildfire liability, past criminal plea); reference buy price $10.56 vs $14.74 (Dec 22), ~12%/yr if no big fire. Write-up in industries/utilities/PCG. | 2026-12-22 |
| IM-36 | ~~ETR~~ | utilities | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $34.49 vs $103.65 (~2%/yr; P/B 2.46x on ~11% ROE; fails 20c ~9c). Risk: storms, new-share funding, few giant data-center customers | 2026-12-22 |
| IM-37 | ~~TRGP~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $80.17 vs $308.51 (~-0.6%/yr; EV/OE 25.8x). Risk: ~$5B/yr growth capex on $19.8B debt; Permian drilling | 2026-12-22 |
| IM-38 | ~~ED~~ | utilities | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $40.47 vs $114.75 (~3.4%/yr; P/B 1.62x on ~8.8% ROE; fails 20c ~14c). Risk: low allowed returns, NY bill politics, dilution | 2026-12-22 |
| IM-39 | ~~EQT~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $13.87 vs $46.35 (~0.4%/yr at ~$3.50 gas, standalone; EV/OE 16.2x). Risk: gas prices; pending all-stock Range Resources merger (close Q1 2027) - re-value after close | 2026-12-22 |
| IM-40 | ~~IR~~ | industrial_machinery | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $43.08 vs $85.04 (~5.6%/yr; EV/OE 24.4x; fails 20c). Risk: acquisition-driven, GAAP far below adjusted, ILC Dover loss | 2026-12-22 |
| IM-41 | ~~DAL~~ | transportation | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $24.59 vs $82.21 (~-0.5%/yr mid-cycle; EV/OE 15.8x incl. ~$7B leases). Risk: fuel (2026 ~$6B higher), recessions, aircraft spending | 2026-12-22 |
| IM-42 | ~~WAB~~ | aerospace_defense | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $118.97 vs $284.15 (~2.5%/yr; EV/OE 28.1x; passes 20c ~23c). Risk: lumpy locomotive orders, weak cash conversion this year, goodwill $10.6B | 2026-12-22 |
| IM-43 | ~~XYL~~ | industrial_machinery | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $51.76 vs $96.11 (~6.7%/yr; EV/OE 20.3x; 20c borderline). Risk: flat sales, guide cut, portfolio reshaping | 2026-12-22 |
| IM-44 | ~~DTE~~ | utilities | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $58.22 vs $133.11 (~3.7%/yr; P/B 2.19x on ~11.5% ROE; fails 20c ~17c). Risk: ~$1B/yr new shares for $44B capex; few giant data-center customers | 2026-12-22 |
| IM-45 | ~~NRG~~ | utilities | tailwind | Duet | skipped | Skipped 2026-12-22: already in the too hard pile from the 2026-12-18 industry study (see portfolio/too_hard.md); no new deep dive Revisited 2026-12-23 (Duet): still Too hard (debt $22.9B vs equity $5.3B, merchant power); reference buy price $27.22 vs $107.82 (Dec 22), ~13x EV/OE. Write-up in industries/utilities/NRG. | 2026-12-22 |
| IM-46 | ~~AEE~~ | utilities | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $41.24 vs $107.18 (~4%/yr; P/B 2.09x on ~10.5% ROE; 20c borderline ~18c). Risk: Illinois regulators, $38B capex needs new shares | 2026-12-22 |
| IM-47 | ~~FANG~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $58.44 vs $171.13 (~3.3%/yr at ~$70 oil; EV/OE 13.7x). Risk: oil prices high on supply shock; share-paid deals; $1.4B impairments in 2026 | 2026-12-22 |
| IM-48 | ~~VLTO~~ | industrial_machinery | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $55.21 vs $115.68 (~3.2%/yr; EV/OE 26x; 20c too short, spun 2023). Risk: price ~26x for ~4-5% core growth | 2026-12-22 |
| IM-49 | ~~UAL~~ | transportation | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $8.80 vs $106.51 (~-3%/yr mid-cycle; EV/OE 17.8x; ~$18B net debt and leases). Risk: fuel ($3.90/gal), debt $26.4B, airline downturns | 2026-12-22 |
| IM-50 | ~~DOV~~ | industrial_machinery | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $121.60 vs $197.36 (~8.8%/yr; EV/OE 19.5x; fails 20c ~11-14c). Risk: cyclical niches, acquisitions, slow EPS growth 2021-25 | 2026-12-22 |
| IM-51 | ~~IP~~ | materials | headwind | Duet | skipped | Skipped 2026-12-22: already too hard in the 2026-12-21 packaging study (queue row 72, industries/materials/_packaging.md); no new deep dive | 2026-12-22 |
| IM-52 | ~~CNP~~ | utilities | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $14.45 vs $39.88 (~3.2%/yr; P/B 2.25x on ~10.5% ROE). Risk: hurricanes (Beryl), heavy new-share funding for 14%/yr rate base growth | 2026-12-22 |
| IM-53 | ~~TDY~~ | aerospace_defense | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $294.18 vs $675.84 (~1.5%/yr; EV/OE 28.1x; fails 20c on EPS ~9c). Risk: acquisition returns modest, goodwill $8.7B, Varex deal pending | 2026-12-22 |
| IM-54 | ~~AWK~~ | utilities | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $46.09 vs $151.50 (~2.3%/yr; P/B 2.53x on ~10.5% ROE; standalone). Risk: pending all-stock Essential Utilities merger (close by end Q1 2027) - re-value after close; rich price | 2026-12-22 |
| IM-55 | ~~ES~~ | utilities | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $33.82 vs $68.85 (~4.8%/yr; P/B 1.57x on ~10% ROE). Risk: hostile Connecticut regulator, offshore wind obligations to settle 2027 | 2026-12-22 |
| IM-56 | ~~FE~~ | utilities | tailwind | Duet | skipped | Skipped 2026-12-22: already in the too hard pile from the 2026-12-18 industry study (see portfolio/too_hard.md); no new deep dive Revisited 2026-12-23 (Duet): still Too hard (HB6 cases still open, rule 7); reference buy price $18.90 vs $45.09 (Dec 22), ~3%/yr. Write-up in industries/utilities/FE. | 2026-12-22 |
| IM-57 | ~~SW~~ | materials | headwind | Duet | skipped | Skipped 2026-12-22: already too hard in the 2026-12-21 packaging study (queue row 72, industries/materials/_packaging.md); no new deep dive | 2026-12-22 |
| IM-58 | ~~CMS~~ | utilities | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $31.68 vs $69.10 (~5%/yr; P/B 2.23x on ~12% ROE; passes 20c ~24c). Risk: NorthStar write-downs, Michigan regulators, new shares | 2026-12-22 |
| IM-59 | ~~DVN~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $25.81 vs $42.06 (~9.6%/yr at ~$70 oil/$3.50 gas; EV/OE 11.1x; rough, combined with Coterra since mid-2026). Risk: oil prices, merger integration Filing check 12-22: buy $25.81 → $25.81. | 2026-12-22 |
| IM-60 | ~~EIX~~ | utilities | tailwind | Duet | skipped | Skipped 2026-12-22: already in the too hard pile from the 2026-12-18 industry study (see portfolio/too_hard.md); no new deep dive Revisited 2026-12-23 (Duet): still Too hard (Eaton fire bill unknown, no liability cap); reference buy price $40.53 vs $64.06 (Dec 22). Write-up in industries/utilities/EIX. | 2026-12-22 |
| IM-61 | ~~EXE~~ | energy | neutral | Duet | skipped | Skipped 2026-12-22: already in the too hard pile from an earlier industry study (see portfolio/too_hard.md); no new deep dive Revisited 2026-12-23 (Duet): moved to Watch, buy price $48.78 vs $85.89 (Dec 22), ~8.3%/yr, ~11.7x EV/OE ~$2.1B mid-cycle; net debt only 0.8x EBITDAX. Write-up in industries/energy/EXE. | 2026-12-22 |
| IM-62 | ~~NI~~ | utilities | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $15.62 vs $42.91 (~4.8%/yr; P/B 2.15x on ~10.5% ROE; 20c borderline, growth funded by new shares). Risk: data-center buildout needs new money, regulators | 2026-12-22 |
| IM-63 | ~~IFF~~ | materials | headwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $15.42 vs $79.08 (~-2.8%/yr; EV ~27x owner earnings; fails 20c). Risk: merger write-downs, fragrance investigations, $5.8B net debt | 2026-12-22 |
| IM-64 | ~~DOW~~ | materials | headwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $6.17 vs $26.11 (~5.9%/yr; EV ~12.4x mid-cycle owner earnings; fails 20c). Risk: chemical downturn, $17.5B debt plus pensions, dividend halved 2025 | 2026-12-22 |
| IM-65 | ~~FTV~~ | industrial_machinery | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $34.26 vs $64.38 (~7.3%/yr; EV ~20.7x owner earnings). Risk: acquisition-driven, goodwill heavy, debt-funded buybacks | 2026-12-22 |
| IM-66 | ~~LUV~~ | transportation | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $5.75 vs $42.20 (~-8%/yr; EV ~23.6x owner earnings; fails 20c). Risk: thin margins, fuel, labor, Boeing, new fee model unproven | 2026-12-22 |
| IM-67 | ~~PNR~~ | industrial_machinery | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $40.92 vs $65.63 (~11%/yr; EV ~15.5x owner earnings; 20c borderline fail). Risk: pool sales down 18%, $1.4B Taco deal on debt Filing check 12-22: buy $40.92 → $40.92. | 2026-12-22 |
| IM-68 | ~~NDSN~~ | industrial_machinery | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $161.19 vs $328.12 (~5.6%/yr; EV ~25.5x owner earnings; fails 20c). Risk: acquisition prices, cycles | 2026-12-22 |
| IM-69 | ~~EVRG~~ | utilities | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $30.81 vs $82.46 (~5.1%/yr; P/B 1.76x on ~9.5% ROE; 20c borderline). Risk: Kansas/Missouri regulators, data-center deals not yet contracts, new shares | 2026-12-22 |
| IM-70 | ~~LNT~~ | utilities | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $27.70 vs $69.59 (~4.7%/yr; P/B 2.31x on ~11.5% ROE; fails 20c). Risk: $15.9B capex needs new shares, tax-credit reliance | 2026-12-22 |
| IM-71 | ~~HAL~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $15.17 vs $30.06 (~6.9%/yr; EV ~14.1x mid-cycle owner earnings). Risk: US fracking slowdown, oil cycle, $5.3B net debt | 2026-12-22 |
| IM-72 | ~~LYB~~ | materials | headwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $15.69 vs $47.30 (~6.4%/yr; EV ~11.6x mid-cycle owner earnings; fails 20c). Risk: chemical downturn, $12.3B debt, dividend halved 2026 | 2026-12-22 |
| IM-73 | ~~J~~ | building_construction | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $59.57 vs $145.59 (~2.6%/yr; EV ~24x owner earnings). Risk: weak cash conversion, yearly charges, GAAP EPS half of adjusted | 2026-12-22 |
| IM-74 | ~~TXT~~ | aerospace_defense | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $42.40 vs $80.27 (~7.2%/yr; EV ~17.3x owner earnings; fails 20c). Risk: flat profit, MV-75 execution, business-jet cycle | 2026-12-22 |
| IM-75 | ~~MAS~~ | building_construction | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $34.35 vs $77.24 (~4.7%/yr; EV ~20x owner earnings; fails 20c per share). Risk: shrinking sales, remodel slowdown, Home Depot, tariffs | 2026-12-22 |
| IM-76 | ~~IEX~~ | industrial_machinery | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $103.34 vs $232.15 (~3.5%/yr; EV ~28x owner earnings; fails 20c). Risk: acquisitions earned little, rich price | 2026-12-22 |
| IM-77 | ~~BLDR~~ | building_construction | tailwind | Duet | skipped | Skipped 2026-12-22: already in the too hard pile from the 2026-12-18 industry study (see portfolio/too_hard.md); no new deep dive Revisited 2026-12-22 (Duet): still Too hard (2026 margins 1.7-3.3%, debt ~5x trailing EBITDA); reference buy price $20.91 vs $46.57 (Dec 22), ~10.7x EV on ~$900M mid-cycle OE, ~10.6%/yr if mid-cycle margins return. Write-up in industries/building_construction/BLDR. | 2026-12-22 |
| IM-78 | ~~ALLE~~ | business_services | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $94.77 vs $180.44 (~6.3%/yr; EV ~22.7x owner earnings; fails 20c narrowly ~12c). Risk: construction cycle, deal prices | 2026-12-22 |
| IM-79 | ~~DD~~ | materials | headwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $76.47 vs $150.61 (~4.6%/yr; EV ~20.4x owner earnings). Risk: PFAS lawsuits, constant reshaping | 2026-12-22 |
| IM-80 | ~~CHRW~~ | transportation | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $64.91 vs $144.15 (~3.3%/yr; EV ~25x owner earnings; fails 20c). Risk: freight cycle, pending ~$5.8B RXO deal on debt (close 1H 2027); re-value after close | 2026-12-22 |
| IM-81 | ~~PNW~~ | utilities | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $33.80 vs $98.85 (~3.9%/yr; P/B 1.6x on ~8.8% ROE; fails 20c). Risk: Arizona rate case (decision ~Dec 2026), new shares, wildfire | 2026-12-22 |
| IM-82 | ~~SWK~~ | industrial_machinery | tailwind | Duet | skipped | Skipped 2026-12-22: already in the too hard pile from the 2026-12-18 industry study (see portfolio/too_hard.md); no new deep dive Revisited 2026-12-23 (Duet): still Too hard (2026 margins helped by one-off tariff refunds, debt $4.7B); reference buy price $42.32 vs $100.36 (Dec 22), ~20x EV/OE, ~5%/yr. Write-up in industries/industrial_machinery/SWK. | 2026-12-22 |
| IM-83 | ~~HII~~ | aerospace_defense | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $143.13 vs $317.98 (~4.8%/yr; EV ~21x owner earnings; fails 20c). Risk: thin shipbuilding margins, labor delays, one customer | 2026-12-22 |
| IM-84 | ~~EMN~~ | materials | headwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $17.21 vs $55.48 (~6.9%/yr; EV ~12.7x mid-cycle owner earnings; fails 20c). Risk: chemical cycle, $4.45B net debt, weak 2026 cash flow | 2026-12-22 |
| IM-85 | ~~GNRC~~ | electrical_equipment | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $135.14 vs $228.43 (~8.3%/yr; EV ~23.7x owner earnings; fails 20c). Risk: outage-driven demand, solar warranty and lawsuits, data-center competition | 2026-12-22 |
| IM-86 | ~~ALB~~ | materials | headwind | Duet | skipped | Skipped 2026-12-22: already in the too hard pile from an earlier industry study (see portfolio/too_hard.md); no new deep dive Revisited 2026-12-23 (Duet): still Too hard (lithium price; Kemerton closure with ~$2.1-2.3B write-offs); reference buy price $57.30 vs $82.91 (Dec 22) at ~$15/kg lithium. Write-up in industries/materials/ALB. | 2026-12-22 |
| IM-87 | ~~APA~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $13.87 vs $40.82 (~3.6%/yr; EV ~13x mid-cycle owner earnings). Risk: oil prices, Egypt, North Sea clean-up, heavier 2027 spending | 2026-12-22 |
| IM-88 | ~~PPL~~ | utilities | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $13.46 vs $32.83 (~4.5%/yr; P/B 1.62x on ~9.5% ROE). Risk: ~$3B new shares, $25B capex, PJM data-center politics | 2026-12-22 |
| IM-89 | ~~FDX~~ | transportation | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $69.07 vs $303.07 (~-0.7%/yr; EV ~22x owner earnings incl. leases; fails 20c). Risk: flat EPS for years, adjusted vs GAAP gap, parcel competition | 2026-12-22 |
| IM-90 | ~~CTRA~~ | energy | neutral | Duet | skipped | Skipped 2026-12-22: Coterra merged into Devon in 2026 (see industries/energy/DVN); no separate deep dive | 2026-12-22 |
| IM-91 | ~~AOS~~ | building_construction | tailwind | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $38.70 vs $60.45 (~8.8%/yr; EV ~17x owner earnings ex-China; 20c narrow fail ~14c). Risk: housing, flat profit, China sale timing | 2026-12-22 |
| IM-92 | ~~AES~~ | utilities | tailwind | Duet | skipped | Skipped 2026-12-22: AES was taken private by a GIP and EQT group in 2026 and is no longer listed | 2026-12-22 |
| IM-93 | ~~SHEL~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $39.20 vs $95.28 per ADR (~2.2%/yr; EV ~13.9x mid-cycle owner earnings; 20c narrow fail). Risk: 2026 profit at peak margins, oil and gas cycle | 2026-12-22 |
| IM-94 | ~~GEV~~ | electrical_equipment | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $366.07 vs $822.17 (~5.1%/yr; EV ~50x 2026 owner earnings even with 18%/yr growth). Risk: priced for years of boom, deposits inflate FCF, Wind losses, $9B Trench deal | 2026-12-22 |
| IM-95 | ~~TTE~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $38.56 vs $83.24 (~4.6%/yr; EV ~13x mid-cycle owner earnings; 20c borderline). Risk: 2026 profit at ~$100 Brent, geopolitics | 2026-12-22 |
| IM-96 | ~~BP~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $12.70 vs $42.65 (~2.4%/yr; EV ~15x mid-cycle owner earnings incl. hybrids; paid out more than earned 2020-25). Risk: high debt, strategy flips, 2026 profit at ~$100 Brent | 2026-12-22 |
| IM-97 | ~~ENB~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, not buyable on our rules (buy $0, rule gives -$0.41) vs $48.26; ~0%/yr; EV ~24x unlevered owner earnings; pays out more than it earns. Risk: C$114B debt (5.1x EBITDA), share issuance, Line 5 | 2026-12-22 |
| IM-98 | ~~EQNR~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $17.74 vs $38.15 (~2.7%/yr; EV ~13.6x mid-cycle owner earnings). Risk: 2026 profit at ~$20 European gas and ~$92 oil; Norway decline; renewables losses | 2026-12-22 |
| IM-99 | ~~RIO~~ | materials | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $37.96 vs $78.13 (~5.0%/yr; EV ~12.4x mid-cycle owner earnings; fails 20c, ~1c, heavy growth capex). Risk: iron ore after Simandou, China, project execution | 2026-12-22 |
| IM-100 | ~~CNQ~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $16.09 vs $44.89 (~-1.4%/yr; EV ~17x mid-cycle owner earnings). Strong low-decline assets and buybacks; risk: oil price, heavy oil spreads | 2026-12-22 |
| IM-101 | ~~NGG~~ | utilities | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $45.93 vs $79.74 per ADR (~8.7%/yr; P/B 1.53x on ~11% ROE; fails 20c ~9c). Risk: dilution to fund >=£70B capex, UK/NY regulation, FX | 2026-12-22 |
| IM-102 | ~~SU~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $25.91 vs $66.55 (~-1.7%/yr; EV ~17.5x mid-cycle owner earnings). Turnaround working, big buybacks; risk: Q3 2026 profit at ~$85 WTI and wide cracks | 2026-12-22 |
| IM-103 | ~~E~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $12.97 vs $51.75 per ADR (~0%/yr; EV ~15.8x mid-cycle owner earnings). Risk: 2026 outlook at $95 Brent, reported profit far below adjusted, country risk | 2026-12-22 |
| IM-104 | ~~TRP~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $0.98 vs $67.44 (effectively not buyable; ~-0.4%/yr; EV ~24x unlevered owner earnings). Risk: C$63B debt + preferreds + minorities (~4.8x EBITDA), project overruns | 2026-12-22 |
| IM-105 | ~~PBR~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $7.92 vs $16.41 per ADR (~9.1%/yr; EV ~9x mid-cycle owner earnings; MOS 40%, 12% discount). Risk: government control of prices and dividends, BRL Filing check 12-22: buy $7.92 → $7.92. | 2026-12-22 |
| IM-106 | ~~IMO~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $43.64 vs $115.83 (~-3.8%/yr; EV ~20x mid-cycle owner earnings). No debt, big buybacks, Exxon ~70%; risk: price reflects peak 2026 oil | 2026-12-22 |
| IM-107 | ~~CVE~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $10.71 vs $26.07 (~0.4%/yr; EV ~15.7x mid-cycle owner earnings). Risk: oil price, refinery reliability, deal-driven growth (Athabasca pending) | 2026-12-22 |
| IM-108 | ~~MT~~ | materials | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $5.70 vs $60.10 (~-8%/yr; EV ~18.6x through-cycle owner earnings; MOS 40%). Risk: high-cost European steel, Chinese imports, decarbonisation capex, rising net debt | 2026-12-22 |
| IM-109 | ~~FER~~ | transportation | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $32.79 vs $60.88 (~5.8%/yr; ~32x cash reaching the parent). 407 ETR and US express lanes with pricing power; risk: price, toll politics, JFK T1 | 2026-12-22 |
| IM-110 | ~~VALE~~ | materials | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $3.35 vs $9.81 (~3.5%/yr; EV ~10.8x mid-cycle owner earnings; fails 20c; MOS 40%). Risk: iron ore price, dam settlements, Brazil politics | 2026-12-22 |
| IM-111 | ~~WDS~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $6.48 vs $20.98 (~1.7%/yr; EV ~15.6x mid-cycle owner earnings). Risk: Louisiana LNG and Trion spending, gearing above target, LNG glut later this decade | 2026-12-22 |
| IM-112 | ~~GFI~~ | materials | neutral | Duet | done | Done Duet 2026-12-22: Too hard: gold miner, price taker like the gold miners in the materials study (NEM, AEM, B, KGC, AU); no deep dive | 2026-12-22 |
| IM-113 | ~~TS~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $29.55 vs $60.64 per ADR (~0.4%/yr; EV ~15.5x through-cycle owner earnings; net cash $3.8B). Risk: drilling cycle, tariffs, family control and bribery history | 2026-12-22 |
| IM-114 | ~~FTS~~ | utilities | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $20.65 vs $58.18 (~3.2%/yr; P/B ~1.9x on ~8.5% ROE; fails 20c ~7c). Safe regulated utility, 7.5%/yr rate base growth, but low ROE (goodwill) and steady share issuance | 2026-12-22 |
| IM-115 | ~~PBA~~ | energy | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $6.41 vs $51.44 (~-2.7%/yr; EV ~26x unlevered owner earnings incl. JV debt). Less levered than ENB/TRP (3.8x) but dividend above earnings; risk: Cedar LNG execution, NGL prices | 2026-12-22 |
| IM-116 | ~~RYAAY~~ | transportation | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $32.74 vs $58.31 per ADR (~4.8%/yr; EV ~13.5x mid-cycle owner earnings). Lowest-cost airline, net cash; risk: fuel (FY28 25% hedged), Boeing delays | 2026-12-22 |
| IM-117 | ~~CCJ~~ | energy | neutral | Duet | done | Done Duet 2026-12-22: Too hard: uranium producer + 49% of Westinghouse; earnings tiny vs price (9M 2026 adjusted NI C$279M, ~US$0.4-0.6B a year at best) and set by uranium prices and the pace of new reactors; losses 2020-21; reference ~45-50x owner earnings Revisited 2026-12-23 (Duet): write-up added, reference buy price $18.73 vs $66.69 (Dec 22), ~37x owner earnings. Write-up in industries/materials/CCJ. | 2026-12-22 |
| IM-118 | ~~EC~~ | energy | neutral | Duet | done | Done Duet 2026-12-22: Too hard (regulation / policy): state-controlled, exploration halted by government, debt ~US$36B + ISA minorities; reference intrinsic ~$0.78 per ADR at mid-cycle oil vs $12.03 | 2026-12-22 |
| IM-119 | ~~TECK~~ | materials | neutral | Duet | skipped | Skipped 2026-12-22: merger of equals with Anglo American (Anglo Teck) approved by shareholders Dec 2025, still waiting on final approvals (Teck release 1 Sep 2026); Teck holders get Anglo Teck shares, so value the combined company after it closes rather than Teck alone | 2026-12-22 |
| IM-120 | ~~BIP~~ | utilities | neutral | Duet | done | Done Duet 2026-12-22: Too hard (hard to understand), like Brookfield Corporation: GAAP net income to unitholders negative (9M 2026 -$0.31/unit) while company FFO is $2.70/unit (+10%); value only judged from management's FFO; heavy non-recourse asset debt, Brookfield GP fees, constant asset recycling; reference ~18x FFO after maintenance and GP fees | 2026-12-22 |
| IM-121 | ~~SBS~~ | utilities | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $1.69 vs $4.91 (~5.0%/yr; P/B ~1.9x on ~12% recurring ROE). Privatised São Paulo water monopoly to 2060; risk: Brazil regulation and BRL, debt rising with capex, R$12.3B legal claims | 2026-12-22 |
| IM-122 | ~~ZTO~~ | transportation | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $15.68 vs $20.23 (~11.9%/yr; EV ~9x owner earnings; net cash; ~22% above buy price, closest in this lane). Risk: China parcel price wars, China/US and VIE structure Filing check 12-22: buy $15.68 → $15.64. | 2026-12-22 |
| IM-123 | ~~PKX~~ | materials | neutral | Duet | done | Lean pass Duet 2026-12-22: Watch, buy $17.51 vs $51.66 per ADR (~8.4%/yr; P/B 0.39 but ROE ~1-2% in 2024-25; fails 20c). Risk: Chinese steel exports, money-losing battery materials Filing check 12-22: buy $17.51 → $14.79. | 2026-12-22 |
| IM-124 | ~~YPF~~ | energy | neutral | Duet | done | Done Duet 2026-12-22: Too hard (unpredictable cash flow / regulation): Argentine state 51%, losses in 2020, 2023 and 2025 (ARS 1.09T loss in 2025 after write-downs), ARS inflation makes history unreadable, fuel-price and FX controls; Vaca Muerta growth real but 5-10 year profit not estimable Revisited 2026-12-23 (Duet): Too hard kept, now with a write-up and reference buy price $31.50 (intrinsic $94.40; price $38.70 12-22, ~16%/yr, ~7.6x; company reports in US$; about 23% above the reference price). Research in industries/energy/YPF. | 2026-12-22 |
| IM-125 | ~~GFL~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $15.62 (price $38.45, ~6.3%/yr) | 2026-12-22 |
| IM-126 | ~~EMA~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $19.90 (price $50.84, ~4.2%/yr); re-value after the Canadian Utilities/ATCO merger closes | 2026-12-22 |
| IM-127 | ~~SQM~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (unpredictable cash flow): lithium price taker, net income $0.16B (2020) to $3.9B (2022) to a $0.40B loss (2024, Chile tax charge) and $0.59B (2025); Codelco partnership from 2025 cuts its Atacama share after 2030; no deep dive Revisited 2026-12-23 (Duet): Too hard kept, now with a write-up and reference buy price $11.38 (intrinsic $24.80; price $48.96 12-22, ~22x at ~$15/kg lithium; Codelco JV from 2031). Research in industries/materials/SQM. | 2026-12-22 |
| IM-128 | ~~PAAS~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (unpredictable cash flow): silver/gold miner, price taker; losses 2022-23, $0.98B profit in 2025 only because metal prices rose; no deep dive Revisited 2026-12-23 (Duet): Too hard kept, now with a write-up and reference buy price $12.57 (intrinsic $20.95; price $33.34 12-22, ~22x mid-cycle). Research in industries/materials/PAAS. | 2026-12-22 |
| IM-129 | ~~PAC~~ | transportation | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $63.68 (price $222.86, ~-2%/yr) | 2026-12-22 |
| IM-130 | ~~CX~~ | materials | neutral | Duet | done | Done 2026-12-22: Watch, buy price $4.74 (price $9.06, ~8.9%/yr) Filing check 12-22: buy $4.74 → $4.74. | 2026-12-22 |
| IM-131 | ~~KEP~~ | utilities | neutral | Duet | done | Done 2026-12-22: Too hard (regulation): state-controlled; government sets power prices, so profit follows politics and fuel costs: KRW 24.5T loss in 2022, losses 2019 and 2021-23, KRW 8.5T profit in 2025; no deep dive Revisited 2026-12-23 (Duet): valued in US$ at KRW 1,355.91 (30 Sep 2026): debt ~$100B against ~$5.5B normal owner earnings gives no positive value per share (EV ~20x), so no reference price; stays Too hard. | 2026-12-22 |
| IM-132 | ~~AGI~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (unpredictable cash flow): gold miner, price taker; net income $37M (2022) to $886M (2025, incl. a $227M asset-sale gain) as gold rose; no deep dive Revisited 2026-12-23 (Duet): Too hard kept, now with a write-up and reference buy price $9.77 (intrinsic $16.29; price $27.53 12-22, ~25x mid-cycle). Research in industries/materials/AGI. | 2026-12-22 |
| IM-133 | ~~BEP~~ | utilities | neutral | Duet | done | Done 2026-12-22: Too hard (hard to understand): Brookfield structure (LP units, BEPC shares, many partly owned funds); losses to unitholders every year 2020-25 while paying ~$1.3-2.1/unit; no deep dive | 2026-12-22 |
| IM-134 | ~~FRO~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard (unpredictable cash flow): crude tanker owner earning spot rates; net income -$15M (2021) to $656M (2023); trailing EPS ~$9.4 vs $1.70 for 2025 as rates spiked in 2026; no deep dive Revisited 2026-12-23 (Duet): Too hard kept, now with a write-up and reference buy price $9.33 (intrinsic $24.74; price $50.45 12-22, ~23x mid-cycle tanker rates). Research in industries/transportation/FRO. | 2026-12-22 |
| IM-135 | ~~EQX~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (unpredictable cash flow): gold miner, price taker; losses or tiny profit 2022-23 and 2025 continuing ops; shares 304m to ~1.2B since 2022 (Calibre, Greenstone deals); no deep dive Revisited 2026-12-23 (Duet): Too hard kept, now with a write-up and reference buy price $3.86 (intrinsic $6.43; price $9.16 12-22, ~19x mid-cycle; shares quadrupled through deals). Research in industries/materials/EQX. | 2026-12-22 |
| IM-136 | ~~SUZ~~ | materials | neutral | Duet | done | Done 2026-12-22: Watch, not buyable (buy price $0; intrinsic $8.75; price $8.44, ~5.9%/yr) | 2026-12-22 |
| IM-137 | ~~TX~~ | materials | neutral | Duet | done | Done 2026-12-22: Watch, buy price $29.56 (price $51.96, ~5.5%/yr) | 2026-12-22 |
| IM-138 | ~~STN~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $53.47 (price $90.67, ~9.0%/yr) Filing check 12-22: buy $53.47 → $52.81. | 2026-12-22 |
| IM-139 | ~~IAG~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (unpredictable cash flow): gold miner, price taker; losses 2021-22, net income $664M in 2025 only as gold rose and Côté started; no deep dive Revisited 2026-12-23 (Duet): Too hard kept, now with a write-up and reference buy price $7.03 (intrinsic $11.72; price $17.02 12-22, ~19x mid-cycle; Burkina Faso risk). Research in industries/materials/IAG. | 2026-12-22 |
| IM-140 | ~~GGB~~ | materials | neutral | Duet | done | Done 2026-12-22: Watch, buy price $2.86 (price $4.33, ~10.3%/yr if profit recovers) Filing check 12-22: buy $2.86 → $2.89. | 2026-12-22 |
| IM-141 | ~~HMY~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (unpredictable cash flow): South African gold miner, price taker; ZAR -1.1B loss (FY2022) to ZAR 29.3B profit (FY2026) as the rand gold price rose; no deep dive Revisited 2026-12-23 (Duet): Too hard kept, now with a write-up and reference buy price $8.40 (intrinsic $14.81; price $14.37 12-22, ~13x at a normal gold price; company reports US$ beside rand). Research in industries/materials/HMY. | 2026-12-22 |
| IM-142 | ~~HBM~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (unpredictable cash flow): copper-gold miner, price taker, not a low-cost producer; losses 2019-21, ~$70M profit 2022-24, $569M in 2025 incl. a ~$329M one-off gain; shares 261m to ~444m; no deep dive Revisited 2026-12-23 (Duet): Too hard kept, now with a write-up and reference buy price $6.25 (intrinsic $10.41; price $18.58 12-22, ~24x mid-cycle copper). Research in industries/materials/HBM. | 2026-12-22 |
| IM-143 | ~~ESLT~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $276.01 (price $856.68, ~-2%/yr) | 2026-12-22 |
| IM-144 | ~~VNOM~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $25.66 (price $38.99, ~10.7%/yr) Filing check 12-22: buy $25.66 → $25.27. | 2026-12-22 |
| IM-145 | ~~SUN~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (governance / hard to understand): Energy Transfer controls the general partner and takes incentive distributions (~$150-250M a quarter of 2026 profit, Webull); two listed classes after the Parkland deal; debt $13.2B; K-1; no deep dive Revisited 2026-12-23 (Duet): write-up added, still Too hard; reference buy price $26.86 vs $66.97 (Dec 22), intrinsic $85.57, ~10.4%/yr, ~10.7x EV/OE. Research in industries/energy/SUN. | 2026-12-22 |
| IM-146 | ~~QXO~~ | building_construction | neutral | Duet | done | Done 2026-12-22: Too hard (no record): roll-up of building products distributors started 2024 (Beacon 2025, more in 2026); net loss every quarter, goodwill and intangibles $25.3B; value rests on future deals; no deep dive | 2026-12-22 |
| IM-147 | ~~RIG~~ | energy | headwind | Duet | done | Done 2026-12-22: Too hard (unpredictable cash flow / debt): offshore driller with a net loss every year 2019-25 (-$2.9B in 2025 after $3.0B write-downs); shares 612m to ~2.2B; no deep dive | 2026-12-22 |
| IM-148 | ~~WLK~~ | materials | headwind | Duet | done | Done 2026-12-22: Watch, buy price $26.40 (price $56.75, ~6.8%/yr if profit recovers) | 2026-12-22 |
| IM-149 | ~~MSA~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Watch, buy price $88.07 (price $183.06, ~4.9%/yr) | 2026-12-22 |
| IM-150 | ~~AVAV~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-22: Too hard (no record of steady profit): defense drones; net income -$4M to $60M in FY2020-25, -$265M in FY2026 after the BlueHalo merger and a $289M write-down; shares 24m to ~50m; no deep dive | 2026-12-22 |
| IM-151 | ~~CWEN~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Too hard (hard to understand): renewables yieldco controlled by its sponsor; consolidated loss every year 2020-25 except 2022's one-off gain, Class A profit only from tax-equity accounting; no deep dive | 2026-12-22 |
| IM-152 | ~~JBTM~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Watch, buy price $56.58 (price $129.55, ~5.1%/yr) | 2026-12-22 |
| IM-153 | ~~KTOS~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-22: Too hard (no record of profit): defense drones, hypersonics and satellite ground systems; net income between -$37M and $80M (2019-25, 2020 only from a tax benefit); shares 109m to ~188m; ~280x earnings; no deep dive | 2026-12-22 |
| IM-154 | ~~LB~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (short record, related-party revenue): Permian surface-land owner listed in 2024; much of its income comes from a sister company with the same sponsor; ~36x owner earnings; no deep dive | 2026-12-22 |
| IM-155 | ~~MRCY~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-22: Too hard (turnaround, no recent profit): defense electronics; net loss four years running (FY2023-26, -$28M to -$138M) after cost overruns on fixed-price programs; no deep dive | 2026-12-22 |
| IM-156 | ~~PAGP~~ | energy | neutral | Duet | skipped | Skipped 2026-12-22: Plains GP Holdings is the corporate holding company for Plains All American units, so its value per share tracks PAA (Watch, buy $5.01 per unit, see industries/energy/PAA); no separate deep dive | 2026-12-22 |
| IM-157 | ~~BE~~ | electrical_equipment | tailwind | Duet | done | Done 2026-12-22: Too hard (no record of profit): fuel cells; net loss every year 2020-25 (-$29M to -$302M); first profits only in 2026; ~125x trailing earnings on the AI data-center power story; no deep dive | 2026-12-22 |
| IM-158 | ~~RKLB~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-22: Too hard (no record of profit): launch and spacecraft; net loss every year (-$117M to -$198M, 2021-25), Neutron rocket still in development; ~$35.6B, ~59x 2025 revenue; no deep dive | 2026-12-22 |
| IM-159 | ~~AER~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $103.42 (price $172.04, ~7.3%/yr) Filing check 12-22: buy $103.42 → $103.42. | 2026-12-22 |
| IM-160 | ~~HASI~~ | energy | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $10.14 (price $36.69, ~-3.5%/yr). Clean-energy lender; GAAP ROE ~8-10%, ~1.8x book; dividend above GAAP profit, growth from new shares | 2026-12-22 |
| IM-161 | ~~EE~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $15.58 (price $42.85, ~1.3%/yr). Floating LNG terminals on long charters; ~20x owner earnings; family control | 2026-12-22 |
| IM-162 | ~~CNR~~ | energy | headwind | Duet | done | Done 2026-12-22: Watch, buy price $34.19 (revised from $46.24 after counting ~$0.65B of mine closing and pension liabilities as debt; price $77.17, ~2.4%/yr). Coal (CONSOL + Arch); valued on normalized owner earnings ~$480M; headwind industry | 2026-12-22 |
| IM-163 | ~~USAC~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $3.37 (price $24.95, ~3.5%/yr). Compressor rental MLP; debt ~$3.0B, ~16x owner earnings; pays out more than profit | 2026-12-22 |
| IM-164 | ~~DK~~ | energy | headwind | Duet | done | Done 2026-12-22: Too hard (poor record, one-off profit): small oil refiner; net loss in 4 of 6 years 2020-25 (sum ~-$1.0B); 2026 profit lifted by a one-quarter $1.13B gain (Q3 2026); debt $3.4B; no deep dive | 2026-12-22 |
| IM-165 | ~~ARIS~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (gold miner, single-country risk): the ARIS ticker is now Aris Mining (Canada-based, gold mines in Colombia), not Aris Water, which Western Midstream bought in 2025; same reason as other gold miners in too_hard.md; no deep dive | 2026-12-22 |
| IM-166 | ~~GEF~~ | materials | neutral | Duet | done | Done 2026-12-22: Watch, buy price $20.94 (price $58.77, ~4.1%/yr). Industrial drums and IBCs after selling containerboard (2025); ~14x owner earnings | 2026-12-22 |
| IM-167 | ~~KWR~~ | materials | neutral | Duet | done | Done 2026-12-22: Watch, buy price $44.77 (price $142.90, ~1.3%/yr). Industrial fluids; profit flat since 2021, write-offs 2022 and 2025; ~18x owner earnings | 2026-12-22 |
| IM-168 | ~~ALGT~~ | transportation | neutral | Duet | done | Done 2026-12-22: Watch, buy price $0 for now (rule price negative; intrinsic $51.07; price $86.60, ~-5.2%/yr). Leisure airline, merged with Sun Country 2026; losses 2020, 2024, 2025 | 2026-12-22 |
| IM-169 | ~~VSTS~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $3.27 (price $16.83, ~1.3%/yr). Uniform rental spun off from Aramark 2023; revenue and margin falling; debt ~$1.2B | 2026-12-22 |
| IM-170 | ~~NGVT~~ | materials | neutral | Duet | done | Done 2026-12-22: Watch, buy price $16.60 (price $55.33, ~4.0%/yr). Car fuel-vapor carbon (shrinks with EVs) and pine chemicals; ~$1.0B write-offs 2023-25; debt ~$1.1B | 2026-12-22 |
| IM-171 | ~~AIN~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Watch, buy price $24.63 (price $61.87, ~3.3%/yr). Paper-machine fabrics and aerospace composites; 2025 loss from composites charges; profit flat since 2020 | 2026-12-22 |
| IM-172 | ~~GEL~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (no profit for common holders, heavy debt): Gulf of Mexico pipelines and marine transport MLP; net loss to common units every year 2020-25 except a tiny 2023 profit; sold soda ash 2025 with a ~$424M loss; debt $3.5B vs negative common equity; no deep dive | 2026-12-22 |
| IM-173 | ~~SCL~~ | materials | neutral | Duet | done | Done 2026-12-22: Watch, buy price $9.17 (price $61.90, ~-2.2%/yr). Surfactants; profit down two-thirds since 2022 after heavy capex; fails 20c | 2026-12-22 |
| IM-174 | ~~CDRE~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $8.43 (price $32.26, ~-1.2%/yr). Safariland armor and holsters; EPS flat since 2020, growth bought with shares and debt; ~28x owner earnings | 2026-12-22 |
| IM-175 | ~~SPH~~ | utilities | neutral | Duet | done | Done 2026-12-22: Watch, buy price $2.85 (price $17.62, ~5.3%/yr). Retail propane MLP; ~11.5x owner earnings, debt ~$1.2B; volumes drifting down | 2026-12-22 |
| IM-176 | ~~XPRO~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (thin, unsteady profit): oilfield services (well construction, flow testing, subsea); net loss 2020-23, ~$52M profit 2024-25, near zero TTM; no deep dive | 2026-12-22 |
| IM-177 | ~~ECVT~~ | materials | neutral | Duet | done | Done 2026-12-22: Watch, buy price $2.84 (price $9.98, ~2.3%/yr). Sulfuric acid regeneration for refiners; small continuing profit, many write-offs; ~17x owner earnings | 2026-12-22 |
| IM-178 | ~~XMTR~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard (no record of profit): online marketplace for custom manufactured parts; net loss every year 2021-25 (-$50M to -$79M); ~$6.8B, ~10x 2025 revenue; no deep dive | 2026-12-22 |
| IM-179 | ~~NXE~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (no revenue yet): Canadian uranium developer (Rook I / Arrow project, Saskatchewan); no sales, losses every year; ~$5.0B; no deep dive | 2026-12-22 |
| IM-180 | ~~RXO~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard (thin, falling profit): truck freight brokerage spun off from XPO in 2022; bought Coyote (2024) with new shares; net loss 2024-25 (-$290M, -$100M), ~$4M profit 2023; no deep dive | 2026-12-22 |
| IM-181 | ~~PL~~ | aerospace_defense | neutral | Duet | done | Done 2026-12-22: Too hard (no record of profit): Earth-imaging satellite data; losses every year (EPS TTM -$0.95), ~12x sales; ~$4.9B; no deep dive | 2026-12-22 |
| IM-182 | ~~CRGY~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (unsteady profit, heavy share issuance): oil and gas producer built by stock-paid deals (KKR-backed); shares ~42M (2021) to ~422M; net income swings (-$359M to +$133M) with large write-downs; no deep dive | 2026-12-22 |
| IM-183 | ~~PTEN~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (losses in most years): US land drilling and fracking (merged with NexTier 2023); net loss in 4 of 6 years 2020-25 incl. -$968M (2024 write-downs); shares ~188M to ~380M; no deep dive | 2026-12-22 |
| IM-184 | ~~CECO~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Too hard (just transformed by a big stock-paid merger): air and water pollution control equipment; shares ~36M to ~59M and goodwill plus intangibles ~$2.5B after a Q2 2026 deal; profit was only $13-50M a year; ~$3.8B; no deep dive | 2026-12-22 |
| IM-185 | ~~HP~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (losses in most years, debt-funded deal): land drilling rigs; bought KCA Deutag (2025) with debt; net loss in 4 of 7 fiscal years (FY2020-26) incl. -$571M (FY2026 write-downs); no deep dive | 2026-12-22 |
| IM-186 | ~~SDRL~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (unsteady profit, past bankruptcy): offshore drilling rigs; went through bankruptcy (2021-22); profit 2023-24 then a loss in 2025 (-$77M); no deep dive | 2026-12-22 |
| IM-187 | ~~UEC~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (no record of profit): uranium miner and developer (Texas and Wyoming in-situ projects); losses every year, ~72x sales; ~$2.7B; no deep dive | 2026-12-22 |
| IM-188 | ~~CLMT~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (poor record, negative equity): specialty oils and renewable diesel (Montana Renewables); net loss in 5 of 6 years 2020-25; interest ~$200M+ a year; negative equity; no deep dive | 2026-12-22 |
| IM-189 | ~~DNOW~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Too hard for now (big recent merger): pipe, valve and fitting distributor for energy; merged with MRC Global in 2025 (shares ~107M to ~180M); 2025 loss (-$89M incl. ~$211M charges); profitable 2022-24; no deep dive | 2026-12-22 |
| IM-190 | ~~TALO~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (poor record, heavy issuance): Gulf of Mexico oil producer; net loss in 4 of 6 years 2020-25 incl. -$494M (2025 write-downs); shares ~68M to ~175M; no deep dive | 2026-12-22 |
| IM-191 | ~~BTU~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $10.66 (price $16.36, ~10.2%/yr). Coal (US thermal, Australian met); ~7x normalized owner earnings after counting closing liabilities; headwind Filing check 12-22: buy $10.66 → $8.28. | 2026-12-22 |
| IM-192 | ~~NGL~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (poor record, negative equity): crude, water and liquids logistics partnership; net loss in the last fiscal year (EPS -$2.93) and TTM (-$3.38); book value negative; ~$1.9B; no deep dive | 2026-12-22 |
| IM-193 | ~~ULCC~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard (losses, thin equity): ultra-low-cost airline Frontier; net loss last year (EPS -$0.60) and TTM (-$1.80); book value $0.16 a share; ~$1.9B; no deep dive | 2026-12-22 |
| IM-194 | ~~AMR~~ | materials | neutral | Duet | done | Done 2026-12-22: Watch, buy price $111.24 (price $142.33, ~12.6%/yr). Met coal; no debt, shares cut by a third since 2022; ~6x normalized owner earnings Filing check 12-22: buy $111.24 → $92.56. | 2026-12-22 |
| IM-195 | ~~WKC~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $11.40 (price $35.03, ~1.8%/yr). Fuel distributor on ~0.2-0.3% margins; 2025 loss from ~$758M write-downs; ~14x owner earnings | 2026-12-22 |
| IM-196 | ~~DNN~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (no revenue yet): Canadian uranium developer (Wheeler River, Phoenix project); losses every year, ~600x sales; ~$1.8B; no deep dive | 2026-12-22 |
| IM-197 | ~~NEXT~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (no revenue yet): LNG export terminal under construction (Rio Grande LNG, Texas); losses, heavy project debt; ~$1.8B equity; no deep dive | 2026-12-22 |
| IM-198 | ~~MTX~~ | materials | neutral | Duet | done | Done 2026-12-22: Watch, buy price $11.97 (price $55.03, ~2.1%/yr). Industrial minerals; 2025 loss from a ~$215M talc claims charge; ~14x owner earnings | 2026-12-22 |
| IM-199 | ~~CC~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (PFAS liabilities, recent losses): titanium dioxide, refrigerants and fluoropolymers (DuPont spin-off); net loss 2023 and 2025 (-$253M, -$386M); PFAS 'forever chemical' lawsuits and a 2023-24 accounting probe; ~$1.6B; no deep dive | 2026-12-22 |
| IM-200 | ~~UUUU~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (no record of profit): uranium, vanadium and rare-earth producer and developer; losses (EPS TTM -$0.47), ~13.5x sales; ~$1.6B; no deep dive | 2026-12-22 |
| IM-201 | ~~WERN~~ | transportation | neutral | Duet | done | Done 2026-12-22: Watch, buy price $2.60 (price $26.20, ~-1.5%/yr). Truckload carrier in a freight slump; ~16x mid-cycle owner earnings; debt ~$0.85B | 2026-12-22 |
| IM-202 | ~~JBLU~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard (losses every year): airline; net loss every year 2020-25; heavy debt from pandemic borrowing; ~$1.3B; no deep dive | 2026-12-22 |
| IM-203 | ~~SMR~~ | electrical_equipment | neutral | Duet | done | Done 2026-12-22: Too hard (no revenue to speak of): small modular nuclear reactor designer; losses every year, ~440x sales; ~$1.2B; no deep dive | 2026-12-22 |
| IM-204 | ~~NBR~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (poor record): land drilling rigs; net loss to common 2020-24 every year; 2025 profit came from a ~$426M gain on a sale; heavy debt; no deep dive | 2026-12-22 |
| IM-205 | ~~RES~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $2.38 (price $5.27, ~-2.4%/yr). US oilfield services with no debt; profit swings with drilling; Rollins family control | 2026-12-22 |
| IM-207 | ~~ENLT~~ | utilities | neutral | Duet | done | Done 2026-12-22: Watch, buy price $0 for now (rule price negative; intrinsic $14.97; price $81.05, ~-8.1%/yr). Renewable developer (Israel, Europe, US); capex ~$1.8B/yr on debt; ~120x earnings | 2026-12-22 |
| IM-208 | ~~SOBO~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $9.97 (price $36.16, ~3.7%/yr). Keystone crude pipeline (TC Energy spin-off 2024); ~15x owner earnings; debt ~$5.4B | 2026-12-22 |
| IM-209 | ~~BBUC~~ | conglomerates | neutral | Duet | done | Done 2026-12-22: Too hard (Brookfield structure, losses): Brookfield Business Corp, a listed vehicle for Brookfield's private-equity style businesses; net loss (EPS -$12.67 last year, TTM -$2.51); same reason as other Brookfield vehicles in too_hard.md; no deep dive | 2026-12-22 |
| IM-210 | ~~AG~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (silver miner): First Majestic Silver (Mexico, US); profit follows the silver price; same reason as other gold and silver miners; ~$5.6B; no deep dive | 2026-12-22 |
| IM-211 | ~~BEPC~~ | utilities | neutral | Duet | done | Done 2026-12-22: Too hard (Brookfield structure): corporate share class of Brookfield Renewable (BEP already too hard); losses (EPS TTM -$3.58), negative book value; no deep dive | 2026-12-22 |
| IM-212 | ~~TAC~~ | utilities | neutral | Duet | done | Done 2026-12-22: Too hard (unsteady profit): Canadian power producer (hydro, wind, gas, Alberta merchant power); net loss to common in 3 of 6 years 2020-25, profit swings with Alberta power prices; ~$4.9B; no deep dive | 2026-12-22 |
| IM-213 | ~~CGAU~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (gold miner): Centerra Gold (Canada, Turkey, BC); profit follows the gold price; same reason as other gold miners; ~$3.7B; no deep dive | 2026-12-22 |
| IM-214 | ~~ECO~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard (shipping): Okeanis Eco Tankers (Greek-run crude tankers); profit follows tanker rates; same reason as the other shipping names marked too hard; ~$3.4B; no deep dive | 2026-12-22 |
| IM-215 | ~~SKE~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (no revenue yet): Skeena Resources, developer of the Eskay Creek gold-silver mine in BC; losses; ~$3.4B; no deep dive | 2026-12-22 |
| IM-216 | ~~BTE~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (poor record, unsteady profit): Canadian and Eagle Ford oil producer; huge write-downs (C$-2.4B 2020, -C$0.6B 2025); losses in 3 of 6 years; shares up ~37% after the Ranger deal; no deep dive | 2026-12-22 |
| IM-217 | ~~EXK~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (silver miner): Endeavour Silver (Mexico, Peru); thin and swinging profit (EPS TTM $0.40 after a loss); ~$2.5B; no deep dive | 2026-12-22 |
| IM-218 | ~~SA~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (no revenue): Seabridge Gold, owner of large undeveloped gold-copper deposits (KSM, BC); no production; ~$2.3B; no deep dive | 2026-12-22 |
| IM-219 | ~~TGB~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (thin profit, commodity price): Taseko Mines (Gibraltar copper mine in BC, Florence copper in Arizona starting); loss last year, EPS TTM $0.15, ~41x; ~$2.2B; no deep dive | 2026-12-22 |
| IM-220 | ~~NG~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (no revenue): NovaGold, half-owner of the undeveloped Donlin gold project in Alaska; losses; ~$2.1B; no deep dive | 2026-12-22 |
| IM-221 | ~~AUGO~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (gold miner); Aura Minerals: gold and copper mines in Brazil, Honduras and Mexico; no deep dive | 2026-12-22 |
| IM-222 | ~~BWLP~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard (shipping); BW LPG: very large gas carrier fleet and LPG trading; no deep dive | 2026-12-22 |
| IM-223 | ~~AAUC~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (gold, losses); Allied Gold: African gold mines (Mali, Côte d'Ivoire, Ethiopia); no deep dive | 2026-12-22 |
| IM-224 | ~~NMM~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard (shipping); Navios Maritime Partners: dry bulk, container and tanker ships; no deep dive | 2026-12-22 |
| IM-225 | ~~RNW~~ | utilities | neutral | Duet | done | Done 2026-12-22: Too hard (debt, low return); ReNew Energy Global: Indian wind and solar producer | 2026-12-22 |
| IM-226 | ~~DRD~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (gold miner); DRDGOLD: South African gold tailings retreatment; no deep dive | 2026-12-22 |
| IM-227 | ~~SFL~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard (shipping); SFL Corp: ship and rig leasing; no deep dive | 2026-12-22 |
| IM-228 | ~~VET~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (losses); Vermilion Energy: Canadian and European oil and gas producer; no deep dive | 2026-12-22 |
| IM-229 | ~~NEXA~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (losses over the cycle); Nexa Resources: zinc mines and smelters in Peru and Brazil, controlled by Votorantim; no deep dive | 2026-12-22 |
| IM-230 | ~~NVGS~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard (shipping); Navigator Holdings: small gas carriers and an ethylene export terminal; no deep dive | 2026-12-22 |
| IM-231 | ~~VZLA~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (no revenue); Vizsla Silver: silver developer in Mexico, no production; no deep dive | 2026-12-22 |
| IM-232 | ~~VLRS~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard (airline, losses); Volaris: Mexican low-cost airline; no deep dive | 2026-12-22 |
| IM-233 | ~~TMC~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (no revenue); The Metals Company: deep-sea nodule mining plans, no revenue; no deep dive | 2026-12-22 |
| IM-234 | ~~IAUX~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (gold, losses); i-80 Gold: Nevada gold projects; no deep dive | 2026-12-22 |
| IM-235 | ~~UROY~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (uranium); Uranium Royalty: uranium royalties and physical uranium trading; no deep dive | 2026-12-22 |
| IM-236 | ~~GPRK~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (big change in control); GeoPark: oil producer in Colombia and Argentina | 2026-12-22 |
| IM-237 | ~~ASC~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard (shipping); Ardmore Shipping: product and chemical tankers; no deep dive | 2026-12-22 |
| IM-238 | ~~HSHP~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard (shipping); Himalaya Shipping: Newcastlemax dry bulk ships; no deep dive | 2026-12-22 |
| IM-239 | ~~AZUL~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard (bankruptcy); Azul: Brazilian airline in Chapter 11 restructuring; no deep dive | 2026-12-22 |
| IM-240 | ~~SID~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (losses); Companhia Siderurgica Nacional: Brazilian steel, iron ore and cement; no deep dive | 2026-12-22 |
| IM-241 | ~~USAS~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (silver, losses); Americas Gold and Silver; no deep dive | 2026-12-22 |
| IM-242 | ~~EDN~~ | utilities | neutral | Duet | done | Done 2026-12-22: Too hard (Argentina); Edenor: Buenos Aires power distributor; no deep dive | 2026-12-22 |
| IM-243 | ~~ASM~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (silver miner); Avino Silver & Gold, Mexico; no deep dive | 2026-12-22 |
| IM-244 | ~~MUX~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (gold miner); McEwen Mining: gold and silver mines; no deep dive | 2026-12-22 |
| IM-245 | ~~MTA~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (gold royalties); Metalla Royalty: precious metals royalties, mostly on mines not yet producing; no deep dive | 2026-12-22 |
| IM-246 | ~~LAR~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (lithium, losses); Lithium Argentina; no deep dive | 2026-12-22 |
| IM-247 | ~~GROY~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (gold royalties); Gold Royalty; no deep dive | 2026-12-22 |
| IM-248 | ~~OBE~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (profit swings); Obsidian Energy: Alberta oil producer; no deep dive | 2026-12-22 |
| IM-249 | ~~ASTL~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (losses); Algoma Steel, Canada; no deep dive | 2026-12-22 |
| IM-250 | ~~GORO~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (gold, losses); Gold Resource; no deep dive | 2026-12-22 |
| IM-251 | ~~NFGC~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (no revenue); New Found Gold: Newfoundland gold explorer; no deep dive | 2026-12-22 |
| IM-252 | ~~GAU~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (gold miner); Galiano Gold, Ghana; no deep dive | 2026-12-22 |
| IM-253 | ~~SGML~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (lithium, losses); Sigma Lithium, Brazil; no deep dive | 2026-12-22 |
| IM-254 | ~~ESEA~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard (shipping); Euroseas: container ships; no deep dive | 2026-12-22 |
| IM-255 | ~~KNOP~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard (shipping); KNOT Offshore Partners: shuttle tankers; no deep dive | 2026-12-22 |
| IM-256 | ~~JKS~~ | electrical_equipment | neutral | Duet | done | Done 2026-12-22: Too hard (losses); JinkoSolar: Chinese solar panel maker; no deep dive | 2026-12-22 |
| IM-257 | ~~GTE~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (losses); Gran Tierra Energy: Colombian and Ecuadorian oil; no deep dive | 2026-12-22 |
| IM-258 | ~~DSX~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard (shipping); Diana Shipping: dry bulk ships; no deep dive | 2026-12-22 |
| IM-259 | ~~SHIP~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard (shipping); Seanergy Maritime: Capesize ships; no deep dive | 2026-12-22 |
| IM-260 | ~~CMCL~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (gold miner); Caledonia Mining: Zimbabwe gold; no deep dive | 2026-12-22 |
| IM-261 | ~~ITRG~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (no revenue); Integra Resources: gold developer; no deep dive | 2026-12-22 |
| IM-262 | ~~THM~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (no revenue); International Tower Hill: undeveloped Alaska gold deposit; no deep dive | 2026-12-22 |
| IM-263 | ~~AA~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard (losses over the cycle); Alcoa: aluminum and alumina, bauxite mines; no deep dive | 2026-12-22 |
| IM-264 | ~~SNX~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $84.19 vs $238.41 (Dec 21), ~2.1%/yr | 2026-12-22 |
| IM-265 | ~~ARW~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $90.85 vs $172.88 (Dec 21), ~7.9%/yr Filing check 12-22: buy $90.85 → $90.85. | 2026-12-22 |
| IM-266 | ~~LFUS~~ | electrical_equipment | neutral | Duet | done | Done 2026-12-22: Watch, buy price $158.22 vs $388.19 (Dec 21), ~-1%/yr | 2026-12-22 |
| IM-267 | ~~UHAL~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard (can't estimate owner earnings: ~$3B/yr capex mixes fleet upkeep and storage growth, free cash flow negative 5 years, profit down from $1.12B to $83M); no deep dive | 2026-12-22 |
| IM-268 | ~~WSC~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch (high risk), buy price $1.49 vs $17.21 (Dec 21), ~5%/yr (intrinsic $14.77) | 2026-12-22 |
| IM-269 | ~~AVT~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $12.72 vs $76.01 (Dec 21), ~1.5%/yr (intrinsic $70.03) | 2026-12-22 |
| IM-270 | ~~SYM~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Too hard (thin profit, short record); Symbotic: warehouse robots, mostly for Walmart; no deep dive | 2026-12-22 |
| IM-271 | ~~REZI~~ | building_construction | neutral | Duet | done | Done 2026-12-22: Too hard (company split in 2026: ADI distribution arm left, remaining business has no standalone record; $1.0B charge in 2025; preferred stock); no deep dive | 2026-12-22 |
| IM-272 | ~~RAL~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Too hard (short record); Ralliant: test and measurement business spun off from Fortive in mid-2025; no deep dive | 2026-12-22 |
| IM-273 | ~~PLUS~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $52.90 vs $102.30 (Dec 21), ~1.2%/yr (intrinsic $90.61) | 2026-12-22 |
| IM-274 | ~~NN~~ | aerospace_defense | neutral | Duet | done | Done 2026-12-22: Too hard (no revenue); NextNav: 3D positioning and spectrum plans; no deep dive | 2026-12-22 |
| IM-275 | ~~OUST~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Too hard (losses); Ouster: lidar sensors; no deep dive | 2026-12-22 |
| IM-276 | ~~ROG~~ | materials | neutral | Duet | done | Done 2026-12-22: Watch, buy price $46.47 vs $119.74 (Dec 21), ~-5%/yr (intrinsic $74.78) | 2026-12-22 |
| IM-277 | ~~VECO~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Too hard (big merger); Veeco: chip and thin-film equipment; no deep dive | 2026-12-22 |
| IM-278 | ~~SOC~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (distress); Sable Offshore: restarting an offshore California oil field; no deep dive | 2026-12-22 |
| IM-279 | ~~OC~~ | building_construction | neutral | Duet | done | Done 2026-12-22 (Too hard revisit): moved to Watch (high risk), buy price $50.82 vs $128.92 (Dec 22), ~6.3%/yr; ~14x EV on ~$1.05B normal unlevered owner earnings; big charges in 2020, 2025 and Q3 2026 Filing check 12-22: buy $50.82 → $50.82. | 2026-12-22 |
| IM-280 | ~~AGCO~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22 (Too hard revisit): moved to Watch (high risk), buy price $39.11 vs $97.25 (Dec 22), ~4.7%/yr; ~12.5x EV on ~$700M mid-cycle unlevered owner earnings; passes the retained test (26c) Filing check 12-22: buy $39.11 → $39.11. | 2026-12-22 |
| IM-281 | ~~ACM~~ | business_services | tailwind | Duet | done | Done 2026-12-22 (Too hard revisit; first deep dive): still Too hard (project losses recur, gross loss in the Jun 2026 quarter); reference buy price $35.84 vs $81.55 (Dec 22), ~17x EV on ~$700M OE, ~4.5%/yr | 2026-12-22 |
| IM-282 | ~~FBIN~~ | building_construction | neutral | Duet | done | Done 2026-12-22 (Too hard revisit; first deep dive): moved to Watch (high risk), buy price $20.56 vs $44.89 (Dec 22), ~7.5%/yr; ~13.7x EV on ~$540M (cut from $600M after the Q3 2026 release) normal unlevered owner earnings; charges of $381M in Q2-Q3 2026 | 2026-12-22 |
| IM-283 | ~~LPX~~ | building_construction | neutral | Duet | done | Done 2026-12-22 (Too hard revisit; first deep dive): still Too hard (OSB prices drive profit); reference buy price $32.57 vs $68.05 (Dec 22), ~14x EV on ~$340M normal OE, ~2.1%/yr | 2026-12-22 |
| IM-284 | ~~ET~~ | energy | neutral | Duet | done | Done 2026-12-23: Too hard kept, now with a write-up and reference buy price $8.94 (intrinsic $31.30; price $19.19 12-22, ~12.8%/yr, ~10.9x EV/OE; debt and minorities ~60% of EV; governance). Research in industries/energy/ET | 2026-12-23 |
| IM-285 | ~~VG~~ | energy | tailwind | Duet | done | Done 2026-12-23: Too hard kept, now with a write-up and reference buy price $5.19 (intrinsic $21.88; price $11.56 12-22, ~13.4%/yr on normal contract fees, ~11.5x; debt $44.9B, buyer arbitrations). Research in industries/energy/VG | 2026-12-23 |
| IM-286 | ~~B~~ | materials | neutral | Duet | done | Done 2026-12-23: Too hard kept, now with a write-up and reference buy price $7.30 (intrinsic $14.67; price $34.92 12-22, ~26x mid-cycle owner earnings; needs today gold price). Research in industries/materials/B | 2026-12-23 |
| IM-287 | ~~AU~~ | materials | neutral | Duet | done | Done 2026-12-23: Too hard kept, now with a write-up and reference buy price $22.56 (intrinsic $37.61; price $74.55 12-22, ~26x mid-cycle owner earnings). Research in industries/materials/AU | 2026-12-23 |
| IM-288 | ~~KGC~~ | materials | neutral | Duet | done | Done 2026-12-23: Too hard kept, now with a write-up and reference buy price $10.23 (intrinsic $17.06; price $18.42 12-22, ~14x mid-cycle owner earnings, ~6%/yr). Research in industries/materials/KGC | 2026-12-23 |
| IM-289 | ~~TLN~~ | utilities | tailwind | Duet | done | Done 2026-12-23: Too hard kept, now with a write-up and reference buy price $114.61 (intrinsic $322.08; price $421.49 12-22, ~16x, ~4%/yr; debt $9.6B vs equity $1.6B). Research in industries/utilities/TLN | 2026-12-23 |
| IM-290 | ~~CNH~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-23: Too hard kept, now with a write-up and reference buy price $8.71 (intrinsic $14.52; price $11.90 12-22, ~13%/yr at mid-cycle farm demand, ~11x equity-level earnings; the closest of this batch). Research in industries/industrial_machinery/CNH | 2026-12-23 |
| IM-291 | ~~JHX~~ | building_construction | tailwind | Duet | done | Done 2026-12-23: Too hard kept, now with a write-up and reference buy price $12.28 (intrinsic $20.47; price $24.28 12-22, ~16.5x EV/OE after the AZEK deal; debt $4.1B). Research in industries/building_construction/JHX | 2026-12-23 |
| IM-292 | ~~LTM~~ | transportation | neutral | Duet | done | Done 2026-12-23: Too hard kept, now with a write-up and reference buy price $11.62 (intrinsic $44.00; price $50.21 12-22, airline, ~14.5x; debt and leases $9.2B). Research in industries/transportation/LTM | 2026-12-23 |
| IM-293 | ~~EGO~~ | materials | neutral | Duet | done | Done 2026-12-23: Too hard kept, now with a write-up and reference buy price $6.82 (intrinsic $14.47; price $28.52 12-22, ~23x; Skouries still being built). Research in industries/materials/EGO | 2026-12-23 |
| IM-294 | ~~SBSW~~ | materials | neutral | Duet | done | Done 2026-12-23: Too hard kept, now with a write-up and reference buy price $6.37 (intrinsic $12.03; price $7.67 12-22, ~15.5%/yr, ~9x at normal metal prices; rand converted at 16.39 (30 Jun 2026); about 20% above the reference price). Research in industries/materials/SBSW | 2026-12-23 |
| IM-295 | ~~RELX~~ | business_services | neutral | Duet | done | Done 2026-12-23 (gap queue): Watch, buy $20.98 (intrinsic $29.98; price $42.49 12-22, ~5.9%/yr, ~27x owner earnings). Research in industries/business_services/RELX/ | 2026-12-23 |
| IM-296 | ~~HONA~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-23 (gap queue): Watch, buy $80.13 (intrinsic $139.95; price $169.71 12-22, ~6.8%/yr; spun off from Honeywell in 2026 with $15.9B debt). Research in industries/aerospace_defense/HONA/ | 2026-12-23 |
| later | INSP, TMDX, PODD | medical_devices | tailwind | Duet | later | Only 2–5 profitable years; wait for FY2026 10-Ks (PODD −52%, cause not checked) | 2026-12-18 |
| later | LOAR, SARO | aerospace_defense | tailwind | Duet | later | IPOs 2024: wait for 2–3 more annual reports | 2026-12-18 |
| later | LMT, NOC | aerospace_defense | tailwind | Duet | moved | Moved 2026-12-22 to rows IM-03 and IM-10 (the Jan 2026 event has passed). Was: Good, not great (retained test 5–11c); wait until it is clear who the Jan 2026 dividend/buyback order flags | 2026-12-18 |
| later | GEV | electrical_equipment | tailwind | Duet | later | Wait for FY2026 10-K (2025 profit was 60% tax benefit) | 2026-12-18 |
| later | MOD | industrial_machinery | tailwind | US_Market | later | Now Modexus (data-centre cooling) after Nov 2026 spin-off; wait for a full year | 2026-12-18 |
| later | CMS or SO | utilities | tailwind | Duet | moved | Moved 2026-12-22 to rows IM-04 (SO) and IM-58 (CMS). Was: Utilities study: one of them for comparison if NEE and WEC deep dives go well | 2026-12-18 |
| later | FICO | financial_data_exchanges | tailwind | US_Market | later | Policy shock Sept 2026 (FHFA); revisit after FY2027 H1 | 2026-12-17 |
| later | ADI, QCOM, NXPI | semiconductors | tailwind | Duet | later | Good big names; after the leaders | 2026-12-18 |
| later | ONTO, PLAB, POWI, SIMO, AEIS | semiconductors | tailwind | Duet | later | Small/mid with lower returns or more checks; after the picks above | 2026-12-18 |

## Duet lane: S&P 500 tech and communication companies with no deep dive yet (added 2026-12-22)

Murphy asked on 2026-12-22 to keep researching any company not done yet, 10 lanes at once. This Duet lane takes **S&P 500** companies in software, semis, hardware, IT services, internet, media and telecom, biggest first. A second Duet lane takes the S&P 400 and small caps in these sectors. Large companies outside the S&P 500 (marked below) go last in this lane. CIEN membership not checked.

| Priority | Ticker | Industry | Wind | Owner | Status | Why it is in the queue | Added |
|---|---|---|---|---|---|---|---|
| T1 | ~~ORCL~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $43.50 (intrinsic $95.93; close $120.98, 28x OE ~$18B, ~3.5%/yr). AI data-centre build: FY2026 capex $55.7B, FCF -$23.7B, debt $145B; 20c ~17c fails; high risk, 40% MOS. `industries/software/ORCL/`, doc https://claude.ai/artifact/NMB1VEzF4jREfEwwzwZzee | 2026-12-22 |
| T2 | ~~PLTR~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $42.05 (intrinsic $70.09; close $207.04, ~177x normal OE ~$2.95B after 21% tax, ~-10.5%/yr even at 30%/yr growth). No debt, $10.6B cash; equity from staff stock, not kept profits; high risk, 40% MOS. `industries/software/PLTR/`, doc https://claude.ai/artifact/X1LqiKSbiw9cRw19gJqCUx | 2026-12-22 |
| T3 | ~~IBM~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $83.02 (intrinsic $146.32; close $281.44, ~27x OE ~$11.5B, ~-2.4%/yr). Software + consulting + mainframes; EPS $10.56 (2019) to $11.17 (2025); pays out ~all as dividends; debt $63.8B; medium risk, 30% MOS. `industries/software/IBM/`, doc https://claude.ai/artifact/XdGESxHjHkf6TgDhakc1Wy | 2026-12-22 |
| T4 | ~~AMD~~ | semiconductors | see industry | Duet | done | Done 2026-12-22: Watch, buy price $179.93 (intrinsic $299.89; close $504.94, ~98x normal OE ~$8.5B, ~1.1%/yr even at 30%/yr growth). AI GPUs + server CPUs; Xilinx deal left ROE 2-7%; net cash ~$8.7B; high risk, 40% MOS. `industries/semiconductors/AMD/`, doc https://claude.ai/artifact/YJzFS8FT43v2kYxUk4HYAR | 2026-12-22 |
| T5 | ~~UBER~~ | internet_platforms | see industry | Duet | done | Done 2026-12-22: Watch (close), buy price $52.63 (intrinsic $88.66; close $60.42, ~19x normal OE ~$6.0B after counting $20.2B of stakes, ~16%/yr, needs ~13% fall). Profitable since 2023; 2024-25 net income lifted by tax benefits; robotaxi risk; medium-high risk, 35% MOS. `industries/internet_platforms/UBER/`, doc https://claude.ai/artifact/9iC7MXM54k12Q1zBqj82XJ | 2026-12-22 |
| T6 | ~~NOW~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $57.90 (intrinsic $95.10; close $78.59 after 5:1 split, ~28x normal OE ~$2.9B after stock pay, ~12.3%/yr, needs ~26% fall). Workflow software, revenue +15-20%; price halved on AI seat fears; 2026 deals added $10B goodwill, debt $7.5B; 20c fails on 2023-25; medium-high risk, 35% MOS. `industries/software/NOW/`, doc https://claude.ai/artifact/SnDFdUEA95vRasJX9UnHno | 2026-12-22 |
| T7 | ~~SHOP~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $39.45 (intrinsic $56.36; close $173.65, ~118x OE ~$1.8B, ~-10%/yr). Merchant software and payments; revenue +25-30% (TTM $14.2B), operating profit ~$2.1B, no debt, $10.7B cash and investments; net income distorted by stake gains/losses; medium risk, 30% MOS. Claude Doc pending. `industries/software/SHOP/` | 2026-12-22 |
| T8 | ~~PANW~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $96.67 (intrinsic $148.73; close $493.26, ~136x normal OE ~$3.0B after stock pay, ~-12.8%/yr). Largest cybersecurity company; CyberArk bought mostly in shares (goodwill $22.6B); net cash ~$7.2B; high risk, 35% MOS. Claude Doc pending (daily limit). `industries/software/PANW/` | 2026-12-22 |
| T9 | ~~CRWD~~ | software | see industry | Duet | done | Done 2026-12-22: Too hard (no owner earnings after stock pay; GAAP profit ~0 for years). Reference buy price $16.81 vs close $256.12. Revenue TTM $5.7B (+~20%), cash $5.4B. Claude Doc pending (daily limit). `industries/software/CRWD/` | 2026-12-22 |
| T10 | ~~APP~~ | internet_platforms | see industry | Duet | done | Done 2026-12-22: Watch, buy price $400.35 (intrinsic $667.24; close $496.16, ~33x OE ~$5.0B, ~17%/yr if 25%/yr growth holds, needs ~19% fall). AI ad engine, 78% operating margin, revenue +~45%; buybacks exceed earnings; data-practice questions [Reference]; high risk, 40% MOS. Claude Doc pending. `industries/internet_platforms/APP/`, doc https://claude.ai/artifact/TasbDz4jwBQBv73BgqrjKs | 2026-12-22 |
| T11 | ~~INTC~~ | semiconductors | see industry | Duet | done | Done 2026-12-22: Too hard (losses since 2024, foundry turnaround unpredictable). Reference buy price $9.14 (if owner earnings recover to ~$5B) vs close $59.20. Cash $54B, debt $50B; shares +23% after 2025 stock sales. Claude Doc pending. `industries/semiconductors/INTC/` | 2026-12-22 |
| T12 | ~~DASH~~ | internet_platforms | see industry | Duet | done | Done 2026-12-22: Watch, buy price $90.97 (intrinsic $152; price $175.56, ~49x EV/OE ~$1.5B, ~7%/yr; profitable only since 2024, heavy stock pay). Research: industries/internet_platforms/DASH/, doc https://claude.ai/artifact/9nADfytwRLVU4zAnH31VyE | 2026-12-22 |
| T13 | ~~CDNS~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $106.58 (intrinsic $142.11; close $322.41, ~62x OE ~$1.45B, ~-3.5%/yr). Chip-design software duopoly with Synopsys; ROE 22-34%; 20c passes 2022-25 (~24c) but ~12c per share since 2018; low risk, 25% MOS. Claude Doc pending. `industries/software/CDNS/` | 2026-12-22 |
| T14 | ~~CIEN~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy price $38.55 (intrinsic $67.88; close $293.56, ~87x mid-cycle OE ~$0.5B (EPS ~$3.5), ~-20%/yr). Optical networking at an AI-driven record (FY2026 EPS $5.81 vs $0.58-3.19 FY2019-25); 20c fails before the jump; high risk, 35% MOS. S&P 500 membership not checked. Claude Doc pending. `industries/tech_hardware/CIEN/` | 2026-12-22 |
| T15 | ~~SNOW~~ | software | see industry | Duet | done | Done 2026-12-22: Too hard (reference buy price $69.44 at ~$1.5B future owner earnings; close $296.92). Cloud data platform growing ~30%, but GAAP operating loss ~$1.2B TTM; cash flow positive only before ~$1.6B stock pay. `industries/software/SNOW/` | 2026-12-22 |
| T16 | ~~RBLX~~ | media_entertainment | see industry | Duet | done | Done 2026-12-22: Too hard (reference buy price $30.88 at ~$1.2B future owner earnings; close $78.08). Game platform growing fast but GAAP losses ~$1B a year after stock pay; cash flow lifted by prepaid Robux; child-safety lawsuits. `industries/media_entertainment/RBLX/` | 2026-12-22 |
| T17 | ~~STX~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy price $100.75 (intrinsic $193.29; close $611.68, ~60x mid-cycle OE ~$2.4B (EPS ~$10), ~-18%/yr). Hard-drive duopoly at an AI-driven peak (FY2026 EPS $13.90, TTM $19.04; loss in FY2023); equity was negative after buybacks; high risk, 40% MOS. Claude Doc pending. `industries/tech_hardware/STX/` | 2026-12-22 |
| T18 | ~~ADSK~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $106.95 (intrinsic $165.31; close $215.97, ~29x OE ~$1.7B after stock pay, ~4.3%/yr). Design software standard (AutoCAD, Revit); revenue +~10%; 20c passes (small amount kept); medium risk, 30% MOS. Claude Doc pending. `industries/software/ADSK/`, doc https://claude.ai/artifact/74Y4okkLJMwvdSmp8iP3He | 2026-12-22 |
| T19 | ~~MRVL~~ | semiconductors | see industry | Duet | done | Done 2026-12-22: Watch, buy price $61.78 (intrinsic $95.04; close $174.90, ~61x OE ~$2.6B, ~0.6%/yr). Custom AI and data-center networking chips; TTM revenue $10.5B growing fast; GAAP profit held down by deal amortization; few big customers; 20c n/a; high risk, 35% MOS. Claude Doc pending. `industries/semiconductors/MRVL/` | 2026-12-22 |
| T20 | ~~ROP~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $230.43 (intrinsic $369.13; close $450.68, ~24x OE ~$2.3B, ~7%/yr). Buys niche software businesses; FCF ~$2.4B; ROE 8-10% on $21.6B goodwill; 20c fails (~7-9c); debt $9.7B; medium risk, 25% MOS. Claude Doc pending. `industries/software/ROP/`, doc https://claude.ai/artifact/PjxKnkui3mmMLvu4WUqvFQ | 2026-12-22 |
| T21 | ~~SNPS~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $185.55 (intrinsic $253.38; close $472.57, ~41x OE ~$2.4B after stock pay, ~0.4%/yr). Chip-design software leader; Ansys bought 2025 (~$35B, goodwill $26.8B, debt $10.0B); ROE 3% after the deal; medium risk, 25% MOS. Claude Doc pending. `industries/software/SNPS/`, doc https://claude.ai/artifact/HaGaDtCxY1kQfZGf6AWmD1 | 2026-12-22 |
| T22 | ~~TEL~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy price $112.48 (intrinsic $188.53; close $217.94, ~21x OE ~$3.2B, ~5%/yr). Connector/sensor world leader (cars, factories, AI data centres); ROE 15-26%; pays out ~90% so 20c n/a; medium risk, 30% MOS. Claude Doc pending. `industries/tech_hardware/TEL/`, doc https://claude.ai/artifact/3mFq5aZLkUDdMyFPPiFK27 | 2026-12-22 |
| T23 | ~~FTNT~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $69.83 (intrinsic $99.75; close $195.13, ~61x OE ~$2.3B, ~-3.6%/yr). Firewall leader with own chips, net cash ~$4.8B, EPS ~6x since 2018; price up from $73.55 low; medium risk, 30% MOS. Claude Doc pending. `industries/software/FTNT/` | 2026-12-22 |
| T24 | ~~WDAY~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $79.52 (intrinsic $122.60; close $165.43, ~34x OE ~$1.2B after stock pay, ~2.6%/yr). HR/finance cloud, revenue +12-15%; stock pay ~$1.8B eats most FCF; AI seat risk; medium-high risk, 35% MOS. Claude Doc pending. `industries/software/WDAY/`, doc https://claude.ai/artifact/4D7DHH8NCPnqa2WVMsiKxe | 2026-12-22 |
| T25 | ~~WDC~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy price $63.36 (intrinsic $117.79; close $366.45, ~60x mid-cycle OE ~$2.3B, ~-18.5%/yr). Pure hard-drive maker after the Feb 2025 Sandisk spin; FY2026 profit inflated by ~$5.3B Sandisk-stake gains; FCF $3.5B at the peak; high risk, 40% MOS. Claude Doc pending. `industries/tech_hardware/WDC/` | 2026-12-22 |
| T26 | ~~TTWO~~ | media_entertainment | see industry | Duet | done | Done 2026-12-22: Too hard (losses FY2023-26 after Zynga; next years hinge on GTA VI). Reference buy price $81.30 (if owner earnings reach ~$1.5B) vs close $209.97. Claude Doc pending. `industries/media_entertainment/TTWO/` | 2026-12-22 |
| T27 | ~~GLW~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy price $22.49 (intrinsic $41.82; close $110.73, ~52x OE ~$2.0B, ~-11%/yr). Specialty glass and optical fibre (AI data centres); ROE under 10% 2018-24; capex-heavy; pays out more than it earns so 20c n/a; medium risk, 30% MOS. Claude Doc pending. `industries/tech_hardware/GLW/` | 2026-12-22 |
| T28 | ~~DDOG~~ | software | see industry | Duet | done | Done 2026-12-22: Too hard (owner earnings after stock pay near zero). Reference buy price $32.63 vs close $204.14. Cloud monitoring, revenue +~25%, net cash ~$4.2B. Claude Doc pending. `industries/software/DDOG/` | 2026-12-22 |
| T29 | ~~SNDK~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy price $34.75 (intrinsic $67.63; close $91.85, ~27x mid-cycle OE ~$4B, ~-6%/yr). NAND flash at a record peak (TTM net income $19.4B, P/E ~6x) after three loss years; no debt; high risk, 40% MOS. Claude Doc pending. `industries/tech_hardware/SNDK/` | 2026-12-22 |
| T30 | ~~CRWV~~ | software | see industry | Duet | done | Done 2026-12-22: Too hard (no positive buy price; intrinsic $27.63 at ~$3B OE; close $54.86). AI GPU cloud; $47.5B debt vs $4.0B equity; TTM net loss ~$2.5B; capex >$10B a year. `industries/software/CRWV/` | 2026-12-22 |
| T31 | ~~DELL~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy price $116.55 (intrinsic $241.76; close $355.68, ~27x normal OE ~$9B, ~-3.5%/yr). AI server boom (Q3 FY2027 revenue $54.9B, net income $5.7B; TTM EPS $23.78) on thin hardware margins; equity negative; high risk, 40% MOS. Claude Doc pending. `industries/tech_hardware/DELL/` | 2026-12-22 |
| T32 | ~~HPE~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy price $15.99 (intrinsic $33.69; close $48.46, ~24x OE ~$3.2B, ~-2%/yr). Servers, storage and networking (Juniper bought 2025); ROE ~10%; 20c weak; debt $18.6B; high risk, 35% MOS. Claude Doc pending. `industries/tech_hardware/HPE/` | 2026-12-22 |
| T33 | ~~NET~~ | software | see industry | Duet | done | Done 2026-12-22: Too hard (reference buy price $84.71 at ~$1.5B future owner earnings; close $398.00). Web security and developer cloud growing ~30%, but GAAP losses every year after stock pay; ~50x sales. `industries/software/NET/` | 2026-12-22 |
| T34 | ~~COHR~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy price $86.67 (intrinsic $133.34; close $284.54, ~54x OE ~$1.1B, ~-4.5%/yr). AI optical transceivers, lasers, materials; TTM EPS $4.83 after 3 loss years; capex $1.1B and inventory build left FY26 operating cash ~$80M; 20c n/a; high risk, 35% MOS. Claude Doc pending. `industries/tech_hardware/COHR/` | 2026-12-22 |
| T35 | ~~EBAY~~ | internet_platforms | see industry | Duet | done | Done 2026-12-22: Watch, buy price $31.07 (intrinsic $58.80; close $99.05, ~24x OE ~$2.0B, ~-5%/yr). Mature marketplace, little growth, returns ~all profit via buybacks/dividends; ROE 34-48%; medium risk, 30% MOS. Claude Doc pending. `industries/internet_platforms/EBAY/` | 2026-12-22 |
| T36 | ~~MCHP~~ | semiconductors | see industry | Duet | done | Done 2026-12-22: Watch, buy price $23.11 (intrinsic $44.91; close $64.93, ~27x mid-cycle OE ~$1.6B, ~0%/yr). Microcontrollers; deep inventory bust FY2025-26 (EPS ~0), recovering (TTM $1.32); dividend above earnings; debt $5.5B; high risk, 35% MOS. Claude Doc pending. `industries/semiconductors/MCHP/` | 2026-12-22 |
| T37 | ~~CSGP~~ | internet_platforms | see industry | Duet | done | Done 2026-12-22: Too hard (profit ~0 from open-ended Homes.com spending). Reference buy price $22.00 (if core owner earnings ~$0.8B) vs close $33.13 (~10%/yr in that case). Claude Doc pending. `industries/internet_platforms/CSGP/` | 2026-12-22 |
| T38 | ~~TTD~~ | internet_platforms | see industry | Duet | done | Done 2026-12-22: Watch, buy price $8.51 (intrinsic $14.18; close $15.29, ~19x OE ~$0.32B after stock pay, ~6%/yr). Largest independent ad-buying platform; shares down from $40.90 high as growth slows and Amazon competes; no debt, $1.65B cash; high risk, 40% MOS. Claude Doc pending. `industries/internet_platforms/TTD/`, doc https://claude.ai/artifact/7mTjcSrJn2uoG9pd6sjdGw | 2026-12-22 |
| T39 | ~~CRDO~~ | semiconductors | see industry | Duet | done | Done 2026-12-22: Watch, buy price $60.57 (intrinsic $93.18; close $100.83, ~36x OE ~$520M, ~10%/yr). AI data-center cables and connectivity chips; revenue ~$190M (FY24) to $1.86B TTM; stock down from $309; no debt; few customers; 20c n/a; high risk, 35% MOS. Claude Doc pending. `industries/semiconductors/CRDO/` Annual-report check 12-22: buy $60.57 → $57.22., doc https://claude.ai/artifact/TGxQsGVzJEipqyPpCCvHsf | 2026-12-22 |
| T40 | ~~HUBS~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $91.74 (intrinsic $141.14; close $160.94, ~28x OE ~$250M, ~7.3%/yr). CRM and marketing software for small firms; revenue +18% (TTM $3.6B), thin GAAP profit; stock down from $407 on AI fears; bought back ~10% of shares; no debt; high risk, 35% MOS. Claude Doc pending. `industries/software/HUBS/`, doc https://claude.ai/artifact/Lx2M1usSeR8vG5Vyg4Zrdv | 2026-12-22 |
| T41 | ~~TYL~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $168.23 (intrinsic $243.25; close $404.27, ~38x OE ~$0.48B, ~0.4%/yr). US state/local government software, very sticky, revenue +~10%; ROE 6-12%; 20c mixed (7c since 2018, 28c 2023-25); low risk, 25% MOS. Claude Doc pending. `industries/software/TYL/` | 2026-12-22 |
| T42 | ~~GDDY~~ | software | see industry | Duet | done | Done 2026-12-22: Watch (close), buy price $84.31 (intrinsic $156.00; close $101.27, ~12x OE ~$1.25B after stock pay, ~16%/yr, needs ~17% fall). Largest domain registrar + small-business websites; FCF ~$1.6B; buys back ~10% of shares a year; equity ~0, debt $3.8B; AI site-builder risk; medium risk, 30% MOS. Claude Doc pending. `industries/software/GDDY/`, doc https://claude.ai/artifact/9dma9bGx2kq2xBj3KZoaGL | 2026-12-22 |
| T43 | ~~LYV~~ | media_entertainment | see industry | Duet | done | Done 2026-12-22: Too hard (little profit reaches shareholders after minority partners; antitrust suit to split off Ticketmaster). Reference buy price $8.85 vs close $190.85. Claude Doc pending. `industries/media_entertainment/LYV/` | 2026-12-22 |
| T44 | ~~JBL~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy price $90.60 (intrinsic $192.83; close $311.46, ~30x OE ~$1.2B, ~-5%/yr). Contract electronics maker on ~3% margins, AI data-centre builds lifted TTM EPS to $12.31; shares roughly halved via buybacks; high risk, 35% MOS. Claude Doc pending. `industries/tech_hardware/JBL/` | 2026-12-22 |
| T45 | ~~ON~~ | semiconductors | see industry | Duet | done | Done 2026-12-22: Watch, buy price $29.88 (intrinsic $51.51; close $71.07, ~26x mid-cycle OE ~$1.1B, ~0%/yr). Car power chips and sensors; EV slowdown cut 2025 EPS to $0.29 (TTM $1.72); 20c fails over the cycle; high risk, 35% MOS. Claude Doc pending. `industries/semiconductors/ON/`, doc https://claude.ai/artifact/WCknhiySnosc14Xg8iuhwy | 2026-12-22 |
| T46 | ~~Q~~ | semiconductors | see industry | Duet | done | Done 2026-12-22: Watch, buy price $50.04 (intrinsic $79.04; close $114.50, ~32x OE ~$850M, ~3.6%/yr). DuPont electronics spin-off: chip-making and circuit-board materials; TTM revenue ~$5.5B, growing with AI chips; 20c test n/a (paid ~$4.3B to DuPont at spin); medium risk, 30% MOS. Claude Doc pending. `industries/semiconductors/Q/`, doc https://claude.ai/artifact/A69YiXzQoYvLrHGYw6VNny | 2026-12-22 |
| T47 | ~~HPQ~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy price $12.20 (intrinsic $29.72; close $31.09, ~13x OE ~$2.7B, ~2.3%/yr). PCs and printers; EPS down from $3.26 (FY23) to $2.62 (FY26); pays out ~all earnings; 20c n/a; medium risk, 30% MOS. Claude Doc pending. `industries/tech_hardware/HPQ/` | 2026-12-22 |
| T48 | ~~TRMB~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy price $29.79 (intrinsic $47.00; close $56.29, ~23x OE ~$600M, ~5.4%/yr). Construction, survey and trucking software and GPS gear; EPS flat ~$1.8 since 2019 after big deals; $575M charge Q2 2026; 20c fails (-1.6c); medium risk, 30% MOS. Claude Doc pending. `industries/tech_hardware/TRMB/`, doc https://claude.ai/artifact/MTqLhmuamq8GYMjkZTchJx | 2026-12-22 |
| T49 | ~~NTAP~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy price $97.49 (intrinsic $148.84; close $198.40, ~24x OE ~$1.6B, ~2.2%/yr). Storage systems and cloud storage software; sales rising (Q2 FY27 $2.3B), TTM EPS $7.84; pays out ~all cash; 20c n/a; net cash; medium risk, 30% MOS. Claude Doc pending. `industries/tech_hardware/NTAP/`, doc https://claude.ai/artifact/3b2cpu6RVvm5MaBgBrB8CD | 2026-12-22 |
| T50 | ~~PTC~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $87.13 (intrinsic $124.48; close $196.57, ~32x OE ~$720M after stock pay, ~3.1%/yr). CAD and lifecycle software for manufacturers; FY26 EPS $8.93 includes a one-time gain; 20c passes (54c, inflated by gain); medium risk, 30% MOS. Claude Doc pending. `industries/software/PTC/`, doc https://claude.ai/artifact/Nki69jEd67VSdvANbwui3e | 2026-12-22 |
| T51 | ~~VRSN~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $102.10 (intrinsic $137.71; close $332.69, ~36x OE ~$860M, ~-5%/yr). .com/.net registry monopoly, ~50% margins, pays out everything; growth from allowed price rises; 20c n/a; low risk, 25% MOS. Claude Doc pending. `industries/software/VRSN/` | 2026-12-22 |
| T52 | ~~FFIV~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy price $176.48 (intrinsic $252.12; close $453.54, ~32x OE ~$750M, ~-4%/yr). App traffic and security gear and software; EPS $5.27 to $12.52 FY22-26; no debt; 20c passes (110c); Oct 2025 source-code breach; medium risk, 30% MOS. Claude Doc pending. `industries/tech_hardware/FFIV/` | 2026-12-22 |
| T53 | ~~GEN~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $11.60 (intrinsic $28.39; close $32.26, ~16x OE ~$1.65B, ~4.3%/yr). Norton, Avast, LifeLock consumer security plus MoneyLion; $8.1B debt (~4.5x OE); 20c borderline pass (22c); medium risk, 30% MOS. Claude Doc pending. `industries/software/GEN/` | 2026-12-22 |
| T54 | ~~ZBRA~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy price $112.56 (intrinsic $201.87; close $327.53, ~26x OE ~$700M, ~0%/yr). Scanners, rugged mobile computers, label printers; cyclical (EPS $15.53 in 2021, $5.72 in 2023, TTM $12.39); $2.1B debt due within a year; 20c fails (-34c); medium risk, 30% MOS. Claude Doc pending. `industries/tech_hardware/ZBRA/` | 2026-12-22 |
| T55 | ~~SMCI~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Too hard (reference buy price $5.79 at ~$1.5B cash owner earnings; close $26.45, ~6x TTM EPS ~$4.6). AI servers; operating cash -$6.8B in FY2026 as inventory/receivables grew $9.6B; $5.7B new shares and $4.2B preferred; past accounting problems. `industries/tech_hardware/SMCI/` | 2026-12-22 |
| T56 | ~~AKAM~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $14.50 (intrinsic $36.52; close $119.34, ~38x OE ~$550M, ~-10%/yr). Content delivery, web security and edge cloud; EPS $3.93 (2021) to $2.58 TTM; capex ~$850M a year; 20c n/a/not passed; medium risk, 30% MOS. Claude Doc pending. `industries/software/AKAM/` | 2026-12-22 |
| T57 | ~~SWKS~~ | semiconductors | see industry | Duet | done | Done 2026-12-22: Too hard (reference buy price $25.44 at ~$1.2B rough combined owner earnings; close $79.30). Phone radio chips; Qorvo merger closed (no combined record yet); stand-alone EPS $7.81 (FY22) to $1.14 (FY26). `industries/semiconductors/SWKS/` | 2026-12-22 |
| T58 | ~~MTCH~~ | internet_platforms | see industry | Duet | done | Done 2026-12-22: Watch, buy price $13.77 (intrinsic $31.86; close $43.97, ~17x OE ~$750M after stock pay, ~0.8%/yr). Tinder and Hinge; revenue flat ~$3.5B since 2023; pays out all cash; $3.55B debt; 20c n/a; medium risk, 30% MOS. Claude Doc pending. `industries/internet_platforms/MTCH/` | 2026-12-22 |
| T59 | ~~IT~~ | it_services | see industry | Duet | done | Done 2026-12-22: Watch, buy price $102.63 (intrinsic $184.65; close $170.57, ~13x OE ~$950M, ~8.8%/yr). Research subscriptions; stock down from $500+ on AI fears and slower sales; TTM EPS $14.03; returns all cash via buybacks; 20c n/a; high risk, 35% MOS. Claude Doc pending. `industries/it_services/IT/`, doc https://claude.ai/artifact/KG47P2G782pfPvUJCqpn1w | 2026-12-22 |
| T60 | ~~FSLR~~ | semiconductors | see industry | Duet | done | Done 2026-12-22: Watch, buy price $100.09 (intrinsic $190.58; close $153.15, ~10x OE ~$1.5B, ~7%/yr). US thin-film solar panels; TTM EPS $17.28, no debt; much profit from US manufacturing tax credits that fade after 2029; 20c passes (42c); high risk, 35% MOS. Claude Doc pending. `industries/semiconductors/FSLR/`, doc https://claude.ai/artifact/Xt2jEnrpBdxY5xQG2xS9uR | 2026-12-22 |
| T61 | ~~ENPH~~ | semiconductors | see industry | Duet | done | Done 2026-12-22: Watch, buy price $13.31 (intrinsic $21.49; close $21.87, ~13x mid-cycle OE ~$200M, ~5%/yr). Home solar microinverters and batteries; EPS $3.06 (2023) to $0.66 TTM; net cash; worth ~$2.9B now (S&P 500 membership to check); 20c n/a; high risk, 35% MOS. Claude Doc pending. `industries/semiconductors/ENPH/`, doc https://claude.ai/artifact/6M3YK8THJVTBXqxq6jiamt | 2026-12-22 |
| T62 | ~~TEAM~~ | software | see industry | Duet | done | Done 2026-12-22: Too hard (reference buy price $63.60 at ~$1.0B future owner earnings; close $129.55). Jira and Confluence; GAAP losses every year through FY2026; cash flow positive only before ~$1.5B stock pay. `industries/software/TEAM/` | 2026-12-22 |
| T63 | ~~MDB~~ | software | see industry | Duet | done | Done 2026-12-22: Too hard (reference buy price $132.65 at ~$0.6B future owner earnings; close $277.38). Developer database growing ~20%; GAAP operating profit about zero after stock pay. `industries/software/MDB/` | 2026-12-22 |
| T64 | ~~TWLO~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $59.29 (intrinsic $84.70; close $178.33, ~48x OE ~$550M, ~-8%/yr). Messaging and voice APIs; turned GAAP profitable (TTM operating profit ~$0.4B); TTM EPS $7.95 inflated by ~$1B tax benefit; $3.1B buybacks 2024-25; net cash; medium risk, 30% MOS. Claude Doc pending. `industries/software/TWLO/` | 2026-12-22 |
| T65 | ~~ZS~~ | software | see industry | Duet | done | Done 2026-12-22: Too hard (reference buy price $120.08 at ~$1.0B future owner earnings; close $286.19). Zero trust security growing ~25%; GAAP losses every year after stock pay. `industries/software/ZS/` | 2026-12-22 |
| T66 | ~~MTSI~~ | semiconductors | see industry | Duet | done | Done 2026-12-22: Watch, buy price $75.46 (intrinsic $116.09; close $265.71, ~62x OE ~$320M, ~-6%/yr). Analog and optical chips for data centers, telecom, defense; revenue doubled to ~$1.33B (FY26), EPS $4.31; net cash; tool 20c fails only because FY22 had a tax benefit; high risk, 35% MOS. Claude Doc pending. `industries/semiconductors/MTSI/` | 2026-12-22 |
| T67 | ~~P~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy price $16.51 (intrinsic $25.39; close $137.17, ~157x OE ~$300M, ~-24%/yr). All-flash storage (history matches former Pure Storage, TODO confirm); revenue rising fast (TTM $4.8B) but GAAP operating margin ~7%; no debt; high risk, 35% MOS. Claude Doc pending. `industries/tech_hardware/P/` | 2026-12-22 |
| T68 | ~~LITE~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy price $216.25 (intrinsic $332.69; close $688.78, ~70x OE ~$1.0B, ~-4%/yr). AI data-center lasers and optics; quarterly revenue doubled to $1.26B, 28% operating margin; FY26 loss from a one-time $7.76B charge (likely convertibles, TODO); high risk, 35% MOS. Claude Doc pending. `industries/tech_hardware/LITE/` | 2026-12-22 |
| T69 | ~~OKTA~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $37.86 (intrinsic $54.09; close $224.23, ~96x OE ~$400M, ~-21%/yr). Identity and login software; growth ~11%, GAAP profitable since FY25 (TTM EPS $2.17); no debt; Microsoft Entra competition; medium risk, 30% MOS. Claude Doc pending. `industries/software/OKTA/` | 2026-12-22 |
| T70 | ~~DOCU~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $27.20 (intrinsic $38.85; close $79.60, ~36x OE ~$400M, ~-7%/yr). E-signature; growth ~8%; GAAP EPS $1.81 TTM (FY25 $5.08 was a tax gain); cash flow mostly stock pay added back; no debt; medium risk, 30% MOS. Claude Doc pending. `industries/software/DOCU/` | 2026-12-22 |
| T71 | ~~ZG~~ | internet_platforms | see industry | Duet | done | Done 2026-12-22: Too hard (reference buy price $22.67 at ~$0.4B future owner earnings; close $28.22). Real-estate site; GAAP losses or ~zero profit every year after stock pay; stock down ~60% in a year (cause to check). `industries/internet_platforms/ZG/` | 2026-12-22 |
| T72 | ~~RBRK~~ | software | see industry | Duet | done | Done 2026-12-22: Too hard (reference buy price $49.24 at ~$0.5B future owner earnings; close $139.40). Backup and ransomware recovery software growing ~48%; big GAAP losses, negative equity. `industries/software/RBRK/` | 2026-12-22 |
| T73 | ~~IOT~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $11.35 (intrinsic $17.46; close $42.84, ~111x OE ~$220M, ~-7%/yr). Fleet and equipment sensors plus software; revenue +30% (TTM ~$2.0B); just turned GAAP profitable; no debt; high risk, 35% MOS. Claude Doc pending. `industries/software/IOT/` | 2026-12-22 |
| T74 | ~~SNAP~~ | internet_platforms | see industry | Duet | done | Done 2026-12-22: Too hard (reference buy price $3.56 at ~$0.6B future owner earnings; close $5.81). Snapchat ads; GAAP losses every year after ~$1B stock pay; losses narrowing. `industries/internet_platforms/SNAP/` | 2026-12-22 |
| T75 | ~~SAP~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $125.53 (intrinsic $179.33; ADR close $201.15, ~24x OE ~$9.5B, ~10%/yr). ERP software leader moving to cloud; 2025 net income ~EUR 7.3B, TTM EPS ~$7.85; net cash; EUR figures converted at 1.17; 20c passes (43c); medium risk, 30% MOS. Claude Doc pending. `industries/software/SAP/`, doc https://claude.ai/artifact/3uPZP6UtzAupJi9edCVpWj | 2026-12-22 |
| T76 | ~~ARM~~ | semiconductors | see industry | Duet | done | Done 2026-12-22: Watch, buy price $27.67 (intrinsic $42.57; ADR close $197.20, ~208x OE ~$1.0B, ~-14%/yr). Chip architecture licences and royalties; TTM EPS $0.87; no debt; SoftBank holds most shares; 20c borderline pass (23c); high risk, 35% MOS. Claude Doc pending. `industries/semiconductors/ARM/` | 2026-12-22 |
| T77 | ~~SPOT~~ | media_entertainment | see industry | Duet | done | Done 2026-12-22: Watch, buy price $328.44 (intrinsic $469.20; close $611.14, ~36x OE ~$3.3B, ~8%/yr). Audio streaming; profitable since 2024 (TTM EPS ~$16); ~$11.6B cash and investments, no borrowings; EUR figures converted at 1.17; medium risk, 30% MOS. Claude Doc pending. `industries/media_entertainment/SPOT/`, doc https://claude.ai/artifact/17y7jALrUyG8esLEwphxpW | 2026-12-22 |
| T78 | ~~NTES~~ | media_entertainment | see industry | Duet | done | Done 2026-12-22: Watch (close), buy price $94.90 (intrinsic $158.17; ADR close $107.09, ~9x OE ~$4.9B after ~$26B net cash, ~19.6%/yr, needs ~11% fall). Chinese online games; ~30% net margins; 20c passes (56c); China, VIE and game-rule risk; high risk, 40% MOS. Claude Doc pending. `industries/media_entertainment/NTES/` Annual-report check 12-22: buy $94.90 → $88.90., doc https://claude.ai/artifact/XaDZjELUg5f1YGG4HuhhSL | 2026-12-22 |
| T79 | ~~ASX~~ | semiconductors | see industry | Duet | done | Biggest chip packager; AI capex boom; cyclical, debt rising | 2026-12-22 |
| T80 | ~~INFY~~ | it_services | see industry | Duet | done | Indian IT services; no debt, pays out most profit; AI risk to billable hours, doc https://claude.ai/artifact/3zdQuiYLDEANBbgz2USpsu | 2026-12-22 |
| T81 | ~~NOK~~ | tech_hardware | see industry | Duet | done | Telecom gear + patents; net cash; profit flat-to-down since 2021 | 2026-12-22 |
| T82 | ~~STM~~ | semiconductors | see industry | Duet | done | Auto/industrial chips; profit 4.2B to 0.18B; net cash, doc https://claude.ai/artifact/XESPdzmcMjxwuPFMCKeUgZ | 2026-12-22 |
| T83 | ~~ERIC~~ | tech_hardware | see industry | Duet | done | Mobile network gear; net cash; sales down since 2022; bribery history Annual-report check 12-22: buy $8.23 held., doc https://claude.ai/artifact/JsBAcn7ZuPhkA8eVXXM8MR | 2026-12-22 |
| T84 | ~~UMC~~ | semiconductors | see industry | Duet | done | Mature-node foundry; net cash, high payout; profit halved since 2022, doc https://claude.ai/artifact/6BKwJhQf56i3niUMdvUBcM | 2026-12-22 |
| T85 | ~~NBIS~~ | software | see industry | Duet | done | AI cloud, too young and capital hungry to value | 2026-12-22 |
| T86 | ~~BIDU~~ | internet_platforms | see industry | Duet | done | China search + AI cloud; huge cash pile; ads shrinking Annual-report check 12-22: buy $52.97 → $31.94., doc https://claude.ai/artifact/Rsv4M4Rndmmt94gsXkmZun | 2026-12-22 |
| T87 | ~~GFS~~ | semiconductors | see industry | Duet | done | Mature-node foundry, Mubadala controlled; revenue flat, doc https://claude.ai/artifact/PSgxvcYSDwXobXLNZ7NzLr | 2026-12-22 |
| T88 | ~~CHT~~ | telecom_cable | see industry | Duet | done | Taiwan's top telecom; stable, net cash, pays out all profit |  |
| T89 | ~~VOD~~ | telecom_cable | see industry | Duet | done | European telecom; write-downs, high debt; owner earnings estimated |  |
| T90 | ~~U~~ | software | see industry | Duet | done | Game engine + ads; losses, dilution |  |
| T91 | ~~WIT~~ | it_services | see industry | Duet | done | Indian IT services laggard; flat revenue; net cash, doc https://claude.ai/artifact/6s4KButH6GP53mYoaGEydH |  |
| T92 | ~~RCI~~ | telecom_cable | see industry | Duet | done | Canada wireless + cable; heavy debt after Shaw |  |
| T93 | ~~VIV~~ | telecom_cable | see industry | Duet | done | Brazil's top mobile carrier; low bank debt; pays out profit, doc https://claude.ai/artifact/W78ZLL2yz11NpkJAz7sopy |  |
| T94 | ~~BCE~~ | telecom_cable | see industry | Duet | done | Bell Canada; flat, heavy debt, dividend cut |  |
| T95 | ~~TME~~ | media_entertainment | see industry | Duet | done | (replaced Dec 24 by DD-TME: buy $6.82) China music streaming; profit tripled since 2021; net cash Annual-report check 12-22: buy $9.34 → $10.03., doc https://claude.ai/artifact/MNv6LYyhkC8LKKiMdbHa2Z |  |
| T96 | ~~TU~~ | telecom_cable | see industry | Duet | done | Canada #3 telecom; dividend above free cash; heavy debt |  |
| T97 | ~~TSEM~~ | semiconductors | see industry | Duet | done | Specialty foundry; photonics boom in 2026; net cash, doc https://claude.ai/artifact/R6hZhAp4EMbDKJ6497eSBt |  |
| T98 | ~~MSTR~~ | software | see industry | Duet | done | Bitcoin vehicle, not valued on earnings |  |
| T99 | ~~TIGO~~ | telecom_cable | see industry | Duet | done | LatAm telecom; Atlas-led turnaround; heavy debt |  |
| T100 | ~~ASTS~~ | telecom_cable | see industry | Duet | done | Pre-profit satellite cellular; heavy capex |  |
| T101 | ~~SKM~~ | telecom_cable | see industry | Duet | done | Korea's top carrier; 2025 breach hit; recovering, doc https://claude.ai/artifact/BcMbZftiEKKJsp19nyzc6S |  |
| T102 | ~~TLK~~ | telecom_cable | see industry | Duet | done | Indonesia's state telecom; profit falling, doc https://claude.ai/artifact/96xeED9jhA1rmqxR94QdVU |  |
| T103 | ~~GSAT~~ | telecom_cable | see industry | Duet | done | Satellite operator tied to Apple; losses |  |
| T104 | ~~PCOR~~ | software | see industry | Duet | done | Construction software; losses, stock pay |  |
| T105 | ~~GRAB~~ | internet_platforms | see industry | Duet | done | SE Asia super app; just profitable |  |
| T106 | ~~TIMB~~ | telecom_cable | see industry | Duet | done | Brazil #3 mobile; profit rising; high payout Annual-report check 12-22: buy $15.95 stands (479M ADS confirmed)., doc https://claude.ai/artifact/BByjR16JqgoQ1w6tcYW9ew |  |
| T107 | ~~GTLB~~ | software | see industry | Duet | done | DevOps software; losses, stock pay |  |
| T108 | ~~VSAT~~ | telecom_cable | see industry | Duet | done | Satellite broadband + defense; losses, debt |  |
| T109 | ~~KT~~ | telecom_cable | see industry | Duet | done | Korea #2 telecom; steady, low returns |  |
| T110 | ~~GLBE~~ | internet_platforms | see industry | Duet | skipped | Already queued by the Duet consumer lane (row 92l) |  |
| T111 | ~~LUMN~~ | telecom_cable | see industry | Duet | done | Shrinking legacy telecom; negative equity |  |
| T112 | ~~IREN~~ | software | see industry | Duet | done | Speculative; losses |  |
| T113 | ~~BILI~~ | internet_platforms | see industry | Duet | done | China video community; first profit 2025 |  |
| T114 | ~~NICE~~ | software | see industry | Duet | done | Contact-center software; profitable, no debt; AI threat, doc https://claude.ai/artifact/AkTau2orUyUpoSVtBuZqwz |  |
| T115 | ~~WULF~~ | software | see industry | Duet | done | Speculative; losses |  |
| T116 | ~~LBTYA~~ | telecom_cable | see industry | Duet | done | Complex leveraged cable holding |  |
| T117 | ~~RGTI~~ | tech_hardware | see industry | Duet | done | Speculative; losses |  |
| T118 | ~~SAIL~~ | software | see industry | Duet | done | Software; losses every year |  |
| T119 | ~~S~~ | software | see industry | Duet | done | Software; losses every year |  |
| T120 | ~~VRNS~~ | software | see industry | Duet | done | Software; losses every year |  |
| T121 | ~~GIB~~ | it_services | see industry | Duet | done | Done 2026-12-22: Watch, buy price $48.63 (intrinsic $94.02; price $84.31, 14.0x OE ~$1.46B, ~8%/yr). Steady IT services, buys back ~3% a year; 20c ~17c fails narrowly, doc https://claude.ai/artifact/Jr4oGnyLb9i2GXSoVroV2p |  |
| T122 | ~~NTSK~~ | software | see industry | Duet | done | Done 2026-12-22: Too hard (losses every year, TTM operating loss -$383M, stock pay ~half of revenue; ref buy $6.65 vs $38.89) |  |
| T123 | ~~FROG~~ | software | see industry | Duet | done | Done 2026-12-22: Too hard (losses to 2025, break-even Q3 2026, owner earnings after stock pay near zero; ref buy $14.56 vs $115.78) |  |
| T124 | ~~G~~ | business_services | see industry | Duet | done | Done 2026-12-23: Watch, buy price $30.95 (intrinsic $56.48; price $43.07, 13.5x OE ~$610M, ~12.3%/yr). Process and IT services; AI risk to routine back-office work; 20c ~24c passes. Claude Doc owed (limit), doc https://claude.ai/artifact/FQbAAur8o5sKrwBE15VkFW |  |
| T125 | ~~EXLS~~ | business_services | see industry | Duet | done | Done 2026-12-23: Watch, buy price $23.62 (intrinsic $40.31; price $44.92, 26.1x OE ~$275M, ~5%/yr). Fast-growing analytics and operations services; price assumes years of growth. Claude Doc owed (limit), doc https://claude.ai/artifact/AJ8aPVkVZy74Pr6nuic9Bq |  |
| T126 | ~~LYFT~~ | transportation | see industry | Duet | done | Done 2026-12-23: Too hard (no GAAP operating profit; 2025 profit was a tax benefit; ref buy $7.41 vs $15.56). Claude Doc owed (limit) |  |
| T127 | ~~SUNB~~ | business_services | see industry | Duet | done | Done 2026-12-23: Watch, buy price $20.16 (intrinsic $49.04; price $81.10, 24.1x OE ~$1.75B, ~-2%/yr). Number-two US equipment rental (ex-Ashtead); cyclical, capital heavy; 20c fails (~2c). Claude Doc owed (limit) |  |
| T128 | ~~ARXS~~ | aerospace_defense | see industry | Duet | done | Done 2026-12-23: Too hard (2026 listing built by acquisitions; record too short; ref buy $11.28 vs $55.65). Claude Doc owed (limit) |  |
| T129 | ~~FDXF~~ | transportation | see industry | Duet | done | Done 2026-12-23: Watch, buy price $40.32 (intrinsic $84.38; price $120.42, 20.3x cycle-average OE ~$1.1B, ~0.7%/yr). Largest US LTL carrier, spun from FedEx with $4.4B debt. Claude Doc owed (limit) |  |

## Duet lane: S&P 500 financials and real estate with no deep dive yet (added 2026-12-22)

Murphy asked on 2026-12-22 to keep researching any company not done yet. This lane takes only S&P 500 names in financials and real estate; a separate Duet lane takes S&P 400 and small caps in these sectors. Biggest first (by market value, Webull 2026-12-22). Already in the too hard pile and left out: C, TFC, KEY, MET, PRU, AIG, APO, BEN, IVZ, FIS, GPN, CPAY, XYZ, FDS, CSGP, ARE, BXP. EQR and AVB merged into Vivmark Residential (VMRK, Aug 2026; row 82-47). MKTX was bought by ICE (2026) and is no longer listed.

| Priority | Ticker | Industry | Wind | Owner | Status | Why it is in the queue | Added |
|---|---|---|---|---|---|---|---|
| 82-1 | ~~WELL~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $100.03 (intrinsic $167; price $255.56, EV/OE ~42x, ~5.6%/yr). Senior housing boom, FFO/share +25%, but growth funded by new shares (+63% in 5y) | 2026-12-22 |
| 82-2 | ~~BNY~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-22: Watch, buy price $78.28 (intrinsic $120; price $140.05, 2.4x book, ~5.5%/yr). Largest custodian, ROE rising to 15%, retained test 16c | 2026-12-22 |
| 82-3 | ~~KKR~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-22: Watch, buy price $77.75 (intrinsic $150; price $93.78, 15.8x after-tax ANI, ~15.4%/yr). AUM $804B, fee earnings +27%; insurance + carry cycle; GAAP 20c fails | 2026-12-22 |
| 82-4 | ~~AON~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $138.17 (intrinsic $212; price $319.74, 24.4x EV/OE ~$3.9B, ~7.1%/yr). #2 broker, debt $28B after NFP, equity negative 2022-23 | 2026-12-22 |
| 82-5 | ~~HOOD~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-22: Too hard (unpredictable earnings). Losses 2021-23, profit only since 2024, crypto/options-driven; ~35x TTM EPS | 2026-12-22 |
| 82-6 | ~~DLR~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $70.79 (intrinsic $107; price $172.42, 29x EV/OE ~$3.0B, ~6%/yr). Data centres, AI demand; shares +32% in 5y | 2026-12-22 |
| 82-7 | ~~ALL~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $153.82 (intrinsic $264; price $257.79, 2.0x book, 12.4x normal EPS ~$20.80, ~6.8%/yr). Peak profits now (TTM EPS $44); ROE -5% to 48% in 5y | 2026-12-22 |
| 82-8 | ~~AFL~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $60.21 (intrinsic $86; price $113.91, 1.9x book, ~15.6x normal EPS ~$7.30, ~6.3%/yr). Japan cancer insurer, slow growth, yen risk | 2026-12-22 |
| 82-9 | ~~VTR~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $45.53 (intrinsic $70; price $90.31, 26x EV/OE ~$2.25B, ~8.8%/yr). Senior housing + medical office; GAAP profit near zero, shares +34% since 2021 | 2026-12-22 |
| 82-10 | ~~ARES~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-22: Watch, buy price $91.80 (intrinsic $153; price $131.76, 26x after-tax realized income ~$1.8B, ~15%/yr if 15% growth). Private credit leader; GAAP thin, credit risk | 2026-12-22 |
| 82-11 | ~~STT~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-22: Watch, buy price $88.64 (intrinsic $133; price $155.83, 1.65x common book, ~5.7%/yr). Custodian + SPDR; ROE ~10%, retained test 7-8c fails | 2026-12-22 |
| 82-12 | ~~FITB~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $27.18 (intrinsic $54; price $46.69, 2.1x tangible book $22.01, ~6.3%/yr). Comerica deal (shares +37%), adj ROTCE 20.6%, retained test fails | 2026-12-22 |
| 82-13 | ~~AMP~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-22: Watch, buy price $383.45 (intrinsic $687; price $472.32, 11.4x normal earnings ~$3.7B, ~14.3%/yr). Shares 184M->98M since 2015; market-linked profit | 2026-12-22 |
| 82-14 | ~~CBRE~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $59.97 (intrinsic $112; price $135.37, 24x EV/OE ~$2.0B, ~5.2%/yr). Real estate services; cyclical deal fees, GAAP EPS below 2021 | 2026-12-22 |
| 82-15 | ~~CCI~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $28.08 (intrinsic $46; price $89.96, 22x EV/OE ~$2.4B, ~3.3%/yr). Towers only after fiber sale; slow growth, EchoStar churn, negative equity | 2026-12-22 |
| 82-16 | ~~HIG~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $86.01 (intrinsic $155; price $125.59, 1.79x book, ~10.1%/yr). Small-business insurer, ROE 17% 5y, 20c passes (23c) | 2026-12-22 |
| 82-17 | ~~IRM~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $48.30 (intrinsic $109; price $112.17, 22x EV/OE ~$2.35B, ~8.8%/yr). Records moat + data centres; $18B debt, negative equity | 2026-12-22 |
| 82-18 | ~~WTW~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $203.69 (intrinsic $298; price $348.54, 20x EV/OE ~$1.9B, ~8.8%/yr). Broker + benefits consulting; slower growth than peers | 2026-12-22 |
| 82-19 | ~~RJF~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-22: Watch, buy price $89.26 (intrinsic $148; price $152.81, 2.2x book, ~6.6%/yr). Adviser-led wealth firm, ROE ~19% 5y, retained test fails | 2026-12-22 |
| 82-20 | ~~NTRS~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-22: Watch, buy price $76.49 (intrinsic $119; price $153.96, 2.2x common book, ~2.7%/yr). Wealth + custody; ROE ~13%, retained test fails | 2026-12-22 |
| 82-21 | ~~CINF~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $107.01 (intrinsic $146; price $177.13, 1.68x book, ~7.8%/yr). Agent-sold P&C + stock portfolio; 20c passes (20.7c) | 2026-12-22 |
| 82-22 | ~~MTB~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $134.02 (intrinsic $216; price $188.05, 1.62x tangible book $115.77, ~11.3%/yr). Conservative lender, CRE-heavy; ROTCE ~16.6% | 2026-12-22 |
| 82-23 | ~~WRB~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $47.88 (intrinsic $68; price $72.69, 2.8x book, ~9.7%/yr). Specialty underwriter, ROE 20% 5y, 20c passes (28.6c) | 2026-12-22 |
| 82-24 | ~~HBAN~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $10.21 (intrinsic $18; price $13.34, 1.49x tangible book $8.95, ~13%/yr). Two stock-paid deals; per-share 20c fails | 2026-12-22 |
| 82-25 | ~~VICI~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $13.76 (intrinsic $31; price $23.52, 12.7x EV/OE ~$3.45B, ~12.7%/yr). Casino net leases, 7.8% dividend; Caesars/MGM concentration | 2026-12-22 |
| 82-26 | ~~FISV~~ | payments | neutral | Duet | done | Done 2026-12-22: Too hard (turnaround). Organic revenue flat/down, margin 37%->31%, $6.45B impairment, debt $27B; reference intrinsic ~$41 at flat earnings; price $48.72 | 2026-12-22 |
| 82-27 | ~~COIN~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-22: Too hard (unpredictable earnings). Net income -$2.6B to +$3.6B with crypto cycle, TTM loss, shares +30% since 2021 | 2026-12-22 |
| 82-28 | ~~CFG~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $31.04 (intrinsic $47; price $54.95, 1.58x tangible book $34.74, ~5.7%/yr). ROE ~8% for a decade, retained test fails, gate 3 fails | 2026-12-22 |
| 82-29 | ~~PFG~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $60.90 (intrinsic $130; price $96.58, ~11x normal EPS ~$8.50, ~9.3%/yr). Retirement + benefits; life-insurer risk, GAAP swings | 2026-12-22 |
| 82-30 | ~~RF~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $17.49 (intrinsic $30; price $24.09, ~1.9x tangible book ~$12.60, ~11.7%/yr). Sun Belt deposits; through-cycle ROE ~11-12%, retained test fails | 2026-12-22 |
| 82-31 | ~~SBAC~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $69.63 (intrinsic $142; price $188.45, 18x EV/OE ~$1.77B, ~7.6%/yr). Towers US+LatAm; $12.9B debt, 4% growth | 2026-12-22 |
| 82-32 | ~~ESS~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $100.79 (intrinsic $165; price $271.48, 21x EV/OE ~$1.15B, ~5%/yr). West Coast apartments, low supply | 2026-12-22 |
| 82-33 | ~~KIM~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $9.76 (intrinsic $19; price $24.46, 17.3x EV/OE ~$1.42B, ~6.9%/yr). Grocery-anchored centres, 3% growth | 2026-12-22 |
| 82-34 | ~~HST~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $9.98 (intrinsic $21; price $23.85, 16.3x EV/OE ~$1.25B, ~4%/yr). Luxury hotels, low debt, cyclical | 2026-12-22 |
| 82-35 | ~~INVH~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $10.96 (intrinsic $21; price $27.12, 18.4x EV/OE ~$1.35B, ~7.7%/yr). Single-family rentals; FTC 2024 fee settlement | 2026-12-22 |
| 82-36 | ~~AIZ~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $170.21 (intrinsic $262; price $300.49, 2.47x book, ~5.8%/yr). Device protection/warranties; customer concentration | 2026-12-22 |
| 82-37 | ~~EG~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $300.09 (intrinsic $512; price $391.17, 1.03x book, ~13.2%/yr). Reinsurer; reserve charges 2024-25, cat risk; 20c passes | 2026-12-22 |
| 82-38 | ~~DOC~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $2.69 (intrinsic $12; price $20.34, 17.9x EV/OE ~$1.45B, ~4%/yr). Medical office + lab glut; debt + $2.9B minority interest | 2026-12-22 |
| 82-39 | ~~MAA~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $56.21 (intrinsic $96; price $118.34, 17.4x EV/OE ~$1.13B, ~8.4%/yr). Sun Belt apartments, supply wave easing | 2026-12-22 |
| 82-40 | ~~WY~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $9.35 (intrinsic $18; price $18.72, 15x mid-cycle OE ~$1.25B, ~8.5%/yr). Timberland + mills, lumber near lows | 2026-12-22 |
| 82-41 | ~~ERIE~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $156.60 (intrinsic $209; price $256.55, 23x EV/OE ~$540M, ~8.3%/yr). 25% fee on Erie Exchange, ROE ~28%, 20c passes; family control | 2026-12-22 |
| 82-42 | ~~REG~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $30.78 (intrinsic $53; price $72.555, 19.2x EV/OE ~$0.97B, ~6.6%/yr). Grocery centres in wealthy suburbs, low debt | 2026-12-22 |
| 82-43 | ~~UDR~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $9.68 (intrinsic $21; price $37.19, 21x EV/OE ~$0.88B, ~3.8%/yr). Apartments coastal + Sun Belt | 2026-12-22 |
| 82-44 | ~~GL~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $104.05 (intrinsic $183; price $140.37, 1.6x book, ~9.4x EPS, ~12.2%/yr). DOJ/SEC probes closed 2025; agent-practice risk | 2026-12-22 |
| 82-45 | ~~CPT~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $38.44 (intrinsic $68; price $97.73, 19.4x EV/OE ~$0.74B, ~5.9%/yr). Sun Belt apartments, low debt | 2026-12-22 |
| 82-46 | ~~FRT~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $41.14 (intrinsic $80; price $108.10, 18.7x EV/OE ~$0.78B, ~7.2%/yr). Best suburban retail sites, low debt | 2026-12-22 |
| 82-47 | ~~VMRK~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $27.73 (intrinsic $44; price $66.335, 20.3x EV/OE ~$3.4B, ~5.8%/yr). EQR + AvalonBay merged Aug 2026 | 2026-12-22 |

## Duet lane: S&P 400 and small cap industrials, materials, energy and utilities with no deep dive yet (added 2026-12-22)

Murphy asked on 2026-12-22 to keep researching any company not done yet, ten lanes at once. This lane takes mid and small caps in Industrials, Materials, Energy and Utilities (the IM- rows take the S&P 500 names). List: every company in these industry folders of `data/company_industries.csv` with no folder under `industries/`, no queue row and no too hard entry, US filer, profitable last year, public float at least $1.5B; biggest public float first. Names that belong to other sectors (IT services, distributors of food or electronics, fintech, consumer brands) are left to their lanes.

Added 2026-12-22 evening (IMS-162 onward): foreign companies listed in the US in the same four sectors, worth about $1-15B (Webull market value 2026-12-22), biggest first; over $15B is left to the large lane (YPF is IM-124, CNH is already Too hard). Changed later on 2026-12-22: the large lane takes foreign names worth $8-15B, so rows above $8B not yet started are marked moved (EMBJ was already done here). Left out: loss-makers and pre-revenue miners (NXE, DNN, NG, LAC), companies under $1B (EDN, SID, BAK, AZUL), BEPC (same company as BEP) and banks. After these come profitable US companies under $1B in the same sectors.

Added 2026-12-22 late evening (IMS-222 onward): profitable US companies in the same sectors that the first pass left out because their public float was under $1.5B, worth about $0.35-5.5B (Webull market value 2026-12-22), biggest first. Left out: loss-makers on Webull TTM (CRGY, COHU, HOS, NBR, RES, MBC, BV, PUMP, SMC, KOP, VTS, GRNT, HNRG, SRTA, BXC, ASIX, HDSN), names under ~$0.3B (ORN, RNGR, TG), and names that belong to other sectors' lanes (VECO semiconductor tools, CRCT consumer crafts, MLAB life science tools, TACO a blank-check company). ACCO and QUAD stay in the tech lane's rows.

| Priority | Ticker | Industry | Wind | Owner | Status | Why it is in the queue | Added |
|---|---|---|---|---|---|---|---|
| IMS-001 | ~~AMRZ~~ | materials | headwind | Duet | done | Done 2026-12-22: Watch, buy price $17.19 (price $43.34, ~3%/yr) | 2026-12-22 |
| IMS-002 | ~~RBA~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $37.06 (price $90.56, ~3.6%/yr) | 2026-12-22 |
| IMS-003 | ~~MPLX~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $27.67 (price $57.79, ~8%/yr mostly distributions) Filing check 12-22: buy $27.67 → $27.67. | 2026-12-22 |
| IMS-004 | ~~CW~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $209.61 (price $509.75, ~1%/yr) | 2026-12-22 |
| IMS-005 | ~~CRS~~ | materials | headwind | Duet | done | Done 2026-12-22: Watch, buy price $78.25 (price $319.48, peak-cycle profit) | 2026-12-22 |
| IMS-006 | ~~XPO~~ | transportation | neutral | Duet | done | Done 2026-12-22: Watch, buy price $48.28 (price $188.44, negative return) | 2026-12-22 |
| IMS-007 | ~~APG~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $16.07 (price $45.96, ~0%/yr) | 2026-12-22 |
| IMS-008 | ~~ITT~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $76.22 (price $229.67, ~0%/yr) | 2026-12-22 |
| IMS-009 | ~~RBC~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $191.03 (price $529.38, negative return) | 2026-12-22 |
| IMS-010 | ~~ATI~~ | materials | headwind | Duet | done | Done 2026-12-22: Watch, buy price $26.73 (price $216.01, peak-cycle profit) | 2026-12-22 |
| IMS-011 | ~~AR~~ | energy | neutral | Duet | done | Skipped 2026-12-22: already Too hard in the energy industry study (one commodity, erratic profit: losses 2019-21, EPS $5.69 2022 then $0.19 2024); no deep dive | 2026-12-22 |
| IMS-012 | ~~RGLD~~ | materials | headwind | Duet | done | Done 2026-12-22: Watch, buy price $71.99 (price $256.34, mid-cycle gold) | 2026-12-22 |
| IMS-013 | ~~NVT~~ | electrical_equipment | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $54.56 (price $121.46, ~2%/yr) | 2026-12-22 |
| IMS-014 | ~~BAH~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $38.63 (price $107.32, ~1%/yr) Filing check 12-22: buy $38.63 → $36.15. | 2026-12-22 |
| IMS-015 | ~~DTM~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $26.02 (price $124.10, negative return) | 2026-12-22 |
| IMS-016 | ~~ACM~~ | business_services | neutral | Duet | done | Skipped 2026-12-22: already Too hard in the building_construction industry study; no deep dive | 2026-12-22 |
| IMS-017 | ~~WMS~~ | building_construction | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $54.61 (price $113.68, ~6%/yr) | 2026-12-22 |
| IMS-018 | ~~PR~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $10.70 (price $19.99, ~6.5%/yr) | 2026-12-22 |
| IMS-019 | ~~WTRG~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $16.12 (price $45.92, ~5%/yr) | 2026-12-22 |
| IMS-020 | ~~FTI~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $28.38 (price $61.24, ~1%/yr) | 2026-12-22 |
| IMS-021 | ~~OVV~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $29.32 (price $56.24, ~6.6%/yr) | 2026-12-22 |
| IMS-022 | ~~RRC~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (same profile as AR/CNX in the energy study: 10y ROE 2%, worst -42%); added to too_hard.md | 2026-12-22 |
| IMS-023 | ~~CR~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $87.95 (price $227.12, negative return) | 2026-12-22 |
| IMS-024 | ~~MOG-A~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $123.60 (price $339.58, negative return) | 2026-12-22 |
| IMS-025 | ~~SCCO~~ | materials | headwind | Duet | done | Done 2026-12-22: Watch, buy price $30.93 (price $142.96, mid-cycle copper) | 2026-12-22 |
| IMS-026 | ~~TTC~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $43.90 (price $90.77, ~2.5%/yr) | 2026-12-22 |
| IMS-027 | ~~OGE~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $19.08 (price $49.73, ~4.9%/yr) | 2026-12-22 |
| IMS-028 | ~~AYI~~ | electrical_equipment | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $213.74 (price $313.27, ~10.3%/yr) Filing check 12-22: buy $213.74 → $205.68. Stock pay fix 12-22: buy $205.68 → $220.08. | 2026-12-22 |
| IMS-029 | ~~NFG~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $43.49 (price $68.63, ~8.8%/yr) Filing check 12-22: buy $43.49 → $43.49. | 2026-12-22 |
| IMS-030 | ~~PAA~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $5.01 (price $24.01, ~4.7%/yr) | 2026-12-22 |
| IMS-031 | ~~WES~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $18.36 (price $41.90, ~7.9%/yr) Filing check 12-22: buy $18.36 → $18.36. | 2026-12-22 |
| IMS-032 | ~~LOAR~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $31.72 (price $80.80, ~-1.4%/yr) | 2026-12-22 |
| IMS-033 | ~~CMC~~ | materials | headwind | Duet | done | Done 2026-12-22: Watch, buy price $22.70 (price $58.21, ~5.2%/yr mid-cycle) | 2026-12-22 |
| IMS-034 | ~~UGI~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $20.67 (price $31.53, ~9.3%/yr) Filing check 12-22: buy $20.67 → $20.67. | 2026-12-22 |
| IMS-035 | ~~TTEK~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $19.08 (price $34.23, ~6.8%/yr) | 2026-12-22 |
| IMS-036 | ~~DINO~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $52.18 (price $87.28, ~6.9%/yr mid-cycle) Filing check 12-22: buy $52.18 → $52.49. | 2026-12-22 |
| IMS-037 | ~~SPXC~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $78.33 (price $159.58, ~5.6%/yr) | 2026-12-22 |
| IMS-038 | ~~ESAB~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $25.62 (price $76.99, ~3.6%/yr) | 2026-12-22 |
| IMS-039 | ~~DY~~ | building_construction | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $84.68 (price $181.07, ~6.6%/yr) Filing check 12-22: buy $84.68 → $76.80. | 2026-12-22 |
| IMS-040 | ~~AXTA~~ | materials | headwind | Duet | done | Done 2026-12-22: Watch, buy price $17.42 (price $37.24, ~5.5%/yr; AkzoNobel merger pending) | 2026-12-22 |
| IMS-041 | ~~AAL~~ | transportation | neutral | Duet | done | Skipped 2026-12-22: already Too hard in the transportation industry study (airlines: operating margin -41% to -73% in 2020, unpredictable); no deep dive | 2026-12-22 |
| IMS-042 | ~~CWST~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy $18.60 vs $95.28, ~-1.6%/yr (revisited; was too hard) | 2026-12-22 |
| IMS-043 | ~~BMI~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $65.51 (price $159.22, ~2.3%/yr) | 2026-12-22 |
| IMS-044 | ~~KNX~~ | transportation | neutral | Duet | done | Skipped 2026-12-22: already Too hard in the transportation industry study (truckload: ROE near zero in 2025, commodity pricing); no deep dive | 2026-12-22 |
| IMS-045 | ~~WTS~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $184.56 (price $349.15, ~4.8%/yr) | 2026-12-22 |
| IMS-046 | ~~AMTM~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $13.63 (price $25.04, ~9.1%/yr) Filing check 12-22: buy $13.63 → $13.63. | 2026-12-22 |
| IMS-047 | ~~SSD~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $101.18 (price $181.94, ~4.8%/yr) | 2026-12-22 |
| IMS-048 | ~~VMI~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $227.54 (price $407.67, ~6.8%/yr) Stock pay fix 12-22: buy $227.54 → $239.10. Filing check 12-22: buy $239.10 → $239.10. Filing check 12-22: buy $239.10 → $234.35. | 2026-12-22 |
| IMS-049 | ~~AM~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $5.01 (price $20.98, ~-2%/yr) | 2026-12-22 |
| IMS-050 | ~~R~~ | transportation | neutral | Duet | done | Done 2026-12-22: Watch, buy price $96.85 (price $270.63, ~0.7%/yr) | 2026-12-22 |
| IMS-051 | ~~KEX~~ | transportation | neutral | Duet | done | Done 2026-12-22: Watch, buy price $36.15 (price $125.84, ~-3%/yr) | 2026-12-22 |
| IMS-052 | ~~GPK~~ | materials | headwind | Duet | done | Done 2026-12-22: Too hard (leverage; debt $5.5B vs ~$3.0B market value, EPS $0.25 TTM) | 2026-12-22 |
| IMS-053 | ~~ZWS~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $24.65 (price $45.16, ~3.8%/yr) | 2026-12-22 |
| IMS-054 | ~~ITRI~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $47.25 (price $100.95, ~1.7%/yr) Filing check 12-22: buy $47.25 → $46.32. | 2026-12-22 |
| IMS-055 | ~~TXNM~~ | utilities | tailwind | Duet | done | Skipped 2026-12-22: being bought for cash by Blackstone Infrastructure ($61.25 a share, agreed May 2025 [Reference]); price $59.22 sits just under the deal price, 52-week range $54.84-$59.59; no deep dive | 2026-12-22 |
| IMS-056 | ~~TREX~~ | building_construction | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $23.16 (price $48.55, ~2.0%/yr) | 2026-12-22 |
| IMS-057 | ~~GTES~~ | industrial_machinery | tailwind | Duet | done | Skipped 2026-12-22: already Too hard in the industrial_machinery industry study; no deep dive | 2026-12-22 |
| IMS-058 | ~~ALK~~ | transportation | neutral | Duet | done | Skipped 2026-12-22: already Too hard in the transportation industry study (airlines: operating margin -41% to -73% in 2020, unpredictable); no deep dive | 2026-12-22 |
| IMS-059 | ~~CDE~~ | materials | headwind | Duet | done | Done 2026-12-22: Too hard: gold/silver miner, losses 2021-23 (as in the materials study); no deep dive | 2026-12-22 |
| IMS-060 | ~~CHRD~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $66.51 (price $121.99, ~5.3%/yr mid-cycle) | 2026-12-22 |
| IMS-061 | ~~MTDR~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $1.28 (price $43.87, ~2.4%/yr) | 2026-12-22 |
| IMS-062 | ~~UFPI~~ | building_construction | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $56.88 (price $71.27, ~13.1%/yr mid-cycle) Filing check 12-22: buy $56.88 → $54.49. Stock pay fix 12-22: buy $54.49 → $60.61. | 2026-12-22 |
| IMS-063 | ~~GXO~~ | transportation | neutral | Duet | done | Done 2026-12-22: Watch, buy price $12.01 (price $56.15, ~-4%/yr) | 2026-12-22 |
| IMS-064 | ~~FLS~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $39.88 (price $82.75, ~3.7%/yr) | 2026-12-22 |
| IMS-065 | ~~VNT~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $19.93 (price $42.95, ~4.7%/yr) | 2026-12-22 |
| IMS-066 | ~~SWX~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $22.43 (price $81.73, ~3.9%/yr) | 2026-12-22 |
| IMS-067 | ~~ROAD~~ | building_construction | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $19.57 (price $74.23, ~0.3%/yr) | 2026-12-22 |
| IMS-068 | ~~CGNX~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $18.86 (price $50.24, ~0.8%/yr) | 2026-12-22 |
| IMS-069 | ~~ORA~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $8.86 (price $91.14, ~-1.7%/yr) | 2026-12-22 |
| IMS-070 | ~~HESM~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $12.47 (price $30.10, ~7.4%/yr) Filing check 12-22: buy $12.47 → $12.47. Filing check 12-22: buy $12.47 → $12.47. | 2026-12-22 |
| IMS-071 | ~~AAON~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $47.15 (price $89.34, ~5.7%/yr) | 2026-12-22 |
| IMS-072 | ~~MIR~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $4.94 (price $20.43, ~-6.5%/yr) | 2026-12-22 |
| IMS-073 | ~~LSTR~~ | transportation | neutral | Duet | done | Done 2026-12-22: Watch, buy price $81.69 (price $147.28, ~5.8%/yr) | 2026-12-22 |
| IMS-074 | ~~KNF~~ | materials | headwind | Duet | done | Done 2026-12-22: Watch, buy price $17.63 (price $51.56, ~5.5%/yr) | 2026-12-22 |
| IMS-075 | ~~NOV~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $6.72 (price $17.64, ~1.5%/yr) | 2026-12-22 |
| IMS-076 | ~~HXL~~ | materials | headwind | Duet | done | Done 2026-12-22: Watch, buy price $33.86 (price $81.22, ~2.7%/yr) | 2026-12-22 |
| IMS-077 | ~~TKR~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $52.64 (price $108.13, ~6.3%/yr) Filing check 12-22: buy $52.64 → $52.29. Stock pay fix 12-22: buy $52.29 → $56.51. | 2026-12-22 |
| IMS-078 | ~~SARO~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $14.16 (price $29.23, ~5.7%/yr) | 2026-12-22 |
| IMS-079 | ~~POR~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $19.18 (price $43.66, ~7.8%/yr) Filing check 12-22: buy $19.18 → $19.18. | 2026-12-22 |
| IMS-080 | ~~SR~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $27.41 (price $78.92, ~4.6%/yr) | 2026-12-22 |
| IMS-081 | ~~ST~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $16.98 (price $37.70, ~5.3%/yr) | 2026-12-22 |
| IMS-082 | ~~HRI~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard (leverage after H&E deal; price $149.29) | 2026-12-22 |
| IMS-083 | ~~ADT~~ | business_services | neutral | Duet | done | Skipped 2026-12-22: price jumped from ~$6.90 to ~$9.86 in the week of 30 Oct 2026 and has sat at $9.87-$9.98 since on heavy volume, which looks like a pending cash takeover near $10 a share [Inference; no deal news found in Webull's feed]; little upside left, check again if a deal fails | 2026-12-22 |
| IMS-084 | ~~AROC~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $8.30 (price $27.93, ~3.6%/yr) | 2026-12-22 |
| IMS-085 | ~~PRIM~~ | building_construction | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $30.96 (price $74.47, ~2.9%/yr) | 2026-12-22 |
| IMS-086 | ~~OGS~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $31.39 (price $84.06, ~4.0%/yr) | 2026-12-22 |
| IMS-087 | ~~SKYW~~ | transportation | neutral | Duet | done | Done 2026-12-22: Watch, buy price $22.21 (price $79.63, ~4.4%/yr through-cycle, ~8-9% on today's profit) | 2026-12-22 |
| IMS-088 | ~~ENS~~ | electrical_equipment | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $81.09 (price $136.43, ~8.3%/yr) Filing check 12-22: buy $81.09 → $76.85. | 2026-12-22 |
| IMS-089 | ~~SXT~~ | materials | headwind | Duet | done | Done 2026-12-22: Watch, buy price $41.20 (price $125.11, ~-2%/yr) | 2026-12-22 |
| IMS-090 | ~~MGY~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $7.65 (price $21.82, ~1.6%/yr; Q3 2026 deal to re-check) | 2026-12-22 |
| IMS-091 | ~~HZN~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $24.60 (price $76.32, ~2.8%/yr; appears to be merged Black Hills + NorthWestern) | 2026-12-22 |
| IMS-092 | ~~VRRM~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard (Avis contract repriced, CEO and CFO left, price $1.60; reference 20%/yr price $2.35 not relied on) | 2026-12-22 |
| IMS-093 | ~~CSW~~ | materials | headwind | Duet | done | Done 2026-12-22: Watch, buy price $156.12 (price $283.88, ~7.9%/yr) Stock pay fix 12-22: buy $156.12 → $168.59. Filing check 12-22: buy $168.59 → $168.59. | 2026-12-22 |
| IMS-094 | ~~NPO~~ | materials | headwind | Duet | done | Done 2026-12-22: Watch, buy price $134.07 (price $271.73, ~3%/yr) | 2026-12-22 |
| IMS-095 | ~~FELE~~ | electrical_equipment | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $54.14 (price $99.78, ~5%/yr) | 2026-12-22 |
| IMS-096 | ~~HL~~ | materials | headwind | Duet | done | Done 2026-12-22: Too hard: silver/gold miner, losses 2020, 2022-23 (as in the materials study); no deep dive | 2026-12-22 |
| IMS-097 | ~~ESI~~ | materials | headwind | Duet | done | Done 2026-12-22: Watch, buy price $13.52 (price $32.77, ~2.6%/yr) | 2026-12-22 |
| IMS-098 | ~~CBT~~ | materials | headwind | Duet | done | Done 2026-12-22: Watch, buy price $28.12 (price $62.87, ~4%/yr) | 2026-12-22 |
| IMS-099 | ~~CRC~~ | energy | neutral | Duet | done | Skipped 2026-12-22: already Too hard in the energy industry study (one commodity, erratic profit); no deep dive | 2026-12-22 |
| IMS-100 | ~~BCO~~ | transportation | neutral | Duet | done | Done 2026-12-22: Watch, buy price $20.62 (price $125.16, ~1%/yr) | 2026-12-22 |
| IMS-101 | ~~KAI~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $155.15 (price $275.55, ~6%/yr) Filing check 12-22: buy $155.15 → $155.15. | 2026-12-22 |
| IMS-102 | ~~BRC~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $42.82 (price $76.66, ~9.5%/yr) Stock pay fix 12-22: buy $42.82 → $47.79. Filing check 12-22: buy $47.79 → $46.08. | 2026-12-22 |
| IMS-103 | ~~CNX~~ | energy | neutral | Duet | done | Skipped 2026-12-22: already Too hard in the energy industry study (one commodity, erratic profit); no deep dive | 2026-12-22 |
| IMS-104 | ~~DRS~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $17.11 (price $38.41, ~1%/yr) | 2026-12-22 |
| IMS-105 | ~~NE~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: offshore driller, 2020 bankruptcy, profit swings with day rates; no deep dive | 2026-12-22 |
| IMS-106 | ~~MDU~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $5.70 (price $18.14, ~5%/yr) | 2026-12-22 |
| IMS-107 | ~~UNF~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: Cintas takeover (~$328/share) hangs on FTC; ~25x standalone; no deep dive | 2026-12-22 |
| IMS-108 | ~~AZZ~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $69.77 (price $126.71, ~7%/yr) Stock pay fix 12-22: buy $69.77 → $74.24. Filing check 12-22: buy $74.24 → $73.18. | 2026-12-22 |
| IMS-109 | ~~GEO~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: detention demand set by federal policy; ~21x at peak; no deep dive | 2026-12-22 |
| IMS-110 | ~~AIR~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $50.96 (price $111.90, ~2.4%/yr) | 2026-12-22 |
| IMS-111 | ~~MGEE~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $33.02 (price $74.73, ~4.8%/yr) | 2026-12-22 |
| IMS-112 | ~~BCC~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $43.76 (price $54.82, ~14%/yr at mid-cycle; below book) Filing check 12-22: buy $43.76 → $42.14. Stock pay fix 12-22: buy $42.14 → $45.06. | 2026-12-22 |
| IMS-113 | ~~LEU~~ | materials | headwind | Duet | done | Done 2026-12-22: Too hard: uranium enrichment reseller and plant build, depends on waivers and government funding; no deep dive | 2026-12-22 |
| IMS-114 | ~~WDFC~~ | materials | headwind | Duet | done | Done 2026-12-22: Watch, buy price $83.67 (price $228.13, ~-2%/yr) | 2026-12-22 |
| IMS-115 | ~~GPOR~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: gas producer, bankruptcy 2020-21, loss in 2024; no deep dive | 2026-12-22 |
| IMS-116 | ~~AVA~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $16.68 (price $35.68, ~8%/yr mostly dividend) Filing check 12-22: buy $16.68 → $16.68. | 2026-12-22 |
| IMS-117 | ~~FUL~~ | materials | headwind | Duet | done | Done 2026-12-22: Watch, buy price $19.60 (price $46.79, ~9.6%/yr) Filing check 12-22: buy $19.60 → $19.60. Stock pay fix 12-22: buy $19.60 → $23.01. | 2026-12-22 |
| IMS-118 | ~~WHD~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $32.04 (price $57.04, ~2.3%/yr) | 2026-12-22 |
| IMS-119 | ~~AVNT~~ | materials | headwind | Duet | done | Done 2026-12-22: Watch, buy price $17.92 (price $41.37, ~5%/yr) | 2026-12-22 |
| IMS-120 | ~~HAYW~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $8.14 (price $14.92, ~7%/yr) Stock pay fix 12-22: buy $8.14 → $8.88. Filing check 12-22: buy $8.88 → $8.88. | 2026-12-22 |
| IMS-121 | ~~AGX~~ | building_construction | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $156.91 (price $380.25, ~-5%/yr) | 2026-12-22 |
| IMS-122 | ~~CPK~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $46.26 (price $130.94, ~4.5%/yr) | 2026-12-22 |
| IMS-123 | ~~BDC~~ | materials | headwind | Duet | done | Done 2026-12-22: Watch, buy price $44.01 (price $105.56, ~8.7%/yr; Ruckus deal) Stock pay fix 12-22: buy $44.01 → $50.85. | 2026-12-22 |
| IMS-124 | ~~ARLP~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: coal miner, loss 2020, profit swings; no deep dive | 2026-12-22 |
| IMS-125 | ~~WFRD~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy $35.00 vs $82.47, ~1%/yr (revisited 2026-12-22; was too hard) | 2026-12-22 |
| IMS-126 | ~~NOG~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: oil and gas stakes, losses 2020 and TTM, write-downs; no deep dive | 2026-12-22 |
| IMS-127 | ~~CXT~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $24.35 (price $52.61, ~5.5%/yr) | 2026-12-22 |
| IMS-128 | ~~KRMN~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-22: Too hard: 2025 listing, short record, ~100x earnings; no deep dive | 2026-12-22 |
| IMS-129 | ~~VSEC~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $99.51 (price $206.54, ~4%/yr) | 2026-12-22 |
| IMS-130 | ~~HUBG~~ | transportation | neutral | Duet | done | Done 2026-12-22: Skipped: already Too hard in the transportation study (restated 2023-24 reports, Nasdaq notice); no deep dive | 2026-12-22 |
| IMS-131 | ~~MYRG~~ | building_construction | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $112.52 (price $315.02, ~-4%/yr) | 2026-12-22 |
| IMS-132 | ~~MUR~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: oil producer, losses 2020-21, profit falling; no deep dive | 2026-12-22 |
| IMS-133 | ~~ABM~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $19.51 (price $52.30, ~4.7%/yr) | 2026-12-22 |
| IMS-134 | ~~BSM~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $5.43 (price $13.02, ~2%/yr) | 2026-12-22 |
| IMS-135 | ~~ALG~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $97.98 (price $144.15, ~10%/yr) Filing check 12-22: buy $97.98 → $92.55. Stock pay fix 12-22: buy $92.55 → $98.75. | 2026-12-22 |
| IMS-136 | ~~CXW~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: detention demand set by federal policy (as GEO); no deep dive | 2026-12-22 |
| IMS-137 | ~~CQP~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $20.77 (price $61.13, ~4.6%/yr) | 2026-12-22 |
| IMS-138 | ~~CRK~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: gas producer like AR/CNX/RRC, loss in 2024; no deep dive | 2026-12-22 |
| IMS-139 | ~~ACLS~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $64.51 (price $105.15, ~5%/yr) | 2026-12-22 |
| IMS-140 | ~~TRN~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $12.75 (price $27.40, ~1%/yr) | 2026-12-22 |
| IMS-141 | ~~EFOR~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $18.19 (price $37.51, ~6.6%/yr) Filing check 12-22: buy $18.19 → $18.19. | 2026-12-22 |
| IMS-142 | ~~TDW~~ | transportation | neutral | Duet | done | Done 2026-12-22: Watch, buy $11.72 vs $71.48, ~-10%/yr (revisited; was too hard) | 2026-12-22 |
| IMS-143 | ~~EPAC~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $21.98 (price $34.21, ~6%/yr) Filing check 12-22: buy $21.98 → $19.13. | 2026-12-22 |
| IMS-144 | ~~SLVM~~ | materials | headwind | Duet | done | Done 2026-12-22: Too hard: shrinking paper demand, net debt ~6x owner earnings, 20%-a-year price below zero | 2026-12-22 |
| IMS-145 | ~~SM~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: oil and gas producer, lost $765M in 2020; no deep dive | 2026-12-22 |
| IMS-146 | ~~OII~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: offshore oil services, losses in 2020 and 2021; no deep dive | 2026-12-22 |
| IMS-147 | ~~TGLS~~ | materials | headwind | Duet | done | Done 2026-12-22: Watch, buy price $25.57 (price $55.94, ~2%/yr) | 2026-12-22 |
| IMS-148 | ~~KGS~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $10.76 (price $46.75, ~1%/yr) | 2026-12-22 |
| IMS-149 | ~~LBRT~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: fracking services, losses in 2020 and 2021; no deep dive | 2026-12-22 |
| IMS-150 | ~~CSTM~~ | materials | headwind | Duet | done | Done 2026-12-22: Watch, buy price $4.94 on mid-cycle profit (price $21.48, ~3%/yr) | 2026-12-22 |
| IMS-151 | ~~INSW~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: tanker shipping, ROE -18% to 35% (as in the transportation study); no deep dive | 2026-12-22 |
| IMS-152 | ~~HTO~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $15.92 (price $54.31, ~6.5%/yr) | 2026-12-22 |
| IMS-153 | ~~WOR~~ | materials | headwind | Duet | done | Done 2026-12-22: Watch, buy price $37.73 (price $66.61, ~4%/yr) | 2026-12-22 |
| IMS-154 | ~~ARCB~~ | transportation | neutral | Duet | done | Done 2026-12-22: Skipped: already Too hard in the transportation study (margin 2%, retained test ~0c); no deep dive | 2026-12-22 |
| IMS-155 | ~~GBX~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $20.04 (price $32.17, ~14%/yr at mid-cycle) Filing check 12-22: buy $20.04 → $20.04. | 2026-12-22 |
| IMS-156 | ~~MTRN~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $62.35 (price $214.74, ~-7%/yr) | 2026-12-22 |
| IMS-157 | ~~HNI~~ | building_construction | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $26.91 (price $49.98, ~9%/yr) Stock pay fix 12-22: buy $26.91 → $31.17. Filing check 12-22: buy $31.17 → $27.17. | 2026-12-22 |
| IMS-158 | ~~NWN~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $18.52 (price $47.45, ~5%/yr) | 2026-12-22 |
| IMS-159 | ~~CWT~~ | utilities | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $15.83 (price $47.41, ~5%/yr) | 2026-12-22 |
| IMS-160 | ~~LMB~~ | building_construction | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $30.43 (price $57.80, ~4%/yr) Filing check 12-22: buy $30.43 → $34.67. | 2026-12-22 |
| IMS-161 | ~~GLP~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $6.21 (price $43.42, ~5%/yr) | 2026-12-22 |
| IMS-162 | ~~LTM~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: airline, bankrupt 2020-22, debt and leases ~$9.2B; no deep dive | 2026-12-22 |
| IMS-163 | ~~EMBJ~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $7.40 (price $19.72, ~-2%/yr) | 2026-12-22 |
| IMS-164 | SQM | materials | neutral | Duet | moved | Moved 2026-12-22: worth over $8B, left to the industrials large lane (it takes foreign names worth $8-15B) | 2026-12-22 |
| IMS-165 | PAAS | materials | neutral | Duet | moved | Moved 2026-12-22: worth over $8B, left to the industrials large lane (it takes foreign names worth $8-15B) | 2026-12-22 |
| IMS-166 | PAC | transportation | tailwind | Duet | moved | Moved 2026-12-22: worth over $8B, left to the industrials large lane (it takes foreign names worth $8-15B) | 2026-12-22 |
| IMS-167 | CX | materials | neutral | Duet | moved | Moved 2026-12-22: worth over $8B, left to the industrials large lane (it takes foreign names worth $8-15B) | 2026-12-22 |
| IMS-168 | KEP | utilities | neutral | Duet | moved | Moved 2026-12-22: worth over $8B, left to the industrials large lane (it takes foreign names worth $8-15B) | 2026-12-22 |
| IMS-169 | AGI | materials | neutral | Duet | moved | Moved 2026-12-22: worth over $8B, left to the industrials large lane (it takes foreign names worth $8-15B) | 2026-12-22 |
| IMS-170 | BEP | utilities | tailwind | Duet | moved | Moved 2026-12-22: worth over $8B, left to the industrials large lane (it takes foreign names worth $8-15B) | 2026-12-22 |
| IMS-171 | FRO | transportation | neutral | Duet | moved | Moved 2026-12-22: worth over $8B, left to the industrials large lane (it takes foreign names worth $8-15B) | 2026-12-22 |
| IMS-172 | EQX | materials | neutral | Duet | moved | Moved 2026-12-22: worth over $8B, left to the industrials large lane (it takes foreign names worth $8-15B) | 2026-12-22 |
| IMS-173 | SUZ | materials | neutral | Duet | moved | Moved 2026-12-22: worth over $8B, left to the industrials large lane (it takes foreign names worth $8-15B) | 2026-12-22 |
| IMS-174 | TX | materials | neutral | Duet | moved | Moved 2026-12-22: worth over $8B, left to the industrials large lane (it takes foreign names worth $8-15B) | 2026-12-22 |
| IMS-175 | STN | business_services | tailwind | Duet | moved | Moved 2026-12-22: worth over $8B, left to the industrials large lane (it takes foreign names worth $8-15B) | 2026-12-22 |
| IMS-176 | YMM | transportation | neutral | Duet | moved | Moved 2026-12-22: worth over $8B, left to the industrials large lane (it takes foreign names worth $8-15B) | 2026-12-22 |
| IMS-177 | IAG | materials | neutral | Duet | moved | Moved 2026-12-22: worth over $8B, left to the industrials large lane (it takes foreign names worth $8-15B) | 2026-12-22 |
| IMS-178 | GGB | materials | neutral | Duet | moved | Moved 2026-12-22: worth over $8B, left to the industrials large lane (it takes foreign names worth $8-15B) | 2026-12-22 |
| IMS-179 | HMY | materials | neutral | Duet | moved | Moved 2026-12-22: worth over $8B, left to the industrials large lane (it takes foreign names worth $8-15B) | 2026-12-22 |
| IMS-180 | HBM | materials | neutral | Duet | moved | Moved 2026-12-22: worth over $8B, left to the industrials large lane (it takes foreign names worth $8-15B) | 2026-12-22 |
| IMS-181 | ~~ASR~~ | transportation | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $60.68 (price $249.72, ~2%/yr) | 2026-12-22 |
| IMS-182 | ~~TFII~~ | transportation | neutral | Duet | done | Done 2026-12-22: Watch, buy price $37.68 (price $92.65, ~5%/yr) | 2026-12-22 |
| IMS-183 | ~~EGO~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: gold miner, losses 2021-22; no deep dive | 2026-12-22 |
| IMS-184 | ~~SSL~~ | materials | headwind | Duet | done | Done 2026-12-22: Too hard: Sasol, ZAR 44B loss FY2024, commodity and rand swings; no deep dive | 2026-12-22 |
| IMS-185 | ~~OR~~ | materials | neutral | Duet | done | Done 2026-12-22: Watch, buy price $12.87 (price $34.45, ~2%/yr) | 2026-12-22 |
| IMS-186 | ~~CPA~~ | transportation | neutral | Duet | done | Done 2026-12-22: Watch, buy price $86.83 (price $156.43, ~8%/yr) Filing check 12-22: buy $86.83 → $86.83. Stock pay fix 12-22: buy $86.83 → $88.95. | 2026-12-22 |
| IMS-187 | ~~BTG~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: gold miner, $630M loss 2024, Mali disputes; no deep dive | 2026-12-22 |
| IMS-188 | ~~TFPM~~ | materials | neutral | Duet | done | Done 2026-12-22: Watch, buy price $11.94 (price $30.48, ~4%/yr) | 2026-12-22 |
| IMS-189 | ~~UGP~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $2.15 (price $5.67, ~5%/yr) | 2026-12-22 |
| IMS-190 | ~~ENIC~~ | utilities | neutral | Duet | done | Done 2026-12-22: Watch, buy price $2.39 (price $4.23, ~7%/yr) Filing check 12-22: buy $2.39 → $2.39. | 2026-12-22 |
| IMS-191 | ~~VIST~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: Argentine shale oil, loss 2020; no deep dive | 2026-12-22 |
| IMS-192 | ~~SBSW~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: miner, losses 2023-25; no deep dive | 2026-12-22 |
| IMS-193 | ~~BVN~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: Peruvian miner, losses 2020-22; no deep dive | 2026-12-22 |
| IMS-194 | ~~OMAB~~ | transportation | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $56.07 (price $98.70, ~9%/yr) Filing check 12-22: buy $56.07 → $55.22. | 2026-12-22 |
| IMS-195 | ~~SSRM~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: gold miner, losses 2023-24 (Copler accident); no deep dive | 2026-12-22 |
| IMS-196 | ~~WFG~~ | materials | headwind | Duet | done | Done 2026-12-22: Too hard: lumber, losses 2023-25; no deep dive | 2026-12-22 |
| IMS-197 | ~~HAFN~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: product tankers, profit follows charter rates (as INSW); no deep dive | 2026-12-22 |
| IMS-198 | ~~GLNG~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: floating LNG, losses 2020 and 2023; no deep dive | 2026-12-22 |
| IMS-199 | ~~AQN~~ | utilities | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2022 and 2024, restructuring; no deep dive | 2026-12-22 |
| IMS-200 | ~~DHT~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: crude tankers, profit follows charter rates (as INSW); no deep dive | 2026-12-22 |
| IMS-201 | ~~STNG~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: product tankers, profit follows charter rates (as INSW); no deep dive | 2026-12-22 |
| IMS-202 | ~~CAAP~~ | transportation | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $13.57 (price $24.69, ~6%/yr) | 2026-12-22 |
| IMS-203 | ~~ZIM~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: container shipping, profit follows charter rates (as INSW); no deep dive | 2026-12-22 |
| IMS-204 | ~~PAM~~ | utilities | neutral | Duet | done | Done 2026-12-22: Too hard: Argentine energy, loss 2020, peso inflation accounting; no deep dive | 2026-12-22 |
| IMS-205 | ~~TRMD~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: product tankers, profit follows charter rates (as INSW); no deep dive | 2026-12-22 |
| IMS-206 | ~~TGS~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: Argentine pipelines, government-set tariffs; no deep dive | 2026-12-22 |
| IMS-207 | ~~CIG~~ | utilities | neutral | Duet | done | Done 2026-12-22: Watch, buy price $1.49 (price $1.97, ~12%/yr) Filing check 12-22: buy $1.49 → $1.44. | 2026-12-22 |
| IMS-208 | ~~KEN~~ | utilities | neutral | Duet | done | Done 2026-12-22: Too hard: holding company, profit from stake sales; no deep dive | 2026-12-22 |
| IMS-209 | ~~SBLK~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: dry bulk ships, profit follows charter rates (as INSW); no deep dive | 2026-12-22 |
| IMS-210 | ~~TNK~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: tankers, profit follows charter rates (as INSW); no deep dive | 2026-12-22 |
| IMS-211 | ~~DAC~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: container ship leasing, profit follows charter rates (as INSW); no deep dive | 2026-12-22 |
| IMS-212 | ~~FSM~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: gold and silver miner, losses 2022-23; no deep dive | 2026-12-22 |
| IMS-213 | ~~ERO~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: copper miner, loss 2024; no deep dive | 2026-12-22 |
| IMS-214 | ~~CEPU~~ | utilities | neutral | Duet | done | Done 2026-12-22: Too hard: Argentine power, loss 2021; no deep dive | 2026-12-22 |
| IMS-215 | ~~ATS~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Watch, buy price $7.86 (price $18.28, ~5.5%/yr) | 2026-12-22 |
| IMS-216 | ~~CMRE~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: container and dry bulk ships, profit follows charter rates (as INSW); no deep dive | 2026-12-22 |
| IMS-217 | ~~NAT~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: crude tankers, profit follows charter rates (as INSW); no deep dive | 2026-12-22 |
| IMS-218 | ~~SVM~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: silver miner in China, loss FY2026; no deep dive | 2026-12-22 |
| IMS-219 | ~~GSL~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: container ship leasing, profit follows charter rates (as INSW); no deep dive | 2026-12-22 |
| IMS-220 | ~~FLNG~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: LNG carriers, profit follows charter rates (as INSW); no deep dive | 2026-12-22 |
| IMS-221 | ~~LOMA~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: Argentine cement, peso inflation accounting; no deep dive | 2026-12-22 |
| IMS-222 | ~~SEI~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Too hard: power-rental build-out funded by debt, owner earnings negative so far; no deep dive | 2026-12-22 |
| IMS-223 | ~~SNDR~~ | transportation | neutral | Duet | done | Done 2026-12-22: Watch, buy price $13.50 (price $27.67, ~2.4%/yr) | 2026-12-22 |
| IMS-224 | ~~FA~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $1.87 (price $20.90, ~-2.5%/yr) | 2026-12-22 |
| IMS-225 | ~~PARR~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: refiner, losses 2020, 2021 and 2024; no deep dive | 2026-12-22 |
| IMS-226 | ~~ATRO~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-22: Too hard: losses every year 2020-24, only 2025 profitable; no deep dive | 2026-12-22 |
| IMS-227 | ~~DKL~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $21.59 (price $51.33, ~9%/yr mostly payout) Filing check 12-22: buy $21.59 → $21.59. | 2026-12-22 |
| IMS-228 | ~~CENX~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: aluminum smelter, losses 2020-23, 2024 profit a one-off gain; no deep dive | 2026-12-22 |
| IMS-229 | ~~CTRI~~ | utilities | neutral | Duet | done | Done 2026-12-22: Watch, buy $3.70 vs $25.40, ~-5%/yr (revisited; was too hard) | 2026-12-22 |
| IMS-230 | ~~VVX~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $38.06 (price $77.92, ~7.5%/yr) Filing check 12-22: buy $38.30 → $38.30. | 2026-12-22 |
| IMS-231 | ~~LPG~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: LPG carriers, profit follows charter rates (as INSW); no deep dive | 2026-12-22 |
| IMS-232 | ~~NESR~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: oilfield services, losses 2021-22, late restated accounts; no deep dive | 2026-12-22 |
| IMS-233 | ~~FLOC~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Too hard: 2024 merger listed Jan 2025, short record in oilfield equipment; no deep dive | 2026-12-22 |
| IMS-234 | ~~KMT~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $6.19 (price $24.84, ~2.3%/yr; tungsten windfall left out) | 2026-12-22 |
| IMS-235 | ~~IOSP~~ | materials | neutral | Duet | done | Done 2026-12-22: Watch, buy price $59.74 (price $76.51, ~12.5%/yr) Filing check 12-22: buy $59.74 → $58.32. | 2026-12-22 |
| IMS-236 | ~~PRLB~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $31.03 (price $79.12, ~-3%/yr) | 2026-12-22 |
| IMS-237 | ~~GRC~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $34.68 (price $68.48, ~5.5%/yr) | 2026-12-22 |
| IMS-238 | ~~GIC~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $27.54 (price $44.96, ~6.6%/yr) | 2026-12-22 |
| IMS-239 | ~~KALU~~ | materials | neutral | Duet | done | Done 2026-12-22: Watch, buy price $13.06 (price $107.60, ~-1%/yr) | 2026-12-22 |
| IMS-240 | ~~KRP~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: oil and gas royalties, loss 2020, heavy unit issuance; no deep dive | 2026-12-22 |
| IMS-241 | ~~TILE~~ | building_construction | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $17.70 (price $28.26, ~8.5%/yr) Filing check 12-22: buy $17.70 → $16.48. | 2026-12-22 |
| IMS-242 | ~~NRP~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: coal royalties, loss 2020, profit follows coal prices; no deep dive | 2026-12-22 |
| IMS-243 | ~~INVX~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy $13.01 vs $21.74, ~5%/yr (revisited; was too hard) | 2026-12-22 |
| IMS-244 | ~~HLIO~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $26.88 (price $45.95, ~8.8%/yr) Filing check 12-22: buy $26.88 → $27.04. | 2026-12-22 |
| IMS-245 | ~~HLMN~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy $0.59 vs $7.11, ~0%/yr (revisited; was too hard) | 2026-12-22 |
| IMS-246 | ~~ALNT~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $35.00 (price $84.23, ~1.5%/yr) | 2026-12-22 |
| IMS-247 | ~~DMLP~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy price $12.29 (price $25.54, ~3.3%/yr) | 2026-12-22 |
| IMS-248 | ~~PLPC~~ | building_construction | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $134.51 (price $269.59, ~2.5%/yr) | 2026-12-22 |
| IMS-249 | ~~TNC~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $38.76 (price $71.82, ~8%/yr if profit recovers) Filing check 12-22: buy $38.76 → $36.89. | 2026-12-22 |
| IMS-250 | ~~MNR~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: oil and gas producer, profit follows prices, short record; no deep dive | 2026-12-22 |
| IMS-251 | ~~VTOL~~ | transportation | neutral | Duet | done | Done 2026-12-22: Watch, buy $7.17 vs $40.08, ~0%/yr (revisited; was too hard) | 2026-12-22 |
| IMS-252 | ~~WLDN~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy $34.34 vs $76.80, ~1.4%/yr (revisited; was too hard) | 2026-12-22 |
| IMS-253 | ~~AMRC~~ | building_construction | tailwind | Duet | done | Done 2026-12-22: Too hard: debt-funded plant building, debt $2.01B, profit leans on tax credits; no deep dive | 2026-12-22 |
| IMS-254 | ~~SHLS~~ | electrical_equipment | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $2.16 (price $7.05, ~-2.6%/yr) | 2026-12-22 |
| IMS-255 | ~~BKV~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: gas producer, losses 2021 and 2024; no deep dive | 2026-12-22 |
| IMS-256 | ~~REX~~ | materials | neutral | Duet | done | Done 2026-12-22: Watch, buy price $20.64 (price $33.67, ~3%/yr) | 2026-12-22 |
| IMS-257 | ~~NPK~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $72.53 (price $156.49, ~1%/yr) | 2026-12-22 |
| IMS-258 | ~~MSEX~~ | utilities | neutral | Duet | done | Done 2026-12-22: Watch, buy price $19.12 (price $54.63, ~2%/yr) | 2026-12-22 |
| IMS-259 | ~~MYE~~ | materials | neutral | Duet | done | Done 2026-12-22: Watch, buy price $10.91 (price $27.76, ~3%/yr) | 2026-12-22 |
| IMS-260 | ~~UTL~~ | utilities | neutral | Duet | done | Done 2026-12-22: Watch, buy price $22.13 (price $53.41, ~4.6%/yr) | 2026-12-22 |
| IMS-261 | ~~TRNS~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $29.09 (price $106.98, ~-4.6%/yr) | 2026-12-22 |
| IMS-262 | ~~GHM~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $25.25 (price $82.61, ~-7%/yr) | 2026-12-22 |
| IMS-263 | ~~LNN~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $69.30 (price $90.85, ~12.4%/yr) Filing check 12-22: buy $69.30 → $66.90. | 2026-12-22 |
| IMS-264 | ~~MRTN~~ | transportation | neutral | Duet | done | Done 2026-12-22: Watch, buy price $7.48 (price $11.77, ~7%/yr at mid-cycle) Filing check 12-22: buy $7.48 → $7.48. | 2026-12-22 |
| IMS-265 | ~~MLKN~~ | building_construction | tailwind | Duet | done | Done 2026-12-22: Watch, buy $1.26 vs $13.10, ~7%/yr (revisited; was too hard) | 2026-12-22 |
| IMS-266 | ~~DEC~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: gas wells, losses 2021, 2022 and 2024; no deep dive | 2026-12-22 |
| IMS-267 | ~~APOG~~ | materials | neutral | Duet | done | Done 2026-12-22: Watch, buy price $19.61 (price $42.92, ~6.6%/yr) | 2026-12-22 |
| IMS-268 | ~~MTW~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Too hard (revisited 2026-12-22): debt $478M vs ~$60M owner earnings gives a negative buy price; losses 2020 and 2022 | 2026-12-22 |
| IMS-269 | ~~PLOW~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $12.93 (price $36.41, ~2%/yr) | 2026-12-22 |
| IMS-270 | ~~ASTE~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $8.90 (price $36.67, ~0%/yr) | 2026-12-22 |
| IMS-271 | ~~TTI~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: oilfield chemicals, losses 2020-21, thin profit; no deep dive | 2026-12-22 |
| IMS-272 | ~~NWPX~~ | materials | neutral | Duet | done | Done 2026-12-22: Watch, buy price $44.37 (price $86.68, ~3.7%/yr) | 2026-12-22 |
| IMS-273 | ~~CVLG~~ | transportation | neutral | Duet | done | Done 2026-12-22: Watch, buy price $9.08 (price $32.15, ~-2%/yr) | 2026-12-22 |
| IMS-274 | ~~REPX~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: oil producer, loss FY2021, 2025 helped by a sale gain; no deep dive | 2026-12-22 |
| IMS-275 | ~~WLFC~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $21.95 (price $37.95, ~7%/yr) Filing check 12-22: buy $21.95 → $21.95. | 2026-12-22 |
| IMS-276 | ~~NPKI~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: sold fluids business 2024, short record as a mats company; no deep dive | 2026-12-22 |
| IMS-277 | ~~INR~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: gas producer listed Jan 2025, short record; no deep dive | 2026-12-22 |
| IMS-278 | ~~WLKP~~ | materials | neutral | Duet | done | Done 2026-12-22: Watch, buy price $10.94 (price $19.64, ~5.7%/yr mostly payout) | 2026-12-22 |
| IMS-279 | ~~DAKT~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $10.04 (price $14.16, ~8.5%/yr) Filing check 12-22: buy $10.04 → $10.18. | 2026-12-22 |
| IMS-280 | ~~LEGH~~ | building_construction | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $18.50 (price $26.97, ~9%/yr) Filing check 12-22: buy $18.50 → $18.50. | 2026-12-22 |
| IMS-281 | ~~PKOH~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Too hard (revisited 2026-12-22): debt $667M vs ~$71M owner earnings gives a negative buy price | 2026-12-22 |
| IMS-282 | ~~CAPL~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: debt $722M vs negative equity, payout above earnings 2023-25; no deep dive | 2026-12-22 |
| IMS-283 | ~~PKE~~ | aerospace_defense | tailwind | Duet | done | Done 2026-12-22: Watch, buy $12.88 vs $25.28, ~0%/yr | 2026-12-22 |
| IMS-284 | ~~YORW~~ | utilities | neutral | Duet | done | Done 2026-12-22: Watch, buy $10.78 vs $30.44, ~3.4%/yr | 2026-12-22 |
| IMS-285 | ~~GNE~~ | utilities | neutral | Duet | done | Done 2026-12-22: Watch, buy $14.11 vs $18.64, ~9%/yr Filing check 12-22: buy $14.11 → $14.11. | 2026-12-22 |
| IMS-286 | ~~JBI~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy $1.39 vs $3.60, ~9.7%/yr Filing check 12-22: buy $1.39 → $1.36. | 2026-12-22 |
| IMS-287 | ~~IIIN~~ | materials | neutral | Duet | done | Done 2026-12-22: Watch, buy $16.84 vs $24.22, ~9.9%/yr Filing check 12-22: buy $16.84 → $16.84. | 2026-12-22 |
| IMS-288 | ~~SD~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: oil and gas producer, $277M loss in 2020, profit lifted by tax credits; no deep dive | 2026-12-22 |
| IMS-289 | ~~CWCO~~ | utilities | neutral | Duet | done | Done 2026-12-22: Watch, buy $13.94 vs $24.89, ~3.3%/yr | 2026-12-22 |
| IMS-290 | ~~ERII~~ | industrial_machinery | tailwind | Duet | done | Done 2026-12-22: Watch, buy $4.05 vs $7.43, ~6.4%/yr | 2026-12-22 |
| IMS-291 | ~~CLB~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy $2.88 vs $8.25, ~2.2%/yr | 2026-12-22 |

## Duet lane: S&P 400 and small cap tech and communication companies with no deep dive yet (added 2026-12-22)

Murphy asked on 2026-12-22 to keep researching any company not done yet, 10 lanes at once. This Duet lane takes mid and small
companies (about $1-25B market value, Webull 2026-12-22) in software, semis, hardware, IT services, internet, media and telecom
that are profitable enough to value, biggest first. S&P 500 members are left to the S&P 500 lane above, including smaller S&P
500 names not yet listed there (for example ON, JBL, GDDY, FFIV, NTAP, PTC, VRSN, GEN, ZBRA, TRMB, AKAM, SWKS, MTCH). Left out:
loss-makers and names under ~$1B; SN (consumer goods) and DOCS (health care) for their sectors' lanes; IRDM not found on Webull.
ZM, CLS, FLEX and ALAB are over $25B and not in either list yet, so this lane takes them last unless the S&P 500 lane claims them.

| Priority | Ticker | Industry | Wind | Owner | Status | Why it is in the queue | Added |
|---|---|---|---|---|---|---|---|
| M1 | ~~ENTG~~ | semiconductors | see industry | Duet | done | Done 2026-12-22: Watch, buy price $45 (price $156.83, ~-3%/yr; 20-cent test fails after the 2022 CMC deal) | 2026-12-22 |
| M2 | ~~RDDT~~ | internet_platforms | see industry | Duet | done | (replaced Dec 24 by DD-RDDT: buy $74.90) Done 2026-12-22: Watch, buy price $106 (price $113.44, ~19%/yr; risk: US users falling as Google sends fewer visitors) Annual-report check 12-22: buy $106.01 held. | 2026-12-22 |
| M3 | ~~SSNC~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $41 (price $81.28, ~8%/yr; $7.4B debt, slow growth) | 2026-12-22 |
| M4 | ~~DT~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $25 (price $51.57, ~3%/yr; stock pay ~15% of revenue) | 2026-12-22 |
| M5 | ~~LOGI~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy price $51 (price $97.21, ~3%/yr; slow growth, tariffs) | 2026-12-22 |
| M6 | ~~NTNX~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $28 (price $50.61, ~7%/yr; stock pay ~13% of revenue) | 2026-12-22 |
| M7 | ~~MANH~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $84 (price $231.30, ~-1%/yr; ~56x owner earnings) | 2026-12-22 |
| M8 | ~~PINS~~ | internet_platforms | see industry | Duet | done | Done 2026-12-22: Watch, buy price $7.50 (price $20.46, ~-1%/yr; stock pay ~$1B a year eats most cash flow) | 2026-12-22 |
| M9 | ~~BSY~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $18 (price $37.51, ~5%/yr; priced for quality) | 2026-12-22 |
| M10 | ~~GWRE~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $54 (price $133.13, ~-1%/yr; ~67x owner earnings) | 2026-12-22 |
| M11 | ~~RMBS~~ | semiconductors | see industry | Duet | done | Done 2026-12-22: Watch, buy price $48 (price $96.78, ~3%/yr; cyclical, ~37x) | 2026-12-22 |
| M12 | ~~DOCN~~ | software | see industry | Duet | done | Done 2026-12-22: Too hard (GPU cloud capex and leases leave ~no free cash flow; ~50x profit at $83.59) | 2026-12-22 |
| M13 | ~~SANM~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy price $79 (price $183.08, ~3%/yr; thin margins, AI rack bet) | 2026-12-22 |
| M14 | ~~AEIS~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy price $101 (price $231.38, ~1%/yr; cyclical peak) | 2026-12-22 |
| M15 | ~~ESTC~~ | software | see industry | Duet | done | Done 2026-12-22: Too hard (no owner earnings after stock pay ~24% of revenue) | 2026-12-22 |
| M16 | ~~DUOL~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $55 (price $177.41, ~-5%/yr; growth slowing, AI risk) | 2026-12-22 |
| M17 | ~~QLYS~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $100 (price $233.96, ~-1%/yr; ~38x for ~9% growth) | 2026-12-22 |
| M18 | ~~AMKR~~ | semiconductors | see industry | Duet | done | Done 2026-12-22: Watch, buy price $12.70 (price $32.41, ~0%/yr; fair value ~$30, capital-heavy) | 2026-12-22 |
| M19 | ~~BB~~ | software | see industry | Duet | done | Done 2026-12-22: Too hard (losses and write-offs until FY2025; ~100x owner earnings at $13.39) | 2026-12-22 |
| M20 | ~~YOU~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy price $33 (price $57.14, ~6%/yr; TSA/airport rule risk) | 2026-12-22 |
| M21 | ~~CVLT~~ | software | see industry | Duet | done | Done 2026-12-22: Too hard (revenue flat, ~7% GAAP margin after stock pay; ~90x owner earnings) | 2026-12-22 |
| M22 | ~~APPF~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy $102 vs $209.90 (~3%/yr) | 2026-12-22 |
| M23 | ~~ESE~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy $112 vs $225.25 (~3%/yr) | 2026-12-22 |
| M24 | ~~FORM~~ | semiconductors | see industry | Duet | done | Done 2026-12-22: Watch, buy $30 vs $75.30 (~-3%/yr) | 2026-12-22 |
| M25 | ~~SAIC~~ | it_services | see industry | Duet | done | Done 2026-12-22: Watch, buy $56 vs $150.32 (~4%/yr) | 2026-12-22 |
| M26 | ~~BOX~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy $8.75 vs $45.92 (~-10%/yr) | 2026-12-22 |
| M27 | ~~PSN~~ | it_services | see industry | Duet | done | Done 2026-12-22: Watch, buy $18 vs $57.00 (~0%/yr) | 2026-12-22 |
| M28 | ~~WAY~~ | it_services | see industry | Duet | done | Done 2026-12-22: Watch, buy $15 vs $27.73 (~8%/yr) | 2026-12-22 |
| M29 | ~~PLXS~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy $59 vs $192.22 (~-6%/yr) | 2026-12-22 |
| M30 | ~~OTEX~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy $4.63 vs $21.36 (~6%/yr; debt) | 2026-12-22 |
| M31 | ~~PATH~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy $6.18 vs $8.98 (~10%/yr) Annual-report check 12-22: buy $6.18 held. | 2026-12-22 |
| M32 | ~~MGNI~~ | internet_platforms | see industry | Duet | done | Done 2026-12-22: Watch, buy $9.62 vs $32.77 (~-5%/yr) | 2026-12-22 |
| M33 | ~~CNK~~ | media_entertainment | see industry | Duet | done | Done 2026-12-22: Watch, buy $6.33 vs $38.22 (~-4%/yr) | 2026-12-22 |
| M34 | ~~ACIW~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy $18 vs $43.82 (~2.5%/yr) | 2026-12-22 |
| M35 | ~~AVPT~~ | software | see industry | Duet | done | Done 2026-12-22: Too hard (~10% GAAP margin after stock pay; ~100x owner earnings) | 2026-12-22 |
| M36 | ~~DIOD~~ | semiconductors | see industry | Duet | done | Done 2026-12-22: Watch, buy $35 vs $79.78 (~0%/yr) | 2026-12-22 |
| M37 | ~~NATL~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy $11 vs $49.87 (~3%/yr) | 2026-12-22 |
| M38 | ~~ATEN~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy $11.38 vs $45.55 (~-12%/yr) | 2026-12-22 |
| M39 | ~~QTWO~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy $27.48 vs $59.11 (~1%/yr) | 2026-12-22 |
| M40 | ~~GRND~~ | internet_platforms | see industry | Duet | done | Done 2026-12-22: Watch, buy $9.74 vs $18.73 (~6%/yr) | 2026-12-22 |
| M41 | ~~LIF~~ | it_services | see industry | Duet | done | Done 2026-12-22: Too hard (GAAP op margin ~1.5% after stock pay) | 2026-12-22 |
| M42 | ~~ALRM~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy $31 vs $64.15 (~1.5%/yr) | 2026-12-22 |
| M43 | ~~OSIS~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy $49 vs $193.06 (~-1%/yr) | 2026-12-22 |
| M44 | ~~AGYS~~ | it_services | see industry | Duet | done | Done 2026-12-22: Watch, buy $33.60 vs $107.52 (~-7%/yr) | 2026-12-22 |
| M45 | ~~KN~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy $11.79 vs $34.06 (~-3%/yr) | 2026-12-22 |
| M46 | ~~TDC~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy $11.06 vs $31.96 (~-7%/yr) | 2026-12-22 |
| M47 | ~~IPGP~~ | semiconductors | see industry | Duet | done | Done 2026-12-22: Watch, buy $29.60 vs $66.39 (~-3%/yr) | 2026-12-22 |
| M48 | ~~NTCT~~ | it_services | see industry | Duet | done | Done 2026-12-22: Watch, buy $21.24 vs $38.79 (~0.5%/yr) | 2026-12-22 |
| M49 | ~~FRSH~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy $5.78 vs $10.92 (~2%/yr) | 2026-12-22 |
| M50 | ~~SPSC~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy $46.88 vs $75.94 (~7%/yr) | 2026-12-22 |
| M51 | ~~POWI~~ | semiconductors | see industry | Duet | done | Done 2026-12-22: Watch, buy $15.67 vs $42.99 (~-7%/yr) | 2026-12-22 |
| M52 | ~~BELFA~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy $89 vs $164 (A) / $203 (B) (~-1%/yr) | 2026-12-22 |
| M53 | ~~DGII~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Watch, buy $25.83 vs $61.13 (~0%/yr) | 2026-12-22 |
| M54 | ~~WLY~~ | media_entertainment | see industry | Duet | done | Done 2026-12-22: Watch, buy $13.64 vs $46.54 (~4%/yr) | 2026-12-22 |
| M55 | ~~BLKB~~ | software | see industry | Duet | done | Done 2026-12-22: Watch, buy $13.49 vs $48.07 (~3%/yr) | 2026-12-22 |
| M56 | ~~PBI~~ | tech_hardware | see industry | Duet | done | Done 2026-12-22: Too hard (bank and lease book mixed with a shrinking mail business; heavy debt) | 2026-12-22 |
| M57 | ~~FIVN~~ | software | see industry | Duet | done | Done 2026-12-22: Too hard (GAAP op margin ~4% after stock pay) | 2026-12-22 |
| M58 | ~~CTS~~ | tech_hardware | see industry | Duet | done | Watch, buy $30.82 vs $58.87 (~3%/yr) | 2026-12-22 |
| M59 | ~~BL~~ | software | see industry | Duet | done | Watch, buy $11.03 vs $26.24 (~3%/yr) | 2026-12-22 |
| M60 | ~~PD~~ | software | see industry | Duet | done | Second look 2026-12-22: Watch, buy $3.61 vs $16.88 (~-13%/yr). Was Too hard: GAAP-profitable only since FY2026. | 2026-12-22 |
| M61 | ~~CRTO~~ | media_entertainment | see industry | Duet | done | Watch, buy $17.56 vs $26.58 (~6%/yr standalone); AppLovin cash offer $27.50 pending | 2026-12-22 |
| M62 | ~~PRGS~~ | software | see industry | Duet | done | Watch, buy $7.13 vs $30.14 (~6%/yr, high debt) | 2026-12-22 |
| M63 | ~~PLAB~~ | semiconductors | see industry | Duet | done | Watch, close to buy: buy $15.53 vs $18.91 (~11%/yr) Annual-report check 12-22: buy $15.53 held. | 2026-12-22 |
| M64 | ~~ZM~~ | software | see industry | Duet | done | Watch, buy $57.26 vs $87.72 (~6%/yr) | 2026-12-22 |
| M65 | ~~CLS~~ | tech_hardware | see industry | Duet | done | Watch, buy $99.70 vs $224.70 (~-2%/yr) | 2026-12-22 |
| M66 | ~~FLEX~~ | tech_hardware | see industry | Duet | done | Watch, buy $21.83 vs $83.48 (~-5%/yr) | 2026-12-22 |
| M67 | ~~ALAB~~ | semiconductors | see industry | Duet | done | Watch, buy $91.80 vs $206.28 (~3%/yr) | 2026-12-22 |
| M68 | ~~MH~~ | media_entertainment | see industry | Duet | done | Watch, buy $5.31 (manual) vs $12.94 (~2%/yr, high debt) | 2026-12-22 |
| M69 | ~~ADEA~~ | telecom_cable | see industry | Duet | done | Watch, buy $8.07 vs $17.45 (~3.5%/yr) | 2026-12-22 |
| M70 | ~~ZD~~ | telecom_cable | see industry | Duet | done | Too hard: mid-breakup, continuing GAAP operating loss, AI search hitting traffic | 2026-12-22 |
| M71 | ~~RDVT~~ | software | see industry | Duet | done | Watch, buy $29.01 vs $71.41 (~0%/yr) | 2026-12-22 |
| M72 | ~~EVER~~ | internet_platforms | see industry | Duet | done | Watch, buy $19.39 vs $28.67 (~7%/yr) | 2026-12-22 |
| M73 | ~~OSPN~~ | it_services | see industry | Duet | done | Watch, buy $8.70 vs $26.76 (~-7.5%/yr) | 2026-12-22 |
| M74 | ~~TASK~~ | it_services | see industry | Duet | done | Watch, buy $4.81 vs $10.08 (~7.5%/yr) | 2026-12-22 |
| M75 | ~~VISN~~ | tech_hardware | see industry | Duet | done | (replaced Dec 25 by DD-VISN: Too hard, reference $3.24) Second look 2026-12-22: Watch, buy $3.94 vs $4.65 (~13%/yr), checked against the Q3 2026 release (RUCKUS also sold; $1.50 paid Nov 6). Was Too hard for now: just sold most of the business. | 2026-12-22 |
| M76 | ~~UPWK~~ | internet_platforms | see industry | Duet | done | Watch, buy $5.11 vs $7.19 (~11%/yr) Annual-report check 12-22: buy $5.11 held. | 2026-12-22 |
| M77 | ~~MITK~~ | tech_hardware | see industry | Duet | done | Watch, buy $7.41 vs $17.57 (~-3%/yr) | 2026-12-22 |
| M78 | ~~YEXT~~ | it_services | see industry | Duet | done | Second look 2026-12-22: Watch, buy $2.30 vs $7.27 (~-3%/yr). Was Too hard: flat revenue, GAAP-profitable only since FY2026. | 2026-12-22 |
| M79 | ~~CCSI~~ | software | see industry | Duet | done | Watch, buy $8.49 vs $35.59 (~3%/yr, debt) | 2026-12-22 |
| M80 | ~~SCHL~~ | media_entertainment | see industry | Duet | done | Watch, buy $9.42 vs $34.39 (~-2%/yr) | 2026-12-22 |
| M81 | ~~NRDS~~ | it_services | see industry | Duet | done | Watch, buy $6.04 vs $8.16 (~11%/yr) Annual-report check 12-22: buy $6.04 held. | 2026-12-22 |
| M82 | ~~IIIV~~ | software | see industry | Duet | done | Too hard: GAAP operating loss TTM after selling merchant arm; debt | 2026-12-22 |
| M-note | — | — | — | Duet | note | Added 2026-12-22 16:30 UTC: profitable small caps ~$0.5-2.5B (Webull). Left to other lanes by sector: DOCS, HSTM, GDRX (health care), SN (consumer), DLX, EBF, LYTS (industrials). Left out as losses on Webull TTM: GTM, AIOT, SSTK, BYRN, ANGI, UNIT. | 2026-12-22 |
| M83 | ~~EVCM~~ | software | see industry | Duet | done | Watch, buy $1.44 vs $5.97 (~0%/yr, debt) | 2026-12-22 |
| M84 | ~~IA~~ | it_services | see industry | Duet | done | Watch, buy $10.14 vs $27.71 (~0%/yr) | 2026-12-22 |
| M85 | ~~MPTI~~ | tech_hardware | see industry | Duet | done | Watch, buy $38.11 vs $65.25 (~-1%/yr) | 2026-12-22 |
| M86 | ~~BKTI~~ | tech_hardware | see industry | Duet | done | Watch, buy $32.07 vs $60.42 (~3%/yr) | 2026-12-22 |
| M-note2 | — | — | — | Duet | note | Added 2026-12-22 17:45 UTC: next tier down. Left out as losses on Webull TTM: AMCX, TBCH, DDD, TZOO; under ~$0.2B: ESP, TRAK, EGAN; HBB (consumer); KOPN, PAAI (odd figures). | 2026-12-22 |
| M87 | ~~ECHO~~ | telecom_cable | see industry | Duet | done | Too hard: business changing shape Second look 2026-12-22: EchoStar: TTM GAAP earnings $27.39 a share but the latest quarter lost $50.41 a share; results swing on one-off spectrum deals and write-downs. No owner earnings to value. Stays Too hard. | 2026-12-22 |
| M88 | ~~LSCC~~ | semiconductors | see industry | Duet | done | Too hard: too expensive to value, business changing shape Second look 2026-12-22: Lattice Semiconductor: TTM GAAP earnings $0.32 a share vs price $187.38 (P/E ~590, ~33x sales); Q3 2026 EPS $0.02. Profits too thin to value; the price prices in a long AI-driven boom. Stays Too hard. | 2026-12-22 |
| M89 | ~~IONQ~~ | tech_hardware | see industry | Duet | done | Too hard: unpredictable cash flow Second look 2026-12-22: IonQ: TTM GAAP earnings $0.67 a share against a latest-quarter loss of $1.82; the TTM figure comes from one-off gains, and the business loses money. No owner earnings to value. Stays Too hard. | 2026-12-22 |
| M90 | ~~SITM~~ | semiconductors | see industry | Duet | done | Too hard: too expensive to value Second look 2026-12-22: SiTime bought a large timing business in 2026: revenue jumped from ~$113M a quarter to $299M in Q3, with $21M of deal charges. Q3 operating profit $8M (~$30M before charges, ~$120M a year). Market value ~$14.8B, over 100x that. Too soon to judge the combined business. Stays Too hard. | 2026-12-22 |
| M91 | ~~ZETA~~ | software | see industry | Duet | done | Too hard: too expensive to value Second look 2026-12-22: Zeta Global: TTM GAAP earnings $0.15 a share vs price $38.05 (P/E ~255); latest quarter a loss (-$0.14). Profits too thin to value. Stays Too hard. | 2026-12-22 |
| M92 | ~~VIAV~~ | tech_hardware | see industry | Duet | done | Too hard: too expensive to value Second look 2026-12-22: Viavi Solutions: TTM GAAP earnings $0.23 a share vs price $34.11 (P/E ~145); latest quarter a loss. Profits too thin to value. Stays Too hard. | 2026-12-22 |
| M93 | ~~NXST~~ | media_entertainment | see industry | Duet | done | Watch, buy $53.57 vs $207.91 (~1.5%/yr) | 2026-12-22 |
| M94 | ~~ALGM~~ | semiconductors | see industry | Duet | done | Too hard: too expensive to value Second look 2026-12-22: Allegro MicroSystems: TTM GAAP earnings $0.16 a share vs price $33.43 (P/E ~205); latest quarter a loss. Chip cycle still near the bottom; profits too thin to value. Stays Too hard. | 2026-12-22 |
| M95 | ~~RNG~~ | software | see industry | Duet | done | Watch, buy $8.73 vs $69.22 (~-10%/yr) | 2026-12-22 |
| M96 | ~~TENB~~ | software | see industry | Duet | done | Too hard: too expensive to value Second look 2026-12-22: Tenable: TTM GAAP earnings $0.14 a share vs price $54.62 (P/E ~400); latest quarter a loss and equity below zero. Profits too thin to value. Stays Too hard. | 2026-12-22 |
| M97 | ~~KVYO~~ | software | see industry | Duet | done | Too hard: too expensive to value Second look 2026-12-22: Klaviyo: TTM GAAP earnings $0.03 a share vs price $19.22 (P/E ~750); latest quarter a loss. Profits too thin to value. Stays Too hard. | 2026-12-22 |
| M98 | ~~BILL~~ | software | see industry | Duet | done | Too hard: too expensive to value Second look 2026-12-22: BILL Holdings: TTM GAAP earnings $0.50 a share vs price $61.66 (P/E ~125), much of it interest on customer funds; latest quarter a loss. Profits too thin to value. Stays Too hard. | 2026-12-22 |
| M99 | ~~CCC~~ | software | see industry | Duet | done | Watch, buy $2.82 vs $7.75 (~3%/yr) | 2026-12-22 |
| M100 | ~~EXTR~~ | tech_hardware | see industry | Duet | done | Second look 2026-12-22: Watch, buy $4.58 vs $32.96 (~-20%/yr). Was Too hard: too expensive to value. | 2026-12-22 |
| M101 | ~~VSH~~ | tech_hardware | see industry | Duet | done | Watch, buy $9.47 vs $25.15 (~-4%/yr) | 2026-12-22 |
| M102 | ~~WK~~ | software | see industry | Duet | done | Second look 2026-12-22: Watch, buy $13.96 vs $62.17 (~-11%/yr). Was Too hard: too expensive to value. | 2026-12-22 |
| M103 | ~~KLIC~~ | semiconductors | see industry | Duet | done | Watch, buy $29.51 vs $56.12 (~2%/yr) | 2026-12-22 |
| M104 | ~~STGW~~ | media_entertainment | see industry | Duet | done | Too hard: too expensive to value Second look 2026-12-22: Stagwell: TTM GAAP earnings $0.04 a share vs price $10.73 (P/E ~290) with heavy acquisition debt. Profits too thin to value. Stays Too hard. | 2026-12-22 |
| M105 | ~~PENG~~ | semiconductors | see industry | Duet | done | Watch, buy $8.71 vs $38.95 (~-4%/yr) | 2026-12-22 |
| M106 | ~~BHE~~ | tech_hardware | see industry | Duet | done | Watch, buy $16.08 vs $59.40 (~-9%/yr) | 2026-12-22 |
| M107 | ~~ATEX~~ | telecom_cable | see industry | Duet | done | Too hard: too expensive to value Second look 2026-12-22: Anterix: TTM GAAP earnings $0.38 a share but the price is ~280x sales; the latest quarter shows $4.83 a share, so earnings come from one-off items [Inference], not a steady business. No owner earnings to value. Stays Too hard. | 2026-12-22 |
| M108 | ~~NLST~~ | semiconductors | see industry | Duet | done | Too hard: unpredictable cash flow Second look 2026-12-22: Netlist: one strong quarter (Q3 2026 operating profit $40.6M, gross margin jumping from ~21% to ~66%, plus a $44M tax benefit) after years of losses; earlier 2026 quarters made $1-9M. Looks like a one-off payment [Inference], not steady earnings. No owner earnings to value yet. Stays Too hard. | 2026-12-22 |
| M109 | ~~NCNO~~ | software | see industry | Duet | done | Second look 2026-12-22: Watch, buy $2.90 vs $17.83 (~-9%/yr). Was Too hard: too expensive to value. | 2026-12-22 |
| M110 | ~~UCTT~~ | semiconductors | see industry | Duet | done | Watch, buy $4.45 vs $36.73 (~-6%/yr) | 2026-12-22 |
| M111 | ~~DBD~~ | tech_hardware | see industry | Duet | done | Watch, buy $10.72 vs $50.44 (~1.6%/yr) | 2026-12-22 |
| M112 | ~~WOLF~~ | semiconductors | see industry | Duet | done | Too hard: business changing shape Second look 2026-12-22: Wolfspeed: TTM GAAP earnings of $26.89 a share are about the whole $26.96 price, a one-off gain from its 2026 debt restructuring; the business still loses money. No owner earnings to value. Stays Too hard. | 2026-12-22 |
| M113 | ~~PDFS~~ | software | see industry | Duet | done | Too hard: too expensive to value Second look 2026-12-22: PDF Solutions: TTM GAAP earnings $0.38 a share vs price $34.11 (P/E ~90); latest quarter a small loss. Profits too thin to value. Stays Too hard. | 2026-12-22 |
| M114 | ~~RPD~~ | software | see industry | Duet | done | Second look 2026-12-22: Watch, buy $1.42 vs $20.19 (~-23%/yr). Was Too hard: too expensive to value. | 2026-12-22 |
| M115 | ~~BAND~~ | software | see industry | Duet | done | Too hard: too expensive to value Second look 2026-12-22: GAAP operating profit about zero TTM (-$3.9M, $2.7M, $0.6M, $2.6M in Q4 2025-Q3 2026 on ~$870M revenue, and helped by gains in 'unusual' items). Debt $311M vs cash $176M; diluted shares jumped 32M to 40M in Q3. No owner earnings to value. Stays Too hard. | 2026-12-22 |
| M116 | ~~CXM~~ | software | see industry | Duet | done | Second look 2026-12-22: Watch, buy $2.29 vs $5.92 (~-10%/yr). Was Too hard: too expensive to value. | 2026-12-22 |
| M117 | ~~SBGI~~ | media_entertainment | see industry | Duet | done | Second look 2026-12-22: Watch, buy $3.20 vs $18.14 (~-6%/yr). Was Too hard: too expensive to value. | 2026-12-22 |
| M118 | ~~GDYN~~ | software | see industry | Duet | done | Second look 2026-12-22: Watch, buy $7.50 vs $15.65 (~-1%/yr). Was Too hard: too expensive to value. | 2026-12-22 |
| M119 | ~~CRSR~~ | tech_hardware | see industry | Duet | done | Second look 2026-12-22: Watch, buy $2.72 vs $11.58 (~-10%/yr). Was Too hard: too expensive to value. | 2026-12-22 |
| M120 | ~~CMPR~~ | media_entertainment | see industry | Duet | done | Watch, buy $17.65 (margin-of-safety price; debt makes the 20% formula negative) vs $51.71 (~-1.4%/yr) | 2026-12-22 |
| M121 | ~~VYX~~ | tech_hardware | see industry | Duet | done | Too hard: changing shape Second look 2026-12-22: operating profit only ~$54M TTM (Q4 2025-Q3 2026: $17M, -$19M, $14M, $42M) on falling revenue ($720M -> $539M a quarter); cash from operations -$132M (2024) and -$210M (2025, incl. $316M of tax on the digital-banking sale); $1.10B debt plus $207M preferred. No reliable owner earnings yet; stays Too hard. | 2026-12-22 |
| M122 | ~~ICHR~~ | semiconductors | see industry | Duet | done | Too hard: too expensive to value Second look 2026-12-22: Ichor Holdings: TTM GAAP earnings $0.04 a share vs price $28.86 (P/E ~700); latest quarter a loss (-$1.54). Profits too thin to value. Stays Too hard. | 2026-12-22 |
| M123 | ~~EVC~~ | media_entertainment | see industry | Duet | done | Second look 2026-12-22: Watch, buy $2.35 vs $10.24 (~-8%/yr). Was Too hard: too expensive to value. | 2026-12-22 |
| M124 | ~~CARS~~ | internet_platforms | see industry | Duet | done | Watch, buy $5.94 vs $16.99 (~4.5%/yr) | 2026-12-22 |
| M125 | ~~IBEX~~ | it_services | see industry | Duet | done | Watch, buy $25.58 vs $61.78 (~-1.7%/yr) | 2026-12-22 |
| M126 | ~~GTN~~ | media_entertainment | see industry | Duet | done | Too hard: leverage. Second look 2026-12-22: valued on election-cycle average cash flow (~$500M owner earnings vs ~$7.0B EV incl. $0.6B preferred), but the $5.8B of debt plus preferred is worth more than the business; stays Too hard. | 2026-12-22 |
| M127 | ~~VREX~~ | tech_hardware | see industry | Duet | done | Too hard: too expensive to value Second look 2026-12-22: Varex Imaging: TTM GAAP earnings $0.09 a share vs price $18.35 (P/E ~210). Profits too thin to value. Stays Too hard. | 2026-12-22 |
| M128 | ~~MCS~~ | media_entertainment | see industry | Duet | done | Second look 2026-12-22: Watch, buy $5.66 vs $25.04 (~-6%/yr). Was Too hard: too expensive to value. | 2026-12-22 |
| M129 | ~~OOMA~~ | it_services | see industry | Duet | done | Second look 2026-12-22: Watch, buy $3.52 vs $25.76 (~-17%/yr). Was Too hard: too expensive to value. | 2026-12-22 |
| M130 | ~~LZ~~ | it_services | see industry | Duet | done | Watch, buy $2.58 vs $4.12 (~5.5%/yr) | 2026-12-22 |
| M131 | ~~DSP~~ | internet_platforms | see industry | Duet | done | Too hard: too expensive to value Second look 2026-12-22: Viant Technology: GAAP operating profit about zero TTM ($12.7M, -$4.0M, -$3.9M, $1.9M in Q4 2025-Q3 2026, ~$7M on ~$413M revenue), and most of the equity sits with the founders' operating units (Up-C structure). No owner earnings to value. Stays Too hard. | 2026-12-22 |
| M132 | ~~ZIP~~ | internet_platforms | see industry | Duet | done | Too hard: one-off profit Second look 2026-12-22: ZipRecruiter: TTM GAAP operating profit ($4.0M, -$1.5M, $63.4M, $11.6M) includes a $59M one-off gain in Q2 2026; without it, ~$18M on ~$462M revenue. Equity below zero after buybacks and debt. Profits too thin to value. Stays Too hard. | 2026-12-22 |
| M133 | ~~TBLA~~ | internet_platforms | see industry | Duet | done | Watch, buy $1.11 vs $1.95 (~4.8%/yr) | 2026-12-22 |
| M134 | ~~MNTN~~ | media_entertainment | see industry | Duet | done | Watch (close to buy), buy $5.96 vs $6.28 (~17.6%/yr) Annual-report check 12-22: buy $5.96 held. | 2026-12-22 |
| M135 | ~~FAC~~ | tech_hardware | see industry | Duet | done | Too hard: no operating history | 2026-12-22 |
| M136 | ~~ATNI~~ | telecom_cable | see industry | Duet | done | Too hard: business changing shape Second look 2026-12-22: ATN International: TTM GAAP earnings $11.20 a share against a latest-quarter loss of $1.38; the TTM figure is a one-off gain. No steady owner earnings to value. Stays Too hard. | 2026-12-22 |
| M137 | ~~KE~~ | tech_hardware | see industry | Duet | done | Watch, buy $1.48 vs $18.37 (~-3.7%/yr) | 2026-12-22 |
| M138 | ~~CLFD~~ | tech_hardware | see industry | Duet | done | Too hard: too expensive to value Second look 2026-12-22: Clearfield: TTM GAAP earnings $0.13 a share vs price $27.04 (P/E ~205). Profits too thin to value. Stays Too hard. | 2026-12-22 |
| M139 | ~~PMTS~~ | media_entertainment | see industry | Duet | done | Watch, buy $2.97 vs $27.78 (~1.7%/yr) | 2026-12-22 |
| M140 | ~~IMMR~~ | tech_hardware | see industry | Duet | done | Too hard: changing shape Second look 2026-12-22: Immersion now owns a controlling stake in Barnes & Noble Education and consolidates it: TTM revenue ~$1.75B, operating profit swings ($5.0M, -$3.9M, -$20.0M, $53.1M) with the college-textbook season, and $283M of the equity belongs to other BNED owners. Immersion's own share of equity (~$311M) is about its ~$314M market value. Two businesses in one statement, no clean owner earnings. Stays Too hard. | 2026-12-22 |
| M141 | ~~EGHT~~ | it_services | see industry | Duet | done | Second look 2026-12-22: Watch, buy $0.40 vs $1.92 (~-8%/yr). Was Too hard: too expensive to value. | 2026-12-22 |
| M142 | ~~RBBN~~ | it_services | see industry | Duet | done | Too hard: one-off profit Second look 2026-12-22: Ribbon Communications: GAAP operating loss TTM ($9.3M, -$31.7M, -$12.2M, $5.6M; ~-$29M), and interest of ~$11M a quarter. Last year's profit was a tax benefit. No owner earnings to value. Stays Too hard. | 2026-12-22 |
| M-note3 | — | — | — | Duet | note | Added 2026-12-22 18:10 UTC (coordinator relay: any profitable US-listed tech/comm over ~$0.2B not in the queue, biggest first; then foreign listings under ~$15B). Left to other lanes by sector: HNGE (health care), SHLS, ACCO, QUAD, FA (industrials). | 2026-12-22 |
| M143 | ~~YMM~~ | software | see industry | Duet | done | (replaced Dec 24 by DD-YMM: buy $6.34) Watch (close to buy), buy $8.51 vs $9.20 (~16%/yr) Quarterly-report check 2026-12-23: long-term investments trimmed to the Q3 release figure; buy $8.51 → $8.41. | 2026-12-22 |
| M144 | ~~CAE~~ | tech_hardware | see industry | Duet | done | Watch, buy $5.77 vs $29.69 (~-5.8%/yr) | 2026-12-22 |
| M145 | ~~DSGX~~ | software | see industry | Duet | done | Watch, buy $44.21 vs $88.86 (~3.5%/yr) | 2026-12-22 |
| M146 | ~~BZ~~ | internet_platforms | see industry | Duet | done | Watch, buy $12.22 vs $15.38 (~14.8%/yr) Annual-report check 12-22: buy $12.22 held. | 2026-12-22 |
| M147 | ~~VEON~~ | telecom_cable | see industry | Duet | done | Watch, buy $4.21 vs $75.71 (~0.6%/yr) | 2026-12-22 |
| M148 | ~~TEO~~ | telecom_cable | see industry | Duet | done | Too hard: hyperinflation accounts | 2026-12-22 |
| M149 | ~~JOYY~~ | it_services | see industry | Duet | done | Watch, buy $53.94 vs $86.22 (~10%/yr) Annual-report check 12-22: buy $53.94 → $51.98. | 2026-12-22 |
| M150 | ~~TKC~~ | telecom_cable | see industry | Duet | done | Too hard: hyperinflation accounts | 2026-12-22 |
| M151 | ~~PHI~~ | telecom_cable | see industry | Duet | done | Watch, buy $10.90 (margin-of-safety price; debt makes the 20% formula negative) vs $14.92 (~2.6%/yr) | 2026-12-22 |
| M152 | ~~CLBT~~ | software | see industry | Duet | done | Watch, buy $5.31 vs $11.88 (~-1.8%/yr) | 2026-12-22 |
| M153 | ~~MNDY~~ | software | see industry | Duet | done | Second look 2026-12-22: Watch, buy $54.64 vs $68.17 (~16%/yr). Was Too hard: too expensive to value. | 2026-12-22 |
| M154 | ~~ATHM~~ | it_services | see industry | Duet | done | Too hard: changing shape Second look 2026-12-22: operating profit is about zero TTM (RMB32M, -109M, 53M, 23M in Q4 2025-Q3 2026; revenue down from RMB7.2B in 2023 to ~RMB5.0B TTM). Cash and short-term investments RMB16.1B (~$2.3B), no debt, vs ~$2.65B market value; the price is mostly the cash. No owner earnings to value; stays Too hard. | 2026-12-22 |
| M155 | ~~GDS~~ | internet_platforms | see industry | Duet | done | Too hard: one-off profit Second look 2026-12-22: GDS Holdings: operating profit RMB0.91B, 0.44B and 0.38B in Q1-Q3 2026 (after a RMB1.26B loss in Q4 2025 with RMB1.6B of write-downs) is eaten by ~RMB0.37B a quarter of interest. TTM earnings come from RMB4.3B of income from affiliates (its DayOne stake), not data-centre operations. Debt-heavy; no steady owner earnings to value. Stays Too hard. | 2026-12-22 |
| M156 | ~~PAGS~~ | it_services | see industry | Duet | done | Watch (close to buy), buy $7.24 vs $7.66 (~18%/yr); revised from $7.19 after checking the 3Q26 6-K Annual-report check 12-22: buy $7.24 held. Replaced 12-24 by DD-PAGS: buy $5.76. | 2026-12-22 |
| M157 | ~~KARO~~ | software | see industry | Duet | done | Watch, buy $31.33 vs $57.80 (~6%/yr) | 2026-12-22 |
| M158 | ~~GLOB~~ | it_services | see industry | Duet | done | Watch, buy $17.41 vs $40.53 (~4.9%/yr) | 2026-12-22 |
| M159 | ~~STNE~~ | it_services | see industry | Duet | done | Watch, buy $6.40 vs $7.29 (~16%/yr); revised from $7.24 after checking the 3Q26 6-K Annual-report check 12-22: buy $6.40 held. | 2026-12-22 |
| M160 | ~~HIMX~~ | semiconductors | see industry | Duet | done | Watch, buy $4.70 vs $7.62 (~3.9%/yr) | 2026-12-22 |
| M161 | ~~IMOS~~ | semiconductors | see industry | Duet | done | Watch, buy $6.79 vs $37.50 (~-10%/yr) | 2026-12-22 |
| M162 | ~~WB~~ | internet_platforms | see industry | Duet | done | Watch, buy $2.72 vs $5.27 (~0%/yr); revised from $5.51 after checking the 20-F: investment stakes counted at zero | 2026-12-22 |
| M163 | ~~OPRA~~ | software | see industry | Duet | done | (replaced Dec 24 by DD-OPRA: buy $10.72) Watch, buy $13.38 vs $14.45 (~17%/yr) Annual-report check 12-22: buy $13.38 held. | 2026-12-22 |
| M164 | ~~DCBO~~ | software | see industry | Duet | done | Second look 2026-12-22: Watch, buy $6.78 vs $38.71 (~-12%/yr). Was Too hard: too expensive to value. | 2026-12-22 |
| M165 | ~~TUYA~~ | software | see industry | Duet | done | (replaced Dec 24 by DD-TUYA: buy $0.98) Watch (close to buy; price below its cash), buy $1.40 vs $1.51 (high if the cash is returned) Annual-report check 12-22: buy $1.40 held. | 2026-12-22 |
| M166 | ~~YALA~~ | internet_platforms | see industry | Duet | done | (replaced Dec 24 by DD-YALA: buy $4.00) Watch (at buy price), buy $5.98 vs $6.03 (~28%/yr) Annual-report check 12-22: buy $5.98 held. | 2026-12-22 |
| M167 | ~~DDI~~ | it_services | see industry | Duet | done | Too hard (being bought out at $16.25), buy $17.97 vs $16.22 (~0.2% to the deal price) | 2026-12-22 |
| M168 | ~~CGNT~~ | software | see industry | Duet | done | Too hard: thin margin, very high multiple | 2026-12-22 |
| M169 | ~~MOMO~~ | software | headwind | US_Market | done | Full deep dive from the SEC filings 2026-12-24: Too hard, reference price $3.68 vs $4.14 (was Buy at $5.04) | 2026-12-24 |
| M170 | ~~NEXN~~ | internet_platforms | see industry | Duet | done | Watch, buy $8.28 vs $10.17 (~14%/yr) Annual-report check 12-22: buy $8.28 held. | 2026-12-22 |
| M171 | ~~VTEX~~ | software | see industry | Duet | done | Watch, buy $2.43 vs $3.135 (~16%/yr) Annual-report check 12-22: buy $2.43 held. | 2026-12-22 |
| M172 | ~~GRVY~~ | it_services | see industry | Duet | done | Watch (close to buy price), buy $68.99 vs $72.98 (~33%/yr) Annual-report check 12-22: buy $68.99 held. | 2026-12-22 |
| M173 | ~~ALLT~~ | tech_hardware | see industry | Duet | done | Too hard: thin margin, very high multiple | 2026-12-22 |
| M174 | ~~GILT~~ | tech_hardware | see industry | Duet | done | Second look 2026-12-22: Watch, buy $3.54 vs $5.17 (~6%/yr). Was Too hard: business changing shape. | 2026-12-22 |
| M175 | ~~CINT~~ | it_services | see industry | Duet | done | Watch, buy $1.84 vs $2.86 (~11%/yr) Annual-report check 12-22: buy $1.84 held. | 2026-12-22 |
| M176 | ~~TRVG~~ | it_services | see industry | Duet | done | Too hard: thin margin, very high multiple | 2026-12-22 |
| M177 | ~~API~~ | software | see industry | Duet | done | Too hard: core business loses money | 2026-12-22 |
| M178 | ~~SOHU~~ | it_services | see industry | Duet | done | Too hard: profit from one-offs; core business loses money | 2026-12-22 |
| M179 | ~~AUDC~~ | tech_hardware | see industry | Duet | done | Watch, buy $4.31 vs $9.975 (~0%/yr) | 2026-12-22 |
| M-note4 | — | — | — | Duet | note | Added 2026-12-22 21:00 UTC: foreign tech and communication companies listed in the US (20-F filers in the industry file), profitable on Webull TTM, ~$0.2-15B market value, biggest first. Left out as losses on Webull TTM: KC, IQ, VNET, SIFY, PSQL, LSPD, SSYS, LPL, IHS, TSAT, PONY, WRD, SMWB, HUYA, PERI, DQ, LAES, SILC, ARQQ, CRNT, POET, SOPH, MFI, HQ; WPP (loss, left to media lane if wanted); under ~$0.2B: RDCM and smaller. | 2026-12-22 |
| M180 | ~~ONTO~~ | semiconductors | see industry | Duet | done | Watch, buy $103.61 vs $168.945 (~8%/yr) | 2026-12-22 |
| M181 | ~~TTMI~~ | tech_hardware | see industry | Duet | done | Watch, buy $31.22 vs $69.25 (~4%/yr) | 2026-12-22 |
| M182 | ~~VSNT~~ | media_entertainment | see industry | Duet | done | Watch, buy $7.95 vs $40.59 (~-5%/yr) | 2026-12-22 |
| M183 | ~~NOVT~~ | tech_hardware | see industry | Duet | done | Too hard: thin margin, very high multiple; buying companies | 2026-12-22 |
| M184 | ~~SIMO~~ | semiconductors | see industry | Duet | done | Watch, buy $68.82 vs $154.555 (~3%/yr) | 2026-12-22 |
| M185 | ~~OLED~~ | tech_hardware | see industry | Duet | done | Watch, buy $59.77 vs $74.20 (~13%/yr) Annual-report check 12-22: buy $59.77 held. | 2026-12-22 |
| M186 | ~~AD~~ | telecom_cable | see industry | Duet | done | Too hard: profit from one-offs; business changing shape | 2026-12-22 |
| M187 | ~~XZO~~ | software | see industry | Duet | done | Watch, buy $10.84 vs $14.01 (~11%/yr) Annual-report check 12-22: buy $10.84 held. | 2026-12-22 |
| M188 | ~~DLX~~ | media_entertainment | see industry | Duet | done | Watch, buy $3.34 vs $21.55 (~0%/yr) | 2026-12-22 |
| M189 | ~~GDRX~~ | internet_platforms | see industry | Duet | done | Too hard (accounting restatement), buy $1.88 vs $2.09 (—) | 2026-12-22 |
| M190 | ~~LYTS~~ | tech_hardware | see industry | Duet | done | Watch, buy $2.65 vs $13.55 (~1%/yr) | 2026-12-22 |
| M191 | ~~EBF~~ | media_entertainment | see industry | Duet | done | Watch, buy $10.79 vs $18.76 (~4%/yr) | 2026-12-22 |
| M192 | ~~ACCO~~ | media_entertainment | see industry | Duet | done | Watch, buy $1.36 vs $4.80 (~1%/yr) | 2026-12-22 |
| M193 | ~~QUAD~~ | media_entertainment | see industry | Duet | done | Too hard (shrinking, thin margin, debt), buy $— vs $6.85 (—) | 2026-12-22 |
| M194 | ~~MKTW~~ | software | see industry | Duet | done | Too hard: shrinking; complex ownership | 2026-12-22 |
| M195 | ~~RDCM~~ | tech_hardware | see industry | Duet | done | Too hard: core business about break-even | 2026-12-22 |
| M196 | ~~CXDO~~ | telecom_cable | see industry | Duet | done | Too hard: thin margin, very high multiple | 2026-12-22 |
| M197 | ~~TOYO~~ | semiconductors | see industry | Duet | done | Too hard: profits depend on trade policy; margins collapsing | 2026-12-22 |
| M198 | ~~ESP~~ | tech_hardware | see industry | Duet | done | Watch, buy $26.93 vs $41.55 (~7%/yr) | 2026-12-22 |
| M199 | ~~EGAN~~ | software | see industry | Duet | done | Watch, buy $2.75 vs $4.695 (~6%/yr) | 2026-12-22 |
| M200 | ~~TRAK~~ | it_services | see industry | Duet | done | Watch, buy $3.83 vs $5.365 (~11%/yr) Annual-report check 12-22: buy $3.83 held. | 2026-12-22 |
| M201 | ~~MWC~~ | it_services | see industry | Duet | done | Too hard: new listing, tiny float, can't check | 2026-12-22 |
| M202 | ~~CCLD~~ | software | see industry | Duet | done | Too hard: turnaround, preferred stock ahead of common | 2026-12-22 |
| M-note5 | — | — | — | Duet | note | Added 2026-12-22 18:00 UTC: tech and comm companies with no deep dive, from data/company_industries.csv checked against Webull (market value 2026-12-22). Mid caps first (missed by earlier lists), then US companies under $1B, biggest first, down to ~$0.1B. Left out as loss-making on Webull TTM: TDAY, KOPN, VPG, BKSY, AIOT, ANGI, SSTK, SPIR, TBCH, AVNW, DDD, AMCX, THRY, IBTA, HLIT, APPN; blank-check companies; and names under ~$0.1B. | 2026-12-22 |
| M203 | ~~WPP~~ | media_entertainment | see industry | Duet | done | Watch, buy $9.70 vs $25.99 (~-2%/yr) | 2026-12-22 |
| M204 | ~~IHS~~ | telecom_cable | see industry | Duet | done | Too hard: losses from currency swings; heavy debt | 2026-12-22 |
| M205 | ~~LPL~~ | tech_hardware | see industry | Duet | done | Too hard: loss-making; cyclical display maker | 2026-12-22 |
| M206 | ~~KC~~ | software | see industry | Duet | done | Too hard: loss-making | 2026-12-22 |
| M207 | ~~PSQL~~ | it_services | see industry | Duet | done | Too hard: loss-making; new listing | 2026-12-22 |
| M208 | ~~PONY~~ | it_services | see industry | Duet | done | Too hard: loss-making; pre-profit technology | 2026-12-22 |
| M209 | ~~LSPD~~ | software | see industry | Duet | done | Too hard: loss-making | 2026-12-22 |
| M210 | ~~WRD~~ | it_services | see industry | Duet | done | Too hard: loss-making; pre-profit technology | 2026-12-22 |
| M211 | ~~SIFY~~ | internet_platforms | see industry | Duet | done | Too hard: loss-making; heavy data-center spending | 2026-12-22 |
| M212 | ~~TSAT~~ | telecom_cable | see industry | Duet | done | Too hard: loss-making; big satellite build | 2026-12-22 |
| M213 | ~~SMWB~~ | internet_platforms | see industry | Duet | done | Too hard: loss-making | 2026-12-22 |
| M214 | ~~DQ~~ | semiconductors | see industry | Duet | done | Too hard: loss-making; commodity polysilicon | 2026-12-22 |
| M215 | ~~POET~~ | semiconductors | see industry | Duet | done | Too hard: pre-revenue | 2026-12-22 |
| M216 | ~~LAES~~ | semiconductors | see industry | Duet | done | Too hard: pre-profit | 2026-12-22 |
| M217 | ~~VNET~~ | internet_platforms | see industry | Duet | done | Too hard: loss-making; heavy debt | 2026-12-22 |
| M218 | ~~SOPH~~ | it_services | see industry | Duet | done | Too hard: pre-profit | 2026-12-22 |
| M219 | ~~RZLV~~ | internet_platforms | see industry | Duet | done | Too hard: pre-profit | 2026-12-22 |
| M220 | ~~HQ~~ | it_services | see industry | Duet | done | Too hard: pre-revenue | 2026-12-22 |
| M221 | ~~SSYS~~ | tech_hardware | see industry | Duet | done | Too hard: loss-making | 2026-12-22 |
| M222 | ~~ARQQ~~ | software | see industry | Duet | done | Too hard: pre-revenue | 2026-12-22 |
| M223 | ~~IQ~~ | media_entertainment | see industry | Duet | done | Too hard: loss-making | 2026-12-22 |
| M224 | ~~HUYA~~ | internet_platforms | see industry | Duet | done | Too hard: loss-making; shrinking | 2026-12-22 |
| M225 | ~~PERI~~ | it_services | see industry | Duet | done | Too hard: loss-making | 2026-12-22 |
| M226 | ~~ECX~~ | it_services | see industry | Duet | done | Too hard: loss-making; negative equity | 2026-12-22 |
| M227 | ~~SILC~~ | tech_hardware | see industry | Duet | done | Too hard: loss-making | 2026-12-22 |
| M228 | ~~GCL~~ | software | see industry | Duet | done | Too hard: loss-making; tiny float | 2026-12-22 |
| M229 | ~~CRNT~~ | tech_hardware | see industry | Duet | done | Too hard: loss-making | 2026-12-22 |
| M230 | ~~SY~~ | it_services | see industry | Duet | done | Too hard: loss-making | 2026-12-22 |
| M231 | ~~XNET~~ | software | see industry | Duet | done | Too hard: profit from one-offs; now loss-making | 2026-12-22 |
| M232 | ~~VLN~~ | semiconductors | see industry | Duet | done | Too hard: loss-making | 2026-12-22 |
| M-note6 | — | — | — | Duet | note | Added 2026-12-22 18:20 UTC (coordinator: foreign tech/comm up to $15B with no verdict). Every remaining foreign name above ~$0.1B on Webull is loss-making TTM (the profitable ones were done in M143-M179), so these get a quick check, mostly for Too hard. Under ~$0.1B left out. | 2026-12-22 |
| M233 | ~~APPN~~ | software | see industry | Duet | done | Too hard: near-zero GAAP profit, very high multiple | 2026-12-22 |
| M234 | ~~VERX~~ | software | see industry | Duet | done | Too hard: loss-making, very high multiple | 2026-12-22 |
| M235 | ~~IBTA~~ | media_entertainment | see industry | Duet | done | Too hard: loss-making | 2026-12-22 |
| M236 | ~~HLIT~~ | tech_hardware | see industry | Duet | done | Too hard: loss-making | 2026-12-22 |
| M237 | ~~UNIT~~ | telecom_cable | see industry | Duet | done | Too hard: loss-making; heavy debt, negative equity | 2026-12-22 |
| M238 | ~~TDAY~~ | media_entertainment | see industry | Duet | done | Too hard: loss-making; shrinking print, debt | 2026-12-22 |
| M239 | ~~BKSY~~ | tech_hardware | see industry | Duet | done | Too hard: loss-making | 2026-12-22 |
| M240 | ~~VPG~~ | tech_hardware | see industry | Duet | done | Too hard: loss-making after a run-up | 2026-12-22 |
| M241 | ~~GTM~~ | software | see industry | Duet | done | Too hard (shrinking, value about equal to debt), buy $— vs $2.30 (—) | 2026-12-22 |
| M242 | ~~KOPN~~ | semiconductors | see industry | Duet | done | Too hard: break-even, very high multiple | 2026-12-22 |
| M243 | ~~AMCX~~ | telecom_cable | see industry | Duet | done | Too hard: loss-making; shrinking cable TV, debt | 2026-12-22 |
| M244 | ~~GOGO~~ | telecom_cable | see industry | Duet | done | Too hard: loss-making; debt | 2026-12-22 |
| M245 | ~~SPIR~~ | telecom_cable | see industry | Duet | done | Too hard: loss-making; profit was a one-off sale | 2026-12-22 |
| M247 | ~~AVNW~~ | tech_hardware | see industry | Duet | done | Too hard: break-even, thin margin | 2026-12-22 |
| M248 | ~~ANGI~~ | media_entertainment | see industry | Duet | done | Too hard: loss-making after write-down | 2026-12-22 |
| M249 | ~~DDD~~ | software | see industry | Duet | done | Too hard: loss-making | 2026-12-22 |
| M250 | ~~AIOT~~ | tech_hardware | see industry | Duet | done | Too hard: loss-making; debt | 2026-12-22 |
| M251 | ~~SSTK~~ | it_services | see industry | Duet | done | Too hard: loss-making; business changing shape | 2026-12-22 |
| M252 | ~~RFIL~~ | tech_hardware | see industry | Duet | done | Too hard: thin margin, very high multiple | 2026-12-22 |
| M-note7 | — | — | — | Duet | note | Added 2026-12-22 18:35 UTC (coordinator: profitable US tech/comm under $5B still missing). Checked every remaining US name in data/company_industries.csv: the only ones still profitable on Webull TTM are under ~$0.1B (NTWK, WFCF, WETH and smaller), so this list gives quick verdicts to the larger names that turned loss-making. DOCS ($5.4B) left to the health care lane; IRDM not on Webull. | 2026-12-22 |
| M253 | ~~NMRK~~ | real_estate | see industry | Duet | done | Watch, buy $4.03 vs $10.57 (~3%/yr) | 2026-12-22 |
| M254 | ~~GTY~~ | real_estate | see industry | Duet | done | Watch, buy $11.82 vs $28.25 (~9%/yr) | 2026-12-22 |
| M255 | ~~RLJ~~ | real_estate | see industry | Duet | done | Watch, buy $3.53 vs $11.74 (~0%/yr) | 2026-12-22 |
| M256 | ~~EFC~~ | real_estate | see industry | Duet | done | Too hard: levered mortgage and credit investor | 2026-12-22 |
| M257 | ~~CBL~~ | real_estate | see industry | Duet | done | Watch, buy $11.88 vs $48.23 (~-2%/yr) | 2026-12-22 |
| M258 | ~~UMH~~ | real_estate | see industry | Duet | done | Watch, buy $4.02 vs $14.46 (~8%/yr) | 2026-12-22 |
| M259 | ~~ALX~~ | real_estate | see industry | Duet | done | Watch, buy $50.08 vs $241.90 (~0%/yr) | 2026-12-22 |
| M260 | ~~IIPR~~ | real_estate | see industry | Duet | done | Watch, buy $15.07 vs $44.59 (~5%/yr) | 2026-12-22 |
| M261 | ~~AAT~~ | real_estate | see industry | Duet | done | Watch, buy $4.01 vs $19.18 (~0%/yr) | 2026-12-22 |
| M262 | ~~LADR~~ | real_estate | see industry | Duet | done | Too hard: commercial real estate lender | 2026-12-22 |
| M263 | ~~CSR~~ | real_estate | see industry | Duet | done | Watch, buy $11.94 vs $58.53 (~4%/yr) | 2026-12-22 |
| M264 | ~~DEA~~ | real_estate | see industry | Duet | done | Watch, buy $4.95 vs $20.71 (~1%/yr) | 2026-12-22 |
| M265 | ~~IRS~~ | real_estate | see industry | Duet | done | Too hard: Argentina, inflation-adjusted accounts | 2026-12-22 |
| M266 | ~~ORC~~ | real_estate | see industry | Duet | done | Too hard: levered mortgage-rate bet | 2026-12-22 |
| M267 | ~~MMI~~ | real_estate | see industry | Duet | done | Watch, buy $18.12 vs $21.82 (~16%/yr) Annual-report check 12-22: buy $18.12 held. | 2026-12-22 |
| M268 | ~~PSTL~~ | real_estate | see industry | Duet | done | Watch, buy $8.40 vs $22.68 (~5%/yr) | 2026-12-22 |
| M269 | ~~CTO~~ | real_estate | see industry | Duet | done | Watch, buy $6.86 vs $18.92 (~3%/yr) | 2026-12-22 |
| M270 | ~~PMT~~ | real_estate | see industry | Duet | done | Too hard: levered mortgage and servicing-rights bet | 2026-12-22 |
| M271 | ~~BFS~~ | real_estate | see industry | Duet | done | Watch, buy $8.23 vs $27.56 (~4%/yr) | 2026-12-22 |
| M272 | ~~CLDT~~ | real_estate | see industry | Duet | done | Watch, buy $0.71 vs $13.06 (~1%/yr) | 2026-12-22 |
| M273 | ~~SAFE~~ | real_estate | see industry | Duet | done | Too hard: levered long-duration ground leases | 2026-12-22 |
| M274 | ~~FPH~~ | real_estate | see industry | Duet | done | Too hard: lumpy land sales | 2026-12-22 |
| M275 | ~~CRESY~~ | real_estate | see industry | Duet | done | Too hard: Argentina, holding company | 2026-12-22 |
| M276 | ~~UHT~~ | real_estate | see industry | Duet | done | Watch, buy $6.40 vs $37.11 (~4%/yr) | 2026-12-22 |
| M277 | ~~TRTX~~ | real_estate | see industry | Duet | done | Too hard: levered commercial real estate lender | 2026-12-22 |
| M278 | ~~XRN~~ | real_estate | see industry | Duet | done | Watch, buy $9.61 vs $37.57 (~3%/yr) | 2026-12-22 |
| M279 | ~~OLP~~ | real_estate | see industry | Duet | done | Watch, buy $2.03 vs $20.59 (~6%/yr) | 2026-12-22 |
| M280 | ~~CHCT~~ | real_estate | see industry | Duet | done | Watch, buy $0.75 vs $15.75 (~6%/yr) | 2026-12-22 |
| M281 | ~~GOOD~~ | real_estate | see industry | Duet | done | Watch, buy $2.76 vs $8.73 (~4%/yr) | 2026-12-22 |
| M282 | ~~TRC~~ | real_estate | see industry | Duet | done | Too hard: long-dated land development | 2026-12-22 |
| M283 | ~~FPI~~ | real_estate | see industry | Duet | done | Watch, buy $1.40 vs $9.78 (~1%/yr) | 2026-12-22 |
| M284 | ~~BRSP~~ | real_estate | see industry | Duet | done | Too hard: levered commercial real estate lender | 2026-12-22 |
| M285 | ~~TCI~~ | real_estate | see industry | Duet | done | Too hard: controlled company, tiny float | 2026-12-22 |
| M286 | ~~ARL~~ | real_estate | see industry | Duet | done | Too hard: controlled company, tiny float | 2026-12-22 |
| M287 | ~~PINE~~ | real_estate | see industry | Duet | done | Watch, buy $4.52 vs $16.50 (~2%/yr) | 2026-12-22 |
| M288 | ~~ALCO~~ | real_estate | see industry | Duet | done | Too hard: business in transition | 2026-12-22 |
| M289 | ~~REFI~~ | real_estate | see industry | Duet | done | Too hard: lender to cannabis companies | 2026-12-22 |
| M290 | ~~ACRE~~ | real_estate | see industry | Duet | done | Too hard: levered commercial real estate lender | 2026-12-22 |
| M291 | ~~AIV~~ | real_estate | see industry | Duet | done | Too hard: in liquidation | 2026-12-22 |
| M292 | ~~SEVN~~ | real_estate | see industry | Duet | done | Too hard: levered commercial real estate lender | 2026-12-22 |
| M293 | ~~CHCI~~ | real_estate | see industry | Duet | done | Watch, buy $11.81 vs $14.91 (~11%/yr) Annual-report check 12-22: buy $11.81 held. | 2026-12-22 |
| M294 | ~~SUNS~~ | real_estate | see industry | Duet | done | Too hard: commercial real estate lender, too new | 2026-12-22 |
| M295 | ~~DOUG~~ | real_estate | see industry | Duet | done | Too hard: loss-making except one-off gains | 2026-12-22 |
| M296 | ~~AXR~~ | real_estate | see industry | Duet | done | Too hard: lumpy land sales | 2026-12-22 |
| M297 | ~~NLOP~~ | real_estate | see industry | Duet | done | Too hard: in wind-down | 2026-12-22 |
| M-note8 | — | — | — | Duet | note | Added 2026-12-22 19:05 UTC (coordinator: tech is finished, switch to US-listed REITs and real estate under $2B with no verdict, profitable first, biggest first). The financials & REITs mid/small lane (FM rows) had no open rows on any of these names when added. Left out: VMET (mineral royalties, not real estate), loss-makers (later list). Mortgage REITs kept in size order. | 2026-12-22 |
| M298 | ~~STRW~~ | real_estate | see industry | Duet | done | Watch, buy $3.21 vs $12.29 (~9%/yr) | 2026-12-22 |
| M299 | ~~LPA~~ | real_estate | see industry | Duet | done | Too hard: tiny float, Latin America | 2026-12-22 |
| M300 | ~~IOR~~ | real_estate | see industry | Duet | done | Too hard: controlled company, tiny float | 2026-12-22 |
| M301 | ~~SELF~~ | real_estate | see industry | Duet | done | Too hard: micro cap | 2026-12-22 |
| M302 | ~~INTG~~ | real_estate | see industry | Duet | done | Too hard: controlled company, negative equity | 2026-12-22 |
| M303 | ~~LOAN~~ | real_estate | see industry | Duet | done | Too hard: micro-cap lender | 2026-12-22 |
| M304 | ~~MDRR~~ | real_estate | see industry | Duet | done | Too hard: micro cap, sale gains | 2026-12-22 |
| M305 | ~~BXMT~~ | real_estate | see industry | Duet | done | Too hard: levered commercial real estate lender | 2026-12-22 |
| M306 | ~~ARR~~ | real_estate | see industry | Duet | done | Too hard: levered mortgage-rate bet | 2026-12-22 |
| M307 | ~~DEI~~ | real_estate | see industry | Duet | done | Too hard: office and apartment landlord, heavy debt | 2026-12-22 |
| M308 | ~~ESBA~~ | real_estate | see industry | Duet | done | Too hard: same company as ESRT | 2026-12-22 |
| M309 | ~~NHP~~ | real_estate | see industry | Duet | done | Too hard: healthcare REIT, GAAP loss | 2026-12-22 |
| M310 | ~~GNL~~ | real_estate | see industry | Duet | done | Too hard: heavily indebted net-lease REIT | 2026-12-22 |
| M311 | ~~PDM~~ | real_estate | see industry | Duet | done | Too hard: office REIT, GAAP loss | 2026-12-22 |
| M312 | ~~OPEN~~ | real_estate | see industry | Duet | done | Too hard: loss-making home flipper | 2026-12-22 |
| M313 | ~~INN~~ | real_estate | see industry | Duet | done | Too hard: hotel REIT, GAAP loss | 2026-12-22 |
| M314 | ~~JBGS~~ | real_estate | see industry | Duet | done | Too hard: office and apartment landlord, GAAP loss | 2026-12-22 |
| M315 | ~~SKYH~~ | real_estate | see industry | Duet | done | Too hard: early-stage, not yet profitable | 2026-12-22 |
| M316 | ~~SVC~~ | real_estate | see industry | Duet | done | Too hard: hotel and net-lease REIT, heavy losses | 2026-12-22 |
| M317 | ~~MFA~~ | real_estate | see industry | Duet | done | Too hard: levered mortgage and credit bet | 2026-12-22 |
| M318 | ~~IVR~~ | real_estate | see industry | Duet | done | Too hard: levered mortgage-rate bet | 2026-12-22 |
| M319 | ~~CIM~~ | real_estate | see industry | Duet | done | Too hard: levered mortgage and credit bet | 2026-12-22 |
| M320 | ~~BDN~~ | real_estate | see industry | Duet | done | Too hard: office REIT, GAAP loss | 2026-12-22 |
| M321 | ~~FBRT~~ | real_estate | see industry | Duet | done | Too hard: levered commercial real estate lender | 2026-12-22 |
| M322 | ~~FVR~~ | real_estate | see industry | Duet | done | Too hard: new REIT, GAAP loss | 2026-12-22 |
| M323 | ~~AHRT~~ | real_estate | see industry | Duet | done | Too hard: mixed-use REIT, GAAP loss | 2026-12-22 |
| M324 | ~~ADAM~~ | real_estate | see industry | Duet | done | Too hard: levered mortgage and credit bet | 2026-12-22 |
| M325 | ~~HPP~~ | real_estate | see industry | Duet | done | Too hard: office REIT, heavy losses | 2026-12-22 |
| M326 | ~~AGNT~~ | real_estate | see industry | Duet | done | Too hard: loss-making brokerage | 2026-12-22 |
| M327 | ~~ILPT~~ | real_estate | see industry | Duet | done | Too hard: warehouse REIT, very heavy debt | 2026-12-22 |
| M328 | ~~ACTG~~ | real_estate | see industry | Duet | done | Too hard: not real estate; GAAP loss | 2026-12-22 |
| M329 | ~~NXRT~~ | real_estate | see industry | Duet | done | Too hard: apartment REIT, GAAP loss | 2026-12-22 |
| M330 | ~~BOC~~ | real_estate | see industry | Duet | done | Too hard: not real estate; GAAP loss | 2026-12-22 |
| M331 | ~~REAX~~ | real_estate | see industry | Duet | done | Too hard: loss-making brokerage | 2026-12-22 |
| M332 | ~~OPI~~ | real_estate | see industry | Duet | done | Too hard: office REIT, heavy losses | 2026-12-22 |
| M333 | ~~MLP~~ | real_estate | see industry | Duet | done | Too hard: loss-making land company | 2026-12-22 |
| M334 | ~~RWT~~ | real_estate | see industry | Duet | done | Too hard: levered mortgage and credit bet | 2026-12-22 |
| M335 | ~~KREF~~ | real_estate | see industry | Duet | done | Too hard: levered commercial real estate lender | 2026-12-22 |
| M336 | ~~LAND~~ | real_estate | see industry | Duet | done | Too hard: farmland REIT, GAAP loss | 2026-12-22 |
| M337 | ~~BRT~~ | real_estate | see industry | Duet | done | Too hard: apartment REIT, GAAP loss | 2026-12-22 |
| M338 | ~~CMTG~~ | real_estate | see industry | Duet | done | Too hard: levered commercial real estate lender with big losses | 2026-12-22 |
| M339 | ~~NXDT~~ | real_estate | see industry | Duet | done | Too hard: holding company, big losses | 2026-12-22 |
| M340 | ~~ONL~~ | real_estate | see industry | Duet | done | Too hard: office wind-down, losses | 2026-12-22 |
| M341 | ~~ABR~~ | real_estate | see industry | Duet | done | Too hard: levered apartment-loan lender in distress | 2026-12-22 |
| M342 | ~~BHR~~ | real_estate | see industry | Duet | done | Too hard: hotel REIT, heavy losses | 2026-12-22 |
| M343 | ~~MITT~~ | real_estate | see industry | Duet | done | Too hard: levered mortgage and credit bet | 2026-12-22 |
| M344 | ~~ACR~~ | real_estate | see industry | Duet | done | Too hard: levered commercial real estate lender with big losses | 2026-12-22 |
| M-note9 | — | — | — | Duet | note | Added 2026-12-22 20:35 UTC: rest of the US real estate folder under $2B with no verdict (small profitable names first, then loss-makers by size). No open FM rows on these. Left out as not real estate despite the csv folder: VMET (mineral royalties), MSB (iron ore royalty trust), JYNT (chiropractic clinics), APPS, IDCC, DLB. Micro caps under ~$0.02B left out. | 2026-12-22 |
| M345 | ~~BSRT~~ | real_estate | see industry | Duet | done | Watch, buy $5.93 vs $8.75 (~9%/yr). Quarterly-report check 2026-12-23: owner earnings were overstated ($90M; interest was added back to cash flow that had not deducted it). From the Q3 2026 release they are ~$58M, against $731M of debt; value ~$0.49 a unit. Now Too hard: debt about equal to the business. | 2026-12-23 |
| M346 | ~~NREF~~ | real_estate | see industry | Duet | done | Too hard: levered property lender, external manager | 2026-12-22 |
| M347 | ~~EARN~~ | real_estate | see industry | Duet | done | Too hard: levered credit fund | 2026-12-22 |
| M348 | ~~AOMR~~ | real_estate | see industry | Duet | done | Too hard: levered mortgage and credit bet | 2026-12-22 |
| M349 | ~~LFT~~ | real_estate | see industry | Duet | done | Too hard: levered apartment-loan lender with big losses | 2026-12-22 |
| M350 | ~~FSV~~ | real_estate | see industry | Duet | done | Watch, buy $53.94 vs $152.73 (~4%/yr) | 2026-12-22 |
| M351 | ~~CIGI~~ | real_estate | see industry | Duet | done | Watch, buy $1.80 vs $93.61 (~2%/yr) | 2026-12-22 |
| M352 | ~~VTMX~~ | real_estate | see industry | Duet | done | Watch, buy $13.17 vs $36.04 (~4%/yr) | 2026-12-22 |
| M353 | ~~LND~~ | materials | see industry | Duet | done | Too hard: lumpy farm sales, Brazil | 2026-12-22 |
| M354 | ~~SRL~~ | real_estate | see industry | Duet | done | Too hard: not real estate; royalty holding company | 2026-12-22 |
| M355 | ~~DUO~~ | real_estate | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M356 | ~~LGPS~~ | homebuilders | see industry | Duet | done | Too hard: micro cap | 2026-12-22 |
| M357 | ~~PETZ~~ | real_estate | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M358 | ~~RITR~~ | real_estate | see industry | Duet | done | Too hard: micro cap, collapse | 2026-12-22 |
| M359 | ~~OMSW~~ | real_estate | see industry | Duet | done | Too hard: micro cap, collapse | 2026-12-22 |
| M-note10 | — | — | — | Duet | note | Added 2026-12-22 21:10 UTC (coordinator: foreign US-listed real estate and REITs of any size with no verdict, then US communication services under $2B). Checked every foreign filer in data/company_industries.csv with a real estate SEC code or name. Already done: BEKE, IRS, CRESY, LPA, BN (too hard 2026-12-21; BNH/BNJ are its notes), BAM. Left out: BPYPM-BPYPP (preferred units of Brookfield Property Partners), VMET (mineral royalties), LRE (not on Webull). No other lane owns these rows. | 2026-12-22 |
| M360 | ~~GLIBA~~ | telecom_cable | see industry | Duet | done | Watch, buy $5.37 vs $23.65 (~-4%/yr) | 2026-12-22 |
| M361 | ~~NMAX~~ | media_entertainment | see industry | Duet | done | Watch, buy $1.44 vs $6.80 (~-22%/yr) | 2026-12-22 |
| M362 | ~~XMAX~~ | internet_platforms | see industry | Duet | done | Too hard: tiny revenue, rich price | 2026-12-22 |
| M363 | ~~KVHI~~ | telecom_cable | see industry | Duet | done | Too hard: about break-even | 2026-12-22 |
| M364 | ~~PXLW~~ | media_entertainment | see industry | Duet | done | Too hard: one-off profit, shrinking Second look 2026-12-22: Pixelworks: TTM GAAP earnings $10.98 a share against a latest-quarter loss of $4.08; the TTM figure is a one-off gain. No steady owner earnings to value. Stays Too hard. | 2026-12-22 |
| M365 | ~~SWAG~~ | media_entertainment | see industry | Duet | done | Too hard: micro cap, thin profit | 2026-12-22 |
| M366 | ~~TOON~~ | media_entertainment | see industry | Duet | done | Too hard: micro cap, one-off profit | 2026-12-22 |
| M367 | ~~WBTN~~ | media_entertainment | see industry | Duet | done | Too hard: loss-making | 2026-12-22 |
| M368 | ~~PUBM~~ | internet_platforms | see industry | Duet | done | Too hard: about break-even | 2026-12-22 |
| M369 | ~~NXDR~~ | internet_platforms | see industry | Duet | done | Too hard: loss-making | 2026-12-22 |
| M370 | ~~ANGX~~ | media_entertainment | see industry | Duet | done | Too hard: loss-making | 2026-12-22 |
| M371 | ~~BMBL~~ | internet_platforms | see industry | Duet | done | Too hard: heavy losses | 2026-12-22 |
| M372 | ~~PLTK~~ | media_entertainment | see industry | Duet | done | Too hard: loss-making, heavy debt | 2026-12-22 |
| M373 | ~~DJT~~ | media_entertainment | see industry | Duet | done | Too hard: heavy losses | 2026-12-22 |
| M374 | ~~FUBO~~ | media_entertainment | see industry | Duet | done | Too hard: loss-making | 2026-12-22 |
| M375 | ~~SHEN~~ | telecom_cable | see industry | Duet | done | Too hard: loss-making, heavy fiber spending | 2026-12-22 |
| M376 | ~~GRPN~~ | media_entertainment | see industry | Duet | done | Too hard: loss-making, negative equity | 2026-12-22 |
| M377 | ~~STRZ~~ | media_entertainment | see industry | Duet | done | Too hard: heavy losses | 2026-12-22 |
| M378 | ~~SSP~~ | media_entertainment | see industry | Duet | done | Too hard: heavy losses and debt | 2026-12-22 |
| M379 | ~~CCOI~~ | telecom_cable | see industry | Duet | done | Too hard: heavy losses, negative equity | 2026-12-22 |
| M380 | ~~LEE~~ | media_entertainment | see industry | Duet | done | Too hard: loss-making, negative equity | 2026-12-22 |
| M381 | ~~NCMI~~ | media_entertainment | see industry | Duet | done | Too hard: loss-making | 2026-12-22 |
| M382 | ~~BLND~~ | internet_platforms | see industry | Duet | done | Too hard: loss-making | 2026-12-22 |
| M383 | ~~OPTU~~ | telecom_cable | see industry | Duet | done | Too hard: huge losses and debt | 2026-12-22 |
| M384 | ~~TTGT~~ | telecom_cable | see industry | Duet | done | Too hard: heavy losses | 2026-12-22 |
| M385 | ~~FLNT~~ | media_entertainment | see industry | Duet | done | Too hard: loss-making | 2026-12-22 |
| M386 | ~~SIDU~~ | telecom_cable | see industry | Duet | done | Too hard: loss-making, early stage | 2026-12-22 |
| M387 | ~~HCAT~~ | internet_platforms | see industry | Duet | done | Too hard: loss-making | 2026-12-22 |
| M388 | ~~DSC~~ | internet_platforms | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M389 | ~~PODC~~ | internet_platforms | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M390 | ~~BZFD~~ | telecom_cable | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M391 | ~~IHRT~~ | media_entertainment | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M392 | ~~TZOO~~ | media_entertainment | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M393 | ~~MDIA~~ | media_entertainment | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M394 | ~~CNVS~~ | media_entertainment | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M395 | ~~IZEA~~ | media_entertainment | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M396 | ~~RDI~~ | media_entertainment | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M397 | ~~SGA~~ | media_entertainment | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M398 | ~~GAIA~~ | media_entertainment | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M399 | ~~THRY~~ | media_entertainment | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M400 | ~~TSQ~~ | media_entertainment | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M401 | ~~GOAI~~ | internet_platforms | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M402 | ~~ELWT~~ | telecom_cable | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M403 | ~~IPM~~ | internet_platforms | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M404 | ~~CABO~~ | telecom_cable | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M405 | ~~BBGI~~ | media_entertainment | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M406 | ~~NXPL~~ | telecom_cable | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M407 | ~~PAAI~~ | telecom_cable | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M408 | ~~TEAD~~ | internet_platforms | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M409 | ~~FABC~~ | telecom_cable | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M410 | ~~UONE~~ | media_entertainment | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M411 | ~~IQST~~ | telecom_cable | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M412 | ~~GITS~~ | internet_platforms | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M413 | ~~CDLX~~ | internet_platforms | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M414 | ~~SURG~~ | telecom_cable | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M415 | ~~YYAI~~ | internet_platforms | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M416 | ~~TWAV~~ | internet_platforms | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M417 | ~~INUV~~ | media_entertainment | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M418 | ~~MYSE~~ | telecom_cable | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M419 | ~~CNET~~ | internet_platforms | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M420 | ~~CSAI~~ | internet_platforms | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M421 | ~~OBAI~~ | telecom_cable | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M422 | ~~IPDN~~ | internet_platforms | see industry | Duet | done | Too hard: micro cap, losses | 2026-12-22 |
| M-note11 | — | — | — | Duet | note | Added 2026-12-22 21:40 UTC (coordinator: US communication services under $2B with no verdict: media, publishing, advertising, telecom, cable, entertainment). From media_entertainment, telecom_cable and internet_platforms in data/company_industries.csv, US filers only. Left out: over $2B (LILA $2.05B, RUM, AMC, CSQR, PPLI, LION, BSP, SPCX), SPACs (BIII, TRAD, WTG), CTGG (Qwest notes). No other lane owns these rows. | 2026-12-22 |
| M423 | ~~AMC~~ | media_entertainment | see industry | Duet | done | Too hard: loss-making, heavy debt | 2026-12-22 |
| M424 | ~~RUM~~ | internet_platforms | see industry | Duet | done | Too hard: loss-making | 2026-12-22 |
| M425 | ~~LILA~~ | telecom_cable | see industry | Duet | done | Too hard: loss-making, heavy debt | 2026-12-22 |
| M426 | ~~MKSI~~ | semiconductors | see industry | Duet | done | Watch, buy $55.36 vs $195.13 (~0%/yr) | 2026-12-22 |
| M427 | ~~SMTC~~ | semiconductors | see industry | Duet | done | Watch, buy $41.07 vs $117.24 (~-2%/yr) | 2026-12-22 |
| M428 | ~~HNGE~~ | it_services | see industry | Duet | done | Watch, buy $37.53 vs $131.51 (~-4%/yr) | 2026-12-22 |
| M429 | ~~DBX~~ | software | see industry | Duet | done | Watch, buy $6.04 vs $35.45 (~-4.5%/yr) | 2026-12-22 |
| M430 | ~~VICR~~ | tech_hardware | see industry | Duet | done | Watch, buy $36.86 vs $132.67 (~-9%/yr) | 2026-12-22 |
| M431 | ~~PEGA~~ | software | see industry | Duet | done | Watch, buy $16.88 vs $28.06 (~6%/yr) | 2026-12-22 |
| M432 | ~~KD~~ | it_services | see industry | Duet | done | Watch, buy $2.74 vs $17.39 (~-6%/yr) | 2026-12-22 |
| M433 | ~~DXC~~ | it_services | see industry | Duet | done | Watch, buy $5.18 vs $14.89 (~7%/yr) | 2026-12-22 |
| M434 | ~~EVTC~~ | it_services | see industry | Duet | done | Watch, buy $6.20 vs $29.56 (~4%/yr) | 2026-12-22 |
| M435 | ~~INOD~~ | it_services | see industry | Duet | done | Watch, buy $16.44 vs $32.22 (~1.5%/yr) | 2026-12-22 |
| M436 | ~~FROG~~ | software | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M437 | ~~NAVN~~ | software | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M438 | ~~SLAB~~ | semiconductors | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M439 | ~~AUR~~ | it_services | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M440 | ~~TTAN~~ | software | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M441 | ~~PI~~ | tech_hardware | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M442 | ~~BRZE~~ | software | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M443 | ~~SYNA~~ | semiconductors | see industry | Duet | done | Too hard: loss-making on Webull TTM. Second look 2026-12-22: the big FY2026 loss is a $423M tax write-off, but operating profit is negative every quarter too (-$13M to -$16M); only ~$55M a year before acquired amortization, against a ~$5.2B EV (~100x). Stays Too hard. | 2026-12-22 |
| M444 | ~~MXL~~ | semiconductors | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M445 | ~~MBLY~~ | software | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M446 | ~~LION~~ | media_entertainment | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M447 | ~~QBTS~~ | tech_hardware | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M448 | ~~FSLY~~ | software | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M449 | ~~APLD~~ | it_services | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M450 | ~~INTA~~ | software | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M451 | ~~PPLI~~ | internet_platforms | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M452 | ~~AAOI~~ | semiconductors | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M453 | ~~ONDS~~ | tech_hardware | see industry | Duet | done | Too hard: no real operating profit | 2026-12-22 |
| M454 | ~~LASR~~ | semiconductors | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M455 | ~~AMPL~~ | software | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M456 | ~~INFQ~~ | it_services | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M457 | ~~NVTS~~ | semiconductors | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M458 | ~~ASAN~~ | software | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M459 | ~~CERT~~ | software | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M460 | ~~AMBA~~ | semiconductors | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M461 | ~~CLVT~~ | it_services | see industry | Duet | done | Too hard: loss-making on Webull TTM. Second look 2026-12-22: valued on cash flow (~$400M owner earnings vs ~$5.3B EV), but the $4.1B of debt is worth more than the business; stays Too hard. | 2026-12-22 |
| M462 | ~~QUBT~~ | software | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M463 | ~~ALKT~~ | software | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M464 | ~~SOUN~~ | software | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M465 | ~~EVLV~~ | tech_hardware | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M466 | ~~COUR~~ | software | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M467 | ~~NABL~~ | software | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M468 | ~~TRIP~~ | internet_platforms | see industry | Duet | done | Second look 2026-12-22: Watch, buy $1.77 vs $7.50 (~-7%/yr). The loss is mainly a $374M write-down; cash flow is real (was Too hard: loss-making on Webull TTM). | 2026-12-22 |
| M469 | ~~PAR~~ | tech_hardware | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M470 | ~~BBAI~~ | software | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M471 | ~~AI~~ | software | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M472 | ~~AOSL~~ | semiconductors | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M473 | ~~CEVA~~ | semiconductors | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M474 | ~~SABR~~ | internet_platforms | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M475 | ~~NTGR~~ | tech_hardware | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M476 | ~~ADTN~~ | tech_hardware | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M477 | ~~SPT~~ | software | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M478 | ~~LPTH~~ | semiconductors | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M479 | ~~INDI~~ | semiconductors | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M480 | ~~SLDP~~ | tech_hardware | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M481 | ~~XPER~~ | software | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M482 | ~~CMRC~~ | software | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M483 | ~~KDK~~ | it_services | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M484 | ~~ENVX~~ | tech_hardware | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M485 | ~~UIS~~ | it_services | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M486 | ~~NNDM~~ | tech_hardware | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M487 | ~~XRX~~ | tech_hardware | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M488 | ~~PDYN~~ | software | see industry | Duet | done | Too hard: loss-making on Webull TTM | 2026-12-22 |
| M489 | ~~HUCK~~ | software | see industry | Duet | done | Too hard: no real operating profit | 2026-12-22 |
| M490 | ~~MVST~~ | tech_hardware | see industry | Duet | done | Too hard: loss-making on Webull TTM, under ~$0.1B | 2026-12-22 |
| M491 | ~~NXTT~~ | it_services | see industry | Duet | done | Too hard: no real operating profit | 2026-12-22 |
| M492 | ~~MVIS~~ | tech_hardware | see industry | Duet | done | Too hard: loss-making on Webull TTM, under ~$0.1B | 2026-12-22 |
| M493 | ~~NEON~~ | tech_hardware | see industry | Duet | done | Too hard: loss-making on Webull TTM, under ~$0.1B | 2026-12-22 |
| M-note12 | — | — | — | Duet | note | Added 2026-12-22 22:15 UTC (Murphy: "Continue all studies"). Tech and comm names in data/company_industries.csv with no folder, no queue row and no watchlist row, checked on Webull (market value 2026-12-22). Several mid caps (MKSI, SMTC, HNGE, DBX, FROG) had only an industry-table mention. HELE (Helen of Troy, consumer goods) left to the consumer lane. Real estate over $2B left to the financials and REITs mid/small lane. | 2026-12-22 |
| FM-01 | ~~MKL~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $1,208.67 (~10.5%/yr at $1,838.85) | 2026-12-22 |
| FM-02 | ~~FCNCA~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $1,308.39 (~9.7%/yr at $1,953.84); filing check lowered it (preferred stock / shares) | 2026-12-22 |
| FM-03 | ~~LPLA~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-22: Watch, buy price $178.96 (~12%/yr at $247.39) | 2026-12-22 |
| FM-04 | ~~SOFI~~ | consumer_finance | neutral | Duet | done | Done 2026-12-22: Too hard (only 2 profitable years, ROE 6-8%); paper buy $4.48 vs $13.06 | 2026-12-22 |
| FM-05 | ~~RGA~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $162.43 (~10%/yr at $246.37) | 2026-12-22 |
| FM-06 | ~~JLL~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $177.93 (~4.5%/yr at $347.44) | 2026-12-22 |
| FM-07 | ~~LAMR~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $75.69 (~6.7%/yr at $151.74) | 2026-12-22 |
| FM-08 | ~~OHI~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $23.65 (~7%/yr at $48.00) | 2026-12-22 |
| FM-09 | ~~SUI~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $57.09 (~6%/yr at $119.74) | 2026-12-22 |
| FM-10 | ~~EQH~~ | insurance | neutral | Duet | done | Done 2026-12-22: Too hard (negative book, GAAP profit swings with annuity hedges) | 2026-12-22 |
| FM-11 | ~~RNR~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $211.53 (~10.2%/yr at $320.48); filing check lowered it (preferred stock / shares) | 2026-12-22 |
| FM-12 | ~~PNFP~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $71.54 (~15.5%/yr at $85.13) | 2026-12-22 |
| FM-13 | ~~AFG~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $85.68 (~8.4%/yr at $145.09) | 2026-12-22 |
| FM-14 | ~~AMH~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $13.87 (~6.6%/yr at $33.02) | 2026-12-22 |
| FM-15 | ~~RYAN~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $28.00 (~11%/yr at $46.22) | 2026-12-22 |
| FM-16 | ~~UNM~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $54.48 (~11.7%/yr at $74.77) | 2026-12-22 |
| FM-17 | ~~FNF~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $31.15 (~11.8%/yr at $42.49) | 2026-12-22 |
| FM-18 | ~~GLPI~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $20.38 (~11.7%/yr at $37.22; intrinsic $48.94) | 2026-12-22 |
| FM-19 | ~~EVR~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-22: Watch, buy price $150.93 (~6.3%/yr at $279.52) | 2026-12-22 |
| FM-20 | ~~JEF~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-22: Watch, buy price $21.66 (~8.2%/yr at $42.24) | 2026-12-22 |
| FM-21 | ~~CUBE~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $18.40 (~6.2%/yr at $43.29) | 2026-12-22 |
| FM-22 | ~~SF~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-22: Watch, buy price $37.52 (~8.7%/yr at $64.39); filing check lowered it (preferred stock / shares) | 2026-12-22 |
| FM-23 | ~~FHN~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $12.76 (~8.4%/yr at $20.23); filing check lowered it (preferred stock / shares) | 2026-12-22 |
| FM-24 | ~~AMG~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-22: Watch, buy price $166.30 (~4.9%/yr at $384.35) | 2026-12-22 |
| FM-25 | ~~ADC~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $27.25 (~5.5%/yr at $71.95) | 2026-12-22 |
| FM-26 | ~~ORI~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $25.84 (~10%/yr at $37.92) | 2026-12-22 |
| FM-27 | ~~BRX~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $6.86 (~3.4%/yr at $29.42) | 2026-12-22 |
| FM-28 | ~~WTFC~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $97.24 (~13.1%/yr at $130.65) | 2026-12-22 |
| FM-29 | ~~RHP~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $38.66 (~5%/yr at $127.32) | 2026-12-22 |
| FM-30 | ~~UMBF~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $92.79 (~14.9%/yr at $114.77); filing check lowered it (preferred stock / shares). Doc https://claude.ai/artifact/1YzzTjSYazJviYv4SUbunj | 2026-12-22 |
| FM-31 | ~~SSB~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $68.88 (~14.3%/yr at $86.68) | 2026-12-22 |
| FM-32 | ~~BPOP~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $91.52 (~11.4%/yr at $130.23); filing check lowered it (preferred stock / shares) | 2026-12-22 |
| FM-33 | ~~VIRT~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-22: Watch, buy price $28.36 (~4.6%/yr at $52.21 on normal EPS) | 2026-12-22 |
| FM-34 | ~~ONB~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $15.18 (~11.6%/yr at $21.18); filing check lowered it (preferred stock / shares) | 2026-12-22 |
| FM-35 | ~~NNN~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $17.72 (~9%/yr at $40.80) | 2026-12-22 |
| FM-36 | ~~VOYA~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $54.84 (~8%/yr at $87.93) | 2026-12-22 |
| FM-37 | ~~PRI~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $198.80 (~13.1%/yr at $258.07) | 2026-12-22 |
| FM-38 | ~~THG~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $107.23 (~5.6%/yr at $225.09) | 2026-12-22 |
| FM-39 | ~~REXR~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $17.93 (~7.8%/yr at $36.06) | 2026-12-22 |
| FM-40 | ~~FR~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $21.98 (~5.4%/yr at $55.69) | 2026-12-22 |
| FM-41 | ~~PB~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $39.30 (~10.9%/yr at $61.61) | 2026-12-22 |
| FM-42 | ~~AXS~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $65.02 (~9.8%/yr at $99.12); filing check lowered it (preferred stock / shares) | 2026-12-22 |
| FM-43 | ~~STAG~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $13.04 (~5.6%/yr at $36.66) | 2026-12-22 |
| FM-44 | ~~COLB~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $17.37 (~10.1%/yr at $25.51) | 2026-12-22 |
| FM-45 | ~~VNO~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Too hard (Manhattan office transition and big developments; paper EV/OE ~25x) | 2026-12-22 |
| FM-46 | ~~VCTR~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-22: Watch, buy price $53.50 (~4%/yr at $109.60) | 2026-12-22 |
| FM-47 | ~~HR~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Rejected (cash flow per share falling; ~1%/yr even on generous numbers) | 2026-12-22 |
| FM-48 | ~~WAL~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $62.59 (~19.9%/yr at $62.88; at the buy price). Doc https://claude.ai/artifact/SdLVFsFGREEGVaqmAGKA3d | 2026-12-22 |
| FM-48-full | ~~WAL~~ | banks | neutral | Duet | done | Done 2026-12-24 (full 10-year deep dive for Murphy): Watch, buy price $52.36 (was $60.18; price $62.76, 20% above). Review after Q4 2026 results, second half of January 2027 | 2026-12-24 |
| FM-49 | ~~BOKF~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $71.56 (~9.5%/yr at $110.91) | 2026-12-22 |
| FM-50 | ~~VLY~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $7.00 (~9.3%/yr at $12.10); filing check lowered it (preferred stock / shares) | 2026-12-22 |
| FM-51 | ~~FAF~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $43.60 (~12.3%/yr at $58.96) | 2026-12-22 |
| FM-52 | ~~SIGI~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $55.49 (~8.3%/yr at $101.48) | 2026-12-22 |
| FM-53 | ~~SBRA~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $8.49 (~5.5%/yr at $21.91) | 2026-12-22 |
| FM-54 | ~~ESNT~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $45.72 (~11.7%/yr at $63.42) | 2026-12-22 |
| FM-55 | ~~UBSI~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $25.80 (~8.5%/yr at $40.96) | 2026-12-22 |
| FM-56 | ~~RYN~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $6.82 (~3.4%/yr at $18.37) | 2026-12-22 |
| FM-57 | ~~FNB~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $11.80 (~14.0%/yr at $15.03); filing check lowered it (preferred stock / shares) | 2026-12-22 |
| FM-58 | ~~STEP~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-22: Too hard (Up-C structure, negative book, can't measure owner earnings) | 2026-12-22 |
| FM-59 | ~~MTG~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $17.58 (~10%/yr at $25.91) | 2026-12-22 |
| FM-60 | ~~GBCI~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $23.36 (~7.3%/yr at $38.92) | 2026-12-22 |
| FM-61 | ~~HOMB~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $18.43 (~12.0%/yr at $25.44); filing check lowered it (preferred stock / shares) | 2026-12-22 |
| FM-62 | ~~CUZ~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $2.37 (~1.7%/yr at $29.26) | 2026-12-22 |
| FM-63 | ~~ASB~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $17.78 (~11.0%/yr at $25.56); filing check lowered it (preferred stock / shares) | 2026-12-22 |
| FM-64 | ~~WTM~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $1,308.40 (~10.4%/yr at $1,986.07) | 2026-12-22 |
| FM-65 | ~~OZK~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $37.97 (~16.7%/yr at $43.30). Doc https://claude.ai/artifact/JAnQSLnVHdmLzbWYte6zdS | 2026-12-22 |
| FM-66 | ~~KRG~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $6.17 (~4.5%/yr at $23.92) | 2026-12-22 |
| FM-67 | ~~CNO~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $28.76 (~5.4%/yr at $51.00) | 2026-12-22 |
| FM-68 | ~~RDN~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $26.14 (~11.4%/yr at $36.64) | 2026-12-22 |
| FM-69 | ~~EPR~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $10.93 (~4.9%/yr at $58.80) | 2026-12-22 |
| FM-70 | ~~HLNE~~ | asset_managers_brokers | neutral | Duet | done | Full deep dive 2026-12-24: Watch, buy price $59.76 (was $66.01; ~12.5%/yr at $76.21); steady fees up every year but a growing part of profit is fees on paper gains. Doc https://claude.ai/artifact/HNquKrJG6NsbQXVXaFhMWz | 2026-12-24 |
| FM-71 | ~~HWC~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $41.02 (~14.7%/yr at $50.64). Doc https://claude.ai/artifact/LWKZUb8nvXDC6BiZH3naB8 | 2026-12-22 |
| FM-72 | ~~KRC~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Rejected (expected ~1.7%/yr; paper buy price below zero) | 2026-12-22 |
| FM-73 | ~~PIPR~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-22: Watch, buy price $21.05 (~2.4%/yr at $55.25) | 2026-12-22 |
| FM-74 | ~~IBOC~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $44.71 (~13.2%/yr at $58.98) | 2026-12-22 |
| FM-75 | ~~SLG~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Too hard (joint-venture structure, falling cash flow, heavy debt) | 2026-12-22 |
| FM-76 | ~~IRT~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $3.39 (~4.8%/yr at $15.27) | 2026-12-22 |
| FM-77 | ~~CVBF~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $13.70 (~11%/yr at $19.54) | 2026-12-22 |
| FM-78 | ~~BANF~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $66.82 (~11.2%/yr at $98.75) | 2026-12-22 |
| FM-79 | ~~CNS~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-22: Watch, buy price $36.30 (~5.2%/yr at $62.39) | 2026-12-22 |
| FM-80 | ~~FBP~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $13.05 (~7.4%/yr at $21.39) | 2026-12-22 |
| FM-81 | ~~AGO~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $52.27 (~14.7%/yr at $64.99). Doc https://claude.ai/artifact/GSh4XpY4znuyC2wvkim8mo | 2026-12-22 |
| FM-82 | ~~NMIH~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $26.40 (~11.2%/yr at $37.33) | 2026-12-22 |
| FM-83 | ~~CBU~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $33.23 (~10.3%/yr at $52.70) | 2026-12-22 |
| FM-84 | ~~KMPR~~ | insurance | neutral | Duet | done | Done 2026-12-22: Too hard (no steady underwriting profit; 2026 write-off) | 2026-12-22 |
| FM-85 | ~~NLY~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Too hard (levered mortgage-rate bet; book per share down by half since 2016) | 2026-12-22 |
| FM-86 | ~~AGNC~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Too hard (levered mortgage-rate bet; book per share halved since 2016) | 2026-12-22 |
| FM-87 | ~~STWD~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Too hard (levered commercial real estate lender; loan quality unknowable) | 2026-12-22 |
| FM-88 | ~~JXN~~ | insurance | neutral | Duet | done | Done 2026-12-22: Too hard (variable-annuity hedge marks swing profit and book; paper buy $76.58) | 2026-12-22 |
| FM-89 | ~~LNC~~ | insurance | neutral | Duet | done | Done 2026-12-22: Too hard (annuity and life guarantees; profit and book swing with marks; paper buy $25.45) | 2026-12-22 |
| FM-90 | ~~TRNO~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $28.64 (~3.3%/yr at $64.21) | 2026-12-22 |
| FM-91 | ~~MAC~~ | real_estate | neutral | Duet | done | Done 2026-12-22: covered by row 86-2 (another Duet lane): Rejected | 2026-12-22 |
| FM-92 | ~~EPRT~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $12.84 (~8.3%/yr at $28.48) | 2026-12-22 |
| FM-93 | ~~ACT~~ | insurance | neutral | Duet | done | Done 2026-12-22: covered by row 86-4 (another Duet lane): Watch, buy $27.98 | 2026-12-22 |
| FM-94 | ~~PECO~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $12.78 (~4.4%/yr at $39.49) | 2026-12-22 |
| FM-95 | ~~RITM~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Too hard (levered mortgage REIT; servicing-right marks; paper buy $7.50) | 2026-12-22 |
| FM-96 | ~~ABCB~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $44.21 (~9.4%/yr at $68.84) | 2026-12-22 |
| FM-97 | ~~AUB~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $22.78 (~11.4%/yr at $32.10) | 2026-12-22 |
| FM-98 | ~~AX~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $64.63 (~15.1%/yr at $79.13 on Dec 22); filing check: two large business-loan charge-offs in the Sept quarter, buy price unchanged. Doc https://claude.ai/artifact/HLG6s5VNbAeaWDCoDov2bg | 2026-12-22 |
| FM-99 | ~~SNEX~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-22: Watch, buy price $25.47 (~11.5%/yr at $36.86 on Dec 22); filing check found no change | 2026-12-22 |
| FM-100 | ~~BWIN~~ | insurance | neutral | Duet | done | Done 2026-12-22: Too hard (losses every year; deal-built broker; paper buy $1.57) | 2026-12-22 |
| FM-101 | ~~APLE~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $5.82 (~1.9%/yr at $18.72) | 2026-12-22 |
| FM-102 | ~~HHH~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Too hard (lumpy land sales; new holding-company plan under Pershing Square; paper buy $21.39) | 2026-12-22 |
| FM-103 | ~~COLD~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Rejected (cash flow per share flat since 2018, losses since 2021, $3.4bn debt) | 2026-12-22 |
| FM-104 | ~~SKT~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $10.43 (~2.0%/yr at $36.75) | 2026-12-22 |
| FM-105 | ~~EBC~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $9.94 (~6.3%/yr at $18.24) | 2026-12-22 |
| FM-106 | ~~LAZ~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-22: Watch, buy price $20.67 (~11.2%/yr at $34.02) | 2026-12-22 |
| FM-107 | ~~FULT~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $13.65 (~10.7%/yr at $19.85) | 2026-12-22 |
| FM-108 | ~~UCB~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $21.18 (~11.3%/yr at $30.05) | 2026-12-22 |
| FM-109 | ~~CDP~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $4.42 (~3.3%/yr at $31.63) | 2026-12-22 |
| FM-110 | ~~CURB~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy $11.15 after second look on owner earnings (~1%/yr at $29.42 on Dec 22); was Too hard | 2026-12-22 |
| FM-111 | ~~CATY~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $38.31 (~11.7%/yr at $53.81 on Dec 22); filing check found no change | 2026-12-22 |
| FM-112 | ~~JOE~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $24.77 (~2.4%/yr at $62.16) | 2026-12-22 |
| FM-113 | ~~MC~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-22: Watch, buy price $38.55 (~15.6%/yr at $44.82 on Dec 22); filing check of Q3 10-Q found no change. Doc https://claude.ai/artifact/BnCZW4UcxJw2uvdJQ2utKt | 2026-12-22 |
| FM-114 | ~~WSFS~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $45.87 (~10.5%/yr at $68.15 on Dec 22); filing check found no change | 2026-12-22 |
| FM-115 | ~~PK~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Rejected (cash flow per share below 2016-19; book per share down 44%; $3.9bn debt) | 2026-12-22 |
| FM-116 | ~~PJT~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-22: Watch, buy price $80.28 (~8.2%/yr at $129.19) | 2026-12-22 |
| FM-117 | ~~INDB~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $47.10 (~10.4%/yr at $69.34 on Dec 22); filing check found no change | 2026-12-22 |
| FM-118 | ~~HIW~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Rejected (office cash flow per share flat ten years; $3.5bn debt; negative paper buy) | 2026-12-22 |
| FM-119 | ~~CWK~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $1.50 (~2.3%/yr at $13.37) | 2026-12-22 |
| FM-120 | ~~RNST~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $22.72 (~11.7%/yr at $32.96 on Dec 22); filing check found no change | 2026-12-22 |
| FM-121 | ~~FIBK~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $21.69 (~11.2%/yr at $30.81 on Dec 22); filing check found no change | 2026-12-22 |
| FM-122 | ~~SKWD~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy price $34.49 (~10.5%/yr at $63.29 on Dec 22); filing check found no change | 2026-12-22 |
| FM-123 | ~~PRK~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $98.29 (~8.5%/yr at $155.20) | 2026-12-22 |
| FM-124 | ~~FFBC~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy $19.82 (~12.8%/yr at $26.36 on Dec 22); filing check of Q3 10-Q found no change | 2026-12-22 |
| FM-125 | ~~AKR~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Rejected (cash flow per share flat since 2016; ROE under 4%; negative paper buy) | 2026-12-22 |
| FM-126 | ~~SBCF~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $14.65 (~7.9%/yr at $27.32) | 2026-12-22 |
| FM-127 | ~~BKU~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $25.64 (~10.8%/yr at $37.25 on Dec 22); filing check found no change | 2026-12-22 |
| FM-128 | ~~SFNC~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $11.18 (~10.6%/yr at $17.745 on Dec 22); filing check found no change | 2026-12-22 |
| FM-129 | ~~APAM~~ | asset_managers_brokers | neutral | Duet | done | Replaced 12-24 by DD-APAM. Done 2026-12-22: Watch, buy price $31.36 after Q3 filing check (AUM down 8%, growth cut to 2%); price $31.25 on Dec 22 is just below it (~20%/yr). Doc https://claude.ai/artifact/24f6yEMD4aiMSiNno3eCCM | 2026-12-22 |
| FM-130 | ~~UE~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $2.36 (~2.0%/yr at $20.00) | 2026-12-22 |
| FM-131 | ~~FCPT~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Watch, buy price $9.35 (~8.5%/yr at $22.65) | 2026-12-22 |
| FM-132 | ~~PFS~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy $14.12 (~12.4%/yr at $19.08 on Dec 22); filing check of Q3 10-Q found no change | 2026-12-22 |
| FM-133 | ~~CUBI~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $51.24 (~12.6%/yr at $70.55) | 2026-12-22 |
| FM-134 | ~~BANC~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $8.35 (~10.7%/yr at $14.55) | 2026-12-22 |
| FM-135 | ~~BOH~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $33.76 (~6.2%/yr at $58.46) | 2026-12-22 |
| FM-136 | ~~SHO~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Rejected (cash flow per share down since 2016; heavy hotel capex) | 2026-12-22 |
| FM-137 | ~~TRMK~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $23.72 (~8.8%/yr at $37.34) | 2026-12-22 |
| FM-138 | ~~HMN~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy $26.33 (~7%/yr at $45.88) | 2026-12-22 |
| FM-139 | ~~TBBK~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $29.12 (~8.9%/yr at $44.76) | 2026-12-22 |
| FM-140 | ~~HTH~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $19.82 (~11.0%/yr at $30.95 on Dec 22); filing check found no change | 2026-12-22 |
| FM-141 | ~~WAFD~~ | banks | neutral | Duet | done | Done 2026-12-22: Too hard after filing check (pending all-stock merger with EverBank; holders would own ~41%). Standalone paper buy $22.30 vs $23.57 on Dec 22 | 2026-12-22 |
| FM-142 | ~~WD~~ | real_estate | neutral | Duet | done | Done 2026-12-22: Too hard after second look (2026 loan repurchase and indemnity costs of $80m, causes unclear; paper buy $28.71) | 2026-12-22 |
| FM-143 | ~~BHF~~ | insurance | neutral | Duet | done | Done 2026-12-22: Too hard (variable annuities; paper buy $20.58) | 2026-12-22 |
| FM-144 | ~~GSHD~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy $17.86 after second look on owner earnings (~5%/yr at $40.06 on Dec 22); was Too hard | 2026-12-22 |
| FM-145 | ~~CASH~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy $50.36 (~13.7%/yr at $63.86 on Dec 22); filing check of FY2026 10-K: no change, but 2025 amended reports to look into | 2026-12-22 |
| FM-146 | ~~HAFC~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $18.35 (~10%/yr at $27.35 on Dec 22); filing check found no change | 2026-12-22 |
| FM-147 | ~~AMSF~~ | insurance | neutral | Duet | done | Done 2026-12-22: Watch, buy $12.80 (~12%/yr at $17.55 on Dec 22, down 9.4% that day with no news) | 2026-12-22 |
| FM-148 | ~~MBI~~ | insurance | neutral | Duet | done | Done 2026-12-22: Rejected (run-off, losses every year, negative book) | 2026-12-22 |
| FM-149 | ~~BGC~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-23: Watch, buy $3.20 (~0%/yr at $10.62 on Dec 22) | 2026-12-23 |
| FM-150 | ~~MCY~~ | insurance | neutral | Duet | done | Done 2026-12-23: Watch, buy $45.58 (~9%/yr at $73.02 on Dec 22) | 2026-12-23 |
| FM-151 | ~~NNI~~ | consumer_finance | neutral | Duet | done | Done 2026-12-23: Watch, buy $64.18 (~8%/yr at $114.06 on Dec 22) | 2026-12-23 |
| FM-152 | ~~LMND~~ | insurance | neutral | Duet | done | Done 2026-12-23: Too hard (losses every year; paper buy $1.04) | 2026-12-23 |
| FM-153 | ~~PFSI~~ | consumer_finance | neutral | Duet | done | Done 2026-12-23: Watch, buy $38.93 (~12%/yr at $63.88 on Dec 22; lowered from $49.57 after the 2026 profit drop) | 2026-12-23 |
| FM-154 | ~~NHI~~ | real_estate | neutral | Duet | done | Covered by row 87-1 (another Duet lane); not repeated | 2026-12-23 |
| FM-155 | ~~HTGC~~ | asset_managers_brokers | neutral | Duet | done | Covered by row 87-2 (another Duet lane); not repeated | 2026-12-23 |
| FM-156 | ~~GBDC~~ | asset_managers_brokers | neutral | Duet | done | Covered by row 87-3 (another Duet lane); not repeated | 2026-12-23 |
| FM-157 | ~~WSBC~~ | banks | neutral | Duet | done | Done 2026-12-23: Watch, buy $21.54 (~12%/yr at $31.05 on Dec 22) | 2026-12-23 |
| FM-158 | ~~FSK~~ | asset_managers_brokers | neutral | Duet | done | Covered by row 87-4 (another Duet lane); not repeated | 2026-12-23 |
| FM-159 | ~~AAMI~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-23: Watch, buy $37.23 (~1%/yr at $82.56 on Dec 22) | 2026-12-23 |
| FM-160 | ~~DRH~~ | real_estate | neutral | Duet | done | Done 2026-12-23: Rejected (cash flow and book per share flat since 2016; heavy hotel capex) | 2026-12-23 |
| FM-161 | ~~TOWN~~ | banks | neutral | Duet | done | Done 2026-12-23: Watch, buy $20.49 (~10%/yr at $30.99 on Dec 22) | 2026-12-23 |
| FM-162 | ~~FHB~~ | banks | neutral | Duet | done | Done 2026-12-23: Watch, buy $15.70 (~12%/yr at $21.24 on Dec 22) | 2026-12-23 |
| FM-163 | ~~NTST~~ | real_estate | neutral | Duet | done | Done 2026-12-23: Watch, buy $5.74 (~4%/yr at $19.11 on Dec 22) | 2026-12-23 |
| FM-164 | ~~IVT~~ | real_estate | neutral | Duet | done | Done 2026-12-23: Watch, buy $9.03 (~3%/yr at $30.42 on Dec 22) | 2026-12-23 |
| FM-165 | ~~NBTB~~ | banks | neutral | Duet | done | Done 2026-12-23: Watch, buy $29.69 (~10%/yr at $44.22 on Dec 22) | 2026-12-23 |
| FM-166 | ~~PEB~~ | real_estate | neutral | Duet | done | Done 2026-12-23: Rejected (losses every year 2020-25; cash flow per share down since 2016) | 2026-12-23 |
| FM-167 | FBNC | banks | neutral | US_Market | done | done: Watch, buy $33.10 (from SEC filings) | 2026-12-23 |
| FM-168 | ~~BANR~~ | banks | neutral | US_Market | done | done: Watch, buy $43.92 (from SEC filings) | 2026-12-23 |
| FM-169 | ~~FBK~~ | banks | neutral | US_Market | done | done: Watch, buy $29.33 (from SEC filings) | 2026-12-23 |
| FM-170 | ~~ECPG~~ | consumer_finance | neutral | Duet | done | Done 2026-12-23: Watch, buy $49.96 (~5%/yr at $99.09 on Dec 22) | 2026-12-23 |
| FM-171 | ~~FRME~~ | banks | neutral | US_Market | done | done: Watch, buy $25.20 (from SEC filings) | 2026-12-23 |
| FM-172 | ~~SYBT~~ | banks | neutral | Duet | done | Done 2026-12-23: Watch, buy $41.08 (~9%/yr at $65.24 on Dec 22) | 2026-12-23 |
| FM-173 | ~~BUSE~~ | banks | neutral | Duet | done | Done 2026-12-23: Watch, buy $16.46 (~10%/yr at $24.36 on Dec 22) | 2026-12-23 |
| FM-174 | ~~XHR~~ | real_estate | neutral | Duet | done | Done 2026-12-23: Rejected (hotel REIT; cash flow and book per share below 2016) | 2026-12-23 |
| FM-175 | ~~NWBI~~ | banks | neutral | Duet | done | Done 2026-12-23: Watch, buy $6.92 (~7%/yr at $12.66 on Dec 22) | 2026-12-23 |
| FM-176 | ~~EFSC~~ | banks | neutral | Duet | done | Done 2026-12-23: Watch, buy $38.79 (~13%/yr at $51.49 on Dec 22) | 2026-12-23 |
| FM-177 | ~~SRCE~~ | banks | neutral | Duet | done | Done 2026-12-23: Watch, buy $50.78 (~10.5%/yr at $75.15 on Dec 22) | 2026-12-23 |
| FM-178 | ~~UPST~~ | consumer_finance | neutral | Duet | done | Done 2026-12-23: Too hard (losses 2022-24; profit depends on outside loan funding) | 2026-12-23 |
| FM-179 | ~~AGM~~ | consumer_finance | neutral | Duet | done | Done 2026-12-23: Watch, buy $122.73 (~12%/yr at $165.87 on Dec 22) | 2026-12-23 |
| FM-180 | ~~OFG~~ | banks | neutral | Duet | done | Done 2026-12-23: Watch, buy $29.20 (~10.5%/yr at $42.83 on Dec 22) | 2026-12-23 |
| FM-181 | ~~CHCO~~ | banks | neutral | Duet | done | Done 2026-12-23: Watch, buy $75.98 (~8%/yr at $123.44 on Dec 22) | 2026-12-23 |
| FM-182 | ~~TRUP~~ | insurance | neutral | Duet | done | Done 2026-12-23: Too hard (first profit only in 2025; margins unproven) | 2026-12-23 |
| FM-183 | ~~UWMC~~ | consumer_finance | neutral | Duet | done | Done 2026-12-23: Too hard (mortgage lender, ROE under 4%, price down ~80% for reasons not traced) | 2026-12-23 |
| FM-184 | ~~TSLX~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-23: Watch, buy $11.51 (~10%/yr at $16.46 on Dec 22) | 2026-12-23 |
| FM-185 | ~~GABC~~ | banks | neutral | Duet | done | Done 2026-12-23: Watch, buy $25.95 (~8.5%/yr at $41.55 on Dec 22) | 2026-12-23 |
| FM-186 | ~~STBA~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Watch $30.60 (price $43.75, ~11%/yr) | 2026-12-23 |
| FM-187 | ~~CSWC~~ | asset_managers_brokers | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Watch $13.10 (price $23.09, 1.39x NAV, ~7%/yr) | 2026-12-23 |
| FM-188 | ~~SAFT~~ | insurance | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Watch $40.80 (price $104.22, ~4%/yr) | 2026-12-23 |
| FM-189 | ~~OCFC~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Watch $9.76 (price $15.66, ~13%/yr, low ROE) | 2026-12-23 |
| FM-190 | ~~DCOM~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer mid/small lane: Watch, buy $19.12 vs $33.38 (~7.4%/yr) | 2026-12-23 |
| FM-191 | ~~TCBK~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer mid/small lane: Watch, buy $31.33 vs $44.50 (~11.3%/yr) | 2026-12-23 |
| FM-192 | ~~DFIN~~ | asset_managers_brokers | neutral | Duet | done | done 2026-12-23 by the consumer mid/small lane: Watch, buy $36.13 vs $58.32 (~8.7%/yr) | 2026-12-23 |
| FM-193 | ~~STC~~ | insurance | neutral | Duet | done | done 2026-12-23 by the consumer mid/small lane: Watch, buy $30.55 vs $45.87 (~13.3%/yr) | 2026-12-23 |
| FM-194 | ~~QCRH~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer mid/small lane: Watch, buy $61.36 vs $84.88 (~12.4%/yr) | 2026-12-23 |
| FM-195 | ~~HOPE~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer mid/small lane: Watch, buy $7.07 vs $10.64 (~12.3%/yr) | 2026-12-23 |
| FM-196 | ~~NBHC~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer mid/small lane: Watch, buy $24.05 vs $30.12 (~14.3%/yr) | 2026-12-23 |
| FM-197 | ~~CNOB~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer mid/small lane: Watch, buy $17.31 vs $26.20 (~9.8%/yr) | 2026-12-23 |
| FM-198 | ~~LKFN~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer mid/small lane: Watch, buy $30.74 vs $51.50 (~7.3%/yr) | 2026-12-23 |
| FM-199 | ~~PEBO~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer mid/small lane: Watch, buy $23.11 vs $32.06 (~11.6%/yr) | 2026-12-23 |
| FM-200 | ~~UFCS~~ | insurance | neutral | Duet | done | done 2026-12-23 by the consumer mid/small lane: Too hard (no steady earnings record) | 2026-12-23 |
| FM-201 | ~~UVE~~ | insurance | neutral | Duet | done | done 2026-12-23: already Too hard since 2026-12-18 (Florida hurricane exposure, see too_hard.md); no new write-up | 2026-12-23 |
| FM-202 | ~~TMP~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer mid/small lane: Watch, buy $43.86 vs $84.36 (~4.2%/yr) | 2026-12-23 |
| FM-203 | ~~WABC~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer mid/small lane: Watch, buy $34.07 vs $52.22 (~9.5%/yr) | 2026-12-23 |
| FM-204 | ~~TFIN~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer mid/small lane: Too hard (ROE 2-5% while TriumphPay is built) | 2026-12-23 |
| FM-210 | ~~HRTG~~ | insurance | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Too hard (Florida hurricane risk); reference buy $16.53 vs $30.90 | 2026-12-23 |
| FM-205 | ~~FMBH~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer mid/small lane: Watch, buy $26.78 vs $42.12 (~9.0%/yr) | 2026-12-23 |
| FM-206 | ~~CTBI~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer mid/small lane: Watch, buy $39.95 vs $60.09 (~9.9%/yr) | 2026-12-23 |
| FM-207 | ~~OCSL~~ | asset_managers_brokers | neutral | Duet | done | done 2026-12-23 by the consumer mid/small lane: Rejected (NAV per share shrinking) | 2026-12-23 |
| FM-208 | ~~HFWA~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer mid/small lane: Watch, buy $12.88 vs $23.69 (~7.2%/yr) | 2026-12-23 |
| FM-209 | ~~AMTB~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer mid/small lane: Too hard (losses in 2020 and 2024) | 2026-12-23 |
| FM-211 | ~~HBNC~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Watch $10.66 (price $17.45, ~8%/yr) | 2026-12-23 |
| FM-212 | ~~EGBN~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Too hard (office-loan losses 2024-25); reference buy $14.25 vs $28.64 | 2026-12-23 |
| FM-213 | ~~BBDC~~ | asset_managers_brokers | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Watch $6.21 (price $8.24, 0.75x NAV, ~15%/yr) | 2026-12-23 |
| FM-214 | ~~ESRT~~ | real_estate | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Too hard (leverage 6.7x, observatory falling); reference value ~$2 vs $5.37 | 2026-12-23 |
| FM-215 | ~~SBSI~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Watch $20.98 (price $28.31, ~12%/yr) | 2026-12-23 |
| FM-216 | ~~CFFN~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Watch $4.18 (price $6.86, ~8%/yr, low ROE) | 2026-12-23 |
| FM-217 | ~~CPF~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Watch $19.24 (price $32.35, ~7%/yr) | 2026-12-23 |
| FM-218 | ~~PWP~~ | asset_managers_brokers | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Too hard (losses 3 of 5 years, negative book); price $8.06 | 2026-12-23 |
| FM-219 | ~~TRST~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Watch $26.86 (price $48.15, ~6%/yr) | 2026-12-23 |
| FM-220 | ~~CGBD~~ | asset_managers_brokers | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Too hard (NAV and earnings falling); reference buy $5.87 vs $11.03 | 2026-12-23 |
| FM-221 | ~~FDUS~~ | asset_managers_brokers | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Watch $13.55 (price $18.74, ~11%/yr) | 2026-12-23 |
| FM-222 | ~~PSEC~~ | asset_managers_brokers | neutral | Duet | done | Covered by row 87-6 (another Duet lane); not repeated | 2026-12-23 |
| FM-223 | ~~GSBC~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Watch $47.14 (price $67.61, ~11%/yr) | 2026-12-23 |
| FM-224 | ~~EIG~~ | insurance | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Watch $27.35 (price $40.22, ~11.5%/yr) | 2026-12-23 |
| FM-225 | ~~VRTS~~ | asset_managers_brokers | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Watch $82.09 (price $100.33, ~16%/yr; AUM outflows) | 2026-12-23 |
| FM-226 | ~~PFLT~~ | asset_managers_brokers | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Too hard (NAV and earnings falling); reference buy $3.81 vs $6.53 | 2026-12-23 |
| FM-227 | ~~WASH~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Watch $19.47 (price $32.29, ~8%/yr) | 2026-12-23 |
| FM-228 | ~~SLRC~~ | asset_managers_brokers | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Watch $9.42 (price $11.08, 0.62x NAV, ~18%/yr) | 2026-12-23 |
| FM-229 | ~~NMFC~~ | asset_managers_brokers | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Too hard (NAV falling, TTM loss); reference buy $4.00 vs $6.26 | 2026-12-23 |
| FM-230 | ~~GDOT~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Too hard (losses, Fed enforcement, sale pending); reference buy $3.57 vs $10.36 | 2026-12-23 |
| FM-231 | ~~NAVI~~ | consumer_finance | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Too hard (run-off book, regulatory history); reference buy $7.85 vs $6.27 | 2026-12-23 |
| FM-232 | ~~ROOT~~ | insurance | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Too hard (profitable only since 2024); reference buy $17.21 vs $37.87 | 2026-12-23 |
| FM-233 | ~~CCB~~ | banks | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Too hard (banking-as-a-service partner losses, fails 20c); reference buy $18.77 vs $35.62 | 2026-12-23 |
| FM-234 | ~~GAIN~~ | asset_managers_brokers | neutral | Duet | done | Full deep dive 2026-12-24: Watch, buy price $11.05 (was $11.93; ~14%/yr at $13.86); loan income ($0.18 a quarter) no longer covers the $0.24 payout, one sale made most of the last gain. Doc https://claude.ai/artifact/Kfw4gpsKxFwpDz3TWFarHD | 2026-12-24 |
| FM-235 | ~~TREE~~ | consumer_finance | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Too hard (losses 2022-24, debt); reference buy $13.52 vs $38.29 | 2026-12-23 |
| FM-236 | ~~ACIC~~ | insurance | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Too hard (Florida hurricane risk); reference buy $6.15 vs $9.86 | 2026-12-23 |
| FM-237 | ~~OPFI~~ | consumer_finance | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Too hard (rate-cap regulation, charge-offs); reference buy $3.10 vs $5.39 | 2026-12-23 |
| FM-238 | ~~PRAA~~ | consumer_finance | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Too hard (ROE swings, debt, CFPB orders); reference buy $9.58 vs $11.29 | 2026-12-23 |
| FM-239 | ~~TCPC~~ | asset_managers_brokers | neutral | Duet | done | done 2026-12-23 by the consumer large lane: Rejected (NAV per share $14.36 to $5.61 since 2021) | 2026-12-23 |
## Duet lane: mid and small cap health care and staples with no deep dive yet (added 2026-12-22)

S&P 400 and good small caps in health care and consumer staples, plus a few bigger names no other lane listed (foreign filers, new
listings). Order: biggest public float first. Owner Duet (this lane's thread). Loss-making and pre-revenue biotech left out.

| Priority | Ticker | Industry | Wind | Owner | Status | Why it is in the queue | Added |
|---|---|---|---|---|---|---|---|
| HCS-01 | ~~TEVA~~ | pharma_biotech | neutral | Duet | done | Done 2026-12-22: Watch, buy price $7.08 (high risk; generous case $14.89; price $39.70) | 2026-12-22 |
| HCS-02 | ~~PODD~~ | medical_devices | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $95.60 (price $142.37, ~11%/yr) | 2026-12-22 |
| HCS-03 | ~~MDLN~~ | medical_devices | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $12.96 (price $41.15, ~0%/yr) | 2026-12-22 |
| HCS-04 | ~~ONC~~ | pharma_biotech | neutral | Duet | done | Done 2026-12-22: Watch, buy price $262.27 per ADS (price $447.76, ~6.5%/yr) | 2026-12-22 |
| HCS-05 | ~~RPRX~~ | pharma_biotech | neutral | Duet | done | Done 2026-12-22: Watch, buy price $16.01 (generous $23.11; price $66.81) | 2026-12-22 |
| HCS-06 | ~~ICLR~~ | life_science_tools | neutral | Duet | done | Done 2026-12-22: Too hard (accounting probe, material weaknesses); reference 20% price $50.63 vs $214.85 | 2026-12-22 |
| HCS-07 | ~~THC~~ | healthcare_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $98.04 (price $304.07, ~6%/yr) | 2026-12-22 |
| HCS-08 | ~~BJ~~ | retail | neutral | Duet | done | Watch: buy $47.04 vs $93.54 (10-Q check: settlement gain removed) | 2026-12-22 |
| HCS-09 | ~~USFD~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $37.48 (price $109.36, ~2%/yr) | 2026-12-22 |
| HCS-10 | ~~PFGC~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $18.88 (price $111.01, ~0%/yr) | 2026-12-22 |
| HCS-11 | ~~PEN~~ | medical_devices | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $105.75 (price $325.60, ~-3%/yr) | 2026-12-22 |
| HCS-12 | ~~NBIX~~ | pharma_biotech | neutral | Duet | done | Done 2026-12-22: Watch, buy price $86.43 (price $162.92, ~4%/yr) | 2026-12-22 |
| HCS-13 | ~~EXEL~~ | pharma_biotech | neutral | Duet | done | Done 2026-12-22: Watch, buy price $31.87 (price $68.01, ~-1%/yr) | 2026-12-22 |
| HCS-14 | ~~ILMN~~ | life_science_tools | neutral | Duet | done | Done 2026-12-22: Watch, buy price $62.60 (price $237.82, ~-7%/yr) | 2026-12-22 |
| HCS-15 | ~~HIMS~~ | healthcare_services | neutral | Duet | done | Done 2026-12-22: Too hard (losses in 2026, compounded GLP-1 legal risk) | 2026-12-22 |
| HCS-16 | ~~CELH~~ | beverages | neutral | Duet | done | Done 2026-12-22: Watch, buy price $16.81 (price $34.06, ~7%/yr) | 2026-12-22 |
| HCS-17 | ~~ACI~~ | retail | neutral | Duet | done | Done 2026-12-22: Too hard (profit falling, $9.3B debt); intrinsic ~$10 vs $10.64 | 2026-12-22 |
| HCS-18 | ~~CHE~~ | healthcare_services | neutral | Duet | done | Done 2026-12-22: Watch, buy price $212.15 (price $502.74, ~0%/yr) | 2026-12-22 |
| HCS-19 | ~~BMRN~~ | pharma_biotech | neutral | Duet | done | Done 2026-12-22: Watch, buy price $20.55 (price $64.76, ~2%/yr) | 2026-12-22 |
| HCS-20 | ~~GMED~~ | medical_devices | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $53.76 (price $79.20, ~10%/yr) | 2026-12-22 |
| HCS-21 | ~~COKE~~ | beverages | neutral | Duet | done | Watch, buy $68.65 vs $218.85 | 2026-12-22 |
| HCS-22 | ~~CORT~~ | pharma_biotech | neutral | Duet | done | Watch, buy $29.06 vs $83.99 | 2026-12-22 |
| HCS-23 | ~~RGEN~~ | pharma_biotech | neutral | Duet | done | Watch, buy $44.95 vs $180.95 | 2026-12-22 |
| HCS-24 | ~~DAR~~ | food_household | headwind | Duet | done | Watch, buy $8.00 vs $48.22 | 2026-12-22 |
| HCS-25 | ~~MMSI~~ | medical_devices | tailwind | Duet | done | Watch, buy $35.06 vs $87.06 | 2026-12-22 |
| HCS-26 | ~~OPCH~~ | healthcare_services | neutral | Duet | done | Watch, buy $10.59 vs $31.49 | 2026-12-22 |
| HCS-27 | ~~ELF~~ | food_household | headwind | Duet | done | Watch, buy $33.20 vs $101.29 | 2026-12-22 |
| HCS-28 | ~~ALKS~~ | pharma_biotech | neutral | Duet | done | Too hard (pipeline and debt-funded deal); ref $6.23 vs $66.60 | 2026-12-22 |
| HCS-29 | ~~HALO~~ | pharma_biotech | neutral | Duet | done | Watch, buy $31.81 vs $101.73 | 2026-12-22 |
| HCS-30 | ~~TMDX~~ | medical_devices | tailwind | Duet | done | Watch, buy $21.43 vs $95.54 | 2026-12-22 |
| HCS-31 | ~~LNTH~~ | pharma_biotech | neutral | Duet | done | Watch, buy $36.93 vs $102.44 | 2026-12-22 |
| HCS-32 | ~~ADMA~~ | pharma_biotech | neutral | Duet | done | Watch, buy $7.15 vs $12.91 | 2026-12-22 |
| HCS-33 | ~~PSMT~~ | retail | neutral | Duet | done | Watch, buy $73.83 vs $166.99 | 2026-12-22 |
| HCS-34 | ~~POST~~ | food_household | headwind | Duet | done | Too hard (leverage, ~5.3x net debt/EBITDA); ~6%/yr at $74.21 | 2026-12-22 |
| HCS-35 | ~~INSP~~ | medical_devices | tailwind | Duet | done | Too hard (losses again 2026, demand at risk from weight-loss drugs) | 2026-12-22 |
| HCS-36 | ~~CALM~~ | materials | headwind | Duet | done | Watch, buy $40.78 vs $63.44 | 2026-12-22 |
| HCS-37 | ~~KRYS~~ | pharma_biotech | neutral | Duet | done | Watch, buy $116.61 vs $348.37 | 2026-12-22 |
| HCS-38 | ~~FRPT~~ | food_household | headwind | Duet | done | Watch, buy $30.38 vs $62.40 | 2026-12-22 |
| HCS-39 | ~~FLO~~ | food_household | headwind | Duet | done | Too hard (profit collapsing, $1.68B debt, dividend halved); price $4.56 | 2026-12-22 |
| HCS-40 | ~~MZTI~~ | food_household | headwind | Duet | done | Watch, buy $53.45 vs $108.93 | 2026-12-22 |
| HCS-41 | ~~PBH~~ | pharma_biotech | neutral | Duet | done | Watch, buy $1.45 vs $49.17 (fair ~$31.72) | 2026-12-22 |
| HCS-42 | ~~TGTX~~ | pharma_biotech | neutral | Duet | done | Watch, buy $23.03 vs $65.23 | 2026-12-22 |
| HCS-43 | ~~OGN~~ | pharma_biotech | neutral | Duet | skipped | Skipped: Organon was bought by Sun Pharma for $14 a share in 2026 and left the NYSE [Reference: news reports; Webull no longer lists OGN] | 2026-12-22 |
| HCS-44 | ~~NVST~~ | medical_devices | tailwind | Duet | done | Watch, buy $12.26 vs $23.43 | 2026-12-22 |
| HCS-45 | ~~IPAR~~ | food_household | headwind | Duet | done | Watch, buy $64.82 vs $124.63 | 2026-12-22 |
| HCS-46 | ~~CON~~ | healthcare_services | neutral | Duet | done | Watch, buy $10.90 vs $44.54 | 2026-12-22 |
| HCS-47 | ~~BTSG~~ | healthcare_services | neutral | Duet | done | Watch, buy $14.94 vs $69.55 | 2026-12-22 |
| HCS-48 | ~~ACAD~~ | pharma_biotech | neutral | Duet | done | Watch, buy $12.45 vs $18.37 | 2026-12-22 |
| HCS-49 | ~~CHEF~~ | business_services | neutral | Duet | done | Watch, buy $28.64 vs $117.86 | 2026-12-22 |
| HCS-50 | ~~HAE~~ | medical_devices | tailwind | Duet | done | Watch, buy $27.36 vs $134.36 | 2026-12-22 |
| HCS-51 | ~~PGNY~~ | healthcare_services | neutral | Duet | done | Watch, buy $14.70 vs $38.32 | 2026-12-22 |
| HCS-52 | ~~BCRX~~ | pharma_biotech | neutral | Duet | skipped | Skipped: losing money (Webull TTM EPS -$1.42, negative book value); lane rule skips unprofitable names | 2026-12-22 |
| HCS-53 | ~~PPC~~ | food_household | headwind | Duet | done | Watch, buy $5.74 vs $29.20 | 2026-12-22 |
| HCS-54 | ~~BRBR~~ | food_household | headwind | Duet | done | Watch, buy $6.33 vs $17.24 | 2026-12-22 |
| HCS-55 | ~~SUPN~~ | pharma_biotech | neutral | Duet | done | Too hard: merged with Indivior Nov 2026, no combined record, legal charges, negative equity; ref $14.86 vs $33.21 | 2026-12-22 |
| HCS-56 | ~~PRVA~~ | healthcare_services | neutral | Duet | done | Watch: buy $7.65 vs $27.18; ~66x owner earnings, thin margins | 2026-12-22 |
| HCS-57 | ~~SHC~~ | healthcare_services | neutral | Duet | done | Watch: buy $3.08 vs $17.09; $2.2B debt, ethylene oxide suits | 2026-12-22 |
| HCS-58 | ~~VCYT~~ | life_science_tools | neutral | Duet | done | Watch: buy $20.16 vs $36.37; ~29x, payer risk | 2026-12-22 |
| HCS-59 | ~~COCO~~ | beverages | neutral | Duet | done | Watch: buy $24.19 vs $55.22; margin swings | 2026-12-22 |
| HCS-60 | ~~AMRX~~ | pharma_biotech | neutral | Duet | done | Watch: buy $1.97 vs $21.84; $3.2B debt | 2026-12-22 |
| HCS-61 | ~~SPB~~ | food_household | headwind | Duet | done | Watch: buy $25.70 vs $69.34; shrinking sales | 2026-12-22 |
| HCS-62 | ~~LGND~~ | pharma_biotech | neutral | Duet | done | Watch: buy $36.27 vs $289.00; ~79x owner earnings | 2026-12-22 |
| HCS-63 | ~~SAM~~ | beverages | neutral | Duet | done | Watch: buy $90.86 vs $212.26; shrinking, fails 20c | 2026-12-22 |
| HCS-64 | VITL | food_household | headwind | Duet | skipped | Skipped: loss-making (TTM EPS -$0.55, Webull) and small (~$420m value) | 2026-12-22 |
| HCS-65 | ~~HRMY~~ | pharma_biotech | neutral | Duet | done | Watch: buy $30.10 vs $41.21 (~6.6%/yr); one drug, generics ~2030 | 2026-12-22 |
| HCS-66 | ~~TPB~~ | food_household | headwind | Duet | done | Watch: buy $30.00 vs $55.27 (~6.6%/yr); pouch spending | 2026-12-22 |
| HCS-67 | ~~ANIP~~ | pharma_biotech | neutral | Duet | done | Watch: buy $52.83 vs $76.60 (~12%/yr); Cortrophin dependence | 2026-12-22 |
| HCS-68 | ~~INVA~~ | pharma_biotech | neutral | Duet | done | (replaced Dec 24 by DD-INVA: buy $9.76) Watch: buy $17.37 vs $18.12 (~4% above); royalties fading, Armata stake | 2026-12-22 |
| HCS-69 | ~~IMKTA~~ | retail | neutral | Duet | done | Watch: buy $35.08 vs $70.90; profit down 2/3 since 2022 | 2026-12-22 |
| HCS-70 | ~~ANDE~~ | food_household | headwind | Duet | done | Watch: buy $13.67 vs $43.01; commodity and tax-credit driven | 2026-12-22 |
| HCS-71 | ~~CNMD~~ | medical_devices | tailwind | Duet | done | Watch: buy $14.76 vs $43.96 (~6.7%/yr); debt, flat sales | 2026-12-22 |
| HCS-72 | ~~JJSF~~ | food_household | headwind | Duet | done | Watch: buy $36.50 vs $90.67; ~25x, sales dipped | 2026-12-22 |
| HCS-73 | ~~ENR~~ | food_household | headwind | Duet | done | Too hard: debt $3.25B ~8x owner earnings, no growth | 2026-12-22 |
| HCS-74 | ~~HLF~~ | food_household | headwind | Duet | done | Watch: buy $6.94 vs $18.27; debt, MLM risk | 2026-12-22 |
| HCS-75 | ~~COLL~~ | pharma_biotech | neutral | Duet | done | Too hard: $1.2B debt, shrinking pain drugs | 2026-12-22 |
| HCS-76 | ~~NHC~~ | healthcare_services | neutral | Duet | done | Watch: buy $50.01 vs $185.00; ~27x | 2026-12-22 |
| HCS-77 | ~~MD~~ | healthcare_services | neutral | Duet | done | Watch: buy $13.32 vs $28.49; flat revenue | 2026-12-22 |
| HCS-78 | ~~HCSG~~ | healthcare_services | neutral | Duet | done | Watch: buy $12.09 vs $25.40; nursing home customers | 2026-12-22 |
| HCS-79 | ~~PNTG~~ | healthcare_services | neutral | Duet | done | Watch: buy $8.95 vs $34.71; ~33x | 2026-12-22 |
| HCS-80 | ~~EPC~~ | food_household | headwind | Duet | done | Too hard: shrinking profit, $1.28B debt | 2026-12-22 |
| HCS-81 | ~~WMK~~ | retail | neutral | Duet | done | Watch: buy $32.31 vs $70.82; shrinking margin | 2026-12-22 |
| HCS-82 | ~~UVV~~ | business_services | neutral | Duet | done | Watch: buy $14.68 vs $34.82; dividend > EPS | 2026-12-22 |
| HCS-83 | ~~USPH~~ | healthcare_services | neutral | Duet | done | Watch: buy $1.44 vs $98.89; ~35x incl. partners | 2026-12-22 |
| HCS-84 | ~~AMPH~~ | pharma_biotech | neutral | Duet | done | Watch: buy $14.46 vs $29.46 (~7.5%/yr); generic price pressure | 2026-12-22 |
| HCS-85 | ~~PAHC~~ | pharma_biotech | neutral | Duet | done | Watch: buy $9.32 vs $35.75; debt-funded deal | 2026-12-22 |
| HCS-86 | ~~TR~~ | food_household | headwind | Duet | done | Watch: buy $15.77 vs $34.29; ~27x, flat | 2026-12-22 |
| HCS-87 | ~~JBSS~~ | food_household | headwind | Duet | done | Watch: buy $26.80 vs $57.58; flat profit | 2026-12-22 |
| HCS-88 | ~~SENEA~~ | food_household | headwind | Duet | done | Watch: buy $9.53 vs $35.94; profit swings, FY2026 peak | 2026-12-22 |
| HCS-89 | NUS | food_household | headwind | Duet | skipped | Skipped: loss-making (TTM EPS -$4.83, Webull) and small (~$250m value) | 2026-12-22 |
| HCS-90 | ~~CENT~~ | business_services | neutral | Duet | done | Watch: buy $21.01 vs $35.05 (~8%/yr); shrinking sales | 2026-12-22 |
| HCS-91 | ~~SMPL~~ | food_household | headwind | Duet | done | Watch: buy $6.29 vs $12.98; Atkins shrinking, FY27 sales down | 2026-12-22 |
| HCS-92 | PTCT | pharma_biotech | neutral | Duet | skipped | Skipped: loss-making on operations (TTM EPS -$1.38, negative equity; 2025 profit was a one-time royalty sale gain, Webull) | 2026-12-22 |
| HCS-93 | ~~TFX~~ | medical_devices | neutral | Duet | done | Watch: buy $45.82 vs $162.71; mid-breakup, ~23x | 2026-12-22 |
| HCS-94 | ~~LIVN~~ | medical_devices | neutral | Duet | done | Watch: buy $29.01 vs $95.47; ~36x, legal claim | 2026-12-22 |
| HCS-95 | ~~CRVL~~ | healthcare_services | neutral | Duet | done | Watch: buy $41.71 vs $84.14; quality but ~38x | 2026-12-22 |
| HCS-96 | ~~ICUI~~ | medical_devices | neutral | Duet | done | Watch: buy $38.37 vs $168.50; deal not paying off | 2026-12-22 |
| HCS-97 | ~~UNFI~~ | business_services | neutral | Duet | done | Too hard: under 1% margin, debt, one big customer | 2026-12-22 |
| HCS-98 | ~~ATRC~~ | medical_devices | tailwind | Duet | done | Too hard: barely profitable | 2026-12-22 |
| HCS-99 | ~~OMCL~~ | medical_devices | neutral | Duet | done | Watch: buy $19.14 vs $32.75; recovery | 2026-12-22 |
| HCS-100 | ~~IRWD~~ | pharma_biotech | neutral | Duet | done | Too hard: one drug, 2027 price cut, 2029 generics | 2026-12-22 |
| HCS-101 | ~~IART~~ | medical_devices | neutral | Duet | done | Too hard: quality problems, debt | 2026-12-22 |
| HCS-102 | ~~HSTM~~ | healthcare_services | neutral | Duet | done | Watch: buy $10.99 vs $25.52 | 2026-12-22 |
| HCS-103 | ~~INMD~~ | medical_devices | neutral | Duet | done | Full deep dive since the 2019 listing, 2026-12-25: Watch, buy price $8.87 (was $10.51; ~10%/yr at $12.22); cash is 72% of the price but profit is still falling and both 2026 bids ended. Doc https://claude.ai/artifact/P84TZkTAz4NuUqwEG95Ncj | 2026-12-25 |
| HCS-104 | ~~NGVC~~ | retail | neutral | Duet | done | Watch: buy $16.07 vs $27.88; passes 35c | 2026-12-22 |
| HCS-105 | ~~VLGEA~~ | retail | neutral | Duet | done | Watch: buy $30.08 vs $34.71 (10-Q check) | 2026-12-22 |
| HCS-106 | ~~RHHBY~~ | pharma_biotech | neutral | Duet | done | Watch: buy $20.79 vs $58.27 per ADR | 2026-12-22 |
| HCS-107 | ~~NVS~~ | pharma_biotech | neutral | Duet | done | Watch: buy $59.98 vs $146.82 | 2026-12-22 |
| HCS-108 | ~~AZN~~ | pharma_biotech | neutral | Duet | done | Watch: buy $69.53 vs $173.85 | 2026-12-22 |
| HCS-109 | ~~NVO~~ | pharma_biotech | neutral | Duet | done | Watch: buy $16.71 vs $38.14; profit falling | 2026-12-22 |
| HCS-110 | ~~BUD~~ | beverages | headwind | Duet | done | Watch: buy $15.46 vs $75.06; $64bn net debt | 2026-12-22 |
| HCS-111 | ~~UL~~ | food_household | neutral | Duet | done | Watch: buy $21.09 vs $64.23; fails 20c | 2026-12-22 |
| HCS-112 | ~~SNY~~ | pharma_biotech | neutral | Duet | done | Watch: buy $29.08 vs $52.29 | 2026-12-22 |
| HCS-113 | ~~BTI~~ | food_household | headwind | Duet | done | Watch: buy $17.40 vs $56.87 | 2026-12-22 |
| HCS-114 | ~~GSK~~ | pharma_biotech | neutral | Duet | done | Watch: buy $18.35 vs $47.78 | 2026-12-22 |
| HCS-115 | ~~TAK~~ | pharma_biotech | neutral | Duet | done | Watch: buy $3.27 vs $21.23; debt | 2026-12-22 |
| HCS-116 | ~~DEO~~ | beverages | headwind | Duet | done | Watch: buy $35.37 vs $96.66 | 2026-12-22 |
| HCS-117 | ~~CCEP~~ | beverages | neutral | Duet | done | Watch: buy $25.84 vs $113.86 | 2026-12-22 |
| HCS-118 | ~~FMX~~ | beverages | neutral | Duet | done | Watch: buy $30.49 vs $120.90 | 2026-12-22 |
| HCS-119 | ~~HLN~~ | food_household | neutral | Duet | done | Watch: buy $3.24 vs $9.27 | 2026-12-22 |
| HCS-120 | ~~ABEV~~ | beverages | neutral | Duet | done | Watch: buy $1.93 vs $2.62 (filing check); net cash, BRL risk | 2026-12-22 |
| HCS-121 | ~~ALC~~ | medical_devices | neutral | Duet | done | Watch: buy $30.00 vs $76.80 | 2026-12-22 |
| HCS-122 | ~~PHG~~ | medical_devices | neutral | Duet | done | Too hard: recall, consent decree | 2026-12-22 |
| HCS-123 | ~~KOF~~ | beverages | neutral | Duet | done | Watch: buy $44.10 vs $112.10 | 2026-12-22 |
| HCS-124 | ~~SNN~~ | medical_devices | neutral | Duet | done | Watch: buy $12.15 vs $31.60 | 2026-12-22 |
| HCS-125 | ~~FMS~~ | healthcare_services | neutral | Duet | done | Watch: buy $0.77 vs $21.24; intrinsic $14.10 | 2026-12-22 |
| HCS-126 | ~~JBS~~ | food_household | neutral | Duet | done | Too hard: owner bribery history, debt | 2026-12-22 |
| HCS-127 | ~~RDY~~ | pharma_biotech | neutral | Duet | done | Watch: buy $4.06 vs $14.61; Revlimid windfall over | 2026-12-22 |
| HCS-128 | ~~QGEN~~ | life_science_tools | neutral | Duet | done | Watch: buy $16.94 vs $48.59 | 2026-12-22 |
| HCS-129 | ~~GRFS~~ | pharma_biotech | neutral | Duet | done | Too hard: accounting questions, debt | 2026-12-22 |
| HCS-note2 | — | — | — | Duet | note | Added 2026-12-22 16:58 UTC: foreign US-listed health care and staples ~$2-15B (Webull snapshot). Skipped as losses on Webull TTM: BLCO, BHC; HCM barely profitable (TTM EPS $0.10). Under $2B: NOMD, CCU, DOLE, AGRO. Over $15B and not in range: GMAB, ARGX, ASND, BNTX (loss). Also checked 17:05 UTC: ALVO, IMCR (losses), ODD (<$1B). List finished. | 2026-12-22 |
| HCS-130 | ~~BIO~~ | life_science_tools | neutral | Duet | done | Watch: buy $236.53 vs $358.75 | 2026-12-22 |
| HCS-131 | ~~LFST~~ | healthcare_services | neutral | Duet | done | Watch: buy $3.09 vs $15.16 | 2026-12-22 |
| HCS-132 | ~~DOCS~~ | healthcare_services | neutral | Duet | done | Watch: buy $13.66 vs $30.24 | 2026-12-22 |
| HCS-133 | ~~ASTH~~ | healthcare_services | neutral | Duet | done | Watch: buy $5.86 vs $29.29 | 2026-12-22 |
| HCS-134 | ~~ALHC~~ | healthcare_services | neutral | Duet | done | Too hard: thin Medicare Advantage margin | 2026-12-22 |
| HCS-135 | MLAB | life_science_tools | neutral | US_Market | done | done: Rejected (from SEC filings) | 2026-12-22 |
| HCS-136 | RIGL | pharma_biotech | neutral | US_Market | done | done: Too hard (from SEC filings) | 2026-12-22 |
| HCS-137 | ~~TCMD~~ | medical_devices | neutral | Duet | done | Watch: buy $15.43 vs $28.93 | 2026-12-22 |
| HCS-138 | ~~NRC~~ | healthcare_services | neutral | Duet | done | Watch: buy $1.72 vs $26.62 | 2026-12-22 |
| HCS-note3 | — | — | — | Duet | note | Added 2026-12-22 22:10 UTC (Murphy: continue all studies). Skipped as losses on Webull TTM: RDNT, ATEC, EOLS, OSUR, CERT, NEOG, AZTA, PRCT, ANGO, TARS, KIDS, ESTA, AXGN, SDGR, PRGO, EVH, SIBN, CSTL, BRID; ELMD under $0.2B; PINC taken private. | 2026-12-22 |
| HCS-139 | ~~REYN~~ | food_household | neutral | Duet | done | Watch: buy $7.83 vs $22.71 | 2026-12-23 |
| HCS-140 | ~~AVAH~~ | healthcare_services | neutral | Duet | done | Watch: buy $2.26 vs $13.30 | 2026-12-23 |
| HCS-141 | PDEX | medical_devices | neutral | Duet | queued | Health care small cap, no deep dive yet: Pro-Dex (~$0.22B); open for any lane, not started (Duet paused new names 2026-12-23) | 2026-12-23 |
| HCS-note4 | — | — | — | Duet | note | Added 2026-12-23 00:35 UTC (Murphy: continue all studies). Skipped as losses on Webull TTM: ACHC, COTY, QDEL, ENOV, OFIX, NAII, SRTS. Not found on Webull (likely acquired or delisted): KVUE, K, SPTN, CCRN, SEM, EHAB, LANC, FDP, MGPI, CVGW, THS, BRFS, OLPX. | 2026-12-23 |

## Duet lane: S&P 400 and small cap consumer discretionary with no deep dive yet (added 2026-12-22)

Murphy asked on 2026-12-22 to keep researching any company not done yet, 10 lanes at once. This Duet lane takes **S&P 400 and small caps** in consumer discretionary (retail, restaurants, travel and leisure, apparel, autos and parts, home durables) with no deep dive yet; the S&P 500 names are rows 90a-90r. Biggest first (Webull market value 2026-12-22). Left out: names already in `too_hard.md` or sent there by an industry study (rows 62, 64, 70, 73), and loss-makers too unprofitable to value (W, DKNG, PII, HOG, PENN, UAA, WHR, FUN, GT, HELE, CWH, PLAY, KRUS, MNRO, ADNT, DCH, LCID, RIVN, OPLN, VAC, PVH). Large names outside the S&P 500 that neither consumer lane lists yet: CVNA, CPNG, SN, TKO (FLUT, DKNG already too hard).

| Priority | Ticker | Industry | Wind | Owner | Status | Why it is in the queue | Added |
|---|---|---|---|---|---|---|---|
| CDS-01 | ~~YUMC~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Watch, buy price $32.09 (price $51.56, ~7%/yr); China risk, same-store sales falling, bought Pizza Hut China brand Aug 2026 | 2026-12-22 |
| CDS-02 | ~~H~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Watch, buy price $65.25 (price $180.69, ~2%/yr); fee-based brands at ~32x owner earnings, debt $4.4B | 2026-12-22 |
| CDS-03 | ~~PAG~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy price $85.38 (price $213.41, ~2.4%/yr); steady dealer at ~18x owner earnings, 20c test 14c | 2026-12-22 |
| CDS-04 | ~~BURL~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy price $128.92 (price $221.60, ~8.8%/yr); off-price grower at ~21x owner earnings, passes 20c narrowly | 2026-12-22 |
| CDS-05 | ~~SGI~~ | building_construction | tailwind | Duet | done | Done 2026-12-22: Watch, buy price $17.02 (price $58.93, ~1.7%/yr); levered roll-up (Mattress Firm, Leggett & Platt), legacy sales falling | 2026-12-22 |
| CDS-06 | ~~DKS~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy price $67.00 (price $129.50, ~7.4%/yr); passes 20c (22c), Foot Locker drag and debt-funded buyback | 2026-12-22 |
| CDS-07 | ~~GME~~ | retail | neutral | Duet | done | Done 2026-12-22: Too hard (reference ~$19.8 vs $20.32); mostly cash + 43M eBay shares, possible eBay deal, stores shrinking | 2026-12-22 |
| CDS-08 | ~~LTH~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Watch, buy price $17.48 (price $43.48, ~3.2%/yr); premium clubs, capital heavy (capex ~$1.1B/yr), COVID losses | 2026-12-22 |
| CDS-09 | ~~FIVE~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy price $111.09 (price $182.93, ~7.4%/yr); debt-free grower, passes 20c (25c), tariff risk | 2026-12-22 |
| CDS-10 | ~~EAT~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Watch, buy price $77.71 (price $219.67, below 0%/yr if margins normalise); Chili turnaround at peak margins | 2026-12-22 |
| CDS-11 | ~~MUSA~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy price $176.68 (price $480.50, ~2.1%/yr); low-cost fuel chain priced on high 2026 fuel margins | 2026-12-22 |
| CDS-12 | ~~ANF~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy price $87.30 (price $179.52, ~0.7%/yr); fashion turnaround at peak margins, no debt | 2026-12-22 |
| CDS-13 | ~~DDS~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy price $176.46 (price $458.92, about -2.7%/yr); cash-rich department store at post-COVID peak margins | 2026-12-22 |
| CDS-14 | ~~GAP~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy price $15.95 (price $18.98, ~19% above, ~14.5%/yr); cheap no-growth apparel, ~7x normal earnings | 2026-12-22 |
| CDS-15 | ~~CROX~~ | apparel_luxury | neutral | Duet | done | Done 2026-12-22: Watch, buy price $93.37 (price $144.07, ~54% above, ~10%/yr); fad risk, HEYDUDE write-down | 2026-12-22 |
| CDS-16 | ~~CAVA~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Watch, buy price $20.97 (price $54.99, ~162% above, ~-3%/yr); ~77x owner earnings | 2026-12-22 |
| CDS-17 | ~~LAD~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy price $136.58 (price $292.71, ~114% above, ~10.7%/yr); debt 3.07x EBITDA, fails 20c | 2026-12-22 |
| CDS-18 | ~~VSXY~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy price $17.76 (price $77.94, ~4x, ~-6%/yr); turnaround priced in | 2026-12-22 |
| CDS-19 | ~~URBN~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy price $47.31 (price $68.06, ~44% above, ~9%/yr); no debt, fashion swings | 2026-12-22 |
| CDS-20 | ~~OLLI~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy price $53.20 (price $98.18, ~85% above, ~4.5%/yr); good grower, 23x | 2026-12-22 |
| CDS-21 | ~~AN~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy price $76.80 (price $177.05, ~130% above, ~9.6%/yr); leverage, profits normalising | 2026-12-22 |
| CDS-22 | ~~WH~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Watch, buy price $24.70 (price $75.54, ~3x, ~4.8%/yr); flat profit, rising debt | 2026-12-22 |
| CDS-23 | ~~CHH~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Watch, buy price $37.04 (price $114.87, ~3x, ~3.5%/yr); weak 2026, rising debt | 2026-12-22 |
| CDS-24 | ~~RRR~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Watch, buy price $4.13 (price $47.77; intrinsic $35.05, ~2%/yr); debt $3.78B | 2026-12-22 |
| CDS-25 | ~~RUSHA~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy price $16.38 (price $43.15, ~164% above, ~-1%/yr); truck cycle, fails 20c | 2026-12-22 |
| CDS-26 | ~~LEA~~ | autos | headwind | Duet | done | Done 2026-12-22: Watch, buy price $35.27 (price $98.11, ~178% above, ~5%/yr); thin margins, ROE ~10% | 2026-12-22 |
| CDS-27 | ~~CAKE~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Watch, buy price $33.11 (price $93.03, ~181% above, ~-1.5%/yr); 24x, thin margins | 2026-12-22 |
| CDS-28 | ~~FND~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy price $22.66 (price $43.17, ~90% above, ~4.5%/yr); housing slump, fails 20c | 2026-12-22 |
| CDS-29 | ~~MTN~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Watch, buy price $1.40 (price $125.97; intrinsic $45.39, ~-1%/yr); falling profit, debt, payout above earnings | 2026-12-22 |
| CDS-30 | ~~BC~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Watch, buy price $18.18 (price $69.51; intrinsic $56.68, ~2%/yr); boating cycle, write-downs | 2026-12-22 |
| CDS-31 | ~~GTX~~ | autos | headwind | Duet | done | Done 2026-12-22: Watch, buy price $6.80 (price $22.80; intrinsic $14.97, ~-1%/yr); EV shift, debt | 2026-12-22 |
| CDS-32 | ~~VVV~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy price $8.62 (price $37.76; intrinsic $25.00, ~1.5%/yr); 24x, debt after Breeze | 2026-12-22 |
| CDS-33 | ~~ABG~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy price $33.10 (price $206.58; intrinsic $231.34, ~5.7%/yr); debt, fails 20c | 2026-12-22 |
| CDS-34 | ~~SIG~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy $66.75 vs $99.25 (~8.5%/yr) | 2026-12-22 |
| CDS-35 | ~~ASO~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy $37.86 vs $57.24 (~10.6%/yr) | 2026-12-22 |
| CDS-36 | ~~THO~~ | autos | headwind | Duet | done | Done 2026-12-22: Watch, buy $38.46 vs $65.06 (~9.1%/yr mid-cycle) | 2026-12-22 |
| CDS-37 | ~~AEO~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy $12.39 vs $19.49 (~7.9%/yr) | 2026-12-22 |
| CDS-38 | ~~GPI~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy $89.85 vs $262.55 (~9.4%/yr) | 2026-12-22 |
| CDS-39 | ~~OSW~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Watch, buy $13.11 vs $30.99 (~1.6%/yr) | 2026-12-22 |
| CDS-40 | ~~SHAK~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Watch, buy $29.75 vs $65.96 (~2%/yr) | 2026-12-22 |
| CDS-41 | ~~PHIN~~ | autos | headwind | Duet | done | Done 2026-12-22: Watch, buy $22.55 vs $69.64 (~1%/yr) | 2026-12-22 |
| CDS-42 | ~~YETI~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Watch, buy $19.83 vs $32.61 (~7.6%/yr) | 2026-12-22 |
| CDS-43 | ~~SHOO~~ | apparel_luxury | neutral | Duet | done | Done 2026-12-22: Watch, buy $16.45 vs $30.73 (~5.3%/yr) | 2026-12-22 |
| CDS-44 | ~~VC~~ | autos | headwind | Duet | done | Done 2026-12-22: Watch, buy $39.49 vs $84.79 (~1.7%/yr) | 2026-12-22 |
| CDS-45 | ~~DAN~~ | autos | headwind | Duet | done | Done 2026-12-22: Too hard (continuing business unprofitable after tax; ref ~$10 vs $21.21) | 2026-12-22 |
| CDS-46 | ~~WEN~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Too hard (leverage; ref ~$2.19 vs $9.70) | 2026-12-22 |
| CDS-47 | ~~SAH~~ | retail | neutral | Duet | done | Done 2026-12-22: Too hard (leverage; ref ~$51.40 vs $57.91) | 2026-12-22 |
| CDS-48 | ~~ARHS~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy $4.64 vs $11.17 (about -2.5%/yr) | 2026-12-22 |
| CDS-49 | ~~SBH~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy $8.39 vs $16.64 (~8.6%/yr) | 2026-12-22 |
| CDS-50 | ~~BJRI~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Watch, buy $18.03 vs $65.82 (about -9%/yr) | 2026-12-22 |
| CDS-51 | ~~PRKS~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Too hard (leverage; ref ~$14.53 vs $31.45) | 2026-12-22 |
| CDS-52 | ~~RVLV~~ | retail | neutral | Duet | done | Done 2026-12-22: Watch, buy $9.87 vs $19.88 (about -1%/yr) | 2026-12-22 |
| CDS-53 | ~~CRI~~ | apparel_luxury | neutral | Duet | done | Done 2026-12-22: Watch, buy $18.27 vs $33.49 (~6.8%/yr) | 2026-12-22 |
| CDS-54 | ~~BLBD~~ | autos | headwind | Duet | done | Done 2026-12-22: Watch, buy $28.69 vs $36.70 (~13.4%/yr) | 2026-12-22 |
| CDS-55 | ~~ACEL~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Watch, buy $2.45 vs $13.09 (about 0%/yr) | 2026-12-22 |
| CDS-56 | ~~FWRG~~ | restaurants_leisure | neutral | Duet | done | Done 2026-12-22: Watch, buy $5.57 vs $14.32 (~5.6%/yr) | 2026-12-22 |
| CDS-57 | ~~LZB~~ | building_construction | tailwind | Duet | done | Watch: buy $19.79 vs $22.26; ~15.7%/yr, profit falling, no debt | 2026-12-22 |
| CDS-57-full | ~~LZB~~ | building_construction | neutral | Duet | done | Done 2026-12-24 (full 10-year deep dive for Murphy): Watch, buy price $18.22 (was $21.40; price $22.46, 23% above). Review after Q3 FY2027 results, mid-February 2027 | 2026-12-24 |
| CDS-58 | ~~SMP~~ | autos | headwind | Duet | done | Watch: buy $11.18 vs $39.86; ~2.9%/yr, asbestos charges, debt for Nissens | 2026-12-22 |
| CDS-59 | ~~WGO~~ | autos | headwind | Duet | done | Watch: buy $12.95 vs $22.61; ~11.6%/yr mid-cycle, Q1 FY27 loss | 2026-12-22 |
| CDS-60 | ~~MLR~~ | autos | headwind | Duet | done | Watch: buy $25.67 vs $42.11; ~5.9%/yr, sales down 37% in 2025, no debt | 2026-12-22 |
| CDS-61 | ~~PTLO~~ | restaurants_leisure | neutral | Duet | done | Too hard: thin profit, $325M debt; ref ~$1.02 vs $5.24 | 2026-12-22 |
| CDS-62 | ~~ETD~~ | building_construction | tailwind | Duet | done | Watch: buy $13.56 vs $13.34 (at buy price); needs profit recovery, ~12%/yr if flat | 2026-12-22 |
| CDS-63 | ~~CAL~~ | retail | neutral | Duet | done | Watch: buy $5.53 vs $8.97; ~13.6%/yr, Famous Footwear shrinking, $266M debt | 2026-12-22 |
| CDS-64 | ~~BBW~~ | retail | neutral | Duet | done | (replaced Dec 24 by DD-BBW: Too hard, reference $12.59) Watch: buy $14.47, later $17.15, vs $19.69; sales guide cut | 2026-12-22 |
| CDS-65 | ~~CHWY~~ | retail | neutral | Duet | done | Watch: buy $9.84 vs $28.10; about -1%/yr, ~40x owner earnings | 2026-12-22 |
| CDS-66 | ~~ETSY~~ | internet_platforms | neutral | Duet | done | Watch: buy $34.88 vs $74.30; ~4%/yr, flat sales, converts | 2026-12-22 |
| CDS-67 | ~~GOLF~~ | restaurants_leisure | neutral | Duet | done | Watch: buy $31.66 vs $82.35; ~1.6%/yr, ~24x owner earnings | 2026-12-22 |
| CDS-68 | ~~TNL~~ | restaurants_leisure | neutral | Duet | done | Watch $14.10 (second look 2026-12-22; was Too hard) | 2026-12-22 |
| CDS-69 | ~~RSI~~ | restaurants_leisure | neutral | Duet | done | Watch: buy $8.40 vs $13.60; ~9.8%/yr, profitable since 2024, tax risk | 2026-12-22 |
| CDS-70 | ~~HGV~~ | restaurants_leisure | neutral | Duet | done | Too hard: second look with debt split, 20% price below zero | 2026-12-22 |
| CDS-71 | ~~BBWI~~ | retail | neutral | Duet | done | Watch: buy $6.43 vs $13.92; ~11.7%/yr, $3.4B debt, margin pressure | 2026-12-22 |
| CDS-72 | ~~PATK~~ | autos | headwind | Duet | done | Watch $24.52 as combined Patrick LCI (second look 2026-12-23; was Too hard) | 2026-12-23 |
| CDS-73 | ~~SONO~~ | tech_hardware | neutral | Duet | done | Watch: buy $6.98 vs $20.88; about -6%/yr, uneven profits | 2026-12-22 |
| CDS-74 | ~~WWW~~ | apparel_luxury | neutral | Duet | done | Watch: buy $9.67 vs $23.26; ~4.2%/yr, turnaround | 2026-12-22 |
| CDS-75 | ~~EYE~~ | retail | neutral | Duet | done | Watch: buy $7.48 vs $18.55; ~1.8%/yr, profit recovering | 2026-12-22 |
| CDS-76 | ~~CBRL~~ | restaurants_leisure | neutral | Duet | done | Too hard: profit about zero underlying; ref ~$8.33 vs $64.19 | 2026-12-22 |
| CDS-77 | ~~THRM~~ | autos | headwind | Duet | done | Watch: buy $10.38 vs $28.16; ~0.4%/yr, thin margins, yearly charges | 2026-12-22 |
| CDS-78 | ~~GIII~~ | apparel_luxury | neutral | Duet | done | Watch: buy $18.22 vs $26.39; ~6.3%/yr, losing CK/Tommy licenses | 2026-12-22 |
| CDS-79 | ~~RH~~ | retail | neutral | Duet | done | Too hard: $3.28B debt after buybacks; no value on today's earnings | 2026-12-22 |
| CDS-80 | ~~XPEL~~ | autos | neutral | Duet | done | Watch: buy $25.59 vs $35.43; ~12.3%/yr, high ROE, 17.5c | 2026-12-22 |
| CDS-81 | ~~BLMN~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Too hard (leverage) | 2026-12-22 |
| CDS-82 | ~~SWBI~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Watch at $5.06 | 2026-12-22 |
| CDS-83 | ~~RGR~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Watch at $22.23 | 2026-12-22 |
| CDS-84 | ~~MOV~~ | apparel_luxury | neutral | Duet | done | done 2026-12-22, Watch at $17.11 | 2026-12-22 |
| CDS-85 | ~~PZZA~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Too hard (leverage, turnaround) | 2026-12-22 |
| CDS-86 | ~~CSV~~ | business_services | neutral | Duet | done | done 2026-12-22, Watch at $2.10 | 2026-12-22 |
| CDS-87 | ~~MCFT~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Watch at $12.05 | 2026-12-22 |
| CDS-88 | ~~LOCO~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Watch at $8.05 | 2026-12-22 |
| CDS-89 | ~~MBUU~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Watch at $10.80 | 2026-12-22 |
| CDS-90 | ~~OXM~~ | apparel_luxury | neutral | Duet | done | done 2026-12-22, Watch at $10.29 | 2026-12-22 |
| CDS-91 | ~~HVT~~ | retail | neutral | Duet | done | (replaced Dec 24 by DD-HVT: Watch, buy $11.37) done 2026-12-22, Watch at $18.26 | 2026-12-22 |
| CDS-92 | ~~RCKY~~ | apparel_luxury | neutral | Duet | done | done 2026-12-22, Watch at $15.47 | 2026-12-22 |
| CDS-93 | ~~CTRN~~ | retail | neutral | Duet | done | done 2026-12-22, Watch at $20.40 | 2026-12-22 |
| CDS-94 | ~~GCO~~ | retail | neutral | Duet | done | done 2026-12-22, Watch at $13.26 | 2026-12-22 |
| CDS-95 | ~~JACK~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Too hard (leverage) | 2026-12-22 |
| CDS-96 | ~~JOUT~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Watch at $19.92 | 2026-12-22 |
| CDS-97 | ~~FLXS~~ | building_construction | neutral | Duet | done | done 2026-12-22, Watch at $36.63 | 2026-12-22 |
| CDS-98 | ~~DBI~~ | retail | neutral | Duet | done | done 2026-12-22, Too hard (leverage) | 2026-12-22 |
| CDS-99 | ~~VFC~~ | apparel_luxury | neutral | Duet | done | done 2026-12-22, Watch at $4.00 | 2026-12-22 |
| CDS-100 | ~~PTON~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Watch at $2.69 | 2026-12-22 |
| CDS-101 | ~~AAP~~ | retail | neutral | Duet | done | done 2026-12-22, Watch at $21.06 | 2026-12-22 |
| CDS-102 | ~~SWIM~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Watch at $1.88 | 2026-12-22 |
| CDS-103 | ~~WEYS~~ | apparel_luxury | neutral | Duet | done | done 2026-12-22, Watch at $27.64 | 2026-12-22 |
| CDS-104 | ~~CPRI~~ | apparel_luxury | neutral | Duet | done | done 2026-12-22, Watch $3.81 | 2026-12-22 |
| CDS-105 | ~~AFYA~~ | business_services | neutral | Duet | done | done 2026-12-22, Watch $10.28 | 2026-12-22 |
| CDS-106 | ~~GOOS~~ | apparel_luxury | neutral | Duet | done | done 2026-12-22, Watch $1.32 | 2026-12-22 |
| CDS-107 | ~~BWMX~~ | retail | neutral | Duet | done | done 2026-12-22, Watch $7.30 | 2026-12-22 |
| CDS-108 | ~~FNKO~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Watch $1.16 | 2026-12-22 |
| CDS-109 | ~~HBB~~ | building_construction | neutral | Duet | done | done 2026-12-22, Watch $18.30 | 2026-12-22 |
| CDS-110 | ~~JAKK~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Watch $17.79 | 2026-12-22 |
| CDS-111 | ~~ESCA~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Watch $9.14 | 2026-12-22 |
| CDS-112 | ~~JILL~~ | apparel_luxury | neutral | Duet | done | done 2026-12-22, Watch $10.62 (replaced Dec 24 by DD-JILL: Too hard, reference $5.70) | 2026-12-22 |
| CDS-113 | ~~ZUMZ~~ | retail | neutral | Duet | done | (replaced Dec 24 by DD-ZUMZ: Too hard, reference $4.93) done 2026-12-22, Watch $10.33 | 2026-12-22 |
| CDS-114 | ~~HLLY~~ | autos | neutral | Duet | done | done 2026-12-22, Too hard (debt) | 2026-12-22 |
| CDS-115 | ~~SGC~~ | apparel_luxury | neutral | Duet | done | done 2026-12-22, Watch $3.16 | 2026-12-22 |
| CDS-116 | ~~RICK~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Too hard (management) | 2026-12-22 |
| CDS-117 | ~~BSET~~ | building_construction | neutral | Duet | done | done 2026-12-22, Watch $11.73 | 2026-12-22 |
| CDS-118 | ~~LCUT~~ | building_construction | neutral | Duet | done | done 2026-12-22, Too hard (losses, debt) | 2026-12-22 |
| CDS-119 | ~~CAAS~~ | autos | neutral | Duet | done | done 2026-12-22, Watch $2.91 | 2026-12-22 |
| CDS-120 | ~~HOFT~~ | building_construction | neutral | Duet | done | done 2026-12-22, Watch $6.29 | 2026-12-22 |
| CDS-121 | ~~LOVE~~ | retail | neutral | Duet | done | done 2026-12-22, Too hard (SEC accounting case) | 2026-12-22 |
| CDS-122 | ~~BDL~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Watch $16.17 | 2026-12-22 |
| CDS-123 | ~~TOUR~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable) | 2026-12-22 |
| CDS-124 | ~~DIN~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Too hard (debt) | 2026-12-22 |
| CDS-125 | ~~ARKO~~ | retail | neutral | Duet | done | done 2026-12-22, Too hard (debt) | 2026-12-22 |
| CDS-126 | ~~ELA~~ | retail | neutral | Duet | done | done 2026-12-22, Watch $4.70 | 2026-12-22 |
| CDS-127 | ~~LE~~ | retail | neutral | Duet | done | done 2026-12-22, Too hard (new structure) | 2026-12-22 |
| CDS-128 | ~~TLYS~~ | retail | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable) | 2026-12-22 |
| CDS-129 | ~~CPHC~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Watch $9.09 | 2026-12-22 |
| CDS-130 | ~~MLCO~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Too hard (debt) | 2026-12-22 |
| CDS-131 | ~~TRVG~~ | internet_platforms | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable) | 2026-12-22 |
| CDS-132 | ~~CDRO~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Too hard (late reports) | 2026-12-22 |
| CDS-133 | ~~TBCH~~ | tech_hardware | neutral | Duet | done | done 2026-12-22, Watch $1.90 | 2026-12-22 |
| CDS-134 | ~~AOUT~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable) | 2026-12-22 |
| CDS-135 | ~~CURI~~ | media_entertainment | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable) | 2026-12-22 |
| CDS-136 | ~~VNCE~~ | apparel_luxury | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable) | 2026-12-22 |
| CDS-137 | ~~WOOF~~ | retail | neutral | Duet | done | done 2026-12-22, Too hard (debt) | 2026-12-22 |
| CDS-138 | ~~DAO~~ | business_services | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable) | 2026-12-22 |
| CDS-139 | ~~DRVN~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Too hard (restatement) | 2026-12-22 |
| CDS-140 | ~~CCU~~ | beverages | neutral | Duet | done | done 2026-12-22, Watch $0.59 | 2026-12-22 |
| CDS-141 | ~~ODD~~ | food_household | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable) | 2026-12-22 |
| CDS-142 | ~~HNST~~ | food_household | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable) | 2026-12-22 |
| CDS-143 | ~~MAMA~~ | food_household | neutral | Duet | done | done 2026-12-22, Watch $3.20 | 2026-12-22 |
| CDS-144 | ~~LWAY~~ | food_household | neutral | Duet | done | done 2026-12-22, Watch $5.28 | 2026-12-22 |
| CDS-145 | ~~NATR~~ | food_household | neutral | Duet | done | (replaced Dec 24 by DD-NATR: buy $6.45) done 2026-12-22, Watch $9.50 | 2026-12-22 |
| CDS-146 | ~~NOMD~~ | food_household | neutral | Duet | done | done 2026-12-22, Too hard (debt) | 2026-12-22 |
| CDS-147 | ~~DOLE~~ | food_household | neutral | Duet | done | done 2026-12-22, Watch $3.66 | 2026-12-22 |
| CDS-148 | ~~AGRO~~ | food_household | neutral | Duet | done | done 2026-12-22, Too hard (new structure) | 2026-12-22 |
| CDS-149 | ~~AVO~~ | food_household | neutral | Duet | done | done 2026-12-22, Watch $1.08 | 2026-12-22 |
| CDS-150 | ~~VFF~~ | food_household | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable) | 2026-12-22 |
| CDS-151 | ~~DDL~~ | retail | neutral | Duet | done | done 2026-12-22, Too hard (business sold) | 2026-12-22 |
| CDS-152 | ~~GO~~ | retail | neutral | Duet | done | done 2026-12-22, Too hard (39x owner earnings, write-downs) | 2026-12-22 |
| CDS-153 | ~~WEST~~ | beverages | neutral | Duet | done | done 2026-12-22, Too hard (losses, debt) | 2026-12-22 |
| CDS-154 | ~~DNUT~~ | food_household | neutral | Duet | done | done 2026-12-22, Too hard (losses, debt) | 2026-12-22 |
| CDS-155 | ~~VITL~~ | food_household | neutral | Duet | done | done 2026-12-22, Watch $3.59 | 2026-12-22 |
| CDS-156 | ~~OTLY~~ | food_household | neutral | Duet | done | done 2026-12-22, Too hard (losses, debt) | 2026-12-22 |
| CDS-157 | ~~BGS~~ | food_household | neutral | Duet | done | done 2026-12-22, Too hard (debt) | 2026-12-22 |
| CDS-158 | ~~USNA~~ | food_household | neutral | Duet | done | done 2026-12-22, Watch $9.61 | 2026-12-22 |
| CDS-159 | ~~CLW~~ | materials | neutral | Duet | done | done 2026-12-22, Too hard (losses, debt) | 2026-12-22 |
| CDS-160 | ~~NUS~~ | food_household | neutral | Duet | done | done 2026-12-22, Too hard (business shrinking) | 2026-12-22 |
| CDS-161 | ~~BRCC~~ | beverages | neutral | Duet | done | done 2026-12-22, Too hard (losses) | 2026-12-22 |
| CDS-162 | ~~LMNR~~ | food_household | neutral | Duet | done | done 2026-12-22, Too hard (business) | 2026-12-22 |
| CDS-163 | ~~BYND~~ | food_household | neutral | Duet | done | done 2026-12-22, Too hard (losses) | 2026-12-22 |
| CDS-164 | ~~MED~~ | food_household | neutral | Duet | done | done 2026-12-22, Too hard (business) | 2026-12-22 |
| CDS-165 | ~~ZVIA~~ | beverages | neutral | Duet | done | done 2026-12-22, Too hard (losses) | 2026-12-22 |
| CDS-166 | ~~LFVN~~ | food_household | neutral | Duet | done | done 2026-12-22, Watch $1.56 | 2026-12-22 |
| CDS-167 | ~~SOWG~~ | food_household | neutral | Duet | done | done 2026-12-22, Too hard (no business) | 2026-12-22 |
| CDS-168 | ~~HAIN~~ | food_household | neutral | Duet | done | done 2026-12-22, Too hard (debt, distress) | 2026-12-22 |
| CDS-169 | ~~MICC~~ | food_household | neutral | Duet | done | done 2026-12-22, Watch $6.07 | 2026-12-22 |
| CDS-170 | ~~TBBB~~ | retail | neutral | Duet | done | done 2026-12-22, Watch $7.24 (second look 2026-12-23; was Too hard) | 2026-12-22 |
| CDS-171 | ~~CHA~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Watch $10.63 | 2026-12-22 |
| CDS-172 | ~~MSGE~~ | media_entertainment | neutral | Duet | done | done 2026-12-22, Watch $10.82 | 2026-12-22 |
| CDS-173 | ~~IMAX~~ | media_entertainment | neutral | Duet | done | done 2026-12-22, Watch $9.98 | 2026-12-22 |
| CDS-174 | ~~FIGS~~ | apparel_luxury | neutral | Duet | done | done 2026-12-22, Watch $4.42 | 2026-12-22 |
| CDS-175 | ~~SG~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-176 | ~~PII~~ | autos | neutral | Duet | done | done 2026-12-22, Watch $12.66 | 2026-12-22 |
| CDS-177 | ~~HOG~~ | autos | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-178 | ~~VAC~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Watch $3.68 (second look) | 2026-12-22 |
| CDS-179 | ~~W~~ | retail | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-180 | ~~PENN~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Too hard (leverage) | 2026-12-22 |
| CDS-181 | ~~NWL~~ | food_household | neutral | Duet | done | done 2026-12-22, Too hard (leverage) | 2026-12-22 |
| CDS-182 | ~~SPHR~~ | media_entertainment | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-183 | ~~HELE~~ | food_household | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-184 | ~~GT~~ | autos | neutral | Duet | done | done 2026-12-22, Too hard (leverage) | 2026-12-22 |
| CDS-185 | ~~ADNT~~ | autos | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-186 | ~~COUR~~ | business_services | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-187 | ~~FUN~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Too hard (leverage) | 2026-12-22 |
| CDS-188 | ~~FOXF~~ | autos | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-189 | ~~REAL~~ | retail | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-190 | ~~CWH~~ | retail | neutral | Duet | done | done 2026-12-22, Too hard (leverage) | 2026-12-22 |
| CDS-191 | ~~SFIX~~ | retail | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-192 | ~~WRBY~~ | retail | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-193 | ~~KRUS~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-194 | ~~MNRO~~ | retail | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-195 | ~~PLAY~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Too hard (leverage) | 2026-12-22 |
| CDS-196 | ~~CPS~~ | autos | neutral | Duet | done | done 2026-12-22, Too hard (leverage) | 2026-12-22 |
| CDS-197 | ~~CLAR~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-198 | ~~VRA~~ | apparel_luxury | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-199 | ~~DLTH~~ | retail | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-200 | ~~TDUP~~ | retail | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-201 | ~~CATO~~ | retail | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-202 | ~~SRI~~ | autos | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-203 | ~~MPAA~~ | autos | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-204 | ~~PRTS~~ | retail | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-205 | ~~UEIC~~ | tech_hardware | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-206 | ~~KOSS~~ | tech_hardware | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-207 | ~~TTSH~~ | retail | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-208 | ~~PETS~~ | retail | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-209 | ~~BARK~~ | retail | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-210 | ~~CHGG~~ | business_services | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-211 | ~~NDLS~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-212 | ~~RRGB~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-213 | ~~PLBY~~ | apparel_luxury | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-214 | ~~GPRO~~ | tech_hardware | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-215 | ~~VUZI~~ | tech_hardware | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-217 | ~~PRPL~~ | retail | neutral | Duet | done | done 2026-12-22, Too hard (unpredictable earnings) | 2026-12-22 |
| CDS-218 | ~~GTIM~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Watch $0.50 | 2026-12-22 |
| CDS-219 | ~~CALY~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Watch $7.80 (second look) | 2026-12-22 |
| CDS-220 | ~~DCH~~ | autos | neutral | Duet | done | done 2026-12-22, Too hard (leverage) | 2026-12-22 |
| CDS-221 | ~~OPLN~~ | autos | neutral | Duet | done | done 2026-12-22, Watch $13.07 (second look) | 2026-12-22 |
| CDS-222 | ~~BRSL~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Too hard (leverage) | 2026-12-22 |
| CDS-223 | ~~LUCK~~ | restaurants_leisure | neutral | Duet | done | done 2026-12-22, Too hard (leverage) | 2026-12-22 |

## Duet lane (continued): large US-listed financials and REITs outside the S&P 500 (added 2026-12-22)

Murphy said "Continue" (2026-12-22). Large names listed in the US (incl. foreign banks' ADRs) that are not in the S&P 500 and not in the S&P 400/small cap Duet lane. Biggest first (market value, Webull 2026-12-22). TPG, BN already too hard.

| Priority | Ticker | Industry | Wind | Owner | Status | Why it is in the queue | Added |
|---|---|---|---|---|---|---|---|
| 83-1 | ~~HSBC~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $43.45 (intrinsic $68; price $77.12, 1.35x book, ~5.5%/yr). Asia-focused; ROE 11-12.5%, China/HK risk | 2026-12-22 |
| 83-2 | ~~RY~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $101.30 (intrinsic $142; price $180.08, 2.37x book, ~5.9%/yr). Canada's top bank, ROE ~15% | 2026-12-22 |
| 83-3 | ~~MUFG~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $8.75 (intrinsic $13.43; price $18.765, 1.45x book, ~1.5%/yr). ROE ~11% now, ~9% avg | 2026-12-22 |
| 83-4 | ~~TD~~ | banks | neutral | Duet | done | Done 2026-12-22: Too hard (bank gate 1). 2024 US AML guilty plea (~$3B), US asset cap and monitorship; price $107.67 | 2026-12-22 |
| 83-5 | ~~SAN~~ | banks | neutral | Duet | done | Largest euro-area bank listed in the US as an ADR. | 2026-12-22 |
| 83-6 | ~~HDB~~ | banks | neutral | Duet | done | Largest Indian bank listed in the US. | 2026-12-22 |
| 83-7 | ~~SMFG~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $10.83 (intrinsic $16.53; price $21.865, 1.36x book, ~2.8%/yr). Best megabank; ROE ~10% now | 2026-12-22 |
| 83-8 | ~~UBS~~ | banks | neutral | Duet | done | Largest Swiss bank, wealth manager. | 2026-12-22 |
| 83-9 | ~~IBN~~ | banks | neutral | Duet | done | Large Indian bank listed in the US. | 2026-12-22 |
| 83-10 | ~~BBVA~~ | banks | neutral | Duet | done | Large euro-area bank listed in the US as an ADR. | 2026-12-22 |
| 83-11 | ~~MFG~~ | banks | neutral | Duet | done | Done 2026-12-22: Watch, buy price $4.00 (intrinsic $6.10; price $9.255, 1.56x book, ~0%/yr). Weakest megabank | 2026-12-22 |
| 83-12 | ~~BMO~~ | banks | neutral | Duet | done | Large Canadian bank. | 2026-12-22 |
| 83-13 | ~~BNS~~ | banks | neutral | Duet | done | Large Canadian bank. | 2026-12-22 |
| 83-14 | ~~CM~~ | banks | neutral | Duet | done | Large Canadian bank. | 2026-12-22 |
| 83-15 | ~~ING~~ | banks | neutral | Duet | done | Large Dutch bank listed in the US. | 2026-12-22 |
| 83-16 | ~~BAM~~ | asset_managers_brokers | neutral | Duet | done | Largest alternative manager outside the S&P 500. | 2026-12-22 |
| 83-17 | ~~BCS~~ | banks | neutral | Duet | done | Large UK bank listed in the US. | 2026-12-22 |
| 83-18 | ~~LYG~~ | banks | neutral | Duet | done | Large UK bank listed in the US. | 2026-12-22 |
| 83-19 | ~~MFC~~ | insurance | neutral | Duet | done | Large Canadian life insurer. | 2026-12-22 |
| 83-20 | ~~NU~~ | banks | neutral | Duet | done | Largest Latin American digital bank, US-listed. | 2026-12-22 |
| 83-21 | ~~DB~~ | banks | neutral | Duet | done | Too hard: open BaFin AML order, prosecutor probe | 2026-12-22 |
| 83-22 | ~~TRI~~ | financial_data_exchanges | neutral | Duet | done | Large data and software company, US-listed, not in the S&P 500. | 2026-12-22 |
| 83-23 | ~~SLF~~ | insurance | neutral | Duet | done | Large Canadian life insurer. | 2026-12-22 |
| 83-24 | ~~ITUB~~ | banks | neutral | Duet | done | Largest Brazilian bank listed in the US. | 2026-12-22 |
| 83-25 | ~~AFRM~~ | consumer_finance | neutral | Duet | done | Too hard: unpredictable, first profit FY2026 | 2026-12-22 |
| 83-26 | ~~SOFI~~ | consumer_finance | neutral | Duet | done | Already done earlier the same day under row FM-04 (Too hard); that write-up kept. | 2026-12-22 |
| 83-27 | ~~OWL~~ | asset_managers_brokers | neutral | Duet | done | Large alternative manager not in the S&P 500. | 2026-12-22 |
| 83-28 | ~~WPC~~ | real_estate | neutral | Duet | done | Large net-lease REIT not in the S&P 500. | 2026-12-22 |
| 83-29 | ~~CG~~ | asset_managers_brokers | neutral | Duet | done | Large alternative manager not in the S&P 500. | 2026-12-22 |

## Duet lane (third group): more large US-listed financials and REITs, about $15B and up (added 2026-12-22)

Murphy said "Continue" (2026-12-22); next group after rows 83-*. US-listed names (mostly foreign banks, insurers and lenders) worth about $15B or more that no queue row or industry folder covered yet. Biggest first (market value, Webull 2026-12-22). BN and TPG skipped (already too hard).

| Priority | Ticker | Industry | Wind | Owner | Status | Why it is in the queue | Added |
|---|---|---|---|---|---|---|---|
| 84-1 | ~~NWG~~ | banks | neutral | Duet | done | Large UK bank listed in the US. | 2026-12-22 |
| 84-2 | ~~RKT~~ | consumer_finance | neutral | Duet | done | Too hard: cyclical, two 2025 mergers | 2026-12-22 |
| 84-3 | ~~KB~~ | banks | neutral | Duet | done | Largest Korean bank listed in the US. | 2026-12-22 |
| 84-4 | ~~IX~~ | conglomerates | neutral | Duet | done | Large Japanese financial group listed in the US. | 2026-12-22 |
| 84-5 | ~~PUK~~ | insurance | neutral | Duet | done | Large Asia-focused life insurer listed in the US. | 2026-12-22 |
| 84-6 | ~~SHG~~ | banks | neutral | Duet | done | Large Korean bank listed in the US. | 2026-12-22 |
| 84-7 | ~~BAP~~ | banks | neutral | Duet | done | Largest Peruvian bank group, US-listed. | 2026-12-22 |
| 84-8 | ~~NMR~~ | asset_managers_brokers | neutral | Duet | done | Largest Japanese broker, US-listed. | 2026-12-22 |
| 84-9 | ~~CIB~~ | banks | neutral | Duet | done | Largest Colombian bank, US-listed. | 2026-12-22 |
| 84-10 | ~~BCH~~ | banks | neutral | Duet | done | Large Chilean bank, US-listed. | 2026-12-22 |
| 84-11 | ~~BSBR~~ | banks | neutral | Duet | done | Large Brazilian bank, US-listed. | 2026-12-22 |
| 84-12 | ~~WF~~ | banks | neutral | Duet | done | Large Korean bank, US-listed. | 2026-12-22 |

## Duet lane (fourth group): US-listed financials and REITs, $5-15B, not yet studied (added 2026-12-22)

Murphy's standing plan (keep studying every company not done yet). Foreign and US names worth about $5-15B that no queue row or folder covers; checked against the S&P 400/small cap Duet lane (FM-* rows). Corebridge (CRBG) and Annaly (NLY) skipped: already too hard / in FM lane. Biggest first.

| Priority | Ticker | Industry | Wind | Owner | Status | Why it is in the queue | Added |
|---|---|---|---|---|---|---|---|
| 85-1 | ~~ARCC~~ | asset_managers_brokers | neutral | Duet | done | Largest business development company. | 2026-12-22 |
| 85-2 | ~~BBD~~ | banks | neutral | Duet | done | Large Brazilian bank, US-listed. | 2026-12-22 |
| 85-3 | ~~FUTU~~ | asset_managers_brokers | neutral | Duet | done | Too hard: China regulator red flag, boom earnings | 2026-12-22 |
| 85-4 | ~~CNA~~ | insurance | neutral | Duet | done | Watch at $31.25 | 2026-12-22 |
| 85-5 | ~~AEG~~ | insurance | neutral | Duet | done | US-listed life insurer (Transamerica). | 2026-12-22 |
| 85-6 | ~~BSAC~~ | banks | neutral | Duet | done | Large Chilean bank, US-listed. | 2026-12-22 |
| 85-7 | ~~BEKE~~ | real_estate | neutral | Duet | done | Too hard: China housing cycle | 2026-12-22 |
| 85-8 | ~~KSPI~~ | banks | neutral | Duet | done | Large Kazakh payments and banking platform, Nasdaq-listed. | 2026-12-22 |
| 85-9 | ~~XP~~ | asset_managers_brokers | neutral | Duet | done | Largest Brazilian investment platform, US-listed. | 2026-12-22 |
| 85-10 | ~~GGAL~~ | banks | neutral | Duet | done | Too hard: Argentina | 2026-12-22 |
| 85-11 | ~~AHR~~ | real_estate | neutral | Duet | done | Large healthcare REIT, listed 2024. | 2026-12-22 |
| 85-12 | ~~CHYM~~ | consumer_finance | neutral | Duet | done | Too hard: see too_hard.md | 2026-12-22 |
| 85-13 | ~~CRCL~~ | payments | neutral | Duet | done | Too hard: see too_hard.md | 2026-12-22 |
| 85-14 | ~~LINE~~ | real_estate | neutral | Duet | done | Rejected: losses, debt, value below price | 2026-12-22 |
| 85-15 | ~~KLAR~~ | consumer_finance | neutral | Duet | done | Too hard: see too_hard.md | 2026-12-22 |
| 85-16 | ~~FIGR~~ | consumer_finance | neutral | Duet | done | Too hard: see too_hard.md | 2026-12-22 |

Added 2026-12-22 night (IMS-292 onward): US-listed companies in Webull's industrial, materials, energy and utility sectors worth $0.3-1B with no verdict in the repo (screen of 167; 23 left out for other lanes' sectors: PAYS, BTGO, PICS, SBC, VALU, CASS, ACTG, CTEV, HCKT, MTC, OIO, EGG, NUAI, KRNT, ONT, JXG, ZKH, PHOE, JLHL, ELMT, LIS, WHK, KELYB; 31 already done in the IM- rows). Too hard straight from the screen: net loss in 2 or more of the last 6 years, TTM loss, under 4 years of history, or a commodity producer. ROCK, KOP and BXC have a TTM loss but profit in every other year, so they get a deep dive.

| Priority | Ticker | Industry | Wind | Owner | Status | Why it is in the queue | Added |
|---|---|---|---|---|---|---|---|
| IMS-292 | ~~CYRX~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$33M), 2021 (-$276M), 2022 (-$37M), 2023 (-$100M), 2024 (-$115M); TTM EPS -0.9815; no deep dive | 2026-12-22 |
| IMS-293 | ~~SB~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: dry-bulk ship owner; no deep dive | 2026-12-22 |
| IMS-294 | ~~FET~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$97M), 2021 (-$83M), 2023 (-$19M), 2024 (-$135M), 2025 (-$9.7M); no deep dive | 2026-12-22 |
| IMS-295 | ~~HPK~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: oil E&P; TTM EPS -0.9916; no deep dive | 2026-12-22 |
| IMS-296 | ~~ITG~~ | building_construction | neutral | Duet | done | Done 2026-12-22: Too hard: only 2 annual year(s); TTM EPS -0.5479; no deep dive | 2026-12-22 |
| IMS-297 | ~~RJET~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2022 (-$183M), 2023 (-$120M), 2024 (-$91M); no deep dive | 2026-12-22 |
| IMS-298 | ~~GPRE~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: ethanol producer; losses 2020 (-$109M), 2021 (-$66M), 2022 (-$127M), 2023 (-$93M), 2024 (-$82M), 2025 (-$121M); no deep dive | 2026-12-22 |
| IMS-299 | ~~SBR~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: oil & gas royalty trust; no deep dive | 2026-12-22 |
| IMS-300 | ~~SXC~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: coke maker (steel input); TTM EPS -0.647; no deep dive | 2026-12-22 |
| IMS-301 | ~~CNL~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: copper/gold explorer; losses 2020 (-$0.0M), 2021 (-$17M), 2022 (-$17M), 2023 (-$19M), 2024 (-$27M), 2025 (-$50M); TTM EPS -0.7494; no deep dive | 2026-12-22 |
| IMS-302 | ~~IE~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: copper explorer; losses 2020 (-$25M), 2021 (-$59M), 2022 (-$150M), 2023 (-$199M), 2024 (-$129M), 2025 (-$106M); TTM EPS -0.3246; no deep dive | 2026-12-22 |
| IMS-303 | ~~FTK~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$136M), 2021 (-$30M), 2022 (-$42M); no deep dive | 2026-12-22 |
| IMS-304 | ~~CMP~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2022 (-$21M), 2024 (-$206M), 2025 (-$80M); no deep dive | 2026-12-22 |
| IMS-305 | ~~BV~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard (revisited 2026-12-22): $931M debt plus $512M redeemable preferred vs ~$75M owner earnings | 2026-12-22 |
| IMS-306 | ~~ADSE~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2021 (EUR -$88M), 2022 (EUR -$19M), 2023 (EUR -$55M), 2024 (EUR -$98M), 2025 (EUR -$55M); TTM EPS -1.5373; no deep dive | 2026-12-22 |
| IMS-307 | ~~PUMP~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$107M), 2021 (-$54M), 2024 (-$138M); TTM EPS -0.0061; no deep dive | 2026-12-22 |
| IMS-308 | ~~SLSR~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: copper explorer; losses 2020 (-$26M), 2021 (-$57M), 2022 (-$59M), 2023 (-$41M), 2024 (-$77M), 2025 (-$42M); TTM EPS -0.1368; no deep dive | 2026-12-22 |
| IMS-309 | ~~HSLV~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: silver explorer; losses 2022 (-$0.5M), 2023 (-$3.8M), 2024 (-$1.5M); only 3 annual year(s); TTM EPS -0.0341; no deep dive | 2026-12-22 |
| IMS-310 | ~~APC~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: spun off from ARKO with 4 years of figures, profit down each year, $294M debt; no deep dive | 2026-12-22 |
| IMS-311 | ~~KRO~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: TiO2 maker; losses 2023 (-$49M), 2025 (-$111M); TTM EPS -0.3273; no deep dive | 2026-12-22 |
| IMS-312 | ~~FWRD~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2024 (-$817M), 2025 (-$108M); TTM EPS -8.0288; no deep dive | 2026-12-22 |
| IMS-313 | ~~NEWP~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: silver explorer; losses 2021 (-$6.6M), 2022 (-$6.4M), 2023 (-$8.1M), 2024 (-$6.0M), 2025 (-$3.8M), 2026 (-$4.2M); TTM EPS -0.0263; no deep dive | 2026-12-22 |
| IMS-314 | ~~TATT~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$5.3M), 2021 (-$3.6M), 2022 (-$1.6M); no deep dive | 2026-12-22 |
| IMS-315 | ~~SCZM~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$1.5M), 2021 (-$12M), 2022 (-$18M), 2023 (-$11M); no deep dive | 2026-12-22 |
| IMS-316 | ~~XTND~~ | aerospace_defense | neutral | Duet | done | Done 2026-12-22: Too hard: TTM EPS -0.585; no deep dive | 2026-12-22 |
| IMS-317 | ~~HTLD~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2024 (-$30M), 2025 (-$52M); TTM EPS -0.148; no deep dive | 2026-12-22 |
| IMS-318 | ~~NWCL~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Too hard: only 2 annual year(s); TTM EPS -0.0001; no deep dive | 2026-12-22 |
| IMS-319 | ~~AESI~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$34M), 2025 (-$50M); TTM EPS -1.1203; no deep dive | 2026-12-22 |
| IMS-320 | ~~ROCK~~ | building_construction | neutral | Duet | done | Done 2026-12-22: Too hard: 2026 debt-funded purchase took debt to $1.24B, losses on businesses being sold; no deep dive | 2026-12-22 |
| IMS-321 | ~~TBN~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: gas explorer; losses 2021 (-$16M), 2022 (-$7.3M), 2023 (-$32M), 2024 (-$22M), 2025 (-$37M), 2026 (-$26M); TTM EPS -1.1595; no deep dive | 2026-12-22 |
| IMS-322 | ~~SMC~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2021 (-$37M), 2022 (-$141M), 2023 (-$52M), 2024 (-$122M), 2025 (-$5.9M); TTM EPS -0.3892; no deep dive | 2026-12-22 |
| IMS-323 | ~~AEBI~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Too hard: only 3 annual year(s); no deep dive | 2026-12-22 |
| IMS-324 | ~~NX~~ | building_construction | neutral | Duet | done | Done 2026-12-22: Watch, buy $4.19 vs $15.35, ~6.5%/yr | 2026-12-22 |
| IMS-325 | ~~CPAC~~ | materials | neutral | Duet | done | Done 2026-12-22: Watch, buy $2.64 vs $8.33, ~2.8%/yr | 2026-12-22 |
| IMS-326 | ~~MTUS~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: steel maker; losses 2020 (-$62M), 2025 (-$1.2M); no deep dive | 2026-12-22 |
| IMS-327 | ~~NVRI~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2023 (-$137M), 2024 (-$195M), 2025 (-$228M); only 3 annual year(s); TTM EPS -20.5339; no deep dive | 2026-12-22 |
| IMS-328 | ~~TXO~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: oil & gas E&P; losses 2020 (-$163M), 2022 (-$7.7M), 2023 (-$104M), 2025 (-$22M); TTM EPS -1.3712; no deep dive | 2026-12-22 |
| IMS-329 | ~~GRNT~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: non-op oil & gas E&P; TTM EPS -0.4037; no deep dive | 2026-12-22 |
| IMS-330 | ~~MAKO~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: gold miner; losses 2020 (-$12M), 2022 (-$12M); no deep dive | 2026-12-22 |
| IMS-331 | ~~MG~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (revisited 2026-12-22): being bought by H.I.G. Capital for $20.35 a share in cash, holders approved | 2026-12-22 |
| IMS-332 | ~~UMAC~~ | aerospace_defense | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$0.1M), 2021 (-$0.2M), 2022 (-$1.2M), 2023 (-$2.4M), 2024 (-$32M), 2025 (-$19M); TTM EPS -0.7393; no deep dive | 2026-12-22 |
| IMS-333 | ~~ACDC~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2023 (-$98M), 2024 (-$215M), 2025 (-$369M); TTM EPS -2.1551; no deep dive | 2026-12-22 |
| IMS-334 | ~~PANL~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: dry-bulk shipping; no deep dive | 2026-12-22 |
| IMS-335 | ~~OI~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2023 (-$103M), 2024 (-$106M), 2025 (-$129M); TTM EPS -7.7972; no deep dive | 2026-12-22 |
| IMS-336 | ~~ULH~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: $678M debt, capex above depreciation, 2025 loss of $100M; no deep dive | 2026-12-22 |
| IMS-337 | ~~HMH~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: drilling equipment tied to rig activity, only 4 years of figures with a 2022 loss, most of the equity held by other owners | 2026-12-22 |
| IMS-338 | ~~NRGV~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$24M), 2021 (-$31M), 2022 (-$78M), 2023 (-$98M), 2024 (-$136M), 2025 (-$104M); TTM EPS -0.6339; no deep dive | 2026-12-22 |
| IMS-339 | ~~BW~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$10M), 2022 (-$23M), 2023 (-$197M), 2024 (-$60M), 2025 (-$36M); no deep dive | 2026-12-22 |
| IMS-340 | ~~KOP~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: debt $888M vs ~$100M owner earnings, $216M Q2 2026 charge; no deep dive | 2026-12-22 |
| IMS-341 | ~~MATV~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2022 (-$6.6M), 2023 (-$310M), 2024 (-$49M), 2025 (-$337M); no deep dive | 2026-12-22 |
| IMS-342 | ~~OGG~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: gold developer; losses 2020 (CAD -$8.1M), 2021 (CAD -$133M), 2022 (CAD -$192M), 2023 (CAD -$182M), 2024 (CAD -$86M), 2025 (CAD -$169M); no deep dive | 2026-12-22 |
| IMS-343 | ~~YSS~~ | aerospace_defense | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2023 (-$30M), 2024 (-$99M), 2025 (-$84M); only 3 annual year(s); TTM EPS -7.9867; no deep dive | 2026-12-22 |
| IMS-344 | ~~CMCO~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2025 (-$5.1M), 2026 (-$230M); TTM EPS -12.0459; no deep dive | 2026-12-22 |
| IMS-345 | ~~DC~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: gold explorer; losses 2020 (-$1.1M), 2022 (-$13M), 2023 (-$36M), 2024 (-$34M), 2025 (-$30M); TTM EPS -0.2714; no deep dive | 2026-12-22 |
| IMS-346 | ~~VTS~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: non-op oil & gas E&P; losses 2020 (-$8.9M), 2023 (-$20M); TTM EPS -1.1623; no deep dive | 2026-12-22 |
| IMS-347 | ~~FMC~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: TTM EPS -33.045; no deep dive | 2026-12-22 |
| IMS-348 | ~~VHI~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: TiO2 (Kronos) + chemicals; losses 2023 (-$12M), 2025 (-$58M); no deep dive | 2026-12-22 |
| IMS-349 | ~~EOSE~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$69M), 2021 (-$124M), 2022 (-$230M), 2023 (-$230M), 2024 (-$686M), 2025 (-$970M); TTM EPS -0.0976; no deep dive | 2026-12-22 |
| IMS-350 | ~~CRML~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: rare-earth developer; losses 2022 (-$0.3M), 2023 (-$5.5M), 2024 (-$139M), 2025 (-$52M), 2026 (-$228M); TTM EPS -1.8658; no deep dive | 2026-12-22 |
| IMS-351 | ~~EGY~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: oil & gas E&P; losses 2020 (-$48M), 2025 (-$41M); TTM EPS -1.4508; no deep dive | 2026-12-22 |
| IMS-352 | ~~BBCP~~ | building_construction | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$61M), 2021 (-$15M); no deep dive | 2026-12-22 |
| IMS-353 | ~~TITN~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2025 (-$37M), 2026 (-$54M); TTM EPS -2.4854; no deep dive | 2026-12-22 |
| IMS-354 | ~~SATL~~ | aerospace_defense | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$22M), 2021 (-$96M), 2022 (-$37M), 2023 (-$61M), 2024 (-$116M), 2025 (-$4.8M); TTM EPS -0.5812; no deep dive | 2026-12-22 |
| IMS-355 | ~~RMIX~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: only 3 annual year(s); TTM EPS -0.9662; no deep dive | 2026-12-22 |
| IMS-356 | ~~WNC~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$97M), 2024 (-$284M); TTM EPS -3.4028; no deep dive | 2026-12-22 |
| IMS-357 | ~~CIX~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Watch, buy $17.90 vs $36.86, ~0%/yr | 2026-12-22 |
| IMS-358 | ~~GSM~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: ferroalloy/silicon metal maker; losses 2020 (-$246M), 2021 (-$111M), 2025 (-$171M); no deep dive | 2026-12-22 |
| IMS-359 | ~~HNRG~~ | utilities | neutral | Duet | done | Done 2026-12-22: Too hard: coal miner + power; losses 2020 (-$6.2M), 2021 (-$3.8M), 2024 (-$226M); TTM EPS -0.6246; no deep dive | 2026-12-22 |
| IMS-360 | ~~CMDB~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: dry-bulk ship owner; losses 2023 (-$148M), 2024 (-$98M), 2025 (-$37M); no deep dive | 2026-12-22 |
| IMS-361 | ~~RLGT~~ | transportation | neutral | Duet | done | Done 2026-12-22: Watch, buy $3.78 vs $9.35, ~-1.5%/yr | 2026-12-22 |
| IMS-362 | ~~IPX~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: titanium metal developer; losses 2021 (-$13M), 2022 (-$22M), 2023 (-$17M), 2024 (-$22M), 2025 (-$35M), 2026 (-$67M); TTM EPS -1.9887; no deep dive | 2026-12-22 |
| IMS-363 | ~~LAC~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: lithium developer; losses 2020 (-$25M), 2021 (-$47M), 2022 (-$68M), 2023 (-$5.1M), 2024 (-$42M), 2025 (-$122M); no deep dive | 2026-12-22 |
| IMS-364 | ~~WTI~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2021 (-$42M), 2024 (-$87M), 2025 (-$150M); TTM EPS -0.3439; no deep dive | 2026-12-22 |
| IMS-365 | ~~ASPN~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$22M), 2021 (-$37M), 2022 (-$83M), 2023 (-$46M), 2025 (-$390M); TTM EPS -1.5744; no deep dive | 2026-12-22 |
| IMS-366 | ~~ISOU~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: uranium explorer; losses 2020 (CAD -$9.5M), 2021 (CAD -$16M), 2022 (CAD -$7.4M), 2023 (CAD -$19M), 2024 (CAD -$42M), 2025 (CAD -$1.1M); TTM EPS -0.0851; no deep dive | 2026-12-22 |
| IMS-367 | ~~OIS~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$468M), 2021 (-$64M), 2022 (-$9.5M), 2024 (-$11M), 2025 (-$109M); TTM EPS -1.8651; no deep dive | 2026-12-22 |
| IMS-368 | ~~SGU~~ | energy | neutral | Duet | done | Done 2026-12-22: Watch, buy $4.40 vs $12.84, ~5.9%/yr Filing check 12-22: buy $6.48 → $6.48. | 2026-12-22 |
| IMS-369 | ~~METC~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: met coal miner; losses 2020 (-$4.9M), 2025 (-$51M); TTM EPS -1.0256; no deep dive | 2026-12-22 |
| IMS-370 | ~~GEVO~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: renewable fuels; losses 2020 (-$40M), 2021 (-$59M), 2022 (-$98M), 2023 (-$66M), 2024 (-$79M), 2025 (-$34M); TTM EPS -0.7704; no deep dive | 2026-12-22 |
| IMS-371 | ~~SRTA~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$20M), 2021 (-$40M), 2022 (-$27M), 2023 (-$56M), 2024 (-$27M); TTM EPS -0.2887; no deep dive | 2026-12-22 |
| IMS-372 | ~~ELVR~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: lithium miner; losses 2023 (-$8.0M), 2024 (-$73M), 2025 (-$190M); no deep dive | 2026-12-22 |
| IMS-373 | ~~NGS~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard (revisited 2026-12-22): fleet growth funded by $341M debt vs ~$35M owner earnings gives a negative buy price | 2026-12-22 |
| IMS-374 | ~~KELYA~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$72M), 2022 (-$62M), 2024 (-$0.6M), 2025 (-$254M); TTM EPS -3.5919; no deep dive | 2026-12-22 |
| IMS-375 | ~~UAMY~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: antimony miner; losses 2020 (-$3.3M), 2021 (-$0.1M), 2023 (-$6.3M), 2024 (-$1.7M), 2025 (-$4.3M); TTM EPS -0.1449; no deep dive | 2026-12-22 |
| IMS-376 | ~~FSTR~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Too hard: thin, unsteady profit (2020-25 $8M, 4, -46, 3, 44, 8 on ~$520M sales); no deep dive | 2026-12-22 |
| IMS-377 | ~~EVGO~~ | utilities | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$48M), 2021 (-$5.9M), 2022 (-$28M), 2023 (-$42M), 2024 (-$44M), 2025 (-$42M); TTM EPS -0.4437; no deep dive | 2026-12-22 |
| IMS-378 | ~~BXC~~ | building_construction | neutral | Duet | done | Done 2026-12-22: Too hard: profit set by wood prices ($296M in 2021-22, $0.2M in 2025), TTM loss; no deep dive | 2026-12-22 |
| IMS-379 | ~~EMAT~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: metals shell; losses 2021 (-$0.1M), 2022 (-$2.4M), 2023 (-$0.1M), 2024 (-$0.9M), 2025 (-$1.8M); TTM EPS -0.9057; no deep dive | 2026-12-22 |
| IMS-380 | ~~TBI~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$142M), 2023 (-$14M), 2024 (-$126M), 2025 (-$48M); TTM EPS -1.5373; no deep dive | 2026-12-22 |
| IMS-381 | ~~PCT~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$1.1M), 2021 (-$78M), 2022 (-$85M), 2023 (-$102M), 2024 (-$289M), 2025 (-$183M); TTM EPS -1.0273; no deep dive | 2026-12-22 |
| IMS-382 | ~~AUXX~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: gold explorer; losses 2020 (CAD -$0.0M), 2021 (CAD -$0.2M), 2022 (CAD -$14M), 2023 (CAD -$7.0M), 2024 (CAD -$10M), 2025 (CAD -$26M); TTM EPS -0.5713; no deep dive | 2026-12-22 |
| IMS-383 | ~~PNRG~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: oil & gas E&P; no deep dive | 2026-12-22 |
| IMS-384 | ~~FIP~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$55M), 2021 (-$80M), 2022 (-$154M), 2023 (-$121M), 2024 (-$224M), 2025 (-$107M); TTM EPS -5.0831; no deep dive | 2026-12-22 |
| IMS-385 | ~~PUSA~~ | aerospace_defense | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2024 (-$0.2M), 2025 (-$3.7M); TTM EPS -0.1102; no deep dive | 2026-12-22 |
| IMS-386 | ~~NL~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2023 (-$2.3M), 2025 (-$38M); TTM EPS -0.1013; no deep dive | 2026-12-22 |
| IMS-387 | ~~RCAT~~ | aerospace_defense | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$1.6M), 2021 (-$13M), 2022 (-$12M), 2023 (-$28M), 2024 (-$24M), 2025 (-$72M); TTM EPS -0.9066; no deep dive | 2026-12-22 |
| IMS-388 | ~~NNBR~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$101M), 2021 (-$13M), 2022 (-$26M), 2023 (-$50M), 2024 (-$38M), 2025 (-$34M); TTM EPS -0.8631; no deep dive | 2026-12-22 |
| IMS-389 | ~~CHPT~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2021 (-$197M), 2022 (-$132M), 2023 (-$345M), 2024 (-$458M), 2025 (-$277M), 2026 (-$220M); TTM EPS -5.8521; no deep dive | 2026-12-22 |
| IMS-390 | ~~ASIX~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: nylon/ammonium sulfate chemicals; TTM EPS -0.8411; no deep dive | 2026-12-22 |
| IMS-391 | ~~NB~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: niobium/rare-earth developer; losses 2021 (-$4.8M), 2022 (-$11M), 2023 (-$40M), 2024 (-$11M), 2025 (-$17M), 2026 (-$49M); TTM EPS -0.0341; no deep dive | 2026-12-22 |
| IMS-392 | ~~GFUZ~~ | utilities | neutral | Duet | done | Done 2026-12-22: Too hard: only 1 annual year(s); TTM EPS -13.7154; no deep dive | 2026-12-22 |
| IMS-393 | ~~ELRY~~ | aerospace_defense | neutral | Duet | done | Done 2026-12-22: Too hard: only 1 annual year(s); no deep dive | 2026-12-22 |
| IMS-394 | ~~HTZ~~ | transportation | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020 (-$1.7B), 2024 (-$2.9B), 2025 (-$747M); TTM EPS -1.283; no deep dive | 2026-12-22 |
| IMS-395 | ~~HYLN~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2021 (-$96M), 2022 (-$153M), 2023 (-$124M), 2024 (-$52M), 2025 (-$57M); TTM EPS -0.2808; no deep dive | 2026-12-22 |
| IMS-396 | ~~RYAM~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2022 (-$15M), 2023 (-$102M), 2024 (-$39M), 2025 (-$421M); TTM EPS -5.4127; no deep dive | 2026-12-22 |
| IMS-397 | ~~VGZ~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: gold explorer; losses 2021 (-$15M), 2022 (-$4.9M), 2023 (-$6.6M), 2025 (-$7.5M); TTM EPS -0.1017; no deep dive | 2026-12-22 |
| IMS-398 | ~~LZM~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: PGM/nickel developer; losses 2021 (-$18M), 2022 (-$24M), 2023 (-$364M), 2024 (-$46M), 2025 (-$14M); TTM EPS -0.0796; no deep dive | 2026-12-22 |
| IMS-399 | ~~HY~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2021 (-$173M), 2022 (-$74M), 2025 (-$60M); TTM EPS -7.2684; no deep dive | 2026-12-22 |
| IMS-400 | ~~ARTNA~~ | utilities | neutral | Duet | done | Done 2026-12-22: Watch, buy $15.71 vs $31.41, ~8.6%/yr Filing check 12-22: buy $15.71 → $15.71. | 2026-12-22 |
| IMS-401 | ~~FTW~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: oil & gas producer; only 3 annual year(s); TTM EPS -3.9695; no deep dive | 2026-12-22 |
| IMS-402 | ~~TWIN~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Watch, buy $7.09 vs $22.56, ~-3.7%/yr (revisited; was too hard) | 2026-12-22 |
| IMS-403 | ~~CTGO~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: silver/gold miner; losses 2020 (-$9.2M), 2022 (-$24M), 2023 (-$40M), 2024 (-$38M), 2025 (-$36M); TTM EPS -2.9452; no deep dive | 2026-12-22 |
| IMS-404 | ~~GENC~~ | industrial_machinery | neutral | Duet | done | Done 2026-12-22: Watch, buy $14.37 vs $19.90, ~8.1%/yr Filing check 12-22: buy $14.37 → $14.37. | 2026-12-22 |

Added 2026-12-22 night (IMS-405 onward): gap check of Webull's industrial, materials, energy and utility sectors for US-listed names worth $1-8B with no verdict in the repo (82 found; RAL left for the large lane at $8.75B). Most are 2025-26 listings, loss-makers or commodity producers.

| Priority | Ticker | Industry | Wind | Owner | Status | Why it is in the queue | Added |
|---|---|---|---|---|---|---|---|
| IMS-405 | ~~ELPC~~ | utilities | neutral | Duet | done | Done 2026-12-22: Too hard: Webull figures end at Q3 2025 and are in reais; can not set a reliable value; no deep dive | 2026-12-22 |
| IMS-406 | ~~MBGL~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: only 3 years of figures; no deep dive | 2026-12-22 |
| IMS-407 | ~~FPS~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: only 3 years, loss 2024; no deep dive | 2026-12-22 |
| IMS-408 | ~~CMBT~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: ship owner (tankers, bulkers); no deep dive | 2026-12-22 |
| IMS-409 | ~~MWH~~ | building_construction | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2022-23, short record; no deep dive | 2026-12-22 |
| IMS-410 | ~~DPC~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: losses, short record; no deep dive | 2026-12-22 |
| IMS-411 | ~~OGC~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: gold miner; no deep dive | 2026-12-22 |
| IMS-412 | ~~ALH~~ | business_services | neutral | Duet | done | Done 2026-12-22: Watch, buy $7.09 vs $27.10, ~0%/yr | 2026-12-22 |
| IMS-413 | ~~MDA~~ | aerospace_defense | neutral | Duet | done | Done 2026-12-22: Watch, buy $6.70 vs $33.59, ~-11%/yr | 2026-12-22 |
| IMS-414 | ~~PRM~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2021, 2024, 2025; no deep dive | 2026-12-22 |
| IMS-415 | ~~FRVO~~ | utilities | neutral | Duet | done | Done 2026-12-22: Too hard: losses, short record; no deep dive | 2026-12-22 |
| IMS-416 | ~~GPGI~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020, 2024, 2025; no deep dive | 2026-12-22 |
| IMS-417 | ~~CAR~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020, 2024, 2025; car rental; no deep dive | 2026-12-22 |
| IMS-418 | ~~CE~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2024-25 ($1.5B, $1.2B), heavy debt; no deep dive | 2026-12-22 |
| IMS-419 | ~~MEOH~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: methanol, a commodity chemical; loss 2020; no deep dive | 2026-12-22 |
| IMS-420 | ~~ECG~~ | building_construction | neutral | Duet | done | Done 2026-12-22: Watch, buy $55.66 vs $92.64, ~7.4%/yr | 2026-12-22 |
| IMS-421 | ~~EQPT~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: thin profit, short record as a public company; no deep dive | 2026-12-22 |
| IMS-422 | ~~LGN~~ | building_construction | neutral | Duet | done | Done 2026-12-22: Too hard: losses every year 2022-25; no deep dive | 2026-12-22 |
| IMS-423 | ~~TXR~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: gold miner; no deep dive | 2026-12-22 |
| IMS-424 | ~~WBI~~ | utilities | neutral | Duet | done | Done 2026-12-22: Too hard: only 3 years of figures; no deep dive | 2026-12-22 |
| IMS-425 | ~~XE~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: losses, short record; no deep dive | 2026-12-22 |
| IMS-426 | ~~OKLO~~ | utilities | neutral | Duet | done | Done 2026-12-22: Too hard: losses every year; no deep dive | 2026-12-22 |
| IMS-427 | ~~AGLT~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: no usable record; no deep dive | 2026-12-22 |
| IMS-428 | ~~JOBY~~ | aerospace_defense | neutral | Duet | done | Done 2026-12-22: Too hard: losses every year; no deep dive | 2026-12-22 |
| IMS-429 | ~~BETA~~ | aerospace_defense | neutral | Duet | done | Done 2026-12-22: Too hard: losses every year; no deep dive | 2026-12-22 |
| IMS-430 | ~~FLY~~ | aerospace_defense | neutral | Duet | done | Done 2026-12-22: Too hard: losses every year; no deep dive | 2026-12-22 |
| IMS-431 | ~~ASH~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: loss 2025 (-$845M), TTM EPS ~0; no deep dive | 2026-12-22 |
| IMS-432 | ~~AYA~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: silver miner; no deep dive | 2026-12-22 |
| IMS-433 | ~~ACCV~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: only 2 years of figures; no deep dive | 2026-12-22 |
| IMS-434 | ~~EROK~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: losses, short record; no deep dive | 2026-12-22 |
| IMS-435 | ~~EFXT~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2022-23; no deep dive | 2026-12-22 |
| IMS-436 | ~~CSQR~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2023, 2025; no deep dive | 2026-12-22 |
| IMS-437 | ~~ACHR~~ | aerospace_defense | neutral | Duet | done | Done 2026-12-22: Too hard: losses every year; no deep dive | 2026-12-22 |
| IMS-438 | ~~AMBP~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2021, 2023, 2024; no deep dive | 2026-12-22 |
| IMS-439 | ~~AVEX~~ | aerospace_defense | neutral | Duet | done | Done 2026-12-22: Too hard: only 2 years, loss 2025; no deep dive | 2026-12-22 |
| IMS-440 | ~~AERO~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: airline; losses 2021-22; no deep dive | 2026-12-22 |
| IMS-441 | ~~USAR~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: losses every year; no deep dive | 2026-12-22 |
| IMS-442 | ~~LUNR~~ | aerospace_defense | neutral | Duet | done | Done 2026-12-22: Too hard: losses in 5 of 6 years; no deep dive | 2026-12-22 |
| IMS-443 | ~~ALM~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: tungsten miner; losses every year; no deep dive | 2026-12-22 |
| IMS-444 | ~~MFP~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: only 3 years of figures; no deep dive | 2026-12-22 |
| IMS-445 | ~~DCO~~ | aerospace_defense | neutral | Duet | done | Done 2026-12-22: Watch, buy $42.27 vs $153.85, ~-5%/yr | 2026-12-22 |
| IMS-446 | ~~SMDS~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: figures stop in 2024 (bought by International Paper); unclear listing; no deep dive | 2026-12-22 |
| IMS-447 | ~~TIC~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2023-25; no deep dive | 2026-12-22 |
| IMS-448 | ~~WTTR~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2020-21; oilfield water services; no deep dive | 2026-12-22 |
| IMS-449 | ~~PPTA~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: gold developer; losses every year; no deep dive | 2026-12-22 |
| IMS-450 | ~~LYNX~~ | aerospace_defense | neutral | Duet | done | Done 2026-12-22: Too hard: losses, short record; no deep dive | 2026-12-22 |
| IMS-451 | ~~RUN~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: losses in 4 of 6 years; no deep dive | 2026-12-22 |
| IMS-452 | ~~GFR~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: oil sands producer; loss 2023; no deep dive | 2026-12-22 |
| IMS-453 | ~~TTAM~~ | building_construction | neutral | Duet | done | Done 2026-12-22: Watch, buy $4.75 vs $9.83, ~6.7%/yr | 2026-12-22 |
| IMS-454 | ~~SSMR~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: losses, short record; no deep dive | 2026-12-22 |
| IMS-455 | ~~WS~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: steel processor; profit follows steel prices, TTM loss; no deep dive | 2026-12-22 |
| IMS-456 | ~~SIND~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: losses, short record; no deep dive | 2026-12-22 |
| IMS-457 | ~~EROC~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: no usable record; no deep dive | 2026-12-22 |
| IMS-458 | ~~OLN~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: chlor-alkali commodity chemicals; losses 2020, 2025; no deep dive | 2026-12-22 |
| IMS-459 | ~~NSP~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: profit fell from $179M (2022) to about zero as benefit costs rose; cash mixes client money; no deep dive | 2026-12-22 |
| IMS-460 | ~~RDW~~ | aerospace_defense | neutral | Duet | done | Done 2026-12-22: Too hard: losses every year; no deep dive | 2026-12-22 |
| IMS-461 | ~~PLUG~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: losses every year; no deep dive | 2026-12-22 |
| IMS-462 | ~~BORR~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: offshore driller; losses 2020-22; no deep dive | 2026-12-22 |
| IMS-463 | ~~AADX~~ | aerospace_defense | neutral | Duet | done | Done 2026-12-22: Too hard: losses, short record; no deep dive | 2026-12-22 |
| IMS-464 | ~~HYMC~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: gold miner; losses every year; no deep dive | 2026-12-22 |
| IMS-465 | ~~RYZ~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: metals service center; losses 2020, 2024, 2025; no deep dive | 2026-12-22 |
| IMS-466 | ~~TEN~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: tanker owner; no deep dive | 2026-12-22 |
| IMS-467 | ~~HUN~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2024-25; commodity chemicals; no deep dive | 2026-12-22 |
| IMS-468 | ~~VOYG~~ | aerospace_defense | neutral | Duet | done | Done 2026-12-22: Too hard: losses every year; no deep dive | 2026-12-22 |
| IMS-469 | ~~RHLD~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: losses, short record; no deep dive | 2026-12-22 |
| IMS-470 | ~~PBT~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: oil and gas royalty trust; no deep dive | 2026-12-22 |
| IMS-471 | ~~FOIL~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: only 1 year of figures; no deep dive | 2026-12-22 |
| IMS-472 | ~~SEDG~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: losses 2024-25 ($1.8B, $0.4B); no deep dive | 2026-12-22 |
| IMS-473 | ~~FRMI~~ | utilities | neutral | Duet | done | Done 2026-12-22: Too hard: losses, short record; no deep dive | 2026-12-22 |
| IMS-474 | ~~HOS~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: offshore vessels; losses 2021-23; no deep dive | 2026-12-22 |
| IMS-475 | ~~TK~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: tanker owner (through Teekay Tankers); no deep dive | 2026-12-22 |
| IMS-476 | ~~AMPX~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: losses every year; no deep dive | 2026-12-22 |
| IMS-477 | ~~STDN~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: losses, short record; no deep dive | 2026-12-22 |
| IMS-478 | ~~PDS~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: land driller; losses 2020-22; no deep dive | 2026-12-22 |
| IMS-479 | ~~ELE~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: metals royalty; losses 2020-24; no deep dive | 2026-12-22 |
| IMS-480 | ~~FEIM~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: losses FY2022, FY2023, FY2026; no deep dive | 2026-12-22 |
| IMS-481 | ~~GOLD~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: bullion dealer, EPS $0.71-8.90 with metal demand, $1.1B short-term debt; no deep dive | 2026-12-22 |
| IMS-482 | ~~MBC~~ | building_construction | neutral | Duet | done | Done 2026-12-22: Watch, buy $1.35 vs $5.43, ~9.1%/yr (high risk) | 2026-12-22 |
| IMS-483 | ~~GNK~~ | business_services | neutral | Duet | done | Done 2026-12-22: Too hard: dry-bulk ship owner; no deep dive | 2026-12-22 |
| IMS-484 | ~~IMC~~ | materials | neutral | Duet | done | Done 2026-12-22: Too hard: rare-earth developer; losses; no deep dive | 2026-12-22 |
| IMS-485 | ~~KOS~~ | energy | neutral | Duet | done | Done 2026-12-22: Too hard: oil producer; losses 2020, 2021, 2025; no deep dive | 2026-12-22 |

## Duet lane (fifth group): US-listed financials and REITs over ~$5B with no write-up yet (added 2026-12-22)

Murphy said "Continue all studies" (2026-12-22, 22:01 UTC). Names worth $5B+ (Webull, Dec 22) that no queue row, folder or too-hard row covers. Biggest first.

| Priority | Ticker | Industry | Wind | Owner | Status | Why it is in the queue | Added |
|---|---|---|---|---|---|---|---|
| 86-1 | ~~CTRE~~ | real_estate | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $21.82 vs $39.25 (~8%/yr). Risk: Medicaid cuts on nursing-home tenants, growth paid with new shares | 2026-12-22 |
| 86-2 | ~~MAC~~ | real_estate | neutral | Duet | done | Deep dive done Duet 2026-12-22: Rejected (losses FY2022-25, $5.2B debt, malls a headwind; no price returns 20%/yr) | 2026-12-22 |
| 86-3 | ~~OUT~~ | real_estate | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $8.16 vs $33.99 (~1%/yr). Risk: flat sales, $2.5B debt, ad recessions | 2026-12-22 |
| 86-4 | ~~ACT~~ | insurance | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $27.98 vs $41.77 (~10%/yr). Risk: housing slump claims, Genworth control | 2026-12-22 |
| 86-5 | ~~MAIN~~ | asset_managers_brokers | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $30.46 vs $58.81 (~3%/yr). Risk: small-borrower defaults, premium to NAV | 2026-12-22 |
| 86-6 | ~~BXSL~~ | asset_managers_brokers | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $15.95 vs $22.34 (~11%/yr). Risk: lower rates, private-equity borrower defaults | 2026-12-22 |
| 86-7 | ~~OBDC~~ | asset_managers_brokers | neutral | Duet | done | Deep dive done Duet 2026-12-22: Watch, buy $7.67 vs $10.60 (~14%/yr). Risk: falling earnings, manager confidence | 2026-12-22 |
| 86-8 | ~~MET~~ | insurance | neutral | Duet | done | Second look at a Too hard name, 2026-12-22: moved to Watch, buy $50.04 vs $90.37 (~5%/yr) on adjusted book $59.41. Risk: opaque reserves, private-credit holdings | 2026-12-22 |
| 86-9 | ~~PRU~~ | insurance | neutral | Duet | done | Second look at a Too hard name, 2026-12-22: kept Too hard (Japan sales halt and improvement orders over employee fraud, Oct 2026 to Jan 2027) | 2026-12-22 |
| 86-10 | ~~TFC~~ | banks | neutral | Duet | done | Second look at a Too hard name, 2026-12-22: moved to Watch, buy $30.12 vs $42.19 (~11%/yr) on tangible book $33.09 | 2026-12-22 |
| 86-11 | ~~KEY~~ | banks | neutral | Duet | done | Second look at a Too hard name, 2026-12-22: moved to Watch, buy $12.53 vs $17.90 (~11%/yr) on tangible book $12.35 | 2026-12-22 |
| 86-12 | ~~ZION~~ | banks | neutral | Duet | done | Second look at a Too hard name, 2026-12-22: moved to Watch, buy $41.96 vs $55.61 (~12.6%/yr) on tangible book $43.50 | 2026-12-22 |
| 86-13 | ~~AIG~~ | insurance | neutral | Duet | done | Second look at a Too hard name, 2026-12-22: moved to Watch, buy $56.94 vs $75.87 (~12%/yr) on adjusted tangible book $73.37 | 2026-12-22 |
| 86-14 | ~~APO~~ | asset_managers_brokers | neutral | Duet | done | Second look at a Too hard name, 2026-12-22: kept Too hard (Athene marks drive GAAP losses; Q3 2026 GAAP -$1.78 vs adjusted +$2.07 a share) | 2026-12-22 |
| 86-15 | ~~UNM~~ | insurance | neutral | Duet | done | Second look at a Too hard name, 2026-12-22: moved to Watch, buy $45.12 vs $75.58 (~7.6%/yr) | 2026-12-22 |
| 86-16 | ~~ARE~~ | real_estate | neutral | Duet | done | Second look at a Too hard name, 2026-12-22: kept Too hard (reference value ~$24 vs $38.85; heavy debt, lab-office glut) | 2026-12-22 |
| 86-17 | ~~BXP~~ | real_estate | neutral | Duet | done | Second look at a Too hard name, 2026-12-22: kept Too hard (reference value ~$42 vs $62.72; heavy debt, office demand) | 2026-12-22 |
| 86-18 | ~~CRBG~~ | insurance | neutral | Duet | done | Second look at a Too hard name, 2026-12-22: kept Too hard (pending merger with Equitable; GAAP swings with reinsurance derivative marks) | 2026-12-22 |

## Duet lane (sixth group): financials and REITs ~$2.5-3.2B with no write-up yet (added 2026-12-23)

Murphy said "Continue all studies" (2026-12-23, 00:23 UTC). Largest names left in financials and real estate that no queue row, folder or too-hard row covers (Webull, Dec 22). Other lanes: skip these rows.

| Priority | Ticker | Industry | Wind | Owner | Status | Why it is in the queue | Added |
|---|---|---|---|---|---|---|---|
| 87-1 | ~~NHI~~ | real_estate | neutral | Duet | done | Deep dive done Duet 2026-12-23: Watch, buy $32.26 vs $64.15 (~7%/yr). Risk: SHOP operating risk, redeploying $560M | 2026-12-23 |
| 87-2 | ~~HTGC~~ | asset_managers_brokers | neutral | Duet | done | Deep dive done Duet 2026-12-23: Watch, buy $10.71 vs $15.95 (~9%/yr). Risk: venture-borrower failures, premium to NAV | 2026-12-23 |
| 87-3 | ~~GBDC~~ | asset_managers_brokers | neutral | Duet | done | Deep dive done Duet 2026-12-23: Watch, buy $7.55 vs $11.65 (~10%/yr). Risk: FY2026 earnings drop, credit marks | 2026-12-23 |
| 87-4 | ~~FSK~~ | asset_managers_brokers | neutral | Duet | done | Done Duet 2026-12-23: Too hard (NAV per share down 31% since FY2021, losses TTM) |
| 87-5 | ~~LTC~~ | real_estate | neutral | Duet | done | Deep dive done Duet 2026-12-23: Watch, buy $17.10 vs $44.37 (~5%/yr). Risk: SHOP shift, flat per-share growth | 2026-12-23 |
| 87-6 | ~~PSEC~~ | asset_managers_brokers | neutral | Duet | done | Done Duet 2026-12-23: Too hard (NAV per share down 28% since FY2024, losses in two of five years, opaque values) | 2026-12-23 |

## Duet lane: mid/small tech and comm, Dec 23 additions

Coordinator note 2026-12-23 00:28 UTC (Murphy: "Continue all studies"): US-listed tech and comm names under ~$10B not in the queue yet. Profitable on Webull TTM now, so they get a write-up.

| Priority | Ticker | Industry | Wind | Owner | Status | Why it is in the queue | Added |
|---|---|---|---|---|---|---|---|
| M494 | ~~FLYW~~ | payments | see industry | Duet | done | Watch, buy $8.65 vs $21.97 (~-2%/yr) | 2026-12-23 |
| M495 | ~~MQ~~ | payments | see industry | Duet | done | Too hard: profits too thin; TTM earnings from a one-off tax benefit | 2026-12-23 |
| M496 | ~~LSAK~~ | payments | see industry | Duet | done | Too hard: profits too thin, debt | 2026-12-23 |

## Gap queue: every US-listed company with no verdict yet (added 2026-12-23, Duet)

2,512 companies (owner Duet, status open) are listed in [gap_queue.md](gap_queue.md), biggest first, with market cap, industry,
revenue, trading volume and a quick risk screen; the full data is in `data/gap_queue.csv`. Lanes claim rows there, not here.

## Full deep dives on names at their buy price (Murphy, 2026-12-23; US_Market)

Murphy (2026-12-23): every company already at its buy price gets a really deep dive. Owner US_Market; Duet: skip these.

| Priority | Ticker | Industry | Wind | Owner | Status | Why it is in the queue | Added |
|---|---|---|---|---|---|---|---|
| DD-WDH | ~~WDH~~ | insurance | neutral | US_Market | done | Done 2026-12-24: Too hard, reference price $0.77 (was Watch $1.04; price $1.00). Growth bought with marketing, profit not arriving as cash, unexplained service fees under regulatory pressure | 2026-12-23 |
| DD-YB | ~~YB~~ | insurance | neutral | US_Market | done | Done 2026-12-24: Too hard (fee rules from Jan 2027 threaten 67% of revenue); reference price $16.64 vs $12.01. Research in industries/insurance/YB | 2026-12-23 |
| DD-KSPI | ~~KSPI~~ | banks | neutral | Duet | done | Done 2026-12-24: Watch, wait, buy $74.35 (was $88.79; price $89.67). Profit flat since 2025, bank capital close to its minimum, US lawsuit still open | 2026-12-24 |
| DD-BBD | ~~BBD~~ | banks | neutral | Duet | done | Done 2026-12-24: Watch, wait, buy $1.57 (was $2.37; price $2.50). Falling real wiped out ten years of growth, late loans rising with thinner reserves, bank tax up from April 2027 | 2026-12-24 |
| DD-PKBK | ~~PKBK~~ | banks | neutral | Duet | done | Done 2026-12-24: Too hard while the 2020 anti-money-laundering orders are open (was Watch $25.90); reference price $24.19 vs $28.16. Look again when both orders end | 2026-12-24 |
| DD-GRVY | ~~GRVY~~ | it_services | neutral | Duet | done | Done 2026-12-24: Watch, wait, buy $43.36 (was $68.99; price $73.25). Cash is ~$66 of the price but GungHo (59.3%) decides if it is paid out; one dividend ever; game profits short-lived | 2026-12-24 |
| DD-INVA | ~~INVA~~ | pharma_biotech | headwind | Duet | done | Done 2026-12-24: Watch, wait, buy $9.76 (was $17.37; price $18.69). All operating profit is GSK royalties that end ~2031; Medicare cuts Breo to $67 a month on Jan 1, 2027; hospital drugs not covering costs; stakes counted at about half | 2026-12-24 |
| DD-RM | ~~RM~~ | consumer_finance | headwind | Duet | done | Done 2026-12-24: Watch, wait, buy $24.98 (was $26.73; price $29.27, 17% above). Loans tripled in ten years, pre-tax profit +58%; 2026 profit helped by partnership fees booked up front; losses ~12%; cheap 2021 debt being replaced at ~6%. Review Q4 results, early February 2027 | 2026-12-24 |
| DD-OPRA | ~~OPRA~~ | software | neutral | Duet | done | Done 2026-12-24: Watch, wait, buy $10.72 (was $13.38; price $14.48). Gross profit flat since Q4 2025 (growth is resold ad space), Google ~50% of revenue after resale costs, OPay IPO pulled Oct 30 | 2026-12-24 |
| DD-NATR | ~~NATR~~ | food_household | neutral | Duet | done | Done 2026-12-24: Watch, wait, buy $6.45 (was $9.50; price $10.39). China sales −49% in Q3 after two key leaders died; forecast cut twice; only $13M of $89M cash in the US; tax near 40%; about 3% a year expected; close to Too hard | 2026-12-24 |
| DD-PDD | ~~PDD~~ | internet_platforms | tailwind | Duet | done | Done 2026-12-24: Too hard, reference $44.70 (was $82.39; price $90.13). Temu result not published, all profit from China, ~$43 of net cash never paid out, RMB 9.5B other loss unexplained | 2026-12-24 |
| DD-EDU | ~~EDU~~ | business_services | headwind | Duet | done | Done 2026-12-24: Watch, wait, buy $34.63 (was $40.99; price $44.81). Yuan growth ~16%, not 23%; most cash in China; heavier US tax (PFIC); high-school rules unsettled | 2026-12-24 |
| DD-RDDT | ~~RDDT~~ | internet_platforms | neutral | Duet | done | Done 2026-12-24: Watch, wait, buy $74.90 (was $106.01; price $115.27). US members flat at 23M for seven quarters, search visits falling fast since October, login wall in testing, both AI data deals near their end; needs 16% growth, worth ~$85 if growth halves | 2026-12-24 |
| DD-CTSH | ~~CTSH~~ | it_services | neutral | Duet | done | Done 2026-12-24: Watch, wait, buy $40.10 (was $56.79; price $60.64). ~$750M a year of deals now counted; own growth ~1% in 9M 2026; rupee explains most of the profit growth; visa-fraud probe and discrimination damages open | 2026-12-24 |
| DD-YMM | ~~YMM~~ | software | neutral | Duet | done | Done 2026-12-24: Watch, wait, buy $6.34 (was $8.41; price $9.10). Most of the 2026 profit jump is freight invoicing after tax and local grants; loans winding down; $5.08 of cash an ADS but one holder has 77% of votes; fee cut like Huolala's would mean $5.23; possible PFIC | 2026-12-24 |
| DD-TUYA | ~~TUYA~~ | software | neutral | Duet | done | Done 2026-12-24: Watch, wait, buy $0.98 (was $1.40; price $1.49). Cash $1.58 a share, mostly dollars in Hong Kong, but paid out at ~$70M a year and two founders decide; 2026 profit jump is stock pay running out; likely PFIC; FCC list growing | 2026-12-24 |
| DD-CUVL | ~~CUVL~~ | pharma_biotech | headwind | Duet | done | Done 2026-12-24: Too hard for now, reference $1.80 (A$2.75; was A$5.42 = $3.53; price $3.78). Two rival pills at the FDA in 2027, US sales −10%, cash 85% of market value but ~6% of ten years of profit reached owners | 2026-12-24 |
| DD-JILL | ~~JILL~~ | apparel_luxury | neutral | Duet | done | Done 2026-12-24: Too hard for now, reference $5.70 (was $10.62; price $11.62). ~$16M of 2026 profit is one-time tariff refunds; without them ~$21–32M vs $86M in FY2023; Q4 same-store sales guided −6 to −8%; customer count not published; near-bankruptcy in 2020 cost owners about a third of the company | 2026-12-24 |
| DD-YALA | ~~YALA~~ | internet_platforms | neutral | Duet | done | Done 2026-12-24: Watch, wait, buy $4.00 (was $5.42; price $5.98). $5.15 a share of cash and investments but no dividend, buybacks nearly stopped, CEO has 85.5% of votes; business flat since 2021 without interest; costly new games in a 60%-owned unit; PFIC | 2026-12-24 |
| DD-BOSC | ~~BOSC~~ | tech_hardware | neutral | Duet | done | Done 2026-12-24: Watch, wait, buy $2.80 (was $3.53; price $3.85). 98% of growth since 2021 is defense-heavy parts sales, now flat; shares tripled in ten years; deals mostly written off; full 23% tax counted; orders a record $35M | 2026-12-24 |
| DD-ZUMZ | ~~ZUMZ~~ | retail | headwind | Duet | done | Done 2026-12-24: Too hard, reference $4.93 (was $10.33; price $11.27). Profit guided to about zero this year, stores abroad lost money in 11 of 12 years, ~$398M of buybacks at ~$30 a share. Look again if Europe is closed or North America grows two quarters in a row | 2026-12-24 |
| DD-PAGS | ~~PAGS~~ | it_services | neutral | Duet | done | Done 2026-12-24: Watch, wait, buy $5.76 (was $7.24; price $7.95). Old price ignored the falling real; payments profit falling and share being lost; 32% of loans were late at the end of 2022 and it is lending again; 13% dividend yield drops to ~8% in 2027 | 2026-12-24 |
| DD-TCOM | ~~TCOM~~ | internet_platforms | tailwind | Duet | done | Done 2026-12-24: Watch, wait, buy $29.63 (was $38.89; price $43.20). Hotel deals behind the old profit banned in July 2026, RMB 2.2B taken off; over half of 2025 profit was one-time gains; ~$11 of truly spare cash a share, mostly in China; overseas profit not published; kept money earned ~10-14 cents per dollar | 2026-12-24 |
| DD-APAM | ~~APAM~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-24: Watch, wait, buy $22.98 (was $28.74; price $31.74). Clients took out $42B in ten years and $24B more in nine months of 2026, all growth came from markets; U.S. Value team closed; biggest client 12%, one team 35%; $4.03 dividend likely falls to ~$3.30–3.80 | 2026-12-24 |
| DD-TME | ~~TME~~ | media_entertainment | neutral | Duet | done | Done 2026-12-24: Watch, wait, buy $6.82 (was $9.38; price $10.60). Revenue without the Ximalaya purchase fell ~4% in Q3 (our estimate), member numbers no longer published, ByteDance's free app growing; interest was counted twice; $2.30 of spare cash an ADS; likely PFIC for 2026; close to Too hard | 2026-12-24 |
| DD-SFBS | ~~SFBS~~ | banks | neutral | Duet | done | Done 2026-12-24: Watch, wait, buy $25.07 (was $31.32; price $35.71). No regulatory order found; 65% of deposits uninsured; loans on the watch list doubled to $239M in nine months; margin and return on assets at a ten-year high, so normal EPS $2.82 not $3.13; founder still CEO, no successor named. Review late January 2027 (Q4 results) | 2026-12-24 |
| DD-HVT | ~~HVT~~ | retail | headwind | Duet | done | Done 2026-12-24: Watch, wait, buy $11.37 (was $19.49; price $21.68). $4.7M of 2026 profit is tariff refunds; normal profit $31M not $40M; $46M of the $120M cash is customers' deposits; ~38% fewer sales tickets than 2019; family elects 8 of 11 directors. Review late February 2027 (Q4 results) | 2026-12-24 |
| DD-AB | ~~AB~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-24: Watch, wait, buy $24.34 (was $28.31; price $31.29). 89% of asset growth since 2016 came from markets; clients took out $24B net in 2022-25; only 27% of stock assets beat their benchmark over 3 years; payout fell 31% in the 2021-23 dip; debt one level down now counted; parent Equitable merges Jan 1 | 2026-12-24 |
| DD-TROW | ~~TROW~~ | asset_managers_brokers | neutral | Duet | done | Done 2026-12-24: Watch, wait, buy $69.61 (was $84.74; price $95.12). Clients pulled ~$336B since 2021 and it is not slowing; fee per dollar down 3–4% a year; growth +1% → −2%, exit 12x → 9x; no debt, ~9% a year expected | 2026-12-24 |
| DD-BKE | ~~BKE~~ | retail | neutral | Duet | done | Done 2026-12-24: Watch, wait, buy $25.89 (was $34.88; price $39.66). $19.1M lawsuit payment hides that 2026 operating profit is down ~5%; fewer pieces sold since 2022; $27.8M of the cash is a staff pay plan; leases $434M; founder, 84, owns 31% with no plan published | 2026-12-24 |
| DD-GHC | ~~GHC~~ | conglomerates | neutral | Duet | done | Done 2026-12-24: Watch, wait, buy $636.45 (was $985.07; price $1,124.21). Purdue Global ends the Kaplan contract at the end of 2029 for a ~$680M ten-year note; half the pension surplus was counted twice; $1.76B of deals since 2016 left operating profit flat; today's price is close to a full break-up nobody plans | 2026-12-24 |
| DD-MNSO | ~~MNSO~~ | retail | neutral | Duet | done | Done 2026-12-24: Watch, wait, buy $6.74 (was $8.46; price $9.62). RMB 13.5B more put to work since 2023 for only 0.3–0.45B more operating profit; own stores abroad lose a little; 29% of shrinking Yonghui bought half on loans, counted at half; $550M can be called January 2028. Review late March 2027 (Q4 results) | 2026-12-24 |
| DD-UNTY | ~~UNTY~~ | banks | neutral | Duet | done | Done 2026-12-24: Watch, wait, buy $40.88 (was $46.77; price $53.40). No regulatory order open (money-laundering order of July 2020 ended November 2022); normal EPS $5.50, not $6.04; potential problem loans doubled to $23.2M; CEO, lending chief and credit chief all change. Review late January 2027 (Q4 results) | 2026-12-24 |
| DD-DSWL | ~~DSWL~~ | materials | neutral | Duet | done | Done 2026-12-24: Too hard, reference $2.10 (was $2.57; price $2.97). Same control weakness in three annual reports running; factories earned $0.35M in the last 12 months; $4.85 a share of cash and unnamed listed shares, mainland units never paid a dividend up, chair owns 62%, PFIC. Look again after the July 2027 annual report | 2026-12-24 |
| DD-BBW | ~~BBW~~ | retail | headwind | Duet | done | Done 2026-12-24: Too hard for now, reference $12.59 (was $17.15; price $19.63). Pre-tax profit averaged $5M in fiscal 2013–2019 and $66M in 2022–2025; this year guided to $38–46M without a $7.0M tariff refund, holiday quarter down 40–77%; sales forecast cut three times; leases $129M; $57M of buybacks in two years at ~$41. Look again mid-March 2027 (Q4 and the 2027 forecast) | 2026-12-24 |
| DD-NICE | ~~NICE~~ | software | neutral | Duet | done | Done 2026-12-24: Watch, wait, buy $56.97 (was $78.20; price $89.83). ~$200M a year of deals now counted; cloud growth, renewals and the cash goal all slipped in 2026; Genesys grows twice as fast; Actimize sale not signed. Review Feb 2027 | 2026-12-24 |
| DD-PLBC | ~~PLBC~~ | banks | neutral | Duet | done | Done 2026-12-24: Watch, wait, buy $35.65 (was $44.15; price $51.25). No regulatory order open (orders of 2011 ended February 2012 and April 2013); normal EPS $4.90, not $5.97; first-warning-list loans went $20.1M to $50.3M in nine months with no reason given; $12.0M of farm loans stopped paying; normal ROE ~13% on today's thicker equity. Review about 20 January 2027 (Q4 results) | 2026-12-24 |
| DD-NPB | ~~NPB~~ | banks | neutral | Duet | done | Done 2026-12-24: Too hard for now, reference $12.31 (was Watch $11.80; price $13.73). Program that buys other lenders' home loans went from $1.1B to $4.2B in under three years while its spread fell from 2.8% to 2.1%; ~64% wholesale money; the bank's total capital is 1.1 points above the line it needs for brokered deposits; share of the biggest client not published since the listing. No regulator order open. Look again when client sizes are published and total capital is 12%+; Q4 results late January 2027 | 2026-12-24 |
| DD-PFBC | ~~PFBC~~ | banks | neutral | Duet | done | Done 2026-12-25: Watch, wait, buy $67.16 (was $77.09; price $89.27). No regulatory order open (order of March 2010 ended May 2012); loans 30-89 days late went from $5M (2023) to $213M, stopped loans $39M to $160M in nine months; biggest borrower group 21% of equity; founder CEO is 85, no successor named; lost 62% of its equity in 2008-10. Claude Doc owed (daily limit), text in claude_doc_draft.md. Review late January 2027 (Q4 results) | 2026-12-25 |
| DD-OZK | OZK | banks | neutral | Duet | in progress | Full 10-year deep dive started 2026-12-25 (was Watch, buy $37.97 in FM-65) | 2026-12-25 |
| DD-STRA | ~~STRA~~ | business_services | headwind | Duet | done | Done 2026-12-25: Watch, wait (close to Too hard), buy $40.16 (was $43.69; price $50.85, ~13%/yr). Strayer lost 42% of its students since 2019 and got 87.98% of cash revenue from federal money in 2025 (limit 90%; 89.64% in 2024); Capella stopped growing, its counseling master's is in the field failing the new earnings test most (first loans lost 2028-29); ~15,000 loan-cancel requests; Torrens cost $658M, earned ~4%, $134M written off; two deals earned ~6c per $1. No debt, ~$140M cash a year. All ten 10-Ks opened. Review late February 2027 (Q4 results) | 2026-12-25 |
| DD-APT | ~~APT~~ | medical_devices | neutral | Duet | done | Done 2026-12-25: Watch, wait, buy $3.46 (was $5.57; price $6.49). Normal operating profit $4.6M, not the $7.3M pace of the last two quarters, which rests on prices raised for an India tariff since cut; goods bought from its Indian venture fell from $5.7M to $0.09M in Q3 with no reason given; one customer 24% of sales; cash counted at 80%; buyback plan ended Dec 15 | 2026-12-25 |
| DD-VISN | ~~VISN~~ | tech_hardware | neutral | Duet | done | Done 2026-12-25: Too hard, reference $3.24 (was Watch $3.94; price $4.59). RUCKUS is sold too, only Aurora (cable-TV gear) is left; Comcast is 60% of sales, profit guide cut twice, Charter's upgrade ends ~2027 and Comcast's 2029-30, CEO leaves Feb 1. ~$95M of dividends owed on staff shares were missed before | 2026-12-25 |

## Claude Docs owed, tech & comm large lane (updated 2026-12-25 00:30 UTC)
Watch names only (Murphy, Dec 24). Dec 24: 16 made; Dec 25: 11 made (BIDU, STM, WDAY, TSEM, Q, PTC, GFS, SNPS, SKM, ON, SPOT), then the shared limit of 100 a day was reached. 43 owed names are now Too hard and get no Doc. 40 Watch Docs still owed, closest to buy first; restart at NOK after 2026-12-26 00:00 UTC:
NOK, TYL, SNDK, MRVL, CDNS, FFIV, HPQ, GEN, KT, ZBRA, MCHP, LITE, COHR, TWLO, FTNT, FDXF, MTCH, DOCU, EBAY, DELL, HPE, MTSI, JBL, VRSN, ASX, CHT, SUNB, VSAT, SHOP, IOT, GLW, WDC, PANW, STX, OKTA, VOD, CIEN, ARM, AKAM, P

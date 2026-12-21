# Industries

One folder per industry. `_industry.md` holds the industry economics, key metrics, the tailwind / headwind call and the peer table.
Each company is a subfolder named by ticker (upper case; class shares use a dash, e.g. `BRK-B`).
Create a company: `python3 tools/new_company.py <TICKER> <industry> "<Name>"`.

Put a company where **most of its profit** comes from (not always its GICS label). Conglomerates go to their main
profit engine or to `conglomerates`. New industry: copy `templates/industry.md` into a new folder and add a row below.

**Order of work:** tailwind industries first, then neutral, then headwind (the person's rule).
Wind calls below are a first pass [Guess]; confirm each one when the industry is analysed.

| Industry (folder) | Name | Wind | Valuation | Why |
|---|---|---|---|---|
| `software` | Software (application and infrastructure) | tailwind | Operating | More work moves to cloud software and AI; recurring revenue. Risk: AI may cut seat-based pricing. |
| `semiconductors` | Semiconductors and equipment | tailwind | Operating | Confirmed 2026-12-18, at a cyclical peak: AI data centres and more chips in everything; memory +345% in 2026. Steadiest economics in foundry (TSMC) and equipment (ASML, KLA, Lam, Applied). Risks: China export rules (MATCH Act), Taiwan, AI spending slowdown. |
| `internet_platforms` | Internet platforms and interactive media | tailwind | Operating | Ad and commerce spend keeps moving online; network effects. Risk: antitrust and AI search. |
| `payments` | Payments and card networks | tailwind | Operating | Confirmed 2026-12-17: cash keeps shifting to cards and digital, but the profit lands mostly at the networks (V, MA); processors are neutral at best. Risk: government instant-payment rails, fee rules, DOJ debit case. |
| `financial_data_exchanges` | Exchanges, ratings and financial data | tailwind | Operating | Confirmed 2026-12-17: record exchange volumes, bond refinancing and private credit, passive investing. Neutral for credit bureaus and scores (FHFA pricing change); AI is a headwind for data terminals (FactSet, Capital IQ). |
| `tech_hardware` | Technology hardware and components | neutral | Operating | Devices, networking gear and components; ecosystems and design wins give some moats, but product cycles and tariffs bite. |
| `it_services` | IT services and consulting | neutral | Operating | Steady demand for IT work, but AI may shrink billable hours. |
| `banks` | Banks | neutral | Financial | Grows with the economy; credit cycles and rate swings make earnings uneven. |
| `consumer_finance` | Consumer finance (cards, car, personal and student loans, pawn) | headwind | Financial | High returns in good times; credit cycles and a proposed 10% card rate cap (Nov 2026) weigh. |
| `insurance` | Insurance (P&C, life, reinsurance, brokers) | neutral | Financial | Float businesses: good only with underwriting discipline. Brokers are asset-light and steadier. |
| `asset_managers_brokers` | Asset managers and brokers | neutral | Financial | Assets grow with markets; fee pressure from the shift to passive funds. |
| `medical_devices` | Medical devices and equipment | tailwind | Operating | Confirmed 2026-12-18, slower: ageing population and more procedures; regulatory moats; 2026 headwinds from GLP-1 drugs, ACA subsidies, Medicare bidding, China, tariffs. |
| `pharma_biotech` | Pharma and biotech | neutral | Operating | Ageing and new drug classes help; patent cliffs and US drug price rules hurt. Often too hard. |
| `healthcare_services` | Managed care, providers and distributors | neutral | Operating | Ageing raises demand, but Medicare and Medicaid policy can change margins fast. |
| `life_science_tools` | Life science tools and diagnostics | neutral | Operating | Long-term growth in biologics; funding cycles in biotech and academia swing demand. |
| `beverages` | Beverages | neutral | Operating | Strong brands and pricing power; volumes flat in rich markets, growing in emerging ones. |
| `food_household` | Packaged food, household and personal products | headwind | Operating | Private label, GLP-1 drugs and shifts in shopping cut volumes for many brands. |
| `retail` | Retail (discount, warehouse, home improvement, e-commerce) | neutral | Operating | Scale winners keep gaining share; many others shrink. Pick by company, not by industry. |
| `restaurants_leisure` | Restaurants, travel and leisure | neutral | Operating | Spend shifts to experiences; franchise models are capital light but consumer cycles bite. |
| `apparel_luxury` | Apparel, footwear and luxury | neutral | Operating | Luxury brands keep pricing power; mass apparel fights fashion risk and tariffs. |
| `autos` | Autos and parts | headwind | Operating | Costly shift to electric cars, tariffs, unions and Chinese competition. Dealers and parts retailers differ. |
| `aerospace_defense` | Aerospace and defense | tailwind | Operating | Rising defense budgets and air travel growth; long-lived aftermarket revenue. |
| `industrial_machinery` | Machinery (grid gear is in `electrical_equipment`) | tailwind | Operating | Reshoring, automation and infrastructure spending. Cyclical. |
| `electrical_equipment` | Electrical equipment and grid gear | tailwind | Operating | Confirmed 2026-12-18 for grid, power distribution and data-centre power (record backlogs, $1.3T utility capex, transformer shortage); cyclical and near peak margins. Solar, hydrogen, storage inside the folder: headwind (policy). |
| `transportation` | Railroads, trucking, airlines and logistics | neutral | Operating | Confirmed 2026-12-18: freight grows with the economy. Railroads are near-monopolies (margins 32–40%) but need heavy capex, so retained earnings return only 5–15c per $1; LTL networks next; truckload and airlines brutal and cyclical. |
| `building_construction` | Building products, construction and engineering | tailwind | Operating | Infrastructure spending, reshoring and housing shortage. Cyclical with housing and rates. |
| `business_services` | Business services, waste and staffing | neutral | Operating | Waste and route-based services are steady local monopolies; staffing faces AI and cycles. |
| `materials` | Chemicals, packaging, metals and mining | headwind | Operating | Commodity cycles and Chinese capacity; only low-cost producers earn their keep. |
| `energy` | Oil, gas and pipelines | neutral | Operating | Cash rich now; long-term demand peak risk for oil. Pipelines are toll roads with contracts. |
| `utilities` | Utilities (electric, gas, water) | tailwind | Operating | Confirmed 2026-12-18 for demand: data centres lift power use (EIA +3.1% in 2027), record $1.4T capex plans, PJM capacity at the price cap. But regulators cap returns near 9.8% on equity, so shareholders' gain is limited; affordability backlash and wildfires are the risks. |
| `telecom_cable` | Telecom and cable | headwind | Operating | Saturated mobile market, cord-cutting, fixed wireless taking broadband share; heavy capex and debt. |
| `media_entertainment` | Traditional media and entertainment | headwind | Operating | TV and print audiences shrink; streaming economics still unproven for most. |
| `real_estate` | Real estate and REITs | neutral | Operating | Data center, industrial and cell tower REITs have tailwinds; office faces a headwind. |
| `homebuilders` | Homebuilders | neutral | Operating | US housing shortage helps; mortgage rates and land cycles make earnings swing. |
| `conglomerates` | Diversified holding companies | neutral | Operating | Depends on the parts; value with a sum of the parts. |

Analysis status per industry: [`industry_status.yaml`](industry_status.yaml) (edit by hand after an industry review).

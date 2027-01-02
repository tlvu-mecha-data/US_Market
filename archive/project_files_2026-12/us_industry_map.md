# US industry map (2026-12-17)

6020 NYSE/Nasdaq companies sorted into 34 industries. 13 operating companies are unassigned ([list](industries/_unassigned.md)) and 798 are funds, SPACs or shells.

Method: start from the SEC industry code each company files under, then fix by hand where most profit really comes from (screen/industry_overrides.csv). Wind calls are first-pass guesses from industries/README.md.

| Industry | Wind | Companies | Profitable | Float over $1B | Biggest |
|---|---|---|---|---|---|
| [Machinery (grid gear is in `electrical_equipment`)](industries/industrial_machinery.md) | tailwind | 257 | 138 | 87 | CAT, DE, HON, CMI, MMM, PH |
| [Software (application and infrastructure)](industries/software.md) | tailwind | 248 | 116 | 110 | MSFT, IBM, ORCL, CRM, ADBE, ADP |
| [Medical devices and equipment](industries/medical_devices.md) | tailwind | 183 | 57 | 43 | ABT, MDT, MDLN, SYK, GEHC, BSX |
| [Utilities (electric, gas, water)](industries/utilities.md) | tailwind | 121 | 74 | 56 | DUK, NRG, SO, NEE, CEG, PCG |
| [Semiconductors and equipment](industries/semiconductors.md) | tailwind | 101 | 46 | 45 | NVDA, AVGO, INTC, QCOM, MU, AMD |
| [Internet platforms and interactive media](industries/internet_platforms.md) | tailwind | 89 | 46 | 27 | AMZN, GOOGL, META, BABA, PDD, UBER |
| [Building products, construction and engineering](industries/building_construction.md) | tailwind | 85 | 52 | 41 | PWR, JCI, CARR, TT, EME, WHR |
| [Aerospace and defense](industries/aerospace_defense.md) | tailwind | 75 | 32 | 32 | BA, RTX, LMT, GD, GE, NOC |
| [Electrical equipment and grid gear](industries/electrical_equipment.md) | tailwind | 39 | 19 | 20 | GEV, ETN, EMR, VRT, JKS, HUBB |
| [Payments and card networks](industries/payments.md) | tailwind | 21 | 16 | 18 | AXP, V, PYPL, MA, XYZ, FISV |
| [Exchanges, ratings and financial data](industries/financial_data_exchanges.md) | tailwind | 13 | 13 | 13 | SPGI, ICE, NDAQ, MCO, BR, CME |
| [Pharma and biotech](industries/pharma_biotech.md) | neutral | 702 | 95 | 99 | JNJ, LLY, MRK, PFE, ABBV, BMY |
| [Banks](industries/banks.md) | neutral | 515 | 323 | 121 | JPM, BAC, WFC, C, COF, USB |
| [Business services, waste and staffing](industries/business_services.md) | neutral | 357 | 191 | 100 | SYY, PFGC, SNX, INGM, USFD, CHSCL |
| [Real estate and REITs](industries/real_estate.md) | neutral | 256 | 158 | 115 | CBRE, JLL, BEKE, WELL, AMT, CWK |
| [Technology hardware and components](industries/tech_hardware.md) | neutral | 196 | 81 | 61 | AAPL, DELL, CSCO, HPQ, HPE, JBL |
| [Oil, gas and pipelines](industries/energy.md) | neutral | 190 | 102 | 80 | CVX, MPC, PSX, VLO, COP, EPD |
| [Retail (discount, warehouse, home improvement, e-commerce)](industries/retail.md) | neutral | 168 | 100 | 62 | WMT, COST, JD, HD, KR, TGT |
| [Railroads, trucking, airlines and logistics](industries/transportation.md) | neutral | 161 | 84 | 36 | FDX, UPS, DAL, UAL, AAL, LUV |
| [IT services and consulting](industries/it_services.md) | neutral | 145 | 55 | 24 | ACN, CDW, CTSH, LDOS, KD, DXC |
| [Restaurants, travel and leisure](industries/restaurants_leisure.md) | neutral | 142 | 73 | 58 | SBUX, MCD, CCL, MAR, RCL, MGM |
| [Insurance (P&C, life, reinsurance, brokers)](industries/insurance.md) | neutral | 125 | 98 | 68 | PGR, MET, ALL, PRU, CB, TRV |
| [Asset managers and brokers](industries/asset_managers_brokers.md) | neutral | 95 | 63 | 47 | SNEX, MS, GS, GLXY, APO, BLK |
| [Managed care, providers and distributors](industries/healthcare_services.md) | neutral | 93 | 43 | 40 | UNH, MCK, CVS, COR, CI, CAH |
| [Apparel, footwear and luxury](industries/apparel_luxury.md) | neutral | 40 | 23 | 15 | NKE, LULU, VFC, PVH, RL, TPR |
| [Beverages](industries/beverages.md) | neutral | 36 | 13 | 12 | PEP, KO, KDP, TAP, STZ, MNST |
| [Life science tools and diagnostics](industries/life_science_tools.md) | neutral | 34 | 18 | 21 | TMO, DHR, IQV, LH, DGX, ICLR |
| [Homebuilders](industries/homebuilders.md) | neutral | 22 | 17 | 13 | DHI, LEN, PHM, TOL, NVR, KBH |
| [Diversified holding companies](industries/conglomerates.md) | neutral | 3 | 2 | 2 | BRK-B, L, IEP |
| [Chemicals, packaging, metals and mining](industries/materials.md) | headwind | 362 | 101 | 93 | DOW, CRH, LIN, NUE, SW, LYB |
| [Packaged food, household and personal products](industries/food_household.md) | headwind | 97 | 55 | 41 | PG, ADM, BG, TSN, PM, MDLZ |
| [Traditional media and entertainment](industries/media_entertainment.md) | headwind | 88 | 35 | 19 | DIS, NFLX, SKYD, LYV, OMC, FOXA |
| [Autos and parts](industries/autos.md) | headwind | 77 | 36 | 32 | F, GM, TSLA, MGA, PCAR, LEA |
| [Telecom and cable](industries/telecom_cable.md) | headwind | 73 | 22 | 16 | VZ, T, CMCSA, TMUS, CHTR, ECHO |

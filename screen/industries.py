"""Map SEC SIC codes to industries, and rate each industry's long-run wind.

wind:  2 strong tailwind, 1 tailwind, 0 neutral, -1 headwind, -2 strong headwind.
       These are OUR JUDGEMENT CALLS (marked "guess" in outputs), not data. Edit freely.
too_hard: industries we put in the too hard pile by default (outside a simple circle of
          competence, or where ROE and retained-earnings tests don't mean much).
kind:  'normal', 'bank', 'insurer', 'reit' - changes which tests apply (debt and free cash
       flow tests don't fit banks and insurers).
"""
from __future__ import annotations

import pandas as pd

# (sic_from, sic_to, slug, name, wind, too_hard, kind, why)
RULES: list[tuple[int, int, str, str, int, bool, str, str]] = [
    # Narrow codes first: the first matching rule wins.
    (4922, 4922, "pipelines", "Natural gas pipelines and midstream", 0, False, "normal", "Toll road assets with long contracts."),
    (6321, 6321, "accident_health_insurance", "Accident, health and supplemental insurance", 0, False, "insurer", "Steady premiums; long-dated claims."),
    (100, 999, "agriculture", "Agriculture", 0, False, "normal", "Crop and livestock prices swing."),
    (1000, 1099, "metals_mining", "Metals mining", 0, True, "normal", "Commodity price taker; results follow metal prices."),
    (1220, 1241, "coal", "Coal", -2, True, "normal", "Structural decline in power generation use."),
    (1311, 1311, "oil_gas_producers", "Oil and gas producers", -1, True, "normal", "Commodity price taker; long-run energy transition."),
    (1381, 1389, "oilfield_services", "Oilfield services", -1, True, "normal", "Cyclical, tied to drilling budgets."),
    (1400, 1499, "construction_materials", "Construction materials (aggregates)", 1, False, "normal", "Local quarry moats; infrastructure spending."),
    (1520, 1531, "homebuilders", "Homebuilders", 0, False, "normal", "US housing shortage vs. rate cycles."),
    (1540, 1629, "infrastructure_construction", "Heavy and infrastructure construction", 1, False, "normal", "Grid, data center and public works build out."),
    (1700, 1799, "specialty_contractors", "Specialty contractors (electrical, mechanical)", 2, False, "normal", "Data center, grid and factory build out."),
    (2000, 2079, "food", "Packaged food", -1, False, "normal", "Volume pressure from GLP-1 drugs, private label."),
    (2080, 2086, "beverages", "Beverages", 0, False, "normal", "Strong brands, slow growth; GLP-1 and alcohol decline risk."),
    (2087, 2099, "food", "Packaged food", -1, False, "normal", "Volume pressure from GLP-1 drugs, private label."),
    (2100, 2199, "tobacco", "Tobacco", -2, False, "normal", "Smoking volumes fall every year."),
    (2200, 2399, "apparel_textiles", "Apparel and textiles", 0, False, "normal", "Fashion risk; brand dependent."),
    (2400, 2599, "wood_furniture", "Wood products and furniture", 0, False, "normal", "Housing cycle."),
    (2600, 2699, "paper_packaging", "Paper and packaging", -1, False, "normal", "Mature; paper declining."),
    (2700, 2799, "publishing_printing", "Publishing and printing", -1, False, "normal", "Print in decline."),
    (2800, 2829, "chemicals", "Chemicals", 0, False, "normal", "Cyclical; Chinese overcapacity."),
    (2830, 2836, "pharma_biotech", "Pharma and biotech", 1, True, "normal", "Aging population, but results hinge on patents and trials."),
    (2840, 2844, "household_personal_products", "Household and personal products", 0, False, "normal", "Brands with pricing power, slow growth."),
    (2850, 2899, "specialty_chemicals", "Specialty chemicals and coatings", 0, False, "normal", "Niche pricing power, cyclical volumes."),
    (2900, 2999, "oil_refining", "Oil refining", -1, True, "normal", "Commodity spreads; transition risk."),
    (3000, 3099, "rubber_plastics", "Rubber and plastics", 0, False, "normal", "Commodity inputs."),
    (3100, 3199, "footwear_leather", "Footwear and leather", 0, False, "normal", "Brand dependent."),
    (3200, 3299, "glass_cement", "Glass, cement and stone", 0, False, "normal", "Cyclical, local."),
    (3300, 3399, "steel_metals", "Steel and primary metals", 0, True, "normal", "Commodity, cyclical."),
    (3400, 3499, "metal_products", "Fabricated metal products", 0, False, "normal", "Industrial cycle."),
    (3510, 3529, "engines_farm_machinery", "Engines and farm machinery", 0, False, "normal", "Farm and power cycle; power gen demand helps engines."),
    (3530, 3537, "construction_machinery", "Construction and mining machinery", 0, False, "normal", "Cyclical; infra spending helps."),
    (3540, 3569, "industrial_machinery", "Industrial machinery", 0, False, "normal", "Reshoring helps; cyclical."),
    (3570, 3572, "computer_hardware", "Computers and storage", 1, False, "normal", "AI servers and storage demand."),
    (3575, 3579, "networking_peripherals", "Networking and peripherals", 1, False, "normal", "Data center networking."),
    (3580, 3599, "hvac_industrial", "HVAC and other machinery", 1, False, "normal", "Data center cooling, efficiency upgrades."),
    (3600, 3629, "electrical_equipment", "Electrical equipment and grid", 2, False, "normal", "Grid upgrades and AI power demand."),
    (3630, 3659, "consumer_electronics_appliances", "Appliances and consumer electronics", 0, False, "normal", "Competitive, cyclical."),
    (3660, 3669, "communications_equipment", "Communications equipment", 1, False, "normal", "Data center and network upgrades."),
    (3670, 3673, "electronic_components", "Electronic components", 1, False, "normal", "Electrification and AI hardware."),
    (3674, 3674, "semiconductors", "Semiconductors", 2, False, "normal", "AI, electrification, digitalization."),
    (3675, 3699, "electronic_components", "Electronic components", 1, False, "normal", "Electrification and AI hardware."),
    (3710, 3711, "autos", "Auto makers", -1, True, "normal", "Capital heavy, EV and China price war."),
    (3713, 3716, "auto_parts_trucks", "Trucks and auto parts", 0, False, "normal", "Cyclical; EV transition risk for parts."),
    (3720, 3729, "aerospace", "Aerospace", 2, False, "normal", "Plane backlog for a decade, aftermarket."),
    (3730, 3769, "defense", "Defense, ships and missiles", 1, False, "normal", "Rising defense budgets."),
    (3790, 3799, "transport_equipment_other", "Other transport equipment", 0, False, "normal", "RVs, motorcycles: discretionary cycle."),
    (3812, 3812, "defense_electronics", "Defense and navigation electronics", 1, False, "normal", "Rising defense budgets."),
    (3820, 3839, "instruments", "Measurement and test instruments", 1, False, "normal", "Automation, life science tools."),
    (3840, 3851, "medical_devices", "Medical devices and supplies", 1, False, "normal", "Aging population."),
    (3860, 3999, "misc_manufacturing", "Other manufacturing", 0, False, "normal", "Mixed."),
    (4011, 4013, "railroads", "Railroads", 0, False, "normal", "Hard asset moat; slow volume growth, coal decline."),
    (4100, 4299, "trucking", "Trucking and ground transport", 0, False, "normal", "Freight cycle, competitive."),
    (4400, 4499, "shipping", "Water transport", -1, True, "normal", "Commodity shipping rates."),
    (4512, 4522, "airlines", "Airlines", -1, True, "normal", "Buffett's classic too hard: capital heavy, price wars."),
    (4580, 4599, "airport_services", "Airport and air services", 0, False, "normal", "Travel cycle."),
    (4610, 4619, "pipelines", "Oil and products pipelines", 0, False, "normal", "Toll road assets; volumes tied to oil output."),
    (4700, 4799, "logistics", "Logistics and travel services", 0, False, "normal", "Freight cycle; online travel booking."),
    (4810, 4819, "telecom", "Telecom carriers", -1, False, "normal", "Saturated, capital heavy."),
    (4820, 4829, "telecom", "Telecom carriers", -1, False, "normal", "Saturated, capital heavy."),
    (4830, 4839, "broadcasting", "TV and radio broadcasting", -2, False, "normal", "Cord cutting, ad shift to online."),
    (4840, 4849, "cable", "Cable TV and broadband", -1, False, "normal", "Cord cutting, fixed wireless competition."),
    (4890, 4899, "communication_services", "Other communication services (towers, satellite)", 0, False, "normal", "Data demand vs. tenant consolidation."),
    (4900, 4939, "utilities", "Electric and gas utilities", 1, False, "normal", "AI data center power demand; regulated returns."),
    (4940, 4949, "water_utilities", "Water utilities", 1, False, "normal", "Regulated, pipe replacement capex."),
    (4950, 4959, "waste_management", "Waste management", 1, False, "normal", "Landfill moats, steady price increases."),
    (4960, 4999, "utilities", "Electric and gas utilities", 1, False, "normal", "AI data center power demand; regulated returns."),
    (5000, 5046, "distribution", "Industrial and other distribution", 0, False, "normal", "Scale moats, cyclical."),
    (5047, 5047, "medical_distribution", "Medical and drug distribution", 1, False, "normal", "Aging population, GLP-1 volume."),
    (5048, 5121, "distribution", "Industrial and other distribution", 0, False, "normal", "Scale moats, cyclical."),
    (5122, 5122, "medical_distribution", "Medical and drug distribution", 1, False, "normal", "Aging population, GLP-1 volume."),
    (5123, 5199, "distribution", "Industrial and other distribution", 0, False, "normal", "Scale moats, cyclical."),
    (5200, 5299, "home_improvement_retail", "Home improvement retail", 0, False, "normal", "Aging housing stock vs. housing turnover cycle."),
    (5300, 5399, "general_retail", "Warehouse clubs and general merchandise", 0, False, "normal", "Scale winners take share; department stores decline."),
    (5400, 5499, "grocery", "Grocery", 0, False, "normal", "Thin margins."),
    (5500, 5599, "auto_retail", "Auto dealers and parts retail", 0, False, "normal", "Aging car fleet helps parts retail."),
    (5600, 5699, "apparel_retail", "Apparel retail", -1, False, "normal", "Fashion risk, online competition."),
    (5700, 5799, "home_electronics_retail", "Home and electronics retail", -1, False, "normal", "Online competition."),
    (5800, 5899, "restaurants", "Restaurants", 0, False, "normal", "Brand winners, labor cost pressure."),
    (5900, 5939, "specialty_retail", "Drug and specialty stores", -1, False, "normal", "Pharmacy reimbursement pressure; online."),
    (5940, 5960, "specialty_retail", "Specialty retail", 0, False, "normal", "Mixed."),
    (5961, 5961, "ecommerce", "E-commerce", 2, False, "normal", "Online share keeps rising."),
    (5962, 5999, "specialty_retail", "Specialty retail", 0, False, "normal", "Mixed."),
    (6000, 6036, "banks", "Banks", 0, False, "bank", "Leveraged; judge on ROE, credit losses and deposits."),
    (6090, 6099, "payments_fintech", "Payment and transaction services", 2, False, "normal", "Cash to digital payments shift."),
    (6111, 6111, "gse", "Government sponsored lenders", 0, True, "bank", "Policy risk dominates."),
    (6140, 6159, "consumer_finance", "Consumer and commercial lenders", 0, False, "bank", "Credit cycle."),
    (6160, 6169, "mortgage_finance", "Mortgage lenders", -1, True, "bank", "Rate and housing cycle."),
    (6170, 6199, "specialty_finance", "Specialty and consumer finance", 0, False, "bank", "Credit cycle."),
    (6200, 6221, "brokers_exchanges", "Brokers, exchanges and trading", 1, False, "normal", "Rising retail investing, data fees."),
    (6280, 6299, "asset_managers", "Asset managers", 0, False, "normal", "Fee pressure vs. private markets growth."),
    (6310, 6319, "life_insurance", "Life insurance", 0, True, "insurer", "Opaque long-dated liabilities."),
    (6320, 6329, "health_insurance", "Health insurers and managed care", 0, False, "insurer", "Aging population vs. cost trend and policy risk."),
    (6330, 6339, "pc_insurance", "Property and casualty insurance", 1, False, "insurer", "Firm pricing; float. Buffett's core."),
    (6350, 6399, "specialty_insurance", "Specialty and title insurance", 0, False, "insurer", "Niche underwriting."),
    (6400, 6499, "insurance_brokers", "Insurance brokers", 1, False, "normal", "Capital light, rising premiums."),
    (6500, 6599, "real_estate", "Real estate services and developers", 0, True, "reit", "Asset values and leverage drive results."),
    (6700, 6769, "holding_companies", "Holding companies and SPACs", 0, True, "normal", "Blank check or holding structure."),
    (6770, 6770, "spacs", "Blank check companies", 0, True, "normal", "No operating business."),
    (6792, 6792, "royalty_trusts", "Oil and gas royalty trusts", -1, True, "normal", "Depleting assets tied to oil prices."),
    (6790, 6799, "reits_investors", "REITs and investment vehicles", 0, True, "reit", "Judge on FFO and asset values, not ROE."),
    (7000, 7099, "hotels_lodging", "Hotels and casinos", 0, False, "normal", "Travel cycle, asset light brands."),
    (7200, 7299, "consumer_services", "Personal services", 0, False, "normal", "Mixed."),
    (7300, 7319, "advertising", "Advertising agencies", -1, False, "normal", "AI and in-house ad tools."),
    (7320, 7329, "credit_data", "Credit bureaus and data", 1, False, "normal", "Data moats."),
    (7330, 7359, "business_services_rental", "Equipment rental and business services", 1, False, "normal", "Infra and factory build out."),
    (7360, 7369, "staffing", "Staffing", -1, False, "normal", "AI replaces routine white collar work."),
    (7370, 7370, "internet_platforms", "Internet platforms and data processing", 2, False, "normal", "Digital ads, cloud, AI."),
    (7371, 7371, "it_services", "IT services", 0, False, "normal", "AI disrupts outsourced coding."),
    (7372, 7372, "software", "Software", 1, False, "normal", "Mission critical software; AI may cut seat counts."),
    (7373, 7379, "it_services", "IT services and systems", 0, False, "normal", "AI disrupts outsourced IT."),
    (7380, 7389, "business_services", "Business services (payments, security, other)", 1, False, "normal", "Digital payments, outsourcing."),
    (7500, 7599, "auto_services", "Auto services and rental", 0, False, "normal", "Mixed."),
    (7600, 7699, "business_services", "Business services (payments, security, other)", 1, False, "normal", "Digital payments, outsourcing."),
    (7800, 7829, "film_media", "Film and media content", -1, False, "normal", "Streaming economics still unclear."),
    (7830, 7899, "entertainment", "Entertainment", 0, False, "normal", "Mixed."),
    (7900, 7999, "leisure_gaming", "Leisure, gaming and fitness", 0, False, "normal", "Discretionary; online betting growth."),
    (8000, 8049, "physician_services", "Physician and outpatient services", 1, False, "normal", "Aging population; reimbursement risk."),
    (8050, 8069, "hospitals_care", "Hospitals and care facilities", 1, False, "normal", "Aging population; reimbursement risk."),
    (8070, 8079, "labs", "Medical labs", 0, False, "normal", "Reimbursement pressure."),
    (8080, 8099, "health_services", "Home health and other health services", 1, False, "normal", "Aging population."),
    (8300, 8399, "consumer_services", "Personal and social services", 0, False, "normal", "Mixed."),
    (8100, 8199, "legal_services", "Legal services", 0, False, "normal", "Mixed."),
    (8200, 8299, "education", "Education", 0, True, "normal", "Regulatory and AI disruption risk."),
    (8700, 8700, "business_services", "Business services (payments, security, other)", 1, False, "normal", "Digital payments, outsourcing."),
    (8711, 8719, "engineering_services", "Engineering and construction services", 1, False, "normal", "Infra, grid and defense spending."),
    (8720, 8739, "research_services", "Research and testing services", 0, False, "normal", "Biotech funding cycle."),
    (8740, 8749, "consulting", "Management consulting and services", 0, False, "normal", "AI disruption risk."),
]

UNKNOWN = ("other", "Other or unclassified", 0, True, "normal", "SEC industry code not mapped; review by hand.")

WIND_LABEL = {2: "strong tailwind", 1: "tailwind", 0: "neutral", -1: "headwind", -2: "strong headwind"}


def classify(sic) -> dict:
    try:
        code = int(sic)
    except (TypeError, ValueError):
        code = -1
    for lo, hi, slug, name, wind, too_hard, kind, why in RULES:
        if lo <= code <= hi:
            break
    else:
        slug, name, wind, too_hard, kind, why = UNKNOWN
    return {"industry": slug, "industry_name": name, "wind": wind, "wind_label": WIND_LABEL[wind],
            "too_hard_industry": too_hard, "kind": kind, "industry_note": why}


def industry_table() -> pd.DataFrame:
    rows = {}
    for lo, hi, slug, name, wind, too_hard, kind, why in RULES:
        r = rows.setdefault(slug, {"industry": slug, "industry_name": name, "wind": wind,
                                   "wind_label": WIND_LABEL[wind], "too_hard_industry": too_hard,
                                   "kind": kind, "why": why, "sic_codes": []})
        r["sic_codes"].append(f"{lo}" if lo == hi else f"{lo}-{hi}")
    df = pd.DataFrame(rows.values())
    df["sic_codes"] = df["sic_codes"].str.join(" ")
    df["source"] = "guess (Claude judgement, edit freely)"
    return df.sort_values(["too_hard_industry", "wind", "industry"], ascending=[True, False, True])


# Repo folder names (industries/<folder>/<TICKER>/) used by tools/new_company.py.
FOLDER = {
    "agriculture": "materials", "metals_mining": "materials", "coal": "energy", "oil_gas_producers": "energy",
    "oilfield_services": "energy", "construction_materials": "materials", "homebuilders": "homebuilders",
    "infrastructure_construction": "building_construction", "specialty_contractors": "building_construction",
    "food": "food_household", "beverages": "beverages", "tobacco": "food_household",
    "apparel_textiles": "apparel_luxury", "wood_furniture": "building_construction", "paper_packaging": "materials",
    "publishing_printing": "media_entertainment", "chemicals": "materials", "pharma_biotech": "pharma_biotech",
    "household_personal_products": "food_household", "specialty_chemicals": "materials", "oil_refining": "energy",
    "rubber_plastics": "materials", "footwear_leather": "apparel_luxury", "glass_cement": "materials",
    "steel_metals": "materials", "metal_products": "industrial_machinery",
    "engines_farm_machinery": "industrial_machinery", "construction_machinery": "industrial_machinery",
    "industrial_machinery": "industrial_machinery", "computer_hardware": "tech_hardware",
    "networking_peripherals": "tech_hardware", "hvac_industrial": "industrial_machinery",
    "electrical_equipment": "electrical_equipment", "consumer_electronics_appliances": "tech_hardware",
    "communications_equipment": "tech_hardware", "electronic_components": "tech_hardware",
    "semiconductors": "semiconductors", "autos": "autos", "auto_parts_trucks": "autos",
    "aerospace": "aerospace_defense", "defense": "aerospace_defense", "transport_equipment_other": "autos",
    "defense_electronics": "aerospace_defense", "instruments": "industrial_machinery",
    "medical_devices": "medical_devices", "misc_manufacturing": "industrial_machinery",
    "railroads": "transportation", "trucking": "transportation", "shipping": "transportation",
    "airlines": "transportation", "airport_services": "transportation", "pipelines": "energy",
    "logistics": "transportation", "telecom": "telecom_cable", "broadcasting": "media_entertainment",
    "cable": "telecom_cable", "communication_services": "telecom_cable", "utilities": "utilities",
    "water_utilities": "utilities", "waste_management": "business_services", "distribution": "business_services",
    "medical_distribution": "healthcare_services", "home_improvement_retail": "retail", "general_retail": "retail",
    "grocery": "retail", "auto_retail": "retail", "apparel_retail": "retail", "home_electronics_retail": "retail",
    "restaurants": "restaurants_leisure", "specialty_retail": "retail", "ecommerce": "retail", "banks": "banks",
    "payments_fintech": "payments", "gse": "banks", "consumer_finance": "banks", "mortgage_finance": "banks",
    "financial_services": "payments", "specialty_finance": "banks", "accident_health_insurance": "insurance", "brokers_exchanges": "asset_managers_brokers",
    "asset_managers": "asset_managers_brokers", "life_insurance": "insurance",
    "health_insurance": "healthcare_services", "pc_insurance": "insurance", "specialty_insurance": "insurance",
    "insurance_brokers": "insurance", "real_estate": "real_estate", "holding_companies": "conglomerates",
    "spacs": "conglomerates", "royalty_trusts": "energy", "reits_investors": "real_estate", "hotels_lodging": "restaurants_leisure",
    "consumer_services": "business_services", "advertising": "media_entertainment",
    "credit_data": "financial_data_exchanges", "business_services_rental": "business_services",
    "staffing": "business_services", "internet_platforms": "internet_platforms", "it_services": "it_services",
    "software": "software", "business_services": "business_services", "auto_services": "business_services",
    "film_media": "media_entertainment", "entertainment": "media_entertainment",
    "leisure_gaming": "restaurants_leisure", "physician_services": "healthcare_services",
    "hospitals_care": "healthcare_services", "labs": "healthcare_services", "health_services": "healthcare_services",
    "legal_services": "business_services", "education": "business_services",
    "engineering_services": "business_services", "research_services": "life_science_tools",
    "consulting": "business_services", "other": "conglomerates",
}
# Companies whose SEC code puts them in a misleading group.
FOLDER_OVERRIDE = {
    "V": "payments", "MA": "payments", "PYPL": "payments", "FI": "payments", "FIS": "payments", "GPN": "payments",
    "FDS": "financial_data_exchanges", "MCO": "financial_data_exchanges", "SPGI": "financial_data_exchanges",
    "MSCI": "financial_data_exchanges", "CBOE": "financial_data_exchanges", "ICE": "financial_data_exchanges",
    "CME": "financial_data_exchanges", "NDAQ": "financial_data_exchanges", "VRSK": "financial_data_exchanges",
    "TMO": "life_science_tools", "DHR": "life_science_tools", "MTD": "life_science_tools",
    "A": "life_science_tools", "WAT": "life_science_tools", "IQV": "life_science_tools",
    "KLAC": "semiconductors", "LRCX": "semiconductors", "AMAT": "semiconductors",
    "BRK-B": "conglomerates", "AMZN": "internet_platforms", "NFLX": "media_entertainment",
    "NKE": "apparel_luxury", "DECK": "apparel_luxury", "CTAS": "business_services",
    "ETN": "electrical_equipment", "HUBB": "electrical_equipment", "VRT": "electrical_equipment",
    "GEV": "electrical_equipment", "AYI": "electrical_equipment", "NVT": "electrical_equipment",
}


def folder_for(ticker: str, slug: str) -> str:
    return FOLDER_OVERRIDE.get(ticker, FOLDER.get(slug, "conglomerates"))

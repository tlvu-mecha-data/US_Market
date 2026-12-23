# Gap queue: US-listed companies with no verdict yet

Updated 2026-12-23 (Duet). Built from `data/company_industries.csv` (SEC list of 6,020 NYSE/Nasdaq names, Dec 17) minus funds, ETFs, ETNs, SPACs, preferreds and trust certificates, then compared with every company that has a folder, a watchlist row or a Too hard row. Prices, market caps and volume from Webull on Dec 23, 2026. Full data, including the risk columns, is in `data/gap_queue.csv`.

How to use: lanes claim rows here (owner Duet, status open → claimed → done) and start each deep dive from the quick risk screen. `no revenue = yes` marks a candidate for a quick Too hard.

Quick screen (profitable companies under $300M only, Webull data): **pass** = has revenue, share count grew under 10% a year over the last 3 fiscal years, and cash covers at least a year of losses. Not checked here (SEC site blocked from this workspace): going-concern warnings, reverse splits, delisting notices, auditor changes and related-party deals. Check those at the start of each deep dive.

Thin trading: average daily dollar volume under $50K over the 4 weeks to Dec 18 (a $30K buy would take several days).

| ID | Ticker | Name | Industry | Mkt cap $M | Revenue $M | Profitable | Avg $ vol/day | No revenue | Quick screen | Risk flags | Owner | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G-0001 | SPCX | SPACE EXPLORATION TECHNOLOGIES CORP | internet_platforms | 2,139,493 | 32,047 | no |  |  |  |  | Duet tech large | done: Too hard |
| G-0002 | ANT | Anthropic, PBC | software | 2,007,570 | 35,341 | no |  |  |  |  | Duet tech large | done: Too hard |
| G-0003 | SKHY | SK hynix Inc. | semiconductors | 888,611 | 188,536 | yes |  |  |  |  | Duet tech large | done: Watch |
| G-0004 | RELX | RELX PLC | business_services | 74,294 | 12,819 | yes |  |  |  | Watch, buy $20.98 (industries/business_services/RELX) | Duet (IM large lane) | done |
| G-0005 | ARGX | ARGENX SE | pharma_biotech | 71,730 | 5,820 | yes |  |  |  |  | Duet | done (HC small lane, Watch $564.67) |
| G-0006 | HONA | Honeywell Aerospace Inc. | aerospace_defense | 54,289 | 18,028 | yes |  |  |  | Watch, buy $80.13 (industries/aerospace_defense/HONA) | Duet (IM large lane) | done |
| G-0007 | GMAB | GENMAB A/S | pharma_biotech | 32,988 | 4,360 | yes |  |  |  |  | Duet | done (HC small lane, Watch $10.40) |
| G-0008 | CBRS | Cerebras Systems Inc. | semiconductors | 31,214 | 755 | no |  |  |  |  | Duet tech large | done: Too hard |
| G-0009 | BSP | Bending Spoons S.p.A. | internet_platforms | 27,090 | 2,559 | yes |  |  |  |  | Duet tech large | done: Too hard |
| G-0010 | TECK | TECK RESOURCES LTD | materials | 23,735 | 10,623 | yes |  |  |  | Skipped: merging with Anglo American (research queue IM-119); value the combined company after it closes | Duet (IM large lane) | done |
| G-0011 | BNTX | BioNTech SE | pharma_biotech | 20,566 | 2,744 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0012 | SW | Smurfit Westrock plc | materials | 19,995 | 31,484 | yes |  |  |  | Already Too hard (packaging study 2026-12-21, industries/materials/_packaging.md; queue IM-57) | Duet (IM large lane) | done |
| G-0013 | ASND | Ascendis Pharma A/S | pharma_biotech | 17,597 | 1,368 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0014 | QNT | Quantinuum Inc. | it_services | 16,470 | 180 | no |  |  |  |  | Duet tech large | done: Too hard |
| G-0015 | GKOS | GLAUKOS Corp | medical_devices | 16,280 | 691 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0016 | MAIR | Madison Air Solutions Corp | industrial_machinery | 16,116 | 3,042 | yes |  |  |  |  | Duet (IM large lane) | left out (safety check stopped the save; no lane takes it) |
| G-0017 | IP | INTERNATIONAL PAPER CO /NEW/ | materials | 15,427 | 24,183 | no |  |  |  | Already Too hard (packaging study 2026-12-21, industries/materials/_packaging.md; queue IM-51) | Duet (IM large lane) | done |
| G-0018 | ~~PS~~ | PERSHING SQUARE INC. | asset_managers_brokers | 15,072 | 759 | no |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0019 | WSE | Wise Group plc | business_services | 15,025 | 1,456 | yes |  |  |  |  | Duet (IM large lane) | left out (safety check stopped the save; no lane takes it) |
| G-0020 | KYMR | Kymera Therapeutics, Inc. | pharma_biotech | 14,753 | 118 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0021 | MOD | MODEXUS SOLUTIONS, INC. | industrial_machinery | 13,469 | 3,628 | yes |  |  |  | Skipped: research queue row (US_Market) waits for a full year after the Nov 2026 spin-off | Duet (IM large lane) | done |
| G-0022 | ~~FRHC~~ | Freedom Holding Corp. | asset_managers_brokers | 12,353 | 2,575 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0023 | RTO | RENTOKIL INITIAL PLC /FI | business_services | 12,290 | 7,090 | yes |  |  |  |  | Duet (IM large lane) | left out (safety check stopped the save; no lane takes it) |
| G-0024 | ~~JAN~~ | Janus Living, Inc. | real_estate | 12,183 | 1,207 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0025 | INIO | INNIO N.V. | electrical_equipment | 11,471 | 3,515 | yes |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0026 | SOLS | Solstice Advanced Materials Inc. | materials | 11,077 | 4,095 | yes |  |  |  |  | Duet (IM large lane) | left out (safety check stopped the save; no lane takes it) |
| G-0027 | ORKA | Oruka Therapeutics, Inc. | pharma_biotech | 10,590 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0028 | LLYVA | Liberty Live Holdings, Inc. | restaurants_leisure | 10,378 | 451 | no |  |  |  |  | Duet | done 2026-12-23: Too hard |
| G-0029 | PSO | PEARSON PLC | media_entertainment | 10,161 | 4,823 | yes |  |  |  |  | Duet tech large | done: Watch |
| G-0030 | PAYP | PayPay Corp | business_services | 9,896 | 2,753 | yes |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0031 | SYRE | Spyre Therapeutics, Inc. | pharma_biotech | 9,698 | 177 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0032 | PTGX | Protagonist Therapeutics, Inc | pharma_biotech | 9,548 | 552 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0033 | PRAX | Praxis Precision Medicines, Inc. | pharma_biotech | 9,160 | 10 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0034 | TXG | 10x Genomics, Inc. | industrial_machinery | 8,956 | 619 | no |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0035 | RYTM | RHYTHM PHARMACEUTICALS, INC. | pharma_biotech | 8,883 | 281 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0036 | ~~MAAS~~ | Maase Inc. | asset_managers_brokers | 8,662 | 1,225 | no |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0037 | KNSA | Kiniksa Pharmaceuticals International, p | pharma_biotech | 8,305 | 947 | yes |  |  |  |  | Duet | done (HC small lane, Watch $33.45) |
| G-0038 | HQY | HEALTHEQUITY, INC. | business_services | 8,266 | 1,387 | yes |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0039 | TWST | Twist Bioscience Corp | pharma_biotech | 8,237 | 462 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0040 | OSCR | Oscar Health, Inc. | healthcare_services | 8,159 | 17,475 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0041 | PACS | PACS Group, Inc. | healthcare_services | 8,120 | 5,705 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0042 | ~~CBC~~ | Central Bancompany, Inc. | banks | 8,077 | 1,118 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0043 | MSGK | MSG Knickerbockers Corp. | restaurants_leisure | 7,972 | 1,160 | no |  |  |  |  | Duet | done 2026-12-23: Too hard |
| G-0044 | ~~COMP~~ | Compass, Inc. | real_estate | 7,891 | 12,630 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0045 | PRMB | Primo Brands Corp | beverages | 7,853 | 6,795 | yes |  |  |  |  | Duet | done (HC small lane, Watch $2.27) |
| G-0046 | KOD | Kodiak Sciences Inc. | pharma_biotech | 7,557 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0047 | AXSM | Axsome Therapeutics, Inc. | pharma_biotech | 7,479 | 866 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0048 | FIG | Figma, Inc. | software | 7,456 | 1,400 | no |  |  |  |  | Duet tech large | done: Too hard |
| G-0049 | SFD | SMITHFIELD FOODS INC | food_household | 7,355 | 15,164 | yes |  |  |  |  | Duet | done (HC small lane, Watch $7.68) |
| G-0050 | ADT | ADT Inc. | business_services | 7,293 | 5,223 | yes |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0051 | IMVT | Immunovant, Inc. | pharma_biotech | 7,183 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0052 | MIRM | Mirum Pharmaceuticals, Inc. | pharma_biotech | 7,060 | 672 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0053 | PCVX | Vaxcyte, Inc. | pharma_biotech | 7,036 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0054 | BLCO | Bausch & Lomb Corp | medical_devices | 7,003 | 5,420 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0055 | CYTK | CYTOKINETICS INC | pharma_biotech | 6,989 | 113 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0056 | ERAS | Erasca, Inc. | pharma_biotech | 6,875 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0057 | IDCC | InterDigital, Inc. | real_estate | 6,849 | 816 | yes |  |  |  |  | Duet | done (HC small lane, Watch $114.75) |
| G-0058 | CGON | CG Oncology, Inc. | pharma_biotech | 6,799 | 6 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0059 | ABVX | Abivax S.A. | pharma_biotech | 6,690 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0060 | TXNM | TXNM ENERGY INC | utilities | 6,528 | 2,320 | yes |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0061 | MANE | Veradermics, Inc | pharma_biotech | 6,516 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0062 | INGM | Ingram Micro Holding Corp | business_services | 6,141 | 58,380 | yes |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0063 | ARWR | ARROWHEAD PHARMACEUTICALS, INC. | pharma_biotech | 6,116 | 451 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0064 | LQDA | Liquidia Corp | pharma_biotech | 5,857 | 624 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0065 | WEX | WEX Inc. | business_services | 5,845 | 2,843 | yes |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0066 | LFTO | Liftoff Mobile, Inc. | it_services | 5,749 | 857 | yes |  |  |  |  | Duet tech large | done: Watch |
| G-0067 | MMED | MiniMed Group, Inc. | medical_devices | 5,725 | 3,293 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0068 | RELY | Remitly Global, Inc. | business_services | 5,703 | 1,900 | yes |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0069 | DNTH | Dianthus Therapeutics, Inc. /DE/ | pharma_biotech | 5,680 | 3 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0070 | JMKE | Jersey Mike's Subs Inc. | restaurants_leisure | 5,654 | 821 | no |  |  |  |  | Duet | done 2026-12-23: Watch $2.11 |
| G-0071 | RLAY | Relay Therapeutics, Inc. | pharma_biotech | 5,595 | 10 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0072 | TVTX | Travere Therapeutics, Inc. | pharma_biotech | 5,556 | 653 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0073 | ANDG | Andersen Group Inc. | business_services | 5,548 | 975 | no |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0074 | OCTV | Octave Intelligence plc | software | 5,498 | 1,649 | no |  |  |  |  | Duet tech large | done: Watch |
| G-0075 | SRRK | Scholar Rock Holding Corp | pharma_biotech | 5,422 | 1 | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0076 | ~~HGTY~~ | Hagerty, Inc. | insurance | 5,351 | 1,409 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0077 | PAGP | PLAINS GP HOLDINGS LP | energy | 5,190 | 15,642 | yes |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0078 | ~~IFS~~ | Intercorp Financial Services Inc. | banks | 5,184 | 2,433 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0079 | BLTE | BELITE BIO, INC | pharma_biotech | 5,184 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0080 | XENE | Xenon Pharmaceuticals Inc. | pharma_biotech | 5,043 | 8 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0081 | PTCT | PTC THERAPEUTICS, INC. | pharma_biotech | 5,019 | 1,156 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0082 | ADPT | Adaptive Biotechnologies Corp | pharma_biotech | 5,005 | 299 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0083 | NSIT | INSIGHT ENTERPRISES INC | retail | 4,885 | 8,958 | yes |  |  |  |  | Duet | done 2026-12-23: Watch $50.74 |
| G-0084 | RDNT | RadNet, Inc. | healthcare_services | 4,864 | 2,385 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0085 | SEZL | Sezzle Inc. | business_services | 4,831 | 582 | yes |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0086 | NIQ | NIQ Global Intelligence plc | business_services | 4,818 | 4,455 | no |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0087 | DLB | Dolby Laboratories, Inc. | real_estate | 4,779 | 1,416 | yes |  |  |  |  | Duet | done (HC small lane, Watch $29.97) |
| G-0088 | CAI | Caris Life Sciences, Inc. | healthcare_services | 4,766 | 1,048 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0089 | PBLS | Parabilis Medicines, Inc. | pharma_biotech | 4,757 | 2 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0090 | EWTX | Edgewise Therapeutics, Inc. | pharma_biotech | 4,639 |  | yes |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0091 | DFTX | Definium Therapeutics, Inc. | pharma_biotech | 4,624 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0092 | VRDN | Viridian Therapeutics, Inc.\DE | pharma_biotech | 4,591 | 26 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0093 | COGT | Cogent Biosciences, Inc. | pharma_biotech | 4,533 | 8 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0094 | TNGX | Tango Therapeutics, Inc. | pharma_biotech | 4,480 | 59 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0095 | PAY | Paymentus Holdings, Inc. | business_services | 4,452 | 1,422 | yes |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0096 | ~~MRX~~ | Marex Group Ltd | asset_managers_brokers | 4,404 | 4,757 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0097 | ~~ARX~~ | Accelerant Holdings | insurance | 4,357 | 1,129 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0098 | IONS | IONIS PHARMACEUTICALS INC | pharma_biotech | 4,324 | 961 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0099 | BLLN | BillionToOne, Inc. | healthcare_services | 4,283 | 438 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0100 | DOO | BRP Inc. | autos | 4,189 | 6,838 | yes |  |  |  |  | Duet | done 2026-12-23: Watch $17.33 |
| G-0101 | AMLX | Amylyx Pharmaceuticals, Inc. | pharma_biotech | 4,140 | 2 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0102 | CDNA | CareDx, Inc. | healthcare_services | 4,124 | 498 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0103 | ARQT | Arcutis Biotherapeutics, Inc. | pharma_biotech | 4,105 | 510 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0104 | ~~NP~~ | Neptune Insurance Holdings Inc. | insurance | 4,081 | 197 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0105 | STVN | Stevanato Group S.p.A. | medical_devices | 4,070 | 1,414 | yes |  |  |  |  | Duet | done (HC small lane, Watch $6.28) |
| G-0106 | BATRA | Atlanta Braves Holdings, Inc. | restaurants_leisure | 4,070 | 763 | no |  |  |  |  | Duet | done 2026-12-23: Too hard |
| G-0107 | IBRX | ImmunityBio, Inc. | pharma_biotech | 4,064 | 183 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0108 | IRTC | iRhythm Holdings, Inc. | medical_devices | 4,059 | 865 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0109 | AXGN | Axogen, Inc. | medical_devices | 3,942 | 267 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0110 | TARS | Tarsus Pharmaceuticals, Inc. | pharma_biotech | 3,913 | 682 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0111 | ~~OTF~~ | Blue Owl Technology Finance Corp. | asset_managers_brokers | 3,911 | 1,326 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0112 | ~~MRP~~ | Millrose Properties, Inc. | real_estate | 3,902 | 792 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0113 | ~~TFSL~~ | TFS Financial CORP | banks | 3,890 | 352 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0114 | MANU | Manchester United plc | restaurants_leisure | 3,890 | 907 | no |  |  |  |  | Duet | done 2026-12-23: Too hard |
| G-0115 | ~~BMA~~ | Macro Bank Inc. | banks | 3,858 | 4,115 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0116 | CVSA | Covista Inc. | business_services | 3,841 | 1,985 | yes |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0117 | XERS | Xeris Biopharma Holdings, Inc. | pharma_biotech | 3,814 | 369 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0118 | GRAL | GRAIL, Inc. | life_science_tools | 3,813 | 167 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0119 | IRON | Disc Medicine, Inc. | pharma_biotech | 3,774 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0120 | CRSP | CRISPR Therapeutics AG | pharma_biotech | 3,760 | 25 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0121 | ~~BLSH~~ | Bullish | banks | 3,749 | 182,456 | no |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0122 | PTRN | Pattern Group Inc. | retail | 3,744 | 3,257 | yes |  |  |  |  | Duet | done 2026-12-23: Watch $8.51 |
| G-0123 | MSGR | MSG Rangers Corp. | restaurants_leisure | 3,737 | 337 | no |  |  |  |  | Duet | done 2026-12-23: Too hard |
| G-0124 | HTFL | Heartflow, Inc. | medical_devices | 3,737 | 239 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0125 | ELVN | Enliven Therapeutics, Inc. | pharma_biotech | 3,671 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0126 | AKO-A | ANDINA BOTTLING CO INC | beverages | 3,643 | 516 | yes |  |  |  |  | Duet | skipped (HC small lane: no Webull statements) |
| G-0127 | DLO | dLocal Ltd | business_services | 3,641 | 1,467 | yes |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0128 | SGRY | Surgery Partners, Inc. | healthcare_services | 3,608 | 3,361 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0129 | ELC | ENTERGY LOUISIANA, LLC | utilities | 3,605 |  | no |  | yes |  |  | Duet tech large | excluded: not common stock |
| G-0130 | ~~GLXY~~ | Galaxy Digital Inc. | asset_managers_brokers | 3,593 | 36,859 | no |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0131 | ~~HG~~ | Hamilton Insurance Group, Ltd. | insurance | 3,569 | 3,099 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0132 | ABCL | AbCellera Biologics Inc. | pharma_biotech | 3,567 | 68 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0133 | VKTX | Viking Therapeutics, Inc. | pharma_biotech | 3,526 | 0 | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0134 | DNLI | Denali Therapeutics Inc. | pharma_biotech | 3,518 | 21 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0135 | SIM | GRUPO SIMEC, S.A.B. de C.V. | materials | 3,511 | 1,803 | yes |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0136 | ~~BNL~~ | Broadstone Net Lease, Inc. | real_estate | 3,506 | 484 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0137 | MBX | MBX Biosciences, Inc. | pharma_biotech | 3,481 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0138 | VIA | Via Transportation, Inc. | software | 3,432 | 526 | no |  |  |  |  | Duet tech large | done: Too hard |
| G-0139 | GRDN | Guardian Pharmacy Services, Inc. | retail | 3,367 | 1,457 | yes |  |  |  |  | Duet | done 2026-12-23: Watch $15.83 |
| G-0140 | DYN | Dyne Therapeutics, Inc. | pharma_biotech | 3,362 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0141 | ACHC | Acadia Healthcare Company, Inc. | healthcare_services | 3,353 | 3,489 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0142 | PLSE | PULSE BIOSCIENCES, INC. | medical_devices | 3,338 | 2 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0143 | VGNT | Versigent PLC | autos | 3,333 | 9,408 | yes |  |  |  |  | Duet | left out (safety check) |
| G-0144 | BHC | Bausch Health Companies Inc. | pharma_biotech | 3,320 | 11,113 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0145 | LEGN | Legend Biotech Corp | pharma_biotech | 3,311 | 1,053 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0146 | VCEL | Vericel Corp | pharma_biotech | 3,178 | 324 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0147 | COTY | COTY INC. | food_household | 3,026 | 5,789 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0148 | VVVV | vVARDIS Holding AG | medical_devices | 3,026 |  |  |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0149 | BRVE | Braveheart Bio, Inc. | pharma_biotech | 3,024 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0150 | ~~LIFE~~ | Ethos Technologies Inc. | insurance | 3,018 | 728 | no |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0151 | ~~DAVE~~ | Dave Inc./DE | banks | 3,013 | 691 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0152 | ~~PRCH~~ | Porch Group, Inc. | insurance | 3,012 | 638 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0153 | ZLAB | Zai Lab Ltd | pharma_biotech | 2,973 | 494 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0154 | ~~NIC~~ | NICOLET BANKSHARES INC | banks | 2,971 | 589 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0155 | ~~SPNT~~ | SiriusPoint Ltd | insurance | 2,954 | 3,162 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0156 | CELC | Celcuity Inc. | healthcare_services | 2,919 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0157 | TLX | Telix Pharmaceuticals Ltd | pharma_biotech | 2,914 | 891 | yes |  |  |  |  | Duet | skipped (HC small lane: no Webull statements) |
| G-0158 | KYIV | Kyivstar Group Ltd. | telecom_cable | 2,854 | 1,332 | yes |  |  |  |  | Duet tech large | done: Watch |
| G-0159 | ~~AB~~ | ALLIANCEBERNSTEIN HOLDING L.P. | asset_managers_brokers | 2,841 | 342 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0160 | ~~LCLN~~ | Lincoln International, Inc. | asset_managers_brokers | 2,824 | 1,933 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0161 | IQMX | IQM Quantum Computers Oyj | software | 2,822 | 42 | no |  |  |  |  | Duet tech large | done: Too hard |
| G-0162 | IOVA | IOVANCE BIOTHERAPEUTICS, INC. | pharma_biotech | 2,806 | 379 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0163 | NAMS | NewAmsterdam Pharma Co N.V. | pharma_biotech | 2,785 | 26 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0164 | ~~MCHB~~ | Mechanics Bancorp | banks | 2,757 | 822 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0165 | PLBL | Polibeli Group Ltd | business_services | 2,737 | 11 | yes |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0166 | ~~WT~~ | WisdomTree, Inc. | asset_managers_brokers | 2,681 | 662 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0167 | XNCR | Xencor Inc | pharma_biotech | 2,677 | 201 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0168 | LIND | LINDBLAD EXPEDITIONS HOLDINGS, INC. | transportation | 2,646 | 860 | no |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0169 | BEAM | Beam Therapeutics Inc. | pharma_biotech | 2,642 | 147 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0170 | ~~DX~~ | DYNEX CAPITAL INC | real_estate | 2,617 | 1,083 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0171 | ~~CLBK~~ | Columbia Financial, Inc./MD/ | banks | 2,616 | 310 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0172 | IDYA | IDEAYA Biosciences, Inc. | pharma_biotech | 2,598 | 37 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0173 | LYCA | Lycia Therapeutics, Inc. | pharma_biotech | 2,585 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0174 | SEPN | Septerna, Inc. | pharma_biotech | 2,556 | 97 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0175 | ARDT | Ardent Health, Inc. | healthcare_services | 2,554 | 6,454 | yes |  |  |  |  | Duet | done (HC small lane, Watch $5.18) |
| G-0176 | ~~GCMG~~ | GCM Grosvenor Inc. | asset_managers_brokers | 2,504 | 582 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0177 | BKD | Brookdale Senior Living Inc. | healthcare_services | 2,502 | 2,956 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0178 | ~~XXI~~ | Twenty One Capital, Inc. | banks | 2,500 |  | no |  | yes |  |  | Duet (mid/small financials lane) | done |
| G-0179 | ~~IOND~~ | Ionic Digital Inc. | banks | 2,487 | 175 | no |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0180 | ~~SII~~ | SPROTT INC. | banks | 2,484 | 410 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0181 | CLDX | Celldex Therapeutics, Inc. | pharma_biotech | 2,474 | 0 | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0182 | PAYO | Payoneer Global Inc. | payments | 2,463 | 1,088 | yes |  |  |  |  | Duet tech large | done: Watch |
| G-0183 | BOBS | Bob's Discount Furniture, Inc. | retail | 2,436 | 2,528 | yes |  |  |  |  | Duet | left out (safety check) |
| G-0184 | HCM | HUTCHMED (China) Ltd | pharma_biotech | 2,416 | 549 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0185 | ALMR | Alamar Biosciences, Inc. | industrial_machinery | 2,375 | 89 | no |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0186 | PVLA | PALVELLA THERAPEUTICS, INC. | pharma_biotech | 2,361 | 38 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0187 | NEO | NEOGENOMICS INC | life_science_tools | 2,335 | 790 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0188 | DMRA | Damora Therapeutics, Inc. | pharma_biotech | 2,335 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0189 | NEOG | NEOGEN CORP | pharma_biotech | 2,327 | 884 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0190 | PRGO | PERRIGO Co plc | pharma_biotech | 2,286 | 4,090 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0191 | MGRT | Mega Fortune Co Ltd | it_services | 2,268 | 1 | no |  | yes |  |  | Duet tech large | done: Too hard |
| G-0192 | LKFT | Lakefront Biotherapeutics NV | pharma_biotech | 2,247 | 1,078 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0193 | ~~BBT~~ | Beacon Financial Corp | banks | 2,237 | 868 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0194 | AXTI | AXT INC | semiconductors | 2,233 | 171 | yes |  |  |  |  | Duet tech large | done: Too hard |
| G-0195 | ~~FBNC~~ | FIRST BANCORP /NC/ | banks | 2,232 | 463 | yes |  |  |  |  | Duet (left out: save stopped by a safety check on Dec 22-23) | skipped |
| G-0196 | ~~PURR~~ | Hyperliquid Strategies Inc | banks | 2,224 | 16 | no |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0197 | RCUS | Arcus Biosciences, Inc. | pharma_biotech | 2,212 | 113 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0198 | REPL | Replimune Group, Inc. | pharma_biotech | 2,211 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0199 | ~~BANR~~ | BANNER CORP | banks | 2,206 | 686 | yes |  |  |  |  | Duet (left out: save stopped by a safety check on Dec 22-23) | skipped |
| G-0200 | PHVS | Pharvaris N.V. | pharma_biotech | 2,202 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0201 | SLS | SELLAS Life Sciences Group, Inc. | pharma_biotech | 2,195 | 69 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0202 | RGC | Regencell Bioscience Holdings Ltd | pharma_biotech | 2,192 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0203 | COAG | Hemab Therapeutics Holdings, Inc. | pharma_biotech | 2,190 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0204 | ~~SMA~~ | SmartStop Self Storage REIT, Inc. | real_estate | 2,170 | 318 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0205 | CRCT | Cricut, Inc. | industrial_machinery | 2,167 | 708 | yes |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0206 | CLOV | CLOVER HEALTH INVESTMENTS, CORP. /DE | healthcare_services | 2,163 | 2,750 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0207 | HAWK | HawkEye 360, Inc. | it_services | 2,159 | 159 | no |  |  |  |  | Duet tech large | done: Too hard |
| G-0208 | ~~FBK~~ | FB Financial Corp | banks | 2,154 | 694 | yes |  |  |  |  | Duet (left out: save stopped by a safety check on Dec 22-23) | skipped |
| G-0209 | CTOS | Custom Truck One Source, Inc. | business_services | 2,154 | 2,048 | yes |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0210 | STOK | Stoke Therapeutics, Inc. | pharma_biotech | 2,151 | 28 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0211 | ~~PLGO~~ | Pelagos Insurance Capital Ltd | insurance | 2,142 | 2,661 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0212 | BGSI | Boyd Group Services Inc. | business_services | 2,133 | 3,817 | no |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0213 | ~~BULL~~ | Webull Corp | asset_managers_brokers | 2,123 | 758 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0214 | TRVI | Trevi Therapeutics, Inc. | pharma_biotech | 2,119 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0215 | ~~BBAR~~ | Banco BBVA Argentina S.A. | banks | 2,111 | 3,176 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0216 | VERA | Vera Therapeutics, Inc. | pharma_biotech | 2,102 | 10 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0217 | MRVI | MARAVAI LIFESCIENCES HOLDINGS, INC. | pharma_biotech | 2,100 | 213 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0218 | CNXN | PC CONNECTION INC | business_services | 2,081 | 3,153 | yes |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0219 | TRAX | First Tracks Biotherapeutics, Inc. | pharma_biotech | 2,068 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0220 | AZTA | Azenta, Inc. | industrial_machinery | 2,063 | 625 | no |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0221 | ~~FRME~~ | FIRST MERCHANTS CORP | banks | 2,055 | 730 | yes |  |  |  |  | Duet (left out: save stopped by a safety check on Dec 22-23) | skipped |
| G-0222 | RLX | RLX Technology Inc. | food_household | 2,029 | 844 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0223 | ~~DHC~~ | DIVERSIFIED HEALTHCARE TRUST | real_estate | 2,018 | 1,479 | no |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0224 | NYAX | Nayax Ltd. | software | 2,016 | 487 | yes |  |  |  |  | Duet tech large | done: Too hard |
| G-0225 | ~~NTB~~ | Bank of N.T. Butterfield & Son Ltd | banks | 2,011 | 637 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0226 | RDWR | RADWARE LTD | business_services | 2,001 | 327 | yes |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0227 | SNDA | SONIDA SENIOR LIVING, INC. | healthcare_services | 1,990 | 648 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0228 | ~~MBIN~~ | Merchants Bancorp | banks | 1,989 | 768 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0229 | ETON | Eton Pharmaceuticals, Inc. | pharma_biotech | 1,987 | 141 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0230 | FORTY | FORMULA SYSTEMS (1985) LTD | it_services | 1,984 | 2,926 | yes |  |  |  |  | Duet tech large | done: Too hard |
| G-0231 | ESTA | ESTABLISHMENT LABS HOLDINGS INC. | medical_devices | 1,971 | 264 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0232 | AUPH | Aurinia Pharmaceuticals Inc. | pharma_biotech | 1,964 | 322 | yes |  |  |  |  | Duet | done (HC small lane, Watch $9.10) |
| G-0233 | CDLR | Cadeler plc | transportation | 1,944 |  |  |  | yes |  |  | Duet tech large | done: Too hard |
| G-0234 | RARE | Ultragenyx Pharmaceutical Inc. | pharma_biotech | 1,942 | 730 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0235 | BHVN | Biohaven Ltd. | pharma_biotech | 1,941 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0236 | NUVB | Nuvation Bio Inc. | pharma_biotech | 1,915 | 201 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0237 | ~~BLX~~ | BLADEX, INC. | banks | 1,853 | 374 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0238 | KRSA | Korsana Biosciences, Inc. | pharma_biotech | 1,843 | 1 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0239 | COHU | COHU INC | industrial_machinery | 1,838 | 569 | no |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0240 | BCRX | BIOCRYST PHARMACEUTICALS INC | pharma_biotech | 1,829 | 966 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0241 | AGIO | AGIOS PHARMACEUTICALS, INC. | pharma_biotech | 1,826 | 141 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0242 | UPBD | UPBOUND GROUP, INC. | business_services | 1,821 | 4,726 | yes |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0243 | GENI | Genius Sports Ltd | restaurants_leisure | 1,820 | 1,009 | no |  |  |  |  | Duet | left out (safety check) |
| G-0244 | RXRX | RECURSION PHARMACEUTICALS, INC. | pharma_biotech | 1,812 | 76 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0245 | MAZE | Maze Therapeutics, Inc. | pharma_biotech | 1,805 | 19 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0246 | KLRA | Kailera Therapeutics, Inc. | pharma_biotech | 1,803 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0247 | SDGR | Schrodinger, Inc. | pharma_biotech | 1,791 | 269 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0248 | CNXC | Concentrix Corp | business_services | 1,789 | 9,995 | no |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0249 | PRG | PROG Holdings, Inc. | business_services | 1,782 | 2,714 | yes |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0250 | ~~INTR~~ | Inter & Co, Inc. | banks | 1,768 | 2,038 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0251 | ZYME | Zymeworks Inc. | pharma_biotech | 1,751 | 256 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0252 | TYRA | Tyra Biosciences, Inc. | pharma_biotech | 1,722 | 2 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0253 | ~~FCF~~ | FIRST COMMONWEALTH FINANCIAL CORP /PA/ | banks | 1,720 | 554 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0254 | PRCT | PROCEPT BioRobotics Corp | medical_devices | 1,713 | 353 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0255 | NRIX | Nurix Therapeutics, Inc. | pharma_biotech | 1,707 | 702 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0256 | STUB | StubHub Holdings, Inc. | restaurants_leisure | 1,695 | 1,986 | no |  |  |  |  | Duet | left out (safety check) |
| G-0257 | ~~HAPN~~ | Happen, Inc. | banks | 1,685 | 1,043 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0258 | ZBIO | Zenas BioPharma, Inc. | pharma_biotech | 1,674 | 11 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0259 | AVLN | Avalyn Pharma Inc. | pharma_biotech | 1,657 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0260 | WWB | WINDWARD BIO GROUP AG | pharma_biotech | 1,652 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0261 | AEHR | AEHR TEST SYSTEMS | industrial_machinery | 1,645 | 72 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0262 | VIR | Vir Biotechnology, Inc. | pharma_biotech | 1,643 | 333 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0263 | ENOV | Enovis CORP | medical_devices | 1,641 | 2,306 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0264 | ADRX | ADARx Pharmaceuticals, Inc. | pharma_biotech | 1,633 | 7 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0265 | LUXE | LuxExperience B.V. | retail | 1,615 | 3,133 | no |  |  |  |  | Duet | left out (safety check) |
| G-0266 | ~~TRIN~~ | Trinity Capital Inc. | asset_managers_brokers | 1,608 | 364 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0267 | IMNM | Immunome Inc. | pharma_biotech | 1,603 | 2 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0268 | WGS | GeneDx Holdings Corp. | healthcare_services | 1,591 | 461 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0269 | ARLO | Arlo Technologies, Inc. | business_services | 1,582 | 597 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0270 | QS | QuantumScape Corp | autos | 1,571 |  | no |  | yes |  |  | Duet | left out (safety check) |
| G-0271 | PGEN | PRECIGEN, INC. | pharma_biotech | 1,570 | 157 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0272 | CMPS | COMPASS Pathways plc | pharma_biotech | 1,566 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0273 | ~~BXDC~~ | Blackstone Digital Infrastructure Trust | real_estate | 1,564 |  | yes |  | yes |  |  | Duet (mid/small financials lane) | done |
| G-0274 | GENB | Generate Biomedicines, Inc. | pharma_biotech | 1,559 | 21 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0275 | AGL | agilon health, inc. | healthcare_services | 1,548 | 6,004 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0276 | SVV | Savers Value Village, Inc. | retail | 1,538 | 1,779 | yes |  |  |  |  | Duet | left out (safety check) |
| G-0277 | TDOC | Teladoc Health, Inc. | healthcare_services | 1,529 | 2,469 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0278 | ~~WLTH~~ | WEALTHFRONT CORP | banks | 1,525 | 372 | no |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0279 | XRAY | DENTSPLY SIRONA Inc. | medical_devices | 1,521 | 3,574 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0280 | NVCR | NovoCure Ltd | medical_devices | 1,505 | 725 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0281 | LMRI | Lumexa Imaging Holdings, Inc. | healthcare_services | 1,501 | 1,057 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0282 | TRLN | TREELINE BIOSCIENCES, INC. | pharma_biotech | 1,500 | 492 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0283 | IMCR | Immunocore Holdings plc | pharma_biotech | 1,495 | 430 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0284 | ~~PAX~~ | Patria Investments Ltd | asset_managers_brokers | 1,486 | 446 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0285 | BFLY | Butterfly Network, Inc. | medical_devices | 1,480 | 123 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0286 | MESO | MESOBLAST LTD | pharma_biotech | 1,479 | 121 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0287 | ~~RBCAA~~ | REPUBLIC BANCORP INC /KY/ | banks | 1,477 | 420 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0288 | AAPG | ASCENTAGE PHARMA GROUP INTERNATIONAL | pharma_biotech | 1,473 | 95 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0289 | ~~FSUN~~ | FIRSTSUN CAPITAL BANCORP | banks | 1,468 | 575 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0290 | ANAB | ANAPTYSBIO, INC | pharma_biotech | 1,456 | 57 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0291 | ~~BY~~ | BYLINE BANCORP, INC. | banks | 1,455 | 462 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0292 | GPCR | Structure Therapeutics Inc. | pharma_biotech | 1,445 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0293 | HROW | HARROW, INC. | pharma_biotech | 1,438 | 303 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0294 | SRPT | Sarepta Therapeutics, Inc. | pharma_biotech | 1,435 | 1,956 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0295 | YSWY | Yesway, Inc. | retail | 1,433 | 3,252 | yes |  |  |  |  | Duet | left out (safety check) |
| G-0296 | RSKD | RISKIFIED LTD. | business_services | 1,432 | 401 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0297 | URGN | UroGen Pharma Ltd. | pharma_biotech | 1,419 | 250 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0298 | ABSI | Absci Corp | life_science_tools | 1,411 | 1 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0299 | ~~DGICB~~ | DONEGAL GROUP INC | insurance | 1,394 | 956 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0300 | BBNX | Beta Bionics, Inc. | medical_devices | 1,394 | 127 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0301 | ~~ETOR~~ | eToro Group Ltd. | asset_managers_brokers | 1,393 | 9,016 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0302 | ~~ESQ~~ | Esquire Financial Holdings, Inc. | banks | 1,382 | 183 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0303 | ~~ASST~~ | Strive, Inc. | banks | 1,375 | 13 | no |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0304 | MNKD | MANNKIND CORP | pharma_biotech | 1,375 | 413 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0305 | KMTS | KESTRA MEDICAL TECHNOLOGIES, LTD. | medical_devices | 1,368 | 118 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0306 | LBRX | LB PHARMACEUTICALS INC | pharma_biotech | 1,357 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0307 | TRLV | Trulieve Cannabis Corp. | pharma_biotech | 1,345 | 957 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0308 | RAPP | Rapport Therapeutics, Inc. | pharma_biotech | 1,340 | 25 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0309 | ANRO | Alto Neuroscience, Inc. | pharma_biotech | 1,338 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0310 | QURE | uniQure N.V. | pharma_biotech | 1,331 | 20 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0311 | PRSU | Pursuit Attractions & Hospitality, Inc. | restaurants_leisure | 1,330 | 494 | yes |  |  |  |  | Duet | left out (safety check) |
| G-0312 | INNV | InnovAge Holding Corp. | healthcare_services | 1,313 | 1,018 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0313 | NTLA | Intellia Therapeutics, Inc. | pharma_biotech | 1,300 | 53 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0314 | ~~LOB~~ | Live Oak Bancshares, Inc. | banks | 1,290 | 639 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0315 | STAA | STAAR SURGICAL CO | medical_devices | 1,287 | 328 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0316 | ~~BFC~~ | Bank First Corp | banks | 1,286 | 238 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0317 | GHRS | GH Research PLC | pharma_biotech | 1,281 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0318 | ~~BHRB~~ | Burke & Herbert Financial Services Corp. | banks | 1,280 | 398 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0319 | TH | Target Hospitality Corp. | restaurants_leisure | 1,264 | 375 | no |  |  |  |  | Duet | left out (safety check) |
| G-0320 | CTY | CITY THERAPEUTICS, INC. | pharma_biotech | 1,260 | 10 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0321 | OPK | OPKO HEALTH, INC. | pharma_biotech | 1,259 | 523 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0322 | ~~ASIC~~ | Ategrity Specialty Insurance Co Holdings | insurance | 1,257 | 476 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0323 | KARD | Kardigan, Inc. | pharma_biotech | 1,256 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0324 | ~~TOP~~ | TOP Financial Group Ltd | asset_managers_brokers | 1,256 | 3 | no |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0325 | TSHA | Taysha Gene Therapies, Inc. | pharma_biotech | 1,249 | 5 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0326 | VOR | Vor Biopharma Inc. | pharma_biotech | 1,247 |  | yes |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0327 | ~~AVAL~~ | Grupo Aval Acciones Y Valores S.A. | banks | 1,239 | 1,514 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0328 | SLN | Silence Therapeutics plc | pharma_biotech | 1,238 | 0 | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0329 | ~~TWFG~~ | TWFG, Inc. | insurance | 1,234 | 1,301 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0330 | NVAX | NOVAVAX INC | pharma_biotech | 1,232 | 412 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0331 | CCEC | Capital Clean Energy Carriers Corp. | transportation | 1,230 | 428 | yes |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0332 | ~~AMAL~~ | Amalgamated Financial Corp. | banks | 1,229 | 378 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0333 | ATEC | Alphatec Holdings, Inc. | medical_devices | 1,229 | 839 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0334 | ~~PGY~~ | Pagaya Technologies Ltd. | banks | 1,225 | 1,432 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0335 | OCUL | OCULAR THERAPEUTIX, INC | pharma_biotech | 1,218 | 50 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0336 | MLYS | Mineralys Therapeutics, Inc. | pharma_biotech | 1,215 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0337 | CBLL | Ceribell, Inc. | medical_devices | 1,210 | 109 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0338 | QNST | QUINSTREET, INC | business_services | 1,209 | 1,426 | yes |  |  |  |  | Duet | done (HC small lane, Watch $5.10) |
| G-0339 | MLTX | MoonLake Immunotherapeutics | pharma_biotech | 1,203 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0340 | DMC | DEL MONTE CORP | materials | 1,201 | 4,378 | yes |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0341 | AMBQ | Ambiq Micro, Inc. | semiconductors | 1,195 | 120 | no |  |  |  |  | Duet tech large | done: Too hard |
| G-0342 | TNDM | TANDEM DIABETES CARE INC | medical_devices | 1,192 | 1,076 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0343 | FRNM | Freenome, Inc. | healthcare_services | 1,160 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0344 | DRTS | Alpha Tau Medical Ltd. | medical_devices | 1,156 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0345 | CBIO | CRESCENT BIOPHARMA, INC. | pharma_biotech | 1,148 | 20 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0346 | ~~HBT~~ | HBT Financial, Inc. | banks | 1,147 | 293 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0347 | SIBN | SI-BONE, Inc. | medical_devices | 1,146 | 221 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0348 | LCID | Lucid Group, Inc. | autos | 1,145 | 1,561 | no |  |  |  |  | Duet | claimed (consumer mid/small lane) |
| G-0349 | OMER | OMEROS CORP | pharma_biotech | 1,141 | 75 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0350 | NANO | Forge Nano Holdings, Inc. | industrial_machinery | 1,137 |  | no |  | yes |  |  | Duet tech large | done: Too hard |
| G-0351 | SPTX | Seaport Therapeutics, Inc. | pharma_biotech | 1,136 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0352 | SHAZ | SharonAI Holdings Inc. | it_services | 1,134 | 13 | no |  |  |  |  | Duet tech large | done: Too hard |
| G-0353 | HBNB | Hotel101 Global Holdings Corp. | restaurants_leisure | 1,128 |  | yes |  | yes |  |  | Duet | claimed (consumer mid/small lane) |
| G-0354 | CHRN | ChronoScale Holdings Corp | industrial_machinery | 1,126 | 536 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0355 | ALVO | Alvotech | pharma_biotech | 1,111 | 492 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0356 | ~~ATLC~~ | Atlanticus Holdings Corp | banks | 1,107 | 1,326 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0357 | AIIR | AIR Global PLC | food_household | 1,102 |  | yes |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0358 | JBIO | Jade Biosciences, Inc. | pharma_biotech | 1,101 |  | no |  | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0359 | NUTX | Nutex Health Inc. | healthcare_services | 1,096 | 797 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0360 | ~~JCAP~~ | Jefferson Capital, Inc. / DE | banks | 1,090 | 694 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0361 | INBX | Inhibrx Biosciences, Inc. | pharma_biotech | 1,089 | 2 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0362 | LQDT | LIQUIDITY SERVICES INC | business_services | 1,089 | 478 | yes |  |  |  |  | Duet | done (HC small lane, Watch $14.34) |
| G-0363 | TV | GRUPO TELEVISA, S.A.B. | media_entertainment | 1,076 | 3,240 | no |  |  |  |  | Duet tech large | done: Too hard |
| G-0364 | CSTL | CASTLE BIOSCIENCES INC | healthcare_services | 1,073 | 378 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0365 | AHCO | AdaptHealth Corp. | healthcare_services | 1,069 | 3,154 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0366 | CRON | Cronos Group Inc. | pharma_biotech | 1,065 | 206 | yes |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0367 | NBTX | Nanobiotix S.A. | pharma_biotech | 1,062 | 9 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0368 | ~~PFBC~~ | Preferred Bank | banks | 1,054 | 301 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0369 | KODK | EASTMAN KODAK CO | industrial_machinery | 1,053 | 1,142 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0370 | LIME | Neutron Holdings, Inc. | software | 1,045 | 665 | yes |  |  |  |  | Duet tech large | done: Too hard |
| G-0371 | ~~OSBC~~ | OLD SECOND BANCORP INC | banks | 1,041 | 383 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0372 | AORT | ARTIVION, INC. | medical_devices | 1,039 | 482 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0373 | VSTM | Verastem, Inc. | pharma_biotech | 1,033 | 134 | no |  |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0374 | ITRN | Ituran Location & Control Ltd. | business_services | 1,031 | 408 | yes |  |  |  |  | Duet | done (HC small lane, Watch $30.70) |
| G-0375 | ~~OIG~~ | Orion180 Insurance Group Inc. | insurance | 1,003 | 246 | yes |  |  |  |  | Duet (mid/small financials lane) | done |
| G-0376 | ~~IGIC~~ | International General Insurance Holdings | insurance | 998 | 533 | yes | 1,666K |  |  |  | Duet (mid/small financials lane) | done |
| G-0377 | ~~SECZ~~ | Securitize Corp. | banks | 987 | 45 | no | 10,394K |  |  |  | Duet (mid/small financials lane) | done |
| G-0378 | XNDU | Xanadu Quantum Technologies Ltd | tech_hardware | 987 | 8 | no | 29,486K |  |  |  | Duet tech large | done: Too hard |
| G-0379 | ~~RPC~~ | Ridgepost Capital, Inc. | asset_managers_brokers | 985 | 326 | yes | 5,243K |  |  |  | Duet (mid/small financials lane) | done |
| G-0380 | ~~MCB~~ | Metropolitan Bank Holding Corp. | banks | 983 | 368 | yes | 13,065K |  |  |  | Duet (mid/small financials lane) | done |
| G-0381 | ~~APPS~~ | Digital Turbine, Inc. | real_estate | 982 | 640 | no | 14,341K |  |  |  | Duet (mid/small financials lane) | done |
| G-0382 | ~~AIFU~~ | AIFU Inc. | insurance | 978 | 874 | no | 307K |  |  |  | Duet (mid/small financials lane) | done |
| G-0383 | IMTX | Immatics N.V. | pharma_biotech | 975 | 49 | no | 5,171K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0384 | AHG | Akso Health Group | business_services | 968 | 132 | no | 7K |  |  | thin trading ~$7K/day | Duet | done (HC small lane, Too hard) |
| G-0385 | OBX | Obsidian Therapeutics, Inc. | pharma_biotech | 963 | 0 | yes | 18,889K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0386 | IAM | Iambic Therapeutics, Inc. | pharma_biotech | 958 | 13 | no | 10,663K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0387 | NKTR | NEKTAR THERAPEUTICS | pharma_biotech | 956 | 52 | no | 19,753K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0388 | ~~FRBT~~ | Forbright, Inc. | banks | 956 | 357 | yes | 3,135K |  |  |  | Duet (mid/small financials lane) | done |
| G-0389 | ~~UVSP~~ | UNIVEST FINANCIAL Corp | banks | 941 | 344 | yes | 7,042K |  |  |  | Duet (mid/small financials lane) | done |
| G-0390 | AIP | Arteris, Inc. | semiconductors | 940 | 93 | no | 11,743K |  |  |  | Duet tech large | done: Too hard |
| G-0391 | SVRA | Savara Inc | pharma_biotech | 929 | 0 | no | 16,114K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0392 | SCSC | SCANSOURCE, INC. | business_services | 927 | 3,443 | yes | 14,640K |  |  |  | Duet | done (HC small lane, Watch $11.89) |
| G-0393 | AKTS | Aktis Oncology, Inc. | pharma_biotech | 912 | 12 | no | 6,197K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0394 | ATER | Aterian, Inc. | tech_hardware | 906 | 15 | no | 3,109K |  |  |  | Duet tech large | done: Too hard |
| G-0395 | BVS | Bioventus Inc. | medical_devices | 905 | 586 | yes | 6,113K |  |  |  | Duet | done (HC small lane, Watch $3.10) |
| G-0396 | ~~FSBC~~ | FIVE STAR BANCORP | banks | 905 | 189 | yes | 6,684K |  |  |  | Duet (mid/small financials lane) | done |
| G-0397 | ORIC | Oric Pharmaceuticals, Inc. | pharma_biotech | 902 |  | no | 11,229K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0398 | ~~CAC~~ | CAMDEN NATIONAL CORP | banks | 900 | 268 | yes | 5,809K |  |  |  | Duet (mid/small financials lane) | done |
| G-0399 | FBYD | Falcon's Beyond Global, Inc. | restaurants_leisure | 895 | 31 | no | 2,192K |  |  |  | Duet | claimed (consumer mid/small lane) |
| G-0400 | ~~BFST~~ | Business First Bancshares, Inc. | banks | 891 | 356 | yes | 5,156K |  |  |  | Duet (mid/small financials lane) | done |
| G-0401 | ~~MBWM~~ | MERCANTILE BANK CORP | banks | 887 | 272 | yes | 7,929K |  |  |  | Duet (mid/small financials lane) | done |
| G-0402 | PRME | Prime Medicine, Inc. | pharma_biotech | 885 | 9 | no | 16,457K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0403 | REF | Reformation Inc. | apparel_luxury | 881 | 591 | yes | 15,420K |  |  |  | Duet | claimed (consumer mid/small lane) |
| G-0404 | CTKB | Cytek Biosciences, Inc. | industrial_machinery | 878 | 208 | no | 8,324K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0405 | ~~NBBK~~ | NB Bancorp, Inc. | banks | 877 | 432 | yes | 6,870K |  |  |  | Duet (mid/small financials lane) | done |
| G-0406 | SGP | SpyGlass Pharma, Inc. | medical_devices | 877 |  | no | 4,629K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0407 | PAYS | Paysign, Inc. | business_services | 872 | 110 | yes | 12,020K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0408 | ~~OPY~~ | OPPENHEIMER HOLDINGS INC | asset_managers_brokers | 864 | 1,755 | yes | 5,662K |  |  |  | Duet (mid/small financials lane) | done |
| G-0409 | CLMB | Climb Global Solutions, Inc. | business_services | 862 | 771 | yes | 8,429K |  |  |  | Duet | done (HC small lane, Watch $16.13) |
| G-0410 | TLS | TELOS CORP | it_services | 860 | 198 | no | 15,055K |  |  |  | Duet tech large | done: Too hard |
| G-0411 | ~~MCBS~~ | MetroCity Bankshares, Inc. | banks | 856 | 192 | yes | 3,341K |  |  |  | Duet (mid/small financials lane) | done |
| G-0412 | ODTX | Odyssey Therapeutics, Inc. | pharma_biotech | 855 | 3 | no | 5,188K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0413 | ~~KEEL~~ | Keel Infrastructure Corp. | banks | 852 | 148 | no | 36,922K |  |  |  | Duet (mid/small financials lane) | done |
| G-0414 | MTRI | Mentari Therapeutics, Inc. | pharma_biotech | 850 | 79 | no | 5,554K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0415 | KIDS | ORTHOPEDIATRICS CORP | medical_devices | 850 | 264 | no | 6,145K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0416 | ~~QFIN~~ | Qfin Holdings, Inc. | banks | 850 | 1,119 | yes | 22,574K |  |  |  | Duet (mid/small financials lane) | done |
| G-0417 | CRVS | Corvus Pharmaceuticals, Inc. | pharma_biotech | 850 |  | no | 13,951K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0418 | RERE | ATRenew Inc. | retail | 840 | 3,801 | yes | 2,559K |  |  |  | Duet | claimed (consumer mid/small lane) |
| G-0419 | ~~CCNE~~ | CNB FINANCIAL CORP/PA | banks | 839 | 345 | yes | 5,874K |  |  |  | Duet (mid/small financials lane) | done |
| G-0420 | SLGL | Sol-Gel Technologies Ltd. | pharma_biotech | 838 | 1 | no | 52,402K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0421 | MLAB | MESA LABORATORIES INC /CO/ | industrial_machinery | 838 | 252 | yes | 15,515K |  |  |  | Duet | open |
| G-0422 | ~~EQBK~~ | EQUITY BANCSHARES INC | banks | 836 | 322 | yes | 6,613K |  |  |  | Duet (mid/small financials lane) | done |
| G-0423 | KPLT | Katapult Holdings, Inc. | business_services | 830 | 982 | yes | 2,463K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0424 | BBTX | Bambusa Therapeutics, Inc. | pharma_biotech | 821 |  | no | 5,403K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0425 | MAX | MediaAlpha, Inc. | business_services | 820 | 1,256 | yes | 8,918K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0426 | ~~MFIC~~ | MidCap Financial Investment Corp | asset_managers_brokers | 814 | 280 | no | 6,790K |  |  |  | Duet (mid/small financials lane) | done |
| G-0427 | ~~GSBD~~ | Goldman Sachs BDC, Inc. | asset_managers_brokers | 813 | 324 | yes | 12,004K |  |  |  | Duet (mid/small financials lane) | done |
| G-0428 | SGHT | Sight Sciences, Inc. | medical_devices | 809 | 89 | no | 7,648K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0429 | ARDX | ARDELYX, INC. | pharma_biotech | 808 | 469 | no | 16,307K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0430 | LXRX | LEXICON PHARMACEUTICALS, INC. | pharma_biotech | 808 | 39 | no | 4,740K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0431 | ~~TRON~~ | Tron Inc. | banks | 807 | 5 | no | 2,085K |  |  |  | Duet (mid/small financials lane) | done |
| G-0432 | NUAI | New ERA Energy & Digital, Inc. | energy | 806 | 1 | no | 52,967K |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0433 | ATTO | Attovia Therapeutics, Inc. | pharma_biotech | 802 | 0 | no | 7,368K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0434 | ~~VMET~~ | Versamet Royalties Corp | real_estate | 801 | 87 | yes | 1,993K |  |  |  | Duet (mid/small financials lane) | done |
| G-0435 | ~~KBDC~~ | Kayne Anderson BDC, Inc. | asset_managers_brokers | 801 | 233 | yes | 6,458K |  |  |  | Duet (mid/small financials lane) | done |
| G-0436 | ~~AGBK~~ | AGI Inc | banks | 800 |  | yes | 845K |  |  |  | Duet (mid/small financials lane) | done |
| G-0437 | ~~BTDR~~ | Bitdeer Technologies Group | banks | 798 | 963 | no | 50,272K |  |  |  | Duet (mid/small financials lane) | done |
| G-0438 | PHAR | Pharming Group N.V. | pharma_biotech | 791 | 386 | yes | 501K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0439 | GMRS | GMR Solutions Inc. | transportation | 787 | 5,967 | no | 10,308K |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0440 | WHK | WhiteHawk Minerals Corp. | energy | 783 | 71 | no | 4,588K |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0441 | SANA | Sana Biotechnology, Inc. | pharma_biotech | 782 |  | no | 9,351K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0442 | GLUE | Monte Rosa Therapeutics, Inc. | pharma_biotech | 781 | 70 | no | 16,258K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0443 | RSVR | Reservoir Media, Inc. | restaurants_leisure | 771 | 184 | yes | 1,555K |  |  |  | Duet | claimed (consumer mid/small lane) |
| G-0444 | ONT | Onterris, Inc. | business_services | 770 | 751 | no | 9,856K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0445 | ~~THFF~~ | FIRST FINANCIAL CORP /IN/ | banks | 768 | 286 | yes | 7,289K |  |  |  | Duet (mid/small financials lane) | done |
| G-0446 | SLDB | Solid Biosciences Inc. | pharma_biotech | 766 | 89 | no | 12,480K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0447 | ~~TIGR~~ | UP Fintech Holding Ltd | asset_managers_brokers | 761 | 685 | yes | 10,565K |  |  |  | Duet (mid/small financials lane) | done |
| G-0448 | PXED | Phoenix Education Partners, Inc. | business_services | 761 | 1,028 | yes | 3,407K |  |  |  | Duet | done (HC small lane, Watch $17.00) |
| G-0449 | LTGO | Latigo Biotherapeutics, Inc. | pharma_biotech | 758 |  | no | 6,625K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0450 | QMCO | QUANTUM CORP /DE/ | tech_hardware | 758 | 323 | no | 27,769K |  |  |  | Duet tech large | done: Too hard |
| G-0451 | ~~CCBG~~ | CAPITAL CITY BANK GROUP INC | banks | 757 | 255 | yes | 3,835K |  |  |  | Duet (mid/small financials lane) | done |
| G-0452 | APMD | Apnimed, Inc. | pharma_biotech | 757 | 99 | yes | 6,353K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0453 | MGTX | MeiraGTx Holdings plc | pharma_biotech | 754 | 402 | yes | 6,716K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0454 | HELP | Helus Pharma Inc. | pharma_biotech | 752 | 1 | no | 16,552K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0455 | ~~FMNB~~ | FARMERS NATIONAL BANC CORP /OH/ | banks | 747 | 242 | yes | 5,525K |  |  |  | Duet (mid/small financials lane) | done |
| G-0456 | ~~BGIN~~ | BGIN BLOCKCHAIN Ltd | banks | 746 | 3 | no | 2,526K |  |  |  | Duet (mid/small financials lane) | done |
| G-0457 | CYD | CHINA YUCHAI INTERNATIONAL LTD | industrial_machinery | 743 | 3,762 | yes | 2,175K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0458 | ~~MPB~~ | MID PENN BANCORP INC | banks | 742 | 277 | yes | 5,550K |  |  |  | Duet (mid/small financials lane) | done |
| G-0459 | HEPS | D-MARKET Electronic Services & Trading | retail | 742 | 1,393 | no | 184K |  |  |  | Duet | claimed (consumer mid/small lane) |
| G-0460 | AVZO | Avenzo Therapeutics, Inc. | pharma_biotech | 742 | 17 | yes | 3,265K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0461 | BUUU | BUUU Group Ltd | restaurants_leisure | 736 | 8 | no | 623K |  |  |  | Duet | claimed (consumer mid/small lane) |
| G-0462 | OABI | OmniAb, Inc. | life_science_tools | 736 | 40 | no | 6,088K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0463 | AURA | Aura Biosciences, Inc. | pharma_biotech | 732 |  | no | 5,593K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0464 | ADIG | ADI GLOBAL DISTRIBUTION INC. | business_services | 731 | 3,776 | no | 12,838K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0465 | SNDX | Syndax Pharmaceuticals Inc | pharma_biotech | 725 | 290 | no | 34,990K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0466 | ~~ALRS~~ | ALERUS FINANCIAL CORP | banks | 719 | 246 | yes | 3,708K |  |  |  | Duet (mid/small financials lane) | done |
| G-0467 | RIGL | RIGEL PHARMACEUTICALS INC | pharma_biotech | 717 | 288 | yes | 12,388K |  |  |  | Duet | skipped (save refused earlier) |
| G-0468 | CARL | CARLSMED, INC. | medical_devices | 716 | 72 | no | 7,703K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0469 | ELMT | Elmet Group Co. | industrial_machinery | 713 | 205 | yes | 8,632K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0470 | ~~ORRF~~ | ORRSTOWN FINANCIAL SERVICES INC | banks | 712 | 259 | yes | 4,726K |  |  |  | Duet (mid/small financials lane) | done |
| G-0471 | ANL | Adlai Nortye Group Ltd. | pharma_biotech | 708 | 16 | no | 2,720K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0472 | DCTH | DELCATH SYSTEMS, INC. | medical_devices | 704 | 110 | yes | 10,981K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0473 | SGMT | Sagimet Biosciences Inc. | pharma_biotech | 703 | 9 | no | 10,093K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0474 | ~~IBCP~~ | INDEPENDENT BANK CORP /MI/ | banks | 701 | 251 | yes | 6,971K |  |  |  | Duet (mid/small financials lane) | done |
| G-0475 | ~~FINV~~ | FinVolution Group | banks | 701 | 1,766 | yes | 4,801K |  |  |  | Duet (mid/small financials lane) | done |
| G-0476 | IRLA | IRulya Therapeutics Inc. | pharma_biotech | 698 |  | no | 15,185K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0477 | ~~LU~~ | Lufax Holding Ltd | banks | 698 | 37,648 | no | 2,685K |  |  |  | Duet (mid/small financials lane) | done |
| G-0478 | PHR | Phreesia, Inc. | business_services | 696 | 517 | yes | 9,514K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0479 | ~~FCBC~~ | FIRST COMMUNITY BANKSHARES INC /VA/ | banks | 696 | 194 | yes | 3,794K |  |  |  | Duet (mid/small financials lane) | done |
| G-0480 | ~~SWRD~~ | Stewards, Inc. | banks | 695 | 24 | no | 3,599K |  |  |  | Duet (mid/small financials lane) | done |
| G-0481 | ~~BUR~~ | Burford Capital Ltd | asset_managers_brokers | 693 | 415 | yes | 7,217K |  |  |  | Duet (mid/small financials lane) | done |
| G-0482 | OMDA | Omada Health, Inc. | healthcare_services | 692 | 333 | yes | 17,418K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0483 | ~~SPFI~~ | SOUTH PLAINS FINANCIAL, INC. | banks | 690 | 238 | yes | 5,245K |  |  |  | Duet (mid/small financials lane) | done |
| G-0484 | ~~FISI~~ | FINANCIAL INSTITUTIONS INC | banks | 687 | 257 | yes | 5,453K |  |  |  | Duet (mid/small financials lane) | done |
| G-0485 | FLGT | Fulgent Genetics, Inc. | healthcare_services | 686 | 332 | no | 6,007K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0486 | AEVA | Aeva Technologies, Inc. | autos | 672 | 25 | no | 15,143K |  |  |  | Duet | claimed (consumer mid/small lane) |
| G-0487 | ~~SMBK~~ | SMARTFINANCIAL INC. | banks | 672 | 221 | yes | 4,813K |  |  |  | Duet (mid/small financials lane) | done |
| G-0488 | PRTH | Priority Technology Holdings, Inc. | business_services | 667 | 1,028 | yes | 3,444K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0489 | OBIO | Orchestra BioMed Holdings, Inc. | medical_devices | 661 | 40 | no | 6,260K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0490 | HDL | SUPER HI INTERNATIONAL HOLDING LTD. | restaurants_leisure | 660 | 90 | yes | 10K |  |  | thin trading ~$10K/day | Duet | claimed (consumer mid/small lane) |
| G-0491 | NNNN | Anbio Biotechnology | pharma_biotech | 659 | 9 | yes | 224K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0492 | BLZE | Backblaze, Inc. | software | 656 | 166 | no | 12,633K |  |  |  | Duet tech large | done: Too hard |
| G-0493 | OLMA | Olema Oncology, Inc. | pharma_biotech | 655 |  | no | 12,746K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0494 | SRZN | Surrozen, Inc./DE | pharma_biotech | 655 | 18 | no | 12,109K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0495 | CLYM | Climb Bio, Inc. | pharma_biotech | 654 |  | no | 9,116K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0496 | ~~PGC~~ | PEAPACK GLADSTONE FINANCIAL CORP | banks | 654 | 334 | yes | 6,623K |  |  |  | Duet (mid/small financials lane) | done |
| G-0497 | ~~BCSF~~ | Bain Capital Specialty Finance, Inc. | asset_managers_brokers | 652 | 257 | yes | 9,197K |  |  |  | Duet (mid/small financials lane) | done |
| G-0498 | ~~PICS~~ | PicS N.V. | banks | 652 | 382 | yes | 2,681K |  |  |  | Duet (mid/small financials lane) | done |
| G-0499 | SBC | SBC Medical Group Holdings Inc | healthcare_services | 650 | 191 | yes | 2,076K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0500 | LIS | LIS Technologies Inc | materials | 648 |  | no | 2,644K | yes |  |  | Duet tech large | done: Too hard |
| G-0501 | ~~TIPT~~ | TIPTREE INC. | insurance | 643 | 0 | yes | 5,112K |  |  |  | Duet (mid/small financials lane) | done |
| G-0502 | GERN | GERON CORP | pharma_biotech | 642 | 217 | no | 12,818K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0503 | KURA | Kura Oncology, Inc. | pharma_biotech | 639 | 79 | no | 13,344K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0504 | ~~SHBI~~ | SHORE BANCSHARES INC | banks | 639 | 243 | yes | 4,456K |  |  |  | Duet (mid/small financials lane) | done |
| G-0505 | KRNT | Kornit Digital Ltd. | industrial_machinery | 634 | 211 | no | 5,803K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0506 | ~~SMBC~~ | SOUTHERN MISSOURI BANCORP, INC. | banks | 634 | 203 | yes | 4,679K |  |  |  | Duet (mid/small financials lane) | done |
| G-0507 | FENC | FENNEC PHARMACEUTICALS INC. | pharma_biotech | 631 | 67 | yes | 7,763K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0508 | ~~HTB~~ | HomeTrust Bancshares, Inc. | banks | 629 | 218 | yes | 5,633K |  |  |  | Duet (mid/small financials lane) | done |
| G-0509 | ~~VRSA~~ | Versa Bancorp | banks | 624 | 107 | yes | 2,603K |  |  |  | Duet (mid/small financials lane) | done |
| G-0510 | ~~BCAL~~ | California BanCorp \ CA | banks | 623 | 220 | yes | 6,095K |  |  |  | Duet (mid/small financials lane) | done |
| G-0511 | ABUS | Arbutus Biopharma Corp | pharma_biotech | 619 | 140 | yes | 8,454K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0512 | ~~AROW~~ | ARROW FINANCIAL CORP | banks | 617 | 193 | yes | 6,325K |  |  |  | Duet (mid/small financials lane) | done |
| G-0513 | BCAX | Bicara Therapeutics Inc. | pharma_biotech | 614 |  | no | 8,156K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0514 | NVCT | Nuvectis Pharma, Inc. | pharma_biotech | 613 |  | no | 4,240K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0515 | SENS | Senseonics Holdings, Inc. | industrial_machinery | 612 | 60 | no | 8,666K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0516 | CASS | CASS INFORMATION SYSTEMS INC | business_services | 611 | 217 | yes | 3,901K |  |  |  | Duet | done (HC small lane, Watch $20.72) |
| G-0517 | JMIA | Jumia Technologies AG | retail | 609 | 226 | no | 16,533K |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0518 | ACRS | Aclaris Therapeutics, Inc. | pharma_biotech | 598 | 7 | no | 7,022K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0519 | ~~ABX~~ | Abacus Global Management, Inc. | asset_managers_brokers | 598 | 281 | yes | 7,021K |  |  |  | Duet (mid/small financials lane) | done |
| G-0520 | ~~RRBI~~ | RED RIVER BANCSHARES INC | banks | 597 | 135 | yes | 6,129K |  |  |  | Duet (mid/small financials lane) | done |
| G-0521 | RCEL | AVITA Medical, Inc. | medical_devices | 597 | 86 | no | 12,246K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0522 | JANX | Janux Therapeutics, Inc. | pharma_biotech | 595 | 23 | no | 7,871K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0523 | ~~PFIS~~ | PEOPLES FINANCIAL SERVICES CORP. | banks | 593 | 202 | yes | 3,046K |  |  |  | Duet (mid/small financials lane) | done |
| G-0524 | ~~VEL~~ | Velocity Financial, Inc. | banks | 590 | 678 | yes | 2,128K |  |  |  | Duet (mid/small financials lane) | done |
| G-0525 | ~~CWBC~~ | Community West Bancshares | banks | 590 | 184 | yes | 6,693K |  |  |  | Duet (mid/small financials lane) | done |
| G-0526 | MOBI | Mobia Medical, Inc. | medical_devices | 589 | 32 | no | 5,391K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0527 | TRXB | TRex Bio, Inc. | pharma_biotech | 588 |  | no | 4,642K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0528 | ~~WCCB~~ | West Coast Community Bancorp | banks | 587 | 145 | yes | 22,648K |  |  |  | Duet (mid/small financials lane) | done |
| G-0529 | OIO | OIO Group | business_services | 585 | 145 | no | 210K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0530 | ~~CRD-A~~ | CRAWFORD & CO | insurance | 583 | 1,300 | yes | 751K |  |  |  | Duet (mid/small financials lane) | done |
| G-0531 | ARRY | Array Technologies, Inc. | electrical_equipment | 582 | 1,122 | no | 32,240K |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0532 | ~~VINP~~ | Vinci Compass Investments Ltd. | asset_managers_brokers | 582 | 218 | yes | 1,010K |  |  |  | Duet (mid/small financials lane) | done |
| G-0533 | ~~BHB~~ | BAR HARBOR BANKSHARES | banks | 579 | 197 | yes | 2,755K |  |  |  | Duet (mid/small financials lane) | done |
| G-0534 | OFRM | Once Upon a Farm, PBC | food_household | 578 | 311 | no | 7,277K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0535 | EVO | Evotec SE | pharma_biotech | 578 | 814 | no | 329K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0536 | AVR | Anteris Technologies Global Corp. | medical_devices | 577 | 2 | no | 5,769K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0537 | ~~ACNB~~ | ACNB CORP | banks | 576 | 165 | yes | 8,808K |  |  |  | Duet (mid/small financials lane) | done |
| G-0538 | BNED | Barnes & Noble Education, Inc. | retail | 576 | 1,737 | yes | 5,311K |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0539 | AGCC | Agencia Comercial Spirits Ltd. | business_services | 574 | 19 | yes | 1,406K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0540 | ZVRA | ZEVRA THERAPEUTICS, INC. | pharma_biotech | 573 | 148 | yes | 6,785K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0541 | ~~CBNK~~ | Capital Bancorp Inc | banks | 571 | 259 | yes | 2,579K |  |  |  | Duet (mid/small financials lane) | done |
| G-0542 | ETRA | Electra Therapeutics, Inc. | pharma_biotech | 570 |  | no | 5,930K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0543 | DMAC | DiaMedica Therapeutics Inc. | pharma_biotech | 564 | 7 | no | 2,997K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0544 | QDEL | QuidelOrtho Corp | pharma_biotech | 564 | 2,594 | no | 26,243K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0545 | ~~CARE~~ | Carter Bankshares, Inc. | banks | 564 | 260 | yes | 6,937K |  |  |  | Duet (mid/small financials lane) | done |
| G-0546 | MYGN | MYRIAD GENETICS INC | pharma_biotech | 561 | 805 | no | 5,081K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0547 | ~~YB~~ | Yuanbao Inc. | insurance | 560 | 743 | yes | 665K |  |  |  | Duet (mid/small financials lane) | done |
| G-0548 | ~~TCBX~~ | Third Coast Bancshares, Inc. | banks | 558 | 250 | yes | 4,350K |  |  |  | Duet (mid/small financials lane) | done |
| G-0549 | INDP | Indaptus Therapeutics, Inc. | pharma_biotech | 555 |  | no | 3,134K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0550 | YDES | YD Bio Ltd | healthcare_services | 554 | 1 | yes | 404K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0551 | ~~NCDL~~ | Nuveen Churchill Direct Lending Corp. | asset_managers_brokers | 550 | 183 | yes | 3,873K |  |  |  | Duet (mid/small financials lane) | done |
| G-0552 | IRD | Opus Genetics, Inc. | pharma_biotech | 549 | 8 | no | 11,998K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0553 | DBVT | DBV Technologies S.A. | pharma_biotech | 545 | 5 | no | 4,714K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0554 | AVBP | ArriVent BioPharma, Inc. | pharma_biotech | 544 | 5 | no | 12,829K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0555 | QUIT | ACHIEVE LIFE SCIENCES, INC. | pharma_biotech | 544 |  | no | 6,540K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0556 | ~~BSVN~~ | Bank7 Corp. | banks | 542 | 109 | yes | 1,905K |  |  |  | Duet (mid/small financials lane) | done |
| G-0557 | RMR | RMR GROUP INC. | business_services | 540 | 1,203 | yes | 2,477K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0558 | ~~FBIZ~~ | FIRST BUSINESS FINANCIAL SERVICES, INC. | banks | 539 | 180 | yes | 7,557K |  |  |  | Duet (mid/small financials lane) | done |
| G-0559 | ~~MSBI~~ | Midland States Bancorp, Inc. | banks | 537 | 334 | yes | 4,092K |  |  |  | Duet (mid/small financials lane) | done |
| G-0560 | ENTX | Entera Bio Ltd. | pharma_biotech | 535 | 0 | no | 1,454K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0561 | TKNO | Alpha Teknova, Inc. | pharma_biotech | 533 | 54 | no | 3,021K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0562 | ~~GCBC~~ | GREENE BANCORP, INC. | banks | 532 | 96 | yes | 731K |  |  |  | Duet (mid/small financials lane) | done |
| G-0563 | DSGN | Design Therapeutics, Inc. | pharma_biotech | 532 | 1 | no | 5,793K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0564 | ~~UNTY~~ | UNITY BANCORP INC /NJ/ | banks | 531 | 139 | yes | 3,458K |  |  |  | Duet (mid/small financials lane) | done |
| G-0565 | ~~BWB~~ | Bridgewater Bancshares Inc | banks | 523 | 169 | yes | 4,093K |  |  |  | Duet (mid/small financials lane) | done |
| G-0566 | MDXG | MIMEDX GROUP, INC. | medical_devices | 520 | 304 | no | 4,605K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0567 | FDMT | 4D Molecular Therapeutics, Inc. | pharma_biotech | 520 | 96 | no | 13,989K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0568 | XIFR | XPLR Infrastructure, LP | utilities | 518 | 1,219 | yes | 11,549K |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0569 | WVE | Wave Life Sciences, Inc. | pharma_biotech | 516 | 71 | no | 10,887K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0570 | KMDA | KAMADA LTD | pharma_biotech | 516 | 192 | yes | 823K |  |  |  | Duet | done (HC small lane, Watch $4.90) |
| G-0571 | PHOE | Phoenix Asia Holdings Ltd | building_construction | 514 | 7 | no | 58K |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0572 | AQST | Aquestive Therapeutics, Inc. | pharma_biotech | 513 | 49 | no | 9,930K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0573 | EOLS | Evolus, Inc. | pharma_biotech | 513 | 326 | no | 3,485K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0574 | ~~SUPV~~ | Grupo Supervielle S.A. | banks | 509 | 1,068 | no | 4,209K |  |  |  | Duet (mid/small financials lane) | done |
| G-0575 | MNPR | Monopar Therapeutics | pharma_biotech | 506 | 0 | no | 9,210K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0576 | ~~CIVB~~ | CIVISTA BANCSHARES, INC. | banks | 504 | 190 | yes | 3,795K |  |  |  | Duet (mid/small financials lane) | done |
| G-0577 | OCS | Oculis Holding AG | pharma_biotech | 504 |  | no | 5,844K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0578 | ~~BWFG~~ | Bankwell Financial Group, Inc. | banks | 502 | 129 | yes | 8,729K |  |  |  | Duet (mid/small financials lane) | done |
| G-0579 | IMMX | Immix Biopharma, Inc. | pharma_biotech | 501 |  | no | 10,815K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0580 | PACB | PACIFIC BIOSCIENCES OF CALIFORNIA, INC. | industrial_machinery | 499 | 162 | no | 12,341K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0581 | SI | SHOULDER INNOVATIONS, INC. | medical_devices | 497 | 64 | no | 5,324K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0582 | CERS | CERUS CORP | medical_devices | 495 | 252 | no | 4,137K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0583 | ~~SFST~~ | SOUTHERN FIRST BANCSHARES INC | banks | 493 | 139 | yes | 4,923K |  |  |  | Duet (mid/small financials lane) | done |
| G-0584 | FCEL | FUELCELL ENERGY INC | electrical_equipment | 491 | 152 | no | 60,173K |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0585 | CRMD | CorMedix Inc. | pharma_biotech | 490 | 413 | yes | 8,362K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0586 | FOSL | Fossil Group, Inc. | industrial_machinery | 489 | 994 | no | 11,946K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0587 | ANGO | ANGIODYNAMICS INC | medical_devices | 487 | 323 | no | 4,408K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0588 | ~~OPRT~~ | Oportun Financial Corp | banks | 486 | 421 | yes | 4,607K |  |  |  | Duet (mid/small financials lane) | done |
| G-0589 | ~~GLRE~~ | GREENLIGHT CAPITAL RE, LTD. | insurance | 486 | 661 | yes | 1,778K |  |  |  | Duet (mid/small financials lane) | done |
| G-0590 | ALEC | Alector, Inc. | pharma_biotech | 485 | 230 | yes | 9,478K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0591 | BRCB | Black Rock Coffee Bar, Inc. | restaurants_leisure | 485 | 239 | yes | 4,245K |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0592 | ~~KRNY~~ | Kearny Financial Corp. | banks | 483 | 180 | yes | 4,831K |  |  |  | Duet (mid/small financials lane) | done |
| G-0593 | CGEM | Cullinan Therapeutics, Inc. | pharma_biotech | 483 | 24 | no | 9,087K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0594 | OVID | Ovid Therapeutics Inc. | pharma_biotech | 480 | 1 | no | 5,012K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0595 | PHAT | Phathom Pharmaceuticals, Inc. | pharma_biotech | 476 | 275 | no | 5,678K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0596 | EVH | Evolent Health, Inc. | business_services | 473 | 2,343 | no | 7,280K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0597 | VALN | Valneva SE | pharma_biotech | 472 | 56 | no | 66K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0598 | LYEL | Lyell Immunopharma, Inc. | pharma_biotech | 470 | 0 | no | 3,948K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0599 | ~~NPB~~ | NORTHPOINTE BANCSHARES INC | banks | 469 | 249 | yes | 3,931K |  |  |  | Duet (mid/small financials lane) | done |
| G-0600 | ASMB | ASSEMBLY BIOSCIENCES, INC. | pharma_biotech | 468 | 67 | no | 4,998K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0601 | LWLG | Lightwave Logic, Inc. | materials | 467 | 0 | no | 8,898K | yes |  |  | Duet tech large | done: Too hard |
| G-0602 | SVA | SINOVAC BIOTECH LTD | pharma_biotech | 465 | 403 | no | 0K |  |  | thin trading ~$0K/day | Duet | done (HC small lane, Too hard) |
| G-0603 | ~~PDLB~~ | Ponce Financial Group, Inc. | banks | 465 | 128 | yes | 2,504K |  |  |  | Duet (mid/small financials lane) | done |
| G-0604 | CHSCL | CHS INC | business_services | 465 | 11,401 | no | 2,431K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0605 | PROK | PROKIDNEY CORP. | pharma_biotech | 463 | 1 | no | 2,350K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0606 | RMNI | Rimini Street, Inc. | business_services | 462 | 439 | yes | 3,281K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0607 | ~~CBAN~~ | COLONY BANKCORP INC | banks | 461 | 208 | yes | 6,243K |  |  |  | Duet (mid/small financials lane) | done |
| G-0608 | ~~COFS~~ | CHOICEONE FINANCIAL SERVICES INC | banks | 460 | 172 | yes | 2,544K |  |  |  | Duet (mid/small financials lane) | done |
| G-0609 | ~~NRIM~~ | NORTHRIM BANCORP INC | banks | 459 | 215 | yes | 4,074K |  |  |  | Duet (mid/small financials lane) | done |
| G-0610 | MAGN | Magnera Corp | materials | 457 | 3,296 | no | 4,920K |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0611 | ~~BSRR~~ | SIERRA BANCORP | banks | 454 | 157 | yes | 2,532K |  |  |  | Duet (mid/small financials lane) | done |
| G-0612 | RZLT | Rezolute, Inc. | pharma_biotech | 448 |  | no | 8,252K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0613 | OBT | Orange County Bancorp, Inc. /DE/ | banks | 448 | 128 | yes | 1,799K |  |  |  | Duet | done (HC small lane, Watch $21.87) |
| G-0614 | ALMS | ALUMIS INC. | pharma_biotech | 445 | 7 | no | 8,715K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0615 | PBAM | Private Bancorp of America, Inc. | banks | 444 | 105 | yes | 7,808K |  |  |  | Duet | done (HC small lane, Watch $48.43) |
| G-0616 | CTMX | CytomX Therapeutics, Inc. | pharma_biotech | 444 | 14 | no | 6,739K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0617 | PEPG | PepGen Inc. | pharma_biotech | 439 |  | no | 9,710K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0618 | ASPI | ASP Isotopes Inc. | materials | 439 | 31 | no | 15,774K |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0619 | RGNX | REGENXBIO Inc. | pharma_biotech | 438 | 154 | no | 8,247K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0620 | HBCP | HOME BANCORP, INC. | banks | 437 | 154 | yes | 4,393K |  |  |  | Duet | done (HC small lane, Watch $39.64) |
| G-0621 | MASS | 908 Devices Inc. | industrial_machinery | 437 | 66 | no | 3,463K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0622 | MFI | mF International Ltd | it_services | 436 | 4 | no | 14K |  |  | thin trading ~$14K/day | Duet tech large | done: Too hard |
| G-0623 | ASPE | Aspen Neuroscience, Inc. | pharma_biotech | 435 |  | no | 4,618K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0624 | BTGO | BITGO HOLDINGS, INC. | banks | 433 | 17,180 | no | 6,754K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0625 | DNA | Ginkgo Bioworks Holdings, Inc. | pharma_biotech | 433 | 101 | no | 11,362K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0626 | CZNC | CITIZENS & NORTHERN CORP | banks | 431 | 152 | yes | 1,806K |  |  |  | Duet | done (HC small lane, Watch $11.88) |
| G-0627 | GOTU | Gaotu Techedu Inc. | business_services | 430 | 1,031 | no | 907K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0628 | CTEV | Claritev Corp | business_services | 430 | 1,018 | no | 3,254K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0629 | FMAO | FARMERS & MERCHANTS BANCORP INC | banks | 428 | 134 | yes | 1,865K |  |  |  | Duet | done (HC small lane, Watch $18.30) |
| G-0630 | QVCG | QVC Group, Inc. | retail | 428 | 8,083 | yes | 5,005K |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0631 | PBFS | Pioneer Bancorp, Inc./MD | banks | 427 | 107 | yes | 382K |  |  |  | Duet | done (HC small lane, Rejected: ROE about 6%) |
| G-0632 | SPRY | ARS Pharmaceuticals, Inc. | pharma_biotech | 426 | 122 | no | 6,189K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0633 | TLWR | Talawar Tx Inc. | pharma_biotech | 424 |  | no | 471K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0634 | ITIC | INVESTORS TITLE CO | insurance | 424 | 302 | yes | 7,167K |  |  |  | Duet | done (HC small lane, Watch $141.26) |
| G-0635 | GYRE | GYRE THERAPEUTICS, INC. | pharma_biotech | 422 | 131 | no | 1,824K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0636 | CSHR | CoinShares PLC | asset_managers_brokers | 421 | 63 | yes | 3,807K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0637 | STTK | Shattuck Labs, Inc. | pharma_biotech | 421 | 1 | no | 6,385K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0638 | ARVN | ARVINAS, INC. | pharma_biotech | 420 | 275 | no | 7,371K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0639 | AVTX | Avalo Therapeutics, Inc. | pharma_biotech | 420 | 0 | no | 12,867K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0640 | EMBC | Embecta Corp. | medical_devices | 419 | 1,070 | yes | 10,929K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0641 | TECX | Tectonic Therapeutic, Inc. | pharma_biotech | 419 |  | no | 4,186K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0642 | WTBA | WEST BANCORPORATION INC | banks | 418 | 107 | yes | 1,954K |  |  |  | Duet | done (HC small lane, Watch $12.33) |
| G-0643 | GBC | GEORGIA BANKING CO INC | banks | 413 | 71 | yes | 6,002K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0644 | ZOAR | Zoar Ltd | pharma_biotech | 412 |  |  | 71K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0645 | EVEX | Eve Holding, Inc. | aerospace_defense | 409 |  | no | 1,685K | yes |  |  | Duet tech large | done: Too hard |
| G-0646 | CBK | Commercial Bancgroup, Inc. | banks | 408 | 96 | yes | 1,219K |  |  |  | Duet | done (HC small lane, Watch $19.25) |
| G-0647 | GLAD | GLADSTONE CAPITAL CORP | asset_managers_brokers | 403 | 100 | yes | 2,547K |  |  |  | Duet (mid/small financials lane) | claimed |
| G-0647 | GLAD | GLADSTONE CAPITAL CORP | asset_managers_brokers | 403 | 100 | yes | 2,547K |  |  |  | Duet | claimed (HC small lane) |
| G-0648 | BWAY | Brainsway Ltd. | medical_devices | 401 | 33 | yes | 1,110K |  |  |  | Duet | done (HC small lane, Watch $4.47) |
| G-0649 | PSNY | Polestar Automotive Holding UK PLC | autos | 399 | 1,360 | no | 1,626K |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0650 | BLSM | BlossomHill Therapeutics, Inc. | pharma_biotech | 397 |  | no | 4,567K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0651 | PBYI | PUMA BIOTECHNOLOGY, INC. | pharma_biotech | 394 | 232 | yes | 3,113K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0652 | CRNC | Cerence Inc. | software | 394 | 325 | no | 6,588K |  |  |  | Duet tech large | done: Too hard |
| G-0653 | WYFI | WhiteFiber, Inc. | banks | 391 | 98 | no | 15,589K |  |  |  | Duet (mid/small financials lane) | claimed |
| G-0653 | WYFI | WhiteFiber, Inc. | banks | 391 | 98 | no | 15,589K |  |  |  | Duet | claimed (HC small lane) |
| G-0654 | SLTE | Fulcrum Therapeutics, Inc. | pharma_biotech | 389 | 76 | no | 1,266K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0655 | CCCC | C4 Therapeutics, Inc. | pharma_biotech | 389 | 32 | no | 11,034K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0656 | NNE | Nano Nuclear Energy Inc. | utilities | 387 | 1 | no | 20,555K |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0657 | PRTA | PROTHENA CORP PUBLIC LTD CO | pharma_biotech | 385 | 53 | no | 3,213K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0658 | MPLT | MapLight Therapeutics, Inc. | pharma_biotech | 385 |  | no | 2,712K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0659 | BLDP | Ballard Power Systems Inc. | electrical_equipment | 382 | 96 | no | 3,375K |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0660 | VALU | VALUE LINE INC | asset_managers_brokers | 381 | 32 | yes | 154K |  |  |  | Duet (mid/small financials lane) | claimed |
| G-0661 | AVBC | Avidia Bancorp, Inc. | banks | 381 | 117 | yes | 3,066K |  |  |  | Duet (mid/small financials lane) | claimed |
| G-0662 | NGNE | Neurogene Inc. | pharma_biotech | 381 | 1 | no | 8,466K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0663 | BMRC | Bank of Marin Bancorp | banks | 378 | 63 | no | 3,188K |  |  |  | Duet (mid/small financials lane) | claimed |
| G-0664 | FCBM | First Carolina Financial Services, Inc. | banks | 377 | 191 | yes | 1,817K |  |  |  | Duet (mid/small financials lane) | claimed |
| G-0660 | VALU | VALUE LINE INC | asset_managers_brokers | 381 | 32 | yes | 154K |  |  |  | Duet | claimed (HC small lane) |
| G-0661 | AVBC | Avidia Bancorp, Inc. | banks | 381 | 117 | yes | 3,066K |  |  |  | Duet | claimed (HC small lane) |
| G-0662 | NGNE | Neurogene Inc. | pharma_biotech | 381 | 1 | no | 8,466K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0663 | BMRC | Bank of Marin Bancorp | banks | 378 | 63 | no | 3,188K |  |  |  | Duet | claimed (HC small lane) |
| G-0664 | FCBM | First Carolina Financial Services, Inc. | banks | 377 | 191 | yes | 1,817K |  |  |  | Duet | claimed (HC small lane) |
| G-0665 | CTNM | Contineum Therapeutics, Inc. | pharma_biotech | 376 | 46 | no | 3,056K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0666 | MTLS | MATERIALISE NV | software | 373 | 321 | yes | 405K |  |  |  | Duet tech large | done: Too hard |
| G-0667 | LAW | CS Disco, Inc. | software | 370 | 172 | no | 2,407K |  |  |  | Duet tech large | done: Too hard |
| G-0668 | STLN | Starling Oncology, Inc. | healthcare_services | 370 | 620 | no | 10,832K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0669 | CCAP | Crescent Capital BDC, Inc. | asset_managers_brokers | 367 | 152 | no | 2,439K |  |  |  | Duet (mid/small financials lane) | claimed |
| G-0670 | ZKH | ZKH Group Ltd | retail | 365 | 1,477 | yes | 463K |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0671 | RBB | RBB Bancorp | banks | 362 | 136 | yes | 2,162K |  |  |  | Duet (mid/small financials lane) | claimed |
| G-0669 | CCAP | Crescent Capital BDC, Inc. | asset_managers_brokers | 367 | 152 | no | 2,439K |  |  |  | Duet | claimed (HC small lane) |
| G-0670 | ZKH | ZKH Group Ltd | retail | 365 | 1,477 | yes | 463K |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0671 | RBB | RBB Bancorp | banks | 362 | 136 | yes | 2,162K |  |  |  | Duet | claimed (HC small lane) |
| G-0672 | JXG | JX Luxventure Group Inc. | business_services | 360 | 161 | no | 99K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0673 | WDH | Waterdrop Inc. | insurance | 359 | 813 | yes | 247K |  |  |  | Duet (mid/small financials lane) | claimed |
| G-0674 | PLBC | PLUMAS BANCORP | banks | 356 | 115 | yes | 7,233K |  |  |  | Duet (mid/small financials lane) | claimed |
| G-0675 | CV | CapsoVision, Inc | medical_devices | 355 | 14 | no | 961K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0676 | TMCI | TREACE MEDICAL CONCEPTS, INC. | medical_devices | 355 | 203 | no | 3,041K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0677 | NECB | NorthEast Community Bancorp, Inc./MD/ | banks | 355 | 103 | yes | 1,934K |  |  |  | Duet (mid/small financials lane) | claimed |
| G-0678 | RLMD | RELMADA THERAPEUTICS, INC. | pharma_biotech | 353 |  | no | 5,829K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0679 | FNLC | First Bancorp, Inc /ME/ | banks | 352 | 104 | yes | 1,061K |  |  |  | Duet (mid/small financials lane) | claimed |
| G-0680 | VMD | VIEMED HEALTHCARE, INC. | healthcare_services | 352 | 309 | yes | 1,857K |  |  |  | Duet | done (HC small lane, Watch $3.72) |
| G-0681 | CVEO | Civeo Corp | restaurants_leisure | 352 | 707 | no | 2,652K |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0682 | PPHC | Public Policy Holding Company, Inc. | business_services | 349 | 158 | no | 1,618K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0683 | NACB | National Capital Bancorp, Inc. | banks | 349 |  |  | 388K | yes |  |  | Duet tech large | done: Too hard |
| G-0684 | PCB | PCB BANCORP | banks | 348 | 122 | yes | 1,491K |  |  |  | Duet (mid/small financials lane) | claimed |
| G-0685 | AVBH | Avidbank Holdings, Inc. | banks | 347 | 115 | yes | 2,230K |  |  |  | Duet (mid/small financials lane) | claimed |
| G-0686 | BRUN | Boost Run Inc. | it_services | 347 |  | no | 15,603K | yes |  |  | Duet tech large | done: Too hard |
| G-0687 | NOAH | NOAH HOLDINGS LTD | asset_managers_brokers | 347 | 184 | yes | 2,234K |  |  |  | Duet (mid/small financials lane) | claimed |
| G-0688 | EVMN | Evommune, Inc. | pharma_biotech | 344 | 7 | no | 3,117K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0689 | EGG | ENIGMATIG LTD | business_services | 344 | 1 | no | 6,020K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0690 | ASUR | ASURE SOFTWARE INC | it_services | 342 | 166 | no | 2,836K |  |  |  | Duet tech large | done: Too hard |
| G-0691 | CZFS | CITIZENS FINANCIAL SERVICES INC | banks | 342 | 121 | yes | 1,875K |  |  |  | Duet (mid/small financials lane) | claimed |
| G-0692 | BRBI | BRBI BR Partners S.A. | banks | 337 | 311 | yes | 29K |  |  | thin trading ~$29K/day | Duet (mid/small financials lane) | claimed |
| G-0693 | FDBC | FIDELITY D & D BANCORP INC | banks | 337 | 103 | yes | 838K |  |  |  | Duet (mid/small financials lane) | claimed |
| G-0694 | ISTR | Investar Holding Corp | banks | 336 | 132 | yes | 3,067K |  |  |  | Duet (mid/small financials lane) | claimed |
| G-0695 | CASK | SEMPREON, INC | business_services | 335 | 487 | no | 3,163K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0696 | CBNA | CHAIN BRIDGE BANCORP INC | banks | 334 | 75 | yes | 2,684K |  |  |  | Duet (mid/small financials lane) | claimed |
| G-0697 | IPSC | Century Therapeutics, Inc. | pharma_biotech | 333 | 178 | no | 1,531K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0698 | ZJYL | Jin Medical International Ltd. | medical_devices | 333 | 207 | yes | 246K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0699 | QNC | Quantum eMotion Corp | software | 330 | 0 | no | 5,810K | yes |  |  | Duet tech large | done: Too hard |
| G-0700 | FRPH | FRP HOLDINGS, INC. | real_estate | 328 | 44 | no | 2,345K |  |  |  | Duet (mid/small financials lane) | claimed |
| G-0701 | PRLD | Prelude Therapeutics Inc | pharma_biotech | 328 | 22 | no | 2,445K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0702 | PKBK | PARKE BANCORP, INC. | banks | 328 | 94 | yes | 1,454K |  |  |  | Duet (mid/small financials lane) | claimed |
| G-0703 | BALY | Bally's Corp | restaurants_leisure | 328 | 3,196 | no | 698K |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0704 | CHMG | CHEMUNG FINANCIAL CORP | banks | 328 | 124 | yes | 2,926K |  |  |  | Duet | done: Watch, buy $42.53 (Duet HC large lane) |
| G-0705 | NWFL | NORWOOD FINANCIAL CORP | banks | 328 | 111 | yes | 2,349K |  |  |  | Duet | done: Watch, buy $19.54 (Duet HC large lane) |
| G-0706 | SHOE | SHOE STATION GROUP INC | retail | 327 | 1,089 | no | 14,166K |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0707 | DRUG | BRIGHT MINDS BIOSCIENCES INC. | pharma_biotech | 326 |  | no | 6,792K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0708 | ZH | Zhihu Inc. | business_services | 324 | 548 | no | 1,067K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0709 | TJGC | TJGC GROUP Ltd | media_entertainment | 322 | 7 | no | 3,111K |  |  |  | Duet tech large | done: Too hard |
| G-0710 | TSBK | TIMBERLAND BANCORP INC | banks | 320 | 87 | yes | 1,718K |  |  |  | Duet | done: Watch, buy $29.40 (Duet HC large lane) |
| G-0711 | KYTX | Kyverna Therapeutics, Inc. | pharma_biotech | 319 |  | no | 6,872K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0712 | SMTI | Sanara MedTech Inc. | medical_devices | 318 | 112 | no | 1,217K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0713 | ABTC | American Bitcoin Corp. | banks | 318 | 271 | no | 7,841K |  |  |  | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0714 | CD | Chaince Digital Holdings Inc. | banks | 316 | 1,002 | no | 3,518K |  |  |  | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0715 | VNDA | Vanda Pharmaceuticals Inc. | pharma_biotech | 315 | 229 | no | 19,549K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0716 | POWW | Outdoor Holding Co | business_services | 315 | 55 | yes | 3,605K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0717 | FRST | Primis Financial Corp. | banks | 315 | 232 | yes | 2,122K |  |  |  | Duet | done: Too hard, losses 2023-24 (Duet HC large lane) |
| G-0718 | MTC | MMTEC, INC. | asset_managers_brokers | 315 | 1 | no | 105K | yes |  |  | Duet tech large | done: Too hard |
| G-0719 | QTTB | Q32 Bio Inc. | pharma_biotech | 312 | 54 | yes | 5,384K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0720 | RPAY | Repay Holdings Corp | payments | 312 | 421 | no | 2,422K |  |  |  | Duet tech large | done: Too hard |
| G-0721 | ALOY | REALLOYS INC. | materials | 312 | 3 | no | 6,645K |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0722 | HCKT | HACKETT GROUP, INC. | business_services | 312 | 284 | yes | 2,973K |  |  |  | Duet | done (HC small lane, Watch $3.09) |
| G-0723 | SUJA | SUJA LIFE, INC. | beverages | 311 | 357 | no | 1,218K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0724 | USCB | USCB FINANCIAL HOLDINGS, INC. | banks | 310 | 99 | yes | 2,170K |  |  |  | Duet | done: Watch, buy $12.48 (Duet HC large lane) |
| G-0725 | ANNX | Annexon, Inc. | pharma_biotech | 310 |  | no | 22,078K | yes |  |  | Duet | done (HC small lane, Too hard) |
| G-0726 | NPCE | NeuroPace Inc | medical_devices | 309 | 95 | no | 3,299K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0727 | NAUT | Nautilus Biotechnology, Inc. | industrial_machinery | 309 | 0 | no | 6,395K | yes |  |  | Duet tech large | done: Too hard |
| G-0728 | RXST | RxSight, Inc. | medical_devices | 309 | 122 | no | 6,002K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0729 | JLHL | Julong Holding Ltd | business_services | 308 | 21 | yes | 10,248K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0730 | VCRE | Vicore Pharma Holding AB | pharma_biotech | 307 | 0 | no | 46K | yes |  | thin trading ~$46K/day | Duet | done (HC small lane, Too hard) |
| G-0731 | PLX | Protalix BioTherapeutics, Inc. | pharma_biotech | 306 | 87 | yes | 4,363K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0732 | FRD | FRIEDMAN INDUSTRIES INC | materials | 306 | 886 | yes | 1,579K |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-0733 | BRBS | BLUE RIDGE BANKSHARES, INC. | banks | 305 | 79 | no | 965K |  |  |  | Duet | done: Too hard, losses 2023-24 (Duet HC large lane) |
| G-0734 | AVIR | Atea Pharmaceuticals, Inc. | pharma_biotech | 305 | 217 | no | 1,441K |  |  |  | Duet | done (HC small lane, Too hard) |
| G-0735 | SMRT | SmartRent, Inc. | it_services | 305 | 157 | no | 2,593K |  |  |  | Duet tech large | done: Too hard |
| G-0736 | CFFI | C & F FINANCIAL CORP | banks | 301 | 151 | yes | 3,387K |  |  |  | Duet | done: Watch, buy $62.21 (Duet HC large lane) |
| G-0737 | FSBW | FS Bancorp, Inc. | banks | 301 | 159 | yes | 1,657K |  |  |  | Duet | done: Watch, buy $28.60 (Duet HC large lane) |
| G-0738 | INFU | InfuSystem Holdings, Inc | medical_devices | 301 | 144 | yes | 2,420K |  |  |  | Duet | done (HC small lane, Watch $3.80) |
| G-0739 | SNDL | SNDL Inc. | pharma_biotech | 299 | 639 | no | 1,774K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0740 | TWI | TITAN INTERNATIONAL INC | materials | 299 | 1,737 | no | 3,079K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-0741 | III | Information Services Group Inc. | business_services | 299 | 252 | yes | 1,778K |  | pass | insiders 20% | Duet | done: Watch buy 2.07 |
| G-0742 | ALIT | Alight, Inc. / Delaware | business_services | 299 | 2,201 | no | 7,019K |  |  | losing money | Duet | done: Too hard (heavy debt after a $3.2B write-down) |
| G-0743 | GBLI | Global Indemnity Group, LLC | insurance | 297 | 455 | yes | 190K |  | pass | insiders 36% | Duet | done |
| G-0744 | OPTX | SYNTEC OPTICS HOLDINGS, INC. | industrial_machinery | 296 | 31 | no | 3,647K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-0745 | AOMC | ODYSSEY MARINE EXPLORATION INC | transportation | 296 | 3 | no | 430K |  |  | losing money | Duet | done: Too hard (losing money, negative equity, merger just closed) |
| G-0746 | CSIQ | Canadian Solar Inc. | electrical_equipment | 295 | 4,917 | no | 20,425K |  |  | losing money | Duet | done: Too hard |
| G-0747 | NODK | NI Holdings, Inc. | insurance | 294 | 258 | yes | 378K |  | pass | insiders 7% | Duet | done |
| G-0748 | COSO | CoastalSouth Bancshares, Inc. | banks | 294 | 136 | yes | 1,599K |  | pass | insiders 16% | Duet | done |
| G-0749 | WSBF | Waterstone Financial, Inc. | banks | 292 | 149 | yes | 1,863K |  | pass | buybacks -7%/yr; insiders 8% | Duet | done |
| G-0750 | LRMR | Larimar Therapeutics, Inc. | pharma_biotech | 292 |  | no | 4,131K | yes |  |  | Duet tech large | done: Too hard |
| G-0751 | MRAM | EVERSPIN TECHNOLOGIES INC. | semiconductors | 292 | 69 | no | 6,062K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-0752 | ORN | Orion Group Holdings Inc | building_construction | 291 | 929 | yes | 2,969K |  | pass | insiders 10% | Duet | done: Too hard |
| G-0753 | SABS | SAB Biotherapeutics, Inc. | pharma_biotech | 291 | 0 | no | 2,649K | yes |  |  | Duet tech large | done: Too hard |
| G-0754 | BCML | BayCom Corp | banks | 290 | 98 | yes | 2,867K |  | pass | buybacks -6%/yr; insiders 9% | Duet | done |
| G-0755 | KINS | KINGSTONE COMPANIES, INC. | insurance | 290 | 250 | yes | 2,610K |  | pass | insiders 20% | Duet | done |
| G-0756 | ADV | Advantage Solutions Inc. | business_services | 289 | 3,767 | no | 2,478K |  |  | losing money | Duet | done: Too hard (heavy debt, losses from write-downs) |
| G-0757 | AFRI | Forafric Global PLC | food_household | 289 | 177 | no | 745K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0758 | EBS | Emergent BioSolutions Inc. | pharma_biotech | 288 | 651 | no | 4,986K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0759 | PSBD | Palmer Square Capital BDC Inc. | asset_managers_brokers | 288 | 109 | no | 1,983K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0760 | UCFI | CN Healthy Food Tech Group Corp. | food_household | 288 | 25 | yes |  |  | fail | dilution 100%/yr; insiders 2% | Duet | done (HC small lane, Too hard) |
| G-0761 | FRAF | FRANKLIN FINANCIAL SERVICES CORP /PA/ | banks | 287 | 97 | yes | 5,369K |  | pass | insiders 7% | Duet | done |
| G-0762 | IMSR | Terrestrial Energy Inc. /DE/ | industrial_machinery | 287 | 0 | no | 6,581K | yes |  |  | Duet tech large | done: Too hard |
| G-0763 | TROX | Tronox Holdings plc | materials | 287 | 3,185 | no | 6,326K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-0765 | JMSB | John Marshall Bancorp, Inc. | banks | 283 | 70 | yes | 2,850K |  | pass | insiders 18% | Duet | done |
| G-0764 | CDNL | Cardinal Infrastructure Group Inc. | building_construction | 285 | 742 | yes | 7,773K |  | pass | insiders 22%; data gaps: only 3 annual years | Duet | done: Too hard |
| G-0766 | PMA | PMA Graphene Technology Group Inc. | building_construction | 282 | 254 | no | 15K |  |  | losing money; thin trading ~$15K/day | Duet | done: Too hard |
| G-0767 | HWBK | HAWTHORN BANCSHARES, INC. | banks | 282 | 87 | yes | 2,449K |  | pass | insiders 26% | Duet | done |
| G-0768 | XFOR | X4 Pharmaceuticals, Inc | pharma_biotech | 281 | 17 | no | 2,020K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0769 | EIKN | Eikon Therapeutics, Inc. | pharma_biotech | 280 |  | no | 1,801K | yes |  |  | Duet tech large | done: Too hard |
| G-0770 | OCGN | Ocugen, Inc. | pharma_biotech | 280 | 5 | no | 13,906K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0771 | NEWT | NewtekOne, Inc. | banks | 278 | 312 | yes | 3,191K |  | pass | insiders 6% | Duet | done |
| G-0772 | VOXR | VOX ROYALTY CORP. | materials | 278 | 35 | yes | 2,352K |  | fail | dilution 10%/yr; insiders 25% | Duet | done (consumer large lane, 2026-12-23) |
| G-0773 | GASS | StealthGas Inc. | transportation | 278 | 165 | yes | 1,240K |  | pass | insiders 15% | Duet | done: Too hard |
| G-0774 | ALT | Altimmune, Inc. | pharma_biotech | 275 | 0 | no | 6,980K | yes |  |  | Duet tech large | done: Too hard |
| G-0775 | CLNE | Clean Energy Fuels Corp. | utilities | 275 | 449 | no | 2,990K |  |  | losing money | Duet | done: Too hard |
| G-0776 | MYFW | First Western Financial Inc | banks | 274 | 111 | yes | 926K |  | pass | insiders 15% | Duet | done |
| G-0777 | MEC | Mayville Engineering Company, Inc. | industrial_machinery | 273 | 612 | no | 6,940K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-0778 | PESI | PERMA FIX ENVIRONMENTAL SERVICES INC | business_services | 273 | 58 | no | 2,825K |  |  | losing money | Duet | done: Too hard (losing money, shares up ~12%/yr) |
| G-0779 | AGEN | AGENUS INC | pharma_biotech | 273 | 134 | yes | 4,607K |  | fail | dilution 28%/yr; insiders 2% | Duet | done (HC small lane, Too hard) |
| G-0782 | FCCO | FIRST COMMUNITY CORP /SC/ | banks | 269 | 95 | yes | 1,470K |  | pass | insiders 8% | Duet | done |
| G-0780 | ELLO | Ellomay Capital Ltd. | utilities | 273 | 52 | yes | 58K |  | pass | insiders 2%; data gaps: EUR | Duet | done: Too hard |
| G-0781 | FVRR | Fiverr International Ltd. | business_services | 269 | 414 | yes | 5,532K |  | pass | insiders 14% | Duet | done: Too hard |
| G-0783 | AGMB | AgomAb Therapeutics NV | pharma_biotech | 268 |  | no | 1,220K | yes |  |  | Duet tech large | done: Too hard |
| G-0784 | SLI | STANDARD LITHIUM LTD. | materials | 268 |  | no | 2,123K | yes |  |  | Duet tech large | done: Too hard |
| G-0785 | BPRN | Princeton Bancorp, Inc. | banks | 266 | 87 | yes | 1,990K |  | pass | insiders 27% | Duet | done |
| G-0786 | SSII | SS Innovations International, Inc. | medical_devices | 266 | 46 | no | 148K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0787 | FVCB | FVCBankcorp, Inc. | banks | 266 | 76 | yes | 1,068K |  | pass | insiders 24% | Duet | done |
| G-0788 | ULBI | ULTRALIFE CORP | tech_hardware | 265 | 192 | no | 1,972K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-0789 | ADUR | ADURO CLEAN TECHNOLOGIES INC. | materials | 264 | 0 | no | 1,593K | yes |  |  | Duet tech large | done: Too hard |
| G-0790 | MEI | METHODE ELECTRONICS INC | tech_hardware | 264 | 1,065 | no | 14,073K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-0791 | RNGR | Ranger Energy Services, Inc. | energy | 264 | 649 | yes | 2,812K |  | pass | insiders 7% | Duet | done: Watch buy 4.11 |
| G-0792 | AUTL | Autolus Therapeutics plc | pharma_biotech | 264 | 16 | no | 3,057K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0793 | CION | CION Investment Corp | asset_managers_brokers | 264 | 201 | no | 2,922K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0794 | ROMA | Roma Green Finance Ltd | business_services | 263 | 1 | no | 98K |  |  | losing money | Duet | done: Too hard (tiny revenue, heavy dilution, thin trading) |
| G-0795 | WRN | Western Copper & Gold Corp | materials | 262 |  | no | 1,604K | yes |  |  | Duet tech large | done: Too hard |
| G-0796 | AUNA | AUNA S.A. | healthcare_services | 262 | 1,421 | no | 662K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0797 | CAMP | Camp4 Therapeutics Corp | pharma_biotech | 262 | 5 | no | 2,537K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0798 | VABK | Virginia National Bankshares Corp | banks | 262 | 66 | yes | 711K |  | pass | insiders 16% | Duet | done |
| G-0799 | FIRY | Firy Inc. | it_services | 261 | 123 | no | 3,800K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-0800 | INO | INOVIO PHARMACEUTICALS, INC. | pharma_biotech | 261 | 1 | no | 8,175K | yes |  |  | Duet tech large | done: Too hard |
| G-0801 | CMTV | COMMUNITY BANCORP /VT | banks | 261 | 53 | yes | 940K |  | pass | insiders 15% | Duet | done |
| G-0803 | RWAY | Runway Growth Finance Corp. | asset_managers_brokers | 259 | 136 | yes | 2,541K |  | pass | buybacks -4%/yr; insiders 6% | Duet | done |
| G-0802 | PPIH | Perma-Pipe International Holdings, Inc. | industrial_machinery | 260 | 236 | yes | 2,962K |  | pass | insiders 14% | Duet | done: Too hard |
| G-0804 | ACU | ACME UNITED CORP | industrial_machinery | 259 | 221 | yes | 1,907K |  | pass | insiders 12% | Duet | done: Watch buy 15.91 |
| G-0805 | LXEO | Lexeo Therapeutics, Inc. | pharma_biotech | 258 |  | no | 6,996K | yes |  |  | Duet tech large | done: Too hard |
| G-0806 | PACK | Ranpak Holdings Corp. | materials | 258 | 420 | no | 1,571K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-0807 | ACB | AURORA CANNABIS INC | pharma_biotech | 257 | 209 | no | 2,517K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0808 | QNBC | QNB CORP. | banks | 257 | 46 | no | 7,410K |  |  | losing money | Duet | done: Watch, buy $25.25 (Duet HC large lane) |
| G-0809 | ENTA | ENANTA PHARMACEUTICALS INC | pharma_biotech | 257 | 63 | no | 2,880K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0810 | ALLO | Allogene Therapeutics, Inc. | pharma_biotech | 255 | 5 | no | 6,994K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0811 | LCNB | LCNB CORP | banks | 254 | 98 | yes | 786K |  | pass | insiders 14% | Duet | done |
| G-0812 | MVBF | MVB FINANCIAL CORP | banks | 254 | 167 | yes | 1,672K |  | pass | insiders 18% | Duet | done |
| G-0813 | EVI | EVI INDUSTRIES, INC. | business_services | 254 | 512 | yes | 1,508K |  | pass | insiders 27% | Duet | done: Watch buy 4.00 |
| G-0814 | TLRY | Tilray Brands, Inc. | pharma_biotech | 254 | 982 | no | 8,809K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0815 | PYXS | Pyxis Oncology, Inc. | pharma_biotech | 254 | 16 | no | 3,793K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0816 | BRAI | Braiin Ltd | it_services | 253 |  | no | 3,378K | yes |  |  | Duet | done: Too hard (loss-making with no revenue, price collapse) |
| G-0817 | ISBA | ISABELLA BANK CORP | banks | 253 | 89 | yes | 988K |  | pass | insiders 7% | Duet | done |
| G-0818 | TVE | Tennessee Valley Authority | utilities | 253 |  | no | 266K | yes |  |  | Duet tech large | excluded: not common stock |
| G-0819 | OFIX | Orthofix Medical Inc. | medical_devices | 252 | 836 | no | 3,512K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0820 | SMHI | SEACOR Marine Holdings Inc. | transportation | 252 | 208 | no | 4,066K |  |  | losing money | Duet | done: Too hard (pending all-cash takeover) |
| G-0821 | NARA | Narragansett Bancorp, Inc. | banks | 251 | 143 | yes | 1,661K |  | pass | insiders 0%; data gaps: only 2 annual years; no 3m insider change given | Duet | done |
| G-0822 | ALTI | AlTi Global, Inc. | asset_managers_brokers | 251 | 277 | no | 445K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0823 | BNTC | Benitec Biopharma Inc. | pharma_biotech | 251 | 0 | no | 1,791K | yes |  |  | Duet tech large | done: Too hard |
| G-0824 | HQI | HireQuest, Inc. | business_services | 251 | 30 | yes | 647K |  | pass | insiders 44% | Duet | done: Too hard |
| G-0825 | OVLY | Oak Valley Bancorp | banks | 250 | 84 | yes | 616K |  | pass | insiders 22% | Duet | done |
| G-0826 | CDZI | CADIZ INC | utilities | 250 | 10 | no | 2,454K |  |  | losing money | Duet | done: Too hard |
| G-0827 | NOA | North American Construction Group Ltd. | energy | 250 | 1,013 | no | 1,419K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-0828 | BCBP | BCB BANCORP INC | banks | 249 | 102 | no | 3,417K |  |  | losing money | Duet | done: Too hard, large loss (Duet HC large lane) |
| G-0829 | FUNC | FIRST UNITED CORP/MD/ | banks | 249 | 96 | yes | 691K |  | pass | insiders 10% | Duet | done |
| G-0830 | GALT | GALECTIN THERAPEUTICS INC | pharma_biotech | 249 |  | no | 631K | yes |  |  | Duet tech large | done: Too hard |
| G-0831 | LFCR | LIFECORE BIOMEDICAL, INC. \DE\ | pharma_biotech | 249 | 119 | no | 1,490K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0832 | ASLE | AerSale Corp | business_services | 248 | 324 | no | 1,734K |  |  | losing money | Duet | done: Too hard (back to a loss, thin returns on its assets) |
| G-0833 | EDIT | Editas Medicine, Inc. | pharma_biotech | 247 | 50 | no | 5,621K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0834 | NGEN | NERVGEN PHARMA CORP. | pharma_biotech | 245 |  | no | 2,735K | yes |  |  | Duet tech large | done: Too hard |
| G-0835 | ENHA | Enhanced Group Inc. | restaurants_leisure | 245 |  | yes | 335K | yes | fail | buybacks -18%/yr; insiders 19% | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-0836 | RGCO | RGC RESOURCES INC | utilities | 245 | 108 | yes | 570K |  | pass | insiders 22% | Duet | done: Watch buy 9.81 |
| G-0837 | PROF | Profound Medical Corp. | medical_devices | 244 | 24 | no | 1,100K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0838 | TMQ | Trilogy Metals Inc. | materials | 244 |  | no | 2,243K | yes |  |  | Duet tech large | done: Too hard |
| G-0839 | BAK | BRASKEM SA | materials | 243 | 9,361 | no | 554K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-0840 | QUIK | QUICKLOGIC Corp | semiconductors | 243 | 19 | no | 2,769K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-0841 | ATLO | AMES NATIONAL CORP | banks | 243 | 76 | yes | 708K |  | pass | insiders 3% | Duet | done |
| G-0842 | SVCO | Silvaco Group, Inc. | software | 242 | 70 | no | 1,646K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-0843 | OSUR | ORASURE TECHNOLOGIES INC | medical_devices | 242 | 116 | no | 1,433K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0844 | NMG | Nouveau Monde Graphite Inc. | materials | 242 |  | yes | 249K | yes | fail | dilution 40%/yr; insiders 1% | Duet tech large | done: Too hard |
| G-0845 | SEG | Seaport Entertainment Group Inc. | restaurants_leisure | 242 | 109 | no | 1,863K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-0846 | FNRN | FIRST NORTHERN COMMUNITY BANCORP | banks | 241 | 78 | yes | 1,576K |  | pass | insiders 11% | Duet | done |
| G-0847 | ALTG | ALTA EQUIPMENT GROUP INC. | business_services | 241 | 1,999 | no | 3,622K |  |  | losing money | Duet | done: Too hard (negative equity, losses, heavy interest) |
| G-0848 | RNTZ | Rantizo | building_construction | 241 | 266 | no | 197K |  |  | losing money | Duet | done: Too hard |
| G-0849 | RCKT | ROCKET PHARMACEUTICALS, INC. | pharma_biotech | 241 | 0 | no | 3,566K | yes |  |  | Duet tech large | done: Too hard |
| G-0850 | HLP | Hongli Group Inc. | industrial_machinery | 239 | 13 | yes | 181K |  | fail | dilution 83%/yr; insiders 16%; data gaps: no balance sheet (empty twice) | Duet | done (consumer large lane, 2026-12-23) |
| G-0851 | FBLA | FB Bancorp, Inc. /MD/ | banks | 239 | 38 | no | 1,357K |  |  | losing money | Duet | done: Too hard, thin profit (Duet HC large lane) |
| G-0852 | WNEB | Western New England Bancorp, Inc. | banks | 238 | 88 | yes | 935K |  | pass | buybacks -3%/yr; insiders 8% | Duet | done |
| G-0853 | RELL | RICHARDSON ELECTRONICS, LTD. | business_services | 238 | 239 | yes | 2,892K |  | pass | insiders 3% | Duet | done: Watch buy 6.43 |
| G-0854 | IDR | Idaho Strategic Resources, Inc. | materials | 238 | 52 | yes | 4,375K |  | pass | insiders 9% | Duet | done: Too hard |
| G-0855 | ANTX | AN2 Therapeutics, Inc. | pharma_biotech | 238 |  | no | 2,193K | yes |  |  | Duet tech large | done: Too hard |
| G-0856 | SNFCA | SECURITY NATIONAL FINANCIAL CORP | banks | 237 | 326 | yes | 584K |  | pass | insiders 6% | Duet | done |
| G-0857 | MAGH | Magnitude International Ltd | building_construction | 237 | 15 | no |  |  |  | losing money | Duet | done: Too hard |
| G-0858 | QSI | Quantum-Si Inc | industrial_machinery | 236 | 1 | no | 6,337K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-0859 | BMM | Blue Moon Metals Inc. | materials | 236 |  | no | 1,041K | yes |  |  | Duet tech large | done: Too hard |
| G-0860 | FXNC | FIRST NATIONAL CORP /VA/ | banks | 235 | 96 | yes | 934K |  | fail | dilution 13%/yr; insiders 16% | Duet | done: Watch, buy $15.38 (Duet HC large lane) |
| G-0861 | KROS | Keros Therapeutics, Inc. | pharma_biotech | 234 | 40 | no | 3,342K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0862 | AENT | ALLIANCE ENTERTAINMENT HOLDING CORP | business_services | 233 | 1,174 | yes | 160K |  | pass | insiders 96% | Duet | done: Too hard |
| G-0863 | SND | Smart Sand, Inc. | materials | 233 | 452 | yes | 925K |  | pass | buybacks -2%/yr; insiders 19% | Duet | done: Too hard |
| G-0864 | ASYS | AMTECH SYSTEMS INC | industrial_machinery | 233 | 86 | yes | 4,203K |  | pass | insiders 6% | Duet | done: Too hard |
| G-0865 | XPOF | Xponential Fitness, Inc. | restaurants_leisure | 232 | 272 | no | 2,399K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-0866 | AZ | A2Z CUST2MATE SOLUTIONS CORP. | industrial_machinery | 231 | 24 | no | 1,728K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-0867 | YSG | Yatsen Holding Ltd | food_household | 231 | 661 | no | 247K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-0868 | SJT | SAN JUAN BASIN ROYALTY TRUST | energy | 231 | 0 | no | 797K | yes |  |  | Duet tech large | done: Too hard |
| G-0869 | BIOA | BioAge Labs, Inc. | pharma_biotech | 230 | 9 | no | 7,620K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-0870 | TE | T1 Energy Inc. | semiconductors | 230 | 1,357 | no | 33,107K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-0871 | GLSI | Greenwich LifeSciences, Inc. | pharma_biotech | 230 |  | no | 4,647K | yes |  |  | Duet tech large | done: Too hard |
| G-0872 | TRX | TRX GOLD Corp | materials | 229 | 127 | no | 852K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-0873 | EFTY | ETOILES CAPITAL GROUP CO., LTD | business_services | 227 | 1 | no |  | yes |  |  | Duet tech large | done: Too hard |
| G-0874 | MTRX | MATRIX SERVICE CO | building_construction | 227 | 882 | yes | 2,648K |  | pass | insiders 6% | Duet | done: Too hard |
| G-0875 | DTIL | PRECISION BIOSCIENCES INC | pharma_biotech | 226 | 45 | no | 3,218K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-0876 | SCTX | Scribe Therapeutics, Inc. | pharma_biotech | 226 | 15 | no | 3,759K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-0877 | PDEX | PRO DEX INC | medical_devices | 226 | 79 | yes | 2,147K |  | pass | buybacks -3%/yr; insiders 37% | Duet | done: Watch, buy $30.25 (Duet HC large lane) |
| G-0878 | AMRN | AMARIN CORP PLC\UK | pharma_biotech | 226 | 3,529 | no | 617K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-0879 | RMBI | Richmond Mutual Bancorporation, Inc. | banks | 226 | 67 | yes | 1,182K |  | pass | buybacks -4%/yr; insiders 17% | Duet | done |
| G-0880 | RCMT | RCM TECHNOLOGIES, INC. | business_services | 225 | 337 | yes | 1,442K |  | pass | buybacks -10%/yr; insiders 39% | Duet | done: Watch buy 16.46 |
| G-0881 | KWY | KINGSWAY Corp | insurance | 225 | 159 | no | 988K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0882 | ARTV | Artiva Biotherapeutics, Inc. | pharma_biotech | 224 | 1 | no | 6,427K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-0883 | HTT | High Templar Tech Ltd | banks | 221 | 3 | yes | 84K |  | pass | buybacks -12%/yr; insiders 3%; data gaps: currency CNY | Duet | done |
| G-0884 | OSG | OCTAVE SPECIALTY GROUP INC | insurance | 219 | 325 | no | 1,754K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0885 | ALTO | Alto Ingredients, Inc. | materials | 218 | 960 | yes | 2,646K |  | pass | insiders 7% | Duet | done: Too hard |
| G-0886 | VOGX | Vogenx, Inc. | pharma_biotech | 217 |  | no | 2,321K | yes |  |  | Duet tech large | done: Too hard |
| G-0887 | EFSI | EAGLE FINANCIAL SERVICES INC | banks | 217 | 91 | yes | 1,121K |  | fail | dilution 14%/yr; insiders 19% | Duet | done: Too hard, pending merger (Duet HC large lane) |
| G-0888 | OFLX | Omega Flex, Inc. | industrial_machinery | 217 | 98 | yes | 954K |  | pass | insiders 41% | Duet | done: Watch buy 11.27 |
| G-0889 | CLPT | ClearPoint Neuro, Inc. | medical_devices | 217 | 45 | no | 3,962K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-0890 | RPGL | Republic Power Group Ltd | software | 217 | 9,831 | no | 1,339K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-0891 | ARCT | Arcturus Therapeutics Holdings Inc. | pharma_biotech | 216 | 31 | no | 4,987K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-0892 | PCYO | PURE CYCLE CORP | utilities | 216 | 36 | yes | 1,203K |  | pass | insiders 6% | Duet | done: Watch buy 3.24 |
| G-0893 | FCAP | FIRST CAPITAL INC | banks | 215 | 56 | yes | 2,657K |  | pass | insiders 5% | Duet | done |
| G-0894 | AMWL | American Well Corp | business_services | 214 | 212 | no | 2,378K |  |  | losing money | Duet | done: Too hard (losing money, shares up ~5%/yr) |
| G-0895 | DGXX | Digi Power X Inc. | banks | 213 | 26 | no | 6,961K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0896 | IKT | Inhibikase Therapeutics, Inc. | pharma_biotech | 212 | 6 | no | 1,087K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-0897 | ONIT | ONITY GROUP INC. | banks | 209 | 1,135 | yes | 2,122K |  | pass | insiders 21% | Duet | done |
| G-0898 | NKSH | NATIONAL BANKSHARES INC | banks | 209 | 63 | yes | 1,161K |  | pass | insiders 4% | Duet | done |
| G-0899 | BCYC | BICYCLE THERAPEUTICS PLC | pharma_biotech | 209 | 84 | no | 1,028K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-0900 | KXIN | Kaixin Holdings | retail | 208 | 1 | no | 1,570K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-0901 | BTQ | BTQ Technologies Corp. | internet_platforms | 207 | 0 | no | 17,226K | yes |  |  | Duet | done: Too hard (loss-making with no revenue) |
| G-0902 | OPHC | OptimumBank Holdings, Inc. | banks | 207 | 71 | yes | 1,291K |  | fail | dilution 58%/yr; insiders 19% | Duet | done: Too hard, dilution, short record (Duet HC large lane) |
| G-0903 | ADCT | ADC Therapeutics SA | pharma_biotech | 206 | 93 | no | 1,190K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-0904 | BETR | Better Home & Finance Holding Co | banks | 206 | 224 | no | 4,910K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0905 | HRZN | Horizon Technology Finance Corp | asset_managers_brokers | 205 | 5 | no | 1,715K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0906 | ORBS | Eightco Holdings Inc. | banks | 205 | 19 | no | 3,773K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0907 | PEBK | PEOPLES BANCORP OF NORTH CAROLINA INC | banks | 205 | 93 | yes | 1,580K |  | pass | insiders 29% | Duet | done |
| G-0908 | OMSE | OMS Energy Technologies Inc. | industrial_machinery | 205 | 67 | yes | 92K |  | pass | insiders 66%; data gaps: no balance sheet (empty twice) | Duet | done: Too hard |
| G-0909 | EML | EASTERN CO | industrial_machinery | 205 | 254 | yes | 1,911K |  | pass | insiders 10% | Duet | done: Watch buy 7.77 |
| G-0910 | FEAM | 5E Advanced Materials, Inc. | materials | 205 |  | no | 1,016K | yes |  |  | Duet tech large | done: Too hard |
| G-0911 | TMS | Teamshares Inc | retail | 204 |  | no | 747K | yes |  |  | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-0912 | CFBK | CF BANKSHARES INC. | banks | 203 | 63 | yes | 1,109K |  | pass | insiders 17% | Duet | done |
| G-0913 | SIGA | SIGA TECHNOLOGIES INC | pharma_biotech | 203 | 52 | yes | 2,445K |  | pass | insiders 12% | Duet | done: Too hard, what-if $4.26 (Duet HC large lane) |
| G-0914 | TTEC | TTEC Holdings, Inc. | business_services | 202 | 2,017 | no | 2,661K |  |  | losing money | Duet | done: Too hard (losses from write-downs, debt) |
| G-0915 | YARW | Yarrow Bioscience, Inc. | pharma_biotech | 202 | 0 | no | 4,043K | yes |  |  | Duet tech large | done: Too hard |
| G-0916 | CYH | COMMUNITY HEALTH SYSTEMS INC | healthcare_services | 202 | 11,655 | yes | 3,199K |  | pass | insiders 16% | Duet | done: Too hard, leverage (Duet HC large lane) |
| G-0917 | TCX | TUCOWS INC /PA/ | it_services | 201 | 397 | no | 2,072K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-0918 | OPBK | OP Bancorp | banks | 201 | 102 | yes | 696K |  | pass | insiders 26% | Duet | done |
| G-0919 | SIF | SIFCO INDUSTRIES INC | aerospace_defense | 199 | 107 | yes | 1,918K |  | pass | insiders 53% | Duet | done: Too hard |
| G-0920 | HKD | AMTD Digital Inc. | banks | 199 | 51 | yes | 220K |  | fail | dilution 23%/yr; data gaps: balance sheet stale (2021) and in HKD; no insider data | Duet | done: Too hard, data can't be checked (Duet HC large lane) |
| G-0921 | XYF | X Financial | banks | 199 | 825 | yes | 310K |  | pass | buybacks -8%/yr; insiders 18%; data gaps: figures in CNY | Duet | done |
| G-0922 | AIOS | AIOS Tech Inc. | it_services | 198 | 14 | no | 74K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-0923 | MSC | STUDIO CITY INTERNATIONAL HOLDINGS Ltd | restaurants_leisure | 198 | 665 | no | 14K |  |  | losing money; thin trading ~$14K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-0924 | PNNT | PENNANTPARK INVESTMENT CORP | asset_managers_brokers | 198 | 100 | yes | 3,356K |  | pass | insiders 4% | Duet | done |
| G-0925 | MFIN | MEDALLION FINANCIAL CORP | banks | 198 | 249 | yes | 786K |  | pass | insiders 33% | Duet | done |
| G-0926 | FWDI | Forward Industries, Inc. | banks | 198 | 57 | no | 6,281K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0927 | TG | TREDEGAR CORP | materials | 197 | 794 | yes | 1,214K |  | pass | insiders 33% | Duet | done: Too hard |
| G-0928 | IMRX | Immuneering Corp | pharma_biotech | 197 | 0 | no | 2,396K | yes |  |  | Duet tech large | done: Too hard |
| G-0929 | FINW | Finwise Bancorp | banks | 196 | 245 | yes | 534K |  | pass | insiders 41% | Duet | done |
| G-0930 | LCTX | Lineage Cell Therapeutics, Inc. | pharma_biotech | 196 | 11 | yes | 1,359K |  | fail | dilution 11%/yr; cash ~9 months of losses; insiders 9% | Duet | done (HC small lane, Too hard) |
| G-0931 | PHOS | First Phosphate Corp. | materials | 196 |  | no | 130K | yes |  |  | Duet tech large | done: Too hard |
| G-0932 | GWRS | Global Water Resources, Inc. | utilities | 196 | 61 | yes | 900K |  | pass | insiders 17% | Duet | done: Too hard |
| G-0933 | NKLR | Terra Innovatum Global N.V. | industrial_machinery | 196 |  | yes | 1,167K | yes | fail | dilution 46%/yr; insiders 36% | Duet tech large | done: Too hard |
| G-0934 | FTH | Faeth Therapeutics, Inc. | pharma_biotech | 194 |  | no | 5,394K | yes |  |  | Duet tech large | done: Too hard |
| G-0935 | CADL | Candel Therapeutics, Inc. | pharma_biotech | 194 | 0 | no | 12,423K | yes |  |  | Duet tech large | done: Too hard |
| G-0936 | ANIK | Anika Therapeutics, Inc. | medical_devices | 194 | 123 | no | 1,494K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-0937 | ANNA | AleAnna, Inc. | energy | 193 | 81 | yes | 295K |  | pass | buybacks -15%/yr; insiders 16% | Duet | done: Too hard |
| G-0938 | AGXI | ACE GREEN HOLDINGS, INC. | business_services | 193 |  | no | 1,665K | yes |  |  | Duet tech large | done: Too hard |
| G-0939 | CUVL | Clinuvel Pharmaceuticals Ltd | pharma_biotech | 193 | 65 | yes | 81K |  | pass | data gaps: no insider holdings data | Duet | done: Watch, buy A$6.79, price below (Duet HC large lane) |
| G-0940 | LIEN | Chicago Atlantic BDC, Inc. | asset_managers_brokers | 193 | 60 | yes | 376K |  | fail | dilution 54%/yr; insiders 1% | Duet | done: Too hard, results swing with loan values (Duet HC large lane) |
| G-0941 | CZWI | Citizens Community Bancorp Inc. | banks | 192 | 65 | yes | 888K |  | pass | insiders 18% | Duet | done |
| G-0942 | GBFH | GBank Financial Holdings Inc. | banks | 190 | 83 | yes | 1,918K |  | pass | insiders 64% | Duet | done |
| G-0943 | RBKB | Rhinebeck Bancorp, Inc. | banks | 190 | 55 | yes | 1,352K |  | pass | insiders 3% | Duet | done |
| G-0944 | ELMD | Electromed, Inc. | medical_devices | 190 | 75 | yes | 1,179K |  | pass | insiders 23% | Duet | done: Watch, buy $16.60 (Duet HC large lane) |
| G-0945 | RAIL | FreightCar America, Inc. | aerospace_defense | 189 | 380 | no | 1,609K |  |  | losing money | Duet | done: Too hard |
| G-0946 | EH | EHang Holdings Ltd | aerospace_defense | 188 | 40 | no | 3,356K |  |  | losing money | Duet | done: Too hard |
| G-0947 | NEGG | Newegg Commerce, Inc. | retail | 188 | 968 | yes | 505K |  | pass | insiders 26% | Duet | done (consumer large lane, 2026-12-23) |
| G-0948 | TAYD | TAYLOR DEVICES, INC. | industrial_machinery | 188 | 39 | yes | 672K |  | pass | buybacks -3%/yr; insiders 4% | Duet | done: Watch buy 26.82 |
| G-0949 | MDWD | MediWound Ltd. | pharma_biotech | 187 | 11 | no | 3,025K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-0950 | EMP | ENTERGY MISSISSIPPI, LLC | utilities | 186 | 1,413 | yes | 560K |  | pass (dilution not checked) | data gaps: no income statement; no balance sheet; no insider holdings | Duet | done: Too hard |
| G-0951 | BOOM | DMC Global Inc. | materials | 186 | 609 | no | 3,525K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-0952 | HITI | High Tide Inc. | retail | 185 | 515 | no | 802K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-0953 | ACOG | Alpha Cognition Inc. | pharma_biotech | 185 | 20 | no | 1,253K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-0954 | BZUN | Baozun Inc. | retail | 185 | 1,588 | no | 985K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-0955 | AREC | American Resources Corp | energy | 185 | 0 | yes | 4,206K | yes | fail | insiders 2% | Duet tech large | done: Too hard |
| G-0956 | CPSS | CONSUMER PORTFOLIO SERVICES, INC. | banks | 185 | 474 | yes | 395K |  | pass | buybacks -3%/yr; insiders 56% | Duet | done |
| G-0957 | IMPP | Imperial Petroleum Inc./Marshall Islands | transportation | 184 | 270 | yes | 999K |  | fail | dilution 62%/yr; insiders 9% | Duet | done: Too hard (controlling shareholder, heavy dilution and a reverse split, despite a low price) |
| G-0958 | PALI | PALISADE BIO, INC. | pharma_biotech | 183 | 1 | no | 2,531K | yes |  |  | Duet tech large | done: Too hard |
| G-0959 | DIBS | 1stdibs.com, Inc. | retail | 183 | 92 | no | 783K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-0960 | CGEN | COMPUGEN LTD | pharma_biotech | 183 | 76 | yes | 596K |  | pass | insiders 0% | Duet | done: Too hard, milestone revenue (Duet HC large lane) |
| G-0961 | KLTR | KALTURA INC | software | 183 | 185 | no | 373K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-0962 | ECBK | ECB Bancorp, Inc. /MD/ | banks | 182 | 41 | yes | 281K |  | pass | insiders 11% | Duet | done |
| G-0963 | LARK | LANDMARK BANCORP INC | banks | 181 | 76 | yes | 498K |  | pass | insiders 29% | Duet | done |
| G-0964 | CBFV | CB Financial Services, Inc. | banks | 181 | 62 | yes | 446K |  | pass | insiders 15% | Duet | done |
| G-0965 | SERV | Serve Robotics Inc. /DE/ | industrial_machinery | 180 | 10 | no | 11,454K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-0966 | OVBC | OHIO VALLEY BANC CORP | banks | 180 | 72 | yes | 475K |  | pass | insiders 14% | Duet | done |
| G-0967 | TARA | Protara Therapeutics, Inc. | pharma_biotech | 180 |  | no | 4,060K | yes |  |  | Duet tech large | done: Too hard |
| G-0968 | INBK | First Internet Bancorp | banks | 179 | 170 | yes | 1,597K |  | pass | buybacks -3%/yr; insiders 13% | Duet | done |
| G-0969 | ACIU | AC Immune SA | pharma_biotech | 179 | 24 | no | 1,061K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-0970 | UXIN | Uxin Ltd | business_services | 179 | 634 | no | 101K |  |  | losing money | Duet | done: Too hard (losing money, very heavy dilution, negative equity) |
| G-0971 | DHX | DHI GROUP, INC. | business_services | 178 | 124 | yes | 1,921K |  | fail | cash ~3 months of losses; insiders 25% | Duet | done: Watch buy 0.90 |
| G-0972 | CMT | CORE MOLDING TECHNOLOGIES INC | materials | 177 | 296 | yes | 633K |  | pass | insiders 13% | Duet | done: Watch buy 7.66 |
| G-0973 | LX | LexinFintech Holdings Ltd. | banks | 176 | 1,763 | no | 1,553K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0974 | ELVA | Electrovaya Inc. | tech_hardware | 176 | 70 | yes | 2,210K |  | fail | dilution 15%/yr; insiders 31% | Duet | done: Too hard (fails the micro-cap screen: dilution 15%/yr) |
| G-0975 | MRBK | Meridian Corp | banks | 176 | 127 | yes | 1,302K |  | pass | insiders 17% | Duet | done |
| G-0976 | SCM | Stellus Capital Investment Corp | asset_managers_brokers | 176 | 93 | yes | 1,590K |  | fail | dilution 13%/yr; insiders 5% | Duet | done: Too hard, results swing with loan values (Duet HC large lane) |
| G-0977 | AMRO | Amaero Inc. | materials | 175 | 0 | no | 1,089K | yes |  |  | Duet tech large | done: Too hard |
| G-0978 | FISN | DEEP FISSION, INC. | utilities | 175 |  | no | 4,200K | yes |  |  | Duet tech large | done: Too hard |
| G-0979 | SBMT | SILVER BOW MINING CORP. | materials | 175 |  | no | 1,745K | yes |  |  | Duet tech large | done: Too hard |
| G-0980 | LTRX | LANTRONIX INC | tech_hardware | 175 | 124 | no | 2,704K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-0981 | NTH | NTH CYCLE HOLDINGS, INC. | materials | 175 |  | no | 849K | yes |  |  | Duet tech large | done: Too hard |
| G-0982 | WHF | WhiteHorse Finance, Inc. | asset_managers_brokers | 174 | 62 | yes | 606K |  | pass | insiders 4% | Duet | done |
| G-0983 | GLOO | Gloo Holdings, Inc. | it_services | 174 | 183 | no | 1,469K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-0984 | SPCE | Virgin Galactic Holdings, Inc | transportation | 174 | 1 | no | 9,301K |  |  | losing money | Duet | done: Too hard (going-concern warning, share count nearly doubled) |
| G-0985 | WHWK | Whitehawk Therapeutics, Inc. | pharma_biotech | 174 | 7 | no | 1,180K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-0986 | MSB | MESABI TRUST | real_estate | 174 | 11 | yes | 1,548K |  | pass | insiders 0% | Duet | done |
| G-0987 | AEYE | AUDIOEYE INC | software | 173 | 43 | no | 3,422K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-0988 | AEHL | Antelope Enterprise Holdings Ltd | telecom_cable | 173 | 189,212 | no | 8,747K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-0989 | ABLV | Able View Global Inc. | retail | 173 | 67 | yes | 144K |  | pass | insiders 0%; data gaps: balance sheet stale (2023-03-31) | Duet | done (consumer large lane, 2026-12-23) |
| G-0990 | EPRX | EUPRAXIA PHARMACEUTICALS INC. | pharma_biotech | 172 | 0 | no | 9,583K | yes |  |  | Duet tech large | done: Too hard |
| G-0991 | ABEO | ABEONA THERAPEUTICS INC. | pharma_biotech | 172 | 47 | no | 3,241K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-0992 | GIBO | GIBO HOLDINGS Ltd | software | 171 | 30 | no | 433K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-0993 | CGC | Canopy Growth Corp | pharma_biotech | 170 | 217 | no | 848K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-0994 | STIM | Neuronetics, Inc. | medical_devices | 169 | 198 | no | 3,261K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-0995 | TTRX | Turn Therapeutics Inc. | pharma_biotech | 168 |  | no | 1,517K | yes |  |  | Duet tech large | done: Too hard |
| G-0996 | INGN | Inogen Inc | medical_devices | 168 | 337 | no | 1,258K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-0997 | FOA | Finance of America Companies Inc. | banks | 167 | 2,360 | no | 665K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-0998 | DH | Definitive Healthcare Corp. | software | 166 | 228 | no | 949K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-0999 | SANG | Sangoma Technologies Corp | internet_platforms | 166 | 198 | no | 516K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1000 | BAFN | BayFirst Financial Corp. | banks | 166 | 43 | no | 724K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1001 | NEN | NEW ENGLAND REALTY ASSOCIATES LIMITED PA | real_estate | 166 | 96 | no | 363K |  |  | losing money | Duet | done: Too hard, leverage (Duet HC large lane) |
| G-1003 | BVFL | BV Financial, Inc. | banks | 165 | 40 | yes | 382K |  | pass | insiders 16% | Duet | done |
| G-1002 | SMID | SMITH MIDLAND CORP | materials | 165 | 91 | yes | 1,365K |  | pass | insiders 15% | Duet | done: Too hard |
| G-1004 | KRMD | KORU Medical Systems, Inc. | medical_devices | 164 | 43 | no | 1,799K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1005 | PAMT | PAMT CORP | transportation | 164 | 610 | no | 281K |  |  | losing money | Duet | done: Too hard (losing money for two years) |
| G-1006 | GPJA | GEORGIA POWER CO | utilities | 163 |  | no | 930K | yes |  |  | Duet tech large | excluded: not common stock |
| G-1007 | RNAC | Cartesian Therapeutics, Inc. | pharma_biotech | 163 | 1 | no | 2,138K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1008 | SBFG | SB FINANCIAL GROUP, INC. | banks | 163 | 70 | yes | 1,766K |  | pass | buybacks -3%/yr; insiders 7% | Duet | done |
| G-1009 | KGEI | Kolibri Global Energy Inc. | energy | 162 | 75 | yes | 586K |  | pass | insiders 2% | Duet | done (consumer large lane, 2026-12-23: already studied Dec 22 (KGEI, TUSK, AMPY Too hard; INTT Watch), no new write-up) |
| G-1010 | ESOA | Energy Services of America CORP | building_construction | 161 | 471 | yes | 1,655K |  | pass | insiders 50% | Duet | done: Watch buy 1.86 |
| G-1011 | ENO | ENTERGY NEW ORLEANS, LLC | utilities | 161 | 767 | yes | 161K |  | pass | data gaps: no insider holdings | Duet | done: Too hard |
| G-1012 | HDSN | HUDSON TECHNOLOGIES INC /NY | business_services | 160 | 242 | no | 1,836K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1013 | FMBM | F&M BANK CORP | banks | 160 | 61 | yes | 199K |  | pass | insiders 14% | Duet | done |
| G-1014 | SUPX | SuperX AI Technology Ltd | business_services | 160 | 21 | no | 1,814K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1015 | TMCR | Metals Royalty Co Inc. | materials | 160 |  | no | 654K | yes |  |  | Duet tech large | done: Too hard |
| G-1016 | RR | RICHTECH ROBOTICS INC. | industrial_machinery | 160 | 5 | no | 3,923K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1017 | URG | UR-ENERGY INC | materials | 159 | 41 | no | 7,824K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1018 | IFRX | InflaRx N.V. | pharma_biotech | 158 | 0 | no | 1,195K | yes |  |  | Duet tech large | done: Too hard |
| G-1019 | TUSK | MAMMOTH ENERGY SERVICES, INC. | energy | 157 | 72 | yes | 1,313K |  | pass | insiders 18% | Duet | done (consumer large lane, 2026-12-23: already studied Dec 22 (KGEI, TUSK, AMPY Too hard; INTT Watch), no new write-up) |
| G-1020 | GEMI | Gemini Space Station, Inc. | banks | 157 | 199 | no | 3,654K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1021 | IVVD | Invivyd, Inc. | pharma_biotech | 157 | 61 | no | 6,790K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1022 | XLAB | Exascale Labs Holdings Inc. | software | 156 | 7 | yes | 3,230K |  | pass (dilution not checked) | insiders 3% | Duet | done: Too hard (loss-making; screen profit was blank-check trust interest) |
| G-1023 | ORMP | ORAMED PHARMACEUTICALS INC. | pharma_biotech | 155 | 2 | yes | 776K |  | pass | insiders 29% | Duet | done: Too hard, investment gains (Duet HC large lane) |
| G-1024 | REED | REED'S, INC. | beverages | 155 | 71 | no | 534K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1025 | TONT | Graf Global Corp. | restaurants_leisure | 154 |  | yes | 122K | yes | fail | insiders 1% | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1026 | EPSN | Epsilon Energy Ltd. | energy | 154 | 78 | no | 479K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1027 | ETS | Elite Express Holding Inc. | transportation | 154 | 3 | no | 85K |  |  | losing money | Duet | done: Too hard (losing money, tiny revenue, Nasdaq notice) |
| G-1028 | FNWD | Finward Bancorp | banks | 154 | 70 | yes | 1,356K |  | pass | insiders 24% | Duet | done |
| G-1029 | GMTL | Guardian Metal Resources PLC | materials | 154 |  | no | 937K | yes |  |  | Duet tech large | done: Too hard |
| G-1030 | RDNW | RideNow Group, Inc. | it_services | 153 | 1,059 | no | 876K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1031 | OPRX | OptimizeRx Corp | business_services | 153 | 94 | yes | 2,286K |  | pass | insiders 28% | Duet | done: Too hard |
| G-1032 | TSSI | TSS, Inc. | business_services | 153 | 201 | yes | 4,001K |  | fail | dilution 11%/yr; insiders 32% | Duet | done (HC small lane, Watch $2.85) |
| G-1033 | NPWR | Net Power Inc. | electrical_equipment | 153 | 0 | no | 478K | yes |  |  | Duet tech large | done: Too hard |
| G-1034 | FORR | FORRESTER RESEARCH, INC. | business_services | 153 | 366 | no | 1,942K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1035 | ALXO | ALX ONCOLOGY HOLDINGS INC | pharma_biotech | 152 | 4 | no | 1,506K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1036 | KRRO | Korro Bio, Inc. | pharma_biotech | 152 | 1 | no | 2,179K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1037 | OSS | ONE STOP SYSTEMS, INC. | tech_hardware | 151 | 30 | yes | 5,927K |  | pass | insiders 16% | Duet | done: Too hard (profits too thin) |
| G-1038 | IVA | Inventiva S.A. | pharma_biotech | 151 | 0 | no | 14,304K | yes |  |  | Duet tech large | done: Too hard |
| G-1039 | MXCT | MAXCYTE, INC. | life_science_tools | 151 | 34 | no | 2,025K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1040 | BMMX | Black Mammoth Metals Corp. | materials | 151 |  | no | 23K | yes |  | thin trading ~$23K/day | Duet tech large | done: Too hard |
| G-1041 | CYPH | CYPHERPUNK TECHNOLOGIES INC. | banks | 150 | 10 | yes | 17,772K |  | fail | dilution 84%/yr; insiders 7% | Duet | done: Too hard, dilution (Duet HC large lane) |
| G-1042 | NAK | NORTHERN DYNASTY MINERALS LTD | materials | 150 |  | no | 2,432K | yes |  |  | Duet tech large | done: Too hard |
| G-1043 | APUR | Aperture AC | banks | 150 |  | yes | 162K |  | pass (dilution not checked) | data gaps: no insider holdings (null after retry); only 2 annual years | Duet | done |
| G-1044 | AP | AMPCO PITTSBURGH CORP | industrial_machinery | 149 | 433 | no | 1,046K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1045 | OBMT | Opportunity Bancorp, Inc. | banks | 148 | 97 | yes | 558K |  | pass | insiders 6% | Duet | done |
| G-1046 | CIA | CITIZENS, INC. | insurance | 148 | 257 | yes | 436K |  | pass | insiders 4% | Duet | done |
| G-1047 | CSBR | CHAMPIONS ONCOLOGY, INC. | pharma_biotech | 147 | 62 | no | 51K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1048 | SAR | SARATOGA INVESTMENT CORP. | asset_managers_brokers | 147 | 122 | no | 2,128K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1049 | ONEW | OneWater Marine Inc. | retail | 147 | 1,807 | no | 1,551K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1050 | FGBI | First Guaranty Bancshares, Inc. | banks | 147 | 113 | yes | 378K |  | pass | insiders 64% | Duet | done |
| G-1051 | GRRR | Gorilla Technology Group Inc. | software | 146 | 182 | no | 8,469K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1052 | CPIX | CUMBERLAND PHARMACEUTICALS INC | pharma_biotech | 146 | 25 | yes | 1,202K |  | pass | insiders 45% | Duet | done: Too hard, sale gain (Duet HC large lane) |
| G-1053 | NAGE | Niagen Bioscience, Inc. | pharma_biotech | 146 | 123 | yes | 1,098K |  | pass | insiders 5% | Duet | done: Too hard, short profit record (Duet HC large lane) |
| G-1054 | CMPX | Compass Therapeutics, Inc. | pharma_biotech | 146 | 0 | no | 3,526K | yes |  |  | Duet tech large | done: Too hard |
| G-1055 | LSBK | Lake Shore Bancorp, Inc. /MD/ | banks | 145 | 30 | yes | 1,319K |  | pass | insiders 12% | Duet | done |
| G-1056 | IMXI | International Money Express, Inc. | business_services | 145 | 527 | yes | 5,220K |  | pass | buybacks -8%/yr; insiders 10% | Duet | done: Too hard |
| G-1057 | FUFU | Bitfufu Inc. | banks | 145 | 257 | no | 69K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1058 | BNC | BNB Standard Corp | banks | 145 | 29 | no | 2,652K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1059 | INTT | INTEST CORP | industrial_machinery | 145 | 137 | yes | 1,324K |  | pass | insiders 10% | Duet | done (consumer large lane, 2026-12-23) |
| G-1060 | RNA | Atrium Therapeutics, Inc. | pharma_biotech | 144 | 51 | no | 2,259K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1061 | AMPY | Amplify Energy Corp. | energy | 144 | 194 | yes | 2,112K |  | pass | insiders 4% | Duet | done (consumer large lane, 2026-12-23: already studied Dec 22 (KGEI, TUSK, AMPY Too hard; INTT Watch), no new write-up) |
| G-1062 | ARQ | Arq, Inc. | materials | 144 | 127 | no | 714K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1063 | SHIM | Shimmick Corp | building_construction | 143 | 431 | no | 358K |  |  | losing money | Duet | done: Too hard |
| G-1064 | CURV | Torrid Holdings Inc. | retail | 142 | 933 | no | 339K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1065 | FF | FutureFuel Corp. | materials | 142 | 235 | no | 2,223K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1066 | OPAL | OPAL Fuels Inc. | utilities | 142 | 387 | no | 464K |  |  | losing money | Duet | done: Too hard |
| G-1067 | HYNE | Hoyne Bancorp, Inc. | banks | 141 | 19 | yes | 1,449K |  | pass | buybacks -4%/yr; insiders 3%; data gaps: only 3 annual years | Duet | done |
| G-1068 | PSFE | Paysafe Ltd | business_services | 141 | 1,768 | no | 1,863K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1069 | SHMD | SCHMID Group N.V. | industrial_machinery | 141 | 51 | no | 1,562K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1070 | WHG | WESTWOOD HOLDINGS GROUP INC | asset_managers_brokers | 140 | 106 | yes | 281K |  | pass | insiders 21% | Duet | done |
| G-1071 | LANV | Lanvin Group Holdings Ltd | apparel_luxury | 139 | 255 | no | 247K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1072 | SION | Sionna Therapeutics, Inc. | pharma_biotech | 139 |  | no | 1,797K | yes |  |  | Duet tech large | done: Too hard |
| G-1073 | LUNG | Pulmonx Corp | medical_devices | 139 | 89 | no | 1,645K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1074 | PRE | Prenetics Global Ltd | pharma_biotech | 138 | 201 | no | 2,519K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1075 | SRBK | SR Bancorp, Inc. | banks | 138 | 51 | yes | 516K |  | pass | insiders 10% | Duet | done |
| G-1076 | PED | PEDEVCO CORP | energy | 138 | 145 | no | 277K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1077 | USBC | USBC, Inc. | banks | 138 | 0 | no | 90K | yes |  |  | Duet tech large | done: Too hard |
| G-1078 | MOVE | Corvex, Inc. | it_services | 137 | 9 | no | 1,237K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1079 | XGN | EXAGEN INC. | healthcare_services | 137 | 73 | no | 2,191K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1080 | LOT | Lotus Technology Inc. | autos | 136 | 569 | no | 1,380K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1081 | GSIW | Garden Stage Ltd | asset_managers_brokers | 136 | 7 | no | 267K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1082 | FOCL | EDAP TMS SA | medical_devices | 136 | 63 | no | 283K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1083 | WSBK | Winchester Bancorp, Inc./MD/ | banks | 135 | 28 | yes | 242K |  | pass | insiders 5% | Duet | done |
| G-1084 | OEC | Orion S.A. | materials | 135 | 1,845 | no | 2,685K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1085 | MGYR | Magyar Bancorp, Inc. | banks | 135 | 41 | yes | 1,136K |  | pass | insiders 14% | Duet | done |
| G-1086 | FC | FRANKLIN COVEY CO | business_services | 135 | 262 | yes | 1,436K |  | pass | buybacks -6%/yr; insiders 19% | Duet | done: Watch buy 7.79 |
| G-1087 | TRDA | Entrada Therapeutics, Inc. | pharma_biotech | 134 | 4 | no | 2,281K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1088 | EPM | EVOLUTION PETROLEUM CORP | energy | 134 | 88 | no | 1,691K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1089 | CNCK | Coincheck Group N.V. | banks | 134 | 3,410 | no | 29K |  |  | losing money; thin trading ~$29K/day | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1090 | MRT | Marti Technologies, Inc. | business_services | 133 | 59 | no | 69K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1091 | STRO | SUTRO BIOPHARMA, INC. | pharma_biotech | 133 | 45 | no | 2,611K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1092 | IONR | ioneer Ltd | materials | 133 |  | no | 166K | yes |  |  | Duet tech large | done: Too hard |
| G-1093 | HNVR | Hanover Bancorp, Inc. /MD | banks | 132 | 58 | yes | 393K |  | pass | insiders 28% | Duet | done |
| G-1094 | TPVG | TriplePoint Venture Growth BDC Corp. | asset_managers_brokers | 132 | 79 | yes | 1,001K |  | pass | insiders 2% | Duet | done |
| G-1095 | PLYX | Polaryx Therapeutics, Inc. | pharma_biotech | 132 |  | no | 157K | yes |  |  | Duet tech large | done: Too hard |
| G-1096 | SUPA | Superplanet, Inc. | it_services | 132 | 192 | no | 222K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1097 | MSLE | Satellos Bioscience Inc. | pharma_biotech | 131 | 0 | no | 704K | yes |  |  | Duet tech large | done: Too hard |
| G-1098 | EP | EMPIRE PETROLEUM CORP | energy | 131 | 31 | no | 108K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1099 | LTBR | LIGHTBRIDGE Corp | materials | 131 | 0 | no | 2,429K | yes |  |  | Duet tech large | done: Too hard |
| G-1100 | GLDG | GoldMining Inc. | materials | 129 |  | no | 370K | yes |  |  | Duet tech large | done: Too hard |
| G-1101 | KLC | KinderCare Learning Companies, Inc. | business_services | 129 | 2,724 | no | 913K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1102 | SLBT | SL Science Holding Ltd | pharma_biotech | 129 |  | yes | 68K | yes | fail | insiders 60% | Duet tech large | done: Too hard |
| G-1103 | USDE | StableCoinX Inc. | banks | 129 |  | no | 3,714K | yes |  |  | Duet tech large | done: Too hard |
| G-1104 | JRVR | James River Group Holdings, Inc. | insurance | 129 | 634 | no | 823K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1105 | BRLT | Brilliant Earth Group, Inc. | industrial_machinery | 129 | 452 | no | 86K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1106 | ZNTL | Zentalis Pharmaceuticals, Inc. | pharma_biotech | 128 | 23 | no | 1,723K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1107 | TII | Titan Mining Corp | materials | 128 | 93 | no | 758K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1108 | UNCY | Unicycive Therapeutics, Inc. | pharma_biotech | 128 | 21 | no | 3,378K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1109 | MINE | MAYFAIR GOLD CORP. | materials | 127 |  | no | 149K | yes |  |  | Duet tech large | done: Too hard |
| G-1110 | TLSI | TriSalus Life Sciences, Inc. | medical_devices | 126 | 46 | no | 770K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1111 | FXHO | UTime Ltd | electrical_equipment | 126 | 4,418 | no | 93K |  |  | losing money | Duet | done: Too hard |
| G-1112 | EXFY | Expensify, Inc. | software | 126 | 136 | no | 1,754K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1113 | GVAI | Goodvision AI Holding Ltd | it_services | 126 |  | yes | 789K | yes | fail | data gaps: no insider holdings data | Duet | done: Too hard (fails the micro-cap screen: no revenue in Webull data; profit likely from blank-check trust income [Inference]) |
| G-1114 | ABAT | AMERICAN BATTERY TECHNOLOGY Co | materials | 125 | 23 | no | 4,218K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1115 | ATGL | Alpha Technology Group Ltd | it_services | 125 | 1 | no | 60K | yes |  |  | Duet | done: Too hard (loss-making with no revenue) |
| G-1117 | ENGN | enGene Therapeutics Inc. | pharma_biotech | 123 |  | no | 1,178K | yes |  |  | Duet tech large | done: Too hard |
| G-1116 | FHTX | Foghorn Therapeutics Inc. | pharma_biotech | 124 | 112 | yes | 1,662K |  | fail | dilution 15%/yr; insiders 9% | Duet | done (HC small lane, Too hard) |
| G-1118 | QTRX | Quanterix Corp | industrial_machinery | 123 | 148 | no | 2,864K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1119 | NXH | NEIGHBORHOOD INTELLIGENCE, INC. | retail | 123 | 1,552 | no | 3,865K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1120 | TISI | TEAM INC | business_services | 122 | 894 | no | 816K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1121 | SES | SES AI Corp | tech_hardware | 122 | 23 | no | 6,810K |  |  | losing money | Duet | done: Too hard (loss-making, under $1) |
| G-1122 | TORO | TORO CORP. | transportation | 122 | 27 | no | 98K |  |  | losing money | Duet | done: Too hard (operating losses, related-party control) |
| G-1123 | OZ | Belpointe PREP, LLC | real_estate | 122 | 19 | no | 642K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1124 | SAMG | Silvercrest Asset Management Group Inc. | asset_managers_brokers | 122 | 127 | yes | 1,309K |  | pass | buybacks -4%/yr; insiders 21% | Duet | done |
| G-1125 | USAU | U.S. GOLD CORP. | materials | 121 |  | no | 2,407K | yes |  |  | Duet tech large | done: Too hard |
| G-1126 | CDXS | CODEXIS, INC. | materials | 121 | 88 | no | 2,445K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1127 | BBOT | BridgeBio Oncology Therapeutics, Inc. | pharma_biotech | 121 |  | no | 2,464K | yes |  |  | Duet tech large | done: Too hard |
| G-1128 | LGCY | Legacy Education Inc. | business_services | 121 | 81 | yes | 488K |  | pass | insiders 16% | Duet | done (HC small lane, Watch $6.08) |
| G-1129 | GCTS | GCT Semiconductor Holding, Inc. | semiconductors | 120 | 5 | no | 1,477K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1130 | RVSB | RIVERVIEW BANCORP INC | banks | 120 | 46 | no | 546K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1131 | ICCC | IMMUCELL CORP /DE/ | pharma_biotech | 120 | 33 | yes | 369K |  | pass | insiders 34% | Duet | done: Too hard, short profit record (Duet HC large lane) |
| G-1132 | GDEV | GDEV Inc. | it_services | 120 | 281 | yes | 202K |  | pass | buybacks -2%/yr; insiders 41% | Duet | done: Too hard (fails caution checks (2022 trading halt, 2024 reverse split, shrinking bookings, founder control)) |
| G-1133 | HURC | HURCO COMPANIES INC | industrial_machinery | 120 | 183 | no | 301K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1134 | LDI | loanDepot, Inc. | banks | 120 | 1,568 | no | 1,037K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1135 | VANI | Vivani Medical, Inc. | medical_devices | 119 | 3 | no | 408K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1136 | EDRY | EuroDry Ltd. | transportation | 118 | 67 | yes | 2,737K |  | pass | insiders 11% | Duet | done: Too hard |
| G-1137 | HCHL | Happy City Holdings Ltd | restaurants_leisure | 118 | 11 | no | 4,451K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1138 | SWMR | Swarmer, Inc | software | 118 | 0 | no | 3,571K | yes |  |  | Duet | done: Too hard (loss-making with no revenue, price collapse) |
| G-1139 | HUMA | Humacyte, Inc. | pharma_biotech | 118 | 2 | no | 1,337K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1140 | NVA | Nova Minerals Corp | materials | 117 | 0 | no | 2,110K | yes |  |  | Duet tech large | done: Too hard |
| G-1141 | CNDT | CONDUENT Inc | business_services | 116 | 2,558 | no | 1,700K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1142 | RMTX | Remix Therapeutics, Inc. | pharma_biotech | 116 |  | no | 365K | yes |  |  | Duet tech large | done: Too hard |
| G-1143 | MGNX | MACROGENICS INC | pharma_biotech | 116 | 114 | no | 1,525K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1144 | BSBK | Bogota Financial Corp. | banks | 115 | 19 | yes | 60K |  | pass | buybacks -2%/yr; insiders 4% | Duet | done |
| G-1145 | BGM | BGM Group Ltd. | pharma_biotech | 115 | 25 | no | 7K |  |  | losing money; thin trading ~$7K/day | Duet | done (HC small lane, Too hard) |
| G-1146 | TP | Ticketplus Ltd. | restaurants_leisure | 115 |  | yes | 64K | yes | fail (dilution not checked) | insiders 79%; data gaps: no balance sheet; only 1 income year | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1147 | CVGI | Commercial Vehicle Group, Inc. | autos | 115 | 787 | no | 1,366K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1148 | COOK | Traeger, Inc. | tech_hardware | 114 | 435 | no | 1,548K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1149 | FLX | BingEx Ltd | transportation | 114 | 614 | no | 241K |  |  | losing money | Duet | done: Too hard (back to a loss, thin margins) |
| G-1150 | ZSQR | Z Squared Inc. | banks | 114 | 3 | no | 1,083K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1151 | MNSB | MainStreet Bancshares, Inc. | banks | 113 | 75 | yes | 867K |  | pass | insiders 11% | Duet | done |
| G-1152 | GLAS | Glass House Brands Inc. | pharma_biotech | 113 | 165 | no | 6,697K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1153 | NRXP | NRX Pharmaceuticals, Inc. | pharma_biotech | 113 | 4 | no | 1,475K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1154 | GSIT | GSI TECHNOLOGY INC | semiconductors | 113 | 25 | no | 2,001K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1155 | NTHI | NEONC TECHNOLOGIES HOLDINGS, INC. | pharma_biotech | 113 | 0 | no | 3,485K | yes |  |  | Duet tech large | done: Too hard |
| G-1156 | FATE | FATE THERAPEUTICS INC | pharma_biotech | 113 | 5 | no | 2,847K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1157 | AVRX | Avere Therapeutics, Inc. | pharma_biotech | 112 | 138 | no | 1,926K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1158 | AIBZ | Bitzero Holdings Inc. | banks | 112 | 23 | no | 932K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1159 | DLNG | Dynagas LNG Partners LP | transportation | 112 | 126 | yes | 97K |  | pass | insiders 15% | Duet | done: Too hard |
| G-1160 | KLXE | KLX Energy Services Holdings, Inc. | energy | 112 | 655 | no | 655K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1161 | MF | MindForge Inc. | internet_platforms | 111 | 26 | no | 371K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1162 | SFBC | Sound Financial Bancorp, Inc. | banks | 111 | 41 | yes | 94K |  | pass | insiders 9% | Duet | done |
| G-1163 | SLSN | SOLESENCE, INC. | food_household | 111 | 61 | yes | 964K |  | fail | dilution 14%/yr; insiders 55% | Duet | done (HC small lane, Too hard) |
| G-1164 | ACNT | ASCENT INDUSTRIES CO. | materials | 111 | 91 | no | 392K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1165 | PBHC | Pathfinder Bancorp, Inc. | banks | 110 | 47 | yes | 41K |  | pass | insiders 26% | Duet | done |
| G-1166 | RSSS | Research Solutions, Inc. | business_services | 110 | 50 | yes | 3,323K |  | pass | insiders 20% | Duet | done (HC small lane, Too hard) |
| G-1167 | OCC | OPTICAL CABLE CORP | materials | 109 | 97 | yes | 6,803K |  | pass | insiders 29% | Duet | done (consumer large lane, 2026-12-23) |
| G-1168 | PRQR | ProQR Therapeutics N.V. | pharma_biotech | 109 | 23 | no | 1,410K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1169 | NIU | Niu Technologies | autos | 109 | 707 | no | 124K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1170 | BDSX | BIODESIX INC | healthcare_services | 109 | 106 | no | 1,435K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1171 | UNB | UNION BANKSHARES INC | banks | 109 | 58 | yes | 138K |  | pass | insiders 22% | Duet | done |
| G-1172 | SEER | Seer, Inc. | industrial_machinery | 108 | 14 | no | 2,030K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1173 | SPWH | SPORTSMAN'S WAREHOUSE HOLDINGS, INC. | retail | 107 | 1,216 | no | 4,785K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1174 | GUNN | Gunnison Copper Corp. | materials | 107 | 87 | yes | 154K |  | fail | cash ~5 months of losses; insiders 0% | Duet | done (consumer large lane, 2026-12-23) |
| G-1175 | ANVS | Annovis Bio, Inc. | pharma_biotech | 106 | 0 | no | 5,672K | yes |  |  | Duet tech large | done: Too hard |
| G-1176 | BNR | Burning Rock Biotech Ltd | healthcare_services | 106 | 77 | no | 272K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1177 | PROV | PROVIDENT FINANCIAL HOLDINGS INC | banks | 106 | 40 | yes | 222K |  | pass | buybacks -3%/yr; insiders 16% | Duet | done |
| G-1178 | OWLT | Owlet, Inc. | industrial_machinery | 106 | 117 | no | 517K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1179 | SPRB | SPRUCE BIOSCIENCES, INC. | pharma_biotech | 105 | 2 | no | 3,566K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1180 | BXBL | BOXABL Inc. | homebuilders | 105 | 2 | no | 289K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1181 | BOTJ | BANK OF THE JAMES FINANCIAL GROUP INC | banks | 104 | 53 | yes | 347K |  | pass | insiders 16% | Duet | done |
| G-1182 | MENS | Jyong Biotech Ltd. | pharma_biotech | 104 |  | no | 69K | yes |  |  | Duet tech large | done: Too hard |
| G-1183 | WYY | WIDEPOINT CORP | it_services | 104 | 166 | no | 1,173K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1184 | DUOT | DUOS TECHNOLOGIES GROUP, INC. | software | 104 | 30 | yes | 4,230K |  | fail | dilution 35%/yr; insiders 16% | Duet | done: Too hard (fails the micro-cap screen: dilution 35%/yr) |
| G-1185 | AKA | A.K.A. BRANDS HOLDING CORP. | retail | 104 | 620 | no | 81K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1186 | AIRO | AIRO Group Holdings, Inc. | aerospace_defense | 103 | 118 | no | 1,316K |  |  | losing money | Duet | done: Too hard |
| G-1187 | DERM | Journey Medical Corp | pharma_biotech | 102 | 70 | no | 1,212K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1188 | APYX | Apyx Medical Corp | medical_devices | 102 | 60 | no | 184K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1189 | BMHL | Bluemount Holdings Ltd | banks | 102 | 8 | yes | 6K |  | pass | insiders 35%; data gaps: no balance sheet (empty after retry); currency HKD; thin trading ~$6K/day | Duet | done: Too hard, data can't be checked (Duet HC large lane) |
| G-1190 | OKYO | OKYO Pharma Ltd | pharma_biotech | 102 |  | no | 256K | yes |  |  | Duet tech large | done: Too hard |
| G-1191 | HTLM | HomesToLife Ltd | retail | 102 | 432 | yes | 4K |  | pass | insiders 0%; data gaps: two FY2023 rows; used USD one; thin trading ~$4K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1192 | CODA | Coda Octopus Group, Inc. | aerospace_defense | 102 | 29 | yes | 566K |  | pass | insiders 52% | Duet | done: Watch buy 6.00 |
| G-1193 | BBCI | Bradbury Capital Inc. | business_services | 102 |  | no | 487K | yes |  |  | Duet tech large | done: Too hard |
| G-1194 | CRDL | Cardiol Therapeutics Inc. | pharma_biotech | 101 | 0 | no | 396K | yes |  |  | Duet tech large | done: Too hard |
| G-1195 | GUER | Guerrilla RF, Inc. | semiconductors | 101 | 32 | no | 938K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1196 | MNTK | Montauk Renewables, Inc. | utilities | 101 | 193 | yes | 518K |  | pass | insiders 56% | Duet | done: Too hard |
| G-1197 | ZKIN | ZK International Group Co., Ltd. | industrial_machinery | 101 | 32 | no | 24K |  |  | losing money; thin trading ~$24K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1198 | KEQU | KEWAUNEE SCIENTIFIC CORP /DE/ | industrial_machinery | 101 | 272 | yes | 208K |  | pass | insiders 20% | Duet | done (consumer large lane, 2026-12-23) |
| G-1199 | NBP | NovaBridge Biosciences | pharma_biotech | 100 |  | no | 299K | yes |  |  | Duet tech large | done: Too hard |
| G-1200 | UPB | Upstream Bio, Inc. | pharma_biotech | 99 | 3 | no | 1,610K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1201 | LFMD | LifeMD, Inc. | healthcare_services | 99 | 149 | no | 2,094K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1202 | TLSA | Tiziana Life Sciences Ltd | pharma_biotech | 99 |  | no | 219K | yes |  |  | Duet tech large | done: Too hard |
| G-1203 | CNTN | Canton Strategic Holdings, Inc. | banks | 98 | 5 | no | 787K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1204 | SVIA | Silvia, Inc. | banks | 98 | 0 | no | 1,521K | yes |  |  | Duet tech large | done: Too hard |
| G-1205 | TONX | TON Strategy Co | banks | 97 | 39 | no | 991K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1206 | OKUR | OnKure Therapeutics, Inc. | pharma_biotech | 97 | 0 | no | 913K | yes |  |  | Duet tech large | done: Too hard |
| G-1207 | ELDN | Eledon Pharmaceuticals, Inc. | pharma_biotech | 97 |  | no | 2,668K | yes |  |  | Duet tech large | done: Too hard |
| G-1208 | UFI | UNIFI INC | apparel_luxury | 97 | 524 | no | 414K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1209 | CHRS | Coherus Oncology, Inc. | pharma_biotech | 96 | 54 | no | 1,614K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1210 | HMR | Heidmar Maritime Holdings Corp. | transportation | 96 | 91 | yes | 865K |  | pass | insiders 3% | Duet | done: Too hard |
| G-1211 | MX | MAGNACHIP SEMICONDUCTOR Corp | semiconductors | 96 | 176 | no | 1,144K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1212 | AIRJ | AirJoule Technologies Corp. | industrial_machinery | 96 |  | no | 2,036K | yes |  |  | Duet tech large | done: Too hard |
| G-1213 | AUBN | AUBURN NATIONAL BANCORPORATION, INC | banks | 96 | 35 | yes | 71K |  | pass | insiders 22% | Duet | done: Watch, buy $13.65 (Duet HC large lane) |
| G-1214 | NERV | Minerva Neurosciences, Inc. | pharma_biotech | 95 | 52 | no | 773K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1215 | TVGN | Tevogen Inc. | pharma_biotech | 95 |  | no | 172K | yes |  |  | Duet tech large | done: Too hard |
| G-1216 | GHG | GreenTree Hospitality Group Ltd. | restaurants_leisure | 94 | 137 | no | 4K |  |  | losing money; thin trading ~$4K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1217 | DMRC | Digimarc Corp | it_services | 94 | 31 | no | 1,236K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1218 | BKKT | Bakkt, Inc. | banks | 93 | 862 | no | 3,414K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1219 | BYFC | BROADWAY FINANCIAL CORP \DE\ | banks | 93 | 40 | yes | 47K |  | pass | insiders 7%; thin trading ~$47K/day | Duet | done: Too hard, uneven profit (Duet HC large lane) |
| G-1220 | PLG | PLATINUM GROUP METALS LTD | materials | 93 |  | no | 561K | yes |  |  | Duet tech large | done: Too hard |
| G-1221 | GNLX | GENELUX Corp | pharma_biotech | 92 | 0 | no | 937K | yes |  |  | Duet tech large | done: Too hard |
| G-1222 | DEFT | Defi Technologies, Inc. | banks | 92 | 56 | yes | 649K |  | fail | dilution 28%/yr; insiders 21%; data gaps: income stmt has duplicate FY2024 (USD and CAD) | Duet | done: Too hard, dilution (Duet HC large lane) |
| G-1223 | ALMU | Aeluma, Inc. | semiconductors | 92 | 4 | no | 2,683K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1224 | RILY | BRC Group Holdings, Inc. | asset_managers_brokers | 92 | 957 | yes | 1,902K |  | pass | insiders 34% | Duet | done: Too hard, negative book, heavy debt (Duet HC large lane) |
| G-1225 | VTVT | vTv Therapeutics Inc. | pharma_biotech | 91 | 37 | no | 687K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1226 | FLWS | 1 800 FLOWERS COM INC | retail | 91 | 1,460 | no | 521K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1227 | STFS | Star Fashion Culture Holdings Ltd | media_entertainment | 91 | 394 | no | 3,728K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1228 | REA | Rare Earths Americas, Inc. | materials | 91 |  | no | 813K | yes |  |  | Duet tech large | done: Too hard |
| G-1229 | LUD | Luda Technology Group Ltd | materials | 91 | 12 | no | 8K |  |  | losing money; thin trading ~$8K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1230 | DAVA | Endava plc | it_services | 91 | 963 | no | 691K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1231 | CATX | Perspective Therapeutics, Inc. | pharma_biotech | 91 | 0 | no | 2,426K | yes |  |  | Duet tech large | done: Too hard |
| G-1232 | OTLK | Outlook Therapeutics, Inc. | pharma_biotech | 90 | 1 | no | 1,709K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1233 | PFX | PhenixFIN Corp | asset_managers_brokers | 90 | 24 | yes | 91K |  | pass | buybacks -2%/yr; insiders 28% | Duet | done: Too hard, results swing with loan values (Duet HC large lane) |
| G-1234 | ATRA | Atara Biotherapeutics, Inc. | pharma_biotech | 90 | 124 | yes | 332K |  | fail | dilution 46%/yr; insiders 5% | Duet | done (HC small lane, Too hard) |
| G-1235 | KMRK | K-TECH SOLUTIONS CO LTD | industrial_machinery | 90 | 35 | no | 28K |  |  | losing money; thin trading ~$28K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1236 | HOVR | New Horizon Aircraft Ltd. | aerospace_defense | 90 |  | no | 707K | yes |  |  | Duet tech large | done: Too hard |
| G-1237 | INSE | Inspired Entertainment, Inc. | software | 89 | 257 | no | 2,065K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1238 | GOW | GOWell Energy Technology | industrial_machinery | 89 |  | no | 50K | yes |  |  | Duet tech large | done: Too hard |
| G-1239 | LCU | Lion Copper Corp. | materials | 89 |  | yes | 453K | yes | fail | dilution 17%/yr; insiders 47% | Duet tech large | done: Too hard |
| G-1240 | AKBA | Akebia Therapeutics, Inc. | pharma_biotech | 89 | 197 | no | 2,846K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1241 | STXS | Stereotaxis, Inc. | medical_devices | 89 | 32 | no | 1,075K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1242 | UBCP | UNITED BANCORP INC /OH/ | banks | 89 | 34 | yes | 92K |  | pass | insiders 10% | Duet | done: Watch, buy $8.62 (Duet HC large lane) |
| G-1243 | PAL | Proficient Auto Logistics, Inc | transportation | 89 | 459 | no | 2,013K |  |  | losing money | Duet | done: Too hard (losing money, acquisition financed with convertible bonds) |
| G-1244 | FDSB | Fifth District Bancorp, Inc. | banks | 88 | 15 | yes | 116K |  | pass | buybacks -3%/yr; insiders 11% | Duet | done: Too hard, thin profit (Duet HC large lane) |
| G-1245 | EQ | Equillium, Inc. | pharma_biotech | 88 | 4 | no | 555K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1246 | ADAG | Adagene Inc. | pharma_biotech | 88 | 9 | no | 1,504K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1247 | NEOV | NeoVolta Inc. | tech_hardware | 87 | 11 | no | 1,395K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1248 | RTSN | Retension Pharmaceuticals, Inc. | pharma_biotech | 87 |  | no | 887K | yes |  |  | Duet tech large | done: Too hard |
| G-1249 | MOLN | MOLECULAR PARTNERS AG | pharma_biotech | 87 | 3 | no | 25K |  |  | losing money; thin trading ~$25K/day | Duet | done (HC small lane, Too hard) |
| G-1250 | LUCD | Lucid Diagnostics Inc. | medical_devices | 87 | 6 | no | 1,325K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1251 | DOYU | DouYu International Holdings Ltd | internet_platforms | 87 | 521 | no | 76K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1252 | PZG | Paramount Gold Nevada Corp. | materials | 86 | 0 | no | 439K | yes |  |  | Duet tech large | done: Too hard |
| G-1253 | LGL | LGL GROUP INC | tech_hardware | 86 | 3 | no | 73K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1254 | ATOM | Atomera Inc | semiconductors | 86 | 0 | no | 2,206K | yes |  |  | Duet | done: Too hard (loss-making with no revenue) |
| G-1255 | PARK | Park Dental Partners, Inc. | healthcare_services | 86 | 279 | no | 395K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1256 | LENZ | LENZ Therapeutics, Inc. | pharma_biotech | 86 | 12 | no | 1,919K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1257 | NYXH | Nyxoah SA | medical_devices | 86 | 33 | no | 70K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1258 | MB | MASTERBEEF GROUP | restaurants_leisure | 85 | 25 | no | 1,908K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1259 | SKIN | SkinHealth Systems Inc. | medical_devices | 85 | 290 | no | 733K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1260 | RPT | Rithm Property Trust Inc. | real_estate | 85 | 53 | yes | 311K |  | fail | dilution 26%/yr; insiders 1% | Duet | done: Too hard, dilution (Duet HC large lane) |
| G-1261 | MGN | Megan Holdings Ltd. | materials | 85 | 41 | no | 5,040K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1262 | EXOD | Exodus Movement, Inc. | banks | 85 | 111 | no | 145K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1263 | JYNT | JOINT Corp | real_estate | 85 | 59 | yes | 278K |  | pass | insiders 20% | Duet | done: Too hard, short profit record (Duet HC large lane) |
| G-1264 | CEPL | Capstone Energy Plus, Inc. | industrial_machinery | 85 | 98 | no | 626K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1265 | CPBI | Central Plains Bancshares, Inc. | banks | 85 | 31 | yes | 73K |  | pass | buybacks -3%/yr; insiders 10% | Duet | done: Watch, buy $3.81 (Duet HC large lane) |
| G-1266 | MGLD | Marygold Companies, Inc. | banks | 85 | 31 | no | 85K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1267 | DPRO | Draganfly Inc. | aerospace_defense | 85 | 6 | no | 1,788K |  |  | losing money | Duet | done: Too hard |
| G-1268 | PYPD | PolyPid Ltd. | medical_devices | 85 |  | no | 2,659K | yes |  |  | Duet tech large | done: Too hard |
| G-1269 | CRT | CROSS TIMBERS ROYALTY TRUST | energy | 84 | 5 | yes | 130K |  | pass | data gaps: no insider data | Duet | done (consumer large lane, 2026-12-23) |
| G-1270 | FUSB | FIRST US BANCSHARES, INC. | banks | 84 | 42 | yes | 62K |  | pass | buybacks -3%/yr; insiders 19% | Duet | done: Watch, buy $7.47 (Duet HC large lane) |
| G-1271 | GHI | Greystone Housing Impact Investors LP | banks | 84 | 80 | no | 490K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1272 | BEEP | Mobile Infrastructure Corp | real_estate | 83 | 37 | no | 99K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1273 | NICM | NICOLA MINING INC. | materials | 83 | 0 | no | 35K | yes |  | thin trading ~$35K/day | Duet tech large | done: Too hard |
| G-1274 | PMVP | PMV Pharmaceuticals, Inc. | pharma_biotech | 83 |  | no | 1,172K | yes |  |  | Duet tech large | done: Too hard |
| G-1275 | ZURA | Zura Bio Ltd | pharma_biotech | 83 |  | no | 1,846K | yes |  |  | Duet tech large | done: Too hard |
| G-1276 | VELO | Velo3D, Inc. | industrial_machinery | 82 | 64 | no | 4,546K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1277 | SWVL | Swvl Holdings Corp | business_services | 82 | 54 | yes | 111K |  | fail | dilution 17%/yr; insiders 50%; data gaps: balance sheet dated 2021 | Duet | done (HC small lane, Too hard) |
| G-1278 | CNEY | CN ENERGY GROUP. INC. | materials | 82 | 89 | no | 48,918K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1279 | VSA | VisionSys AI Inc | business_services | 82 | 38 | no | 35K |  |  | losing money; thin trading ~$35K/day | Duet | done (HC small lane, Too hard) |
| G-1280 | BNAI | Brand Engagement Network Inc. | it_services | 82 | 2 | no | 64,704K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-1281 | EU | enCore Energy Corp. | materials | 82 | 64 | no | 1,796K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1282 | WW | WW INTERNATIONAL, INC. | business_services | 82 | 646 | no | 2,332K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1283 | ORGO | Organogenesis Holdings Inc. | pharma_biotech | 82 | 352 | no | 994K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1284 | STHO | Star Holdings | real_estate | 82 | 102 | no | 145K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1285 | IPHA | Innate Pharma SA | pharma_biotech | 81 | 6 | no | 16K |  |  | losing money; thin trading ~$16K/day | Duet | done (HC small lane, Too hard) |
| G-1286 | SIEB | SIEBERT FINANCIAL CORP | asset_managers_brokers | 81 | 103 | no | 33K |  |  | losing money; thin trading ~$33K/day | Duet | done: Too hard, uneven profit (Duet HC large lane) |
| G-1287 | NINE | Nine Energy Service, Inc. | energy | 81 | 546 | yes | 128K |  | fail | cash ~4 months of losses; insiders 4% | Duet | done (consumer large lane, 2026-12-23) |
| G-1288 | MAYS | MAYS J W INC | real_estate | 81 | 21 | no | 39K |  |  | losing money; thin trading ~$39K/day | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1289 | SKYX | SKYX Platforms Corp. | tech_hardware | 80 | 116 | no | 337K |  |  | losing money | Duet | done: Too hard (loss-making, under $1) |
| G-1290 | AIIO | ROBO.AI INC. | autos | 80 | 34 | yes | 2,626K |  | fail | cash ~0 months of losses; insiders 2%; data gaps: balance sheet stale (2022) | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1291 | CABA | Cabaletta Bio, Inc. | pharma_biotech | 80 | 0 | no | 8,277K | yes |  |  | Duet tech large | done: Too hard |
| G-1292 | HNNA | HENNESSY ADVISORS INC | asset_managers_brokers | 80 | 33 | yes | 58K |  | pass | insiders 54% | Duet | done: Watch, buy $7.92 (Duet HC large lane) |
| G-1293 | CAPR | CAPRICOR THERAPEUTICS, INC. | pharma_biotech | 80 | 1 | no | 12,897K | yes |  |  | Duet tech large | done: Too hard |
| G-1294 | ASRV | AMERISERV FINANCIAL INC /PA/ | banks | 80 | 70 | yes | 55K |  | pass | insiders 20% | Duet | done: Too hard, thin, uneven profit (Duet HC large lane) |
| G-1295 | SLNH | Soluna Holdings, Inc | banks | 79 | 49 | no | 5,977K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1296 | AFCG | Advanced Flower Capital Inc. | real_estate | 79 | 32 | yes | 274K |  | pass | insiders 38% | Duet | done: Too hard, loan losses (Duet HC large lane) |
| G-1297 | JRSH | Jerash Holdings (US), Inc. | apparel_luxury | 79 | 185 | yes | 826K |  | pass | insiders 25% | Duet | done (consumer large lane, 2026-12-23) |
| G-1298 | CLYD | Clywedog Therapeutics Holdings, Inc. | pharma_biotech | 79 |  |  | 77K | yes |  |  | Duet tech large | done: Too hard |
| G-1299 | HFFG | HF Foods Group Inc. | business_services | 79 | 1,303 | no | 106K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1300 | PNBK | PATRIOT NATIONAL BANCORP INC | banks | 79 | 49 | no | 111K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1301 | KZIA | KAZIA THERAPEUTICS LTD | pharma_biotech | 78 | 1 | no | 916K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1302 | GRO | Brazil Potash Corp. | materials | 78 |  | no | 321K | yes |  |  | Duet tech large | done: Too hard |
| G-1303 | TRBG | Turbogen Ltd. | utilities | 78 |  | no | 48K | yes |  | thin trading ~$48K/day | Duet tech large | done: Too hard |
| G-1304 | MYPS | PLAYSTUDIOS, Inc. | software | 78 | 214 | no | 452K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1305 | BUDA | BUDA JUICE, INC. | beverages | 78 | 16 | yes | 92K |  | pass | insiders 69%; data gaps: only 3 annual years | Duet | done: Too hard, short record (Duet HC large lane) |
| G-1306 | VIRC | VIRCO MFG CORPORATION | building_construction | 78 | 191 | no | 198K |  |  | losing money | Duet | done: Watch buy 3.31 |
| G-1307 | HURA | TuHURA Biosciences, Inc./NV | pharma_biotech | 78 | 0 | no | 740K | yes |  |  | Duet tech large | done: Too hard |
| G-1308 | ARMP | Armata Pharmaceuticals, Inc. | pharma_biotech | 77 | 8 | no | 372K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1309 | HSDT | Solana Co | banks | 77 | 15 | yes | 624K |  | fail (dilution not checked) | cash ~11 months of losses; insiders 4% | Duet | done: Too hard, crypto gains (Duet HC large lane) |
| G-1310 | DFDV | DeFi Development Corp. | banks | 77 | 13 | no | 2,493K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1311 | QMLS | QumulusAI, Inc. | it_services | 77 | 30 | no | 427K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-1312 | FATN | Fatpipe Inc/UT | software | 77 | 21 | yes | 217K |  | pass | insiders 47% | Duet | done: Too hard (earnings ahead of cash) |
| G-1313 | AGPU | AXE COMPUTE INC. | banks | 76 | 11 | no | 1,377K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1314 | FLYX | FLYEXCLUSIVE INC. | transportation | 75 | 429 | no | 198K |  |  | losing money | Duet | done: Too hard (losing money, negative equity) |
| G-1315 | LODE | Comstock Inc. | materials | 75 | 1 | no | 2,136K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1316 | RANI | Rani Therapeutics Holdings, Inc. | pharma_biotech | 75 | 7 | no | 963K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1317 | SRFM | SURF AIR MOBILITY INC. | transportation | 75 | 118 | no | 2,182K |  |  | losing money | Duet | done: Too hard (losing money, NYSE notice, reverse split approved) |
| G-1318 | CPSH | CPS TECHNOLOGIES CORP/DE/ | materials | 75 | 33 | yes | 354K |  | pass | insiders 18% | Duet | done (consumer large lane, 2026-12-23) |
| G-1319 | LSE | Leishen Energy Holding Co., Ltd. | industrial_machinery | 75 | 21 | no | 35K |  |  | losing money; thin trading ~$35K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1320 | CIGL | Concorde International Group Ltd. | business_services | 74 | 10 | no | 662K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1321 | QXL | QUANTUM X LABS INC. | software | 74 | 1 | no | 36,105K | yes |  |  | Duet | done: Too hard (loss-making with no revenue) |
| G-1323 | CING | Cingulate Inc. | pharma_biotech | 74 |  | no | 1,719K | yes |  |  | Duet tech large | done: Too hard |
| G-1322 | OGI | ORGANIGRAM GLOBAL INC. | pharma_biotech | 74 | 238 | yes | 472K |  | fail | dilution 22%/yr; insiders 4% | Duet | done (HC small lane, Too hard) |
| G-1324 | GLBS | GLOBUS MARITIME LTD | transportation | 73 | 55 | yes | 393K |  | pass | insiders 0% | Duet | done: Too hard |
| G-1325 | FNWB | First Northwest Bancorp | banks | 73 | 67 | no | 328K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1326 | NKTX | Nkarta, Inc. | pharma_biotech | 72 | 0 | no | 1,422K | yes |  |  | Duet tech large | done: Too hard |
| G-1327 | AZR | Azora Therapeutics, Inc. (DE) | pharma_biotech | 72 |  | no | 446K | yes |  |  | Duet tech large | done: Too hard |
| G-1328 | NRXS | Neuraxis, INC | medical_devices | 72 | 7 | no | 446K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1329 | ROC | Rank One Computing Corp | software | 72 | 19 | no | 156K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1330 | RGP | RESOURCES CONNECTION, INC. | business_services | 71 | 430 | no | 785K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1331 | ZYBT | Zhengye Biotechnology Holding Ltd | pharma_biotech | 71 | 8 | no | 21K |  |  | losing money; thin trading ~$21K/day | Duet | done (HC small lane, Too hard) |
| G-1332 | COYA | Coya Therapeutics, Inc. | pharma_biotech | 71 | 5 | no | 365K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1333 | FSI | FLEXIBLE SOLUTIONS INTERNATIONAL INC | materials | 71 | 39 | no | 101K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1334 | LAKE | LAKELAND INDUSTRIES INC | medical_devices | 71 | 192 | no | 1,036K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1335 | SLNG | Stabilis Solutions, Inc. | utilities | 71 | 50 | no | 69K |  |  | losing money | Duet | done: Too hard |
| G-1336 | ANIX | Anixa Biosciences Inc | pharma_biotech | 71 | 0 | no | 439K | yes |  |  | Duet tech large | done: Too hard |
| G-1337 | ISPR | Ispire Technology Inc. | food_household | 70 | 93 | no | 24K |  |  | losing money; thin trading ~$24K/day | Duet | done (HC small lane, Too hard) |
| G-1338 | ELOG | Eastern International Ltd. | transportation | 70 | 90 | no | 7,849K |  |  | losing money | Duet | done: Too hard (losing money, new share sales) |
| G-1339 | CBAT | CBAK Energy Technology Ltd | tech_hardware | 70 | 289 | no | 95K |  |  | losing money | Duet | done: Too hard (loss-making, under $1) |
| G-1340 | ZENA | ZenaTech, Inc. | software | 69 | 41 | no | 1,592K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-1341 | OXSQ | Oxford Square Capital Corp. | asset_managers_brokers | 69 | 39 | no | 623K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1342 | GECC | Great Elm Capital Corp. | asset_managers_brokers | 69 | 41 | no | 306K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1343 | HOST | Host Digital Inc. | retail | 69 | 55 | no | 223K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1344 | MHH | Mastech Digital, Inc. | business_services | 68 | 170 | yes | 87K |  | pass | insiders 71% | Duet | done (HC small lane, Too hard) |
| G-1345 | NFE | New Fortress Energy Inc. | utilities | 68 | 1,281 | no | 1,304K |  |  | losing money | Duet | done: Too hard |
| G-1346 | CLST | Catalyst Bancorp, Inc. | banks | 68 | 14 | yes | 80K |  | pass | buybacks -9%/yr; insiders 8% | Duet | done: Too hard, thin, uneven profit (Duet HC large lane) |
| G-1347 | WRAP | WRAP TECHNOLOGIES, INC. | industrial_machinery | 68 | 6 | no | 437K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1348 | CLNN | Clene Inc. | pharma_biotech | 68 | 0 | no | 325K | yes |  |  | Duet tech large | done: Too hard |
| G-1349 | BDTX | Black Diamond Therapeutics, Inc. | pharma_biotech | 67 | 28 | no | 1,309K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1350 | VYGR | Voyager Therapeutics, Inc. | pharma_biotech | 67 | 25 | no | 1,645K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1351 | SOTK | SONO TEK CORP | industrial_machinery | 67 | 22 | yes | 160K |  | pass | insiders 33% | Duet | done (consumer large lane, 2026-12-23) |
| G-1352 | WFCF | Where Food Comes From, Inc. | software | 67 | 25 | yes | 136K |  | pass | buybacks -5%/yr; insiders 87% | Duet | skipped: a safety check stopped the save (mid/small tech lane); leave out |
| G-1353 | NUCL | Eagle Nuclear Energy Corp. | materials | 67 |  | no | 923K | yes |  |  | Duet tech large | done: Too hard |
| G-1354 | AIRS | Airsculpt Technologies, Inc. | healthcare_services | 67 | 148 | no | 745K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1355 | APT | ALPHA PRO TECH LTD | medical_devices | 67 | 64 | yes | 255K |  | pass | buybacks -6%/yr; insiders 18% | Duet | done: Watch, buy $5.57 (Duet HC large lane) |
| G-1356 | MDRN | Modern Mining Technology Corp. | business_services | 67 |  | no | 219K | yes |  |  | Duet tech large | done: Too hard |
| G-1357 | AMTX | AEMETIS, INC | materials | 67 | 259 | no | 1,179K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1358 | AISP | Airship AI Holdings, Inc. | software | 66 | 23 | yes | 503K |  | fail | dilution 19%/yr; insiders 4% | Duet | done: Too hard (fails the micro-cap screen: dilution 19%/yr) |
| G-1359 | AVXL | ANAVEX LIFE SCIENCES CORP. | pharma_biotech | 66 |  | no | 1,554K | yes |  |  | Duet tech large | done: Too hard |
| G-1360 | NTIC | NORTHERN TECHNOLOGIES INTERNATIONAL CORP | industrial_machinery | 66 | 97 | no | 79K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1361 | NTRB | NutriBand Inc. | medical_devices | 66 | 2 | no | 109K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1362 | RC | Ready Capital Corp | real_estate | 66 | 403 | no | 1,720K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1363 | AIRT | AIR T INC | transportation | 66 | 454 | yes | 262K |  | pass | insiders 51% | Duet | done: Too hard |
| G-1364 | FURY | FURY GOLD MINES LTD | materials | 66 |  | no | 98K | yes |  |  | Duet tech large | done: Too hard |
| G-1365 | POM | POMDOCTOR Ltd | retail | 65 | 128 | no | 8,770K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1366 | CSPI | CSP INC /MA/ | it_services | 65 | 58 | no | 177K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1367 | GLND | Greenland Energy Co | energy | 65 |  | no | 1,000K | yes |  |  | Duet tech large | done: Too hard |
| G-1368 | XBIT | XBiotech Inc. | pharma_biotech | 65 | 2 | no | 147K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1369 | YTRA | Yatra Online, Inc. | transportation | 64 | 88 | no | 121K |  |  | losing money | Duet | done: Too hard (losing money, Nasdaq bid-price notice) |
| G-1370 | RDZN | Roadzen Inc. | insurance | 64 | 65 | no | 594K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1371 | FTLF | FITLIFE BRANDS, INC. | pharma_biotech | 64 | 103 | yes | 81K |  | pass | insiders 16% | Duet | done: Watch, buy $1.12 (Duet HC large lane) |
| G-1372 | MRLN | Merlin, Inc. | it_services | 64 | 10 | no | 1,124K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-1373 | CVU | CPI AEROSTRUCTURES INC | aerospace_defense | 64 | 74 | yes | 210K |  | pass | insiders 32% | Duet | done: Too hard |
| G-1374 | VIOT | Viomi Technology Co., Ltd | tech_hardware | 64 | 249 | no | 59K |  |  | losing money | Duet | done: Too hard (loss-making, under $1) |
| G-1375 | HFBL | Home Federal Bancorp, Inc. of Louisiana | banks | 63 | 25 | yes | 56K |  | pass | insiders 31% | Duet | done: Watch, buy $12.03 (Duet HC large lane) |
| G-1376 | QUCY | Quantum Cyber N.V. | pharma_biotech | 63 | 1 | no | 963K | yes |  |  | Duet tech large | done: Too hard |
| G-1377 | JFIN | Jiayin Group Inc. | banks | 63 | 442 | no | 52K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1378 | BCIC | BCP Investment Corp | asset_managers_brokers | 63 | 64 | no | 575K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1379 | MAIA | MAIA Biotechnology, Inc. | pharma_biotech | 63 | 0 | no | 385K | yes |  |  | Duet tech large | done: Too hard |
| G-1380 | CGTX | COGNITION THERAPEUTICS INC | pharma_biotech | 63 |  | no | 642K | yes |  |  | Duet tech large | done: Too hard |
| G-1381 | ALDX | Aldeyra Therapeutics, Inc. | pharma_biotech | 62 |  | no | 1,043K | yes |  |  | Duet tech large | done: Too hard |
| G-1382 | NMAD | NOMAD POWER SOLUTIONS, INC. | pharma_biotech | 62 | 1 | no | 886K | yes |  |  | Duet tech large | done: Too hard |
| G-1383 | GRML | Greenland Mines Ltd | pharma_biotech | 62 |  | no | 3,203K | yes |  |  | Duet tech large | done: Too hard |
| G-1384 | HERE | Here Group Ltd | retail | 62 | 84 | yes | 27K |  | fail | dilution 16%/yr; insiders 4%; data gaps: CNY; thin trading ~$27K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1385 | ASPS | ALTISOURCE PORTFOLIO SOLUTIONS S.A. | business_services | 62 | 193 | no | 66K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1386 | FBIO | Fortress Biotech, Inc. | pharma_biotech | 62 | 71 | yes | 390K |  | fail | dilution 68%/yr; insiders 32% | Duet | done (HC small lane, Too hard) |
| G-1387 | CITR | CitroTech Inc. | materials | 62 | 2 | no | 96K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1388 | MMLP | MARTIN MIDSTREAM PARTNERS L.P. | utilities | 61 | 807 | no | 156K |  |  | losing money | Duet | done: Too hard |
| G-1389 | CTW | CTW | it_services | 61 | 83 | no | 13K |  |  | losing money; thin trading ~$13K/day | Duet | done: Too hard (loss-making) |
| G-1390 | AUC | ATIF Holdings Ltd | business_services | 61 | 4 | no | 1,449K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1391 | SRG | Seritage Growth Properties | real_estate | 61 | 10 | no | 245K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1392 | NCEW | New Century Logistics (BVI) Ltd | transportation | 61 | 49 | no | 59K |  |  | losing money | Duet | claimed (mid/small tech lane) |
| G-1393 | ICG | Intchains Group Ltd | semiconductors | 61 | 8 | no | 40K |  |  | losing money; thin trading ~$40K/day | Duet | done: Too hard (loss-making) |
| G-1394 | SLQT | SelectQuote, Inc. | insurance | 60 | 1,576 | no | 484K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1395 | NCTY | The9 LTD | banks | 60 | 4 | yes | 186K |  | fail | dilution 47%/yr; cash ~0 months of losses; insiders 15%; data gaps: currency CNY | Duet | done: Too hard, trading halted (Duet HC large lane) |
| G-1396 | KULR | KULR Technology Group, Inc. | tech_hardware | 60 | 17 | no | 960K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1397 | IH | iHuman Inc. | business_services | 60 | 113 | no | 17K |  |  | losing money; thin trading ~$17K/day | Duet | done (HC small lane, Too hard) |
| G-1398 | PVL | Permianville Royalty Trust | energy | 60 | 9 | yes | 122K |  | pass | insiders 5% | Duet | done (consumer large lane, 2026-12-23) |
| G-1399 | SEV | Aptera Motors Corp | autos | 60 |  | no | 361K | yes |  |  | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1400 | TREO | Tactical Resources Corp. | materials | 59 |  |  | 341K | yes |  |  | Duet tech large | done: Too hard |
| G-1401 | YIBO | Planet Image International Ltd | tech_hardware | 59 | 69 | no | 5K |  |  | losing money; thin trading ~$5K/day | Duet | done: Too hard (loss-making) |
| G-1402 | GNSS | Genasys Inc. | tech_hardware | 59 | 61 | yes | 259K |  | pass | insiders 11% | Duet | done: Too hard (debt due within a year, thin equity) |
| G-1403 | BSIN | BIG SKY INDUSTRIAL INC. | energy | 59 | 7 | no | 2,685K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1404 | VAI | Valor Energy Inc | business_services | 59 | 2 | no | 135K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1405 | NRT | NORTH EUROPEAN OIL ROYALTY TRUST | energy | 58 | 10 | yes | 188K |  | pass | insiders 3% | Duet | done (consumer large lane, 2026-12-23) |
| G-1406 | BYRN | Byrna Technologies Inc. | tech_hardware | 58 | 96 | no | 573K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1407 | NORD | Nordicus Partners Corp | pharma_biotech | 58 | 0 | no | 111K | yes |  |  | Duet tech large | done: Too hard |
| G-1408 | VENU | Venu Holding Corp | restaurants_leisure | 58 | 19 | no | 922K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1409 | CMCM | Cheetah Mobile Inc. | software | 58 | 122 | no | 31K |  |  | losing money; thin trading ~$31K/day | Duet | done: Too hard (loss-making) |
| G-1410 | TGEN | TECOGEN INC. | industrial_machinery | 58 | 25 | no | 1,595K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1411 | SKIL | Skillsoft Corp. | software | 58 | 421 | no | 11,567K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1412 | GEG | Great Elm Group, Inc. | software | 57 | 21 | no | 34K |  |  | losing money; thin trading ~$34K/day | Duet | done: Too hard (loss-making) |
| G-1413 | CULP | CULP INC | apparel_luxury | 57 | 206 | yes | 292K |  | pass | insiders 12% | Duet | done (consumer large lane, 2026-12-23) |
| G-1414 | CURR | Currenc Group Inc. | business_services | 57 | 55 | no | 1,691K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1415 | VRCA | Verrica Pharmaceuticals Inc. | pharma_biotech | 57 | 23 | no | 313K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1416 | COE | 51Talk Online Education Group | business_services | 57 | 97 | no | 97K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1417 | QTEX | QTREX Quantum Ltd. | medical_devices | 57 | 2 | no | 3,564K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1418 | CTOR | CITIUS ONCOLOGY, INC. | pharma_biotech | 57 | 6 | no | 165K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1419 | AMPG | AmpliTech Group, Inc. | tech_hardware | 57 | 25 | no | 822K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1420 | XLO | Xilio Therapeutics, Inc. | pharma_biotech | 57 | 59 | no | 67K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1421 | APXC | APEX CRITICAL METALS CORP. | materials | 56 |  | no | 49K | yes |  | thin trading ~$49K/day | Duet tech large | done: Too hard |
| G-1422 | INSG | INSEEGO CORP. | tech_hardware | 56 | 179 | no | 858K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1423 | DTI | Drilling Tools International Corp | industrial_machinery | 56 | 155 | no | 206K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1424 | PXS | Pyxis Tankers Inc. | transportation | 56 | 45 | yes | 484K |  | pass | buybacks -6%/yr; insiders 2% | Duet | done: Too hard |
| G-1425 | HYPR | Hyperfine, Inc. | medical_devices | 56 | 19 | no | 492K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1426 | PDSB | PDS Biotechnology Corp | pharma_biotech | 56 |  | no | 2,223K | yes |  |  | Duet tech large | done: Too hard |
| G-1427 | ZJK | ZJK Industrial Co., Ltd. | industrial_machinery | 56 | 76 | yes | 116K |  | pass | insiders 0%; data gaps: no balance sheet (empty twice) | Duet | done (consumer large lane, 2026-12-23) |
| G-1428 | GMM | Global Mofy AI Ltd | internet_platforms | 56 | 2,135 | no | 1,003K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-1429 | PCLA | PicoCELA Inc. | tech_hardware | 56 |  | no | 64K | yes |  |  | Duet tech large | done: Too hard |
| G-1430 | ELOX | Eloxx Pharmaceuticals, Inc. | pharma_biotech | 55 | 0 | no | 206K | yes |  |  | Duet tech large | done: Too hard |
| G-1431 | DIT | AMCON DISTRIBUTING CO | business_services | 55 | 3,196 | yes | 59K |  | pass | insiders 75% | Duet | done (HC small lane, Too hard) |
| G-1432 | RENT | Rent the Runway, Inc. | retail | 55 | 374 | no | 569K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1433 | SERA | SERA PROGNOSTICS, INC. | healthcare_services | 55 | 0 | no | 96K | yes |  |  | Duet tech large | done: Too hard |
| G-1434 | GOSS | Gossamer Bio, Inc. | pharma_biotech | 55 | 78 | no | 2,971K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1435 | ECOR | electroCore, Inc. | medical_devices | 55 | 38 | no | 724K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1436 | CLLS | Cellectis S.A. | pharma_biotech | 55 | 13 | no | 36K |  |  | losing money; thin trading ~$36K/day | Duet | done (HC small lane, Too hard) |
| G-1437 | SNT | Senstar Technologies Corp | tech_hardware | 54 | 40 | yes | 150K |  | pass | insiders 0% | Duet | done: Too hard (profits too thin) |
| G-1438 | NAKA | Nakamoto Inc. | banks | 54 | 43 | no | 767K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1439 | LINK | INTERLINK ELECTRONICS INC | tech_hardware | 54 | 13 | no | 239K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1440 | AASE | Agassi Sports Entertainment Corp. | retail | 54 |  | no | 352K | yes |  |  | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1441 | KBSX | FST Corp. | industrial_machinery | 54 | 39 | yes | 8K |  | pass | insiders 7%; thin trading ~$8K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1442 | EDHL | Everbright Digital Holding Ltd. | media_entertainment | 54 | 2 | no | 8,259K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1443 | IMDX | Insight Molecular Diagnostics Inc. | pharma_biotech | 53 | 2 | no | 321K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1444 | APLM | Apollomics Inc. | pharma_biotech | 53 | 12 | no | 97K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1445 | SPRO | Spero Therapeutics, Inc. | pharma_biotech | 53 | 42 | no | 460K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1446 | CANG | Cango Inc. | banks | 53 | 117 | no | 1,318K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1447 | INKT | MiNK Therapeutics, Inc. | pharma_biotech | 53 | 0 | no | 190K | yes |  |  | Duet tech large | done: Too hard |
| G-1448 | USIO | Usio, Inc. | payments | 53 | 95 | no | 285K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1449 | TCBS | Texas Community Bancshares, Inc. | banks | 53 | 17 | yes | 222K |  | pass | insiders 26% | Duet | done: Too hard, uneven profit (Duet HC large lane) |
| G-1450 | BWEN | BROADWIND, INC. | materials | 53 | 118 | no | 348K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1451 | LNSR | LENSAR, Inc. | medical_devices | 53 | 60 | yes | 249K |  | fail | cash ~4 months of losses; insiders 20% | Duet | done (HC small lane, Too hard) |
| G-1452 | AMBR | Amber International Holding Ltd | banks | 52 | 54 | yes | 2,170K |  | fail | dilution 20%/yr; insiders 0%; data gaps: no insider change given | Duet | done: Too hard, dilution (Duet HC large lane) |
| G-1453 | VIVO | VivoPower PLC | banks | 52 | 3 | no | 583K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1454 | OPXS | Optex Systems Holdings Inc | industrial_machinery | 52 | 45 | yes | 288K |  | pass | insiders 20% | Duet | done (consumer large lane, 2026-12-23) |
| G-1455 | JELD | JELD-WEN Holding, Inc. | building_construction | 52 | 3,141 | no | 833K |  |  | losing money | Duet | done: Too hard |
| G-1456 | NVX | NOVONIX Ltd | tech_hardware | 52 | 28 | no | 46K |  |  | losing money; thin trading ~$46K/day | Duet | done: Too hard (loss-making) |
| G-1457 | MCHX | MARCHEX INC | software | 52 | 48 | no | 59K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1458 | MRDN | Meridian Holdings Inc./NV | software | 52 | 196 | no | 185K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1459 | CUE | Cue Biopharma, Inc. | pharma_biotech | 52 | 38 | no | 8,566K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1460 | INVE | INVE Technologies, Inc. | tech_hardware | 52 | 22 | no | 473K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1461 | DTCX | Datacentrex, Inc. | it_services | 51 | 13 | no | 124K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1462 | GRWG | GrowGeneration Corp. | retail | 51 | 163 | no | 285K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1463 | LITB | LightInTheBox Holding Co., Ltd. | retail | 51 | 220 | yes | 14K |  | fail | dilution 80%/yr; insiders 10%; thin trading ~$14K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1464 | TACT | TRANSACT TECHNOLOGIES INC | tech_hardware | 51 | 54 | no | 73K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1465 | OM | Outset Medical, Inc. | medical_devices | 51 | 122 | no | 324K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1466 | CLPR | Clipper Realty Inc. | real_estate | 51 | 154 | no | 335K |  |  | losing money | Duet | done: Too hard, leverage (Duet HC large lane) |
| G-1467 | HOWL | Werewolf Therapeutics, Inc. | pharma_biotech | 51 | 21 | no | 244K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1468 | RGS | REGIS CORP | business_services | 50 | 221 | yes | 416K |  | pass | insiders 21% | Duet | done (HC small lane, Too hard) |
| G-1469 | CRBP | Corbus Pharmaceuticals Holdings, Inc. | pharma_biotech | 50 | 0 | no | 1,654K | yes |  |  | Duet tech large | done: Too hard |
| G-1470 | TNXP | Tonix Pharmaceuticals Holding Corp. | pharma_biotech | 50 | 44 | no | 2,277K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1471 | SPWR | SunPower Inc. | building_construction | 50 | 599 | no | 5,441K |  |  | losing money | Duet | done: Too hard |
| G-1472 | TNYA | Tenaya Therapeutics, Inc. | pharma_biotech | 49 | 3 | no | 1,147K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1473 | NTWK | NETSOL TECHNOLOGIES INC | software | 49 | 76 | yes | 374K |  | pass | insiders 25% | Duet | skipped: a safety check stopped the save (mid/small tech lane); leave out |
| G-1474 | NRDY | Nerdy Inc. | business_services | 49 | 175 | no | 86K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1475 | JZXN | Jiuzi Holdings, Inc. | retail | 49 | 909 | no | 47K |  |  | losing money; thin trading ~$47K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1476 | OESX | ORION ENERGY SYSTEMS, INC. | tech_hardware | 49 | 94 | no | 248K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1477 | ELUT | ELUTIA INC. | pharma_biotech | 48 | 10 | yes | 187K |  | fail | dilution 44%/yr; insiders 4% | Duet | done (HC small lane, Too hard) |
| G-1478 | VTSI | VirTra, Inc | industrial_machinery | 48 | 20 | no | 331K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1479 | VOC | VOC Energy Trust | energy | 48 | 10 | yes | 146K |  | pass | insiders 1% | Duet | done (consumer large lane, 2026-12-23) |
| G-1480 | DWSN | DAWSON GEOPHYSICAL CO | energy | 48 | 93 | no | 130K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1481 | LXEH | Lixiang Education Holding Co. Ltd. | business_services | 48 | 63 | no | 34K |  |  | losing money; thin trading ~$34K/day | Duet | done (HC small lane, Too hard) |
| G-1482 | MREO | Mereo BioPharma Group plc | pharma_biotech | 48 | 1 | no | 185K | yes |  |  | Duet tech large | done: Too hard |
| G-1483 | SPAI | Safe Pro Group Inc. | software | 47 | 5 | no | 303K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1484 | WETO | Wetour Robotics Ltd | transportation | 47 | 136 | no | 15,381K |  |  | losing money | Duet | claimed (mid/small tech lane) |
| G-1485 | UP | Wheels Up Experience Inc. | transportation | 47 | 701 | no | 253K |  |  | losing money | Duet | claimed (mid/small tech lane) |
| G-1486 | FTEK | FUEL TECH, INC. | industrial_machinery | 47 | 28 | no | 112K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1487 | OSTX | OS Therapies Inc | pharma_biotech | 47 |  | no | 294K | yes |  |  | Duet tech large | done: Too hard |
| G-1488 | ONEN | ONE Nuclear Energy Inc. | utilities | 46 |  | yes | 24K | yes | fail | buybacks -7%/yr; insiders 84%; thin trading ~$24K/day | Duet tech large | done: Too hard |
| G-1489 | TENX | TENAX THERAPEUTICS, INC. | pharma_biotech | 46 | 0 | no | 1,454K | yes |  |  | Duet tech large | done: Too hard |
| G-1490 | HRTX | HERON THERAPEUTICS, INC. /DE/ | pharma_biotech | 46 | 148 | no | 910K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1491 | FBDT | First Breach, Inc. | industrial_machinery | 46 | 1 | no | 240K | yes |  |  | Duet tech large | done: Too hard |
| G-1492 | SER | Serina Therapeutics, Inc. | pharma_biotech | 46 | 0 | no | 1,848K | yes |  |  | Duet tech large | done: Too hard |
| G-1493 | OWLS | OBOOK HOLDINGS INC. | software | 46 | 4 | no | 55K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-1494 | USGO | U.S. GoldMining Inc. | materials | 46 |  | no | 660K | yes |  |  | Duet tech large | done: Too hard |
| G-1495 | DSWL | DESWELL INDUSTRIES INC | materials | 46 | 61 | yes | 10K |  | pass | insiders 71%; thin trading ~$10K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1496 | CTM | Castellum, Inc. | business_services | 46 | 55 | no | 245K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1497 | RTB | RTB Digital, Inc. | business_services | 45 | 11 | no | 102K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1498 | MBBC | Marathon Bancorp, Inc. /MD/ | banks | 45 | 9 | yes | 33K |  | fail | dilution 21%/yr; insiders 12%; thin trading ~$33K/day | Duet | done: Too hard, thin, uneven profit (Duet HC large lane) |
| G-1499 | SKYA | SkyAI, Inc. | banks | 45 | 13 | no | 785K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1500 | CBUS | Cibus, Inc. | materials | 45 | 5 | no | 216K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1501 | POCI | PRECISION OPTICS CORPORATION, INC. | medical_devices | 45 | 33 | no | 98K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1502 | TLPH | TALPHERA, INC. | pharma_biotech | 45 | 0 | no | 120K | yes |  |  | Duet tech large | done: Too hard |
| G-1503 | COCH | Envoy Medical, Inc. | medical_devices | 45 | 0 | no | 174K | yes |  |  | Duet tech large | done: Too hard |
| G-1504 | WWR | WESTWATER RESOURCES, INC. | materials | 44 |  | no | 259K | yes |  |  | Duet tech large | done: Too hard |
| G-1505 | ANTA | Antalpha Platform Holding Co | payments | 44 | 73 | yes | 21K |  | pass | insiders 10%; thin trading ~$21K/day | Duet | done: Too hard, short record (Duet HC large lane) |
| G-1506 | GMHS | Gamehaus Holdings Inc. | it_services | 44 | 147 | yes | 89K |  | pass | buybacks -6%/yr; insiders 16% | Duet | done: Too hard (profits too thin, new listing through a blank-check merger) |
| G-1507 | FRMM | FORUM MARKETS Inc | banks | 44 | 9 | no | 341K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1508 | KFFB | Kentucky First Federal Bancorp | banks | 44 | 12 | yes | 15K |  | pass | insiders 6%; thin trading ~$15K/day | Duet | done: Too hard, thin, uneven profit (Duet HC large lane) |
| G-1509 | SAIH | SAIHEAT Ltd | banks | 44 | 1 | no | 138K | yes |  |  | Duet tech large | done: Too hard |
| G-1510 | AIOK | AI OKTO Corp. | transportation | 44 |  |  | 848K | yes |  |  | Duet tech large | done: Too hard |
| G-1511 | RNTX | Rein Therapeutics, Inc. | pharma_biotech | 44 | 0 | no | 176K | yes |  |  | Duet tech large | done: Too hard |
| G-1512 | MATH | Metalpha Technology Holding Ltd | banks | 44 | 44 | yes | 156K |  | fail | dilution 17%/yr; insiders 25%; data gaps: balance sheet stale (2020-03-31) | Duet | done: Too hard, data can't be checked (Duet HC large lane) |
| G-1513 | GRDX | GridAI Power Corp. | utilities | 44 | 0 | no | 324K | yes |  |  | Duet tech large | done: Too hard |
| G-1514 | BRIA | BrilliA Inc | apparel_luxury | 43 | 49 | no | 11K |  |  | losing money; thin trading ~$11K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1515 | MIST | Milestone Pharmaceuticals Inc. | pharma_biotech | 43 | 5 | no | 593K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1516 | SJ | Scienjoy Holding Corp | it_services | 43 | 173 | no | 6K |  |  | losing money; thin trading ~$6K/day | Duet | done: Too hard (loss-making) |
| G-1517 | RNXT | RenovoRx, Inc. | medical_devices | 43 | 3 | no | 209K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1518 | BRID | BRIDGFORD FOODS CORP | food_household | 43 | 228 | no | 19K |  |  | losing money; thin trading ~$19K/day | Duet | done (HC small lane, Too hard) |
| G-1519 | SGLD | Scorpio Gold Corp | materials | 43 |  | no | 48K | yes |  | thin trading ~$48K/day | Duet tech large | done: Too hard |
| G-1520 | SDEV | Stablecoin Development Corp | banks | 43 | 42 | yes | 1,006K |  | fail | dilution 758%/yr; cash ~4 months of losses; insiders 5% | Duet | done: Too hard, dilution (Duet HC large lane) |
| G-1521 | TRT | TRIO-TECH INTERNATIONAL | industrial_machinery | 43 | 66 | yes | 468K |  | pass | insiders 36% | Duet | done (consumer large lane, 2026-12-23) |
| G-1522 | MNTS | Momentus Inc. | aerospace_defense | 43 | 9 | no | 1,403K |  |  | losing money | Duet | done: Too hard |
| G-1523 | SORA | AsiaStrategy | business_services | 43 | 11 | yes | 7K |  | pass | data gaps: no balance sheet (empty twice); no insider data; thin trading ~$7K/day | Duet | done (HC small lane, Too hard) |
| G-1524 | SCOR | COMSCORE, INC. | business_services | 42 | 334 | yes | 94K |  | pass | insiders 6% | Duet | done (HC small lane, Too hard) |
| G-1525 | AERT | Aeries Technology, Inc. | business_services | 42 | 77 | yes | 435K |  | fail | dilution 47%/yr; insiders 70% | Duet | done (HC small lane, Too hard) |
| G-1526 | EMPD | Empery Digital Inc. | banks | 42 | 0 | no | 799K | yes |  |  | Duet tech large | done: Too hard |
| G-1527 | AIRG | AIRGAIN INC | tech_hardware | 42 | 53 | no | 145K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1528 | NPT | Texxon Holding Ltd | business_services | 42 | 484 | no | 5K |  |  | losing money; thin trading ~$5K/day | Duet | done (HC small lane, Too hard) |
| G-1529 | YDDL | One & one Green Technologies. INC | business_services | 42 | 33 | yes | 20K |  | pass | data gaps: no balance sheet and no insider holdings (empty/null after r; thin trading ~$20K/day | Duet | done (HC small lane, Too hard) |
| G-1530 | WIMI | WiMi Hologram Cloud Inc. | software | 42 | 109 | yes | 31,312K |  | pass | buybacks -52%/yr; insiders 0%; data gaps: no balance sheet; CNY | Duet | done: Too hard (loss-making operations; profit from investment gains) |
| G-1531 | GRCE | Grace Therapeutics, Inc. | pharma_biotech | 42 | 0 | no | 249K | yes |  |  | Duet tech large | done: Too hard |
| G-1532 | ESYN | EnerSyn Global Inc. | healthcare_services | 42 | 0 | no | 4,981K | yes |  |  | Duet tech large | done: Too hard |
| G-1533 | TPCS | TECHPRECISION CORP | industrial_machinery | 42 | 32 | no | 275K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1534 | OFS | OFS Capital Corp | asset_managers_brokers | 42 | 31 | no | 161K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1535 | KTN | STRUCTURED PRODUCTS CORP CRED ENHANCE CO | banks | 42 |  | no | 60K | yes |  |  | Duet tech large | excluded: not common stock |
| G-1536 | CRDF | Cardiff Oncology, Inc. | pharma_biotech | 41 | 1 | no | 404K | yes |  |  | Duet tech large | done: Too hard |
| G-1537 | IBIO | iBio, Inc. | pharma_biotech | 41 | 1 | no | 1,049K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1538 | UG | UNITED GUARDIAN INC | food_household | 41 | 12 | yes | 115K |  | pass | insiders 36% | Duet | done: Watch, buy $5.75 (Duet HC large lane) |
| G-1539 | PRPO | Precipio, Inc. | industrial_machinery | 41 | 28 | no | 294K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1540 | ENRD | Einride AB | it_services | 41 |  | yes | 336K | yes | fail | insiders 10% | Duet | done: Too hard (fails the micro-cap screen: no revenue in Webull data; profit likely from blank-check trust income [Inference]) |
| G-1541 | BOF | BranchOut Food Inc. | food_household | 41 | 15 | no | 105K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1542 | CAN | Canaan Inc. | banks | 41 | 306 | no | 1,649K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1543 | MAMO | Massimo Group | autos | 41 | 63 | yes | 23K |  | pass | insiders 78%; thin trading ~$23K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1544 | XBP | XBP Global Holdings, Inc. | business_services | 41 | 779 | no | 132K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1545 | AVAT | Avalanche Treasury Corp | banks | 41 |  | yes | 247K |  | fail | dilution 1660%/yr; insiders 10%; data gaps: only 3 annual years | Duet | done: Too hard, dilution (Duet HC large lane) |
| G-1546 | HOUR | Hour Loop, Inc | retail | 40 | 152 | yes | 10K |  | pass | insiders 95%; thin trading ~$10K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1547 | XTIA | XTI Aerospace, Inc. | it_services | 40 | 114 | no | 962K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1548 | VATE | INNOVATE Corp. | industrial_machinery | 40 | 1,664 | yes | 455K |  | fail | dilution 19%/yr; cash ~1 months of losses; insiders 60% | Duet | done (consumer large lane, 2026-12-23) |
| G-1549 | SUIG | SUI Group Holdings Ltd. | banks | 40 | 2 | no | 277K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1550 | MBOT | Microbot Medical Inc. | medical_devices | 40 | 0 | no | 789K | yes |  |  | Duet tech large | done: Too hard |
| G-1552 | NMRA | Neumora Therapeutics, Inc. | pharma_biotech | 40 |  | no | 1,016K | yes |  |  | Duet tech large | done: Too hard |
| G-1551 | DXR | DAXOR CORP | medical_devices | 40 | 0 | yes | 86K | yes | fail | insiders 50% | Duet | done (HC small lane, Too hard) |
| G-1553 | TROO | Troops, Inc. /Cayman Islands/ | banks | 40 | 11 | no | 2,043K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1554 | CCEL | CRYO CELL INTERNATIONAL INC | healthcare_services | 40 | 31 | no | 54K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1555 | INCR | Intercure Ltd. | pharma_biotech | 40 | 101 | no | 53K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1556 | TIL | Instil Bio, Inc. | pharma_biotech | 40 | 0 | no | 252K | yes |  |  | Duet tech large | done: Too hard |
| G-1557 | IMA | ImageneBio, Inc. | pharma_biotech | 40 | 0 | no | 143K | yes |  |  | Duet tech large | done: Too hard |
| G-1558 | AEC | ANFIELD ENERGY INC. | materials | 40 | 2 | no | 87K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1559 | AACG | ATA Creativity Global | business_services | 39 | 47 | no | 17K |  |  | losing money; thin trading ~$17K/day | Duet | done (HC small lane, Too hard) |
| G-1560 | ONMD | OneMedNet Corp | life_science_tools | 39 | 2 | no | 90K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1561 | ACFN | ACORN ENERGY, INC. | business_services | 39 | 10 | yes | 179K |  | pass | insiders 29% | Duet | done (HC small lane, Too hard) |
| G-1562 | ZOOZ | ZOOZ Strategy Ltd. | industrial_machinery | 39 | 19 | no | 227K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1563 | PEW | GrabAGun Digital Holdings Inc. | retail | 39 | 100 | no | 417K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1564 | VHC | VirnetX Holding Corp | real_estate | 38 | 0 | no | 131K | yes |  |  | Duet tech large | done: Too hard |
| G-1565 | APWC | ASIA PACIFIC WIRE & CABLE CORP LTD | materials | 38 | 563 | yes | 8K |  | pass | insiders 1%; thin trading ~$8K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1566 | SPCB | SuperCom Ltd | semiconductors | 38 | 18 | yes | 357K |  | fail | dilution 200%/yr; insiders 15% | Duet | done: Too hard (fails the micro-cap screen: dilution 200%/yr) |
| G-1567 | HBIO | HARVARD BIOSCIENCE INC | industrial_machinery | 38 | 89 | no | 117K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1568 | ALPS | Alps Group Inc | healthcare_services | 38 |  | no | 82K | yes |  |  | Duet tech large | done: Too hard |
| G-1569 | XHLD | TEN Holdings, Inc. | business_services | 38 | 4 | no | 703K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1570 | ELBM | Electra Battery Materials Corp | materials | 38 |  | no | 89K | yes |  |  | Duet tech large | done: Too hard |
| G-1571 | YAAS | Youxin Technology Ltd | software | 38 | 2 | no | 17,296K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-1572 | WATT | Energous Corp | tech_hardware | 38 | 13 | no | 1,406K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1573 | LIDR | AEye, Inc. | autos | 37 | 1 | no | 9,368K | yes |  |  | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1574 | FSP | FRANKLIN STREET PROPERTIES CORP /MA/ | real_estate | 37 | 104 | no | 444K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1575 | RML | Resolution Minerals Ltd | materials | 37 |  | no | 44K | yes |  | thin trading ~$44K/day | Duet tech large | done: Too hard |
| G-1576 | WETH | Wetouch Technology Inc. | tech_hardware | 37 | 49 | yes | 57K |  | fail | dilution 86%/yr; insiders 9% | Duet | done: Too hard (fails the micro-cap screen: dilution 86%/yr) |
| G-1577 | JG | Aurora Mobile Ltd | internet_platforms | 37 | 60 | yes | 44K |  | pass | insiders 3%; thin trading ~$44K/day | Duet | done: Too hard (profits too thin, thin trading) |
| G-1578 | THCH | TH International Ltd | restaurants_leisure | 37 | 169 | no | 33K |  |  | losing money; thin trading ~$33K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1579 | DGNX | Diginex Ltd | it_services | 36 | 6 | no | 207K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-1580 | ATLX | Atlas Lithium Corp | materials | 36 | 0 | no | 257K | yes |  |  | Duet tech large | done: Too hard |
| G-1581 | PHUN | Phunware, Inc. | it_services | 36 | 3 | no | 102K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1582 | AIAI | AIAI Holdings Corp | it_services | 36 |  |  | 502K | yes |  |  | Duet tech large | done: Too hard |
| G-1583 | NSYS | NORTECH SYSTEMS INC | tech_hardware | 36 | 127 | yes | 106K |  | pass | insiders 19% | Duet | done: Too hard (profits too thin, debt) |
| G-1584 | NAAS | NaaS Technology Inc. | retail | 36 | 30 | no | 13K |  |  | losing money; thin trading ~$13K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1585 | HGBL | Heritage Global Inc. | business_services | 35 | 51 | no | 110K |  |  | losing money | Duet tech large | done: Too hard |
| G-1586 | GGR | Gogoro Inc. | autos | 35 | 378 | no | 110K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1587 | DAIO | DATA I/O CORP | industrial_machinery | 35 | 20 | no | 76K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1588 | CAST | FreeCast, Inc. | it_services | 35 | 1 | no | 180K | yes |  |  | Duet tech large | done: Too hard |
| G-1589 | STEX | Streamex Corp. | asset_managers_brokers | 35 | 0 | no | 188K | yes |  |  | Duet tech large | done: Too hard |
| G-1590 | MLCI | Mount Logan Capital Inc. | asset_managers_brokers | 35 | 1 | yes | 146K |  | pass | insiders 12%; data gaps: no balance sheet; income stmt latest FY2024 | Duet | done: Too hard, data can't be checked (Duet HC large lane) |
| G-1591 | NTIP | NETWORK-1 TECHNOLOGIES, INC. | real_estate | 35 | 0 | no | 34K | yes |  | thin trading ~$34K/day | Duet tech large | done: Too hard |
| G-1592 | ELTK | ELTEK LTD | tech_hardware | 35 | 47 | no | 34K |  |  | losing money; thin trading ~$34K/day | Duet | done: Too hard (loss-making) |
| G-1593 | BMEA | Biomea Fusion, Inc. | pharma_biotech | 35 |  | no | 440K | yes |  |  | Duet tech large | done: Too hard |
| G-1594 | INVZ | Innoviz Technologies Ltd. | autos | 35 | 50 | no | 647K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1595 | VGAS | Verde Clean Fuels, Inc. | materials | 35 |  | no | 12,423K | yes |  |  | Duet tech large | done: Too hard |
| G-1596 | CKX | CKX LANDS, INC. | energy | 35 | 1 | yes | 339K | yes | fail | insiders 15% | Duet tech large | done: Too hard |
| G-1597 | CPHI | CHINA PHARMA HOLDINGS, INC. | pharma_biotech | 35 | 4 | no | 55K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1598 | SMXT | SolarMax Technology, Inc. | building_construction | 35 | 78 | no | 749K |  |  | losing money | Duet | done: Too hard |
| G-1599 | BGSF | BGSF, INC. | business_services | 35 | 90 | no | 44K |  |  | losing money; thin trading ~$44K/day | Duet | done (HC small lane, Too hard) |
| G-1600 | BATL | BATTALION OIL CORP | energy | 34 | 165 | no | 688K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1601 | GANX | Gain Therapeutics, Inc. | pharma_biotech | 34 | 0 | no | 728K | yes |  |  | Duet tech large | done: Too hard |
| G-1602 | GRAN | Grande Group Ltd/HK | banks | 34 | 3 | no | 61K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1603 | AAME | ATLANTIC AMERICAN CORP | insurance | 34 | 215 | yes | 66K |  | pass | insiders 80% | Duet | done: Too hard, late filings, delisting notice (Duet HC large lane) |
| G-1604 | MIND | MIND TECHNOLOGY, INC | aerospace_defense | 34 | 28 | no | 303K |  |  | losing money | Duet tech large | done: Too hard |
| G-1605 | CNXU | Conexeu Sciences Inc. | medical_devices | 34 |  | no | 672K | yes |  |  | Duet tech large | done: Too hard |
| G-1606 | SOGP | Sound Group Inc. | internet_platforms | 34 | 231 | yes | 183K |  | pass | buybacks -3%/yr; insiders 22% | Duet | done: Too hard (recent results not verifiable) |
| G-1607 | ZEPP | Zepp Health Corp | tech_hardware | 34 | 269 | no | 97K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-1608 | RFL | Rafael Holdings, Inc. | pharma_biotech | 34 | 1 | no | 57K | yes |  |  | Duet tech large | done: Too hard |
| G-1609 | AXIL | Axil Brands, Inc. | food_household | 34 | 30 | yes | 55K |  | pass | buybacks -23%/yr; insiders 25% | Duet | done: Too hard, share count unclear (Duet HC large lane) |
| G-1610 | TELA | TELA Bio, Inc. | medical_devices | 33 | 78 | no | 41K |  |  | losing money; thin trading ~$41K/day | Duet | done (HC small lane, Too hard) |
| G-1611 | PN | PN Smart Energy Ltd | business_services | 33 | 148 | no | 81K |  |  | losing money | Duet tech large | done: Too hard |
| G-1612 | NEPH | NEPHROS INC | medical_devices | 33 | 22 | yes | 225K |  | pass | insiders 16% | Duet | done: Too hard, short profit record (Duet HC large lane) |
| G-1613 | PMN | ProMIS Neurosciences Inc. | pharma_biotech | 33 | 0 | no | 369K | yes |  |  | Duet tech large | done: Too hard |
| G-1614 | ODYS | Odysight.ai Inc. | it_services | 33 | 1 | no | 35K |  |  | losing money; thin trading ~$35K/day | Duet | done: Too hard (loss-making) |
| G-1615 | IDN | Intellicheck, Inc. | software | 33 | 24 | yes | 587K |  | pass | insiders 14% | Duet | done: Too hard (largest customer cutting volumes) |
| G-1616 | BLIV | BeLive Holdings | it_services | 33 | 1 | no | 53K | yes |  |  | Duet tech large | done: Too hard |
| G-1617 | HHS | HARTE HANKS INC | business_services | 33 | 155 | no | 616K |  |  | losing money | Duet tech large | done: Too hard |
| G-1618 | ANGH | Anghami Inc | telecom_cable | 33 | 99 | no | 14K |  |  | losing money; thin trading ~$14K/day | Duet | done: Too hard (loss-making) |
| G-1619 | MYO | MYOMO, INC. | medical_devices | 32 | 46 | no | 190K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1620 | RAVE | RAVE RESTAURANT GROUP, INC. | business_services | 32 | 13 | yes | 116K |  | pass | buybacks -3%/yr; insiders 7% | Duet tech large | done: Watch buy 2.42 |
| G-1621 | CVV | CVD EQUIPMENT CORP | industrial_machinery | 32 | 10 | yes | 181K |  | pass | insiders 22% | Duet | done (consumer large lane, 2026-12-23) |
| G-1622 | SRTS | Sensus Healthcare, Inc. | medical_devices | 32 | 17 | no | 253K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1623 | ADBT | Advasa Holdings, Inc. | software | 32 | 20 | no | 141K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-1624 | PLRX | PLIANT THERAPEUTICS, INC. | pharma_biotech | 32 | 2 | no | 384K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1625 | IPWR | Ideal Power Inc. | semiconductors | 32 | 0 | no | 205K | yes |  |  | Duet tech large | done: Too hard |
| G-1626 | LFS | LEIFRAS Co., Ltd. | business_services | 32 | 76 | yes | 29K |  | pass | insiders 29%; data gaps: currency JPY; thin trading ~$29K/day | Duet tech large | done: Watch buy 1.18 |
| G-1627 | USEA | United Maritime Corp | transportation | 32 | 36 | no | 580K |  |  | losing money | Duet tech large | done: Too hard |
| G-1628 | ARBE | Arbe Robotics Ltd. | it_services | 32 | 2 | no | 261K |  |  | losing money | Duet | done: Too hard (loss-making, under $1) |
| G-1629 | BZAI | Blaize Holdings, Inc. | semiconductors | 32 | 51 | no | 17,187K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-1630 | XPL | SOLITARIO RESOURCES CORP. | materials | 31 | 0 | no | 46K | yes |  | thin trading ~$46K/day | Duet tech large | done: Too hard |
| G-1631 | CRBU | Caribou Biosciences, Inc. | pharma_biotech | 31 | 9 | no | 771K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1632 | IXHL | Incannex Healthcare Inc. | pharma_biotech | 31 | 0 | no | 345K | yes |  |  | Duet tech large | done: Too hard |
| G-1633 | EHLD | Euroholdings Ltd. | transportation | 31 | 24 | yes | 27K |  | pass | insiders 4%; thin trading ~$27K/day | Duet tech large | done: Watch buy 3.49 |
| G-1634 | CMTL | COMTECH TELECOMMUNICATIONS CORP /DE/ | tech_hardware | 31 | 278 | no | 240K |  |  | losing money | Duet | done: Too hard (loss-making, under $1) |
| G-1635 | EDSA | Edesa Biotech, Inc. | pharma_biotech | 31 | 0 | no | 340K | yes |  |  | Duet tech large | done: Too hard |
| G-1636 | TYGO | TIGO ENERGY, INC. | semiconductors | 31 | 105 | yes | 516K |  | pass | insiders 17% | Duet | done: Too hard (operating losses; profit from a one-off asset sale; price under $1) |
| G-1637 | PC | Premium Catering (Holdings) Ltd | restaurants_leisure | 30 | 3 | no | 5,797K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1638 | SFWL | SHENGFENG DEVELOPMENT Ltd | transportation | 30 | 621 | yes | 52K |  | pass | insiders 10%; data gaps: no balance sheet | Duet tech large | done: Too hard |
| G-1639 | STRR | Star Equity Holdings, Inc. | business_services | 30 | 214 | no | 62K |  |  | losing money | Duet tech large | done: Too hard |
| G-1640 | ZDGE | Zedge, Inc. | software | 30 | 32 | no | 1,439K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1641 | KNDI | Kandi Technologies Group, Inc. | autos | 30 | 55 | no | 43K |  |  | losing money; thin trading ~$43K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1642 | WYHG | Wing Yip Food Holdings Group Ltd | food_household | 30 | 132 | yes | 23K |  | pass | data gaps: CNY; no insider data; thin trading ~$23K/day | Duet | done: Too hard (Duet HC large lane) |
| G-1643 | DXLG | DESTINATION XL GROUP, INC. | retail | 30 | 426 | no | 38K |  |  | losing money; thin trading ~$38K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1644 | MLSS | MILESTONE SCIENTIFIC INC. | medical_devices | 30 | 9 | no | 40K |  |  | losing money; thin trading ~$40K/day | Duet | done (HC small lane, Too hard) |
| G-1645 | NAMM | Namib Minerals | materials | 30 | 52 | no | 169K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1646 | GEOS | GEOSPACE TECHNOLOGIES CORP | industrial_machinery | 30 | 81 | no | 258K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1647 | HYPD | HYPERION DEFI, INC. | banks | 30 | 2 | no | 328K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1648 | OFAL | OFA Group | business_services | 30 | 0 | no | 1,540K | yes |  |  | Duet tech large | done: Too hard |
| G-1649 | SYPR | SYPRIS SOLUTIONS INC | industrial_machinery | 29 | 122 | no | 32K |  |  | losing money; thin trading ~$32K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1650 | GPUS | Hyperscale Data, Inc. | industrial_machinery | 29 | 176 | no | 1,863K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1651 | PFAI | Pinnacle Food Group Ltd | materials | 29 | 1 | no | 18K |  |  | losing money; thin trading ~$18K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1652 | QTI | QT IMAGING HOLDINGS, INC. | medical_devices | 29 | 30 | no | 68K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1653 | CCG | Cheche Group Inc. | insurance | 29 | 46 | no | 77K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1654 | DLHC | DLH Holdings Corp. | business_services | 29 | 210 | no | 118K |  |  | losing money | Duet tech large | done: Too hard |
| G-1655 | LGO | Largo Inc. | materials | 29 | 129 | no | 100K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1656 | AVX | AVAX ONE TECHNOLOGY LTD. | banks | 29 | 9 | no | 241K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1657 | GAME | GameSquare Holdings, Inc. | restaurants_leisure | 29 | 99 | no | 179K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1658 | SQNS | SEQUANS COMMUNICATIONS | semiconductors | 29 | 28 | no | 277K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1659 | PTHS | Pelthos Therapeutics Inc. | pharma_biotech | 29 | 52 | no | 363K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1660 | WQEY | WISeQey Corp. | it_services | 29 | 25 | no | 1,926K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1661 | SCYX | SCYNEXIS INC | pharma_biotech | 29 | 19 | no | 425K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1662 | MLGO | MicroAlgo Inc. | it_services | 29 | 20 | no | 1,116K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1663 | ABVC | ABVC BIOPHARMA, INC. | pharma_biotech | 29 | 1 | no | 53K | yes |  |  | Duet tech large | done: Too hard |
| G-1664 | CIRC | CIRCLE8 GROUP INC | business_services | 28 | 1,035 | no | 15,306K |  |  | losing money | Duet tech large | done: Too hard |
| G-1665 | COHN | Cohen & Co Inc. | asset_managers_brokers | 28 | 263 | yes | 97K |  | fail | dilution 62%/yr; insiders 25% | Duet | done: Too hard, profit swings, dilution (Duet HC large lane) |
| G-1666 | SPHL | SPRINGVIEW HOLDINGS LTD | homebuilders | 28 | 7 | no | 31K |  |  | losing money; thin trading ~$31K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1667 | CLPS | CLPS Inc | software | 28 | 172 | no | 6K |  |  | losing money; thin trading ~$6K/day | Duet | done: Too hard (loss-making) |
| G-1668 | KTH | STRUCTURED PRODUCTS CORP CORTS TR FOR PE | banks | 28 |  | no | 26K | yes |  | thin trading ~$26K/day | Duet tech large | excluded: not common stock |
| G-1669 | MDAI | Spectral AI, Inc. | medical_devices | 28 | 14 | no | 195K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1670 | LVO | LiveOne, Inc. | restaurants_leisure | 28 | 77 | no | 256K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1671 | CRVO | CervoMed Inc. | pharma_biotech | 28 | 0 | no | 643K | yes |  |  | Duet tech large | done: Too hard |
| G-1672 | IGC | IGC Pharma, Inc. | pharma_biotech | 28 | 1 | no | 146K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1673 | ONCY | ONCOLYTICS BIOTECH INC | pharma_biotech | 28 |  | no | 432K | yes |  |  | Duet tech large | done: Too hard |
| G-1674 | CNF | CNFinance Holdings Ltd. | banks | 28 | 113 | no | 21K |  |  | losing money; thin trading ~$21K/day | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1675 | CZZL | Cizzle Brands Corp | food_household | 28 | 48 | no | 76K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1676 | NCT | Intercont (Cayman) Ltd | transportation | 28 | 372 | no | 1,584K |  |  | losing money | Duet tech large | done: Too hard |
| G-1677 | SDA | SunCar Technology Group Inc. | business_services | 28 | 566 | yes | 1,386K |  | pass | insiders 4% | Duet tech large | done: Too hard |
| G-1678 | GROW | U S GLOBAL INVESTORS INC | asset_managers_brokers | 28 | 11 | yes | 144K |  | pass | buybacks -5%/yr; insiders 7% | Duet | done: Too hard, profit from investments (Duet HC large lane) |
| G-1679 | ZONE | Zone Frontier Inc. | food_household | 28 | 4 | no | 351K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1680 | STI | Solidion Technology Inc. | tech_hardware | 28 | 0 | no | 1,027K | yes |  |  | Duet tech large | done: Too hard |
| G-1681 | BOSC | BOS BETTER ONLINE SOLUTIONS LTD | tech_hardware | 28 | 52 | yes | 262K |  | pass | insiders 9% | Duet | done: Watch, buy $3.53 vs $3.91 |
| G-1682 | KG | Kestrel Group Ltd | insurance | 28 | 35 | no | 116K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1683 | NEXM | NexMetals Mining Corp. | materials | 27 |  | no | 91K | yes |  |  | Duet tech large | done: Too hard |
| G-1684 | JVA | COFFEE HOLDING CO INC | food_household | 27 | 97 | yes | 225K |  | pass | insiders 13% | Duet | done: Too hard, coffee prices (Duet HC large lane) |
| G-1685 | SLMT | Solmate Infrastructure PLC | banks | 27 | 4 | no | 77K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1686 | HIT | Health In Tech, Inc. | insurance | 27 | 38 | no | 310K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1687 | VERI | Veritone, Inc. | it_services | 27 | 95 | no | 1,007K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-1688 | ORIO | Orion Digital Corp. | banks | 27 | 48 | no | 62K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1689 | NNVC | NANOVIRICIDES, INC. | pharma_biotech | 27 | 0 | no | 224K | yes |  |  | Duet tech large | done: Too hard |
| G-1690 | FTFT | Future FinTech Group Inc. | business_services | 27 | 2 | no | 101K |  |  | losing money | Duet tech large | done: Too hard |
| G-1691 | ATHE | ALTERITY THERAPEUTICS LTD | pharma_biotech | 27 | 1 | no | 30K |  |  | losing money; thin trading ~$30K/day | Duet | done (HC small lane, Too hard) |
| G-1692 | RMCO | Royalty Management Holding Corp | real_estate | 27 | 7 | no | 36K |  |  | losing money; thin trading ~$36K/day | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1693 | FLNA | FILANA THERAPEUTICS, INC. | pharma_biotech | 27 |  | no | 406K | yes |  |  | Duet tech large | done: Too hard |
| G-1694 | INMB | Inmune Bio Inc. | pharma_biotech | 27 | 0 | no | 266K | yes |  |  | Duet tech large | done: Too hard |
| G-1695 | BTCS | BTCS Inc. | banks | 27 | 16 | no | 288K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1696 | CRGO | Freightos Ltd | transportation | 27 | 30 | no | 192K |  |  | losing money | Duet tech large | done: Too hard |
| G-1697 | CNTB | Connect Biopharma Holdings Ltd | pharma_biotech | 26 | 4 | no | 297K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1698 | SVRN | SVRN, Inc. | transportation | 26 | 340 | no | 344K |  |  | losing money | Duet tech large | done: Too hard |
| G-1699 | CHWM | Chilwa Minerals Ltd | materials | 26 | 0 | no | 20K | yes |  | thin trading ~$20K/day | Duet tech large | done: Too hard |
| G-1700 | CELU | Celularity Inc | pharma_biotech | 26 | 21 | no | 77K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1701 | JOB | GEE Group Inc. | business_services | 26 | 84 | no | 64K |  |  | losing money | Duet tech large | done: Too hard |
| G-1702 | RZAI | ROZE AI INC. | it_services | 26 | 2 | no | 1,629K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-1703 | BTMD | biote Corp. | pharma_biotech | 26 | 237 | no | 67K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1704 | DPU | Nexpu Ltd. | business_services | 26 | 67 | no | 2,196K |  |  | losing money | Duet tech large | done: Too hard |
| G-1705 | LONA | LeonaBio, Inc. | pharma_biotech | 26 |  | no | 382K | yes |  |  | Duet tech large | done: Too hard |
| G-1706 | BLNK | Blink Energy Co. | tech_hardware | 26 | 88 | no | 971K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1707 | WTF | Waton Financial Ltd | asset_managers_brokers | 26 | 4 | no | 92K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1708 | ATNM | Actinium Pharmaceuticals, Inc. | pharma_biotech | 26 | 35 | yes | 148K |  | fail | cash ~10 months of losses; insiders 5% | Duet | done (HC small lane, Too hard) |
| G-1709 | VERU | VERU INC. | pharma_biotech | 26 | 5 | no | 497K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1710 | WKHS | Workhorse Group Inc. | autos | 26 | 27 | no | 592K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1711 | AGIG | ABUNDIA GLOBAL IMPACT GROUP, INC. | energy | 26 | 5 | no | 129K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1712 | WATR | Air Water Ventures Ltd | beverages | 25 |  | yes | 79K | yes | fail | cash ~0 months of losses; insiders 16%; data gaps: only 3 annual years; no 3m insider change given | Duet tech large | done: Too hard |
| G-1713 | AURE | Aurelion Inc. | banks | 25 | 1 | no | 1,028K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1714 | NSPR | InspireMD, Inc. | medical_devices | 25 | 14 | no | 149K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1715 | CRWS | CROWN CRAFTS INC | apparel_luxury | 25 | 79 | yes | 102K |  | pass | insiders 17% | Duet | done (consumer large lane, 2026-12-23) |
| G-1716 | UPXI | UPEXI, INC. | banks | 25 | 19 | no | 778K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1717 | INDO | Indonesia Energy Corp Ltd | energy | 25 | 3 | no | 255K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1718 | SLND | Southland Holdings, Inc. | building_construction | 25 | 624 | no | 73K |  |  | losing money | Duet tech large | done: Too hard |
| G-1719 | YI | 111, Inc. | retail | 25 | 1,447 | no | 22K |  |  | losing money; thin trading ~$22K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1720 | SACH | Sachem Capital Corp. | real_estate | 25 | 41 | no | 111K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1721 | PROP | Prairie Operating Co. | energy | 25 | 395 | no | 409K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1722 | BHM | Bluerock Homes Trust, Inc. | real_estate | 25 | 77 | no | 28K |  |  | losing money; thin trading ~$28K/day | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1723 | WBX | Wallbox N.V. | tech_hardware | 25 | 140 | no | 22K |  |  | losing money; thin trading ~$22K/day | Duet | done: Too hard (loss-making) |
| G-1724 | BCG | Binah Capital Group, Inc. | banks | 25 | 196 | yes | 70K |  | pass | insiders 5% | Duet | done: Too hard, short profit record (Duet HC large lane) |
| G-1725 | YRD | Yiren Digital Ltd. | banks | 25 | 638 | no | 57K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1726 | SCWO | 374Water Inc. | electrical_equipment | 24 | 3 | no | 114K |  |  | losing money | Duet tech large | done: Too hard |
| G-1727 | ACCL | Acco Group Holdings Ltd | business_services | 24 | 5 | yes | 7K |  | pass | insiders 5%; data gaps: no balance sheet (empty twice); thin trading ~$7K/day | Duet tech large | done: Too hard |
| G-1728 | MNDO | MIND CTI LTD | it_services | 24 | 18 | no | 87K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1729 | YQ | 17 Education & Technology Group Inc. | business_services | 24 | 51 | no | 20K |  |  | losing money; thin trading ~$20K/day | Duet tech large | done: Too hard |
| G-1730 | RAND | RAND CAPITAL CORP | asset_managers_brokers | 24 | 5 | yes | 28K |  | fail | cash ~0 months of losses; insiders 5%; thin trading ~$28K/day | Duet | done: Too hard, results swing with loan values (Duet HC large lane) |
| G-1731 | STKE | SOL Strategies Inc. | banks | 24 |  | no | 164K | yes |  |  | Duet tech large | done: Too hard |
| G-1732 | RYOJ | rYojbaba Co., Ltd. | business_services | 24 | 9 | yes | 22K |  | pass | buybacks -2%/yr; insiders 50%; data gaps: no balance sheet (empty twice); thin trading ~$22K/day | Duet tech large | done: Too hard |
| G-1733 | LASE | LASE Corp. | tech_hardware | 24 | 6 | no | 396K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-1734 | HYFT | MindWalk Holdings Corp. | pharma_biotech | 24 | 11 | no | 207K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1735 | RMTI | ROCKWELL MEDICAL, INC. | pharma_biotech | 24 | 73 | no | 85K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1736 | RYDE | Ryde Group Ltd | business_services | 24 | 1 | no | 230K | yes |  |  | Duet tech large | done: Too hard |
| G-1737 | ZYMX | JBDI Holdings Ltd | industrial_machinery | 24 | 9 | yes | 91K |  | pass | insiders 35%; data gaps: no balance sheet (empty twice) | Duet | done (consumer large lane, 2026-12-23) |
| G-1738 | CREX | CREATIVE REALITIES, INC. | it_services | 23 | 88 | no | 135K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1739 | NSRX | Nasus Pharma Ltd | pharma_biotech | 23 | 1,235 | no | 29K |  |  | losing money; thin trading ~$29K/day | Duet | done (HC small lane, Too hard) |
| G-1740 | MNY | MoneyHero Ltd | business_services | 23 | 70 | yes | 15K |  | pass | insiders 27%; thin trading ~$15K/day | Duet | done (HC small lane, Too hard) |
| G-1741 | YMT | Yimutian Inc. | it_services | 23 | 12,493 | no | 31K |  |  | losing money; thin trading ~$31K/day | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-1742 | SPPL | SIMPPLE LTD. | business_services | 23 | 6 | no | 95K |  |  | losing money | Duet tech large | done: Too hard |
| G-1743 | HUIZ | Huize Holding Ltd | insurance | 23 | 239 | yes | 30K |  | pass | insiders 2%; data gaps: CNY; balance sheet dated mid-2025; thin trading ~$30K/day | Duet | done: Too hard, short profit record (Duet HC large lane) |
| G-1744 | RYM | RYTHM, Inc. | materials | 23 | 71 | no | 181K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1745 | HOLO | MicroCloud Hologram Inc. | internet_platforms | 23 | 32 | no | 1,135K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1746 | KLRS | Kalaris Therapeutics, Inc. | pharma_biotech | 23 | 0 | no | 314K | yes |  |  | Duet tech large | done: Too hard |
| G-1747 | STKS | ONE Group Hospitality, Inc. | restaurants_leisure | 23 | 801 | no | 41K |  |  | losing money; thin trading ~$41K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1748 | MNOV | MEDICINOVA INC | pharma_biotech | 23 | 1 | no | 138K | yes |  |  | Duet tech large | done: Too hard |
| G-1749 | LITS | Lite Strategy, Inc. | banks | 23 | 74 | no | 136K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1750 | GRSD | GRANDSTAND Ltd | restaurants_leisure | 23 | 165 | no | 209K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1751 | CVM | CEL SCI CORP | pharma_biotech | 23 | 0 | no | 439K | yes |  |  | Duet tech large | done: Too hard |
| G-1752 | AETR | AETHERION TECHNOLOGIES INC. | industrial_machinery | 23 | 9 | no | 70K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1753 | EYPT | EyePoint, Inc. | industrial_machinery | 23 | 3 | no | 1,162K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1754 | QRHC | Quest Resource Holding Corp | business_services | 23 | 248 | no | 24K |  |  | losing money; thin trading ~$24K/day | Duet tech large | done: Too hard |
| G-1755 | XTNT | Xtant Medical Holdings, Inc. | medical_devices | 22 | 101 | no | 41K |  |  | losing money; thin trading ~$41K/day | Duet | done (HC small lane, Too hard) |
| G-1756 | BVC | BitVentures Ltd | asset_managers_brokers | 22 | 1 | yes | 95K |  | pass | buybacks -47%/yr; insiders 1%; data gaps: FY2023 and balance sheet in CNY; balance sheet stale (2021); | Duet | done: Too hard, data can't be checked (Duet HC large lane) |
| G-1757 | JFU | 9F Inc. | banks | 22 | 32 | yes | 9K |  | pass | insiders 2%; data gaps: figures in CNY; balance sheet stale (2020); thin trading ~$9K/day | Duet | done: Too hard, data can't be checked (Duet HC large lane) |
| G-1758 | NA | Nano Labs Ltd | semiconductors | 22 | 3 | no | 24K |  |  | losing money; thin trading ~$24K/day | Duet | done: Too hard (loss-making, under $1) |
| G-1759 | PLRZ | Polyrizon Ltd. | medical_devices | 22 |  | no | 118K | yes |  |  | Duet tech large | done: Too hard |
| G-1760 | ESLA | Estrella Immunopharma, Inc. | pharma_biotech | 22 |  | no | 163K | yes |  |  | Duet tech large | done: Too hard |
| G-1761 | STAK | STAK Inc. | industrial_machinery | 22 | 56 | yes | 5,586K |  | fail | dilution 24%/yr; data gaps: total_revenue is 2x revenue field (28206020 / 21146460); no  | Duet | done (consumer large lane, 2026-12-23) |
| G-1762 | FIEE | FiEE, Inc. | software | 22 | 14 | yes | 56K |  | fail | dilution 56%/yr; insiders 62% | Duet | done: Too hard (fails the micro-cap screen: dilution 56%/yr) |
| G-1763 | ELTX | Elicio Therapeutics, Inc. | pharma_biotech | 22 | 1 | no | 330K | yes |  |  | Duet tech large | done: Too hard |
| G-1764 | TANH | TANTECH HOLDINGS LTD | materials | 22 | 31 | no | 2,755K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1765 | BHST | BIOHARVEST SCIENCES INC. | pharma_biotech | 22 | 34 | no | 37K |  |  | losing money; thin trading ~$37K/day | Duet | done (HC small lane, Too hard) |
| G-1766 | XCH | XCHG Ltd | tech_hardware | 22 | 13 | no | 203K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1767 | EXOZ | EXOZYMES INC. | pharma_biotech | 22 |  | no | 35K | yes |  | thin trading ~$35K/day | Duet tech large | done: Too hard |
| G-1769 | PSHG | Performance Shipping Inc. | transportation | 22 | 122 | yes | 120K |  | fail | dilution 82%/yr; insiders 0% | Duet tech large | claimed |
| G-1768 | YSXT | YSX Tech Co., Ltd | business_services | 22 | 95 | yes | 19,347K |  | pass | insiders 57%; data gaps: no balance sheet (empty after retry) | Duet | done (HC small lane, Too hard) |
| G-1770 | GENK | GEN Restaurant Group, Inc. | restaurants_leisure | 22 | 215 | no | 595K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1771 | RCON | Recon Technology, Ltd | energy | 22 | 18 | no | 33K |  |  | losing money; thin trading ~$33K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1772 | EZGO | EZGO Technologies Ltd. | aerospace_defense | 21 | 1,866 | no | 34,671K |  |  | losing money | Duet tech large | done: Too hard |
| G-1773 | CLRO | CLEARONE INC | tech_hardware | 21 | 3 | no | 358K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1774 | MGX | Metagenomi Therapeutics, Inc. | pharma_biotech | 21 | 7 | no | 218K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1775 | RECT | Rectitude Holdings Ltd. | industrial_machinery | 21 | 43 | yes | 11K |  | pass | insiders 121%; data gaps: SGD; no balance sheet (empty twice); insider pct over 100 as; thin trading ~$11K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1776 | TXMD | TherapeuticsMD, Inc. | pharma_biotech | 21 | 4 | yes | 35K |  | pass | insiders 15%; thin trading ~$35K/day | Duet | done: Too hard (Duet HC large lane) |
| G-1777 | VRM | Vroom, Inc. | retail | 21 | 125 | no | 56K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1778 | AVD | AMERICAN VANGUARD CORP | materials | 20 | 508 | no | 297K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1779 | MI | NFT Ltd | banks | 20 | 41 | no | 160K |  |  | losing money | Duet | done: Too hard, reverse splits (Duet HC large lane) |
| G-1780 | NIPG | NIP Group Inc. | restaurants_leisure | 20 | 361 | no | 62K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1781 | ROLR | High Roller Technologies, Inc. | restaurants_leisure | 20 | 9 | no | 77K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1782 | ARAY | ACCURAY INC | medical_devices | 20 | 396 | no | 973K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1783 | LNZA | LanzaTech Global, Inc. | materials | 20 | 59 | yes | 185K |  | fail | dilution 127%/yr; cash ~8 months of losses; insiders 3% | Duet | done (consumer large lane, 2026-12-23) |
| G-1784 | JF | J & Friends Holdings Ltd | internet_platforms | 20 | 2 | no | 9K |  |  | losing money; thin trading ~$9K/day | Duet | done: Too hard (loss-making) |
| G-1785 | CMCT | Creative Media & Community Trust Corp | real_estate | 20 | 115 | no | 150K |  |  | losing money | Duet | done: Too hard, reverse splits (Duet HC large lane) |
| G-1786 | TRSG | Tungray Technologies Inc | industrial_machinery | 20 | 16 | no | 2K |  |  | losing money; thin trading ~$2K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1787 | TOMZ | TOMI Environmental Solutions, Inc. | materials | 20 | 7 | no | 29K |  |  | losing money; thin trading ~$29K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1788 | AWRE | AWARE INC /MA/ | software | 20 | 16 | no | 74K |  |  | losing money | Duet | done: Too hard (loss-making, under $1) |
| G-1789 | ATTT | Atlas Trinity Tech Co., Ltd. | tech_hardware | 20 | 39 | yes | 41K |  | fail | dilution 28%/yr; insiders 2%; data gaps: no balance sheet; HKD; thin trading ~$41K/day | Duet | done: Too hard (fails the micro-cap screen: dilution 28%/yr; data gaps: no balance sheet; HKD; thin trading ~$41K/day) |
| G-1790 | AARD | Aardvark Therapeutics, Inc. | pharma_biotech | 20 | 0 | no | 155K | yes |  |  | Duet tech large | done: Too hard |
| G-1791 | BESS | Bimergen Energy Corp | utilities | 20 | 11 | no | 251K |  |  | losing money | Duet tech large | done: Too hard |
| G-1792 | MPU | Mega Matrix Inc | media_entertainment | 20 | 23 | no | 827K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1793 | AHMA | AMBITIONS ENTERPRISE MANAGEMENT CO. L.L. | restaurants_leisure | 20 | 6 | no | 175K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1794 | ZSTK | ZeroStack Corp. | banks | 20 | 42 | yes | 86K |  | fail | dilution 204%/yr; cash ~0 months of losses; insiders 59% | Duet | done: Too hard, dilution (Duet HC large lane) |
| G-1795 | NOMA | Nomadar Corp. | restaurants_leisure | 19 | 2 | no | 37K |  |  | losing money; thin trading ~$37K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1796 | FFR | FF EAI Robotics Ecosystem Inc. | banks | 19 | 0 | no | 1,302K | yes |  |  | Duet tech large | done: Too hard |
| G-1797 | BCTX | BriaCell Therapeutics Corp. | pharma_biotech | 19 |  | no | 831K | yes |  |  | Duet tech large | done: Too hard |
| G-1798 | BYSI | BeyondSpring Inc. | pharma_biotech | 19 | 0 | yes | 3,374K | yes | fail | cash ~7 months of losses; insiders 18% | Duet | done (HC small lane, Too hard) |
| G-1799 | XOS | Xos, Inc. | autos | 19 | 27 | no | 127K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1800 | GRNQ | Greenpro Capital Corp. | business_services | 19 | 2 | no | 140K |  |  | losing money | Duet tech large | done: Too hard |
| G-1801 | FGC | FG Communities Holdings Inc. | banks | 19 | 2 | no | 347K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1802 | BCHT | Birchtech Corp. | industrial_machinery | 19 | 17 | no | 101K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1804 | DCGO | DocGo Inc. | transportation | 19 | 328 | no | 1,347K |  |  | losing money | Duet tech large | claimed |
| G-1803 | FEDU | Four Seasons Education (Cayman) Inc. | business_services | 19 | 37 | yes | 33K |  | pass | insiders 15%; data gaps: CNY; balance sheet dated 2021; thin trading ~$33K/day | Duet | done (HC small lane, Too hard) |
| G-1805 | LSF | Laird Superfood, Inc. | food_household | 19 | 111 | no | 74K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1806 | EUDA | EUDA Health Holdings Ltd | healthcare_services | 19 | 3 | no | 867K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1807 | COCP | Cocrystal Pharma, Inc. | pharma_biotech | 19 | 0 | no | 57K | yes |  |  | Duet tech large | done: Too hard |
| G-1808 | WSHP | WeShop Holdings Ltd | retail | 19 | 0 | no | 123K | yes |  |  | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1809 | LIVE | LIVE VENTURES Inc | retail | 19 | 428 | no | 21K |  |  | losing money; thin trading ~$21K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1810 | OPTH | Optimi Health Corp. | pharma_biotech | 19 | 5 | no | 95K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1811 | VIP | Vulcan Infrastructure & Power Inc. | banks | 19 | 45 | no | 38K |  |  | losing money; thin trading ~$38K/day | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1812 | SEAT | Vivid Seats Inc. | restaurants_leisure | 19 | 509 | no | 580K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1813 | BANL | CBL International Ltd | business_services | 19 | 467 | yes | 69K |  | pass | insiders 3%; data gaps: no balance sheet (empty after retry); no 3m insider change g | Duet | done (HC small lane, Too hard) |
| G-1814 | DOMH | Dominari Holdings Inc. | asset_managers_brokers | 19 | 93 | no | 91K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1815 | AMCI | AMC Robotics Corp | retail | 19 | 4 | no | 121K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1816 | QNRX | Quoin Pharmaceuticals Ltd. | pharma_biotech | 18 |  | no | 177K | yes |  |  | Duet tech large | done: Too hard |
| G-1817 | IMMP | IMMUTEP Ltd | pharma_biotech | 18 | 101 | no | 87K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1818 | RVP | RETRACTABLE TECHNOLOGIES INC | medical_devices | 18 | 38 | no | 17K |  |  | losing money; thin trading ~$17K/day | Duet | done (HC small lane, Too hard) |
| G-1819 | TLF | TANDY LEATHER FACTORY INC | apparel_luxury | 18 | 78 | yes | 20K |  | pass | insiders 9%; thin trading ~$20K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1820 | SNAL | Snail, Inc. | software | 18 | 105 | yes | 68K |  | fail | cash ~5 months of losses; insiders 3% | Duet | done: Too hard (fails the micro-cap screen: cash ~5 months of losses) |
| G-1821 | DRIO | DarioHealth Corp. | medical_devices | 18 | 21 | no | 115K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1822 | ANPA | Rich Sparkle Holdings Ltd | business_services | 18 | 2 | no | 299K |  |  | losing money | Duet tech large | done: Too hard |
| G-1823 | EVAX | Evaxion A/S | pharma_biotech | 18 | 7 | no | 65K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1824 | AIFA | All In FutureTech Alliance, Inc. | restaurants_leisure | 18 | 6 | no | 60K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1825 | PPSI | PIONEER POWER SOLUTIONS, INC. | tech_hardware | 18 | 20 | no | 77K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1826 | UTSI | UTSTARCOM HOLDINGS CORP. | tech_hardware | 18 | 8 | no | 53K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1827 | ATHR | Aether Holdings, Inc. | software | 18 | 2 | no | 49K |  |  | losing money; thin trading ~$49K/day | Duet | done: Too hard (loss-making) |
| G-1828 | SAGT | SAGTEC GLOBAL Ltd | software | 18 | 19 | yes | 143K |  | fail | dilution 16%/yr; insiders 45%; data gaps: MYR | Duet | done: Too hard (fails the micro-cap screen: dilution 16%/yr; data gaps: MYR) |
| G-1829 | MOGU | MOGU Inc. | business_services | 18 | 16 | no | 29K |  |  | losing money; thin trading ~$29K/day | Duet tech large | done: Too hard |
| G-1830 | MXC | MEXCO ENERGY CORP | energy | 17 | 7 | yes | 37K |  | pass | insiders 61%; thin trading ~$37K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1831 | NYC | American Strategic Investment Co. | real_estate | 17 | 30 | no | 48K |  |  | losing money; thin trading ~$48K/day | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1832 | AKTX | Akari Therapeutics Plc | pharma_biotech | 17 |  | no | 64K | yes |  |  | Duet tech large | done: Too hard |
| G-1833 | BDAI | Biddance AI Systems, Inc. | software | 17 | 2 | no | 14K |  |  | losing money; thin trading ~$14K/day | Duet | done: Too hard (loss-making, price collapse) |
| G-1834 | DOGZ | Dogness (International) Corp | industrial_machinery | 17 | 19 | no | 3,805K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1835 | LVWR | LiveWire Group, Inc. | aerospace_defense | 17 | 33 | no | 7,646K |  |  | losing money | Duet tech large | done: Too hard |
| G-1836 | TELO | Telomir Pharmaceuticals, Inc. | pharma_biotech | 17 |  | no | 68K | yes |  |  | Duet tech large | done: Too hard |
| G-1837 | GROV | Grove Collaborative Holdings, Inc. | retail | 17 | 152 | no | 132K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1838 | REKR | Rekor Systems, Inc. | tech_hardware | 17 | 47 | no | 341K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-1839 | LPCN | Lipocine Inc. | pharma_biotech | 17 | 5 | no | 93K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1840 | SPRU | SPRUCE POWER HOLDING CORP | utilities | 17 | 108 | no | 72K |  |  | losing money | Duet tech large | done: Too hard |
| G-1841 | IDAI | T Stamp Inc | software | 17 | 4 | no | 150K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1842 | FKWL | FRANKLIN WIRELESS CORP | tech_hardware | 17 | 26 | no | 25K |  |  | losing money; thin trading ~$25K/day | Duet | done: Too hard (loss-making) |
| G-1843 | STG | Sunlands Technology Group | business_services | 17 | 269 | yes | 14K |  | pass | insiders 12%; data gaps: currency CNY; no common_shares_out in balance sheet; thin trading ~$14K/day | Duet | done (HC small lane, Too hard) |
| G-1844 | BGDE | Big Digital Energy, Inc. | banks | 17 | 23 | no | 351K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1845 | EDTK | Skillful Craftsman Education Technology  | business_services | 17 | 0 | no | 6K | yes |  | thin trading ~$6K/day | Duet tech large | done: Too hard |
| G-1846 | MSGM | Motorsport Games Inc. | software | 16 | 13 | yes | 153K |  | fail | dilution 60%/yr; insiders 16% | Duet | done: Too hard (fails the micro-cap screen: dilution 60%/yr) |
| G-1847 | TLIH | Ten-League International Holdings Ltd | business_services | 16 | 26 | yes | 29K |  | pass | buybacks -44%/yr; data gaps: no balance sheet and no insider holdings (empty/null after r; thin trading ~$29K/day | Duet | done (HC small lane, Too hard) |
| G-1848 | GIFT | GIFTIFY, INC. | retail | 16 | 87 | no | 81K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1849 | ATOS | ATOSSA THERAPEUTICS, INC. | pharma_biotech | 16 |  | no | 173K | yes |  |  | Duet tech large | done: Too hard |
| G-1850 | ARKR | ARK RESTAURANTS CORP | restaurants_leisure | 16 | 157 | no | 83K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1851 | JZ | Jianzhi Education Technology Group Co Lt | business_services | 16 | 532 | no | 2,576K |  |  | losing money | Duet tech large | done: Too hard |
| G-1852 | TAOX | TAO Synergies Inc. | banks | 16 | 1 | no | 213K | yes |  |  | Duet tech large | done: Too hard |
| G-1853 | BNGO | Bionano Genomics, Inc. | industrial_machinery | 16 | 40 | no | 239K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1854 | SHPH | Shuttle Pharmaceuticals Holdings, Inc. | pharma_biotech | 16 |  | no | 42K | yes |  | thin trading ~$42K/day | Duet tech large | done: Too hard |
| G-1855 | NEUP | Neuphoria Therapeutics Inc. | pharma_biotech | 16 | 1 | no | 38K |  |  | losing money; thin trading ~$38K/day | Duet | done (HC small lane, Too hard) |
| G-1856 | BEAT | HeartBeam, Inc. | medical_devices | 16 |  | no | 162K | yes |  |  | Duet tech large | done: Too hard |
| G-1857 | DWTX | Dogwood Therapeutics, Inc. | pharma_biotech | 16 | 0 | no | 2,369K | yes |  |  | Duet tech large | done: Too hard |
| G-1858 | LEDS | SemiLEDs Corp | semiconductors | 16 | 19 | yes | 15K |  | fail | dilution 19%/yr; insiders 21%; thin trading ~$15K/day | Duet | done: Too hard (fails the micro-cap screen: dilution 19%/yr; thin trading ~$15K/day) |
| G-1859 | ARBK | Argo Blockchain Plc | banks | 16 | 16 | yes | 31K |  | fail | dilution 899%/yr; insiders 0%; data gaps: balance sheet stale (2024-12-31); thin trading ~$31K/day | Duet | done: Too hard, dilution (Duet HC large lane) |
| G-1860 | PRHI | Presurance Holdings, Inc. | insurance | 16 | 35 | no | 102K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1861 | CCM | Concord Medical Services Holdings Ltd | healthcare_services | 16 | 37 | no | 42K |  |  | losing money; thin trading ~$42K/day | Duet | done (HC small lane, Too hard) |
| G-1862 | FOXX | Foxx Development Holdings Inc. | tech_hardware | 16 | 50 | no | 95K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1863 | ACRV | Acrivon Therapeutics, Inc. | pharma_biotech | 15 |  | no | 428K | yes |  |  | Duet tech large | done: Too hard |
| G-1864 | EFOI | ENERGY FOCUS, INC/DE | tech_hardware | 15 | 10 | no | 45K |  |  | losing money; thin trading ~$45K/day | Duet | done: Too hard (loss-making) |
| G-1865 | FENG | Phoenix New Media Ltd | media_entertainment | 15 | 126 | yes | 12K |  | pass | data gaps: no insider holdings data; thin trading ~$12K/day | Duet | done: Too hard (thin trading, profits too thin) |
| G-1866 | NCEL | NewcelX Ltd. | pharma_biotech | 15 |  | no | 29K | yes |  | thin trading ~$29K/day | Duet tech large | done: Too hard |
| G-1867 | MRKR | Marker Therapeutics, Inc. | pharma_biotech | 15 | 1 | no | 267K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1868 | BRAG | Bragg Gaming Group Inc. | it_services | 15 | 110 | no | 53K |  |  | losing money | Duet | done: Too hard (loss-making, under $1) |
| G-1869 | ACCS | ACCESS Newswire Inc. | business_services | 15 | 22 | no | 57K |  |  | losing money | Duet tech large | done: Too hard |
| G-1870 | AIRI | AIR INDUSTRIES GROUP | aerospace_defense | 15 | 51 | no | 124K |  |  | losing money | Duet tech large | done: Too hard |
| G-1871 | JSPR | Jasper Therapeutics, Inc. | pharma_biotech | 15 | 8 | no | 476K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1872 | PLUR | Pluri Inc. | pharma_biotech | 15 | 2 | no | 31K |  |  | losing money; thin trading ~$31K/day | Duet | done (HC small lane, Too hard) |
| G-1873 | AIFF | FIREFLY NEUROSCIENCE, INC. | software | 15 | 2 | no | 63K |  |  | losing money | Duet | done: Too hard (loss-making, under $1) |
| G-1874 | MEGL | Magic Empire Global Ltd | banks | 15 | 1 | no | 125K | yes |  |  | Duet tech large | done: Too hard |
| G-1875 | WAVE | Eco Wave Power Global AB (publ) | utilities | 15 | 0 | no | 85K | yes |  |  | Duet tech large | done: Too hard |
| G-1876 | TC | Token Cat Ltd | business_services | 15 | 3 | yes | 19K |  | fail | dilution 711%/yr; insiders 0%; data gaps: CNY; balance sheet dated 2021; thin trading ~$19K/day | Duet | done (HC small lane, Too hard) |
| G-1877 | PMI | Picard Medical, Inc. | medical_devices | 15 | 6 | no | 93K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1878 | UAVS | AgEagle Aerial Systems Inc. | aerospace_defense | 15 | 9 | no | 299K |  |  | losing money | Duet tech large | done: Too hard |
| G-1879 | MWYN | Marwynn Holdings, Inc. | business_services | 15 | 8 | no | 1,954K |  |  | losing money | Duet tech large | done: Too hard |
| G-1880 | ONEG | OneConstruction Group Ltd | homebuilders | 15 | 49 | no | 80K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1881 | KTTA | Pasithea Therapeutics Corp. | pharma_biotech | 15 | 0 | no | 606K | yes |  |  | Duet tech large | done: Too hard |
| G-1882 | VNTG | Vantage Corp (Singapore) | transportation | 15 | 18 | no | 51K |  |  | losing money | Duet tech large | done: Too hard |
| G-1883 | HDRN | Hadron Energy, Inc. | utilities | 15 | 0 | yes | 629K | yes | fail | dilution 46%/yr; insiders 37% | Duet tech large | done: Too hard |
| G-1884 | MOB | Mobilicom Ltd | aerospace_defense | 14 | 1,141 | no | 268K |  |  | losing money | Duet tech large | done: Too hard |
| G-1885 | BRLS | Borealis Foods Inc. | food_household | 14 | 31 | no | 2K |  |  | losing money; thin trading ~$2K/day | Duet | done (HC small lane, Too hard) |
| G-1886 | GIGM | GIGAMEDIA Ltd | internet_platforms | 14 | 1 | yes | 8K | yes | fail | insiders 23%; thin trading ~$8K/day | Duet | done: Too hard (fails the micro-cap screen: thin trading ~$8K/day) |
| G-1887 | MCRB | Seres Therapeutics, Inc. | pharma_biotech | 14 | 2 | no | 151K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1888 | FNUC | Frontier Nuclear & Minerals Inc. | materials | 14 |  | no | 237K | yes |  |  | Duet tech large | done: Too hard |
| G-1889 | CTXR | Citius Pharmaceuticals, Inc. | pharma_biotech | 14 | 7 | no | 86K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1890 | PMEC | Primech Holdings Ltd | business_services | 14 | 79 | no | 589K |  |  | losing money | Duet tech large | done: Too hard |
| G-1891 | CTSO | Cytosorbents Corp | medical_devices | 14 | 51 | no | 78K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1892 | CLIR | ClearSign Technologies Corp | industrial_machinery | 14 | 5 | no | 58K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1893 | CMMB | Chemomab Therapeutics Ltd. | pharma_biotech | 14 | 0 | no | 54K | yes |  |  | Duet tech large | done: Too hard |
| G-1894 | BEEM | Beam Global | tech_hardware | 14 | 28 | no | 103K |  |  | losing money | Duet | done: Too hard (loss-making, under $1) |
| G-1895 | DSY | Big Tree Cloud Holdings Ltd | materials | 14 | 1 | no | 22K | yes |  | thin trading ~$22K/day | Duet tech large | done: Too hard |
| G-1896 | DTSS | Datasea Intelligent Technology Ltd. | software | 14 | 42 | no | 4,625K |  |  | losing money | Duet | done: Too hard (loss-making, under $1) |
| G-1897 | KTCC | KEY TRONIC CORP | tech_hardware | 14 | 394 | no | 43K |  |  | losing money; thin trading ~$43K/day | Duet | done: Too hard (loss-making) |
| G-1898 | ICMB | Investcorp Credit Management BDC, Inc. | asset_managers_brokers | 14 | 14 | no | 61K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1899 | ACET | Adicet Bio, Inc. | pharma_biotech | 14 | 10 | no | 602K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1900 | KSCP | Knightscope, Inc. | tech_hardware | 14 | 31 | no | 387K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-1901 | MBAI | MBody AI Ltd. | it_services | 14 |  | yes | 21K | yes | fail | insiders 46%; thin trading ~$21K/day | Duet | done: Too hard (fails the micro-cap screen: thin trading ~$21K/day) |
| G-1902 | NXB | NextBoat Inc. | aerospace_defense | 14 | 177 | no | 33K |  |  | losing money; thin trading ~$33K/day | Duet tech large | done: Too hard |
| G-1903 | IMUX | IMMUNIC, INC. | pharma_biotech | 14 |  | no | 4,756K | yes |  |  | Duet tech large | done: Too hard |
| G-1904 | ARTW | ARTS WAY MANUFACTURING CO INC | industrial_machinery | 14 | 25 | no | 28K |  |  | losing money; thin trading ~$28K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1905 | FEBO | Fenbo Holdings Ltd | tech_hardware | 13 | 11 | no | 63K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-1906 | INLX | INTELLINETICS, INC. | software | 13 | 16 | no | 31K |  |  | losing money; thin trading ~$31K/day | Duet | done: Too hard (loss-making) |
| G-1907 | MCRP | Micropolis AI Robotics | autos | 13 | 0 | no | 62K | yes |  |  | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1908 | ABOS | Acumen Pharmaceuticals, Inc. | pharma_biotech | 13 | 0 | no | 365K | yes |  |  | Duet tech large | done: Too hard |
| G-1909 | ZEO | Zeo Energy Corp. | building_construction | 13 | 74 | no | 551K |  |  | losing money | Duet tech large | done: Too hard |
| G-1910 | BODI | Beachbody Company, Inc. | retail | 13 | 205 | yes | 59K |  | pass | insiders 15% | Duet | done (consumer large lane, 2026-12-23) |
| G-1911 | RNAZ | Transcode Therapeutics, Inc. | pharma_biotech | 13 |  | no | 186K | yes |  |  | Duet tech large | done: Too hard |
| G-1912 | MGIH | Millennium Group International Holdings  | media_entertainment | 13 | 20 | no | 42K |  |  | losing money; thin trading ~$42K/day | Duet | done: Too hard (loss-making) |
| G-1913 | PIII | P3 Health Partners Inc. | healthcare_services | 13 | 2,809 | no | 43K |  |  | losing money; thin trading ~$43K/day | Duet | done (HC small lane, Too hard) |
| G-1914 | FDVS | Foodverse Holding Ltd | restaurants_leisure | 13 | 106 | no | 53K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1915 | DRK | DarkHorse Technologies Inc. | banks | 13 | 10 | no | 140K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1916 | BOLT | Bolt Biotherapeutics, Inc. | pharma_biotech | 13 | 3 | no | 105K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1917 | COPR | Idaho Copper Corp | materials | 13 |  | no | 172K | yes |  |  | Duet tech large | done: Too hard |
| G-1918 | SMSI | SMITH MICRO SOFTWARE, INC. | software | 13 | 18 | no | 28K |  |  | losing money; thin trading ~$28K/day | Duet | done: Too hard (loss-making) |
| G-1919 | DCM | DeFi Capital Markets, Inc. | business_services | 13 | 1 | no | 48K | yes |  | thin trading ~$48K/day | Duet tech large | done: Too hard |
| G-1920 | FTCI | FTC Solar, Inc. | semiconductors | 13 | 110 | no | 297K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-1921 | ASBP | Aspire-Lakewood Holdings, Inc. | pharma_biotech | 13 | 29 | no | 56K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1922 | CTRM | Castor Maritime Inc. | transportation | 13 | 99 | yes | 45K |  | fail | dilution 78%/yr; data gaps: no insider holdings; thin trading ~$45K/day | Duet tech large | done: Too hard |
| G-1923 | CNTY | CENTURY CASINOS INC /CO/ | restaurants_leisure | 13 | 581 | no | 509K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1924 | NTRP | NextTrip, Inc. | transportation | 13 | 5 | no | 104K |  |  | losing money | Duet tech large | done: Too hard |
| G-1925 | SMJF | SMJ International Holdings Inc. | business_services | 13 | 14 | no | 325K |  |  | losing money | Duet tech large | done: Too hard |
| G-1926 | COSM | Cosmos Health Inc. | healthcare_services | 13 | 76 | no | 396K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1927 | LHAI | Linkhome Holdings Inc. | real_estate | 12 | 20 | no | 33K |  |  | losing money; thin trading ~$33K/day | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1928 | CRMN | Skyline Builders Group Holding Ltd | building_construction | 12 | 46 | no | 265K |  |  | losing money | Duet tech large | done: Too hard |
| G-1929 | SOS | SOS Ltd | asset_managers_brokers | 12 | 4,132 | no | 60K |  |  | losing money | Duet | done: Too hard, reverse splits (Duet HC large lane) |
| G-1930 | BIRD | Smartbird, Inc. | it_services | 12 | 73 | no | 268K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-1931 | SOAR | SOAR AI, Inc. | transportation | 12 | 33 | no | 1,798K |  |  | losing money | Duet tech large | done: Too hard |
| G-1932 | BFRI | Biofrontera Inc. | pharma_biotech | 12 | 48 | no | 85K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1933 | BMR | Beamr Imaging Ltd. | software | 12 | 1 | no | 33K | yes |  | thin trading ~$33K/day | Duet tech large | done: Too hard |
| G-1934 | CNTX | Context Therapeutics Inc. | pharma_biotech | 12 |  | no | 186K | yes |  |  | Duet tech large | done: Too hard |
| G-1935 | EONR | EON Resources Inc. | energy | 12 | 12 | no | 265K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1936 | ZDAI | DirectBooking Technology Co., Ltd. | building_construction | 12 | 9 | no | 23K |  |  | losing money; thin trading ~$23K/day | Duet tech large | done: Too hard |
| G-1937 | TVRD | Tvardi Therapeutics, Inc. | pharma_biotech | 12 | 2 | no | 98K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1938 | OPHI | OptiPhi Computing Ltd. | medical_devices | 12 | 1 | no | 213K | yes |  |  | Duet tech large | done: Too hard |
| G-1939 | MRNO | Murano Global Investments Plc | restaurants_leisure | 12 | 63 | no | 47K |  |  | losing money; thin trading ~$47K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1940 | AGMH | AGM GROUP HOLDINGS, INC. | it_services | 12 | 175 | yes | 44K |  | fail | dilution 53%/yr; insiders 7%; thin trading ~$44K/day | Duet | done: Too hard (fails the micro-cap screen: dilution 53%/yr; thin trading ~$44K/day) |
| G-1941 | NNOX | Nano-X Imaging Ltd. | medical_devices | 12 | 17 | no | 347K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1942 | GTEC | Greenland Technologies Holding Corp. | industrial_machinery | 12 | 104 | yes | 95K |  | fail | dilution 11%/yr; insiders 1% | Duet | done (consumer large lane, 2026-12-23) |
| G-1943 | ACTU | ACTUATE THERAPEUTICS, INC. | pharma_biotech | 12 |  | no | 52K | yes |  |  | Duet tech large | done: Too hard |
| G-1944 | LVLU | Lulu's Fashion Lounge Holdings, Inc. | retail | 12 | 247 | no | 46K |  |  | losing money; thin trading ~$46K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1945 | AEON | AEON Biopharma, Inc. | pharma_biotech | 12 |  | no | 189K | yes |  |  | Duet tech large | done: Too hard |
| G-1946 | CUPR | Cuprina Holdings (Cayman) LTD | medical_devices | 12 | 0 | no | 120K | yes |  |  | Duet tech large | done: Too hard |
| G-1947 | UCL | uCloudlink Group Inc. | telecom_cable | 12 | 79 | no | 144K |  |  | losing money | Duet | done: Too hard (loss-making, under $1) |
| G-1948 | JAGU | Jaguar Uranium Corp. | materials | 12 |  | no | 109K | yes |  |  | Duet tech large | done: Too hard |
| G-1949 | CETY | Clean Energy Technologies, Inc. | utilities | 12 | 2 | no | 37K |  |  | losing money; thin trading ~$37K/day | Duet tech large | done: Too hard |
| G-1950 | IFBD | Infobird Co., Ltd | software | 12 | 7 | no | 13K |  |  | losing money; thin trading ~$13K/day | Duet | done: Too hard (loss-making) |
| G-1951 | ALGS | Aligos Therapeutics, Inc. | pharma_biotech | 11 | 34 | no | 5,234K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1952 | EJH | E-Home Household Service Holdings Ltd | business_services | 11 | 1,339 | yes | 314K |  | pass (dilution not checked) | insiders 23%; data gaps: balance sheet stale (2020-06-30) | Duet | done (HC small lane, Too hard) |
| G-1953 | PRT | PermRock Royalty Trust | energy | 11 | 3 | yes | 44K |  | pass | insiders 0%; thin trading ~$44K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1954 | LOCL | Local Bounti Corporation/DE | materials | 11 | 53 | no | 11K |  |  | losing money; thin trading ~$11K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1955 | BENF | Beneficient | banks | 11 | -39 | no | 21,064K | yes |  |  | Duet tech large | done: Too hard |
| G-1956 | VHUB | VenHub Global, Inc. | industrial_machinery | 11 | 0 | no | 126K | yes |  |  | Duet tech large | done: Too hard |
| G-1957 | MDBH | MDB Capital Holdings, LLC | banks | 11 | 4 | no | 18K |  |  | losing money; thin trading ~$18K/day | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1958 | MDXH | MDxHealth SA | healthcare_services | 11 | 144 | no | 83K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1959 | DYAI | DYADIC INTERNATIONAL INC | pharma_biotech | 11 | 3 | no | 43K |  |  | losing money; thin trading ~$43K/day | Duet | done (HC small lane, Too hard) |
| G-1960 | TMDE | TMD Energy Ltd | business_services | 11 | 545 | no | 49K |  |  | losing money; thin trading ~$49K/day | Duet tech large | done: Too hard |
| G-1961 | AEI | Alset Inc. | real_estate | 11 | 4 | no | 68K |  |  | losing money | Duet | done: Too hard, losing money, controlled (Duet HC large lane) |
| G-1963 | BAER | Bridger Aerospace Group Holdings, Inc. | business_services | 11 | 124 | no | 173K |  |  | losing money | Duet tech large | claimed |
| G-1962 | AWX | AVALON HOLDINGS CORP | business_services | 11 | 84 | yes | 24K |  | pass | insiders 42%; thin trading ~$24K/day | Duet | done (HC small lane, Too hard) |
| G-1964 | CVRX | CVRx, Inc. | medical_devices | 11 | 60 | no | 235K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1965 | BIYA | Baiya International Group Inc. | business_services | 11 | 1 | no | 363K | yes |  |  | Duet tech large | done: Too hard |
| G-1966 | TCRT | Alaunos Therapeutics, Inc. | pharma_biotech | 11 | 0 | no | 189K | yes |  |  | Duet tech large | done: Too hard |
| G-1967 | THH | TryHard Holdings Ltd | restaurants_leisure | 11 | 20 | yes | 29K |  | pass | insiders 53%; data gaps: no balance sheet; income in JPY; thin trading ~$29K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1968 | PBM | PSYENCE BIOMEDICAL LTD. | pharma_biotech | 11 |  | no | 141K | yes |  |  | Duet tech large | done: Too hard |
| G-1969 | BYAH | Park Ha Biological Technology Co., Ltd. | food_household | 11 | 3 | no | 5,806K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1970 | DLPN | Dolphin Entertainment, Inc. | business_services | 11 | 59 | no | 20K |  |  | losing money; thin trading ~$20K/day | Duet tech large | done: Too hard |
| G-1971 | LEXX | Lexaria Bioscience Corp. | pharma_biotech | 11 | 0 | no | 82K | yes |  |  | Duet tech large | done: Too hard |
| G-1972 | AQB | AQUABOUNTY TECHNOLOGIES INC | materials | 11 | 0 | no | 21K | yes |  | thin trading ~$21K/day | Duet tech large | done: Too hard |
| G-1973 | ITOC | iTonic Holdings Ltd | medical_devices | 10 | 1 | no | 36K | yes |  | thin trading ~$36K/day | Duet tech large | done: Too hard |
| G-1974 | WCT | Wellchange Holdings Co Ltd | software | 10 | 8 | no | 225K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-1975 | LSTA | LISATA THERAPEUTICS, INC. | pharma_biotech | 10 | 0 | no | 129K | yes |  |  | Duet tech large | done: Too hard |
| G-1976 | MMA | MIXED MARTIAL ARTS GROUP LTD | business_services | 10 | 1 | no | 45K |  |  | losing money; thin trading ~$45K/day | Duet tech large | done: Too hard |
| G-1977 | BRN | BARNWELL INDUSTRIES INC | energy | 10 | 12 | no | 34K |  |  | losing money; thin trading ~$34K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1978 | WVVI | WILLAMETTE VALLEY VINEYARDS INC | beverages | 10 | 38 | no | 18K |  |  | losing money; thin trading ~$18K/day | Duet | done (HC small lane, Too hard) |
| G-1979 | IMRN | Immuron Ltd | pharma_biotech | 10 | 5 | no | 43K |  |  | losing money; thin trading ~$43K/day | Duet | done (HC small lane, Too hard) |
| G-1980 | QNTM | Quantum Biopharma Ltd. | pharma_biotech | 10 | 0 | no | 225K | yes |  |  | Duet tech large | done: Too hard |
| G-1981 | OST | Ostin Technology Group Co., Ltd. | tech_hardware | 10 | 18 | no | 194K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, trading halted) |
| G-1982 | FEMY | FEMASYS INC | medical_devices | 10 | 2 | no | 96K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1983 | FAMI | Farmmi, Inc. | food_household | 10 | 49 | no | 13,450K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1984 | ENGS | Energys Group Ltd | building_construction | 10 | 19 | yes | 126K |  | fail | dilution 20%/yr; insiders 0%; data gaps: no balance sheet (empty after retry); currency GBP | Duet tech large | done: Too hard |
| G-1985 | TKLF | Tokyo Lifestyle Co., Ltd. | retail | 10 | 492 | yes | 5,974K |  | fail | dilution 127%/yr; insiders 71%; data gaps: no balance sheet | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1986 | ATYR | aTYR PHARMA INC | pharma_biotech | 10 | 0 | no | 229K | yes |  |  | Duet tech large | done: Too hard |
| G-1987 | PLUT | Plutus Financial Group Ltd | asset_managers_brokers | 10 | 1 | no | 10K |  |  | losing money; thin trading ~$10K/day | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1988 | BSEM | BioStem Technologies, Inc. | pharma_biotech | 10 | 33 | no | 110K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1989 | QH | QUHUO Ltd | business_services | 10 | 7,083 | no | 27K |  |  | losing money; thin trading ~$27K/day | Duet tech large | claimed |
| G-1990 | YOUL | Youlife Group Inc. | business_services | 10 | 303 | yes | 301K |  | pass | insiders 8%; data gaps: currency CNY; income stmt has duplicate FY2024 (CNY and USD  | Duet | done (HC small lane, Too hard) |
| G-1991 | TGE | Generation Essentials Group | restaurants_leisure | 10 |  | yes | 72K | yes | fail (dilution not checked) | data gaps: no insider holdings | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-1992 | GUTS | FRACTYL HEALTH, INC. | medical_devices | 10 | 0 | no | 191K | yes |  |  | Duet tech large | done: Too hard |
| G-1993 | VTIX | Virtuix Holdings Inc. | tech_hardware | 10 | 4 | no | 92K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-1994 | SRXH | SRX Global Inc. | beverages | 10 | 10 | no | 284K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-1995 | TULP | BLOOMIA HOLDINGS, INC. | materials | 10 | 48 | no | 23K |  |  | losing money; thin trading ~$23K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-1996 | BLNE | Beeline Holdings, Inc. | banks | 10 | 11 | no | 133K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-1997 | FGI | FGI Industries Ltd. | industrial_machinery | 10 | 125 | no | 77K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-1998 | VEEA | VEEA INC. | it_services | 9 | 0 | no | 4,237K | yes |  |  | Duet tech large | done: Too hard |
| G-1999 | HTCO | High-Trend International Group | transportation | 9 | 339 | no | 43K |  |  | losing money; thin trading ~$43K/day | Duet tech large | done: Too hard |
| G-2000 | EVRL | Everli Global Holdings Inc. | business_services | 9 |  | yes | 16,109K | yes | fail (dilution not checked) | data gaps: no insider holdings (null after retry); only 3 annual years | Duet tech large | done: Too hard |
| G-2001 | BIOX | Bioceres Crop Solutions Corp. | materials | 9 | 223 | no | 15K |  |  | losing money; thin trading ~$15K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-2002 | HPAI | Helport AI Ltd | software | 9 | 23 | no | 218K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-2003 | FLL | FULL HOUSE RESORTS INC | restaurants_leisure | 9 | 310 | no | 153K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2004 | GYRO | Gyrodyne, LLC | real_estate | 9 |  | no | 16K | yes |  | thin trading ~$16K/day | Duet tech large | done: Too hard |
| G-2005 | JCTC | JEWETT CAMERON TRADING CO LTD | retail | 9 | 37 | no | 24K |  |  | losing money; thin trading ~$24K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2006 | IHT | INNSUITES HOSPITALITY TRUST | real_estate | 9 | 9 | no | 76K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-2007 | BTBD | BT Brands, Inc. | restaurants_leisure | 9 | 13 | no | 11K |  |  | losing money; thin trading ~$11K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2008 | KYNB | KYNTRA BIO, INC. | pharma_biotech | 9 | 5 | no | 1,205K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2009 | BON | Bon Natural Life Ltd | pharma_biotech | 9 | 19 | no | 10K |  |  | losing money; thin trading ~$10K/day | Duet | done (HC small lane, Too hard) |
| G-2010 | INEO | INNEOVA Holdings Ltd | business_services | 9 | 27 | yes | 102K |  | fail | dilution 17%/yr; data gaps: no insider holdings (null after retry) | Duet | done (HC small lane, Too hard) |
| G-2011 | AEMD | AETHLON MEDICAL INC | pharma_biotech | 9 | 7 | no | 115K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2012 | SINT | Sintx Technologies, Inc. | medical_devices | 9 | 4 | no | 24K |  |  | losing money; thin trading ~$24K/day | Duet | done (HC small lane, Too hard) |
| G-2013 | CHOW | ChowChow Cloud International Holdings Lt | software | 9 | 70 | no | 126K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-2014 | ZTG | Zenta Group Co Ltd | business_services | 9 | 2 | no | 118K |  |  | losing money | Duet tech large | done: Too hard |
| G-2015 | TURB | Turbo Energy, S.A. | tech_hardware | 9 | 14 | yes | 33K |  | pass | insiders 0%; data gaps: no balance sheet; EUR; thin trading ~$33K/day | Duet | done: Too hard (price under $1, profits too thin, data gaps) |
| G-2016 | LZMH | LZ Technology Holdings Ltd | it_services | 9 | 35 | yes | 19K |  | pass | data gaps: no balance sheet data; no insider holdings data; thin trading ~$19K/day | Duet | done: Too hard (price collapse, under $1, data gaps) |
| G-2017 | GLXG | Galaxy Payroll Group Ltd | business_services | 9 | 4 | no | 1,310K |  |  | losing money | Duet tech large | done: Too hard |
| G-2018 | MODD | Modular Medical, Inc. | medical_devices | 9 |  | no | 129K | yes |  |  | Duet tech large | done: Too hard |
| G-2019 | SNSC | SunScout Holding Ltd | semiconductors | 9 | 5 |  | 100K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2020 | CLWT | EURO TECH HOLDINGS CO LTD | business_services | 9 | 13 | yes | 18K |  | pass | insiders 59%; data gaps: balance sheet dated 2020; thin trading ~$18K/day | Duet | done (HC small lane, Too hard) |
| G-2021 | CVR | CHICAGO RIVET & MACHINE CO | industrial_machinery | 9 | 28 | no | 73K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-2022 | XCUR | EXICURE, INC. | pharma_biotech | 9 | 0 | no | 384K | yes |  |  | Duet tech large | done: Too hard |
| G-2023 | JL | J-Long Group Ltd | retail | 9 | 40 | yes | 39K |  | pass | insiders 0%; data gaps: no balance sheet; thin trading ~$39K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-2024 | ATCX | ATLAS CRITICAL MINERALS Corp | materials | 9 | 0 | no | 14K | yes |  | thin trading ~$14K/day | Duet tech large | done: Too hard |
| G-2025 | HIND | Vyome Holdings, Inc | pharma_biotech | 9 | 0 | no | 56K | yes |  |  | Duet tech large | done: Too hard |
| G-2026 | CCTG | CCSC Technology International Holdings L | tech_hardware | 9 | 18 | no | 13,479K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-2027 | SNWV | SANUWAVE Health, Inc. | medical_devices | 9 | 41 | yes | 86K |  | fail | dilution 84%/yr; insiders 8% | Duet | done (HC small lane, Too hard) |
| G-2028 | WNW | Meiwu Technology Co Ltd | food_household | 8 | 6 | no | 767K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2029 | LIQT | LIQTECH INTERNATIONAL INC | industrial_machinery | 8 | 16 | no | 63K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-2030 | ENSC | Ensysce Biosciences, Inc. | pharma_biotech | 8 | 6 | no | 70K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2031 | DDC | DDC Enterprise Ltd | food_household | 8 | 50 | yes | 3,613K |  | fail | dilution 126%/yr; cash ~5 months of losses; insiders 49%; data gaps: CNY | Duet | done (HC small lane, Too hard) |
| G-2032 | MARPS | MARINE PETROLEUM TRUST | energy | 8 | 1 | yes | 14K |  | pass | insiders 24%; thin trading ~$14K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-2033 | PLSM | Pulsenmore Ltd. | medical_devices | 8 | 14 | no | 19K |  |  | losing money; thin trading ~$19K/day | Duet | done (HC small lane, Too hard) |
| G-2034 | EPSM | Epsium Enterprise Ltd | business_services | 8 | 1 | no | 929K |  |  | losing money | Duet tech large | done: Too hard |
| G-2035 | ASTC | ASTROTECH Corp | industrial_machinery | 8 | 1 | no | 70K | yes |  |  | Duet tech large | done: Too hard |
| G-2036 | INTS | INTENSITY THERAPEUTICS, INC. | pharma_biotech | 8 |  | no | 39K | yes |  | thin trading ~$39K/day | Duet tech large | done: Too hard |
| G-2037 | RADX | Radiopharm Theranostics Ltd | pharma_biotech | 8 | 3 | no | 250K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2038 | LFWD | Lifeward Ltd. | medical_devices | 8 | 31 | no | 33K |  |  | losing money; thin trading ~$33K/day | Duet | done (HC small lane, Too hard) |
| G-2039 | PAVM | PAVmed Inc. | medical_devices | 8 | 0 | no | 50K | yes |  |  | Duet tech large | done: Too hard |
| G-2040 | SAEN | Genenta Science S.p.A. | pharma_biotech | 8 |  | no | 23K | yes |  | thin trading ~$23K/day | Duet tech large | done: Too hard |
| G-2041 | BCDA | BioCardia, Inc. | pharma_biotech | 8 | 0 | no | 70K | yes |  |  | Duet tech large | done: Too hard |
| G-2042 | TPET | Trio Petroleum Corp | energy | 8 | 1 | no | 295K | yes |  |  | Duet tech large | done: Too hard |
| G-2043 | UZX | Linkage Global Inc | retail | 8 | 10 | no | 133K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2044 | JCSE | JE Cleantech Holdings Ltd | industrial_machinery | 8 | 29 | yes | 14K |  | pass | insiders 16%; data gaps: SGD; no balance sheet (empty twice); thin trading ~$14K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-2045 | MYND | Mynd.ai, Inc. | tech_hardware | 8 | 555 | no | 4,790K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-2046 | FGL | Founder Group Ltd | building_construction | 8 | 13,324 | yes | 22,714K |  | fail | dilution 23%/yr; insiders 0%; data gaps: no balance sheet (empty after retry); currency MYR | Duet tech large | done: Too hard |
| G-2047 | SFHG | SAMFINE CREATION HOLDINGS GROUP Ltd | media_entertainment | 8 | 10 | no | 8K |  |  | losing money; thin trading ~$8K/day | Duet | done: Too hard (loss-making) |
| G-2048 | STEM | STEM, INC. | it_services | 8 | 146 | no | 1,272K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2049 | EPOW | E-Power Inc. | tech_hardware | 8 | 15 | no | 18K |  |  | losing money; thin trading ~$18K/day | Duet | done: Too hard (loss-making, price collapse) |
| G-2050 | MWG | Multi Ways Holdings Ltd | industrial_machinery | 8 | 56 | no | 39K |  |  | losing money; thin trading ~$39K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-2051 | AIFC | AI Financial Corp | asset_managers_brokers | 8 | 12 | no | 290K |  |  | losing money | Duet | done: Too hard, reverse splits (Duet HC large lane) |
| G-2052 | ADXN | Addex Therapeutics Ltd. | pharma_biotech | 8 | 0 | no | 118K | yes |  |  | Duet tech large | done: Too hard |
| G-2053 | BQ | Boqii Holding Ltd | retail | 8 | 27,881 | no | 24K |  |  | losing money; thin trading ~$24K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2054 | CVKD | Cadrenal Therapeutics, Inc. | pharma_biotech | 8 |  | no | 112K | yes |  |  | Duet tech large | done: Too hard |
| G-2055 | HSCS | HeartSciences Inc. | banks | 8 | 0 | no | 105K | yes |  |  | Duet tech large | done: Too hard |
| G-2056 | YXT | YXT.COM GROUP HOLDING Ltd | software | 8 | 27 | no | 490K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-2057 | FMND | Ruanyun Edai Technology Inc. | software | 8 | 8 | no | 30K |  |  | losing money; thin trading ~$30K/day | Duet | done: Too hard (loss-making, price collapse) |
| G-2058 | MGRX | MANGOCEUTICALS, INC. | healthcare_services | 8 | 0 | no | 158K | yes |  |  | Duet tech large | done: Too hard |
| G-2059 | BTLN | Brightline Interactive, Inc./NV | it_services | 8 | 2 | no | 65K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-2060 | AMTD | AMTD IDEA GROUP | banks | 8 | 26 | yes | 52K |  | fail | dilution 22%/yr; data gaps: balance sheet stale (2020) and in HKD; no insider data | Duet | done: Too hard, data can't be checked (Duet HC large lane) |
| G-2061 | YHGJ | YUNHONG GREEN CTI LTD. | materials | 7 | 20 | no | 534K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-2062 | SKYQ | Sky Quarry Inc. | business_services | 7 | 0 | no | 247K | yes |  |  | Duet tech large | done: Too hard |
| G-2063 | ASTI | Ascent Solar Technologies, Inc. | semiconductors | 7 | 0 | no | 189K | yes |  |  | Duet tech large | done: Too hard |
| G-2064 | BNKK | BONK, INC. | banks | 7 | 9 | no | 2,814K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-2065 | AMS | AMERICAN SHARED HOSPITAL SERVICES | healthcare_services | 7 | 31 | no | 32K |  |  | losing money; thin trading ~$32K/day | Duet | done (HC small lane, Too hard) |
| G-2066 | EHTH | eHealth, Inc. | insurance | 7 | 470 | no | 151K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-2067 | VIDA | VIDA Global Inc. | software | 7 | 1 | no | 52K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2068 | PTIV | Pineapple Financial Inc. | banks | 7 | 3 | no | 482K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-2069 | TOPS | TOP SHIPS INC. | transportation | 7 | 211 | no | 99K |  |  | losing money | Duet tech large | done: Too hard |
| G-2070 | WKSP | Worksport Ltd | autos | 7 | 21 | no | 103K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2071 | DARE | Dare Bioscience, Inc. | pharma_biotech | 7 | 1 | no | 94K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2072 | GDTC | CytoMed Therapeutics Ltd | pharma_biotech | 7 | 0 | no | 7K | yes |  | thin trading ~$7K/day | Duet tech large | done: Too hard |
| G-2073 | GIXI | Gix Internet Ltd. | software | 7 | 10 | no | 3,340K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-2074 | IRIX | IRIDEX CORP | medical_devices | 7 | 49 | no | 24K |  |  | losing money; thin trading ~$24K/day | Duet | done (HC small lane, Too hard) |
| G-2075 | GNS | Genius Group Ltd | software | 7 | 8 | no | 321K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2076 | OCG | Oriental Culture Holding LTD | business_services | 7 | 7 | no | 26K |  |  | losing money; thin trading ~$26K/day | Duet tech large | done: Too hard |
| G-2077 | PTN | PALATIN TECHNOLOGIES INC | pharma_biotech | 7 | 5 | no | 131K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2078 | TDIC | Dreamland Ltd | business_services | 7 | 109 | no | 3,560K |  |  | losing money | Duet tech large | done: Too hard |
| G-2079 | BLIN | Bridgeline Digital, Inc. | software | 7 | 16 | no | 69K |  |  | losing money | Duet | done: Too hard (loss-making, under $1) |
| G-2080 | AXNX | Axonex AI Group Ltd | business_services | 7 | 11 | no | 24K |  |  | losing money; thin trading ~$24K/day | Duet tech large | done: Too hard |
| G-2081 | UPC | Universe Pharmaceuticals INC | pharma_biotech | 7 | 158 | no | 85K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2082 | TPST | Tempest Therapeutics, Inc. | pharma_biotech | 7 |  | no | 6,339K | yes |  |  | Duet tech large | done: Too hard |
| G-2083 | SLGB | Smart Logistics Global Ltd | transportation | 7 | 34 | no | 1,126K |  |  | losing money | Duet tech large | done: Too hard |
| G-2084 | AUID | authID Inc. | software | 7 | 2 | no | 29,011K |  |  | losing money | Duet | done: Too hard (loss-making, under $1) |
| G-2085 | EXYN | Exyn Technologies, Inc. | software | 7 | 3 | no | 137K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2086 | SEED | Origin Agritech LTD | materials | 7 | 12 | no | 16K |  |  | losing money; thin trading ~$16K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-2087 | IOTR | iOThree Ltd | telecom_cable | 7 | 8 | no | 14K |  |  | losing money; thin trading ~$14K/day | Duet | done: Too hard (loss-making) |
| G-2088 | HUDI | Huadi International Group Co., Ltd. | materials | 7 | 58 | no | 40K |  |  | losing money; thin trading ~$40K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-2089 | BRFH | BARFRESH FOOD GROUP INC. | food_household | 7 | 22 | no | 14K |  |  | losing money; thin trading ~$14K/day | Duet | done (HC small lane, Too hard) |
| G-2090 | HTOO | Fusion Fuel Green PLC | industrial_machinery | 7 | 37 | no | 13K |  |  | losing money; thin trading ~$13K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-2091 | ALAR | Alarum Technologies Ltd. | software | 7 | 50 | no | 108K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2092 | AUST | Austin Gold Corp. | materials | 7 |  | no | 20K | yes |  | thin trading ~$20K/day | Duet tech large | done: Too hard |
| G-2093 | UCAR | U Power Ltd | tech_hardware | 7 | 0 | no | 948K | yes |  |  | Duet tech large | done: Too hard |
| G-2094 | MSAI | MultiSensor AI Holdings, Inc. | industrial_machinery | 7 | 6 | no | 10,260K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-2095 | RMCF | Rocky Mountain Chocolate Factory, Inc. | food_household | 7 | 27 | no | 36K |  |  | losing money; thin trading ~$36K/day | Duet | done (HC small lane, Too hard) |
| G-2096 | PLAG | Planet Green Holdings Corp. | food_household | 7 | 10 | no | 4,472K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2097 | BIVI | BIOVIE INC. | pharma_biotech | 7 |  | no | 136K | yes |  |  | Duet tech large | done: Too hard |
| G-2098 | LOOP | Loop Industries, Inc. | materials | 7 | 1 | no | 4,660K | yes |  |  | Duet tech large | done: Too hard |
| G-2099 | EDUC | EDUCATIONAL DEVELOPMENT CORP | business_services | 7 | 20 | yes | 17K |  | pass | insiders 27%; thin trading ~$17K/day | Duet | done (HC small lane, Too hard) |
| G-2100 | INTJ | Intelligent Group Ltd | business_services | 7 | 2 | yes | 27K |  | fail | dilution 16%/yr; insiders 0%; data gaps: HKD; no balance sheet (empty twice); thin trading ~$27K/day | Duet | done (HC small lane, Too hard) |
| G-2101 | BTCT | BTC Digital Ltd. | banks | 6 | 17 | no | 87K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-2102 | AMBO | Ambow Education Holding Ltd. | business_services | 6 | 12 | no | 43K |  |  | losing money; thin trading ~$43K/day | Duet tech large | done: Too hard |
| G-2103 | NWTG | Newton Golf Company, Inc. | industrial_machinery | 6 | 8 | no | 58K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-2104 | NAII | NATURAL ALTERNATIVES INTERNATIONAL INC | pharma_biotech | 6 | 133 | no | 16K |  |  | losing money; thin trading ~$16K/day | Duet | done (HC small lane, Too hard) |
| G-2106 | NDRA | ENDRA Life Sciences Inc. | medical_devices | 6 | 0 | no | 34K | yes |  | thin trading ~$34K/day | Duet tech large | done: Too hard |
| G-2107 | LIMN | Liminatus Pharma, Inc. | pharma_biotech | 6 |  | no | 111K | yes |  |  | Duet tech large | done: Too hard |
| G-2108 | RGNT | REGENTIS BIOMATERIALS LTD. | medical_devices | 6 |  | no | 35K | yes |  | thin trading ~$35K/day | Duet tech large | done: Too hard |
| G-2109 | DAVI | DAVION HEALTHCARE PLC | medical_devices | 6 |  |  | 117K | yes |  |  | Duet tech large | done: Too hard |
| G-2105 | MBRX | Moleculin Biotech, Inc. | pharma_biotech | 6 | 0 | yes | 256K | yes | fail | dilution 150%/yr; cash ~3 months of losses; insiders 7% | Duet | done (HC small lane, Too hard) |
| G-2110 | XTLB | XTL BIOPHARMACEUTICALS LTD | pharma_biotech | 6 | 4 | no | 4,589K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2111 | REBN | Reborn Coffee, Inc. | restaurants_leisure | 6 | 18 | no | 24K |  |  | losing money; thin trading ~$24K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2112 | CURX | Curanex Pharmaceuticals Inc | pharma_biotech | 6 |  | no | 48K | yes |  | thin trading ~$48K/day | Duet tech large | done: Too hard |
| G-2113 | YFOR | YYForce Inc. | business_services | 6 | 42 | no | 3,110K |  |  | losing money | Duet tech large | done: Too hard |
| G-2114 | WAFU | Wah Fu Education & Technology Group Ltd. | business_services | 6 | 6 | no | 10K |  |  | losing money; thin trading ~$10K/day | Duet tech large | done: Too hard |
| G-2115 | AIM | AIM ImmunoTech Inc. | pharma_biotech | 6 | 0 | no | 99K | yes |  |  | Duet tech large | done: Too hard |
| G-2116 | AZIO | AZIO AI HOLDINGS, INC. | autos | 6 | 10 | no | 156K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2117 | CNSP | CNS Pharmaceuticals, Inc. | pharma_biotech | 6 |  | no | 40K | yes |  | thin trading ~$40K/day | Duet tech large | done: Too hard |
| G-2118 | RAIN | Rain Enhancement Technologies Holdco, In | industrial_machinery | 6 | 0 | no | 49K | yes |  | thin trading ~$49K/day | Duet tech large | done: Too hard |
| G-2119 | EBON | Ebang International Holdings Inc. | asset_managers_brokers | 6 | 7 | no | 15K |  |  | losing money; thin trading ~$15K/day | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-2120 | SCAG | Scage Future | autos | 6 | 14 | no | 1,250K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2121 | XWEL | XWELL, Inc. | business_services | 6 | 33 | no | 26K |  |  | losing money; thin trading ~$26K/day | Duet tech large | done: Too hard |
| G-2122 | NCI | Neo-Concept International Group Holdings | apparel_luxury | 6 | 50 | no | 223K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2123 | PSIG | PS International Group Ltd. | transportation | 6 | 27 | no | 3,073K |  |  | losing money | Duet tech large | done: Too hard |
| G-2124 | INHD | INNO HOLDINGS INC. | retail | 6 | 7 | no | 1,033K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2125 | XHG | XChange TEC.INC | insurance | 6 | 56 | no | 9,431K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-2126 | GURE | GULF RESOURCES, INC. | materials | 6 | 35 | no | 38K |  |  | losing money; thin trading ~$38K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-2127 | BMRA | BIOMERICA INC | pharma_biotech | 6 | 4 | no | 12K |  |  | losing money; thin trading ~$12K/day | Duet | done (HC small lane, Too hard) |
| G-2128 | TCRX | TScan Therapeutics, Inc. | pharma_biotech | 6 | 5 | no | 84K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2129 | WFF | WF Holding Ltd | industrial_machinery | 6 | 188 | no | 6,384K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-2130 | SNOA | Sonoma Pharmaceuticals, Inc. | medical_devices | 6 | 24 | no | 468K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2131 | MEDS | DataMeds AI, Inc. | healthcare_services | 6 | 15 | no | 10,107K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2132 | PCSA | Processa Pharmaceuticals, Inc. | pharma_biotech | 6 |  | no | 145K | yes |  |  | Duet tech large | done: Too hard |
| G-2133 | CABR | Caring Brands, Inc. | food_household | 6 | 0 | no | 71K | yes |  |  | Duet tech large | done: Too hard |
| G-2134 | CNSY | CERENOME, INC. | pharma_biotech | 6 | 4 | no | 149K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2136 | ACXP | Acurx Pharmaceuticals, Inc. | pharma_biotech | 6 |  | no | 56K | yes |  |  | Duet tech large | done: Too hard |
| G-2135 | BDMD | Baird Medical Investment Holdings Ltd | medical_devices | 6 | 18 | yes | 530K |  | fail | cash ~0 months of losses; insiders 33% | Duet | done (HC small lane, Too hard) |
| G-2137 | VMAR | Vision Marine Technologies Inc. | aerospace_defense | 6 | 72 | no | 57K |  |  | losing money | Duet tech large | done: Too hard |
| G-2138 | TDTH | Trident Digital Tech Holdings Ltd | business_services | 5 | 574 | no | 59K |  |  | losing money | Duet tech large | done: Too hard |
| G-2139 | RKTO | Rocket One Inc. | pharma_biotech | 5 |  | no | 1,103K | yes |  |  | Duet tech large | done: Too hard |
| G-2140 | SNGX | SOLIGENIX, INC. | pharma_biotech | 5 | 0 | no | 42K | yes |  | thin trading ~$42K/day | Duet tech large | done: Too hard |
| G-2141 | AIMD | Ainos, Inc. | tech_hardware | 5 | 1 | no | 81K | yes |  |  | Duet tech large | done: Too hard |
| G-2142 | DUKR | DUKE Robotics Corp. | aerospace_defense | 5 | 0 | no | 48K | yes |  | thin trading ~$48K/day | Duet tech large | done: Too hard |
| G-2143 | PHIO | Phio Pharmaceuticals Corp. | pharma_biotech | 5 | 0 | no | 34K | yes |  | thin trading ~$34K/day | Duet tech large | done: Too hard |
| G-2144 | ARBB | ARB IOT Group Ltd | it_services | 5 | 58 | no | 23K |  |  | losing money; thin trading ~$23K/day | Duet | done: Too hard (loss-making) |
| G-2145 | VNRX | VOLITIONRX LTD | pharma_biotech | 5 | 4 | no | 122K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2146 | CRE | Cre8 Enterprise Ltd | media_entertainment | 5 | 14 | yes | 4,240K |  | pass | data gaps: no balance sheet data; no insider holdings data | Duet | done: Too hard (too small, data gaps, thin trading) |
| G-2147 | NMTC | NEUROONE MEDICAL TECHNOLOGIES Corp | medical_devices | 5 | 11 | no | 54K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2148 | AMOD | ALPHA MODUS HOLDINGS, INC. | real_estate | 5 | 0 | no | 4,357K | yes |  |  | Duet tech large | done: Too hard |
| G-2149 | FMST | Foremost Clean Energy Ltd. | materials | 5 |  | no | 43K | yes |  | thin trading ~$43K/day | Duet tech large | done: Too hard |
| G-2150 | MTEX | MANNATECH INC | pharma_biotech | 5 | 103 | no | 28K |  |  | losing money; thin trading ~$28K/day | Duet | done (HC small lane, Too hard) |
| G-2151 | FRTT | Fort Technology Inc | materials | 5 | 12 | no | 113K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-2152 | MSN | EMERSON RADIO CORP | tech_hardware | 5 | 6 | no | 18K |  |  | losing money; thin trading ~$18K/day | Duet | done: Too hard (loss-making, under $1) |
| G-2153 | DTST | Data Storage Corp | it_services | 5 | 1 | no | 322K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-2154 | OPNW | OpenWorld, Inc. | banks | 5 | 16 | no | 87K |  |  | losing money | Duet | done: Too hard, reverse splits (Duet HC large lane) |
| G-2155 | TSGB | TREASURE GLOBAL INC | business_services | 5 | 43 | no | 352K |  |  | losing money | Duet tech large | done: Too hard |
| G-2156 | BAOS | Baosheng Media Group Holdings Ltd | business_services | 5 | 0 | no | 754K | yes |  |  | Duet tech large | done: Too hard |
| G-2157 | SNES | SenesTech, Inc. | materials | 5 | 3 | no | 21K |  |  | losing money; thin trading ~$21K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-2158 | INBS | INTELLIGENT BIO SOLUTIONS INC. | medical_devices | 5 | 4 | no | 58K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2159 | OXBR | OXBRIDGE RE HOLDINGS Ltd | insurance | 5 | 2 | no | 2,136K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-2160 | SCLX | Scilex Holding Co | pharma_biotech | 5 | 38 | no | 178K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2161 | YJ | Yunji Inc. | retail | 5 | 38 | no | 35K |  |  | losing money; thin trading ~$35K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2162 | WOK | WORK Medical Technology Group LTD | medical_devices | 5 | 2,776 | no | 65K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2163 | MITQ | MOVING iMAGE TECHNOLOGIES INC. | industrial_machinery | 5 | 18 | no | 8K |  |  | losing money; thin trading ~$8K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-2164 | APUS | Apimeds Pharmaceuticals US, Inc. | pharma_biotech | 5 | 3 | no | 11,500K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2165 | PULM | Pulmatrix, Inc. | pharma_biotech | 5 | 0 | no | 111K | yes |  |  | Duet tech large | done: Too hard |
| G-2166 | VESI | Vesicor Therapeutics Holdings, Inc. | pharma_biotech | 5 |  | yes | 3,119K | yes | fail | buybacks -5%/yr; insiders 23% | Duet | done (HC small lane, Too hard) |
| G-2167 | ATXG | ADDENTAX GROUP CORP. | business_services | 5 | 11 | no | 27K |  |  | losing money; thin trading ~$27K/day | Duet tech large | done: Too hard |
| G-2168 | PPCB | Propanc Biopharma, Inc. | pharma_biotech | 5 |  | no | 20,921K | yes |  |  | Duet tech large | done: Too hard |
| G-2169 | VTGN | Vistagen Therapeutics, Inc. | pharma_biotech | 5 | 2 | no | 128K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2170 | EEIQ | EpicQuest Education Group International  | business_services | 5 | 11 | no | 38K |  |  | losing money; thin trading ~$38K/day | Duet tech large | done: Too hard |
| G-2171 | CDIO | Cardio Diagnostics Holdings, Inc. | pharma_biotech | 5 | 0 | no | 82K | yes |  |  | Duet tech large | done: Too hard |
| G-2172 | CISO | CISO Global, Inc. | business_services | 5 | 24 | no | 378K |  |  | losing money | Duet tech large | done: Too hard |
| G-2173 | SKYE | Skye Bioscience, Inc. | pharma_biotech | 5 |  | no | 74K | yes |  |  | Duet tech large | done: Too hard |
| G-2174 | KRKR | 36Kr Holdings Inc. | business_services | 5 | 40 | yes | 11K |  | pass | insiders 7%; data gaps: CNY; balance sheet dated 2023; thin trading ~$11K/day | Duet | done (HC small lane, Too hard) |
| G-2175 | DFSC | DEFSEC Technologies Inc. | software | 5 | 6 | no | 180K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-2176 | ACON | Aclarion, Inc. | healthcare_services | 5 | 0 | no | 29K | yes |  | thin trading ~$29K/day | Duet tech large | done: Too hard |
| G-2177 | JEM | 707 Cayman Holdings Ltd. | retail | 5 | 316 | no | 12,506K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2178 | SYNX | Silynxcom Ltd. | tech_hardware | 5 | 6 | no | 34K |  |  | losing money; thin trading ~$34K/day | Duet | done: Too hard (loss-making, under $1) |
| G-2179 | BIOT | INSTINCT BIO TECHNICAL CO HOLDINGS INC. | food_household | 5 |  | no | 37K | yes |  | thin trading ~$37K/day | Duet tech large | done: Too hard |
| G-2180 | PRSO | Peraso Inc. | semiconductors | 5 | 7 | no | 160K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2181 | FUSE | Fusemachines Inc. | it_services | 5 | 7 | no | 124K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2182 | SNTG | Sentage Holdings Inc. | banks | 5 | 0 | no | 15K | yes |  | thin trading ~$15K/day | Duet tech large | done: Too hard |
| G-2183 | CALC | CalciMedica, Inc. | pharma_biotech | 5 |  | no | 112K | yes |  |  | Duet tech large | done: Too hard |
| G-2184 | GWAV | Greenwave Technology Solutions, Inc. | business_services | 5 | 63 | no | 18K |  |  | losing money; thin trading ~$18K/day | Duet tech large | done: Too hard |
| G-2185 | POWB | POWERBANK Corp | building_construction | 5 | 25 | no | 65K |  |  | losing money | Duet tech large | done: Too hard |
| G-2186 | EVGN | Evogene Ltd. | materials | 5 | 1 | no | 29K |  |  | losing money; thin trading ~$29K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-2187 | HIHO | HIGHWAY HOLDINGS LTD | industrial_machinery | 5 | 7 | no | 638K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-2188 | LUCY | Innovative Eyewear Inc | medical_devices | 4 | 4 | no | 83K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2189 | MOBX | MOBIX LABS, INC | semiconductors | 4 | 8 | no | 18,042K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-2190 | GXAI | GAXOS.AI INC. | software | 4 | 8 | no | 277K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2191 | INTZ | INTRUSION INC | tech_hardware | 4 | 7 | no | 315K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2192 | CLIK | Click Holdings Ltd. | business_services | 4 | 17 | yes | 545K |  | fail | dilution 150%/yr; insiders 68%; data gaps: HKD; no FY2024; FY2023 also listed in USD (rev 5657130 sh 14 | Duet | done (HC small lane, Too hard) |
| G-2193 | CANF | Can-Fite BioPharma Ltd. | pharma_biotech | 4 | 0 | no | 36K | yes |  | thin trading ~$36K/day | Duet tech large | done: Too hard |
| G-2194 | ORKT | ORANGEKLOUD TECHNOLOGY INC. | software | 4 | 2 | no | 101K |  |  | losing money | Duet | done: Too hard (loss-making, under $1) |
| G-2195 | NVNO | enVVeno Medical Corp | medical_devices | 4 | 0 | no | 33K | yes |  | thin trading ~$33K/day | Duet tech large | done: Too hard |
| G-2196 | BGMS | Bio Green Med Solution, Inc. | business_services | 4 | 2 | no | 13K |  |  | losing money; thin trading ~$13K/day | Duet tech large | done: Too hard |
| G-2197 | LHSW | Lianhe Sowell International Group Ltd | software | 4 | 294 | no | 64K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-2198 | HCWB | HCW Biologics Inc. | pharma_biotech | 4 | 9 | no | 63K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2199 | CPOP | Pop Culture Group Co., Ltd | restaurants_leisure | 4 | 250 | no | 38K |  |  | losing money; thin trading ~$38K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2200 | BTOC | Armlogi Holding Corp. | transportation | 4 | 173 | no | 24K |  |  | losing money; thin trading ~$24K/day | Duet tech large | done: Too hard |
| G-2201 | MTR | MESA ROYALTY TRUST/TX | energy | 4 | 0 | yes | 21K | yes | fail | data gaps: no insider data; thin trading ~$21K/day | Duet tech large | done: Too hard |
| G-2202 | NAMI | Jinxin Technology Holding Co | business_services | 4 | 30 | no | 47K |  |  | losing money; thin trading ~$47K/day | Duet tech large | done: Too hard |
| G-2203 | GLE | Global Engine Group Holding Ltd | it_services | 4 | 4 | no | 9K |  |  | losing money; thin trading ~$9K/day | Duet | done: Too hard (loss-making) |
| G-2204 | CLRB | Cellectar Biosciences, Inc. | pharma_biotech | 4 |  | no | 51K | yes |  |  | Duet tech large | done: Too hard |
| G-2205 | PRFX | PRF Technologies Ltd. | pharma_biotech | 4 | 0 | no | 220K | yes |  |  | Duet tech large | done: Too hard |
| G-2206 | AZTR | Azitra, Inc. | pharma_biotech | 4 | 0 | no | 28K | yes |  | thin trading ~$28K/day | Duet tech large | done: Too hard |
| G-2207 | ALZN | Alzamend Neuro, Inc. | pharma_biotech | 4 |  | no | 34K | yes |  | thin trading ~$34K/day | Duet tech large | done: Too hard |
| G-2208 | LGVN | Longeveron Inc. | pharma_biotech | 4 | 1 | no | 46K |  |  | losing money; thin trading ~$46K/day | Duet | done (HC small lane, Too hard) |
| G-2209 | CYCU | Cycurion, Inc. | it_services | 4 | 17 | no | 172K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-2210 | PRZO | ParaZero Technologies Ltd. | aerospace_defense | 4 | 1 | no | 124K |  |  | losing money | Duet tech large | done: Too hard |
| G-2211 | NHTC | NATURAL HEALTH TRENDS CORP | business_services | 4 | 34 | no | 47K |  |  | losing money; thin trading ~$47K/day | Duet tech large | done: Too hard |
| G-2212 | OPAD | Offerpad Solutions Inc. | real_estate | 4 | 350 | no | 49K |  |  | losing money; thin trading ~$49K/day | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-2213 | ALLR | Allarity Therapeutics, Inc. | pharma_biotech | 4 | 0 | no | 208K | yes |  |  | Duet tech large | done: Too hard |
| G-2214 | VIVS | VivoSim Labs, INC. | pharma_biotech | 4 | 0 | no | 1,673K | yes |  |  | Duet tech large | done: Too hard |
| G-2215 | HKPD | Cellyan Biotechnology Co., Ltd | healthcare_services | 4 | 41 | no | 79K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2216 | HUHU | HUHUTECH International Group Inc. | materials | 4 | 24 | no | 962K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-2217 | CENN | Cenntro Inc. | autos | 4 | 58 | no | 235K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2218 | UFG | Uni-Fuels Holdings Ltd | business_services | 4 | 31 | yes | 5,060K |  | pass | insiders 50%; data gaps: no balance sheet (empty after retry) | Duet | done (HC small lane, Too hard) |
| G-2219 | JUNS | JUPITER NEUROSCIENCES, INC. | pharma_biotech | 4 | 0 | no | 20,937K | yes |  |  | Duet tech large | done: Too hard |
| G-2220 | GTBP | GT Biopharma, Inc. | pharma_biotech | 4 |  | no | 390K | yes |  |  | Duet tech large | done: Too hard |
| G-2221 | FLUX | Flux Power Holdings, Inc. | tech_hardware | 4 | 36 | no | 50K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2222 | CJMB | CALLAN JMB INC. | business_services | 4 | 9 | no | 47K |  |  | losing money; thin trading ~$47K/day | Duet tech large | done: Too hard |
| G-2223 | BGLC | BioNexus Gene Lab Corp | healthcare_services | 4 | 1 | no | 9,773K | yes |  |  | Duet tech large | done: Too hard |
| G-2224 | CHNR | CHINA NATURAL RESOURCES INC | materials | 4 | 2 | no | 22K |  |  | losing money; thin trading ~$22K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-2225 | CYN | Cyngn Inc. | it_services | 4 | 0 | no | 168K | yes |  |  | Duet tech large | done: Too hard |
| G-2226 | SUNE | SUNation Energy, Inc. | semiconductors | 4 | 54 | no | 127K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2227 | PDC | Perpetuals.com Ltd | it_services | 4 | 2 | no | 6,394K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2228 | NIKI | Niki BioSolutions, Inc. | industrial_machinery | 4 | 1 | no | 28K |  |  | losing money; thin trading ~$28K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-2229 | IBG | Innovation Beverage Group Ltd | beverages | 4 | 2 | no | 58K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2230 | BKYI | BIO KEY INTERNATIONAL INC | software | 4 | 7 | no | 265K |  |  | losing money | Duet | done: Too hard (loss-making) |
| G-2231 | ICCM | IceCure Medical Ltd. | medical_devices | 4 | 4 | no | 4,175K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2232 | SILO | Silo Pharma, Inc. | pharma_biotech | 4 | 0 | no | 135K | yes |  |  | Duet tech large | done: Too hard |
| G-2233 | AZI | Autozi Internet Technology (Global) Ltd. | business_services | 4 | 593 | no | 784K |  |  | losing money | Duet tech large | done: Too hard |
| G-2234 | CELZ | CREATIVE MEDICAL TECHNOLOGY HOLDINGS, IN | pharma_biotech | 4 | 0 | no | 30K | yes |  | thin trading ~$30K/day | Duet tech large | done: Too hard |
| G-2235 | HTCR | HeartCore Enterprises, Inc. | it_services | 4 | 4 | yes | 14K |  | pass | insiders 49%; thin trading ~$14K/day | Duet | done: Too hard (price spike, thin float, one-off profit) |
| G-2236 | RVSN | Rail Vision Ltd. | aerospace_defense | 4 | 1 | no | 35K |  |  | losing money; thin trading ~$35K/day | Duet tech large | done: Too hard |
| G-2237 | SNTI | Senti Biosciences Holdings, Inc. | pharma_biotech | 4 | 0 | no | 52K | yes |  |  | Duet tech large | done: Too hard |
| G-2238 | BFRG | BullFrog AI Holdings, Inc. | pharma_biotech | 4 | 0 | no | 1,138K | yes |  |  | Duet tech large | done: Too hard |
| G-2239 | WLDS | Wearable Devices Ltd. | tech_hardware | 4 | 1 | no | 31K | yes |  | thin trading ~$31K/day | Duet tech large | done: Too hard |
| G-2240 | GBR | New Concept Energy, Inc. | energy | 4 | 0 | no | 9K | yes |  | thin trading ~$9K/day | Duet tech large | done: Too hard |
| G-2241 | CLDI | Calidi Biotherapeutics, Inc. | pharma_biotech | 4 |  | no | 107K | yes |  |  | Duet tech large | done: Too hard |
| G-2242 | NUWE | Nuwellis, Inc. | medical_devices | 4 | 9 | no | 84K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2243 | CXAI | CXApp Inc. | software | 4 | 7 | no | 76K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-2244 | BMGL | Basel Medical Group Ltd | healthcare_services | 4 | 109 | no | 78K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2245 | FCUV | FOCUS UNIVERSAL INC. | industrial_machinery | 4 | 2 | no | 3,614K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-2246 | MIRA | MIRA PHARMACEUTICALS, INC. | pharma_biotech | 4 |  | no | 3,092K | yes |  |  | Duet tech large | done: Too hard |
| G-2247 | IZM | ICZOOM Group Inc. | retail | 3 | 48 | yes | 949K |  | pass | insiders 5%; data gaps: no balance sheet | Duet | done (consumer large lane, 2026-12-23) |
| G-2248 | DFNS | T3 Defense Inc. | business_services | 3 | 22 | no | 4,100K |  |  | losing money | Duet tech large | done: Too hard |
| G-2249 | NCRA | NOCERA, INC. | materials | 3 | 11 | no | 44K |  |  | losing money; thin trading ~$44K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-2250 | MTVA | MetaVia Inc. | pharma_biotech | 3 |  | no | 61K | yes |  |  | Duet tech large | done: Too hard |
| G-2251 | QCLS | Q/C TECHNOLOGIES, INC. | pharma_biotech | 3 |  | no | 1,216K | yes |  |  | Duet tech large | done: Too hard |
| G-2252 | GDC | GD Culture Group Ltd | business_services | 3 | 0 | no | 248K | yes |  |  | Duet tech large | done: Too hard |
| G-2253 | NIXX | Nixxy, Inc. | it_services | 3 | 126 | no | 36K |  |  | losing money; thin trading ~$36K/day | Duet | done: Too hard (loss-making, price collapse) |
| G-2254 | VEEE | Twin Vee PowerCats, Co. | aerospace_defense | 3 | 13 | no | 92K |  |  | losing money | Duet tech large | done: Too hard |
| G-2255 | DLXY | Delixy Holdings Ltd | business_services | 3 | 616 | no | 9K |  |  | losing money; thin trading ~$9K/day | Duet tech large | done: Too hard |
| G-2256 | KPRX | KIORA PHARMACEUTICALS INC | pharma_biotech | 3 | 1 | no | 54K | yes |  |  | Duet tech large | done: Too hard |
| G-2257 | LTRN | Lantern Pharma Inc. | pharma_biotech | 3 |  | no | 139K | yes |  |  | Duet tech large | done: Too hard |
| G-2258 | WBUY | WEBUY GLOBAL LTD | retail | 3 | 20 | no | 525K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2259 | VS | Versus Systems Inc. | it_services | 3 | 2 | no | 5K |  |  | losing money; thin trading ~$5K/day | Duet | done: Too hard (loss-making, under $1) |
| G-2260 | CGTL | Creative Global Technology Holdings Ltd | business_services | 3 | 18 | no | 2,686K |  |  | losing money | Duet tech large | done: Too hard |
| G-2261 | WXM | WF International Ltd. | building_construction | 3 | 7 | no | 76K |  |  | losing money | Duet tech large | done: Too hard |
| G-2262 | AGRZ | Agroz Inc. | materials | 3 | 47 | yes | 156K |  | pass | insiders 56%; data gaps: no balance sheet data | Duet | done (consumer large lane, 2026-12-23) |
| G-2263 | JAGX | Jaguar Health, Inc. | pharma_biotech | 3 | 169 | no | 12,961K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2264 | ALP | Alpha Compute Corp | banks | 3 | 0 | no | 30K | yes |  | thin trading ~$30K/day | Duet tech large | done: Too hard |
| G-2265 | TRAW | Traws Pharma, Inc. | pharma_biotech | 3 | 2 | no | 112K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2266 | PASW | Ping An Biomedical Co., Ltd. | apparel_luxury | 3 | 1 | yes | 1,744K |  | pass | buybacks -3%/yr; data gaps: income in CNY; no balance sheet; no insider data | Duet | done (consumer large lane, 2026-12-23) |
| G-2267 | YDKG | Yueda Digital Holding | banks | 3 | 37 | no | 301K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-2268 | IVF | INVO Fertility, Inc. | medical_devices | 3 | 32 | no | 53K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2269 | NWGL | CL Workshop Group Ltd | building_construction | 3 | 80 | no | 8,161K |  |  | losing money | Duet tech large | done: Too hard |
| G-2270 | XAIR | Beyond Air, Inc. | medical_devices | 3 | 8 | no | 70K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2271 | RDGT | Ridgetech Inc. | retail | 3 | 541 | no | 11K |  |  | losing money; thin trading ~$11K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2272 | ILAG | Intelligent Living Application Group Inc | building_construction | 3 | 5 | no | 57K |  |  | losing money | Duet tech large | done: Too hard |
| G-2273 | HYFM | HYDROFARM HOLDINGS GROUP, INC. | business_services | 3 | 254 | no | 30K |  |  | losing money; thin trading ~$30K/day | Duet tech large | done: Too hard |
| G-2274 | OLB | OLB GROUP, INC. | business_services | 3 | 6 | no | 3,196K |  |  | losing money | Duet tech large | done: Too hard |
| G-2275 | NUR | Nuran Wireless Inc. | tech_hardware | 3 | 3 | no | 1,268K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2276 | ICON | Icon Energy Corp | transportation | 3 | 17 | no | 51K |  |  | losing money | Duet tech large | done: Too hard |
| G-2277 | RDHL | RedHill Biopharma Ltd. | pharma_biotech | 3 | 3 | no | 2,424K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2278 | GYGY | Game Your Game Inc. | software | 3 | 0 | no | 217K | yes |  |  | Duet tech large | done: Too hard |
| G-2279 | JWEL | Jowell Global Ltd. | retail | 3 | 152 | no | 10K |  |  | losing money; thin trading ~$10K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2280 | BIAF | bioAffinity Technologies, Inc. | life_science_tools | 3 | 9 | no | 7,031K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2281 | TNON | Tenon Medical, Inc. | medical_devices | 3 | 6 | no | 73K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2282 | YCBD | cbdMD, Inc. | food_household | 3 | 21 | no | 727K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2283 | APRE | Aprea Therapeutics, Inc. | pharma_biotech | 3 | 0 | no | 89K | yes |  |  | Duet tech large | done: Too hard |
| G-2284 | ADVB | Advanced Biomed Inc. | healthcare_services | 3 | 0 | yes | 60K | yes | fail | insiders 61% | Duet | done (HC small lane, Too hard) |
| G-2285 | RENX | RenX Enterprises Corp. | business_services | 3 | 17 | no | 72K |  |  | losing money | Duet tech large | done: Too hard |
| G-2286 | XBIO | Xenetic Biosciences, Inc. | pharma_biotech | 3 | 3 | no | 36K |  |  | losing money; thin trading ~$36K/day | Duet | done (HC small lane, Too hard) |
| G-2287 | DFLI | Dragonfly Energy Holdings Corp. | tech_hardware | 3 | 50 | no | 61K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-2288 | ARAI | Arrive AI Inc. | business_services | 3 | 0 | no | 138K | yes |  |  | Duet tech large | done: Too hard |
| G-2289 | NRSN | NeuroSense Therapeutics Ltd. | pharma_biotech | 3 |  | no | 7,730K | yes |  |  | Duet tech large | done: Too hard |
| G-2290 | CWD | CaliberCos Inc. | real_estate | 3 | 17 | no | 1,055K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-2291 | LBGJ | Li Bang International Corp Inc. | industrial_machinery | 3 | 356 | no | 682K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-2292 | CHR | Cheer Holding, Inc. | it_services | 3 | 138 | yes | 20K |  | fail | dilution 98%/yr; insiders 15%; thin trading ~$20K/day | Duet | done: Too hard (fails the micro-cap screen: dilution 98%/yr; thin trading ~$20K/day) |
| G-2293 | ENVB | Enveric Biosciences, Inc. | pharma_biotech | 3 |  | no | 60K | yes |  |  | Duet tech large | done: Too hard |
| G-2294 | FLYE | Fly-E Group, Inc. | autos | 3 | 15 | no | 19K |  |  | losing money; thin trading ~$19K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2295 | NCPL | Netcapital Inc. | banks | 3 | 1 | no | 1,724K | yes |  |  | Duet tech large | done: Too hard |
| G-2296 | PMCB | PharmaCyte Biotech, Inc. | pharma_biotech | 3 | 0 | no | 235K | yes |  |  | Duet tech large | done: Too hard |
| G-2297 | PPBT | PURPLE BIOTECH LTD. | pharma_biotech | 3 | 2 | no | 1,538K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2298 | GAUZ | Gauzy Ltd. | tech_hardware | 3 | 155 | no | 38K |  |  | losing money; thin trading ~$38K/day | Duet | done: Too hard (loss-making, price collapse) |
| G-2299 | BLRX | BioLineRx Ltd. | pharma_biotech | 3 | 1 | no | 24K |  |  | losing money; thin trading ~$24K/day | Duet | done (HC small lane, Too hard) |
| G-2300 | DSS | DSS, INC. | materials | 3 | 16 | no | 14K |  |  | losing money; thin trading ~$14K/day | Duet | done (consumer large lane, 2026-12-23) |
| G-2301 | TOVX | Theriva Biologics, Inc. | pharma_biotech | 3 | 0 | no | 54K | yes |  |  | Duet tech large | done: Too hard |
| G-2302 | IVDA | Iveda Solutions, Inc. | software | 3 | 5 | no | 49K |  |  | losing money; thin trading ~$49K/day | Duet | done: Too hard (loss-making, under $1) |
| G-2303 | EHGO | Eshallgo International Inc | business_services | 2 | 28 | no | 6,642K |  |  | losing money | Duet tech large | done: Too hard |
| G-2304 | XGPU | Reliance Global Group, Inc. | insurance | 2 | 11 | no | 76K |  |  | losing money | Duet | done: Too hard, reverse splits (Duet HC large lane) |
| G-2305 | MDCX | Medicus Pharma Ltd. | pharma_biotech | 2 |  | no | 48K | yes |  | thin trading ~$48K/day | Duet tech large | done: Too hard |
| G-2306 | SMX | SMX (Security Matters) Public Ltd Co | industrial_machinery | 2 |  | no | 5,658K | yes |  |  | Duet tech large | done: Too hard |
| G-2307 | GELS | Gelteq Ltd | pharma_biotech | 2 | 0 | no | 161K | yes |  |  | Duet tech large | done: Too hard |
| G-2308 | ICU | SeaStar Medical Holding Corp | medical_devices | 2 | 3 | no | 2,236K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2309 | QNME | Quanome Technologies, Inc. | transportation | 2 | 30 | no | 1,245K |  |  | losing money | Duet tech large | done: Too hard |
| G-2310 | SSM | Sono Group N.V. | banks | 2 | 0 | no | 49K | yes |  | thin trading ~$49K/day | Duet tech large | done: Too hard |
| G-2311 | BTTC | Black Titan Corp | it_services | 2 | 3 | no | 87K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-2312 | RAYA | Erayak Power Solution Group Inc. | electrical_equipment | 2 | 53 | no | 6,117K |  |  | losing money | Duet tech large | done: Too hard |
| G-2313 | GFAI | Guardforce AI Co., Ltd. | business_services | 2 | 36 | no | 45K |  |  | losing money; thin trading ~$45K/day | Duet tech large | done: Too hard |
| G-2314 | SCNX | Scienture Holdings, Inc. | pharma_biotech | 2 | 2 | no | 871K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2315 | SONM | DNA X, Inc. | tech_hardware | 2 | 13 | no | 22K |  |  | losing money; thin trading ~$22K/day | Duet | done: Too hard (loss-making) |
| G-2316 | REVB | REVELATION BIOSCIENCES, INC. | pharma_biotech | 2 |  | no | 33K | yes |  | thin trading ~$33K/day | Duet tech large | done: Too hard |
| G-2317 | AKAN | AKANDA CORP. | telecom_cable | 2 | 2 | no | 27,531K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2318 | POAS | PHAOS TECHNOLOGY HOLDINGS (CAYMAN) Ltd | industrial_machinery | 2 | 0 | no | 4,947K | yes |  |  | Duet tech large | done: Too hard |
| G-2319 | POLA | Polar Power, Inc. | tech_hardware | 2 | 8 | no | 8,182K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2320 | UPLD | Upland Software, Inc. | software | 2 | 192 | no | 146K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2321 | MTEK | Maris Tech Ltd. | tech_hardware | 2 | 4 | no | 170K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-2322 | DXF | Eason Technology Ltd | banks | 2 | 7 | no | 67K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-2323 | XELB | XCel Brands, Inc. | real_estate | 2 | 5 | no | 22K |  |  | losing money; thin trading ~$22K/day | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-2324 | AMST | Amesite Inc. | software | 2 | 0 | no | 30K | yes |  | thin trading ~$30K/day | Duet tech large | done: Too hard |
| G-2325 | PAVS | Paranovus Entertainment Technology Ltd. | it_services | 2 | 1,014 | no | 84K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-2326 | CTNT | CHEETAH NET SUPPLY CHAIN SERVICE INC. | business_services | 2 | 5 | no | 39K |  |  | losing money; thin trading ~$39K/day | Duet tech large | done: Too hard |
| G-2327 | SEGG | Sports Entertainment Gaming Global Corp | software | 2 | 8 | no | 1,501K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2328 | CHSN | Chanson International Holding | food_household | 2 | 542 | yes | 1,875K |  | pass (dilution not checked) | insiders 0%; data gaps: no balance sheet (empty twice) | Duet | done: Too hard (Duet HC large lane) |
| G-2329 | FCDH | Forcendra Holding Ltd | media_entertainment | 2 | 5 | no | 164K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-2330 | EOCN | EoCene Ltd. | pharma_biotech | 2 | 0 | no | 23K | yes |  | thin trading ~$23K/day | Duet tech large | done: Too hard |
| G-2331 | CDTG | CDT Environmental Technology Investment  | business_services | 2 | 102 | no | 44K |  |  | losing money; thin trading ~$44K/day | Duet tech large | done: Too hard |
| G-2332 | MSS | Maison Solutions Inc. | retail | 2 | 79 | no | 928K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2333 | PARA | Parabolic Technologies, Inc. | software | 2 | 565 | no | 3,771K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-2334 | RMSG | Real Messenger Corp | internet_platforms | 2 | 0 | no | 3,026K | yes |  |  | Duet tech large | done: Too hard |
| G-2335 | INAB | IN8BIO, INC. | pharma_biotech | 2 |  | no | 69K | yes |  |  | Duet tech large | done: Too hard |
| G-2336 | MRM | Medirom Healthcare Technologies Inc. | business_services | 2 | 8 | no | 1,240K |  |  | losing money | Duet tech large | done: Too hard |
| G-2337 | IMNN | Imunon, Inc. | pharma_biotech | 2 | 0 | no | 183K | yes |  |  | Duet tech large | done: Too hard |
| G-2338 | ELPW | Elong Power Holding Ltd. | tech_hardware | 2 | 50 | yes | 5,253K |  | fail (dilution not checked) | cash ~0 months of losses; insiders 0%; data gaps: balance sheet stale (2024-09-30); share counts look odd in s | Duet | done: Too hard (fails the micro-cap screen: cash ~0 months of losses; data gaps: balance sheet stale (2024-09-30); share counts look odd in s) |
| G-2339 | DAIC | CID Holdco, Inc. | it_services | 2 | 11 | no | 694K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2340 | GRI | GRI Bio, Inc. | pharma_biotech | 2 | 0 | no | 24K | yes |  | thin trading ~$24K/day | Duet tech large | done: Too hard |
| G-2341 | FRSX | Foresight Autonomous Holdings Ltd. | software | 2 | 0 | no | 1,641K | yes |  |  | Duet tech large | done: Too hard |
| G-2342 | SBFM | Sunshine Biopharma Inc. | pharma_biotech | 2 | 105 | no | 82K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2343 | AIDX | 20/20 Biolabs, Inc. | life_science_tools | 2 | 2 | no | 167K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2344 | SDOT | Sadot Group Inc. | restaurants_leisure | 2 | 5 | no | 2,175K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2345 | GNPX | Genprex, Inc. | pharma_biotech | 2 | 0 | no | 79K | yes |  |  | Duet tech large | done: Too hard |
| G-2346 | KITT | Nauticus Robotics, Inc. | industrial_machinery | 2 | 4 | no | 162K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-2347 | NCNA | NuCana plc | pharma_biotech | 2 |  | no | 56K | yes |  |  | Duet tech large | done: Too hard |
| G-2348 | SVRE | SaverOne 2014 Ltd. | it_services | 2 | 3 | no | 3,516K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2349 | CYAB | CYABRA, INC. | software | 2 | 9 | no | 463K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-2350 | YHC | LQR House Inc. | beverages | 2 | 1 | no | 16K |  |  | losing money; thin trading ~$16K/day | Duet | done (HC small lane, Too hard) |
| G-2351 | FBGL | FBS Global Ltd | homebuilders | 2 | 19 | no | 28K |  |  | losing money; thin trading ~$28K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2352 | CIIT | Tianci International, Inc. | tech_hardware | 2 | 12 | no | 216K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-2353 | TOPP | Toppoint Holdings Inc. | transportation | 2 | 18 | no | 10,912K |  |  | losing money | Duet tech large | done: Too hard |
| G-2354 | MKZR | MacKenzie Realty Capital, Inc. | real_estate | 2 | 21 | no | 20K |  |  | losing money; thin trading ~$20K/day | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-2355 | TWG | Top Wealth Group Holding Ltd | food_household | 2 | 4 | yes | 11,956K |  | fail | dilution 37%/yr; insiders 1%; data gaps: no balance sheet (empty twice) | Duet | done (HC small lane, Too hard) |
| G-2356 | INLF | INLIF Ltd | industrial_machinery | 2 | 244 | yes | 1,310K |  | pass (dilution not checked) | insiders 0%; data gaps: no balance sheet (empty twice); share counts look wrong in s | Duet | done (consumer large lane, 2026-12-23) |
| G-2357 | CHAI | Core AI Holdings, Inc. | telecom_cable | 2 | 48 | no | 142K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-2358 | JYD | Jayud Global Logistics Ltd | transportation | 2 | 160 | no | 820K |  |  | losing money | Duet tech large | done: Too hard |
| G-2359 | XRTX | XORTX Therapeutics Inc. | pharma_biotech | 2 |  | no | 81K | yes |  |  | Duet tech large | done: Too hard |
| G-2360 | LABT | Lakewood-Amedex Biotherapeutics Inc. | pharma_biotech | 2 |  | no | 368K | yes |  |  | Duet tech large | done: Too hard |
| G-2361 | TAOP | Taoping Inc. | software | 2 | 25 | no | 353K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2362 | EDVA | Endovia Health Sciences, Inc. | beverages | 2 | 0 | no | 247K | yes |  |  | Duet tech large | done: Too hard |
| G-2363 | DXST | Decent Holding Inc. | business_services | 2 | 36 | no | 57K |  |  | losing money | Duet tech large | done: Too hard |
| G-2364 | MASK | 3 E Network Technology Group Ltd | it_services | 2 | 12 | no | 17K |  |  | losing money; thin trading ~$17K/day | Duet | done: Too hard (loss-making, price collapse) |
| G-2365 | ERNA | Ernexa Therapeutics Inc. | pharma_biotech | 2 | 0 | no | 43K | yes |  | thin trading ~$43K/day | Duet tech large | done: Too hard |
| G-2366 | AIRE | reAlpha Tech Corp. | real_estate | 2 | 6 | no | 169K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-2367 | CHGA | Change Agents Corporation. | it_services | 2 | 1 | no | 3,310K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2368 | GP | GREENPOWER MOTOR Co INC. | autos | 2 | 18 | yes | 352K |  | fail | dilution 14%/yr; cash ~1 months of losses; insiders 33% | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2369 | MBIO | MUSTANG BIO, INC. | pharma_biotech | 2 | 0 | no | 852K | yes |  |  | Duet tech large | done: Too hard |
| G-2370 | DETX | LIBERTY DEFENSE HOLDINGS, LTD. | aerospace_defense | 2 | 2 | no | 80K |  |  | losing money | Duet tech large | done: Too hard |
| G-2371 | GOVX | GeoVax Labs, Inc. | pharma_biotech | 2 | 1 | no | 10,068K | yes |  |  | Duet tech large | done: Too hard |
| G-2372 | CISS | C3is Inc. | transportation | 2 | 244 | yes | 96K |  | pass (dilution not checked) | insiders 2%; data gaps: share counts look odd in source | Duet tech large | done: Too hard |
| G-2373 | GVH | Globavend Holdings Ltd | transportation | 2 | 15 | no | 2,069K |  |  | losing money | Duet tech large | done: Too hard |
| G-2374 | ARTL | ARTELO BIOSCIENCES, INC. | pharma_biotech | 2 |  | no | 101K | yes |  |  | Duet tech large | done: Too hard |
| G-2375 | BJDX | Bluejay Diagnostics, Inc. | medical_devices | 2 | 0 | no | 91K | yes |  |  | Duet tech large | done: Too hard |
| G-2376 | HXHX | Haoxin Holdings Ltd | transportation | 1 | 5 | yes | 153K |  | pass | insiders 4%; data gaps: no balance sheet | Duet tech large | done: Too hard |
| G-2377 | MTEN | Mingteng International Corp Inc. | industrial_machinery | 1 | 1,177 | no | 345K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-2378 | ATPC | Agape ATP Corp | healthcare_services | 1 | 1 | no | 3,063K | yes |  |  | Duet tech large | done: Too hard |
| G-2379 | CMND | Clearmind Medicine Inc. | pharma_biotech | 1 |  | no | 54K | yes |  |  | Duet tech large | done: Too hard |
| G-2380 | AQMS | Aqua Metals, Inc. | materials | 1 | 0 | no | 146K | yes |  |  | Duet tech large | done: Too hard |
| G-2381 | ZNB | Zeta Network Group | banks | 1 | 455 | no | 2,340K |  |  | losing money | Duet | done: Too hard, reverse splits (Duet HC large lane) |
| G-2382 | SUGP | SU Group Holdings Ltd | business_services | 1 | 92 | no | 152K |  |  | losing money | Duet tech large | done: Too hard |
| G-2383 | RCT | RedCloud Holdings plc | retail | 1 | 49 | no | 292K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2384 | PW | Power REIT | real_estate | 1 | 3 | no | 54K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-2385 | BRTX | BioRestorative Therapies, Inc. | healthcare_services | 1 | 0 | no | 15K | yes |  | thin trading ~$15K/day | Duet tech large | done: Too hard |
| G-2386 | AMSS | AMASS BRANDS | beverages | 1 |  | no | 165K | yes |  |  | Duet tech large | done: Too hard |
| G-2387 | KUST | KUSTOM ENTERTAINMENT, INC. | restaurants_leisure | 1 | 12 | no | 15K |  |  | losing money; thin trading ~$15K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2388 | WORX | SCWorx Corp. | it_services | 1 | 7 | no | 144K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2389 | LOBO | LOBO TECHNOLOGIES LTD. | aerospace_defense | 1 | 5 | no | 176K |  |  | losing money | Duet tech large | done: Too hard |
| G-2390 | FOFO | Hang Feng Technology Innovation Co., Ltd | business_services | 1 | 0 | no | 926K | yes |  |  | Duet tech large | done: Too hard |
| G-2391 | MKDW | MKDWELL Tech Inc. | electrical_equipment | 1 | 13 | no | 156K |  |  | losing money | Duet tech large | done: Too hard |
| G-2392 | NXTS | Nexentis Technologies Inc. | pharma_biotech | 1 | 0 | no | 19K | yes |  | thin trading ~$19K/day | Duet tech large | done: Too hard |
| G-2393 | PFSA | Profusa, Inc. | medical_devices | 1 | 0 | no | 84K | yes |  |  | Duet tech large | done: Too hard |
| G-2394 | ISPC | iSpecimen Inc. | life_science_tools | 1 | 1 | no | 1,279K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2395 | BDRX | Biodexa Pharmaceuticals Plc | pharma_biotech | 1 | 263 | no | 6,952K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2396 | DBGI | Digital Brands Group, Inc. | retail | 1 | 20 | no | 331K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2397 | VWAV | VisionWave Holdings, Inc. | software | 1 | 52 | no | 1,047K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-2398 | AMIX | Autonomix Medical, Inc. | medical_devices | 1 | 0 | no | 1,195K | yes |  |  | Duet tech large | done: Too hard |
| G-2399 | LCFY | Locafy Ltd | internet_platforms | 1 | 3 | no | 9K |  |  | losing money; thin trading ~$9K/day | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2400 | RBNE | Robin Energy Ltd. | transportation | 1 | 891 | no | 1,305K |  |  | losing money | Duet tech large | done: Too hard |
| G-2401 | NTCL | NetClass Technology Inc | software | 1 | 27 | no | 70K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-2402 | ITP | IT TECH PACKAGING, INC. | materials | 1 | 98 | no | 93K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-2403 | ELAB | PMGC Holdings Inc. | pharma_biotech | 1 | 6 | no | 59K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2404 | ZCMD | Zhongchao Inc. | business_services | 1 | 497 | no | 1,891K |  |  | losing money | Duet tech large | done: Too hard |
| G-2405 | ADGM | Adagio Medical Holdings, Inc. | medical_devices | 1 | 0 | no | 70K | yes |  |  | Duet tech large | done: Too hard |
| G-2406 | LGCL | Lucas GC Ltd | internet_platforms | 1 | 138 | yes | 102K |  | pass | insiders 0%; data gaps: no balance sheet data | Duet | done: Too hard (price collapse, repeated splits likely, data gaps) |
| G-2407 | GSUN | Golden Sun Technology Group Ltd. | business_services | 1 | 22 | no | 247K |  |  | losing money | Duet tech large | done: Too hard |
| G-2408 | VBIO | Valion Bio, Inc. | pharma_biotech | 1 | 2 | no | 5,445K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2409 | ZYN | PTL Ltd | business_services | 1 | 1,271 | no | 4,201K |  |  | losing money | Duet tech large | done: Too hard |
| G-2410 | ZBAO | Zhibao Technology Inc. | insurance | 1 | 46 | no | 2,960K |  |  | losing money | Duet | done: Too hard, reverse splits (Duet HC large lane) |
| G-2411 | GIPR | GENERATION INCOME PROPERTIES, INC. | real_estate | 1 | 9 | no | 300K |  |  | losing money | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-2412 | TNMG | TNL Mediagene | media_entertainment | 1 | 107 | no | 17K |  |  | losing money; thin trading ~$17K/day | Duet | done: Too hard (loss-making, price collapse) |
| G-2413 | OLOX | OLENOX INDUSTRIES INC. | business_services | 1 | 12 | no | 16,117K |  |  | losing money | Duet tech large | done: Too hard |
| G-2414 | SLXN | Silexion Therapeutics Corp | pharma_biotech | 1 |  | no | 198K | yes |  |  | Duet tech large | done: Too hard |
| G-2415 | FFTT | Masonglory Ltd | building_construction | 1 | 46 | no | 2,430K |  |  | losing money | Duet tech large | done: Too hard |
| G-2416 | DCOY | Decoy Therapeutics Inc. | pharma_biotech | 1 | 6 | no | 32K |  |  | losing money; thin trading ~$32K/day | Duet | done (HC small lane, Too hard) |
| G-2417 | IMTE | Integrated Media Technology Ltd | tech_hardware | 1 | 0 | no | 68K | yes |  |  | Duet tech large | done: Too hard |
| G-2418 | VCIG | VCI Global Ltd | business_services | 1 | 40 | no | 100K |  |  | losing money | Duet tech large | done: Too hard |
| G-2419 | GNLN | Greenlane Holdings, Inc. | business_services | 1 | 4 | no | 14,353K |  |  | losing money | Duet tech large | done: Too hard |
| G-2420 | NXGL | NEXGEL, INC. | medical_devices | 1 | 14 | no | 72K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2421 | CETX | CEMTREX INC | building_construction | 1 | 221 | no | 109K |  |  | losing money | Duet tech large | done: Too hard |
| G-2422 | SGLY | Singularity Future Technology Ltd. | transportation | 1 | 2 | yes | 113K |  | fail | dilution 44%/yr; insiders 8% | Duet tech large | done: Too hard |
| G-2423 | LNKS | Linkers Industries Ltd | tech_hardware | 1 | 6 | no | 187K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2424 | FMFC | Kandal M Venture Ltd | apparel_luxury | 1 | 6 | yes | 292K |  | pass | buybacks -4%/yr; data gaps: no balance sheet; no insider data | Duet | done (consumer large lane, 2026-12-23) |
| G-2425 | MNDR | Mobile-health Network Solutions | software | 1 | 8 | no | 4,101K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2426 | IPST | IP STRATEGY HOLDINGS, INC. | beverages | 1 | 14 | yes | 16K |  | fail | dilution 770%/yr; cash ~0 months of losses; insiders 11%; thin trading ~$16K/day | Duet | done (HC small lane, Too hard) |
| G-2427 | HAO | Haoxi Health Technology Ltd | media_entertainment | 1 | 315 | no | 130K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-2428 | ONFO | Onfolio Holdings, Inc | it_services | 1 | 7 | no | 1,049K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2429 | KALA | KALA BIO, Inc. | pharma_biotech | 1 | 0 | no | 124K | yes |  |  | Duet tech large | done: Too hard |
| G-2430 | NXAT | Nexus Advanced Technologies Inc. | media_entertainment | 1 |  | no | 10,042K | yes |  |  | Duet tech large | done: Too hard |
| G-2431 | JTAI | Jet.AI Inc. | transportation | 1 | 9 | yes | 1,015K |  | pass (dilution not checked) | insiders 1%; data gaps: share counts look odd in source | Duet tech large | done: Too hard |
| G-2432 | UK | Ucommune International Ltd | business_services | 1 | 31 | no | 1,459K |  |  | losing money | Duet tech large | done: Too hard |
| G-2433 | SMTK | SmartKem, Inc. | semiconductors | 1 | 2 | no | 114K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2434 | GDHG | GOLDEN HEAVEN GROUP HOLDINGS LTD. | restaurants_leisure | 1 | 12 | no | 2,960K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2435 | BBLG | Bone Biologics Corp | medical_devices | 1 |  | no | 121K | yes |  |  | Duet tech large | done: Too hard |
| G-2436 | SQFT | Presidio Property Trust, Inc. | real_estate | 1 | 25 | no | 7K |  |  | losing money; thin trading ~$7K/day | Duet | done: Too hard, losing money (Duet HC large lane) |
| G-2437 | VJET | Flyte Aviation, Inc. | medical_devices | 1 | 6 | no | 145K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2438 | MTNB | Matinas BioPharma Holdings, Inc. | pharma_biotech | 1 | 0 | no | 17K | yes |  | thin trading ~$17K/day | Duet tech large | done: Too hard |
| G-2439 | KAPA | Kairos Pharma, LTD. | pharma_biotech | 1 |  | no | 1,233K | yes |  |  | Duet tech large | done: Too hard |
| G-2440 | OPTT | Ocean Power Technologies, Inc. | utilities | 1 | 11 | no | 2,425K |  |  | losing money | Duet tech large | done: Too hard |
| G-2441 | STKH | Steakholder Foods Ltd. | food_household | 1 | 0 | no | 25K | yes |  | thin trading ~$25K/day | Duet tech large | done: Too hard |
| G-2442 | PWCM | POWERCOMPUTE, INC. | banks | 1 | 8 | no | 280K |  |  | losing money | Duet | done: Too hard, reverse splits (Duet HC large lane) |
| G-2443 | FFAI | FARADAY FUTURE INTELLIGENT ELECTRIC INC. | autos | 1 | 4 | no | 6,753K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2444 | AIXI | Xiao-I Corp | software | 1 | 4 | no | 5,230K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-2445 | SXTC | China SXT Pharmaceuticals, Inc. | pharma_biotech | 1 | 172,384 | no | 5,790K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2446 | COOT | Australian Oilseeds Holdings Ltd | food_household | 1 | 1 | no | 287K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2447 | ONCO | Onconetix, Inc. | pharma_biotech | 1 | 1 | yes | 596K | yes | fail (dilution not checked) | cash ~2 months of losses; insiders 0% | Duet | done (HC small lane, Too hard) |
| G-2448 | LICN | Lichen International Ltd | business_services | 1 | 54 | no | 9,520K |  |  | losing money | Duet tech large | done: Too hard |
| G-2449 | DKI | DarkIris Inc. | software | 1 | 17 | no | 1,788K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2450 | IPW | iPower Inc. | retail | 1 | 114 | no | 110K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2451 | SCNI | Scinai Immunotherapeutics Ltd. | pharma_biotech | 1 | 21 | no | 28K |  |  | losing money; thin trading ~$28K/day | Duet | done (HC small lane, Too hard) |
| G-2452 | JDZG | JIADE Ltd | business_services | 1 | 1 | no | 877K |  |  | losing money | Duet tech large | done: Too hard |
| G-2453 | FCHL | Fitness Champs Holdings Ltd | restaurants_leisure | 1 | 9,615 | no | 2,089K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2454 | MYSZ | My Size, Inc. | software | 1 | 16 | no | 171K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse) |
| G-2455 | RKDA | Arcadia Biosciences, Inc. | beverages | 1 | 6 | no | 50K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2456 | NXL | Nexalin Technology, Inc. | medical_devices | 1 | 0 | no | 4,310K | yes |  |  | Duet tech large | done: Too hard |
| G-2457 | VRAX | Virax Biolabs Group Ltd | pharma_biotech | 1 | 0 | no | 188K | yes |  |  | Duet tech large | done: Too hard |
| G-2458 | CAPS | Capstone Holding Corp. | business_services | 1 | 68 | no | 27K |  |  | losing money; thin trading ~$27K/day | Duet tech large | done: Too hard |
| G-2459 | APVO | Aptevo Therapeutics Inc. | pharma_biotech | 1 | 0 | no | 138K | yes |  |  | Duet tech large | done: Too hard |
| G-2460 | BRNX | BRENX LTD. | industrial_machinery | 1 | 32 | no | 1,431K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-2461 | TRNR | Interactive Strength, Inc. | electrical_equipment | 1 | 187 | no | 1,249K |  |  | losing money | Duet tech large | done: Too hard |
| G-2462 | SGRX | SANGRIX INC. | banks | 1 | 0 | no | 136K | yes |  |  | Duet tech large | done: Too hard |
| G-2463 | DCX | Digital Currency X Technology Inc. | autos | 1 | 0 | yes | 5,312K | yes | fail (dilution not checked) | insiders 0%; data gaps: balance sheet stale (2023); share counts look odd | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2464 | BGL | Blue Gold Ltd | materials | 1 |  | no | 2,060K | yes |  |  | Duet tech large | done: Too hard |
| G-2465 | YMAT | J-Star Holding Co., Ltd. | industrial_machinery | 1 | 1 | no | 2,427K | yes |  |  | Duet tech large | done: Too hard |
| G-2466 | NEXR | Nexera Technologies Ltd | retail | 1 | 169 | yes | 21K |  | fail (dilution not checked) | cash ~5 months of losses; insiders 0%; data gaps: share counts look odd in source; thin trading ~$21K/day | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2467 | PMAX | Powell Max Ltd | business_services | 1 | 76 | no | 460K |  |  | losing money | Duet tech large | done: Too hard |
| G-2468 | ENLV | Enlivex Ltd. | banks | 1 |  | yes | 62K |  | fail | dilution 38%/yr; insiders 3% | Duet | done: Too hard, reverse splits (Duet HC large lane) |
| G-2469 | EDBL | Edible Garden AG Inc | materials | 1 | 16 | no | 189K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-2470 | OGEN | ORAGENICS INC | pharma_biotech | 1 | 0 | no | 65K | yes |  |  | Duet tech large | done: Too hard |
| G-2471 | WHLR | Wheeler Real Estate Investment Trust, In | real_estate | 1 | 19,124 | no | 2,690K |  |  | losing money | Duet | done: Too hard, reverse splits (Duet HC large lane) |
| G-2472 | AXG | Solowin Holdings, Ltd. | asset_managers_brokers | 1 | 1 | no | 395K | yes |  |  | Duet tech large | done: Too hard |
| G-2473 | CRIS | CURIS INC | pharma_biotech | 1 | 3 | no | 388K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2474 | SRTM | Stratum Holdings Corp. | real_estate | 0 | 8,172 | no | 2,963K |  |  | losing money | Duet | done: Too hard, reverse splits (Duet HC large lane) |
| G-2475 | FRGT | Freight Technologies, Inc. | transportation | 0 | 230 | no | 171K |  |  | losing money | Duet tech large | done: Too hard |
| G-2476 | RUBI | Rubico Inc. | transportation | 0 | 13,034 | no | 733K |  |  | losing money | Duet tech large | done: Too hard |
| G-2477 | VIVK | Vivakor, Inc. | business_services | 0 | 6,510 | no | 824K |  |  | losing money | Duet tech large | done: Too hard |
| G-2478 | KIDZ | KIDZ AI Inc. | business_services | 0 | 2 | no | 759K |  |  | losing money | Duet tech large | done: Too hard |
| G-2479 | CDT | CDT Equity Inc. | pharma_biotech | 0 |  | no | 1,042K | yes |  |  | Duet tech large | done: Too hard |
| G-2480 | RIME | Algorhythm Holdings, Inc. | it_services | 0 | 11 | no | 604K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2481 | SXTP | 60 DEGREES PHARMACEUTICALS, INC. | pharma_biotech | 0 | 4 | no | 1,406K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2482 | SPRC | SciSparc Ltd. | pharma_biotech | 0 | 26 | no | 1,291K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2483 | TRUG | TruGolf Holdings, Inc. | industrial_machinery | 0 | 323 | no | 6,740K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-2484 | GMEX | GMEX Robotics Corp | industrial_machinery | 0 | 197 | no | 1,547K |  |  | losing money | Duet | done (consumer large lane, 2026-12-23) |
| G-2485 | AUUD | AUDDIA INC. | it_services | 0 | 0 | no | 3,236K | yes |  |  | Duet tech large | done: Too hard |
| G-2486 | CODX | Co-Diagnostics, Inc. | medical_devices | 0 | 2 | no | 3,497K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2487 | RETO | ReTo Eco-Solutions, Inc. | materials | 0 | 0 | no | 10,234K | yes |  |  | Duet tech large | done: Too hard |
| G-2488 | IMCC | IM Cannabis Corp. | pharma_biotech | 0 | 26 | no | 5,221K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2489 | HCAI | Huachen AI Parking Management Technology | industrial_machinery | 0 | 679 | yes | 3,507K |  | pass | insiders 1%; data gaps: no balance sheet (empty twice) | Duet | done (consumer large lane, 2026-12-23) |
| G-2490 | FBLG | FibroBiologics, Inc. | pharma_biotech | 0 |  | no | 808K | yes |  |  | Duet tech large | done: Too hard |
| G-2491 | NIVF | NewGen Global Ltd | healthcare_services | 0 | 5 | yes | 1,949K |  | pass (dilution not checked) | insiders 0%; data gaps: share counts look wrong in source | Duet | done: Too hard (Duet HC large lane) |
| G-2492 | BOXL | Boxlight Corp | business_services | 0 | 105 | no | 1,648K |  |  | losing money | Duet tech large | done: Too hard |
| G-2493 | ABTS | Abits Group Inc | banks | 0 | 9 | no | 1,596K |  |  | losing money | Duet | done: Too hard, reverse splits (Duet HC large lane) |
| G-2494 | HUBC | Hub Cyber Security Ltd. | tech_hardware | 0 | 17,061 | no | 1,651K |  |  | losing money | Duet | done: Too hard (loss-making, price collapse, under $1) |
| G-2495 | LGHL | Lion Group Holding Ltd | asset_managers_brokers | 0 | 23 | no | 2,449K |  |  | losing money | Duet | done: Too hard, reverse splits (Duet HC large lane) |
| G-2496 | FLD | Fold Holdings, Inc. | banks | 0 | 0 | no | 59K | yes |  |  | Duet tech large | done: Too hard |
| G-2497 | XXII | 22nd Century Group, Inc. | food_household | 0 | 25 | no | 610K |  |  | losing money | Duet | done (HC small lane, Too hard) |
| G-2498 | MKTX | MARKETAXESS HOLDINGS INC | asset_managers_brokers |  | 846 |  |  |  |  |  | Duet | claimed (HC large lane) |
| G-2499 | LRE | LEAD REAL ESTATE CO., LTD | homebuilders |  |  |  |  | yes |  |  | Duet | done (consumer large lane, 2026-12-23; Too hard row) |
| G-2500 | RPID | RAPID MICRO BIOSYSTEMS, INC. | industrial_machinery |  | 34 |  |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-2501 | LAWR | Robot Consulting Co., Ltd. | internet_platforms |  |  |  |  | yes |  |  | Duet tech large | done: Too hard |
| G-2502 | TGHL | GrowHub Ltd | it_services |  | 0 |  |  | yes |  |  | Duet tech large | done: Too hard |
| G-2503 | CSTE | Caesarstone Ltd. | materials |  | 397 |  |  |  |  |  | Duet | done (consumer large lane, 2026-12-23) |
| G-2504 | INV | Innventure, Inc. | business_services |  | 2 |  |  |  |  |  | Duet | skipped (HC small lane: not on Webull) |
| G-2505 | AYTU | AYTU BIOPHARMA, INC | pharma_biotech |  | 66 |  |  |  |  |  | Duet | skipped (HC small lane: not on Webull) |
| G-2506 | BOLD | Boundless Bio, Inc. | pharma_biotech |  |  |  |  | yes |  |  | Duet tech large | done: Too hard |
| G-2507 | DRMA | Dermata Therapeutics, Inc. | pharma_biotech |  |  |  |  | yes |  |  | Duet tech large | done: Too hard |
| G-2508 | TRIB | TRINITY BIOTECH PLC | pharma_biotech |  |  |  |  | yes |  |  | Duet tech large | done: Too hard |
| G-2509 | AHT | ASHFORD HOSPITALITY TRUST INC | real_estate |  | 1,104 |  |  |  |  |  | Duet | claimed (HC large lane) |
| G-2510 | CHMI | Cherry Hill Mortgage Investment Corp | real_estate |  |  |  |  | yes |  |  | Duet tech large | done: Too hard |
| G-2511 | XPON | Expion Energy, Inc. | tech_hardware |  | 10 |  |  |  |  |  | Duet tech large | done: Too hard |
| G-2512 | IRDM | Iridium Communications Inc. | telecom_cable |  | 872 |  |  |  |  |  | Duet tech large | done: Too hard |

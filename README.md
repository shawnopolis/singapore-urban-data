<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="images/cover-dark.svg">
    <img alt="A skyline of Singapore's 27 HDB towns, from west to east. Each tower has one window for every 1,000 flats in the town." src="images/cover-light.svg" width="100%">
  </picture>
</p>

<h1 align="center">Singapore Urban Data</h1>

<p align="center">
  Open data for anyone curious about land, homes and neighbourhoods in Singapore.
</p>

<p align="center">
  <b>English</b> · <a href="README.zh-CN.md">简体中文</a>
</p>

<p align="center">
<!-- badges -->
<img alt="156 datasets" src="https://img.shields.io/badge/datasets-156-2f7d4f">
<img alt="Last checked 22 Dec 2026" src="https://img.shields.io/badge/last%20checked-22%20Dec%202026-2f7d4f">
<img alt="Licence: CC BY 4.0" src="https://img.shields.io/badge/licence-CC%20BY%204.0-2f7d4f">
<!-- /badges -->
</p>

There are more than 5,600 datasets on data.gov.sg. If you're interested in land, housing or how the city works, about 150 of them will do. Here they are, sorted by topic, each with a line on what's inside, which years it covers and when it was last updated.

The skyline is real data as well: 27 HDB towns from west to east, with one window for every 1,000 flats.

## Start with a question

| You want to know | Open this |
|:--|:--|
| What can be built on this site? | [Master Plan 2025 land use](https://data.gov.sg/datasets/d_7a03324bed531cdff76a16239b0e84e1/view), then [building height limits](https://data.gov.sg/datasets/d_0720d955bce304046d173d9e2a309652/view) |
| What did developers pay for land around here? | [Sites sold by URA since 1967](https://data.gov.sg/datasets/d_0e2b42f98535686282031a42c9c7b05a/view) |
| What do flats on this street sell for? | [HDB resale prices](https://data.gov.sg/datasets/d_8b84c4ee58e3cfc0ece0d773c8ca6abc/view) |
| What's the rent like? | [HDB rentals](https://data.gov.sg/datasets/d_c9f57187485a850908655db0e8cfe651/view) or [rent by condo project](https://data.gov.sg/datasets/d_149ac00a2734bb0a03867bbe2ec0e7b0/view) |
| How many new homes are coming? | [Private homes in the pipeline](https://data.gov.sg/datasets/d_055b6549444dedb341c50805d9682a41/view) and [HDB blocks under construction](https://data.gov.sg/datasets/d_e4aaf26891bfe398666f7a96fe81a972/view) |
| Who lives in this neighbourhood? | [Residents by age and sex](https://data.gov.sg/datasets/d_c5001956eb3cba0d6805f7c28f53d4db/view) and [household income](https://data.gov.sg/datasets/d_f399acf41f283bc8d666880f31fe1d84/view) |
| Is it really five minutes to the MRT? | [MRT station exits](https://data.gov.sg/datasets/d_b39d3a0871985372d7e1637193335da5/view) |
| Which plots were rezoned? | [Master Plan 2019](https://data.gov.sg/datasets/d_90d86daa5bfaa371668b84fa5f01424f/view) laid over [Master Plan 2025](https://data.gov.sg/datasets/d_7a03324bed531cdff76a16239b0e84e1/view) |
| Is building getting more expensive? | [Building material prices](https://data.gov.sg/datasets/d_29f7b431ad79f61f19a731a6a86b0247/view) |

## Before you use the data

A few things that catch people out:

- **There are two Master Plan 2025 land use maps.** One is frozen at 1 December 2025, the day the plan was gazetted. The other keeps up with amendments. If you're asking about a site today, you want the second one.
- **“Updated” doesn't mean the data is new.** The file of eldercare services says June 2024, but the records inside are stamped 2016. Go by the years next to each entry instead.
- **HDB resale prices come in five files.** The two oldest are dated by approval and the other three by registration, so don't read too much into the join in early 2012. Remaining lease only appears from 2015.
- **The 2025 household survey still uses 2019 boundaries.** Map it with the 2019 subzones, not the 2025 ones.
- **Price indices don't all start from the same quarter.** Homes are set to 100 in 1Q2009, offices and shops in 4Q1998, factories in 4Q2012. Rebase them before you put them on one chart.
- **SingStat tables run sideways.** There's one column for each quarter or year, so turn them into rows first.
- **HDB car parks have their own coordinate system.** They're in SVY21 (EPSG:3414). The map files in this list use ordinary longitude and latitude.

## The list

The small print under each entry tells you which years it covers, when it was last updated, the file type and size, and who publishes it.

<!-- list -->

[Planning and zoning](#planning-and-zoning) · [Land sales and ownership](#land-sales-and-ownership) · [HDB flats](#hdb-flats) · [Private homes](#private-homes) · [Offices, shops and factories](#offices-shops-and-factories) · [Buildings and construction](#buildings-and-construction) · [People and households](#people-and-households) · [Getting around](#getting-around) · [Green space, water and climate](#green-space-water-and-climate) · [What's nearby](#whats-nearby) · [Taxes, rates and the economy](#taxes-rates-and-the-economy)

### Planning and zoning

All of these are map layers. URA describes the plan layers as indicative, so check the official Master Plan before you put money on a plot.

| Dataset | What's inside |
|:--|:--|
| [**Land use 2025, kept current**](https://data.gov.sg/datasets/d_7a03324bed531cdff76a16239b0e84e1/view) | Master Plan 2025: zoning and plot ratio for the whole island, updated as the plan is amended. Start here if you're looking at a site today.<br><sub>Latest · updated&nbsp;Dec&nbsp;2026 · GeoJSON&nbsp;189.8&nbsp;MB · URA</sub> |
| [**Land use 2025, as gazetted**](https://data.gov.sg/datasets/d_a8c3546b26712e35021f3a681d0353ae/view) | The same plan, frozen at 1 December 2025. Use it as the "before" when you measure change.<br><sub>2025 · updated&nbsp;Mar&nbsp;2026 · GeoJSON&nbsp;189.6&nbsp;MB · URA</sub> |
| [**Land use 2019**](https://data.gov.sg/datasets/d_90d86daa5bfaa371668b84fa5f01424f/view) | Master Plan 2019. Lay it over 2025 to see what got rezoned.<br><sub>2019 · updated&nbsp;Oct&nbsp;2026 · GeoJSON&nbsp;174.3&nbsp;MB · URA</sub> |
| [**Land use 2014**](https://data.gov.sg/datasets/d_6c3e60b98c170edc47024795330c1353/view) | Master Plan 2014, one plan further back.<br><sub>2014 · updated&nbsp;Dec&nbsp;2026 · GeoJSON&nbsp;157.6&nbsp;MB · URA</sub> |
| [**Land use 2008**](https://data.gov.sg/datasets/d_7ea297b9bf38956bd553638e5db042cd/view) | Master Plan 2008, with the same main fields.<br><sub>2008 · updated&nbsp;Nov&nbsp;2026 · GeoJSON&nbsp;142.3&nbsp;MB · URA</sub> |
| [**Land use 2003**](https://data.gov.sg/datasets/d_78c9a05019ea8594a657c192bddcd2d6/view) | Master Plan 2003, the oldest zoning map here. Good for long-run change.<br><sub>2003 · updated&nbsp;Oct&nbsp;2026 · GeoJSON&nbsp;133.1&nbsp;MB · URA</sub> |
| [**Subzones, 2025**](https://data.gov.sg/datasets/d_704b5fbe9ee060fee8c73287ea023668/view) | Boundaries of the smallest planning units, each tagged with its planning area and region.<br><sub>2025 · updated&nbsp;Dec&nbsp;2026 · GeoJSON&nbsp;3.3&nbsp;MB · URA</sub> |
| [**Planning areas, 2025**](https://data.gov.sg/datasets/d_2cc750190544007400b2cfd5d7f53209/view) | One level up from subzones. Most neighbourhood statistics come at this level.<br><sub>2025 · updated&nbsp;Dec&nbsp;2025 · GeoJSON&nbsp;2.2&nbsp;MB · URA</sub> |
| [**Regions, 2025**](https://data.gov.sg/datasets/d_4ce0038f7ac689652350bb91b7fb92ed/view) | The five regions, for maps that don't need more detail.<br><sub>2025 · updated&nbsp;Dec&nbsp;2025 · GeoJSON&nbsp;1.5&nbsp;MB · URA</sub> |
| [**Subzones, 2019**](https://data.gov.sg/datasets/d_8594ae9ff96d0c708bc2af633048edfb/view) | Use these with the 2025 household survey, which still follows 2019 boundaries.<br><sub>2019 · updated&nbsp;Sep&nbsp;2021 · GeoJSON&nbsp;3.2&nbsp;MB · URA</sub> |
| [**Planning areas, 2019**](https://data.gov.sg/datasets/d_4765db0e87b9c86336792efe8a1f7a66/view) | Same reason as above.<br><sub>2019 · updated&nbsp;Dec&nbsp;2019 · GeoJSON&nbsp;2.1&nbsp;MB · URA</sub> |
| [**Building footprints**](https://data.gov.sg/datasets/d_15dd877587e74558f4ca31e7b3fdcc09/view) | Outlines of buildings on the Master Plan base map, with building type.<br><sub>Latest · updated&nbsp;Oct&nbsp;2026 · GeoJSON&nbsp;59.7&nbsp;MB · URA</sub> |
| [**Building height limits**](https://data.gov.sg/datasets/d_0720d955bce304046d173d9e2a309652/view) | How high you can build in each controlled area, in storeys or in metres above sea level.<br><sub>Latest · updated&nbsp;Sep&nbsp;2026 · GeoJSON&nbsp;4.4&nbsp;MB · URA</sub> |
| [**Landed housing areas**](https://data.gov.sg/datasets/d_70a5a4b67d9171dc0db6f6fd259a3215/view) | Which landed homes are allowed where, and whether the limit is two or three storeys. Good Class Bungalow Areas are in here too.<br><sub>Latest · updated&nbsp;Dec&nbsp;2025 · GeoJSON&nbsp;2.0&nbsp;MB · URA</sub> |
| [**Urban design guideline areas**](https://data.gov.sg/datasets/d_48d61303f3b14f44a4113f310ffcde2b/view) | Areas with their own design guidelines, and the web address of each set.<br><sub>Latest · updated&nbsp;Sep&nbsp;2026 · GeoJSON&nbsp;0.2&nbsp;MB · URA</sub> |
| [**Street block plans**](https://data.gov.sg/datasets/d_386e331f79c9fb331f32081fc5647439/view) | Blocks where new buildings follow a shared street block plan.<br><sub>Latest · updated&nbsp;Sep&nbsp;2026 · GeoJSON&nbsp;0.5&nbsp;MB · URA</sub> |
| [**Conservation areas**](https://data.gov.sg/datasets/d_71dde3cffb001759a26674bbde7d888b/view) | Names and boundaries.<br><sub>Latest · updated&nbsp;Oct&nbsp;2026 · GeoJSON&nbsp;1.0&nbsp;MB · URA</sub> |
| [**Conserved buildings**](https://data.gov.sg/datasets/d_a328030a7344573a34fd92808cb5713c/view) | Footprints of the buildings themselves.<br><sub>Latest · updated&nbsp;Oct&nbsp;2026 · GeoJSON&nbsp;6.0&nbsp;MB · URA</sub> |
| [**Car-lite precincts**](https://data.gov.sg/datasets/d_8e8e113bc395c408c2741a558d6f43af/view) | Precincts planned around walking, cycling and public transport.<br><sub>Latest · updated&nbsp;Dec&nbsp;2025 · GeoJSON&nbsp;0.8&nbsp;MB · URA</sub> |
| [**Public spaces in the plan**](https://data.gov.sg/datasets/d_1ad5ceeb3ac6ae6d25ba130c096bc12f/view) | Points where the plan calls for public space.<br><sub>Latest · updated&nbsp;Dec&nbsp;2025 · GeoJSON&nbsp;0.1&nbsp;MB · URA</sub> |
| [**Privately owned public spaces**](https://data.gov.sg/datasets/d_414bfe55301b86a1715ff4f58dafb50e/view) | Plazas and other public space inside private developments, with size, amenities and owner.<br><sub>Latest · updated&nbsp;Sep&nbsp;2025 · GeoJSON · SLA</sub> |
| [**Hexagon grid, 500 m**](https://data.gov.sg/datasets/d_c087309e1cec43d7547adf4b98dd0c75/view) | A ready-made grid for counting things evenly. It comes in ten sizes, from 20 m to 1,000 m.<br><sub>Latest · updated&nbsp;Jan&nbsp;2025 · GeoJSON&nbsp;1.3&nbsp;MB · URA</sub> |
| [**Base map: coast, parks and water**](https://data.gov.sg/datasets/d_29f066d67df3eae91df8a42f443863c8/view) | Shapes for drawing a clean map of Singapore.<br><sub>Latest · updated&nbsp;Dec&nbsp;2026 · GeoJSON&nbsp;9.3&nbsp;MB · SLA</sub> |
| [**Base map: roads and contours**](https://data.gov.sg/datasets/d_10480c0b59e65663dfae1028ff4aa8bb/view) | Expressways, major roads, the international boundary and contour lines. Big file.<br><sub>Latest · updated&nbsp;Oct&nbsp;2026 · GeoJSON&nbsp;322.9&nbsp;MB · SLA</sub> |

<p align="right"><sub><a href="#the-list">Back to the sections</a></sub></p>

### Land sales and ownership

| Dataset | What's inside |
|:--|:--|
| [**Sites sold by URA since 1967**](https://data.gov.sg/datasets/d_0e2b42f98535686282031a42c9c7b05a/view) | Nearly 1,000 sites on a map, each with award date, winner, price, number of bids, plot ratio, floor area and lease. Start here for Government Land Sales.<br><sub>1967–⁠now · updated&nbsp;Dec&nbsp;2026 · GeoJSON&nbsp;2.2&nbsp;MB · URA</sub> |
| [**URA vacant site sales, as a table**](https://data.gov.sg/datasets/d_e225b635fbe3ecf5b378447e4b517939/view) | Much the same record without the map, plus price per sq m of floor area. Stops in 2016.<br><sub>1992–⁠2016 · updated&nbsp;Jun&nbsp;2024 · CSV&nbsp;0.1&nbsp;MB · URA</sub> |
| [**URA conservation site sales**](https://data.gov.sg/datasets/d_1eefe4d027b4d59437321f25e00be9e7/view) | Conservation sites URA has sold, with winner and price. Stops in 2007.<br><sub>1987–⁠2007 · updated&nbsp;Jun&nbsp;2024 · CSV&nbsp;0.1&nbsp;MB · URA</sub> |
| [**Sites sold by SLA**](https://data.gov.sg/datasets/d_7a043a1e4dee8041cff62b2cdd152b03/view) | State land sold by tender or auction, with winner and price.<br><sub>2002–⁠2026 · updated&nbsp;Jun&nbsp;2026 · CSV · SLA</sub> |
| [**Industrial land sale sites**](https://data.gov.sg/datasets/d_a751490a138b40eb13c48b0eb90e5c64/view) | Boundaries of sites on the industrial Government Land Sales programme. The records inside are stamped 2017, so treat it as history.<br><sub>2017 · updated&nbsp;Jun&nbsp;2024 · GeoJSON&nbsp;0.2&nbsp;MB · JTC</sub> |
| [**State property tenancies**](https://data.gov.sg/datasets/d_2057d332317dd0d045e392fe4e9aca57/view) | Who won each tender and the monthly rent, plus what they use the place for since 2017. Non-residential only.<br><sub>2004–⁠2025 · updated&nbsp;Jun&nbsp;2026 · CSV&nbsp;0.1&nbsp;MB · SLA</sub> |
| [**Vacant state land and buildings**](https://data.gov.sg/datasets/d_408e0ce796d119ea87b93b2d3402e134/view) | State land and properties SLA hasn't leased out yet, with addresses.<br><sub>Latest · updated&nbsp;Dec&nbsp;2026 · GeoJSON&nbsp;8.7&nbsp;MB · SLA</sub> |
| [**Land parcels**](https://data.gov.sg/datasets/d_e7395d743076a2bcc487b0d12b9bf33b/view) | The boundary and lot number of every surveyed parcel in Singapore. No owners' names.<br><sub>Latest · updated&nbsp;Nov&nbsp;2026 · GeoJSON&nbsp;144.9&nbsp;MB · SLA</sub> |
| [**State land sold to the private sector**](https://data.gov.sg/datasets/d_8e5a428ed5f672d184297d9abb243702/view) | Total area, month by month.<br><sub>2010–⁠2025 · updated&nbsp;Jun&nbsp;2026 · CSV · SLA</sub> |
| [**Documents lodged for private property**](https://data.gov.sg/datasets/d_bca4d02876096ed574ca17af078c1f5a/view) | A monthly count of caveats and other filings. Handy as a rough pulse of the market.<br><sub>2010–⁠2025 · updated&nbsp;Jun&nbsp;2026 · CSV · SLA</sub> |
| [**Singapore's land area**](https://data.gov.sg/datasets/d_f74e5ee9575e98ba439bee67e8f9b097/view) | One number a year since 1960. You can watch reclamation add up.<br><sub>1960–⁠2025 · updated&nbsp;Jun&nbsp;2026 · CSV · SLA</sub> |
| [**Land reclaimed, by project**](https://data.gov.sg/datasets/d_55b4740017623c1d5e884e0e06793e87/view) | Running total for each HDB reclamation project.<br><sub>1991–⁠2025 · updated&nbsp;Jan&nbsp;2026 · CSV · HDB</sub> |
| [**Development charge sectors, 2014**](https://data.gov.sg/datasets/d_9b76a25cbbec977b10830c2ee7cdbb4d/view) | The sector map behind the old development charge. The Land Betterment Charge replaced it in August 2022, so check SLA's current sectors before you calculate anything.<br><sub>2014 · updated&nbsp;May&nbsp;2014 · GeoJSON&nbsp;1.2&nbsp;MB · URA</sub> |

<p align="right"><sub><a href="#the-list">Back to the sections</a></sub></p>

### HDB flats

| Dataset | What's inside |
|:--|:--|
| [**Resale prices, 2017 to now**](https://data.gov.sg/datasets/d_8b84c4ee58e3cfc0ece0d773c8ca6abc/view) | Registered resales, one row each, with block, street, storey range, floor area, remaining lease and price.<br><sub>2017–⁠2026 · updated&nbsp;Dec&nbsp;2026 · CSV&nbsp;24.5&nbsp;MB · HDB</sub> |
| [**Resale prices, 2015 to 2016**](https://data.gov.sg/datasets/d_ea9ed51da2787afaf8e51f827c304208/view) | Same columns as above.<br><sub>2015–⁠2016 · updated&nbsp;Aug&nbsp;2024 · CSV&nbsp;3.1&nbsp;MB · HDB</sub> |
| [**Resale prices, March 2012 to 2014**](https://data.gov.sg/datasets/d_2d5ff9ea31397b66239f245f57751537/view) | Same again, without remaining lease.<br><sub>2012–⁠2014 · updated&nbsp;Aug&nbsp;2024 · CSV&nbsp;4.2&nbsp;MB · HDB</sub> |
| [**Resale prices, 2000 to February 2012**](https://data.gov.sg/datasets/d_43f493c6c50d54243cc1eab0df142d6a/view) | Dated by approval instead of registration. No remaining lease.<br><sub>2000–⁠2012 · updated&nbsp;Aug&nbsp;2024 · CSV&nbsp;29.4&nbsp;MB · HDB</sub> |
| [**Resale prices, 1990 to 1999**](https://data.gov.sg/datasets/d_ebc5ab87086db484f88045b47411ebc5/view) | Dated by approval. No remaining lease.<br><sub>1990–⁠1999 · updated&nbsp;Aug&nbsp;2024 · CSV&nbsp;22.6&nbsp;MB · HDB</sub> |
| [**Resale Price Index**](https://data.gov.sg/datasets/d_14f63e595975691e7c24a27ae4c07c79/view) | The official quarterly index. 1Q2009 = 100.<br><sub>1990–⁠2026 · updated&nbsp;Oct&nbsp;2026 · CSV · HDB</sub> |
| [**Median resale price by town**](https://data.gov.sg/datasets/d_b51323a474ba789fb4cc3db58a3116d4/view) | By flat type, every quarter. Quicker than working through every sale.<br><sub>2007–⁠2026 · updated&nbsp;Aug&nbsp;2026 · CSV&nbsp;0.4&nbsp;MB · HDB</sub> |
| [**Number of resales**](https://data.gov.sg/datasets/d_02aa4bb51bc674f3a2d0b9bb6911d934/view) | Resale applications each quarter, by flat type.<br><sub>2007–⁠2026 · updated&nbsp;Aug&nbsp;2026 · CSV · HDB</sub> |
| [**Rentals, 2021 to now**](https://data.gov.sg/datasets/d_c9f57187485a850908655db0e8cfe651/view) | Approved rentals, one row each, with block, flat type and monthly rent. Owners report the rent and HDB doesn't check it.<br><sub>2021–⁠2026 · updated&nbsp;Dec&nbsp;2026 · CSV&nbsp;10.7&nbsp;MB · HDB</sub> |
| [**Median rent by town**](https://data.gov.sg/datasets/d_23000a00c52996c55106084ed0339566/view) | By flat type, every quarter.<br><sub>2005–⁠2026 · updated&nbsp;Oct&nbsp;2026 · CSV&nbsp;0.4&nbsp;MB · HDB</sub> |
| [**Prices of new flats**](https://data.gov.sg/datasets/d_2d493bdcc1d9a44828b6e71cb095b88d/view) | Lowest and highest selling price by town and flat size, before and after grants.<br><sub>2008–⁠2025 · updated&nbsp;Dec&nbsp;2026 · CSV · HDB</sub> |
| [**New flats booked**](https://data.gov.sg/datasets/d_e6079cb5bf0c2450372b1054f37e6e79/view) | One number per financial year.<br><sub>2008–⁠2025 · updated&nbsp;Jan&nbsp;2026 · CSV · HDB</sub> |
| [**CPF housing grants**](https://data.gov.sg/datasets/d_a223380e5856cf06f7eac223e5902230/view) | Households helped each year, by type of grant.<br><sub>2010–⁠2025 · updated&nbsp;Dec&nbsp;2026 · CSV · HDB</sub> |
| [**Flats completed and under construction**](https://data.gov.sg/datasets/d_9bbcd0c9b0351c7f41c9bfdcdc746668/view) | Units by town and year.<br><sub>2008–⁠2025 · updated&nbsp;Dec&nbsp;2026 · CSV&nbsp;0.1&nbsp;MB · HDB</sub> |
| [**Flats in each town**](https://data.gov.sg/datasets/d_06d2fe53728d2d971f1a8beae3c882d9/view) | Every town and flat type, once a year. The cover is drawn from this table.<br><sub>1996–⁠2025 · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**Block directory**](https://data.gov.sg/datasets/d_17f5382f26140b1fdae0ba2ef6239d2f/view) | Year completed, number of storeys, and how many flats of each size, block by block.<br><sub>Latest · updated&nbsp;Oct&nbsp;2026 · CSV&nbsp;1.0&nbsp;MB · HDB</sub> |
| [**Block outlines**](https://data.gov.sg/datasets/d_16b157c52ed637edd6ba1232e026258d/view) | Footprints with block number and postal code.<br><sub>Latest · updated&nbsp;Nov&nbsp;2026 · GeoJSON&nbsp;57.5&nbsp;MB · HDB</sub> |
| [**Blocks under construction**](https://data.gov.sg/datasets/d_e4aaf26891bfe398666f7a96fe81a972/view) | Outlines of HDB blocks being built now.<br><sub>Latest · updated&nbsp;Nov&nbsp;2026 · GeoJSON&nbsp;4.9&nbsp;MB · HDB</sub> |

<p align="right"><sub><a href="#the-list">Back to the sections</a></sub></p>

### Private homes

| Dataset | What's inside |
|:--|:--|
| [**Private home price index**](https://data.gov.sg/datasets/d_97f8a2e995022d311c6c68cfda6d034c/view) | The official quarterly index, split into landed and non-landed. 1Q2009 = 100.<br><sub>1975–⁠2026 · updated&nbsp;Oct&nbsp;2026 · CSV · URA</sub> |
| [**Price index by region**](https://data.gov.sg/datasets/d_f65e490a8ad430f60a9a3d9df2bff2a0/view) | Non-landed homes in the Core Central, Rest of Central and Outside Central regions.<br><sub>2004–⁠2026 · updated&nbsp;Oct&nbsp;2026 · CSV · URA</sub> |
| [**Private home rental index**](https://data.gov.sg/datasets/d_8e4c50283fb7052a391dfb746a05c853/view) | By property type and region. HDB flats not included.<br><sub>2004–⁠2026 · updated&nbsp;Oct&nbsp;2026 · CSV · URA</sub> |
| [**Rent by project**](https://data.gov.sg/datasets/d_149ac00a2734bb0a03867bbe2ec0e7b0/view) | Median, 25th and 75th percentile rent for larger condos. It only holds the latest quarter, so save a copy if you want history.<br><sub>Latest&nbsp;quarter · updated&nbsp;Oct&nbsp;2026 · CSV · URA</sub> |
| [**Homes sold, whole island**](https://data.gov.sg/datasets/d_7c69c943d5f0d89d6a9a773d2b51f337/view) | Units each quarter, split into new sales, sub-sales and resales.<br><sub>1999–⁠2026 · updated&nbsp;Oct&nbsp;2026 · CSV · URA</sub> |
| [**Homes sold, Core Central Region**](https://data.gov.sg/datasets/d_c287c8be114bfa7d055b27ab2c87de83/view) | Districts 9, 10 and 11, Downtown Core and Sentosa.<br><sub>2004–⁠2026 · updated&nbsp;Oct&nbsp;2026 · CSV · URA</sub> |
| [**Homes sold, Rest of Central Region**](https://data.gov.sg/datasets/d_5785799d63a9da091f4e0b456291eeb8/view) | The remainder of the Central Region.<br><sub>2004–⁠2026 · updated&nbsp;Oct&nbsp;2026 · CSV · URA</sub> |
| [**Homes sold, Outside Central Region**](https://data.gov.sg/datasets/d_1a7823f3d31e7db4b426833833762bab/view) | Everywhere outside the Central Region.<br><sub>2004–⁠2026 · updated&nbsp;Oct&nbsp;2026 · CSV · URA</sub> |
| [**New homes launched**](https://data.gov.sg/datasets/d_70824d34defde87d88faccc5d5b1c6ea/view) | Uncompleted homes put up for sale each quarter, by region.<br><sub>2004–⁠2026 · updated&nbsp;Nov&nbsp;2026 · CSV · URA</sub> |
| [**New homes sold**](https://data.gov.sg/datasets/d_e1c5b0df62729e69c82716355ef295ba/view) | Uncompleted homes sold each quarter, by region.<br><sub>2004–⁠2026 · updated&nbsp;Oct&nbsp;2026 · CSV · URA</sub> |
| [**Unsold homes**](https://data.gov.sg/datasets/d_84d05d45049108f0fd2e99b66bd19cfe/view) | Approved homes still unsold, by region and whether they've been launched.<br><sub>2006–⁠2026 · updated&nbsp;Oct&nbsp;2026 · CSV&nbsp;0.1&nbsp;MB · URA</sub> |
| [**Homes in the pipeline**](https://data.gov.sg/datasets/d_055b6549444dedb341c50805d9682a41/view) | What's being built or planned, landed and non-landed. Executive condos not included.<br><sub>1993–⁠2026 · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**Homes available and vacant**](https://data.gov.sg/datasets/d_01e3556fb916ca19a7e29fc39520fa78/view) | Total stock and empty units. Divide one by the other for the vacancy rate.<br><sub>1988–⁠2026 · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**Executive condo launches and sales**](https://data.gov.sg/datasets/d_19c79027c2e6be3c39d637151bd2188d/view) | Units each quarter.<br><sub>2008–⁠2026 · updated&nbsp;Oct&nbsp;2026 · CSV · URA</sub> |
| [**Executive condo stock and pipeline**](https://data.gov.sg/datasets/d_361d4f4313d30951c76beaa343fd7ce1/view) | How many exist, how many are empty, how many are coming.<br><sub>2010–⁠2026 · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**Homes in each private building**](https://data.gov.sg/datasets/d_be71daeab5930f96b90ad2857454d876/view) | Unit count by building, with project name, postal code and property type.<br><sub>Q4&nbsp;2025 · updated&nbsp;Feb&nbsp;2026 · GeoJSON&nbsp;38.7&nbsp;MB · URA</sub> |
| [**Deals closed by property agents**](https://data.gov.sg/datasets/d_ee7e46d3c57f7865790704632b0aef71/view) | HDB and private sales and rentals, with month, location and which side the agent acted for. It names agents, so treat it as personal data.<br><sub>2017–⁠now · updated&nbsp;Dec&nbsp;2026 · CSV&nbsp;140.0&nbsp;MB · CEA</sub> |

<p align="right"><sub><a href="#the-list">Back to the sections</a></sub></p>

### Offices, shops and factories

| Dataset | What's inside |
|:--|:--|
| [**Office and shop price index**](https://data.gov.sg/datasets/d_620ad30cf4aca7c1c25eb2eff9e4bedc/view) | Central Region only, split into Central Area and fringe. 4Q1998 = 100.<br><sub>1975–⁠2026 · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**Office rental index**](https://data.gov.sg/datasets/d_0c8aa26a461084bdf712976aae1d810a/view) | Same split as above.<br><sub>1987–⁠2026 · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**Shop rental index**](https://data.gov.sg/datasets/d_a6c0ffc105817820388fd7b46fc67b13/view) | Same split again.<br><sub>2011–⁠2026 · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**Factory price index**](https://data.gov.sg/datasets/d_dce35e6697eadb9884f2e02af764e468/view) | Multiple-user and single-user factories. 4Q2012 = 100.<br><sub>1975–⁠2026 · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**Industrial rental index**](https://data.gov.sg/datasets/d_37e46b203bb77387328d25882247d000/view) | Factories, warehouses and business parks.<br><sub>1990–⁠2026 · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**Space available and vacant**](https://data.gov.sg/datasets/d_e9cc9d297b1cf8024cf99db4b12505cc/view) | Offices, shops, factories, warehouses and business parks, public and private.<br><sub>1988–⁠2026 · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**Space in the pipeline**](https://data.gov.sg/datasets/d_e47c0f0674b46981c4994d5257de5be4/view) | The same types of space being built or planned, plus hotel rooms.<br><sub>1991–⁠2026 · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**Business park land**](https://data.gov.sg/datasets/d_7555d52fb87e75da7397bd65d4f107dd/view) | Plots for business parks, with plot ratio.<br><sub>Latest · updated&nbsp;Jul&nbsp;2026 · GeoJSON&nbsp;0.4&nbsp;MB · JTC</sub> |
| [**JTC estates**](https://data.gov.sg/datasets/d_0e6c5a63613b812b7240612c5d837a82/view) | Names and boundaries.<br><sub>Latest · updated&nbsp;Nov&nbsp;2026 · GeoJSON&nbsp;1.6&nbsp;MB · JTC</sub> |
| [**JTC land on temporary licence**](https://data.gov.sg/datasets/d_3023dc2a74607771e8e6196b304c9574/view) | Parcels let out for a fixed term, with use, start and end date.<br><sub>Latest · updated&nbsp;Nov&nbsp;2025 · GeoJSON&nbsp;0.5&nbsp;MB · JTC</sub> |
| [**Hotel occupancy and room rates**](https://data.gov.sg/datasets/d_8e62605f0c1c948702b6ea0fe45242d3/view) | Monthly, by hotel size.<br><sub>2016–⁠2026 · updated&nbsp;Dec&nbsp;2026 · CSV · SingStat</sub> |

<p align="right"><sub><a href="#the-list">Back to the sections</a></sub></p>

### Buildings and construction

| Dataset | What's inside |
|:--|:--|
| [**Green Mark buildings**](https://data.gov.sg/datasets/d_c4bd082b48fa7611713f39e23d250c27/view) | Certified buildings with rating, expiry date, floor area, developer and architect. Voluntary certifications only.<br><sub>2005–⁠2026 · updated&nbsp;Oct&nbsp;2026 · CSV&nbsp;1.4&nbsp;MB · BCA</sub> |
| [**Energy use by building**](https://data.gov.sg/datasets/d_e86d8a219d0936dbb321ade068a381da/view) | Energy use per sq m for more than 500 named buildings, plus floor area, chiller age and share of LED lights.<br><sub>2017–⁠2020 · updated&nbsp;Jun&nbsp;2024 · CSV&nbsp;0.1&nbsp;MB · BCA</sub> |
| [**Construction contracts awarded**](https://data.gov.sg/datasets/d_65a6470b0ecf935e6abaead765f7ecc0/view) | Monthly value, public and private, by type of building.<br><sub>1981–⁠2026 · updated&nbsp;Dec&nbsp;2026 · CSV&nbsp;0.1&nbsp;MB · SingStat</sub> |
| [**Construction work done**](https://data.gov.sg/datasets/d_bda859173b429b9310ccf732441578a4/view) | Progress payments certified each month, with the same breakdown.<br><sub>1981–⁠2026 · updated&nbsp;Dec&nbsp;2026 · CSV&nbsp;0.1&nbsp;MB · SingStat</sub> |
| [**Building material prices**](https://data.gov.sg/datasets/d_29f7b431ad79f61f19a731a6a86b0247/view) | Cement, steel bars, granite, sand and ready-mixed concrete, month by month.<br><sub>1999–⁠2026 · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**Building material demand**](https://data.gov.sg/datasets/d_ba3c493ad160125ce347d5572712f14f/view) | How much of each was needed, month by month.<br><sub>1999–⁠2026 · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**Condo management corporations (MCST)**](https://data.gov.sg/datasets/d_1f9391a2f1476cdaf4f05a8d3a05c257/view) | Address, managing agent and date formed for each strata development.<br><sub>Latest · updated&nbsp;Oct&nbsp;2026 · CSV&nbsp;0.8&nbsp;MB · BCA</sub> |
| [**Registered contractors**](https://data.gov.sg/datasets/d_dcda79be4aded5f9e769b8e23ff69b47/view) | Company, trade, grade and expiry date.<br><sub>Latest · updated&nbsp;Jan&nbsp;2026 · CSV&nbsp;3.0&nbsp;MB · BCA</sub> |
| [**Licensed builders**](https://data.gov.sg/datasets/d_19573c579879be15623f2e1e3854926d/view) | Company, licence class and expiry date.<br><sub>Latest · updated&nbsp;Jan&nbsp;2026 · CSV&nbsp;0.8&nbsp;MB · BCA</sub> |

<p align="right"><sub><a href="#the-list">Back to the sections</a></sub></p>

### People and households

“2025 survey” is the General Household Survey. Each of those tables has a twin from Census 2020. Search data.gov.sg for the same title if you want to compare the two.

| Dataset | What's inside |
|:--|:--|
| [**Residents by subzone, age and sex**](https://data.gov.sg/datasets/d_c5001956eb3cba0d6805f7c28f53d4db/view) | The most detailed population table in this list.<br><sub>2025&nbsp;survey · updated&nbsp;Nov&nbsp;2026 · CSV&nbsp;0.1&nbsp;MB · SingStat</sub> |
| [**Residents by subzone and home type**](https://data.gov.sg/datasets/d_59f9cd511cc4ba054f4007f9c3bbe405/view) | From one-room flats to landed homes.<br><sub>2025&nbsp;survey · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**Residents by subzone, age and home size**](https://data.gov.sg/datasets/d_10013e9a09698e0d6b3607b992f2f53a/view) | How much floor area people live in, by age group.<br><sub>2025&nbsp;survey · updated&nbsp;Nov&nbsp;2026 · CSV&nbsp;0.2&nbsp;MB · SingStat</sub> |
| [**Households by home type**](https://data.gov.sg/datasets/d_99563a5fc4623bc0cb8b52951ae7e777/view) | By planning area.<br><sub>2025&nbsp;survey · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**Households by income**](https://data.gov.sg/datasets/d_f399acf41f283bc8d666880f31fe1d84/view) | Monthly household income from work, in bands, by planning area.<br><sub>2025&nbsp;survey · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**Owners and renters**](https://data.gov.sg/datasets/d_b8a69e1cd91cd8504ee350d4e951889c/view) | By planning area.<br><sub>2025&nbsp;survey · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**Household size**](https://data.gov.sg/datasets/d_a41d294b40db6bd5ffa0fbb24a2f7ccf/view) | By planning area.<br><sub>2025&nbsp;survey · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**How people get to work**](https://data.gov.sg/datasets/d_27f0f52d2ac065b2cb498a0ac5c11927/view) | Bus, MRT, car and so on, by the planning area they live in.<br><sub>2025&nbsp;survey · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**How long the trip takes**](https://data.gov.sg/datasets/d_f34438ae93d57d3babb8841b38cfec46/view) | Travel time to work, by the planning area they live in.<br><sub>2025&nbsp;survey · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**Where people work**](https://data.gov.sg/datasets/d_4b6327faec3b60cbe527ffe021f0648a/view) | Working residents by industry and the planning area they work in.<br><sub>2025&nbsp;survey · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**Where workers travel from**](https://data.gov.sg/datasets/d_4bb2176ab4ea625f76ce3c253453bb1c/view) | Planning area of work against region of home, with how they travel.<br><sub>2025&nbsp;survey · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**Household income by home type**](https://data.gov.sg/datasets/d_2cf180c4f9049e307fc348800229f798/view) | Monthly average, from one- and two-room flats to landed homes.<br><sub>2015–⁠2025 · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**Households by home type, every year**](https://data.gov.sg/datasets/d_edf8bb4773c25dd16b8b6875fd0b52da/view) | The long view of who lives in what.<br><sub>1980–⁠2025 · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |
| [**Population indicators**](https://data.gov.sg/datasets/d_3d227e5d9fdec73f3bcadce671c333a6/view) | Totals, growth, density, median age and dependency ratios.<br><sub>1950–⁠2026 · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |

<p align="right"><sub><a href="#the-list">Back to the sections</a></sub></p>

### Getting around

| Dataset | What's inside |
|:--|:--|
| [**MRT station exits**](https://data.gov.sg/datasets/d_b39d3a0871985372d7e1637193335da5/view) | Points with station name and exit code. Measure walking distance from these, not from the middle of the station.<br><sub>Latest · updated&nbsp;Dec&nbsp;2026 · GeoJSON&nbsp;0.2&nbsp;MB · LTA</sub> |
| [**Rail stations, future ones included**](https://data.gov.sg/datasets/d_6f5107a8cf6c9a32439cffbfa9013423/view) | Outlines from Master Plan 2025, marked MRT or LRT, above or below ground.<br><sub>Latest · updated&nbsp;May&nbsp;2026 · GeoJSON&nbsp;1.0&nbsp;MB · URA</sub> |
| [**Bus stops**](https://data.gov.sg/datasets/d_3f172c6feb3f4f92a2f47d93eed2908a/view) | Points with stop number.<br><sub>Latest · updated&nbsp;Oct&nbsp;2026 · GeoJSON&nbsp;1.9&nbsp;MB · LTA</sub> |
| [**Cycling paths**](https://data.gov.sg/datasets/d_8f468b25193f64be8a16fa7d8f60f553/view) | Paths from LTA and the town councils.<br><sub>Latest · updated&nbsp;Jul&nbsp;2026 · GeoJSON&nbsp;4.9&nbsp;MB · LTA</sub> |
| [**Cycling network in the plan**](https://data.gov.sg/datasets/d_8fd4e04e7058ee19521d123caf28a855/view) | The network in Master Plan 2025, with the status of each stretch.<br><sub>Latest · updated&nbsp;Sep&nbsp;2026 · GeoJSON&nbsp;12.2&nbsp;MB · URA</sub> |
| [**Parking standard zones**](https://data.gov.sg/datasets/d_e36b7c1dfe770ef8ebcd3ace81eb9402/view) | The zone a site falls in, which sets how many parking spaces a development must provide.<br><sub>Latest · updated&nbsp;Sep&nbsp;2026 · GeoJSON&nbsp;2.0&nbsp;MB · LTA</sub> |
| [**HDB car parks**](https://data.gov.sg/datasets/d_23f946fa557947f93a8043bbef41dd09/view) | Location, type, hours and height limit. Coordinates are in SVY21, so convert them first.<br><sub>Latest · updated&nbsp;Dec&nbsp;2026 · CSV&nbsp;0.3&nbsp;MB · HDB</sub> |
| [**HDB car park availability**](https://data.gov.sg/datasets/d_ca933a644e55d34fe21f28b8052fac63/view) | Free lots right now, by car park.<br><sub>Right&nbsp;now · live · API · HDB</sub> |
| [**URA parking lots**](https://data.gov.sg/datasets/d_d959102fa76d58f2de276bfbb7e8f68e/view) | Every lot, outlined and typed.<br><sub>Latest · updated&nbsp;Oct&nbsp;2026 · GeoJSON&nbsp;27.7&nbsp;MB · URA</sub> |
| [**Public transport ridership**](https://data.gov.sg/datasets/d_75248cf2fbf340de6a746dc91ec9223c/view) | Average daily trips by MRT, LRT and bus.<br><sub>1995–⁠2024 · updated&nbsp;Jul&nbsp;2025 · CSV · LTA</sub> |
| [**Peak-hour speeds**](https://data.gov.sg/datasets/d_26f6afadf2f86b2004f9a1e28f5564cc/view) | Average speed on expressways and arterial roads.<br><sub>2004–⁠2025 · updated&nbsp;Jul&nbsp;2026 · CSV · LTA</sub> |
| [**Traffic into the city**](https://data.gov.sg/datasets/d_3136f317a1f282a33fe7a2f6a907c047/view) | Weekday average, 7.30am to 7pm.<br><sub>2004–⁠2025 · updated&nbsp;Jul&nbsp;2026 · CSV · LTA</sub> |

<p align="right"><sub><a href="#the-list">Back to the sections</a></sub></p>

### Green space, water and climate

| Dataset | What's inside |
|:--|:--|
| [**Parks and nature reserves**](https://data.gov.sg/datasets/d_77d7ec97be83d44f61b85454f844382f/view) | Areas managed by NParks.<br><sub>Latest · updated&nbsp;Dec&nbsp;2026 · GeoJSON&nbsp;3.1&nbsp;MB · NParks</sub> |
| [**Parks in the plan**](https://data.gov.sg/datasets/d_3fad8acbb848e6a3aad053cc438815da/view) | Parks as drawn in Master Plan 2025, with type and status.<br><sub>Latest · updated&nbsp;May&nbsp;2026 · GeoJSON&nbsp;11.0&nbsp;MB · URA</sub> |
| [**Park connectors**](https://data.gov.sg/datasets/d_a69ef89737379f231d2ae93fd1c5707f/view) | Segments of the Park Connector Loop.<br><sub>Latest · updated&nbsp;Jul&nbsp;2026 · GeoJSON&nbsp;2.0&nbsp;MB · NParks</sub> |
| [**Nature reserves and nature areas**](https://data.gov.sg/datasets/d_4617a296298180aa9faf2369bc3ff1c9/view) | Boundaries in Master Plan 2025, national parks included.<br><sub>Latest · updated&nbsp;Dec&nbsp;2025 · GeoJSON&nbsp;0.8&nbsp;MB · URA</sub> |
| [**Waterbodies**](https://data.gov.sg/datasets/d_7e2ac2f82f751cea2402c1e3e775f702/view) | Waterbodies as drawn in Master Plan 2025.<br><sub>Latest · updated&nbsp;Oct&nbsp;2026 · GeoJSON&nbsp;6.1&nbsp;MB · URA</sub> |
| [**Tree conservation areas**](https://data.gov.sg/datasets/d_52b9eabe398353bd6acd9aee15b13f72/view) | Two areas gazetted in 1991 to stop mature trees being felled at will.<br><sub>2016 · updated&nbsp;Sep&nbsp;2016 · GeoJSON&nbsp;0.1&nbsp;MB · NParks</sub> |
| [**Heritage trees**](https://data.gov.sg/datasets/d_644ff187b6d14d6316f47284a4a6c81f/view) | Where each tree stands, with a description.<br><sub>Latest · updated&nbsp;Oct&nbsp;2025 · GeoJSON&nbsp;0.1&nbsp;MB · NParks</sub> |
| [**Nature Ways**](https://data.gov.sg/datasets/d_af948e3f29cd12bc8b0caea19ae68286/view) | Planted routes that connect green spaces.<br><sub>Latest · updated&nbsp;Oct&nbsp;2026 · GeoJSON&nbsp;0.2&nbsp;MB · NParks</sub> |
| [**Leaf area index by plant**](https://data.gov.sg/datasets/d_69141275d795e1fe2e496dda7c267d8d/view) | The plant values landscape architects look up to work out leaf area.<br><sub>Latest · updated&nbsp;Apr&nbsp;2026 · XLSX&nbsp;0.2&nbsp;MB · NParks</sub> |
| [**Coastal and marine habitats**](https://data.gov.sg/datasets/d_18bcfe0a1b8c77f9b4493cef72ffd717/view) | Habitat types mapped from satellite images.<br><sub>2018 · updated&nbsp;Mar&nbsp;2026 · GeoJSON&nbsp;70.7&nbsp;MB · NParks</sub> |
| [**Shoreline types**](https://data.gov.sg/datasets/d_1c8da29731b8d11a29ec5dfaff88c0f7/view) | Every stretch of coast, sorted by type.<br><sub>2018 · updated&nbsp;Nov&nbsp;2024 · GeoJSON&nbsp;0.6&nbsp;MB · NParks</sub> |
| [**ABC Waters projects**](https://data.gov.sg/datasets/d_b5f239cc954bb7920245a7b8ad95dde8/view) | Completed projects, with a description of each.<br><sub>Latest · updated&nbsp;Dec&nbsp;2026 · GeoJSON&nbsp;0.3&nbsp;MB · PUB</sub> |
| [**Flood-prone area**](https://data.gov.sg/datasets/d_c4aed98f1533eb3a66f65dbb1a30da46/view) | Total hectares, one number a year. It doesn't say where.<br><sub>2022–⁠2025 · updated&nbsp;May&nbsp;2026 · CSV · PUB</sub> |
| [**Flood alerts**](https://data.gov.sg/datasets/d_f1404e08587ce555b9ea3f565e2eb9a3/view) | Alerts as they happen.<br><sub>Right&nbsp;now · live · API · PUB</sub> |
| [**Rainfall**](https://data.gov.sg/datasets/d_6580738cdd7db79374ed3152159fbd69/view) | Readings from each weather station, every five minutes.<br><sub>2016–⁠now · live · API · NEA</sub> |
| [**Air temperature**](https://data.gov.sg/datasets/d_66b77726bbae1b33f218db60ff5861f0/view) | Readings from each weather station, every minute.<br><sub>2016–⁠now · live · API · NEA</sub> |
| [**Humidity**](https://data.gov.sg/datasets/d_2d3b0c4da128a9a59efca806441e1429/view) | Same stations, same rhythm.<br><sub>2016–⁠now · live · API · NEA</sub> |
| [**Wind speed**](https://data.gov.sg/datasets/d_7677738484067741bf3b56ab5d69c7e9/view) | Same again.<br><sub>2016–⁠now · live · API · NEA</sub> |
| [**Heat stress (WBGT)**](https://data.gov.sg/datasets/d_87884af1f85d702d4f74c6af13b4853d/view) | Wet-bulb globe temperature, used to judge how safe it is to be active outdoors.<br><sub>2025–⁠now · live · API · NEA</sub> |
| [**Solar capacity**](https://data.gov.sg/datasets/d_defb8ed3157ce69999e6ca567b7812d8/view) | One national figure a year, in watts per person.<br><sub>2008–⁠2025 · updated&nbsp;Dec&nbsp;2026 · CSV · SingStat</sub> |
| [**Solar panels by region**](https://data.gov.sg/datasets/d_cd4f91f7a1ebb2b7ceb1a70c0dbb706d/view) | Installations and capacity in each planning region. Stops in early 2021.<br><sub>2008–⁠2021 · updated&nbsp;Jun&nbsp;2024 · CSV · EMA</sub> |

<p align="right"><sub><a href="#the-list">Back to the sections</a></sub></p>

### What's nearby

| Dataset | What's inside |
|:--|:--|
| [**Schools**](https://data.gov.sg/datasets/d_688b934f82c1059ed0a6993d2a829089/view) | Primary to pre-university, with address, nearest MRT and bus services.<br><sub>Latest · updated&nbsp;Apr&nbsp;2026 · CSV&nbsp;0.1&nbsp;MB · MOE</sub> |
| [**Preschools**](https://data.gov.sg/datasets/d_61eefab99958fd70e6aab17320a71f1c/view) | Where each centre is. The records are from 2020 and 2021, so check a centre is still open before you rely on it.<br><sub>2021 · updated&nbsp;Jun&nbsp;2024 · GeoJSON&nbsp;1.3&nbsp;MB · ECDA</sub> |
| [**Hawker centres**](https://data.gov.sg/datasets/d_4a086da0a5553be1d89383cd90d07ecd/view) | Location and status of all government hawker centres.<br><sub>Latest · updated&nbsp;Dec&nbsp;2026 · GeoJSON&nbsp;0.1&nbsp;MB · NEA</sub> |
| [**CHAS clinics**](https://data.gov.sg/datasets/d_548c33ea2d99e29ec63a7cc9edcccedc/view) | Clinics on the CHAS subsidy scheme, as of 2021.<br><sub>2021 · updated&nbsp;Jun&nbsp;2024 · GeoJSON&nbsp;1.6&nbsp;MB · MOH</sub> |
| [**Eldercare services**](https://data.gov.sg/datasets/d_f0fd1b3643ed8bd34bd403dedd7c1533/view) | Location of each service. The file says 2024, but the records inside are stamped 2016.<br><sub>2016 · updated&nbsp;Jun&nbsp;2024 · GeoJSON&nbsp;0.2&nbsp;MB · MOH</sub> |
| [**Community clubs**](https://data.gov.sg/datasets/d_9de02d3fb33d96da1855f4fbef549a0f/view) | Location, address and website.<br><sub>Latest · updated&nbsp;Dec&nbsp;2026 · GeoJSON&nbsp;0.1&nbsp;MB · PA</sub> |
| [**Sports facilities**](https://data.gov.sg/datasets/d_9b87bab59d036a60fad2a91530e10773/view) | Places run by SportSG. School facilities under the dual-use scheme aren't included.<br><sub>Latest · updated&nbsp;Jul&nbsp;2025 · GeoJSON · SportSG</sub> |
| [**Hotels**](https://data.gov.sg/datasets/d_654e22f14e5bb817423f0e0c9ac4f632/view) | Licensed hotels, with number of rooms.<br><sub>Latest · updated&nbsp;Jul&nbsp;2025 · GeoJSON&nbsp;0.2&nbsp;MB · Hotels&nbsp;Licensing&nbsp;Board</sub> |
| [**National monuments**](https://data.gov.sg/datasets/d_b29c230ec6b609e29ed42f71ca9a8767/view) | Location and background of each monument.<br><sub>Latest · updated&nbsp;Apr&nbsp;2026 · GeoJSON&nbsp;0.1&nbsp;MB · NHB</sub> |
| [**Historic sites**](https://data.gov.sg/datasets/d_31e16b12809e66673e90d8b04fdee1b2/view) | Places marked for what happened there, with a description.<br><sub>Latest · updated&nbsp;Apr&nbsp;2026 · GeoJSON&nbsp;0.1&nbsp;MB · NHB</sub> |

<p align="right"><sub><a href="#the-list">Back to the sections</a></sub></p>

### Taxes, rates and the economy

| Dataset | What's inside |
|:--|:--|
| [**Interest rates, SORA included**](https://data.gov.sg/datasets/d_5fe5a4bb4a1ecc4d8a56a095832e2b24/view) | Month-end SORA, three-month compounded SORA and government bond yields.<br><sub>1988–⁠2026 · updated&nbsp;Dec&nbsp;2026 · CSV · SingStat</sub> |
| [**Stamp duty on private homes, to 2024**](https://data.gov.sg/datasets/d_38070327ca83c81887289a5c09d3c545/view) | Number of deals and amounts for buyer's, additional buyer's and seller's stamp duty.<br><sub>2011–⁠2024 · updated&nbsp;Sep&nbsp;2026 · CSV · IRAS</sub> |
| [**Stamp duty on private homes, from FY2025**](https://data.gov.sg/datasets/d_a64367a8ebd0c5b555d8ace97feef142/view) | Counted by stamping date and with residential land included, so don't join it straight onto the older table.<br><sub>FY2025 · updated&nbsp;Sep&nbsp;2026 · CSV · IRAS</sub> |
| [**Annual value by property type**](https://data.gov.sg/datasets/d_e96a2e27e7d3c35bb167068844ca0210/view) | Number of properties, annual value and property tax.<br><sub>2002–⁠2025 · updated&nbsp;Sep&nbsp;2026 · CSV · IRAS</sub> |
| [**Annual value of private homes**](https://data.gov.sg/datasets/d_774a81df45dca33112e59207e6dae1af/view) | Median by type of home. Annual value is the tax office's estimate of a year's rent.<br><sub>2010–⁠2025 · updated&nbsp;Sep&nbsp;2026 · CSV · IRAS</sub> |
| [**Annual value of HDB flats**](https://data.gov.sg/datasets/d_48143be392f1ed22f0700835212e5a60/view) | Median by flat type.<br><sub>2010–⁠2025 · updated&nbsp;Sep&nbsp;2026 · CSV · IRAS</sub> |
| [**GDP by industry**](https://data.gov.sg/datasets/d_9d1105cafc80c03d6273dcdeb5ad415a/view) | Construction and real estate each get their own line.<br><sub>1960–⁠2025 · updated&nbsp;Nov&nbsp;2026 · CSV · SingStat</sub> |

<p align="right"><sub><a href="#the-list">Back to the sections</a></sub></p>

<!-- /list -->

## Read a table without downloading it

The CSV tables can also be read straight from an API. No key, no sign-up. This prints five of the latest resales of 4-room flats in Queenstown:

```python
import json
from urllib.parse import urlencode
from urllib.request import urlopen

query = urlencode({
    "resource_id": "d_8b84c4ee58e3cfc0ece0d773c8ca6abc",  # from the dataset's page address
    "filters": json.dumps({"town": "QUEENSTOWN", "flat_type": "4 ROOM"}),
    "sort": "month desc",
    "limit": 5,
})
with urlopen("https://data.gov.sg/api/action/datastore_search?" + query) as reply:
    for sale in json.load(reply)["result"]["records"]:
        print(sale["month"], sale["block"], sale["street_name"], sale["resale_price"])
```

Without a key you get four calls every ten seconds. Map files don't work this way, so download those from their pages.

The chart below comes from two tables read like this. Both indices are set to 100 in the same quarter, so they can share an axis.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="images/prices-dark.svg">
    <img alt="Line chart of HDB resale prices and private home prices since 1990. Both indices are set to 100 in the first quarter of 2009." src="images/prices-light.svg" width="100%">
  </picture>
</p>

## Good data that isn't here

Some of the best sources live outside data.gov.sg. Most government sites ask for written permission before you link to them, so here are the names. A quick search will find them.

| Source | What you get |
|:--|:--|
| **URA API** | Private home sales and rental contracts from the last five years, developer sales and planning decisions. Free, but you need a key. |
| **REALIS** (URA) | Older sales and rentals, supply, vacancy and indices, all searchable in one place. Paid, by the day or by the year. |
| **OneMap** (SLA) | Address search, routing and population data on a map. You need an account. |
| **LTA DataMall** | Passenger numbers by bus stop, by station and between stations. You need a key. |
| **SingStat Table Builder** | About 2,800 official tables from 70 agencies. Free. |
| **INLIS** (SLA) | Who owns a property and what its title says. You pay for each search. |

## Licence and credit

Datasets on data.gov.sg come under the [Singapore Open Data Licence](https://data.gov.sg/open-data-licence). You can use them for almost anything, commercial work included, as long as you credit the source and link to the licence. Here's a line you can copy:

> Contains information from [dataset name] accessed on [date] from [agency], which is made available under the terms of the Singapore Open Data Licence version 1.0 (https://data.gov.sg/open-data-licence).

The names, sizes and dates in the tables come from the data.gov.sg catalogue. The pictures contain information from “Residential Units Under The Management Of Housing And Development Board, As At December, Annual”, “HDB Resale Price Index (1Q2009 = 100), Quarterly” and “Private Residential Property Price Index (Base Quarter 2009-Q1 = 100), Quarterly”, accessed on <!-- accessed -->22 December 2026<!-- /accessed --> from data.gov.sg, which is made available under the terms of the same licence.

The list itself is [CC BY 4.0](LICENSE). Share it, translate it or build on it, and say where it came from.

This is an independent project. No government agency runs it or endorses it, and nothing here is legal or investment advice.

## Something missing or out of date?

Open an issue with a link to the dataset, or change a row in [data/datasets.csv](data/datasets.csv) and send a pull request. [CONTRIBUTING.md](CONTRIBUTING.md) explains how.

If the list saves you an afternoon of searching, give it a star. It helps the next person find it.

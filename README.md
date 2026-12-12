Cherrapunjee, in the hills of north-east India, gets 11.2 metres of rain in an average year, more than any other of the nearly 6,000 weather stations in this collection of 1991-2020 climate normals; Abu Simbel in southern Egypt gets 0.3 millimetres. This dataset gives the average rainfall (precipitation, including snow as water) for each month and the year at 5,903 weather stations reported by the weather services of about 140 countries and territories, from the World Meteorological Organization's climate normals for 1991-2020.

## What stands out

- **The wettest places are monsoon hills and western Colombia.** Cherrapunjee averages 11,176 mm a year, nearly three quarters of it from June to September; next come stations in Colombia (El Carano in the Pacific lowlands of Chocó, 8,157 mm, and Samaná in the Andes of Caldas, 7,226 mm) and India's Western Ghats (Mahabaleshwar, 5,883 mm). 14 stations average 5,000 mm or more.
- **The driest are in the Sahara and the Atacama.** Abu Simbel (0.3 mm), Wadi Halfa in Sudan (0.6 mm) and Iquique in Chile (0.9 mm) see almost no rain; 41 stations average less than 25 mm a year.
- **A typical station gets about 740 mm a year**, the median across the 5,784 stations with an annual figure.

## Data

- `data/stations.csv`: one row per station: identifiers, name, country, WMO region, latitude, longitude, elevation, and the average precipitation for each month and the year, in millimetres.
- `data/wettest-and-driest.csv`: the 25 wettest and 25 driest stations by annual average.

## Method

Climate normals are 30-year averages, here for 1991-2020, computed by each national weather service to WMO's standard method and collected by WMO; this is NCEI's set limited to values based on at least 24 years of data (where a service did not say how many years it used, NCEI assumes 30). Missing values (-99.9 in the source) are left blank, as are three impossible coordinates (latitude -98.6) and 14 placeholder elevations (-9999 m and -876.5 m). Other location details are as reported and some are rough (Abu Simbel is given as 22°N, 31°E). The country is the one whose weather service reported the station, as WMO labels it: Kosrae and Pohnpei, in Micronesia, appear under United States, and Russia is split into Asia and Europe. Two rows whose country name contained an unquoted comma (Hong Kong, China; Macau, China) are repaired. Station names are as the services reported them, with underscores turned into spaces and all-capital names put in title case, so some run words together (AbuSimbel). Station identifiers are not unique across countries, so stations are identified by country, identifier and name together. The list covers the stations national services sent to WMO, not every rain gauge: Mawsynram, near Cherrapunjee and often called the wettest place on Earth, is not among them.

## Source and licence

World Meteorological Organization, Climatological Standard Normals for 1991-2020, as archived by NOAA's National Centers for Environmental Information ([accession 0253808](https://www.ncei.noaa.gov/products/wmo-climate-normals), version 5.5), file `wmo_normals_9120_PRCP_min24.csv`, retrieved 12 December 2026; it and NCEI's readme are in `archive/`.

Licence: NOAA's metadata for the accession gives public access and asks for a citation, with no licence; Data.gov lists it as CC0, and WMO's data policy exchanges core data without conditions while encouraging attribution. We offer this package under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) as our choice for our own work on it; the underlying values are reported facts. Cite as: WMO Member Nations (2023). WMO Climatological Standard Normals for 1991-2020. NOAA National Centers for Environmental Information, accession 0253808, version 5.5 (precipitation, at least 24 years). https://doi.org/10.25921/800j-vn07. Accessed 12 December 2026.

## Upkeep

Frozen snapshot: the next normals cover 2001-2030. `scripts/build.py` rebuilds the CSVs from the archived file.

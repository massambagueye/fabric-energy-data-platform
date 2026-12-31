# Data sources and contracts

The source datasets are French open data, not interchangeable views of the entire national energy system. Their grains and populations differ.

| Source | Source reference | Collected scope / grain |
|---|---|---|
| RTE éCO2mix | [RTE](https://www.rte-france.com/) · [ODRE open data portal](https://odre.opendatasoft.com/) | National electricity time series: timestamp and perimeter |
| GRDF | [Annual gas consumption by region and NAF](https://opendata.grdf.fr/explore/dataset/consommation-annuelle-de-gaz-par-region-et-code-naf/) | Region, year, customer category and economic activity; 2018–2025 observed |
| Enedis | [Open Data portal](https://data.enedis.fr/) · [Regional annual consumption and thermal sensitivity, 2011–2025](https://www.data.gouv.fr/datasets/consommation-et-thermosensibilite-delectricite-a-la-maille-region-de-2011-a-2025-par-secteur-dactivite) | Region, year, customer category and economic activity; uneven 2011–2025 coverage |
| Open-Meteo | [Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api) | Historical hourly weather for selected cities; 1–7 January 2025 observed |

References identify the relevant public datasets; exact request URLs, API response revision identifiers, request parameters, licenses and attribution terms must be recorded from the exported pipeline definitions/source metadata before reproducible deployment. Never commit credentials or tokens.

## RTE (éCO2mix)

- **Snapshot:** 768 timestamped rows; 672 in 2025 and 96 in 2026 (seven days in January 2025 plus a one-day test window in October 2026).
- **Actual measurements:** 384 records with non-null actual demand; each of the eight main generation fields also has 384 values. Actual observations use 30-minute spacing in the snapshot; source time rows and forecasts are available every 15 minutes.
- **Selected fields:** `date`, `date_heure`, `heure`, `perimetre`, `nature`, `consommation`, `prevision_j`, `prevision_j1`, `nucleaire`, `eolien`, `solaire`, `hydraulique`, `gaz`, `charbon`, `fioul`, `bioenergies`, physical/commercial exchanges and `taux_co2`.
- **Units:** power and exchange readings in MW; carbon intensity in gCO₂/kWh.
- **Cautions:** a null actual value is not a zero measurement; do not aggregate MW across time as energy. Do not add a technology total and its component series together. RTE covers a national perimeter, not the regional Enedis or GRDF footprint.

## GRDF

- **Snapshot:** 7,531 regional annual records; 12 regions observed in each year 2018–2025.
- **Fields:** consumption year, administrative region code/name, customer category, main sector, NAF section and division codes/labels, annual consumption (MWh), delivery-point count and suppressed IRIS count.
- **Grain:** year × region × customer category × main economic sector × NAF section/division (nullable activity detail).
- The dataset is subject to commercially sensitive data protection rules. Reported consumption and counts must be interpreted within the source's coverage.
- Region and NAF codes are strings, not numerical measures.

## Enedis

- **Snapshot:** 5,555 regional annual records; all 12 regions occur each year 2011–2025, but record counts and consumption differ dramatically before and after 2021.
- **Fields:** year, region code/name, consumer category, grand sector, NAF2 code, site count, total and mean electricity consumption (MWh), suppressed grids, temperature-sensitive and non-temperature-sensitive consumption, sensitivity gradients, degree-day and contextual housing/population data.
- **Grain:** year × region × source-defined category/sector/NAF2.
- Thermosensitive values in the current snapshot are available only for 12 residential (`RES`) records per year 2021–2025. A blank is not equivalent to zero.
- The published dataset describes the Enedis network and uses confidentiality rules; coverage is not equivalent to all electricity consumption in France. Its historical grain and disclosure rules change over time.

## Open-Meteo

- **Snapshot:** 9 source response rows representing 8 cities; 1,512 hourly rows before deduplication, 1,344 afterward.
- **Cities:** Bordeaux, Lille, Lyon, Marseille, Nantes, Paris, Strasbourg, Toulouse.
- **Coverage:** 168 hourly records for each city, 1–7 January 2025 in the queried data.
- **Fields and units:** `hourly.time`, `temperature_2m` (°C), `relative_humidity_2m` (% on 0–100 scale), `precipitation` (mm), `wind_speed_10m` (km/h); coordinates, elevation, timezone, UTC offset and units metadata.
- These are historical API weather values associated with model grid coordinates. Do not describe them as actual sensor/station observations without independent verification. Precipitation is accumulated within a location across time, not summed across cities.

## Source lineage and comparability

Keep provenance, source grain, unit, request window and source-specific classifications through transformations. GRDF/Enedis share regional and annual dimensions but activity classifications are not harmonized; they must not be joined to each other on source-specific NAF attributes without an explicit mapping. Validate geographic boundary consistency, coverage and potential overlapping aggregate levels before publication.

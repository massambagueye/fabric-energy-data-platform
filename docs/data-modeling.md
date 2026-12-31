# Gold dimensional model

## Modeling approach

The Gold Lakehouse `lh_energy_gold` uses Delta tables grouped into `dimensions` and `facts`. It is a fact constellation, with a snowflaked time hierarchy. Avoid comparing or joining facts directly at incompatible grains.

```mermaid
erDiagram
    dim_year ||--o{ dim_date : "year_key = year"
    dim_date ||--o{ fact_electricity_production : date_key
    dim_date ||--o{ fact_weather : date_key
    dim_city ||--o{ fact_weather : city_key
    dim_year ||--o{ fact_gas_consumption : year_key
    dim_region ||--o{ fact_gas_consumption : region_key
    dim_activity ||--o{ fact_gas_consumption : activity_key
    dim_year ||--o{ fact_electricity_consumption : year_key
    dim_region ||--o{ fact_electricity_consumption : region_key
    dim_activity ||--o{ fact_electricity_consumption : activity_key
```

## Dimensions

| Table | Grain / primary key | Selected business attributes | Snapshot |
|---|---|---|---|
| `dim_date` | One calendar day; `date_key` (integer YYYYMMDD) | Date, year, quarter, month number/name, week number, day, weekend flag | 5,844 dates; 2011-01-01–2026-12-31 |
| `dim_year` | One calendar year; `year_key` (integer year) | Year, start/end date, number of days, leap-year flag | 16 |
| `dim_region` | One shared region code; `region_key` (string) | Region code/name, GRDF name, Enedis name | 12 |
| `dim_city` | One configured city; `city_key` (normalized city identifier) | City name, latitude, longitude, elevation | 8 |
| `dim_activity` | One source-specific activity classification; `activity_key` (deterministic hash) | Source system, consumer category, sector, NAF section and division | Count to be recorded from export |

The region dimension reconciles source region codes and preserves each source label; display naming prefers the Enedis label when present. Treat historical boundary equivalence as unverified. Weather coordinates describe the API grid, not a weather station inventory.

### Activity key

The source-aware activity key is generated from a canonical serialized structure containing `source_system`, `consumer_category`, `sector`, `naf_section`, `naf_division`, preserving nulls. The implemented design uses SHA-256 over this structure, with JSON null-field omission disabled.

This prevents collisions between provider classifications and accommodates records with missing fine-grained NAF detail. The hash is a technical key rather than a cross-source industry taxonomy. The exact serialization and normalization are to be preserved when exporting the Gold notebooks.

## Fact tables

| Fact | Grain | Foreign keys | Rows |
|---|---|---|---:|
| `fact_electricity_production` | Observation timestamp and national perimeter | date_key | 768 |
| `fact_electricity_consumption` | Annual regional Enedis activity record | year_key, region_key, activity_key | 5,555 |
| `fact_gas_consumption` | Annual regional GRDF activity record | year_key, region_key, activity_key | 7,531 |
| `fact_weather` | Hourly city observation | date_key, city_key | 1,344 |
| **Total** | Across these facts | | **15,198** |

### Main business fields

| Fact | Fields | Aggregation guidance |
|---|---|---|
| Electricity production | `timestamp_utc`, `date_local`, `time_local`, `perimeter`, `data_status`, `has_actual_consumption`, `consumption_mw`, forecasts, `nuclear_mw`, `wind_mw`, `solar_mw`, `hydro_mw`, `gas_mw`, `coal_mw`, `oil_mw`, `bioenergy_mw`, exchange readings, `carbon_intensity_gco2_kwh` | Average/peak instantaneous power; derive energy only with known interval; carbon intensity is not additive |
| Electricity consumption | `electricity_consumption_mwh`, `site_count`, `average_consumption_mwh`, `temperature_sensitive_consumption_mwh`, `non_temperature_sensitive_consumption_mwh`, `temperature_sensitive_share`, sensitivity, climate-adjusted and contextual fields | Totals provisional until aggregate levels are verified; rates and population/housing context are non-additive; counts across years are not distinct sites |
| Gas consumption | `gas_consumption_mwh`, `delivery_point_count`, `suppressed_iris_count` | Annual regional aggregation only after granularity/overlap checks; delivery-point counts are not distinct across years |
| Weather | `timestamp_utc`, `temperature_c`, `relative_humidity_pct`, `precipitation_mm`, `wind_speed_kmh` | Means/min/max for temperature and wind; precipitation total per location and period |

Each fact retains source lineage. Full column-by-column schema export and field dictionary are still needed; this table highlights the business fields used by the current semantic model.

## Temporal dimensions

The annual facts have no daily dates, so relating their year to the repeated year column in the daily calendar would not provide a unique one-side key. `dim_year` gives one row per year and filters the annual facts directly. It also filters `dim_date[year]`, which then filters the RTE and weather facts.

A year slicer must use `dim_year` when filtering all four fact tables. A month/day slicer from `dim_date` only filters daily/intraday facts; it must not imply a monthly breakdown of annual energy data.

## Validation

Dimensions and facts were read back, duplicate keys were checked, and ten Gold relationship/anti-join validations passed in the development notebook. The semantic model then reproduced the fact counts, annual split, and geographic and activity-filter results documented in [data quality](data-quality.md). This does not establish source completeness or eliminate business-level overlapping aggregates.

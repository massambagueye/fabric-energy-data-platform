# Power BI semantic model

## Model configuration

The Gold Lakehouse semantic model `sm_energy_analytics` exposes five dimensions and four facts in Microsoft Fabric. Direct Lake was the selected design; record the actual storage mode/settings from the exported semantic model before reproducing the configuration.

The model has 10 active relationships, one on the dimension side and many on the fact/detail side, with single-direction filters. Assume referential integrity was intentionally left off during setup. Technical join keys and source-file columns have been hidden in the report field list, not removed from the model.

| One-side column | Many-side column |
|---|---|
| dim_date[date_key] | fact_electricity_production[date_key] |
| dim_date[date_key] | fact_weather[date_key] |
| dim_city[city_key] | fact_weather[city_key] |
| dim_year[year_key] | fact_gas_consumption[year_key] |
| dim_year[year_key] | fact_electricity_consumption[year_key] |
| dim_region[region_key] | fact_gas_consumption[region_key] |
| dim_region[region_key] | fact_electricity_consumption[region_key] |
| dim_activity[activity_key] | fact_gas_consumption[activity_key] |
| dim_activity[activity_key] | fact_electricity_consumption[activity_key] |
| dim_year[year_key] | dim_date[year] |

No direct fact-to-fact relationships. Do not add a second direct annual relationship to the intraday facts if it creates an alternative filter path.

## Measures and formatting

Created 36 measures in the fact tables: 7 weather, 17 RTE, 5 GRDF and 7 Enedis (including the residual generation share added during report design). See the [complete measure catalog and DAX expressions](../powerbi/measures.md).

- Energy and power: numerical, two decimal places, thousands separator.
- Record/site/delivery-point counts: integers, thousands separator.
- Temperature, wind, precipitation and carbon intensity: two decimals.
- Shares defined as ratios: format using `0.00%` (do not multiply by 100).
- Humidity stores a percentage on a 0–100 scale; format numerically, not as a fraction multiplied by 100.
- Delivery points and electricity sites require exactly one year selected; across years the current measures return blank rather than summing repeat entities.

The 36 measures are organized in display folders (see the [catalog](../powerbi/measures.md)). The report uses friendly visual labels while preserving DAX measure names. Raw numeric columns may remain visible for investigation, but use explicit DAX measures for report KPIs.

## Validated filter behavior

- Annual filtering from `dim_year` propagated to all four facts.
- City filtering gave 168 observations per city for all eight locations.
- Region filtering returned different GRDF and Enedis counts by region.
- The observed Enedis activity filters returned Enedis counts with GRDF blank; source-specific classifications prevent direct cross-source sector comparison.
- Counts matched the validated Gold facts. RTE showed 384 non-null values in all eight generation fields and 384 complete generation observations.
- Corrected thermal sensitivity returned 12 covered residential records per year, 2021–2025; the ratio uses the same covered records for numerator and denominator.

See [DAX validation scripts](../tests/README.md) to reproduce these controls.

## Report design principles

- RTE: show power and generation mix over the actual observation window; do not imply continuous national history.
- Region-level annual consumption: select a year using `dim_year`; emphasize the 2021–2025 consistent-volume window as provisional pending source reconciliation.
- Weather: city and time filters; label temperature, precipitation and wind units.
- Shared filters must respect natural grains. For example, city filters do not map to national RTE or annual regional facts; sector filters are source-specific.
- Label thermosensitive share as residential covered-record share in this snapshot.
- Add visible data scope/coverage notes and avoid interpreting correlation as causation.

The five-page report `rpt_energy_analytics` is implemented and documented in [report design](powerbi-report.md). Export the semantic model definition (including all relationship and measure properties) and actual report artifacts in a later milestone; screenshots and this catalog do not constitute a deployable model. DAX query tabs created in the web editor are temporary; versioned scripts are retained here.

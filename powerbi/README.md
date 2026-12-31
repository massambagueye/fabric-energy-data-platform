# Energy Analytics — Power BI report

The five-page report `rpt_energy_analytics` consumes the semantic model `sm_energy_analytics` in the Microsoft Fabric development workspace. It supports electricity and gas analytics, city-level weather analysis, and source coverage assessment. The underlying data remains in the Gold Lakehouse; the report uses explicit DAX measures, not independent data transformations.

**Report documentation milestone:** 31 December 2026. **Data snapshot:** development data validated on 30 December 2026. These are screenshots of saved report states supplied by the project owner. They are not live embeds, and the repository does not yet contain deployable report or semantic-model definitions.

## Report gallery

### 1. Executive Overview — 2025

Four headline indicators, generation mix, and a regional comparison of reported electricity and gas consumption.

![Executive Overview, 2025: demand, carbon intensity, regional consumption and generation mix](screenshots/01-executive-overview.webp)

### 2. Electricity & Energy Mix — 2025

Actual demand and total generation in MW, selected technology breakdown, and carbon intensity during the available RTE observation window.

![Electricity and Energy Mix, 1–7 January 2025](screenshots/02-electricity-energy-mix.webp)

### 3. Regional Consumption — 2024

Reported annual consumption, delivery-point and site counts, an independent 2021–2025 historical comparison, and residential thermal sensitivity by region.

![Regional Consumption, 2024 with the independent 2021–2025 trend](screenshots/03-regional-consumption.webp)

### 4. Weather Analytics — Nantes, 2025

City-level temperature, humidity, cumulative precipitation and average wind speed over the available hourly observations.

![Weather Analytics, Nantes, 1–7 January 2025](screenshots/04-weather-analytics.webp)

### 5. Data Quality & Coverage — full snapshot

Record counts across the four fact tables, annual availability, complete RTE generation observations and weather observations by city.

![Data Quality and Coverage, all available years](screenshots/05-data-quality-coverage.webp)

## Technical references

- [Report design, visual fields, filter interactions and interpretation](../docs/powerbi-report.md)
- [Semantic model and relationships](../docs/semantic-model.md)
- [36 DAX measures](measures.md)
- [Report-level validation record](../tests/report-validation.md)
- [Semantic-model DAX validation queries](../tests/README.md)
- [Known data and implementation limitations](../docs/limitations.md)

The annual consumption figures are reported source aggregates, pending source-level reconciliation. RTE and weather metrics describe observations in the available periods only. Do not treat a selected year as proof of full-year source coverage.

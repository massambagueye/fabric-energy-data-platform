# Power BI report design and configuration

## Scope and implementation

| Property | Configuration |
|---|---|
| Report | `rpt_energy_analytics` |
| Workspace | `ws-energy-dev` |
| Semantic model | `sm_energy_analytics` |
| Data | Four Gold fact tables, five dimensions |
| Business logic | 36 explicit DAX measures |
| Pages | Executive Overview, Electricity & Energy Mix, Regional Consumption, Weather Analytics, Data Quality & Coverage |
| Status | Report implemented; owner-reported testing completed; captured states reviewed on 31 December 2026 |
| Source control | Documentation, DAX queries and screenshots versioned; actual Fabric item definitions not exported |

The report uses a consistent navy header, neutral canvas and white KPI cards. Electricity is shown in blue, gas in teal, selected wind/solar/hydro in green, solar and residential thermal sensitivity in yellow, and residual generation in gray. Numeric KPI cards use their underlying units and exact counts are displayed without automatic abbreviation. Visual labels may be shorter than measure names. The report presents scope notes directly on each page.

## Page 1 — Executive Overview

![Executive Overview](../powerbi/screenshots/01-executive-overview.webp)

| Visual | Type | Field or measures |
|---|---|---|
| Average electricity demand (MW) | Card | `[Average Electricity Demand (MW)]` |
| Average carbon intensity (gCO2/kWh) | Card | `[Average Carbon Intensity (gCO2/kWh)]` |
| Reported gas consumption (GWh) | Card | `[Total Gas Consumption (GWh)]` |
| Reported electricity consumption (GWh) | Card | `[Total Electricity Consumption (GWh)]` |
| Electricity Generation Mix | Donut | `[Nuclear Share (%)]`, `[Wind Solar Hydro Share (%)]`, `[Other Generation Share (%)]` |
| Regional Energy Consumption | Grouped horizontal bars | `dim_region[region_name]` and the two GWh consumption measures |

**Filter:** single selected year from `dim_year[year]`. The captured selection is 2025. The common year slicer reaches annual facts directly and daily facts through the calendar relationship. Region selection should filter regional consumption, not be interpreted as a regional RTE production series; RTE is national.

The generation mix uses common complete observations of the eight primary production technologies. The residual category is not synonymous with fossil fuel generation (it includes bioenergy). Reported annual consumption and intraday-demand averages remain explicitly distinct.

## Page 2 — Electricity & Energy Mix

![Electricity and Energy Mix](../powerbi/screenshots/02-electricity-energy-mix.webp)

| Visual | Type | Field or measures |
|---|---|---|
| Average demand, peak demand, average generation, carbon intensity | Four cards | `[Average Electricity Demand (MW)]`, `[Peak Electricity Demand (MW)]`, `[Average Total Generation (MW)]`, `[Average Carbon Intensity (gCO2/kWh)]` |
| Daily Electricity Demand and Generation | Line | `dim_date[date]`; average demand and average total generation |
| Daily Generation by Selected Technologies | Grouped columns | `dim_date[date]`; average nuclear, wind, solar and hydro power (MW) |
| Daily Carbon Intensity | Line | `dim_date[date]`; average carbon intensity |

**Filter:** selected year from `dim_year[year]`; all visuals use that selection. The captured 2025 window is 1–7 January, not a continuous full-year series. Power is expressed in MW (never sum instantaneous readings as energy); the selected-technology chart is not a full generation mix. Carbon intensity is a mean of available readings, not an energy-weighted annual emissions metric.

## Page 3 — Regional Consumption (GRDF and Enedis)

![Regional Consumption](../powerbi/screenshots/03-regional-consumption.webp)

| Visual | Type | Field or measures |
|---|---|---|
| Reported gas and electricity consumption (GWh) | Two cards | The two GWh consumption measures |
| Gas delivery points, electricity sites | Two cards | `[Gas Delivery Points]`, `[Electricity Sites]` |
| Annual Energy Consumption Trends (2021–2025) | Line | `dim_year[year]`; reported gas and electricity consumption (GWh) |
| Consumption by Region | Grouped horizontal bars | `dim_region[region_name]`; the two GWh measures |
| Residential Thermal Sensitivity | Columns | `dim_region[region_name]`; `[Temperature Sensitive Share (%)]` |

**Filters and interactions:**

- Year slicer: `dim_year[year]` with a single selected value; the captured page uses 2024.
- The four cards, regional bars and thermal sensitivity chart respond to the year slicer.
- The historical trend intentionally ignores the year slicer. Set the slicer-to-trend interaction to **None**, and set visual-level filters `year >= 2021` AND `year <= 2025`.
- On the residential chart only, apply the visual-level filter `dim_activity[consumer_category] = "RES"`. Do not apply it to the whole page; it must not restrict total regional consumption.
- Delivery points and sites are meaningful only within one selected year. The measures avoid aggregating repeat entities across years.

Enedis data for 2011–2020 is materially sparser; the 2021–2025 interval is a provisional comparison window, not a guarantee of like-for-like coverage. Thermal sensitivity is limited to rows with both relevant consumption fields available (observed residential coverage). Reported annual totals and site counts require reconciliation of potential subtotal/detail overlaps before being considered definitive.

## Page 4 — Weather Analytics

![Weather Analytics](../powerbi/screenshots/04-weather-analytics.webp)

| Visual | Type | Field or measures |
|---|---|---|
| Average temperature, humidity, total precipitation, average wind speed | Four cards | `[Average Temperature (°C)]`, `[Average Humidity (%)]`, `[Total Precipitation (mm)]`, `[Average Wind Speed (km/h)]` |
| Daily Temperature Trends | Line | `dim_date[date]`; average, maximum and minimum temperature |
| Daily Precipitation | Columns | `dim_date[date]`; total precipitation |
| Daily Average Wind Speed | Line | `dim_date[date]`; average wind speed |

**Filters:** `dim_year[year]` and `dim_city[city_name]`, both affecting all visuals; city selection is single-select to prevent adding precipitation across locations. The screenshot selects Nantes and 2025.

The sample contains hourly Open-Meteo data for eight city-level locations over 1–7 January 2025. Averages include daytime and nighttime readings. Humidity is a numeric percentage on a 0–100 scale; precipitation sums are meaningful within the selected city and period only. No cause-and-effect relationship between weather and consumption is demonstrated.

## Page 5 — Data Quality & Coverage

![Data Quality and Coverage](../powerbi/screenshots/05-data-quality-coverage.webp)

| Visual | Type | Field or measures |
|---|---|---|
| Source record counts | Four cards | `[RTE Observations]`, `[GRDF Records]`, `[Enedis Records]`, `[Weather Observations]` |
| Annual Consumption Data Coverage | Line | `dim_year[year]`; GRDF and Enedis record counts |
| RTE Observation Coverage | Grouped columns | `dim_year[year]`; all RTE rows, actual demand observations, complete generation observations |
| Weather Observations by City | Horizontal bars | `dim_city[city_name]`; weather observations |

**Filter context:** full development snapshot, no page-level year slicer. The RTE chart shows the two populated annual periods (2025 and 2026) on a categorical year axis. The weather chart displays exact counts for all eight cities.

RTE observation measures overlap; do not stack the three counts or sum them. GRDF and Enedis record counts represent source-specific grains. A higher record count is not evidence of more energy consumption or greater real-world completeness.

## Interpretation and remaining work

The report visualizes available data as of the development snapshot, not the entire French energy market. Source completeness, historical comparability and annual aggregation-level overlap remain open. RTE and weather have short observation windows. For future snapshots, update report scope notes and the historical comparison window where justified; consider straight-line rather than smoothed interpolation for discrete daily/annual points. Re-run the [semantic validation queries](../tests/README.md) and [report checks](../tests/report-validation.md) after each structural change or ingestion refresh. For deployment, export the actual report and semantic model definitions and verify all fields, formats, filters and storage-mode settings from those definitions.

See [report gallery](../powerbi/README.md), [DAX measure catalog](../powerbi/measures.md) and [known limitations](limitations.md).

# DAX measure catalog

The development semantic model contains 36 explicit measures, defined in the fact tables below. These expressions transcribe the measures configured during the development walkthrough (including the corrected thermal sensitivity measure and residual generation share). They are not a TMDL export and are not an automatic deployment script. If the deployed model has newer changes, reconcile this catalog with its exported metadata.

Create or edit each measure separately in its home table. See [semantic model](../docs/semantic-model.md), [quality](../docs/data-quality.md) and [validation queries](../tests/README.md).

## Formatting

- Power and energy: numeric, 2 decimals and thousands separator.
- Counts (observations, records, sites, delivery points): integers with thousands separator.
- Humidity: numeric, 2 decimals, values on a 0–100 scale.
- Temperature, wind, precipitation and carbon intensity: numeric, 2 decimals.
- Shares (except humidity): custom percentage format `0.00%`, no multiplication by 100.

### Display folders

| Home table | Display folders (measure group) |
|---|---|
| `fact_weather` | Temperature; Weather Conditions; Data Quality |
| `fact_electricity_production` | Electricity Demand; Energy Generation; Energy Mix; Carbon Intensity; Data Quality |
| `fact_gas_consumption` | Gas Consumption; Delivery Points; Data Quality |
| `fact_electricity_consumption` | Electricity Consumption; Consumption Sites; Thermal Sensitivity; Data Quality |

Use the report's visual-level display units **None** for exact KPI card values and integer counts without automatic K/M abbreviation. Ratio values remain numeric and are formatted as percentages; hourly humidity remains numeric on the 0–100 scale.

Annual consumption sums are provisional until coverage and aggregate-level overlap are verified. No measure should be used outside its natural grain merely because DAX can evaluate it.

## Open-Meteo (7 measures)

Home table: `fact_weather`.

### Average Temperature (°C)

Mean of available temperature readings in °C.

```dax
Average Temperature (°C) =
AVERAGE(fact_weather[temperature_c])
```

### Minimum Temperature (°C)

Minimum recorded temperature.

```dax
Minimum Temperature (°C) =
MIN(fact_weather[temperature_c])
```

### Maximum Temperature (°C)

Maximum recorded temperature.

```dax
Maximum Temperature (°C) =
MAX(fact_weather[temperature_c])
```

### Average Humidity (%)

Numeric percentage on a 0–100 scale; do not apply percentage-multiplier formatting.

```dax
Average Humidity (%) =
AVERAGE(fact_weather[relative_humidity_pct])
```

### Total Precipitation (mm)

Use within one city and period; summing across cities has no meteorological interpretation.

```dax
Total Precipitation (mm) =
SUM(fact_weather[precipitation_mm])
```

### Average Wind Speed (km/h)

Mean available wind speed.

```dax
Average Wind Speed (km/h) =
AVERAGE(fact_weather[wind_speed_kmh])
```

### Weather Observations

Number of weather rows in the filter context.

```dax
Weather Observations =
COUNTROWS(fact_weather)
```

## RTE (17 measures)

Home table: `fact_electricity_production`.

### Average Electricity Demand (MW)

Mean available actual demand readings.

```dax
Average Electricity Demand (MW) =
AVERAGE(fact_electricity_production[consumption_mw])
```

### Peak Electricity Demand (MW)

Maximum actual demand in the selected window.

```dax
Peak Electricity Demand (MW) =
MAX(fact_electricity_production[consumption_mw])
```

### Minimum Electricity Demand (MW)

Minimum actual demand in the selected window.

```dax
Minimum Electricity Demand (MW) =
MIN(fact_electricity_production[consumption_mw])
```

### Average Nuclear Power (MW)

Mean available nuclear power.

```dax
Average Nuclear Power (MW) =
AVERAGE(fact_electricity_production[nuclear_mw])
```

### Average Wind Power (MW)

Mean available wind power.

```dax
Average Wind Power (MW) =
AVERAGE(fact_electricity_production[wind_mw])
```

### Average Solar Power (MW)

Mean available solar power.

```dax
Average Solar Power (MW) =
AVERAGE(fact_electricity_production[solar_mw])
```

### Average Hydro Power (MW)

Mean available hydraulic power.

```dax
Average Hydro Power (MW) =
AVERAGE(fact_electricity_production[hydro_mw])
```

### Average Total Generation (MW)

Row-level sum of eight primary generation fields followed by time average. Only valid as a comparable total if all technology fields use the same complete observations; the snapshot passes this check.

```dax
Average Total Generation (MW) =
AVERAGEX(
    fact_electricity_production,
    fact_electricity_production[nuclear_mw] +
    fact_electricity_production[wind_mw] +
    fact_electricity_production[solar_mw] +
    fact_electricity_production[hydro_mw] +
    fact_electricity_production[gas_mw] +
    fact_electricity_production[coal_mw] +
    fact_electricity_production[oil_mw] +
    fact_electricity_production[bioenergy_mw]
)
```

### Average Wind Solar Hydro Power (MW)

Mean combined power on available rows. Not a complete or strict renewable energy indicator.

```dax
Average Wind Solar Hydro Power (MW) =
AVERAGEX(
    fact_electricity_production,
    fact_electricity_production[wind_mw] +
    fact_electricity_production[solar_mw] +
    fact_electricity_production[hydro_mw]
)
```

### Wind Solar Hydro Share (%)

Ratio of averages on common complete observations; hydro may include pumped storage.

```dax
Wind Solar Hydro Share (%) =
DIVIDE([Average Wind Solar Hydro Power (MW)], [Average Total Generation (MW)])
```

### Nuclear Share (%)

Nuclear share of the eight primary technologies; common observation scope required.

```dax
Nuclear Share (%) =
DIVIDE([Average Nuclear Power (MW)], [Average Total Generation (MW)])
```

### Other Generation Share (%)

Residual share of the eight primary generation technologies after nuclear and wind/solar/hydro. In this snapshot, this represents gas, coal, oil and bioenergy combined. It is not a fossil-only category. Calculate it only when positive total generation is available and the underlying components have a comparable observation scope.

```dax
Other Generation Share (%) =
IF(
    [Average Total Generation (MW)] > 0,
    1 - [Nuclear Share (%)] - [Wind Solar Hydro Share (%)]
)
```

### Average Carbon Intensity (gCO2/kWh)

Unweighted mean of available carbon intensity readings, not an energy-weighted intensity.

```dax
Average Carbon Intensity (gCO2/kWh) =
AVERAGE(fact_electricity_production[carbon_intensity_gco2_kwh])
```

### RTE Observations

All time rows, including forecast-only time rows.

```dax
RTE Observations =
COUNTROWS(fact_electricity_production)
```

### Actual Demand Observations

Number of available actual demand readings.

```dax
Actual Demand Observations =
COUNT(fact_electricity_production[consumption_mw])
```

### Complete Generation Observations

Number of rows with all eight main generation fields present.

```dax
Complete Generation Observations =
COUNTROWS(
    FILTER(
        fact_electricity_production,
        NOT ISBLANK(fact_electricity_production[nuclear_mw]) &&
        NOT ISBLANK(fact_electricity_production[wind_mw]) &&
        NOT ISBLANK(fact_electricity_production[solar_mw]) &&
        NOT ISBLANK(fact_electricity_production[hydro_mw]) &&
        NOT ISBLANK(fact_electricity_production[gas_mw]) &&
        NOT ISBLANK(fact_electricity_production[coal_mw]) &&
        NOT ISBLANK(fact_electricity_production[oil_mw]) &&
        NOT ISBLANK(fact_electricity_production[bioenergy_mw])
    )
) + 0
```

### Estimated Electricity Demand (MWh)

Interval-based estimate: valid only with 30-minute actual readings; no extrapolation of missing time.

```dax
Estimated Electricity Demand (MWh) =
SUM(fact_electricity_production[consumption_mw]) * 0.5
```

## GRDF (5 measures)

Home table: `fact_gas_consumption`.

### Total Gas Consumption (MWh)

Sum of reported rows; pending aggregate-level overlap and coverage validation.

```dax
Total Gas Consumption (MWh) =
SUM(fact_gas_consumption[gas_consumption_mwh])
```

### Total Gas Consumption (GWh)

Unit conversion, not a scope expansion.

```dax
Total Gas Consumption (GWh) =
DIVIDE([Total Gas Consumption (MWh)], 1000)
```

### Gas Delivery Points

Only one year; not a distinct customer count across years.

```dax
Gas Delivery Points =
IF(
    HASONEVALUE(dim_year[year_key]),
    SUM(fact_gas_consumption[delivery_point_count])
)
```

### Average Gas Consumption per Delivery Point (MWh)

Ratio of reported totals for one year, subject to consistent numerator/denominator coverage.

```dax
Average Gas Consumption per Delivery Point (MWh) =
DIVIDE([Total Gas Consumption (MWh)], [Gas Delivery Points])
```

### GRDF Records

Record count in filter context.

```dax
GRDF Records =
COUNTROWS(fact_gas_consumption)
```

## Enedis (7 measures)

Home table: `fact_electricity_consumption`.

### Total Electricity Consumption (MWh)

Sum of reported rows; pending aggregate-level overlap and coverage validation.

```dax
Total Electricity Consumption (MWh) =
SUM(fact_electricity_consumption[electricity_consumption_mwh])
```

### Total Electricity Consumption (GWh)

Reported electricity consumption converted to GWh.

```dax
Total Electricity Consumption (GWh) =
DIVIDE([Total Electricity Consumption (MWh)], 1000)
```

### Electricity Sites

Reported sites for one selected year; not a distinct multi-year count.

```dax
Electricity Sites =
IF(
    HASONEVALUE(dim_year[year_key]),
    SUM(fact_electricity_consumption[site_count])
)
```

### Average Electricity Consumption per Site (MWh)

Ratio of reported totals for one year, subject to denominator coverage.

```dax
Average Electricity Consumption per Site (MWh) =
DIVIDE([Total Electricity Consumption (MWh)], [Electricity Sites])
```

### Temperature Sensitive Consumption (MWh)

Sum of available thermosensitive values only.

```dax
Temperature Sensitive Consumption (MWh) =
SUM(fact_electricity_consumption[temperature_sensitive_consumption_mwh])
```

### Temperature Sensitive Share (%)

Corrected measure: numerator and denominator share the covered set; observed only for residential rows in 2021–2025.

```dax
Temperature Sensitive Share (%) =
VAR CoveredRows =
    FILTER(
        fact_electricity_consumption,
        NOT ISBLANK(
            fact_electricity_consumption[temperature_sensitive_consumption_mwh]
        ) &&
        NOT ISBLANK(
            fact_electricity_consumption[electricity_consumption_mwh]
        )
    )
RETURN
    DIVIDE(
        SUMX(
            CoveredRows,
            fact_electricity_consumption[temperature_sensitive_consumption_mwh]
        ),
        SUMX(
            CoveredRows,
            fact_electricity_consumption[electricity_consumption_mwh]
        )
    )
```

### Enedis Records

Record count in filter context.

```dax
Enedis Records =
COUNTROWS(fact_electricity_consumption)
```


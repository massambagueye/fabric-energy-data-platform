# Power BI report validation record

**Date:** 31 December 2026  
**Target:** `rpt_energy_analytics` / `sm_energy_analytics` in the development workspace.  
**Evidence:** prior executed DAX validation, five owner-supplied final report screenshots, and the project owner's statement that the report was tested successfully. This record distinguishes observed screenshot values from live interaction tests. No independent live session, automated UI test runner or report-definition export was available for this review.

## 1. Captured-state reconciliation

| Page / context | Check | Evidence and outcome |
|---|---|---|
| Executive Overview, 2025 | Demand and carbon agree with RTE page | 62,374.40 MW and 20.35 gCO2/kWh on both screenshots; **match** |
| Executive Overview, 2025 | Annual reported consumption | Gas 218,878.73 GWh; electricity 320,226.46 GWh; **match validated 2025 snapshot** |
| Executive Overview, 2025 | Generation mix categories | Nuclear ~67.09%, wind/solar/hydro ~27.55%, other ~5.36%; rounded shares total 100.00%; **consistent** |
| Electricity & Energy Mix, 2025 | Peak and mean demand | Peak 73,294.00 MW exceeds mean 62,374.40 MW; average total generation 72,640.76 MW; **consistent** |
| Electricity & Energy Mix, 2025 | Date and unit labels | 1–7 January; demand and generation in MW, intensity in gCO2/kWh; selected generation technologies shown as grouped columns; **observed** |
| Regional Consumption, 2024 | Quantities and counts | 223,170.19 GWh gas; 316,622.30 GWh electricity; 11,061,743 gas delivery points; 39,061,007 electricity sites; **matches prior 2024 validation** |
| Regional Consumption, 2024 | Historical trend independent of year | Five annual points spanning 2021–2025 while year slicer displays 2024; **observed** |
| Regional Consumption, 2024 | Residential thermal sensitivity | Twelve regional bars with ratio labels (~16.96%–23.35%); visual-level RES filter set during walkthrough; **owner configured; screenshot consistent** |
| Weather, Nantes, 2025 | Temperature mean | 8.01 °C; matches prior city-level DAX validation; **match** |
| Weather, Nantes, 2025 | Other KPIs | Humidity 85.99%; precipitation 62.10 mm; wind 17.56 km/h; **observed**, not independently reconciled against source rows |
| Weather, Nantes, 2025 | Daily wind mean | Seven displayed daily means 22.41, 12.78, 12.87, 17.68, 24.19, 23.18, 9.80 km/h; mean 17.56 km/h; consistent with equal 24-hour days |
| Weather, Nantes, 2025 | Daily temperature shape | Daily minimum is below or equal to mean, which is below or equal to maximum in captured chart; **visually consistent** |
| Data Quality & Coverage | Four fact counts | 768 RTE, 7,531 GRDF, 5,555 Enedis, 1,344 weather; **match Gold/DAX snapshot** |
| Data Quality & Coverage | Weather per city | Eight bars of 168 = 1,344; **exact match** |
| Data Quality & Coverage | Annual RTE row availability | 672 RTE rows in 2025 and 96 in 2026; chart consistent with prior temporal validation. Actual-demand and complete-generation measures overlap; **consistent** |
| Data Quality & Coverage | Historical coverage | Abrupt increase in Enedis record coverage in 2021 is visible; GRDF appears only from 2018; **consistent with source snapshot** |

## 2. Repeatable functional regression checklist

The project owner reported successful testing. The specific cases below should be individually rerun and recorded in a live report after changes. Screenshot evidence confirms selected states, not every possible filter combination.

| Case | Expected result |
|---|---|
| Executive: select 2025 | Four headline KPIs match the 2025 source snapshot; mix sums to 100% within rounding |
| Electricity: select 2025, then another populated year | Cards and three daily visuals reflect only available observations in the selection; no claim of full annual coverage |
| Regional: select 2024 then 2025 | Cards and two regional charts update; historical trend stays at 2021–2025 |
| Regional: inspect visual-level Residential Thermal Sensitivity filter | RES is applied to that visual only; consumption totals are not filtered to RES |
| Regional: inspect annual card measures with no unique year | Gas delivery points and electricity sites return blank rather than summing across years |
| Weather: switch Nantes to Paris | Average temperature changes from 8.01 °C to 5.06 °C in the 2025 snapshot; daily charts and all KPIs follow the selected city |
| Weather: inspect city slicer | One city only; cumulative precipitation never sums across locations |
| No matching data | Quantity KPIs return blank where appropriate; counts can legitimately return zero, and no fabricated measurements appear |
| Interactions | City, region and activity filters respect semantic-model relationship scope; unrelated sources are not interpreted as filtered national estimates |
| Formatting | Cards display correct units and exact counts; humidity uses 0–100 scale; shares use ratio percentage formatting |

## 3. Semantic checks and limits

The [DAX validation suite](README.md) records the first nine checks exercised during model development. The proposed aggregation-level audit remains open. A supplementary check can verify the residual generation mix after report development:

```dax
EVALUATE
SUMMARIZECOLUMNS(
    dim_year[year],
    "Nuclear", [Nuclear Share (%)],
    "WindSolarHydro", [Wind Solar Hydro Share (%)],
    "Other", [Other Generation Share (%)],
    "MixTotal",
        IF(
            [Average Total Generation (MW)] > 0,
            [Nuclear Share (%)] +
            [Wind Solar Hydro Share (%)] +
            [Other Generation Share (%)]
        )
)
```

This supplementary query is provided for future regression testing; it has not been independently executed during the screenshot review. Check that populated positive-generation periods total 1 (100%) and that periods without generation do not produce a misleading 100%.

## 4. Conclusion

The five screenshots corroborate the implemented report and the principal prior snapshot checks. The analytics milestone is documented, not a production-readiness certification. Automation, source-level aggregate reconciliation, broader coverage, exact definition export and independent dynamic regression remain follow-up activities.

[Report gallery](../powerbi/README.md) · [Report configuration](../docs/powerbi-report.md) · [Limitations](../docs/limitations.md)

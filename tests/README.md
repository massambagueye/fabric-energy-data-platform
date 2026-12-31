# Semantic validation queries

These read-only DAX queries are versioned because query tabs created in the Power BI web editor are temporary. They target `sm_energy_analytics` and the 36 measures documented in the [measure catalog](../powerbi/measures.md).

## Run the checks

1. Open the semantic model in Fabric/Power BI and select **Write DAX queries**.
2. Create a query tab or select the query block to run.
3. Paste a script and run it without additional report filters. Scripts with multiple EVALUATE statements return multiple results.
4. Compare the output with the [recorded development evidence](../docs/data-quality.md). Investigate differences relative to the intended ingestion window. Counts may legitimately change after ingestion.
5. Record validation outcomes before publishing analytical reports. See the [report validation record](report-validation.md) for the separate, manual report-level checks and captured evidence.

## Suite

| Script | Purpose | Snapshot evidence |
|---|---|---|
| [01_record_counts.dax](dax/01_record_counts.dax) | Reconcile four facts and RTE actual/complete counts | 768, 7,531, 5,555, 1,344; both actual/complete = 384 |
| [02_temporal_validation.dax](dax/02_temporal_validation.dax) | Annual filter propagation | RTE 672 (2025), 96 (2026); weather 1,344 (2025) |
| [03_regional_validation.dax](dax/03_regional_validation.dax) | Regional facts by region | Twelve region codes observed; source record counts differ |
| [04_city_validation.dax](dax/04_city_validation.dax) | City/weather consistency | Eight cities, 168 hours each |
| [05_activity_validation.dax](dax/05_activity_validation.dax) | Source-specific activity filtering | Observed Enedis lines show GRDF blank |
| [06_rte_kpi_validation.dax](dax/06_rte_kpi_validation.dax) | Check completeness and business indicators | Eight non-null counts 384, plausible demand and mix |
| [07_consumption_kpi_validation.dax](dax/07_consumption_kpi_validation.dax) | Annual gas/electricity/thermal trends | Revealed sparse Enedis history |
| [08_historical_coverage.dax](dax/08_historical_coverage.dax) | Quantify year/region/thermal coverage | Enedis history uneven, 12 thermosensitive rows/year from 2021 |
| [09_thermosensitivity.dax](dax/09_thermosensitivity.dax) | Verify corrected thermal share and population | RES only, 12 rows/year, 2021–2025; shares ~15–23% |
| [10_aggregation_level_audit.dax](dax/10_aggregation_level_audit.dax) | Inspect source-specific granularity for 2025 | **New exploratory query; not executed yet** |

The first nine queries reproduce checks exercised during development. There is no automated runner or CI workflow at present. The last query is an additional proposed investigation, not a proof of non-overlapping source aggregates. Review the source contracts and reconcile totals before claiming comprehensive national coverage or production readiness.

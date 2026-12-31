# Orchestration and execution runbook

## Current state

Source-level data pipelines and two parent backfill pipelines have been built and exercised. The source-specific Silver notebooks and Gold notebooks were executed during development. A master end-to-end scheduler and operational alerting are not yet implemented.

## Dependency order

```mermaid
flowchart TD
    A[Ingest RTE / optional RTE backfill] --> S1[RTE Silver]
    B[Ingest GRDF] --> S2[GRDF Silver]
    C[Ingest Enedis] --> S3[Enedis Silver]
    D[Ingest weather / optional city backfill] --> S4[Weather Silver]
    S1 & S2 & S3 & S4 --> GD[nb_build_gold_dimensions]
    GD --> GF[nb_build_gold_facts]
    GF --> V[Validate Gold and semantic model]
    V --> R[Refresh / validate reports]
```

This diagram represents the dependency order to follow, not an already deployed master pipeline.

## Manual development runbook

1. Check capacity availability, source connection and parameter values; do not start an unnecessary additional Spark session.
2. Execute source ingestion (or the corresponding backfill parent) for the desired scope. Confirm successful activities and inspect raw output.
3. Run the four source-specific Silver notebooks. Inspect transformations and quality outcomes before proceeding.
4. Run `nb_build_gold_dimensions`, then `nb_build_gold_facts`. Confirm their validation results.
5. Confirm the semantic model reflects the intended Gold snapshot; if required, refresh model metadata/data according to its storage mode and actual Fabric settings. Execute the DAX validation scripts.
6. Use the validated semantic model for reports. Investigate discrepancies before publishing a final report.

A successful parent/child run is not proof that the expected rows were complete. Do not clear raw data or overwrite tables during recovery until rerun behavior is understood.

## Planned automation

- Separate backfill from incremental/daily operation; set explicit source-specific schedules and date windows.
- A master pipeline should orchestrate ingestion, notebook dependencies, quality gates and controlled model refresh.
- Add source-aware retry and timeout policy (respect API rate limits), deterministic rerun/write behavior, failure handling and persisted run metadata.
- Persist source, window, start/end timestamps, run ID, counts, quality status and failure details.
- Configure Monitoring Hub/alerts and an operational runbook; test capacity contention, API failures and partial reruns.
- Version the configuration and run the checks in a suitable environment during CI/CD.

No claim is made that incrementality, monitoring alerts or deployment pipelines are already operational.

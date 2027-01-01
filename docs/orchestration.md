# Orchestration and execution runbook

## 1. Current state

The master pipeline `pl_energy_master` is implemented in the development Fabric workspace and tested through the Bronze, Silver and Gold layers. It coordinates the source-specific ingestion pipelines and six Spark notebooks. A successful partial recovery and a subsequent successful pipeline run were observed on 1 January 2027.

The public, parameterized export is [pl_energy_master.json](../pipelines/orchestration/pl_energy_master.json). It is a deployment template: resolve the environment-specific placeholders using [fabric.env.example](../config/fabric.env.example) and the target Fabric items before deploying it.

The Enedis refresh is intentionally disabled by default for the current development configuration because the CSV export endpoint returned HTTP 404. Existing Bronze data is used in this mode. A successful run therefore does not imply that fresh Enedis data was downloaded.

## 2. Activity dependencies

```mermaid
flowchart LR
    subgraph Bronze["Bronze — concurrent ingestion"]
        R["Invoke_RTE_Backfill"]
        W["Invoke_Weather_Backfill"]
        G["Invoke_GRDF_Ingestion"]
        E{"Check_Enedis_Refresh"}
        ET["Invoke_Enedis_Refresh"]
        EF["Reuse existing Bronze files"]
        E -->|true| ET
        E -->|false| EF
    end
    subgraph Silver["Silver — sequential Spark notebooks"]
        SR["Transform_RTE_Silver"]
        SW["Transform_Weather_Silver"]
        SG["Transform_GRDF_Silver"]
        SE["Transform_Enedis_Silver"]
        SR --> SW --> SG --> SE
    end
    subgraph Gold["Gold — dimensional model"]
        GD["Build_Gold_Dimensions"]
        GF["Build_Gold_Facts"]
        GD --> GF
    end
    R --> SR
    W --> SW
    G --> SG
    ET --> SE
    EF --> SE
    SR --> GD
    SW --> GD
    SG --> GD
    SE --> GD
    GF -.-> V["Manual Gold and semantic model validation"]
```

The Enedis diagram shows the conditional branches conceptually. In Fabric, the False branch is empty; it does not contain a separate file-reuse activity. The success of the parent condition is a required dependency for `Transform_Enedis_Silver`.

The pipeline has ten top-level activities, twelve top-level success dependencies and one nested Enedis ingestion activity. The four Silver activities are deliberately chained to reduce Spark concurrency on the development trial capacity. Each also depends on the corresponding successful Bronze ingestion or Enedis refresh condition. Gold dimensions depend on all four Silver activities; Gold facts depend on Gold dimensions.

## 3. Execution parameters

| Parameter | Type | Default | Meaning |
| --- | --- | --- | --- |
| `start_date` | String | `2025-01-01` | Inclusive start date for the RTE and Open-Meteo backfills. |
| `end_date` | String | `2025-01-08` | Exclusive end date for these backfills. |
| `refresh_enedis` | Boolean | `false` | When true, invoke Enedis ingestion; otherwise use the existing Enedis Bronze files. |

The default period represents 1–7 January 2025. RTE and weather backfills receive the dates dynamically. GRDF and Enedis are annual regional snapshot sources; the backfill date parameters do not constrain their ingestion. The weather backfill receives an array of eight cities: Paris, Lyon, Marseille, Lille, Nantes, Bordeaux, Toulouse and Strasbourg.

### Source pipelines and notebooks

| Master activity | Target |
| --- | --- |
| `Invoke_RTE_Backfill` | `pl_backfill_rte` |
| `Invoke_Weather_Backfill` | `pl_backfill_weather` |
| `Invoke_GRDF_Ingestion` | `pl_ingest_grdf_bronze` |
| `Invoke_Enedis_Refresh` (True branch) | `pl_ingest_enedis_bronze` |
| `Transform_RTE_Silver` | `nb_rte_bronze_to_silver` |
| `Transform_Weather_Silver` | `nb_weather_bronze_to_silver` |
| `Transform_GRDF_Silver` | `nb_grdf_bronze_to_silver` |
| `Transform_Enedis_Silver` | `nb_enedis_bronze_to_silver` |
| `Build_Gold_Dimensions` | `nb_build_gold_dimensions` |
| `Build_Gold_Facts` | `nb_build_gold_facts` |

All Invoke Pipeline activities wait for the child pipeline to finish.

## 4. Reliability and failure handling

### Spark capacity contention

During the first orchestration tests, a notebook failed before creating its Livy session with `TooManyRequestsForCapacity` (HTTP 430). The weather notebook passed on an isolated execution. Serializing the Silver notebooks reduced concurrency but did not eliminate every capacity failure.

The final master configuration applies the following policy to all six notebook activities:

| Policy | Value |
| --- | --- |
| Maximum additional attempts | 3 |
| Retry interval | 180 seconds |
| Timeout (per configured activity policy) | 12 hours |

In a partial rerun, the Enedis Silver activity failed on its first attempt and completed successfully on a later automatic attempt. This demonstrates recovery from an observed transient failure, not a guarantee of unlimited Spark capacity.

### Enedis source availability

The Enedis ingestion encountered HTTP 404 from its CSV export endpoint. The direct export URL also returned 404 during troubleshooting. The cause of the upstream change was not conclusively established.

- Do not delete the previous Bronze data after an upstream failure.
- Use `refresh_enedis=false` only when a valid previous Enedis Bronze snapshot exists and its reuse is acceptable.
- Treat this as a controlled degraded mode. It is not a successful fresh Enedis ingestion or an automatic fallback after an error.
- Test the Enedis endpoint and standalone ingestion before setting `refresh_enedis=true` again. A failed refresh in True mode blocks downstream processing through success dependencies.

### Partial recovery

After reviewing the activity error in Monitoring Hub, a failed pipeline can be rerun from its failed activity. This avoids unnecessarily repeating successful ingestion and transformation activities.

A recovery run was successful on 1 January 2027; the previously successful Bronze, RTE Silver and weather Silver activities were skipped, while the remaining Silver and Gold work was completed. A later run also reported overall success.

## 5. Operations runbook

1. Confirm the target workspace, Lakehouse configuration, source connections, available Spark capacity, and the intended date window. Ensure a valid existing Enedis Bronze snapshot is available if refresh is disabled.
2. Open `pl_energy_master`, validate its definition, and launch a manual run with the intended parameters.
3. Inspect the activity results and logs in Monitoring Hub. Verify that every required source completed, and distinguish a skipped Enedis refresh from a fresh ingestion.
4. If a notebook fails with a capacity error, inspect active and queued jobs; allow the configured retry policy to work. Release only sessions or jobs that are no longer needed. If the run still fails, inspect the cause before retrying.
5. For a permanent source or transformation error, correct the cause before rerun. Where applicable, use a partial rerun from the failed activity.
6. Confirm completion of both Gold notebooks and execute the read-only validation queries below.
7. Confirm that the semantic model reflects the intended Gold snapshot; refresh if required by the actual model settings. Validate the Power BI reports and investigate any discrepancies.

Repeated backfills can write additional raw Bronze files; Silver and Gold notebooks may rebuild their tables. Do not equate stable output counts with byte-for-byte identical data or assume recovery is transactional across layers. Preserve raw snapshots and review write behavior before repeated runs.

## 6. Gold validation results

After successful orchestration and recovery, the Gold SQL analytics endpoint returned the following results on 1 January 2027:

| Source | Reference records | Records after orchestration | Duplicate business-key groups |
| --- | ---: | ---: | ---: |
| RTE | 768 | 768 | 0 |
| GRDF | 7,531 | 7,531 | 0 |
| Enedis | 5,555 | 5,555 | 0 |
| Open-Meteo | 1,344 | 1,344 | 0 |
| **Total** | **15,198** | **15,198** | **0** |

The test confirms stable row counts and unique business keys for this tested snapshot. It does not by itself prove full idempotence, exact equality of every measure, complete temporal coverage, or the freshness of Enedis data.

### Row counts

Run on the SQL analytics endpoint for `lh_energy_gold`:

```sql
SELECT 'RTE' AS source, COUNT(*) AS records
FROM facts.fact_electricity_production
UNION ALL
SELECT 'GRDF', COUNT(*)
FROM facts.fact_gas_consumption
UNION ALL
SELECT 'Enedis', COUNT(*)
FROM facts.fact_electricity_consumption
UNION ALL
SELECT 'Open-Meteo', COUNT(*)
FROM facts.fact_weather;
```

### Duplicate detection

```sql
SELECT 'RTE' AS source, COUNT(*) AS duplicate_keys
FROM (
    SELECT perimeter, timestamp_utc
    FROM facts.fact_electricity_production
    GROUP BY perimeter, timestamp_utc
    HAVING COUNT(*) > 1
) AS d
UNION ALL
SELECT 'GRDF', COUNT(*)
FROM (
    SELECT year_key, region_key, activity_key
    FROM facts.fact_gas_consumption
    GROUP BY year_key, region_key, activity_key
    HAVING COUNT(*) > 1
) AS d
UNION ALL
SELECT 'Enedis', COUNT(*)
FROM (
    SELECT year_key, region_key, activity_key
    FROM facts.fact_electricity_consumption
    GROUP BY year_key, region_key, activity_key
    HAVING COUNT(*) > 1
) AS d
UNION ALL
SELECT 'Open-Meteo', COUNT(*)
FROM (
    SELECT city_key, timestamp_utc
    FROM facts.fact_weather
    GROUP BY city_key, timestamp_utc
    HAVING COUNT(*) > 1
) AS d;
```

## 7. Deployment and remaining work

The exported template contains environment variable placeholders for workspace, pipeline, connection, notebook and export-author object IDs. These are resolved to the target environment during deployment, not stored as real IDs in the public configuration. Do not commit credentials, secrets or actual production configuration. The template is not a directly importable deployment payload with unresolved placeholders.

The following capabilities are still planned or require further validation:

- Separate scheduled incremental operation from historical backfill and define source-specific refresh policies.
- Restore and test fresh Enedis ingestion.
- Automate operational metrics, explicit freshness reporting, source-aware alerts, quality checks and semantic-model refresh.
- Extend validation to reconcile source coverage and compare business measures across reruns.
- Implement CI/CD with environment-specific resource resolution, validation and controlled deployment.

The development master orchestration, manual recovery and retry behavior have been tested. Automated schedules, operational alerts, fully incremental ingestion and automated deployment are not claimed to be operational.

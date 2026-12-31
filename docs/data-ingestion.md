# Bronze ingestion

## Objective

Use Fabric Data Factory pipelines to acquire source-specific raw data into `lh_energy_bronze`. Preserve source files for replay and downstream schema validation. The current implementation is exercised in `ws-energy-dev`; exact artifact JSON and connection configuration will be captured when Fabric Git integration/export is configured.

## Implemented pipelines

| Pipeline | Responsibility | Observed status |
|---|---|---|
| `pl_ingest_rte_bronze` | Acquire electricity observations for a date interval | Validated and executed; daily ingestion invoked by backfill |
| `pl_backfill_rte` | ForEach day, invoke RTE ingestion | Iterations completed in tested run |
| `pl_ingest_grdf_bronze` | Land annual gas source snapshot | Raw files available; downstream processing validated |
| `pl_ingest_enedis_bronze` | Land annual electricity source snapshot | Raw files available; downstream processing validated |
| `pl_ingest_weather_bronze` | Land historical weather response for a city and interval | Executed and invoked by weather parent |
| `pl_backfill_weather` | ForEach configured city, invoke weather ingestion | Eight city iterations tested successfully |

## RTE date-window backfill

The child exposes string parameters `start_date` and `end_date` (date format `yyyy-MM-dd`). The parent contains `foreach_day` and `invoke_daily_ingestion`. It passes a day window dynamically using the iteration index (zero-based integer) and the parent start date:

```text
start_date: @addDays(pipeline().parameters.start_date, item(), 'yyyy-MM-dd')
end_date:   @addDays(pipeline().parameters.start_date, add(item(), 1), 'yyyy-MM-dd')
```

Ensure the parent parameters exist before evaluating these expressions. The actual ForEach items/count expression and source API interval boundary semantics must be checked in the exported parent/child definitions. A start-inclusive, end-exclusive daily range is the intended design, but the upstream API query must enforce it. Wait for the invoked child to complete; sequential operation was observed in the test. The Fabric pipelines connection is separate from the source HTTP connection.

## Weather city backfill

Parent pipeline parameters:

| Parameter | Type | Example |
|---|---|---|
| `start_date` | String | `2025-01-01` |
| `end_date` | String | `2025-01-08` |
| `locations` | Array of objects | See sample below |

Illustrative location object (configured values must be checked against the real pipeline):

```json
[
  {"city": "paris", "latitude": "48.8566", "longitude": "2.3522"}
]
```

`foreach_city` iterates the configured array using `@pipeline().parameters.locations`. The inner activity `invoke_weather_ingestion` calls the source pipeline with:

| Child parameter | Parent expression |
|---|---|
| `city` | `@item().city` |
| `latitude` | `@item().latitude` |
| `longitude` | `@item().longitude` |
| `start_date` | `@pipeline().parameters.start_date` |
| `end_date` | `@pipeline().parameters.end_date` |

The coordinates are strings in the configured child parameters. The tested result is eight cities with 168 hourly observations apiece after deduplication. Reconcile this actual seven-day output with the child API's end-date semantics before changing date expressions; do not assume the provider uses an exclusive endpoint.

## Raw storage and formats

RTE and weather records are read as JSON-compatible structured data in downstream notebooks; GRDF/Enedis are structured tabular snapshots. Source acquisition may use binary copy when preserving the raw response. Inspect source format and encoding explicitly in the actual pipeline JSON; the full raw path/filename convention has not yet been exported. The demonstrated GRDF Bronze folder is `Files/grdf/gas_consumption`.

## Execution checklist

1. Check source connection and relative URL against the source contract.
2. Validate pipeline configuration and parameters.
3. Run a small date/city window or source snapshot.
4. Inspect raw files and schema in the Bronze Lakehouse.
5. Compare file/window metadata and row counts with the expected extraction scope. Check provider pagination/export completeness.
6. Execute the Silver notebook and inspect quality checks before using Gold.

## Follow-up

Add persisted ingestion audit metadata (source, window, filename, run ID and row counts), documented retries, deterministic partition/file naming and idempotent reruns. A successful pipeline invocation alone does not establish source completeness or correct pagination. Avoid deleting raw inputs or overwriting data without verifying the rerun design.

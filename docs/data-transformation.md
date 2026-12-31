# Silver and Gold processing

## Processing pattern

Source-specific PySpark notebooks run in Fabric against the Bronze Lakehouse and write schema-enabled Silver Delta tables. The Gold notebooks then read those tables and build a dimensional product. Notebook descriptions and code comments use English. The executed notebook files are currently in the Fabric workspace, not yet in GitHub; treat this guide as a description of observed behavior, not a byte-for-byte export.

Typical sequence:

1. Initialize PySpark functions, types and window utilities; set the Spark session timezone to UTC.
2. Resolve the Bronze file path and inspect raw schema, counts and source provenance.
3. Flatten structured source data where needed; normalize names, codes and numeric/date/timestamp types.
4. Check required fields, valid values, grain and duplicates before writing.
5. Write the Silver Delta table in its intended schema.
6. Read back the target and validate record counts and uniqueness.

Do not infer that the current load mode is an incremental MERGE or supports safe concurrent writes: inspect notebook definitions and test reruns before claiming that capability.

## Source-specific processing

### RTE — `nb_rte_bronze_to_silver`

Target: `lh_energy_silver.rte.eco2mix`.

Flatten source records into a tabular time series and preserve provenance. The source schema includes date/time and perimeter, generation by main and subsidiary technology, forecasts, consumption, pumped storage, exchanges and carbon intensity.

- Interpret `date_heure` as a timestamp; normalize time consistently in UTC.
- Keep power values numerically typed and retain nulls for unavailable actual readings.
- Check timestamp and perimeter keys: snapshot had 768 rows and no null timestamp or perimeter.
- Preserve the original generation breakdown; avoid summing main totals with sub-filières.
- Silver snapshot: 768 rows; 38 reported columns during initial profiling.

### GRDF — `nb_grdf_bronze_to_silver`

Target: `lh_energy_silver.grdf.gas_consumption`.

Cast consumption year to a numeric year, preserve geographic and NAF codes as strings, and retain consumption/delivery/suppression measures in appropriate numeric types. Retain source filename.

The initial proposed key was year, region, customer category, NAF section and NAF division. It produced 192 duplicate **key groups**. Adding the main economic sector resolved the collisions to zero. This was a grain correction, not an instruction to delete duplicate records. The 7,531 rows were preserved; no null year, region, category or consumption and no negative consumption were observed.

### Enedis — `nb_enedis_bronze_to_silver`

Target: `lh_energy_silver.enedis.electricity_consumption`.

The initial extract contained 5,555 rows and 39 columns. Most source values were strings; cast the year to integer, site and suppression counts to long, and consumption, sensitivity, degree-day and contextual numerical fields to decimal-capable numeric types. Preserve codes such as `code_region`, category, grand sector and NAF2 as strings. Preserve source-specific sector labels/code semantics.

The business grain includes year, region, consumer category, main sector and NAF2; null activity detail is possible. Keep unavailable thermal values as null. Do not aggregate non-additive fields (averages, rates, contextual population/housing values or sensitivity gradients) indiscriminately.

### Open-Meteo — `nb_weather_bronze_to_silver`

Target: `lh_energy_silver.weather.historical`.

Source JSON has an `hourly` struct containing arrays for time, temperature, humidity, precipitation and wind. Flatten aligned arrays together by array position rather than independently exploding them (which would create a Cartesian product). Extract the city identity from the observed source context/file naming; retain grid coordinates and provenance. Normalize time to UTC before creating the city/timestamp key.

| Stage | Rows |
|---|---:|
| Parsed source response objects | 9 |
| Hourly rows expected and observed after flattening | 1,512 |
| Repeated business key groups | 168 (Lyon) |
| Rows after deduplication | 1,344 |
| Remaining duplicate keys | 0 |

The final result has eight cities with 168 hourly rows each. For future reruns, explicitly resolve conflicting observations for the same key with a deterministic source-selection rule instead of relying on order-dependent duplicate removal.

## Gold construction

| Notebook | Responsibility |
|---|---|
| `nb_build_gold_dimensions` | Generate date/year, reconcile regional codes, construct city and source-specific activity dimensions |
| `nb_build_gold_facts` | Map Silver rows to dimensional keys, rename business measures, validate relationships and fact counts |

The development runs reported successful dimension, fact and relationship validation. See [modeling](data-modeling.md) and [quality evidence](data-quality.md) for the actual grain, key rules and snapshot counts.

## Operational gaps

- Export the notebook source and exact dependency/runtime configuration into the repository.
- Document schema evolution, deterministic conflict rules and null-casting failures.
- Define and test incremental processing, overwrite versus MERGE behavior, replay and late-arriving records.
- Add automated assertions and persisted validation results at pipeline boundaries.

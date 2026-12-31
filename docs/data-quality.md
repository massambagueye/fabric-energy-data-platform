# Data quality and validation evidence

Snapshot validated on 30 December 2026 in the development Fabric workspace. Counts below describe the observed data, not ongoing service-level guarantees. The [DAX validation suite](../tests/README.md) contains reproducible semantic checks.

## Quality gates

| Gate | Objective | Current evidence |
|---|---|---|
| Source profiling | Inspect counts, schema and raw representation | Source schemas and counts inspected |
| Required fields and typed values | Detect null keys and invalid numeric values | RTE timestamp/perimeter and GRDF required field checks passed |
| Business key uniqueness | Identify duplicate groups at correct grain | GRDF refined key; weather duplicate group resolved |
| Referential integrity | Validate fact foreign keys against dimensions | All ten relationship checks passed in Gold notebook |
| Layer reconciliation | Match semantic fact counts to Gold | Four count checks matched |
| Filter propagation | Verify dimensions filter correct facts | Temporal/geographic checks and observed activity behavior |
| Business metrics | Check units, ranges, common coverage and denominators | RTE generation completeness passed; thermal share corrected |
| Source completeness and aggregation semantics | Validate records against published source and rule out overlapping subtotal/detail levels | **Open** |

## Record counts

| Fact | Expected snapshot | Semantic observed |
|---|---:|---:|
| RTE electricity production | 768 | 768 |
| GRDF gas consumption | 7,531 | 7,531 |
| Enedis electricity consumption | 5,555 | 5,555 |
| Open-Meteo weather | 1,344 | 1,344 |
| Total | 15,198 | 15,198 |

Gold notebook messages reported successful dimension, fact and relationship validation.

## Data quality incidents and resolutions

### GRDF: apparent duplicates caused by an incomplete business key

The original grain omitted the main activity sector; 192 key groups repeated. Including the sector reduced duplicate key groups to zero, preserving all 7,531 rows. No null year, region, category or consumption and no negative consumption were observed. Key uniqueness alone is not proof that subtotals and detailed rows are disjoint.

### Open-Meteo: repeated city/timestamp observations

Nine raw responses yielded 1,512 flattened hourly rows. The Lyon source appeared twice; 168 repeated (city, UTC timestamp) key groups were identified. Deduplication produced 1,344 rows and no duplicate keys. Each of the eight cities has 168 hours.

### RTE: availability and unit consistency

768 time rows contain 384 actual demand observations. The eight principal generation fields each have 384 non-null values, and 384 rows have all eight values together. The same complete observation set is therefore available for the snapshot generation mix. Forecast-only rows are not counted as actual demand observations.

Observed model outputs (rounded as displayed in the DAX result):

| Indicator | Result |
|---|---:|
| Average electricity demand | 61,089.87 MW |
| Peak demand | 73,294 MW |
| Average total generation | 71,222.43 MW |
| Nuclear share | ~67% |
| Wind, solar and hydro share | ~27% |
| Average carbon intensity | 21.87 gCO₂/kWh |
| Estimated electricity demand over covered intervals | 11,729,255 MWh |

The estimate assumes a constant 30-minute interval for actual readings; the carbon intensity is an unweighted mean of available values. All are limited to the collected windows, not a complete annual national series.

### Enedis: historical coverage is uneven

| Year | GRDF records | Enedis records | Enedis regions | Enedis thermosensitive records |
|---|---:|---:|---:|---:|
| 2011 | — | 12 | 12 | — |
| 2012 | — | 12 | 12 | — |
| 2013 | — | 12 | 12 | — |
| 2014 | — | 12 | 12 | — |
| 2015 | — | 12 | 12 | — |
| 2016 | — | 12 | 12 | — |
| 2017 | — | 12 | 12 | — |
| 2018 | 933 | 26 | 12 | — |
| 2019 | 933 | 25 | 12 | — |
| 2020 | 943 | 24 | 12 | — |
| 2021 | 948 | 1,087 | 12 | 12 |
| 2022 | 949 | 1,079 | 12 | 12 |
| 2023 | 945 | 1,080 | 12 | 12 |
| 2024 | 941 | 1,077 | 12 | 12 |
| 2025 | 939 | 1,073 | 12 | 12 |
| **Total** | **7,531** | **5,555** | | **60** |

A dash indicates no observed value for the relevant scope. GRDF had 12 regions for each year with records (2018–2025). Enedis region count is 12 even in years with very few source records; geographic presence alone does not establish coverage.

The annual Enedis reported consumption was 17.43 GWh in 2017, 8,344.87 GWh in 2018 and 345,520.66 GWh in 2021. These discontinuities cannot be treated as true consumption growth without investigating the source's coverage, extraction and disclosure rules.

**Decision:** retain all historic records in OneLake; prioritize 2021–2025 for provisional comparisons of GRDF/Enedis because observed volume is more stable. Reconcile with source exports before final publication. No data has been fabricated or imputed to fill historical gaps.

### Enedis: thermosensitive denominator correction

Only 12 records per year from 2021–2025 have available thermosensitive consumption values, all in category `RES` (residential). The original percentage divided by all electricity consumption, including rows lacking thermosensitive data; this understated the covered-population ratio.

The corrected measure filters to records where both thermosensitive and total consumption are available, then divides the sum of thermosensitive consumption by the sum of total consumption on that same set.

| Year | Covered records | Consumer category | Corrected share (approx.) |
|---|---:|---|---:|
| 2021 | 12 | RES | 23% |
| 2022 | 12 | RES | 15% |
| 2023 | 12 | RES | 21% |
| 2024 | 12 | RES | 20% |
| 2025 | 12 | RES | 20% |

These approximate results are rounded from the displayed DAX validation. They do not represent the thermosensitive share of all Enedis consumers. The [measure catalog](../powerbi/measures.md) records the correction.

## Remaining checks before final publication

1. Reconcile Bronze extraction with source exports, including filters, pagination, date boundaries and release/version.
2. Investigate sparse Enedis years and document comparable populations; confirm region definitions across time.
3. Review potential overlap between NAF detail rows, main-sector and category aggregate rows for both annual facts; compare against authoritative reported totals where applicable.
4. Confirm deterministic handling of conflicting duplicate inputs and rerun idempotency.
5. For future RTE ingestion, automatically validate actual-measurement frequency, timestamps, completeness and units. Do not extrapolate missing intervals.
6. Establish automated checks, persisted audit records, error handling and alerting. The scripts here were manually exercised against the recorded snapshot, not automatically executed by CI.

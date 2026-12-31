# Known limitations and interpretation

This page records active limitations rather than claiming production readiness (development data snapshot: 30 December 2026; report documentation: 31 December 2026).

| Limitation | Impact | Mitigation / follow-up |
|---|---|---|
| Uneven Enedis history (2011–2020) | Historical consumption trends may reflect coverage and dataset rules rather than demand | Keep raw history; use 2021–2025 provisionally and reconcile with the source |
| Source scope and confidentiality | GRDF/Enedis totals cover reported network data, not necessarily all French gas/electricity usage | Label source and period; validate coverage; avoid national completeness claims |
| Annual aggregation levels not fully reconciled | Category/sector/NAF subtotal overlap could double count consumption or sites | Inspect source documentation and detail/aggregate flags, validate against published totals |
| Provider-specific activity classification | Direct GRDF versus Enedis sector comparison can be misleading | Maintain source-specific keys; build and validate an explicit harmonized taxonomy before comparisons |
| Geographic history | Shared region codes do not prove equivalent historical boundaries | Validate changes and add effective dating if necessary |
| Limited RTE sample | 768 time records across two collection windows, 384 actual readings; not a continuous annual series | Show available windows and avoid annual extrapolation |
| Power versus energy | Direct sum of instantaneous MW is not MWh | Derive interval-weighted estimates only with verified measurement cadence; validate missing intervals |
| Generation mix and carbon | Current wind/solar/hydro proxy may include pumped-storage hydro; bioenergy is not fully classified; carbon is an unweighted mean | Label precise technologies; confirm renewable definitions and weighted carbon method before reporting them |
| Thermosensitive coverage | 12 residential records/year, 2021–2025; unavailable for other observed categories | Use the corrected covered-record share and report its denominator scope |
| Weather scope | Eight API-grid locations, seven days; not a nationwide station network | Analyze per city/time; avoid summing precipitation across locations |
| Time grain | Annual facts cannot be disaggregated to days or months | Use the annual dimension for cross-source comparisons, daily calendar for intraday sources |
| Current deployment | Fabric definitions, exact connections and environment mapping not exported to Git | Export definitions; parameterize paths/settings; document a repeatable deployment |
| Current operations | End-to-end scheduling, CI/CD, alerting, incremental merge/idempotency and production sizing not established | Implement and test before claiming operational readiness |

Source corrections and new ingestion runs may change these findings. Snapshot tests validate transformation consistency, not all source quality or business semantics. See [quality evidence](data-quality.md), [sources](data-sources.md) and [report-specific limitations](powerbi-report.md#interpretation-and-remaining-work).

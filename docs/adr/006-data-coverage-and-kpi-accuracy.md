# ADR-006: Explicit coverage and consistent KPI denominators

**Status:** Adopted; source-level reconciliation is ongoing.

## Context
Enedis historical coverage is sparse before 2021, and thermosensitive values in the snapshot cover only 12 residential records/year for 2021–2025. RTE combines 15-minute forecast rows with 30-minute actual readings.

## Decision
Retain all historical records; prefer 2021–2025 for provisional annual comparisons, pending coverage validation. Restrict thermal-sensitivity numerator and denominator to the same covered records. Use averages/peaks for power and a clearly labeled interval-based estimate for energy. Use the exact wind/solar/hydro label rather than a blanket renewable share.

## Alternatives
Treat blanks as zero, sum power readings across time, or divide a partial numerator by a total from an unmatched population. These approaches can materially misrepresent metrics.

## Consequences
Reports must disclose coverage and use safe slicers. Source completeness, overlapping annual aggregate levels, available intervals and common mix samples require ongoing checks. Missing data is not imputed merely to make a chart look complete.

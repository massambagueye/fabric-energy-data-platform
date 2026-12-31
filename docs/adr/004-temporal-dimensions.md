# ADR-004: Separate annual and daily time dimensions

**Status:** Implemented in development.

## Context
GRDF/Enedis facts have annual grain, while RTE and weather have intraday timestamps. A daily calendar contains repeating years and cannot serve as a unique annual relationship key on its year column.

## Decision
Use `dim_year` (one row per year) and `dim_date` (one row per day). Connect the year dimension to the annual facts and to the daily calendar, then link the daily calendar to the intraday facts.

## Alternatives
A single date dimension using representative annual dates would impose a fictitious day on annual facts; a many-to-many link on year would undermine clear filter semantics.

## Consequences
One year slicer can filter all facts. Month/day filters apply only to intraday facts; the model must not pretend to provide a monthly breakdown of annual totals. The calendar hierarchy has a snowflake relationship.

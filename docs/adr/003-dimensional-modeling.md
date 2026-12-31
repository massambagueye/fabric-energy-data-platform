# ADR-003: Fact constellation with source-aware activity keys

**Status:** Implemented in development.

## Context
National electricity time series, annual regional gas/electricity statistics and hourly weather have distinct business grains. Provider activity classifications are not interchangeable.

## Decision
Create four fact tables with shared time/region dimensions where meaningful, a city dimension for weather, and a source-aware deterministically hashed activity dimension for annual facts. Keep single-direction one-to-many filters. Do not join facts directly.

## Alternatives
A single wide table or direct fact joins. These risk multiplying rows, inventing daily detail for annual data or associating national power with individual regions/cities without evidence.

## Consequences
Explicit grains and filters reduce ambiguous joins. Cross-source regional/year analysis is possible within comparable covered populations. Cross-source sector analysis requires a separately validated harmonization mapping; aggregate-level overlap remains a source-quality issue.

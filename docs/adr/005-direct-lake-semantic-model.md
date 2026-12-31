# ADR-005: Direct Lake semantic serving design

**Status:** Selected during development; verify the deployed storage mode from model metadata.

## Context
Curated Delta tables already reside in OneLake and Power BI must expose common relationships and measures without reproducing all transformations in reports.

## Decision
Build the semantic model directly from Gold Lakehouse tables, using the Direct Lake design where suitable. Centralize relationships, DAX calculations and formatting.

## Alternatives
Import or DirectQuery may be appropriate for other workloads with different capacity, source or governance constraints.

## Consequences
The design avoids introducing a separate transformation layer inside report visuals. Direct Lake behavior and capacity constraints must be checked against the actual deployed configuration. Export the semantic model to verify mode, refresh behavior and reproducibility. No performance benchmark is claimed.

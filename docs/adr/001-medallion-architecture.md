# ADR-001: Medallion Lakehouse architecture

**Status:** Implemented in development.

## Context
Four external sources have different formats, schedules, grains and potential quality issues. Mixing acquisition, cleaning and business modeling in one step would impede replay and diagnosis.

## Decision
Use three OneLake Lakehouses (Bronze, Silver and Gold), with Data Factory ingestion and PySpark transformations. Preserve raw files, validate Silver records, and expose explicit Gold business grains.

## Alternatives
Direct ingestion into a reporting model or a single staging/serving table. These reduce initial setup but couple reports to acquisition and source schema.

## Consequences
Raw replay and transformation accountability improve; storage and orchestration management become more complex. Production retention, incremental/idempotent load behavior and cost must still be defined and tested.

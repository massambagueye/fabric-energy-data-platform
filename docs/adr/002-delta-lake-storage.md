# ADR-002: Delta Lake for Silver and Gold

**Status:** Implemented in development.

## Context
Spark transformations need structured tables that can be consumed consistently in the Fabric Lakehouse ecosystem.

## Decision
Use Delta tables for cleaned Silver and modeled Gold data; retain source files in Bronze. Delta's transaction log and table structure provide a foundation for transactional changes and reproducible table operations.

## Alternatives
Raw CSV or standalone Parquet tables for all layers. They are simple and portable but do not by themselves offer the same table transaction semantics.

## Consequences
Delta integrates with Spark and Fabric's analytical serving patterns. Schema enforcement, retention, file maintenance and safe incremental MERGE policies must be explicitly configured and tested; using Delta alone does not establish these operational capabilities.

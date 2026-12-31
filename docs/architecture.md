# Platform architecture

## Scope and design

The Energy Data Platform combines public French electricity, natural gas and weather datasets in a Microsoft Fabric Lakehouse. The initial design includes ingestion, transformation, business modeling, semantic analytics and future operational automation.

![Initial target architecture](../architecture/energy-platform-architecture.png)

The diagram is the target architecture, not proof that monitoring or CI/CD is already implemented.

## Development environment

| Item | Name / scope |
|---|---|
| Workspace | `ws-energy-dev` (development; trial capacity during the build) |
| Raw Lakehouse | `lh_energy_bronze` |
| Clean Lakehouse | `lh_energy_silver` |
| Curated Lakehouse | `lh_energy_gold` |
| Semantic model | `sm_energy_analytics` |
| Compute | Fabric Data Factory and Apache Spark with PySpark |
| Storage | OneLake; raw source files; curated Delta tables |
| Reporting | `rpt_energy_analytics` — five report pages consuming `sm_energy_analytics` |

OneLake paths may be addressed with ABFSS. Use environment-specific paths or controlled shortcuts/parameters; do not hardcode a real workspace GUID into reusable public code.

## Component flow

```mermaid
flowchart LR
    subgraph Sources
      R[RTE]
      E[Enedis]
      G[GRDF]
      W[Open-Meteo]
    end
    R & E & G & W --> I[Fabric Data Factory]
    I --> B[Bronze Lakehouse Files]
    B --> NB[Source-specific PySpark notebooks]
    NB --> S[Silver Lakehouse Tables]
    S --> GD[Gold dimensions and facts notebooks]
    GD --> Gold[Gold Delta Tables]
    Gold --> M[Semantic model]
    M --> P[Power BI reports]
```

- **Bronze:** source-oriented files, raw data retention and replay.
- **Silver:** standardize schema and data types, retain source provenance, validate and deduplicate.
- **Gold:** prepare dimensions and facts at explicit business grains; preserve source differences.
- **Semantic:** expose relationships, filter context, formatted, explicitly defined business measures.
- **Reports:** consume the semantic model through the [five report pages](powerbi-report.md) rather than building independent transformations in visuals.

## Cross-cutting concerns

| Concern | Current state | Target |
|---|---|---|
| Orchestration | Source pipelines plus RTE/weather backfill parents; manual notebook execution | Master pipeline, dependencies, scheduling and restart boundaries |
| Data quality | Notebook checks and manual DAX validation | Automated checks with recorded outcomes and controlled failure behavior |
| Monitoring | Observed pipeline/Spark execution state | Run history, alerts, operational KPIs and failure runbook |
| Version control | Documentation and DAX checks in GitHub | Fabric item exports or native Git synchronization, reviewed changes |
| CI/CD | Not implemented | Validated promotion across development/test/production where supported |
| Security | Authenticated workspace and connections | Least privilege, environment-specific secrets and documented access controls |

Capacity limitations were observed during Spark notebook execution. Production sizing, cost measurements and availability commitments are out of scope until workload behavior has been measured.

See [ADR-001](adr/001-medallion-architecture.md), [ADR-002](adr/002-delta-lake-storage.md) and the [execution guide](orchestration.md).

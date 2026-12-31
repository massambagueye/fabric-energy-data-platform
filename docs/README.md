# Technical documentation

Development snapshot: 30 December 2026. Guides describe what was implemented in the Fabric development workspace and distinguish observed evidence from future design. Fabric item definitions are not currently in this repository.

## Reading order

1. [Architecture](architecture.md) — layers, workspace, components and data flow.
2. [Data sources](data-sources.md) — source scope, grains, units and coverage.
3. [Data ingestion](data-ingestion.md) — source and parent pipelines, parameters and raw storage.
4. [Data transformation](data-transformation.md) — Silver notebooks and quality gates.
5. [Data modeling](data-modeling.md) — dimensions, facts, keys and relationships.
6. [Semantic model](semantic-model.md) — 35 DAX measures, model metadata and filter behavior.
7. [Data quality](data-quality.md) — measured evidence, anomalies and remaining checks.
8. [Orchestration](orchestration.md) — current manual runbook and automation target.
9. [Limitations](limitations.md) — analytical scope, reproducibility and open items.

## Supporting material

- [Architecture decision records](adr/README.md)
- [DAX measure catalog](../powerbi/measures.md)
- [DAX validation suite](../tests/README.md)

## Documentation convention

- **Implemented:** configured and exercised in the development workspace.
- **Observed:** measured from the recorded snapshot; may change after ingestion or refresh.
- **Planned / unverified:** not established by the available evidence.
- All code identifiers are kept in English. Raw connection details, workspace GUIDs and credentials are intentionally omitted.

As deployment, monitoring, Git synchronization and reports are completed, add separate guides and link them here. Do not mark a feature complete until configuration and test evidence exist.

# Architecture decision records

These records capture design choices reconstructed from the development walkthrough on 30 December 2026. They document rationale and consequences; they are not historical design approvals or evidence of deployed capabilities.

| ID | Decision | Status |
|---|---|---|
| [001](001-medallion-architecture.md) | Medallion Lakehouse architecture | Implemented |
| [002](002-delta-lake-storage.md) | Delta Lake for curated tables | Implemented |
| [003](003-dimensional-modeling.md) | Fact constellation and source-aware activity keys | Implemented |
| [004](004-temporal-dimensions.md) | Separate daily and annual dimensions | Implemented |
| [005](005-direct-lake-semantic-model.md) | Direct Lake semantic model | Chosen; storage metadata to verify |
| [006](006-data-coverage-and-kpi-accuracy.md) | Explicit coverage and consistent metric denominators | Adopted; ongoing validation |

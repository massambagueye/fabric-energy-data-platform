# Energy Data Platform | Microsoft Fabric

![Status](https://img.shields.io/badge/Status-Analytics_Development-orange)
![Microsoft Fabric](https://img.shields.io/badge/Microsoft_Fabric-087E65)
![Azure ecosystem](https://img.shields.io/badge/Azure_ecosystem-0078D4)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![PySpark](https://img.shields.io/badge/PySpark-E25A1C?logo=apachespark&logoColor=white)
![Delta Lake](https://img.shields.io/badge/Delta_Lake-003366)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811)
![License](https://img.shields.io/badge/License-MIT-green)

## Overview

An end-to-end energy data platform built in Microsoft Fabric to ingest, transform, model and analyze French electricity, gas and weather data. The project demonstrates Data Engineering and Analytics Engineering practices using real open data, a Medallion Lakehouse architecture and a Power BI semantic model.

**Current milestone (30 December 2026):** Bronze ingestion, Silver transformations, dimensional Gold tables and the semantic model are implemented in the development workspace. Analytical report development is next. This repository currently contains documentation and reproducible DAX validation queries; Fabric item definitions have not yet been exported or synchronized.

## Business objectives

- Analyze electricity demand, generation mix, peak demand and carbon intensity during available RTE observation windows.
- Compare reported annual regional gas and electricity consumption on a consistent geographic and temporal scope.
- Explore hourly weather observations and their relationship to electricity demand at comparable time grains.
- Expose trusted, documented metrics and make data limitations explicit.

## Data sources and snapshot

| Source | Dataset scope | Gold fact grain | Rows |
|---|---|---|---:|
| [RTE](https://www.rte-france.com/) | National electricity demand, generation, forecasts and carbon intensity (éCO2mix) | Timestamp and perimeter; actual measurements and forecasts have different cadence | 768 |
| [GRDF Open Data](https://opendata.grdf.fr/) | Regional annual gas consumption by customer category and activity, 2018–2025 | Year, region, source-specific activity | 7,531 |
| [Enedis Open Data](https://data.enedis.fr/) | Regional annual electricity consumption and thermal sensitivity, 2011–2025 (uneven coverage) | Year, region, source-specific activity | 5,555 |
| [Open-Meteo](https://open-meteo.com/) | Historical weather, eight French cities, 1–7 January 2025 | City and hourly UTC timestamp | 1,344 |
| **Total** | | Across all four facts | **15,198** |

Counts are the development snapshot validated on 30 December 2026, not permanent row-count constraints. See [data sources](docs/data-sources.md) and [data quality](docs/data-quality.md) for precise coverage and caveats.

## Architecture

![Target Energy Data Platform Architecture](architecture/energy-platform-architecture.png)

The initial architecture diagram shows the target platform. The implemented flow currently follows:

```mermaid
flowchart TD
    RTE[RTE / ODRE] --> DF[Fabric Data Factory pipelines]
    GRDF[GRDF Open Data] --> DF
    ENEDIS[Enedis Open Data] --> DF
    WEATHER[Open-Meteo] --> DF
    DF --> B[OneLake Bronze: raw files]
    B --> S[PySpark: cleaned Silver Delta tables]
    S --> G[PySpark: Gold facts and dimensions]
    G --> SM[Power BI semantic model]
    SM --> REPORT[Power BI reports - next milestone]
```

| Layer | Responsibility |
|---|---|
| Bronze | Source-specific raw ingestion and historical backfill |
| Silver | Flattening, types, normalization, uniqueness and data quality |
| Gold | Business-grain dimensions and facts; Delta Lake |
| Semantic | Relationships, DAX measures, business-facing metadata |
| Consumption | Interactive Power BI reports (in progress) |

## Dimensional model

Five dimensions: `dim_date`, `dim_year`, `dim_region`, `dim_activity`, `dim_city`.

Four facts: `fact_electricity_production`, `fact_electricity_consumption`, `fact_gas_consumption`, `fact_weather`.

The model is a fact constellation with shared dimensions and a snowflaked time hierarchy. Its 10 active one-to-many relationships use single-direction filtering. The separate annual and daily dimensions preserve the different natural grains of the sources.

See the [dimensional model and relationship diagram](docs/data-modeling.md) and [semantic model](docs/semantic-model.md).

## Engineering and analytics

| Capability | Current evidence |
|---|---|
| Parameterized ingestion and backfill | RTE and weather parent pipelines invoking source ingestion |
| PySpark transformations | Four source-specific Silver notebooks |
| Dimensional modeling | Five dimensions and four facts in Gold Delta tables |
| Data quality | Null/key checks, deduplication, anti-join checks, Gold record counts |
| Power BI semantic model | Nine tables, ten relationships, 35 DAX measures |
| Validation | Record counts, time and geography filter checks, RTE generation completeness, thermal sensitivity coverage |
| Report, scheduling and operations | Pending report development and end-to-end production engineering |
| Git integration and CI/CD | Planned; DAX validation scripts and documentation versioned here |

The RTE estimates distinguish power (MW) from energy (MWh). The generation mix uses primary technology categories, avoiding double counting of their subcategories. Enedis thermal sensitivity is calculated only on records with available relevant values. Its observed coverage is residential only (2021–2025). Annual historic snapshots are not assumed to be exhaustive; see [known limitations](docs/limitations.md).

## Documentation

Start with the [documentation index](docs/README.md).

| Topic | Guide |
|---|---|
| Architecture and rationale | [Architecture](docs/architecture.md) · [Decision records](docs/adr/README.md) |
| Sources and ingestion | [Data sources](docs/data-sources.md) · [Ingestion](docs/data-ingestion.md) |
| Processing | [Transformation](docs/data-transformation.md) |
| Data product | [Data modeling](docs/data-modeling.md) · [Semantic model](docs/semantic-model.md) |
| Quality and known gaps | [Data quality](docs/data-quality.md) · [Limitations](docs/limitations.md) |
| Execution | [Orchestration (current and planned)](docs/orchestration.md) |
| Reproducible checks | [DAX validation suite](tests/README.md) · [Measure catalog](powerbi/measures.md) |

## Project roadmap

- [x] Design the platform architecture and configure the development workspace
- [x] Build four Bronze source pipelines and test historical backfills
- [x] Transform the sources into Silver Delta tables
- [x] Build and validate Gold dimensions and facts
- [x] Configure the Power BI semantic model and 35 DAX measures
- [x] Run snapshot data quality and semantic-filter validations
- [ ] Verify annual data coverage and possible overlapping aggregate levels against the source datasets
- [ ] Design and validate Power BI reports
- [ ] Implement automated end-to-end orchestration, incremental/idempotent refresh strategy and failure handling
- [ ] Configure operational monitoring, automated checks and alerting
- [ ] Export/synchronize Fabric item definitions, establish CI/CD and environment promotion
- [ ] Complete deployment instructions and publish dashboard screenshots

## Repository layout

The original directory structure is preserved. Empty placeholder directories are reserved for future exports and operational assets.

```text
architecture/   Target architecture illustration
docs/           Detailed engineering documentation and ADRs
notebooks/      Reserved for exported Fabric notebooks
pipelines/      Reserved for exported pipeline definitions
sql/            Reserved for SQL assets
powerbi/        DAX measure catalog; future report/model exports
tests/dax/      Reusable DAX validation queries
config/         Future non-secret configuration templates
infrastructure/ Future deployment assets
monitoring/     Future monitoring assets
.github/        Future automation workflows
```

## Getting started

A Microsoft Fabric workspace with a suitable capacity, OneLake Lakehouses, source connections, Spark notebooks and permissions to edit the semantic model is required. The current development workspace is documented in [architecture](docs/architecture.md). The [orchestration guide](docs/orchestration.md) describes the known execution order; the [validation suite](tests/README.md) can be run against the existing semantic model. The repository alone cannot yet deploy a fresh workspace because item definitions and environment configuration are not versioned.

Do not commit credentials, connection tokens, raw private workspace identifiers or personal data. Source data licenses are independent of the MIT license for this repository.

## Author

**Massamba GUEYE** · Data Engineer / Analytics Engineer · Data & Cloud Consultant and Trainer

[Portfolio](https://massambagueye.github.io/) · [GitHub](https://github.com/massambagueye)

## License

Project code and documentation are licensed under the [MIT License](LICENSE), subject to third-party source data and asset licenses.

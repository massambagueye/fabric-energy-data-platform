
# Energy Data Platform | Microsoft Fabric

![Status](https://img.shields.io/badge/Status-Under_Development-orange)
![Azure](https://img.shields.io/badge/Azure-0078D4?logoColor=white)
![Microsoft Fabric](https://img.shields.io/badge/Microsoft_Fabric-087E65)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![PySpark](https://img.shields.io/badge/PySpark-E25A1C?logo=apachespark&logoColor=white)
![Delta Lake](https://img.shields.io/badge/Delta_Lake-003366)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811)
![License](https://img.shields.io/badge/License-MIT-green)

## Overview

An end-to-end cloud data platform designed to ingest, process,
transform and analyze French energy data using Microsoft Fabric
and the Azure ecosystem.

The project aims to demonstrate modern Data Engineering and
Analytics Engineering practices through a real-world energy
use case, combining scalable data architecture, automated
pipelines, data quality and business intelligence.

## Business Objectives

- Monitor electricity and natural gas consumption.
- Analyze energy production and consumption trends.
- Evaluate the contribution of renewable energy sources.
- Monitor carbon intensity and environmental indicators.
- Analyze the relationship between weather conditions
  and energy consumption.
- Deliver reliable and actionable data products.

## Data Sources

| Source | Description |
|---|---|
| [RTE](https://www.rte-france.com/) | Electricity production, consumption and carbon intensity |
| [GRDF Open Data](https://opendata.grdf.fr/) | Natural gas consumption and biomethane |
| [Enedis Open Data](https://data.enedis.fr/) | Electricity distribution and consumption |
| [Open-Meteo](https://open-meteo.com/) | Historical and current weather data |

## Target Architecture

The platform follows a Medallion Lakehouse architecture,
organized into Bronze, Silver and Gold layers.

```mermaid
flowchart TD
    A[RTE API] --> E[Fabric Data Factory]
    B[GRDF Open Data] --> E
    C[Enedis Open Data] --> E
    D[Open-Meteo API] --> E

    E --> F[OneLake - Bronze]
    F --> G[PySpark Transformation]
    G --> H[OneLake - Silver]
    H --> I[Data Quality and Modeling]
    I --> J[OneLake - Gold]
    J --> K[Semantic Model]
    K --> L[Power BI]

    M[Orchestration and Monitoring] -.-> E
    M -.-> G
    M -.-> I

    N[Git and CI/CD] -.-> E
    N -.-> G
    N -.-> J

    style F fill:#CD7F32,color:#fff
    style H fill:#A0A0A0,color:#fff
    style J fill:#D4AF37,color:#000
    style E fill:#0078D4,color:#fff
    style L fill:#F2C811,color:#000
```

### Bronze Layer

- Raw data ingestion
- Historical data preservation
- Source metadata and ingestion timestamps
- Incremental ingestion

### Silver Layer

- Data cleaning and standardization
- Schema validation
- Deduplication
- Data quality checks
- Delta Lake transformations

### Gold Layer

- Dimensional modeling
- Fact and dimension tables
- Business aggregations
- Energy analytics data products
- Semantic models for Power BI

## Technology Stack

| Component | Technology |
|---|---|
| Cloud ecosystem | Microsoft Azure |
| Data platform | Microsoft Fabric |
| Data ingestion | Fabric Data Factory |
| Orchestration | Fabric Pipelines |
| Storage | OneLake |
| Processing | Apache Spark, PySpark |
| Storage format | Delta Lake, Parquet |
| Programming | Python, SQL |
| Data modeling | Star Schema |
| Visualization | Power BI, DAX |
| Version control | Git, GitHub |
| CI/CD | GitHub Actions, Fabric Deployment Pipelines |
| Monitoring | Fabric Monitoring Hub |
| Security | Microsoft Entra ID |

## Engineering Features

The following capabilities are planned:

- Incremental data ingestion
- Watermark-based processing
- Idempotent pipelines
- Delta Lake MERGE operations
- Schema evolution
- Data partitioning
- Historical data backfill
- Automated data quality checks
- Error handling and retry mechanisms
- Pipeline monitoring and alerting
- Dimensional data modeling
- Automated testing
- CI/CD and environment management
- Cloud cost optimization

## Target Data Model

### Fact Tables

- `fact_electricity_consumption`
- `fact_electricity_production`
- `fact_gas_consumption`
- `fact_carbon_intensity`
- `fact_weather_observations`

### Dimension Tables

- `dim_date`
- `dim_time`
- `dim_region`
- `dim_energy_source`
- `dim_weather_station`

## Planned Business KPIs

| KPI | Description |
|---|---|
| Electricity consumption | Total electricity consumed |
| Gas consumption | Total natural gas consumed |
| Electricity production | Total electricity generated |
| Renewable energy share | Percentage of renewable electricity generation |
| Carbon intensity | CO2 emissions per kWh |
| Peak demand | Maximum electricity demand |
| Energy mix | Production by energy source |
| Regional consumption | Energy consumption by geographical region |

## Repository Structure

```text
fabric-energy-data-platform/
│
├── architecture/
├── config/
├── docs/
├── infrastructure/
├── notebooks/
│   ├── bronze/
│   ├── silver/
│   └── gold/
├── pipelines/
├── sql/
│   ├── dimensions/
│   └── facts/
├── powerbi/
├── monitoring/
├── tests/
├── .github/
│   └── workflows/
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

## Project Roadmap

### Phase 1 — Architecture and Data Ingestion

- [ ] Define business requirements
- [ ] Design the data architecture
- [ ] Configure the Microsoft Fabric workspace
- [ ] Explore and validate data sources
- [ ] Implement Bronze ingestion pipelines

### Phase 2 — Data Processing

- [ ] Implement Silver transformations
- [ ] Configure Delta Lake tables
- [ ] Implement incremental processing
- [ ] Implement data quality checks
- [ ] Manage duplicates and schema evolution

### Phase 3 — Analytics Engineering

- [ ] Design the dimensional model
- [ ] Build fact and dimension tables
- [ ] Implement the Gold layer
- [ ] Create the Power BI semantic model
- [ ] Develop analytical dashboards

### Phase 4 — Production Engineering

- [ ] Automate pipeline orchestration
- [ ] Implement automated tests
- [ ] Configure monitoring and alerting
- [ ] Implement CI/CD
- [ ] Configure security and access control
- [ ] Optimize performance and costs

### Phase 5 — Documentation and Delivery

- [ ] Document architectural decisions
- [ ] Create a data dictionary
- [ ] Document deployment instructions
- [ ] Publish dashboard screenshots
- [ ] Record an end-to-end demonstration

## Getting Started

Deployment instructions, configuration requirements and
execution commands will be documented as the project progresses.

## Author

**Massamba GUEYE**

Data Engineer | Analytics Engineer | Azure & Microsoft Fabric  
Python, SQL, dbt, Snowflake | Data & Cloud Consultant and Trainer

[LinkedIn](https://www.linkedin.com/in/massambagueye/)

## License

This project is licensed under the MIT License.

---

*Building reliable, scalable and actionable data platforms.*

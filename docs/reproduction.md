# Reproduce the Fabric Energy Data Platform

## Scope

The public repository contains sanitized pipeline exports and notebook sources. The public copies have no environment-specific identifiers or stored execution output. This is a source-based reproduction guide, not an already operational automated deployment. Source datasets are live and can change, so historical row counts are reference observations, not guaranteed reproduction targets. See [data sources](data-sources.md), [quality](data-quality.md), and [orchestration](orchestration.md).

## 1. Prepare the target environment

- Create a Fabric workspace on an eligible capacity (a trial may be used for development).
- Create three schema-enabled Lakehouses: `lh_energy_bronze`, `lh_energy_silver`, and `lh_energy_gold`.
- Create and authorize HTTP connections for the four public sources and the connection used by the Invoke Pipeline activities. Verify the base endpoints against the provider reference and the relative URLs in `pipelines/ingestion/`; the exported definitions do not include the full connection definitions. Keep credentials and the actual ID mapping outside the public repository.
- Use [the environment example](../config/fabric.env.example) as an inventory of configuration values. It is an example, not a file automatically read by Fabric.

## 2. Ingest into Bronze

The six JSON files below are sanitized UI exports, not native import-template ZIP files or ready-to-send REST definitions. Each `${VARIABLE}` must be resolved using the target workspace (or excluded when it is export-only metadata). For a manual reproduction, recreate the activities and parameters in Fabric and select your own connections and Bronze Lakehouse. For API deployment, create or resolve the four ingestion pipeline items first, then the backfill parents. Extract the supported pipeline properties, excluding export metadata such as `lastModifiedByObjectId` and `lastPublishTime`, and construct the documented `pipeline-content.json` definition payload. Resolve all connection, Lakehouse, and child pipeline references before applying definitions. Do not send the raw UI export unchanged. See [pipeline definitions](https://learn.microsoft.com/en-us/rest/api/fabric/articles/item-management/definitions/datapipeline-definition).

Run the GRDF and Enedis ingestion pipelines. For the historical sample, run `pl_backfill_rte` and `pl_backfill_weather` with the interval starting 2025-01-01 and ending 2025-01-08 (exclusive). The RTE development snapshot also includes a test day, 2026-10-29, from the direct ingestion pipeline. Validate the raw file counts, API pagination and date windows. Provider releases and source coverage can change; record the actually acquired snapshot.

## 3. Transform into Silver

Import the four `.ipynb` notebooks from `notebooks/silver/` into Fabric. Attach `lh_energy_silver` as the **default Lakehouse** on every Silver notebook; select the appropriate PySpark runtime with schema-enabled Lakehouse support. Set `FABRIC_WORKSPACE_ID` and `BRONZE_LAKEHOUSE_ID` in the notebook's own Spark/Python session before its source configuration cell. For an interactive run, set these values in a temporary setup cell in Fabric (never commit the real values):

```python
import os
os.environ["FABRIC_WORKSPACE_ID"] = "<your-workspace-id>"
os.environ["BRONZE_LAKEHOUSE_ID"] = "<your-bronze-lakehouse-id>"
```

Run the notebooks for RTE, GRDF, Enedis, and weather. Each writes a managed Delta table using overwrite/full refresh; verify the intended Lakehouse before execution. Inspect source coverage and the notebook validation assertions. Do not run these writes against a production Lakehouse by accident.

## 4. Build Gold

Import the two Gold notebooks, attach `lh_energy_gold` as the **default Lakehouse** on both, and configure each session before its source configuration cell:

```python
import os
os.environ["FABRIC_WORKSPACE_NAME"] = "<your-workspace-name>"
os.environ["FABRIC_SILVER_LAKEHOUSE_NAME"] = "lh_energy_silver"
os.environ["FABRIC_GOLD_LAKEHOUSE_NAME"] = "lh_energy_gold"
```

Run `nb_build_gold_dimensions` first, then `nb_build_gold_facts`. The five dimensions and four facts are validated with uniqueness, row-count and referential-integrity checks. Cross-Lakehouse identifiers use the workspace name and Lakehouse names, not the Bronze GUIDs. Both Gold notebooks also overwrite their target tables.

## 5. Semantic model and reporting

Create a semantic model from the Gold tables, configure relationships and the measures described in [semantic model](semantic-model.md) and [Power BI](../powerbi/README.md), and run the [DAX validation scripts](../tests/). Native model and report definitions must still be exported and tested for a full automated deployment. The screenshots are evidence of the original report, not deployable artifacts.

## 6. CI/CD plan

- **CI (can run without Fabric Git integration):** GitHub Actions validates JSON syntax, notebook format and Python cells, checks parameter names and unresolved references, scans for secrets, and runs any standalone tests. CI should test public source templates without requiring tenant credentials.
- **CD (requires explicit Fabric permissions):** Authenticate against Microsoft Entra ID using an authorized identity. For unattended deployment, prefer a federated workload identity/service principal when permitted, scoped to the target workspace. Obtain administrator approval for the relevant tenant settings and supported API/identity combinations. Resolve target resource IDs and bindings, generate real definition payloads, and apply them in dependency order through [Fabric REST APIs](https://learn.microsoft.com/en-us/rest/api/fabric/articles/item-management/item-management-overview). The notebook API supports the `ipynb` format. A pipeline definition, notebook attachment and runtime variables need an explicit deployment mechanism: GitHub runner environment variables do not automatically become variables in the Fabric Spark session. Use configuration injection or supported notebook parameterization and verify the resulting Lakehouse bindings. Never commit resolved credentials or identifiers; do not log them. Test first in a non-production workspace.
- **Execution order:** connections and Lakehouses → ingestion pipelines → backfill parents → Bronze data → four Silver notebooks → Gold dimensions → Gold facts → semantic model/report validation.

The CI/CD workflows and deployment scripts are planned work; none are claimed to have been deployed or tested against a second Fabric workspace. See [Fabric CI/CD overview](https://learn.microsoft.com/en-us/fabric/cicd/cicd-overview) and [identity support](https://learn.microsoft.com/en-us/rest/api/fabric/articles/identity-support).

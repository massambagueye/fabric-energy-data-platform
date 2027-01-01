# Energy Analytics report — PBIR source

This folder contains the **native PBIR** report files extracted from the author's live-connected `rpt_energy_analytics.pbix`. The JSON report definition and its shared base theme were preserved byte for byte. No data model or imported data is included. The original PBIX connection metadata, tenant/workspace/model/report IDs and other container metadata are deliberately excluded.

## Contents

| Page | Visual containers |
|---|---:|
| Executive Overview | 9 |
| Electricity & Energy Mix | 10 |
| Regional Consumption | 10 |
| Weather Analytics | 11 |
| Data Quality & Coverage | 9 |
| **Total** | **49** |

The counts include cards, charts, text boxes and slicers. The 34 distinct explicit table/column/measure references in the report were checked against the exported `../semantic-model/sm_energy_analytics.tmdl`. All match. Saved filter state, page order, interactions, visual layout and formatting are retained in the original definition.

## Deployment prerequisites

1. Build the Bronze, Silver and Gold layers as described in [the reproduction guide](../../docs/reproduction.md).
2. Deploy or recreate the Direct Lake model `sm_energy_analytics`, and verify its tables, measures, relationships and Gold Lakehouse binding.
3. Set `SEMANTIC_MODEL_ID` to the real semantic model item UUID in the target Fabric workspace. Substitute the literal `${SEMANTIC_MODEL_ID}` in a **temporary deployment copy** of `definition.pbir`. Do not commit the resolved connection or share credentials.
4. Use the [Fabric report definition API](https://learn.microsoft.com/en-us/rest/api/fabric/articles/item-management/definitions/report-definition) with the `PBIR` format, packaging `definition.pbir`, `definition/` and `StaticResources/` as Base64 definition parts. Do not package this README. The binding uses Microsoft's REST `byConnection` format with `semanticmodelid`; the `definition.pbir` template was constructed from the official format because the PBIX stores its connection separately.
5. After deployment, open the report in the target workspace, verify the semantic model connection, visual rendering, filters, and the five pages. Re-run the [report validation tests](../../tests/report-validation.md).

This is a portable source export prepared for Git and future CI/CD, not an already tested Fabric deployment or standalone Power BI Desktop project. The original PBIX remains the local private backup. A real semantic model connection and Fabric permissions are required. No tenant-specific credentials or IDs are present in this folder.

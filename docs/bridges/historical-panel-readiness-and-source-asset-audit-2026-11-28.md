# Historical bridge panel readiness and source-asset availability audit

**Audit date:** 2026-11-28  
**Artifact inspected:** `Bridge_Sector_Model_Development_Blueprint_v1.1.xlsx`  
**Purpose:** Establish exactly what historical panel data are represented in the latest workbook and what is required before bridge-level transition estimation.

## Executive finding

The v1.1 workbook contains substantial historical descriptive analysis, state-year summaries, and adjacent-year identity/condition-transition summary statistics. It does **not** contain a row-level bridge-by-year panel in the workbook itself. Its “Six-State Annual Panel” is a 204-row state-year aggregate table: six states × 34 years (1992–2025). Its “Bridge ID Continuity” sheet is a 198-row summary of adjacent-year transitions: six states × 33 transitions.

The workbook title and ledger refer to a “six-state bridge-level panel” because the underlying NBI records were parsed for the analysis. That should not be confused with the workbook's stored outputs: the bridge-level source records and the persistent bridge-year panel are not included as rows in these sheets.

**Model-readiness consequence:** existing state-year trend descriptions and summary transition statistics can be audited and used as provisional descriptive evidence, but they cannot substitute for the record-level panel required to re-run identity resolution, change cohort definitions, stratify transitions, inspect censoring, or fit predictive models.

## Workbook contents verified

| Sheet | Stored rows / structure | Interpretation |
|---|---:|---|
| Six-State Annual Panel | 204 data rows | Six-state annual aggregate condition/inventory and transition summary, 1992–2025 |
| Bridge ID Continuity | 198 data rows | Adjacent-year state-level match and condition-transition summaries, 1992–2025 |
| State-Year Component Trends | 9,126 data rows | Jurisdiction-year-field frequency summaries, 54 jurisdictions, 1992–2025; includes Item 61 through 2022 and BRIDGE_CONDITION for later years |
| Six-State Pilot QA | 34 annual rows | Selected-state archive parsing and count/width/duplicate-ID QA |
| 2019–25 Archive Validation | 42 data rows | State-year reproduction checks for FHWA BRIDGE_CONDITION |
| Identity Breaks | 2 primary cases | Mississippi 1996–97 and Pennsylvania 2010–11 |
| Inventory Change Flags | 1 primary case | Minnesota 2008–09 Type 1 inventory discontinuity |

The six-state panel contains exactly 34 observations per state for CO, MN, CA, PA, TX, and MS. The workbook separates poor share among classified records from poor share of all records and retains unclassified counts. It also keeps pre-2018 legacy SD distinct from later Poor classification.

The workbook's v1.1 Research Gates sheet still lists as open: 2011–2012 national archive coverage, 2018 archive provenance, bridge identity crosswalks, Minnesota's 2008–09 inventory discontinuity, element-level condition ingestion, intervention history, structural/network consequence modules, and bridge-specific workforce/delivery capacity. No custom score, deterioration parameter, or forecast is approved.

## Source-asset availability in this working session

The current working directory contains the Colorado 2026 SNBI JSON and the v1.0/v1.1 blueprint workbooks, but not the original annual NBI ZIP archives or state TXT members. Searches of the currently accessible conversation files, Library, and connected Dropbox returned the audit workbooks but did not surface the original annual ZIPs or six-state raw extracts.

This is a statement about current accessible files in this session, not a claim that the original archives were deleted or do not exist elsewhere. The v1.1 workbook and prior acquisition QA artifacts document that user-supplied archives were previously parsed and retained unchanged. The 2025 archive is identified as `2025del.zip`, SHA-256 `4c54c1fb2455ce427f66b2ec306d9aa1665df006c86291cebbe9d8ac8ec54f88`, 53,356,623 bytes, 53 TXT members, 624,193 records, 123 fields, and no row-width errors in the pilot QA report. The 2023–2025 acquisition QA workbook reports exact annual and jurisdiction count reconciliation for those years.

The historical pilot acquisition QA workbook records receipt of `1992del.zip`, `1993del.zip`, and `1995del.zip`; it explicitly notes `1994del.zip` was missing from that batch even though FHWA has an official 1994 archive. It reports the three received ZIPs passed integrity checks and their Type 1, Type 2, and A–Z counts reconciled to FHWA annual tables.

## What can and cannot be concluded now

### Supported by the workbook and acquisition QA artifacts

- Historical 1992–2025 state-year condition-frequency summaries exist.
- Six-state inventory and condition summaries exist for all six selected states and all 34 years.
- Adjacent-year exact-ID match summaries and matched-condition transition summaries exist.
- 2019–2025 six-state bridge-condition summary reproduction is recorded as exact within the pilot.
- Mississippi and Pennsylvania identifier discontinuities and Minnesota's inventory count discontinuity are explicitly flagged.
- 2025 full-archive structural QA and 2023–2025 acquisition QA are documented.

### Not independently reproducible from the files currently available here

- Rebuilding the 204 state-year aggregate rows from original bridge records.
- Rebuilding the 198 adjacent-year match/transition summaries from the raw annual state records.
- Re-running the Mississippi and Pennsylvania candidate crosswalks from original records.
- Recomputing six-state bridge-year condition observations, inspection intervals, and event associations.
- Fitting or validating deterioration/transition parameters on a persistent record-level panel.

## Required next acquisition step

Restore or re-upload the original annual ZIPs or, at minimum, the six state TXT extracts for the years used in the pilot. Preserve each original ZIP unchanged and verify its SHA-256 against the acquisition register before parsing. If the full historical set is not available, start with the 2025 ZIP and selected adjacent-year state files needed for controlled re-runs, then fill the historical gaps in batches.

For the longitudinal panel, the minimum reproducible raw fields must include the original structure number, state, record type, year, applicable component ratings, structure type, inspection date, and the fields needed for scope and identity controls. Preserve the full raw records and source vintage; do not reduce the input to condition summaries before identity resolution.

Until these files are restored, keep historical summary findings provisional and do not train or publish a deterioration forecast from the workbook aggregates.

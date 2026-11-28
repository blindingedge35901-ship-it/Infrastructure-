# Historical NBI source recovery and 1992 six-state archive QA — 2026-11-28

## Purpose

Record the recovery of original FHWA legacy NBI annual archives from the user's Library and the first independent re-open/structural check of the 1992 archive. This is source acquisition and parser reconnaissance, not a completed longitudinal reconstruction or predictive validation.

## Source recovery

The Library contains original annual ZIP archives from 1992 through 2025 (with some duplicate uploads for selected years). The files are actual archive assets, not only prior QA workbooks. The 1992 archive was materialized and inspected in this session.

### 1992 source archive

- File: `1992del.zip`
- Size: 43,544,651 bytes
- SHA-256: `5da7c3d1af39cc09ccff8af2fbf31eabaa0d90f0f74d95893bb982fb00bcb5b7`
- ZIP members: 52
- ZIP integrity: PASS; `ZipFile.testzip()` returned no corrupt member.
- Six pilot state files present: CO92, MN92, CA92, PA92, TX92, MS92.
- The 1992 files use a 134-column CSV header. This differs from the 123-column 2023–2025 files and confirms the need for year-aware header/field handling.
- CSV parsing used comma delimiter and single-quote text qualifier.

### Six-state 1992 row profile

Counts below are direct parses of the six 1992 state files. Record Type 1 counts are shown separately from all record types. Width exceptions are retained as exceptions, not silently repaired.

| State | All rows | Type 1 rows | Type 1 rows at 134-field width | Type 1 width exceptions |
|---|---:|---:|---:|---:|
| CO | 8,361 | 7,599 | 7,599 | 0 |
| MN | 21,349 | 18,781 | 18,778 | 3 |
| CA | 29,544 | 22,550 | 22,550 | 0 |
| PA | 29,767 | 23,777 | 23,777 | 0 |
| TX | 51,517 | 46,755 | 46,754 | 1 |
| MS | 17,469 | 16,944 | 16,944 | 0 |

For Type 1 rows, the Structure Number field is unique within each of the six state files in this parse. Duplicate Structure Numbers observed when counting all record types arise because the archive includes additional record types; they are not evidence of duplicate Type 1 bridge IDs.

The workbook's 1992 six-state annual panel reports CO 7,599, MN 18,778, CA 22,550, PA 23,777, TX 46,754, and MS 16,944. These match the valid-width Type 1 counts above. The raw Type 1 totals for MN and TX each include the noted malformed-width row(s), so the workbook's valid-width denominator excludes them.

## 2025 six-state source subset

The Library also contains `FHWA_NBI_2025_Pilot_6_States.zip`:

- Size: 12,087,896 bytes
- SHA-256: `aff53da7f52a3fcb913e32aeb461b751fb9ee20c95085095dbf9a12a04bd1667`
- ZIP members: 6; integrity PASS.
- Members: CO25, TX25, PA25, MS25, CA25, MN25.
- Each member has a 123-column header, every parsed row has 123 fields, every row is Record Type 1, and no duplicate Structure Numbers were found within any state file.

2025 Type 1 rows: CO 8,990; MN 13,551; CA 25,975; PA 23,314; TX 56,951; MS 16,711. These match the 2025 six-state annual panel in Blueprint v1.1.

## Implications and controls

1. The source-archive recovery problem is resolved for the years represented in the Library: original annual ZIPs are available for 1992–2025. Do not describe these years as missing raw source files.
2. The immediate task is now controlled bulk extraction and reproducible re-parsing of the six pilot states across all available years, with each annual archive hashed and its members/row widths/counts logged.
3. Legacy field names and layouts must remain year-aware. The 1992 134-column layout must not be assumed identical to the 2023–2025 123-column layout.
4. Preserve malformed-width records in raw staging and flag them. Any analytical eligibility rule must be explicit and separately reported.
5. Keep record types separate. The 1992 archive contains Type 1, Type 2 and letter-coded records; the 2025 six-state subset contains Type 1 only. Do not compare all-record totals to Type 1 bridge inventory counts.
6. Exact Structure Number continuity remains a candidate linkage method, not proof of physical identity. Known state-specific identifier discontinuities remain open and require crosswalk evidence.
7. The existing Blueprint v1.1 six-state annual panel and adjacent-year summary tables are derived summaries. The original annual archives now permit an independent rebuild, but that rebuild has not yet been completed.

## Evidence boundary

Observed here: source file presence, byte sizes, SHA-256 hashes, ZIP integrity, member names, 1992/2025 six-state CSV structure, row counts, record-type counts, width counts, and Type 1 Structure Number uniqueness for the six states in the inspected years.

Not established here: full 1992–2025 reprocessing, exact reproduction of all historical workbook outputs, physical asset identity across renumberings, cause of malformed rows, complete FHWA semantic validation, deterioration coefficients, or predictive performance.

## Next work

- Build a year-aware legacy NBI archive reader that hashes the exact source bytes, logs member-level provenance, preserves raw rows, and emits normalized Type 1 observations only through explicit eligibility rules.
- Process the six pilot states across the available annual archives, first checking every year against the acquisition register and published state counts.
- Reproduce the existing six-state annual panel and adjacent-year exact-ID summaries from raw archives; diff against Blueprint v1.1 and investigate every mismatch.
- Only after reproduction, build an explicit identity-link table and examine the known Mississippi and Pennsylvania discontinuities separately.

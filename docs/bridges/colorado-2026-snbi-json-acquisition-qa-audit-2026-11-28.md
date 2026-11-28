# Colorado 2026 SNBI JSON — first-file acquisition and QA audit

**Audit date:** 2026-11-28  
**Source file:** `CO26.json` (user-supplied original download)  
**Official source endpoint:** https://www.fhwa.dot.gov/bridge/nbi/2026/JSON/CO26.json  
**FHWA 2026 data page:** https://www.fhwa.dot.gov/bridge/nbi/nbi_data_2026.cfm

## Acquisition and integrity

- File size: 27,760,308 bytes.
- SHA-256: `31d2d0df1964b4776e1e7458c1fc8d44c9b1dfe8a42521aca212b5085d20ab61`.
- UTF-8 JSON parsed successfully.
- Top-level value is an array of 9,018 bridge objects.
- FHWA's published 2026 Colorado inventory count is 9,018. The parsed record count matches exactly.
- Every record has a nonblank `BID01`; all 9,018 identifiers are strings; no duplicate `BID01` values were found.
- Every record's `BL01` is `8` (Colorado).
- No child collection entries were found with a non-object type in the eight inspected collection families.

This establishes a successful parse and count reconciliation for this file. It does not establish full compliance with the complete FHWA JSON Schema or all SNBI validation rules.

## Condition reconciliation

Independently derived bridge condition by taking the lowest applicable numeric value in `BC01`–`BC04`, ignoring nonnumeric values such as `N`, then applying the published thresholds (Good >=7, Fair 5–6, Poor <=4).

| Class | Independently derived | FHWA 2026 Colorado summary |
|---|---:|---:|
| Good | 2,882 | 2,882 |
| Fair | 5,736 | 5,736 |
| Poor | 400 | 400 |
| **Total** | **9,018** | **9,018** |

All 9,018 record-level derived classifications matched the record's FHWA-calculated `BC12` classification; zero row-level mismatches. The distribution of `BC12` is G=2,882, F=5,736, P=400.

This is a strong record-to-published-summary reconciliation for the condition classification. It is not a deterioration model or a forecast.

## Nested data inventory

The file contains the following child rows:

| Collection | Rows |
|---|---:|
| Features | 22,453 |
| Routes nested under Features | 12,549 |
| SpanSets | 9,281 |
| SubstructureSets | 13,347 |
| PostingEvaluations | 68,540 |
| PostingStatuses | 9,223 |
| Inspections | 26,644 |
| Elements | 72,696 |
| Works | 26,574 |

Collection coverage / empty states:

- `Features`, `SpanSets`, `PostingStatuses`, and `Works` are populated on all 9,018 bridge records.
- `SubstructureSets`: 8,579 populated; 439 explicitly empty.
- `PostingEvaluations`: 7,186 populated; 1,832 explicitly empty.
- `Inspections`: 8,929 populated; 89 explicitly empty.
- `Elements`: 8,737 populated; 281 explicitly empty.
- Every Feature record inspected was an object. Nested `Routes` was populated for 11,831 feature records and absent for 10,622. No null or empty Routes arrays were observed in this file.
- All inspected child collection entries were objects.

These are collection-presence facts, not completeness judgments. In particular, empty element collections must not be interpreted as zero deterioration or as a complete absence of element-level defects; reporting requirements and coverage differ by bridge/NHS status and source rules.

## Data-quality flags requiring follow-up

1. **BID03 omitted in 272 records.** The current FHWA validation guidance describes B.ID.03 as required, with `0` used where there is no previous bridge number. The 272 records omit the key entirely; the other 8,746 contain a value. Preserve this as a source-level omission and investigate against the exact applicable validation version and FHWA submission behavior. Do not silently fill with `0`.
2. **BG01 omitted in 66 records.** Preserve as missing and assess the field-specific requirement and relationship to other geometry fields before deciding whether it is an error.
3. **Bridge IDs are strings.** Preserve leading zeroes and punctuation. Do not cast identifiers to numeric values.
4. **Optional/repeating data are genuinely nested.** Keep Features, Routes, SpanSets, SubstructureSets, PostingEvaluations, PostingStatuses, Inspections, Elements, and Works in separate child tables, linked to the bridge parent. Array ordinal is source provenance, not a stable entity identifier.
5. **Temporary and alphanumeric codes remain raw.** Do not coerce values into numeric categories without item-specific SNBI mapping and validation rules.

## Deck-area reconciliation — unresolved

Summing record-level `BG16` values gives 57,475,967.6 sq ft (rounded per-record sum: 57,475,953 sq ft). The previously captured FHWA 2026 Colorado condition summary reports total deck area of 57,468,269 sq ft. This difference is 7,698.6 sq ft and is not explained by the bridge-count or condition-classification reconciliation.

A row-level check found each record's `BG16` equals `BG02 × width` to within 0.05 sq ft, using `BG05` when it is at least 10 ft and otherwise `BG09`. This supports internal consistency of the supplied `BG16` field with the 2026–27 geometry calculation, but it does not resolve the difference against the published aggregate. Do not substitute one total for the other. Recheck the exact FHWA table vintage, area rounding/eligibility rules, and any exclusions before using deck area in model outputs.

## Recommended next steps

1. Extend the JSON adapter tests to preserve original Feature objects and distinguish nested Routes missing/null/empty/populated.
2. Add a real-file regression test based on this file's hash, record count, key collection counts, and condition reconciliation. Keep the raw data file outside Git; commit only compact audit metadata and tests/fixtures that do not expose the full inventory.
3. Run the full item-level SNBI validation against the correct 2026 validation-logic version, with the 272 missing B.ID.03 records reported rather than auto-corrected.
4. Reconcile the BG16 total with the published FHWA deck-area table before treating area-weighted measures as validated.
5. Only after those checks, build the longitudinal bridge-asset panel and compare 2026 against legacy NBI records using explicit identity links.

## Evidence boundary

**Observed from the supplied file:** byte count, SHA-256, JSON parse, record count, IDs, nested collection counts, field presence, and row-level condition calculations.

**Source-reported:** FHWA published Colorado count and condition totals.

**Calculated:** row-level classification, aggregate counts, collection totals, and BG16 sum.

**Unresolved:** 272 omitted BID03 values, 66 omitted BG01 values, and the BG16 aggregate discrepancy.

No deterioration coefficients, composite score, or forecast were estimated or approved by this audit.

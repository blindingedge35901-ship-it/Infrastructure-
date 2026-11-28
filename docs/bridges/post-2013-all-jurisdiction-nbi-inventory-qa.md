# Post-2013 NBI archive inventory QA (2013–2025)

## Purpose

This audit extends the all-jurisdiction archive review through 2025. It profiles every matching jurisdiction member in each annual FHWA NBI ASCII download archive, records archive integrity metadata, counts Type 1 records, and diagnoses repeated raw structure identifiers.

## Scope and counting rule

FHWA's historical archive guidance states that beginning in 2013, the downloadable files contain highway bridges; the separate pre-2013 field filter is therefore not applied to remove post-2013 records. The primary annual inventory count in this audit is the number of Type 1 (`RECORD_TYPE_005A = 1`) records found in the archive members. A diagnostic calculation of the pre-2013 field filter is retained in the machine-readable manifest only; it is not the post-2013 inventory count and should not be used to subtract records.

The archive member set varies by year. It is not silently padded to a fixed 52-jurisdiction universe. Member-level coverage is recorded explicitly. Some years include Guam and/or the U.S. Virgin Islands; 2017 lacks a West Virginia member, and 2025 lacks Guam. These are archive-coverage observations requiring source-vintage/context review, not proof of physical inventory change.

## Annual results

| Year | Archive members | Type 1 records | Duplicate ID groups | Duplicate excess rows |
|---:|---:|---:|---:|---:|
| 2013 | 52 | 607,750 | 3 | 3 |
| 2014 | 52 | 610,748 | 2 | 2 |
| 2015 | 52 | 611,845 | 2 | 2 |
| 2016 | 52 | 614,387 | 4 | 4 |
| 2017 | 51 | 607,774 | 4 | 4 |
| 2018 | 53 | 616,096 | 4 | 4 |
| 2019 | 54 | 617,082 | 4 | 4 |
| 2020 | 54 | 618,456 | 1 | 1 |
| 2021 | 54 | 619,622 | 1 | 1 |
| 2022 | 54 | 620,669 | 3 | 3 |
| 2023 | 54 | 621,581 | 2 | 2 |
| 2024 | 54 | 623,218 | 2 | 2 |
| 2025 | 53 | 624,193 | 2 | 2 |

The 2025 archive count of 624,193 matches the previously recorded FHWA 2025 national inventory baseline. This is a useful reproduction check, not independent validation of all historical years or a statement about condition.

## Identifier diagnostics

A duplicate group is a raw Item 8 (`STRUCTURE_NUMBER_008`) value appearing more than once among Type 1 rows within the same jurisdiction member and year. Duplicate excess rows count occurrences beyond the first. The observed national totals are small (1–4 groups per year in this period), but these are identifier diagnostics only. They do not establish that the rows describe the same physical bridge, and no rows were deleted or deduplicated.

No Type 1 rows with unusable Item 49 length values were observed in these 2013–2025 members. This field was profiled as a quality diagnostic, not used as a post-2013 scope exclusion.

## Important caution: false continuity from archive totals

The 2017 archive has 51 members and 607,774 Type 1 records, materially below 2016's 614,387. The member list lacks West Virginia in 2017; this alone does not explain the full difference. 2018 rises to 616,096 while the member set changes again. These national totals must not be interpreted as clean physical entry/exit or deterioration signals until the member-set and jurisdiction-level discontinuities are resolved. Likewise, the 2025 member set is one short of 2019–2024 because Guam is absent from the scanned archive.

Annual NBI archive snapshots are reporting snapshots, not a complete physical asset event ledger. A count change can reflect physical additions/removals, scope, reporting, member coverage, identifier changes, or corrections. The bridge stock-and-flow model must keep these event classes distinct.

## Data integrity and reproducibility

The companion JSON manifest records, for every year:

- annual ZIP SHA-256 and byte size;
- every matching jurisdiction member name;
- encoding detected by the existing parser;
- header width;
- Type 1 record count;
- diagnostic historical-filter result;
- duplicate identifier group and excess-row counts.

No raw bridge records are committed. The archive hashes provide a reproducibility fingerprint for the local source files. Member-level results should be reproduced against the same archive bytes before any later reconciliation or model ingestion.

## Model treatment

1. Use the Type 1 counts as source-reported archive inventory observations for this post-2013 series, with annual member coverage attached.
2. Do not combine these totals with the pre-2013 filtered series without explicitly documenting the 2013 scope boundary.
3. Do not infer physical stock loss/gain from year-to-year totals until member coverage and jurisdiction discontinuities are reconciled.
4. Preserve repeated Item 8 values as observations; resolve physical identity only through a separate identity-link process.
5. Do not use these counts to calibrate deterioration or forecast condition transitions.

## Source basis

- FHWA, historical NBI ASCII download and highway-bridge filter guidance: https://www.fhwa.dot.gov/bridge/nbi/ascii160927.cfm
- FHWA, NBI ASCII archive landing pages: https://www.fhwa.dot.gov/bridge/nbi/
- Prior all-state pre-2013 audit: `docs/bridges/all-state-legacy-nbi-inventory-qa-2004-2012.md`

## Status

Archive profiling is complete for the 2013–2025 ZIPs present in the local research workspace. This is an archive QA result, not a validated longitudinal bridge panel, condition forecast, or publication-ready model output.

# Legacy NBI six-state archive QA: 2004–2025

**Status:** descriptive ingestion QA completed for the six-state pilot. This is not a national archive certification or a verified physical-asset panel.

## Scope and method

Inspected 22 annual FHWA legacy NBI ZIP archives (2004–2025) for CA, CO, MN, MS, PA, and TX: 132 expected state-year members. All 22 ZIP archives passed CRC validation and all 132 pilot members were present.

The scan:
- accepts two- or four-digit year suffixes in state member filenames;
- decodes UTF-8 with BOM first, falling back to Latin-1 only on UTF-8 decoding failure;
- parses comma-delimited rows with single-quote text qualification;
- counts record-type tokens exactly as present;
- flags duplicate Type 1 IDs using exact raw STRUCTURE_NUMBER_008 values, without merging or dropping records.

## Results

- 119 members decoded as UTF-8-sig; 13 required Latin-1.
- Header widths: 134 fields (2004–2015), 135 (2016), 137 (2017–2018), and 123 (2019–2025).
- One row-width exception: Pennsylvania 2024 has one long row (124 values against a 123-field header). Preserve it as raw malformed data; do not map it positionally.
- No blank Type 1 identifiers were observed in the pilot.
- Exact duplicate Type 1 identifier groups were observed in Minnesota, Pennsylvania, and Texas in selected years. These are duplicate *record identifier* flags, not proof of duplicate physical bridges.

## Material reconciliation warning

This fresh scan does not agree with the duplicate-ID summary in earlier exploratory project notes, which reported groups in some different state/year combinations (including Colorado and California). Treat the discrepancy as unresolved. Before using any duplicate table, reproduce both methods against identical archive bytes and document the exact row-selection, trimming, and key-comparison rules. Archive SHA-256 values should be the comparison key; the per-archive values and member counts are available in the working QA manifest from this run.

## Counts are not yet the highway-bridge inventory

The Type 1 totals from this pilot are raw source-record counts. Historical NBI archives can contain Type 1 records outside the model's highway-bridge scope. Apply the year-appropriate FHWA highway-bridge filter before comparing with published highway-bridge counts. In particular, do not interpret raw Type 1 count changes as physical entry or exit.

## Engineering interpretation

The pilot supports the archive reader's basic ability to retain encoding provenance and expose structural anomalies without silently coercing malformed rows. It does not establish stable bridge identity, comparable condition measurements, or validated deterioration transitions.

Next work:
1. Reproduce and reconcile the conflicting duplicate-ID outputs.
2. Apply the historical highway-bridge scope filter and compare annual state counts with FHWA/BTS published totals, preserving definition and vintage differences.
3. Investigate the Pennsylvania 2024 malformed row and the duplicate-ID cases before building identity links.
4. Extend QA to all states only after the pilot rules are stable.
5. Keep deterioration calibration blocked until identity, event linkage, measurement comparability, and validation requirements are met.

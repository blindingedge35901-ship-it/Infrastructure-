# Legacy NBI reader validation and early historical-panel QA — 2026-11-28

## Reader implementation

Added a year-aware archive reader at src/infrastructure_model/bridges/nbi_archive.py. It reads the original FHWA annual ZIP, hashes the exact ZIP bytes, runs ZIP CRC validation, reads each state member using its own CSV header, and retains raw values and source row ordinals. It creates a mapped field dictionary only when row width matches the member header. Malformed rows are retained, not repaired or discarded. Type 1 Structure Number duplicates are flagged and never collapsed.

Three synthetic unit tests cover raw value preservation and duplicate IDs, malformed-width retention, and invalid archive/header rejection. The tests passed locally. GitHub Actions run 46199495531 for commit fe60b4501724aa6b367fb360ca4d93035c9bd6a3 completed successfully.

## Real archive spot validation

The reader was run against six pilot state members (CO, MN, CA, PA, TX, MS) in the following original archives: 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2023, and the six-state 2025 subset.

Observed layout:
- 1992–2003 inspected files use 134-column headers.
- 2023 and 2025 inspected files use 123-column headers.
- This is evidence for year-aware header handling, not proof that every intervening year has the same layout.

Observed duplicate Type 1 Structure Number groups:
- 1995: Colorado 18, Pennsylvania 14, Mississippi 314.
- 1996: Mississippi 1.
- 1997: Mississippi 1.
- 1998: Mississippi 2.
- 1999: Mississippi 2.
- 2000: Mississippi 2.
Other inspected state-year files in this sample had no duplicate Type 1 ID groups. Duplicate groups are a QA flag only; their cause is not determined. Raw rows must be preserved as separate source observations.

Observed width exceptions in Type 1 records:
- Minnesota has short rows in multiple early years (including 1992–2003).
- Texas has long rows in multiple early years (including 1992–2000).
- Some other year/state members also contain exceptions; see the per-archive inspection outputs from this run.
- These rows must remain in raw staging. They are not eligible for ordinary header-to-field mapping until a year-specific explanation and handling rule are established.

## Correction to the prior 1992 audit

The first 1992 spot-check summary understated Texas Type 1 width exceptions. Re-running the source with the committed reader shows 46,755 Type 1 rows in Texas, of which 2 are longer than the 134-column header. The previous note's statement of one width exception and 46,754 valid-width Type 1 rows is withdrawn. The exact disposition of these two long rows and the prior workbook's 46,754 figure remain unresolved. Minnesota has 18,781 Type 1 rows, with 3 short rows; the 18,778 valid-width count agrees with the earlier workbook. The prior 1992 audit file should be read with this correction.

## Current panel status

This is parser validation and a set of year-spaced spot checks, not a completed 1992–2025 six-state panel. The existing workbook's annual values and adjacent-year exact-ID summaries have not yet been fully rebuilt and diffed from source archives. No physical asset identity, deterioration, treatment effect, or predictive parameter is inferred.

## Next steps

1. Materialize the remaining annual archives in controlled batches and run the reader across the six pilot states for every available year.
2. Save a compact machine-readable QA manifest with archive hashes, member counts, header widths, row counts, record-type counts, width exceptions, blank identifiers, and duplicate ID groups.
3. Rebuild annual state counts from raw archives and reconcile them to FHWA published counts and Blueprint v1.1.
4. Reproduce adjacent-year exact-ID matches as descriptive record linkage only; do not treat exact ID matches as verified physical identity.
5. Investigate duplicate ID groups and year-specific width exceptions before using affected records in model estimation.

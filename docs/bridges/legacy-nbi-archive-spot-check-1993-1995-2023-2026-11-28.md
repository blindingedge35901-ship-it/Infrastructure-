# Legacy NBI pilot archive spot-check: 1993, 1995 and 2023 — 2026-11-28

## Purpose

Supplement the 1992 source-recovery audit with three year-spaced archive spot-checks. This checks parser assumptions and identifies records that require preservation/triage before a full six-state annual rebuild.

## Archive integrity and fingerprints

| Year | File | Bytes | SHA-256 | ZIP members | ZIP integrity |
|---|---|---:|---|---:|---|
| 1993 | `1993del.zip` | 44,541,745 | `2a5355b517a1393a5a18ec395d6c6d4b54b0f1c95e81b2045e060217e954a4cc` | 52 | PASS |
| 1995 | `1995del.zip` | 46,500,542 | `32b5d2d897428d2213491f1aeb483835a72f1229ad5e42e02f42e4fd25574901` | 52 | PASS |
| 2023 | `2023del.zip` | 53,376,618 | `80a68391dbff55b25b1c8b6416f046ea30bd84ec4631bbd933c8d1d6ec0d0a3e` | 54 | PASS |

The 2023 SHA-256 exactly matches the consolidated acquisition register. 1993 and 1995 are likewise present as original Library archive files.

## Six-state row profile

Counts are direct parses using comma delimiter and single-quote text qualifier. Type 1 is counted separately. Width exceptions and duplicate Type 1 Structure Numbers are reported, not removed.

| Year | State | Header fields | All rows | Type 1 rows | Type 1 width exceptions | Duplicate Type 1 IDs |
|---|---|---:|---:|---:|---:|---:|
| 1993 | CO | 134 | 8,184 | 7,427 | 0 | 0 |
| 1993 | MN | 134 | 21,370 | 18,786 | 4 | 0 |
| 1993 | CA | 134 | 29,651 | 22,608 | 0 | 0 |
| 1993 | PA | 134 | 29,835 | 23,810 | 0 | 0 |
| 1993 | TX | 134 | 51,944 | 47,093 | 1 | 0 |
| 1993 | MS | 134 | 17,215 | 16,687 | 0 | 0 |
| 1995 | CO | 134 | 8,813 | 7,994 | 0 | 18 |
| 1995 | MN | 134 | 21,633 | 18,988 | 3 | 0 |
| 1995 | CA | 134 | 30,458 | 23,203 | 0 | 0 |
| 1995 | PA | 134 | 28,856 | 23,976 | 0 | 14 |
| 1995 | TX | 134 | 52,351 | 47,278 | 1 | 0 |
| 1995 | MS | 134 | 17,746 | 17,178 | 0 | 314 |
| 2023 | CO | 123 | 8,954 | 8,954 | 0 | 0 |
| 2023 | MN | 123 | 13,502 | 13,502 | 0 | 0 |
| 2023 | CA | 123 | 25,818 | 25,818 | 0 | 0 |
| 2023 | PA | 123 | 23,257 | 23,257 | 0 | 0 |
| 2023 | TX | 123 | 56,313 | 56,313 | 0 | 0 |
| 2023 | MS | 123 | 16,756 | 16,756 | 0 | 0 |

## Material observations

### Year-aware layout

The six-state files in 1993 and 1995 have 134 header fields. The 2023 six-state files have 123 fields. This confirms that a single fixed-width CSV-row expectation across all archive years would be invalid.

### 1995 duplicate Type 1 Structure Numbers

The 1995 files contain repeated Type 1 Structure Numbers in three pilot states: Colorado 18 duplicate groups, Pennsylvania 14, Mississippi 314. Inspection of examples shows that duplicate-key rows can have materially different attributes and values, including route, county, coordinates, inspection date, condition-related fields and update metadata. They are not safe to collapse as exact duplicate rows.

The duplicates must remain separate source observations in raw staging. The eventual observation key must include source vintage and source-row ordinal in addition to the raw Structure Number. Bridge identity resolution must separately investigate whether repeated IDs represent source duplication, route/record semantics, correction history, or other agency reporting behavior. No interpretation is assigned here.

### 2023 archive

All six 2023 pilot files have 123 columns, all rows are Type 1, all rows match header width, and no duplicate Type 1 Structure Numbers were found. The archive fingerprint matches the prior acquisition register, independently confirming that this is the same source archive previously audited.

## Required ingestion controls

1. Preserve each annual source file and archive fingerprint.
2. Preserve every parsed row, including malformed-width and repeated-ID rows.
3. Use `(source_year, state, source_member, source_row_ordinal)` as immutable source-observation provenance; do not use Structure Number alone as a raw-row primary key.
4. Store raw Structure Number exactly, including whitespace and leading zeros. Any trimmed/canonical key is a separate derived field with a documented transform.
5. Run duplicate-key QA per year and state, then inspect the full duplicate group before any exclusion or merge.
6. Keep annual record type and bridge-scope eligibility separate from parser validity.
7. Continue validating each year's header and field semantics against the applicable FHWA Coding Guide.

## Evidence boundary

Observed: ZIP integrity, archive hashes, member counts, CSV header lengths, row counts, Type 1 counts, row-width exceptions and duplicate Type 1 Structure Number groups for the six pilot states in 1993, 1995 and 2023. Example duplicate rows were compared field by field.

Not established: cause of duplicate IDs, physical identity, full-year archive reconciliation against all published state counts, semantic correctness of every field, or complete 1992–2025 panel reproduction.

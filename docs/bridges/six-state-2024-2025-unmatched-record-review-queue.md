# Six-state 2024–2025 unmatched NBI record review queue

## Purpose

This review queue isolates one-year-only Type 1 National Bridge Inventory (NBI) records from six state files so they can be investigated for possible structure-number changes, record corrections, inventory scope changes, or genuine physical additions/removals. It is a screening aid, not a bridge identity determination.

## Scope and method

- States: California (CA), Colorado (CO), Minnesota (MN), Mississippi (MS), Pennsylvania (PA), and Texas (TX).
- Vintages: 2024 and 2025 FHWA annual archive ZIPs.
- Record scope: rows with `RECORD_TYPE_005A = 1`.
- Identity key used for this screen: jurisdiction code plus the exact raw `STRUCTURE_NUMBER_008` value. Leading zeros and padding are preserved.
- Parsing: comma-delimited records with single-quote text qualification and `doublequote=False`, consistent with the corrected archive reader.
- Duplicate keys: none in these six state Type 1 subsets in either year; every row therefore participates in the unique-key comparison.

## Results

| Measure | Count |
|---|---:|
| 2024 Type 1 rows | 145,112 |
| 2025 Type 1 rows | 145,492 |
| Exact keys present in both years | 144,057 |
| 2024-only keys | 1,055 |
| 2025-only keys | 1,435 |

The exact-key continuity rates are 99.27% of 2024 rows and 99.01% of 2025 rows. These are record-key continuity measures, not physical bridge survival or turnover rates.

### Unmatched records by state

| State | 2024-only | 2025-only |
|---|---:|---:|
| CA | 72 | 199 |
| CO | 52 | 77 |
| MN | 142 | 161 |
| MS | 162 | 134 |
| PA | 184 | 199 |
| TX | 443 | 665 |
| **Total** | **1,055** | **1,435** |

## Interpretation limits

- A 2024-only key is not proof that a bridge was removed, closed, or ceased to exist.
- A 2025-only key is not proof that a new bridge was physically built or entered service.
- An exact key match is not proof of physical identity; structure numbers can be reused or corrected.
- Unmatched keys may reflect structure-number changes, jurisdiction or reporting changes, record corrections, archive differences, or actual physical inventory events.
- This queue does not automatically pair unmatched records across years and does not assign probabilities or identity confidence scores.
- Coordinates are retained as raw source strings. They have not been decoded, normalized, or used for spatial matching.
- No deterioration or condition-transition inference is made from this identity screen.

## Review workflow

1. Preserve each source record and its original raw identifier.
2. Search official FHWA/state bridge records for prior/current structure-number references.
3. Compare jurisdiction, county, route carried, feature crossed, location description, coordinates after independently verified decoding, year built, owner/maintenance, and geometry.
4. Record each proposed link with evidence, source, reviewer, and disposition.
5. Keep unresolved cases unresolved. Do not convert a likely link into a confirmed physical identity without adequate evidence.
6. Only after identity adjudication should records enter a longitudinal condition or stock/flow panel.

## Reproducible companion file

The companion CSV `2024_2025_six_state_unmatched_record_queue.csv` contains all 2,490 unmatched source records, with status, vintage, state, exact raw structure number, and selected source attributes (county, feature crossed, facility carried, location, raw latitude/longitude, year built, owner, maintenance, ADT, and deck area). It is a working review file; source values are not normalized or corrected.

## Evidence classification

- **Observed/source-reported:** source-year Type 1 records and their raw fields.
- **Calculated/derived:** exact-key intersections, unmatched counts, and continuity percentages.
- **Unknown/unresolved:** physical identity and the cause of every unmatched key.

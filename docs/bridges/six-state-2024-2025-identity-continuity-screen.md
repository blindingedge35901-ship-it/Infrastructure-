# Six-State NBI Adjacent-Year Identity and Condition Screen (2024–2025)

**Status:** Reproducible exploratory QA screen completed from the original annual archive ZIPs. Exact-key continuity is measured; physical-asset identity is not adjudicated.
**Research date:** 2026-11-30
**Scope:** Type 1 records for Colorado, Minnesota, California, Pennsylvania, Texas, and Mississippi in the 2024 and 2025 FHWA NBI annual ZIP archives.
**Purpose:** Establish a fresh record-level baseline for the next identity-resolution and condition-history work.

## Executive finding

Across the six-state sample, 145,112 Type 1 records were parsed in 2024 and 145,492 in 2025. Exact raw Item 8 structure-number matching produced 144,057 one-to-one key matches:

- 99.27% of 2024 Type 1 rows have an exact key in 2025.
- 99.01% of 2025 Type 1 rows have an exact key in 2024.
- 1,055 2024 keys are absent in 2025.
- 1,435 2025 keys are absent in 2024.
- No repeated Type 1 Item 8 keys were found in either vintage in these six jurisdiction files.

These are **exact identifier continuity results only**. The unmatched keys are not confirmed physical exits or entries. They may include renumbering, scope changes, reporting changes, replacements, corrections, or unresolved identity cases. Likewise, an exact Item 8 match does not prove that the physical structure remained unchanged.

Among the 144,057 exact-key matches, at least one of the four legacy component-condition fields changed in 17,294 records (12.0%). This is a change in reported values, not a measured deterioration rate. Condition snapshots can reflect inspections performed since the previous submission and are not universally linked to one specific inspection event.

## Method

- Read the original `2024del.zip` and `2025del.zip` archive bytes from the retained local archive set.
- Selected the six pilot jurisdictions: CO, MN, CA, PA, TX, MS.
- Parsed each jurisdiction's annual text member using the FHWA comma-delimited convention: comma delimiter, single-quote text qualifier, and `doublequote=False`.
- Decoded UTF-8 with BOM first, falling back to Latin-1 only when UTF-8 decoding failed.
- Retained rows where `RECORD_TYPE_005A == 1`.
- Used the raw `STRUCTURE_NUMBER_008` string as the exact-match key. No trimming, case folding, numeric conversion, or leading-zero normalization was applied.
- Counted exact one-to-one matches, unmatched keys, and raw duplicate-key excess rows.
- For exact-key matches, compared selected location, geometry, asset-attribute, inspection-date, and component-rating fields as raw strings.
- Did not use fuzzy matching, coordinates, route descriptions, or any probabilistic identity score to auto-link unmatched records.

The comparison is a two-vintage screening exercise, not a complete longitudinal panel or official FHWA identity crosswalk.

## Jurisdiction results

| State | 2024 Type 1 | 2025 Type 1 | Exact common keys | 2024-only keys | 2025-only keys | Component fields changed on at least one exact match |
|---|---:|---:|---:|---:|---:|---:|
| Colorado | 8,965 | 8,990 | 8,913 | 52 | 77 | 1,898 (21.29%) |
| Minnesota | 13,532 | 13,551 | 13,390 | 142 | 161 | 1,040 (7.77%) |
| California | 25,848 | 25,975 | 25,776 | 72 | 199 | 5,432 (21.07%) |
| Pennsylvania | 23,299 | 23,314 | 23,115 | 184 | 199 | 1,886 (8.16%) |
| Texas | 56,729 | 56,951 | 56,286 | 443 | 665 | 5,200 (9.24%) |
| Mississippi | 16,739 | 16,711 | 16,577 | 162 | 134 | 1,838 (11.09%) |
| **Total** | **145,112** | **145,492** | **144,057** | **1,055** | **1,435** | **17,294 (12.00%)** |

The component-change column is the number of exact-key matched records with at least one changed value among deck, superstructure, substructure, or culvert condition. A record can change in more than one component; per-component counts therefore must not be added to obtain the number of affected records.

## Component condition value changes among exact-key matches

| State | Deck | Superstructure | Substructure | Culvert |
|---|---:|---:|---:|---:|
| Colorado | 1,003 | 1,000 | 875 | 187 |
| Minnesota | 341 | 359 | 401 | 244 |
| California | 2,586 | 2,657 | 2,888 | 301 |
| Pennsylvania | 815 | 823 | 716 | 145 |
| Texas | 1,422 | 1,594 | 1,959 | 1,274 |
| Mississippi | 678 | 671 | 893 | 217 |
| **Total** | **6,845** | **7,104** | **7,732** | **2,368** |

These are raw field-value differences, including any change between numeric ratings and codes such as `N`. They have not been normalized into ordinal transitions. Before modeling, the source-era and configuration-dependent validation rules must be applied. A change from `N` to a numeric rating is not a numeric deterioration step.

## Additional observations

### Inspection date is not submission year

The legacy `DATE_OF_INSPECT_090` field changed for many exact-key matches between the two annual snapshots:

| State | Records with changed Item 90 |
|---|---:|
| Colorado | 4,616 |
| Minnesota | 6,437 |
| California | 11,938 |
| Pennsylvania | 10,629 |
| Texas | 26,127 |
| Mississippi | 9,059 |

The field is a legacy month/year code. Preserve its raw value and decode it under the year-specific field definition. Do not treat a change in the annual submission as an annual inspection, and do not infer an exact day from a month/year code.

### Coordinates require a dedicated parser and validation

Raw latitude/longitude strings changed frequently among exact-key matches, particularly in Texas. The raw fields are encoded coordinate strings, not ordinary decimal-degree values. Direct integer subtraction is not a valid distance calculation. No coordinate-based match or movement conclusion is made in this screen.

Before using coordinates for identity resolution, implement and test the year-specific coordinate decoder, validate hemisphere/format conventions, and flag implausible jumps. Coordinate changes may reflect correction, precision, encoding, or actual record changes; they are not self-explanatory.

### Row-width QA

The six-state 2024 files had 123 header fields. Five jurisdictions had no row-width exceptions. Pennsylvania had one 124-value row, retained and flagged rather than silently repaired. The six 2025 files had 123 header fields and no row-width exceptions.

This preserves the previously identified Pennsylvania 2024 anomaly; it is not treated as a confirmed extra data field or as permission to shift/map the row heuristically.

## Interpretation and model disposition

1. **Exact Item 8 match:** Evidence of record-key continuity between two submitted records. It is a useful first-stage link, not final proof of physical identity.
2. **2024-only / 2025-only key:** Candidate unmatched record. Do not classify as physical entry or exit without checking official structure-number-change history, scope, location, route, geometry, and predecessor/successor evidence.
3. **Condition value change:** A reported condition-field difference between two submissions. Do not assign it to a specific inspection or intervention without an explicit or documented temporal association.
4. **Attribute or coordinate change:** Preserve both source values. Do not assume either a physical modification or a data error without corroboration.
5. **Multiple submittals:** This screen contains the annual archive member rows supplied for each jurisdiction. It does not establish that all within-year submittal history is represented as a distinct event stream.

No identity links were promoted to confirmed physical-asset links, no inventory events were assigned, and no deterioration coefficients were estimated.

## Next work

1. Build a candidate queue for the 1,055 2024-only and 1,435 2025-only keys.
2. Retrieve and compare official structure-number-change history and InfoBridge latest-year-number associations where accessible; retain both as sourced evidence, not unquestioned truth.
3. Implement a validated coordinate decoder before any spatial matching.
4. Add candidate comparisons using county, location, intersected feature, carried facility, route/milepoint, year built, material/design, span count, length, deck width, and coordinates.
5. Separate renumbering, jurisdiction/scope transfer, physical replacement, new construction, removal, correction, and unresolved cases.
6. Link condition snapshots to inspection events only through explicit source linkage or a documented temporal association with confidence and ambiguity flags.
7. Extend the same reproducible screen backward across adjacent years after the full record-level source panel is available.

## Related model rules

- [Bridge stock-and-flow specification](stock-and-flow-model-specification.md)
- [Identity and longitudinal observation test cases](identity-and-longitudinal-observation-test-cases.md)
- [Inspection-condition observation relationship audit](inspection-condition-observation-relationship-audit.md)
- [Historical inspection-event reconstruction audit](historical-inspection-event-reconstruction-audit.md)
- [Historical panel readiness and source-asset availability audit](historical-panel-readiness-and-source-asset-audit-2026-11-28.md)
- [State-level identifier discontinuity audit](state-level-identifier-discontinuity-audit.md)

**Publication status:** Internal QA and research only. Not approved for public-facing predictive claims.

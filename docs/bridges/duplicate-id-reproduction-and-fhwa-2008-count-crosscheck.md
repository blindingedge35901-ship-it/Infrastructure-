# Duplicate-ID Reproduction and FHWA 2008 Count Cross-Check

**Prepared:** 2026-11-28  
**Status:** Reproduced locally against the pinned six-state archive set; earlier apparent duplicate-summary discrepancy was an analysis/reporting error and is retracted.

## Executive findings

1. FHWA's official 2008 ASCII archive page publishes Item 5A=1 counts. Raw Type 1 counts independently read from the local 2008 archive match the published values for all six pilot states.
2. The historical highway-bridge filter produces lower counts. This is expected: FHWA instructs users to apply Items 5A, 49, 112, and 42A to isolate highway bridges. Do not compare filtered highway counts to raw Type 1 counts.
3. The duplicate-ID summary in the original local QA manifest **does reproduce**. An independent re-read of all 132 pilot state-year members (six states × 22 years, 2004–2025) returned exactly the same duplicate-group and duplicate-excess-row counts as the manifest.
4. A prior version of this audit incorrectly claimed duplicate groups in California and Colorado and asserted a manifest discrepancy. That claim was not supported by the actual archive reproduction. It is explicitly withdrawn here. The earlier six-state archive QA report's duplicate findings remain valid on the evidence checked.

## Official FHWA 2008 Type 1 count comparison

FHWA's 2008 archive page reports these Item 5A=1 counts:

| State | FHWA published Type 1 | Local raw Type 1 | Difference |
|---|---:|---:|---:|
| California | 24,489 | 24,489 | 0 |
| Colorado | 8,614 | 8,614 | 0 |
| Minnesota | 19,822 | 19,822 | 0 |
| Mississippi | 17,049 | 17,049 | 0 |
| Pennsylvania | 22,386 | 22,386 | 0 |
| Texas | 50,646 | 50,646 | 0 |

This is a raw Item 5A=1 count comparison. It is not the filtered highway-bridge count.

FHWA's archived instructions state that historical files must be filtered to Item 5A=1, Item 49 >= 6.1 metres, Item 112=Y, and Item 42A in {1,4,5,6,7,8}; from 2013 onward, only highway bridges are written to the download file.

Sources:
- FHWA, [2008 Download NBI ASCII files](https://www.fhwa.dot.gov/bridge/nbi/ascii2008.cfm)
- FHWA, [Download NBI ASCII files, historical filter instructions](https://www.fhwa.dot.gov/bridge/nbi/ascii160927.cfm)

## 2008 filtered highway counts

| State | Raw Type 1 | Historical highway filter | Difference |
|---|---:|---:|---:|
| California | 24,489 | 24,412 | 77 |
| Colorado | 8,614 | 8,408 | 206 |
| Minnesota | 19,822 | 13,125 | 6,697 |
| Mississippi | 17,049 | 17,024 | 25 |
| Pennsylvania | 22,386 | 22,349 | 37 |
| Texas | 50,646 | 50,603 | 43 |

The large Minnesota difference is the result of applying the highway-bridge inclusion criteria to the broader Type 1 population. It is not a newly discovered physical inventory loss. The separate 2008-to-2009 Minnesota discontinuity must be assessed on the same filtered scope in each year.

## Duplicate-ID reproduction

The independent reproduction re-read the exact local archive ZIPs and applied the following method:
- exact raw Item 5A token equals `1`;
- exact raw Item 8 structure-number string used as key;
- duplicate groups counted where a key occurs more than once;
- duplicate excess rows are the sum of occurrences beyond the first;
- no case folding, trimming, row dropping, or physical-asset merging.

The independent results matched the stored QA manifest for **all 132 state-year members** across CA, CO, MN, MS, PA, and TX for 2004–2025: zero member-level differences in duplicate-group counts and duplicate-excess-row counts.

Duplicate groups observed in the 2004–2012 pilot:

| Year | CA | CO | MN | MS | PA | TX |
|---:|---:|---:|---:|---:|---:|---:|
| 2004 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2005 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2006 | 0 | 0 | 3 | 0 | 1 | 6 |
| 2007 | 0 | 0 | 3 | 0 | 1 | 6 |
| 2008 | 0 | 0 | 3 | 0 | 1 | 6 |
| 2009 | 0 | 0 | 2 | 0 | 1 | 6 |
| 2010 | 0 | 0 | 0 | 0 | 0 | 6 |
| 2011 | 0 | 0 | 0 | 0 | 0 | 6 |
| 2012 | 0 | 0 | 0 | 0 | 0 | 6 |

These are duplicate *identifier groups*, not duplicate rows and not evidence of duplicated physical bridges. The independent reproduction confirms the manifest's counts; it does not establish what those repeated IDs mean physically.

### Correction to the prior version of this audit

The previous version of this document incorrectly listed California and Colorado duplicate groups in 2004–2009 and claimed the earlier manifest disagreed. That table and conclusion were erroneous. The independent re-read of the archive members and comparison to the saved manifest shows no discrepancy. The earlier six-state QA document's duplicate summary should remain in force unless a future, separately documented test identifies a specific defect.

## Remaining work

- Add regression fixtures containing known duplicate Item 8 identifiers and verify exact group/excess counts in the parser test suite.
- Preserve duplicate records. Identity resolution requires additional bridge attributes, geography, predecessor/successor evidence, and confidence scoring.
- Obtain and parse the FHWA Bridges by NHS and State dataset as a separate annual benchmark, preserving publication year, NHS status, and data vintage. It is not interchangeable with raw Type 1 counts.
- Investigate the Pennsylvania 2024 long row independently; it is a separate schema/row-width issue, not evidence of a duplicate-ID defect.

## Scope caution: FHWA NHS/state dataset

The FHWA “Bridges by NHS and State” summary describes annual counts by state and NHS status beginning in 2000. Its metadata defines Year as year of data publication and temporal coverage as 2000–2025. Before joining it to NBI archive years, confirm whether its “on NHS” and “off NHS” categories sum to the same highway-bridge population as the historical NBI filter for each vintage. Do not silently assume equivalence.

Dataset:
- [FHWA Bridges by NHS and State](https://data.transportation.gov/Roadways-and-Bridges/Bridges-by-NHS-and-State/d7et-c3c5)

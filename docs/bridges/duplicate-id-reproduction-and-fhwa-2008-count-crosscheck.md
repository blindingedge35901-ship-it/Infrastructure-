# Duplicate-ID Reproduction and FHWA 2008 Count Cross-Check

**Prepared:** 2026-11-28  
**Status:** Local reproduction on pinned archive bytes; root cause of prior QA manifest discrepancy unresolved.

## Executive findings

1. FHWA's official 2008 ASCII archive page publishes Type 1 (Item 5A=1) state counts. The raw Type 1 counts independently read from the local 2008 archive match the published values for all six pilot states.
2. The 2008 historical highway-bridge filter produces lower counts. This is expected: FHWA's published archive page separately instructs users to apply Items 5A, 49, 112, and 42A to isolate highway bridges. Do not compare filtered highway counts to raw Type 1 counts.
3. Re-running duplicate detection against the local archives reproduces duplicate groups in Colorado and California as well as Minnesota, Pennsylvania, and Texas. This conflicts with the previously committed six-state QA summary.
4. The archive SHA-256 values for 2004 and 2008 match the prior local QA manifest. Therefore, different archive bytes do not explain the observed duplicate-summary discrepancy. The precise cause remains unresolved pending a code-path replay of the earlier manifest generation.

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

The large Minnesota difference is not a newly discovered physical inventory loss. It is the direct consequence of applying the historical highway-bridge inclusion criteria to the broader Type 1 population. The 2008-to-2009 Minnesota discontinuity remains a separate issue and must be assessed on the same filtered scope in each year.

## Duplicate-ID reproduction

Method used in this reproduction:
- exact raw Item 5A token equals `1`;
- exact raw Item 8 structure-number string used as key;
- duplicate groups counted where a key occurs more than once;
- duplicate excess rows are the sum of occurrences beyond the first;
- no case folding, trimming, row dropping, or physical-asset merging.

Observed duplicate groups in the six-state Type 1 population:

| Year | CA | CO | MN | MS | PA | TX |
|---:|---:|---:|---:|---:|---:|---:|
| 2004 | 0 | 5 | 0 | 0 | 0 | 0 |
| 2005 | 0 | 5 | 0 | 0 | 0 | 0 |
| 2006 | 0 | 6 | 3 | 0 | 1 | 6 |
| 2007 | 0 | 6 | 3 | 0 | 1 | 6 |
| 2008 | 1 | 7 | 3 | 0 | 1 | 6 |
| 2009 | 0 | 7 | 2 | 0 | 1 | 6 |
| 2010 | 0 | 0 | 0 | 0 | 0 | 6 |
| 2011 | 0 | 0 | 0 | 0 | 0 | 6 |
| 2012 | 0 | 0 | 0 | 0 | 0 | 6 |

The counts above are duplicate *groups*, not duplicate rows and not evidence of duplicated physical bridges. For this set of results, each duplicate group has two occurrences, so duplicate excess rows equal the group count.

The earlier local QA manifest reports zero duplicate groups for some of the same archive/member combinations, including Colorado 2004, despite identical archive SHA-256 values. This is a genuine reproducibility defect in the prior QA record or its generating code path. Do not use either duplicate summary as an authoritative identity-resolution instruction until the original manifest-generation run is replayed and its exact code, row selection, and counters are verified.

## Immediate corrective actions

- Re-run the committed parser against the pinned 2004–2012 archives and compare each member manifest to an independent implementation.
- Add regression fixtures containing known duplicate Item 8 identifiers and verify exact group/excess counts.
- Amend the prior six-state QA report only after the reproduction is complete; preserve its prior state and document the correction.
- Keep duplicate records intact. Identity resolution requires additional bridge attributes, geography, predecessor/successor evidence, and confidence scoring.
- Obtain and parse the FHWA Bridges by NHS and State dataset as a separate annual benchmark, preserving publication year, NHS status, and data vintage. It is not interchangeable with the archive's raw Type 1 counts.

## Scope caution

The FHWA “Bridges by NHS and State” summary describes annual counts by state and NHS status beginning in 2000. Its metadata identifies Year as year of data publication and its temporal coverage as 2000–2025. A benchmark join must first confirm whether its “on NHS” and “off NHS” categories sum to the same highway-bridge population as the historical NBI filter for each vintage. Do not silently assume equivalence.

Dataset:
- [FHWA Bridges by NHS and State](https://data.transportation.gov/Roadways-and-Bridges/Bridges-by-NHS-and-State/d7et-c3c5)

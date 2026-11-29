# NBI Inventory QA Reconciliation: Archive Manifest vs. Continuity Screen

**Status:** Reconciliation finding; unresolved discrepancies are quarantined from model inputs.  
**Scope:** National Type 1 archive counts, 2004–2025.  
**Purpose:** Prevent exploratory continuity-screen counts from silently replacing the year-versioned archive QA baseline.

## Executive finding

The exploratory state-year continuity screen and the previously committed archive QA outputs do not fully reproduce one another. The difference is small in most years, but the 2017 post-2013 result is a major exception. The continuity screen is therefore a lead-generation artifact only. It is not an approved national inventory series and must not be used to infer physical stock flows or calibrate forecasts.

## Comparisons

### 2004–2012

The continuity screen reports these national raw Type 1 totals. The earlier all-state archive QA reports raw Type 1 totals as follows:

| Year | Continuity screen | Earlier archive QA | Screen minus QA |
|---:|---:|---:|---:|
| 2004 | 607,338 | 607,335 | +3 |
| 2005 | 608,297 | 608,295 | +2 |
| 2006 | 609,876 | 609,874 | +2 |
| 2007 | 612,204 | 612,202 | +2 |
| 2008 | 613,764 | 613,762 | +2 |
| 2009 | 608,419 | 608,417 | +2 |
| 2010 | 604,493 | 604,492 | +1 |
| 2011 | 605,103 | 605,102 | +1 |
| 2012 | 607,380 | 607,379 | +1 |

The continuity screen did not apply the pre-2013 highway-bridge filter. Its raw Type 1 totals are not comparable to the filtered highway-bridge totals in the earlier QA report. The small raw-count differences above remain unexplained and require parser/member-level reconciliation.

### 2013–2025

The continuity screen totals and the committed post-2013 QA manifest compare as follows:

| Year | Continuity screen | QA manifest | Screen minus manifest |
|---:|---:|---:|---:|
| 2013 | 607,751 | 607,750 | +1 |
| 2014 | 610,749 | 610,748 | +1 |
| 2015 | 611,845 | 611,845 | 0 |
| 2016 | 614,387 | 614,387 | 0 |
| 2017 | 615,002 | 607,774 | +7,228 |
| 2018 | 616,096 | 616,096 | 0 |
| 2019 | 617,084 | 617,082 | +2 |
| 2020 | 618,456 | 618,456 | 0 |
| 2021 | 619,622 | 619,622 | 0 |
| 2022 | 620,669 | 620,669 | 0 |
| 2023 | 621,581 | 621,581 | 0 |
| 2024 | 623,218 | 623,218 | 0 |
| 2025 | 624,193 | 624,193 | 0 |

The committed manifest records 51 archive members in 2017, while the continuity screen says 52. The 2017 total difference is therefore a high-priority extraction/member-set discrepancy, not a plausible physical inventory change. The exact member list and raw per-member counts must be inspected before assigning a cause.

The 2013 and 2014 one-record differences and 2019 two-record difference also remain unresolved. Exact archive hashes in the QA manifest provide a reproducible source-vintage anchor; any reconciliation must use those same archive bytes.

## Required resolution procedure

1. Treat the committed archive QA manifest as the current reproducibility anchor, not as infallible ground truth.
2. Re-open the exact annual ZIP bytes identified by the manifest SHA-256 and independently enumerate every member.
3. Compare exact member names, jurisdiction codes, record counts, header widths, encodings, and Type 1 row counts between the two extraction implementations.
4. For 2017, identify the member present in one result but absent in the other, or identify the parser/counting difference if member sets match.
5. For 2004–2012, compare raw Type 1 counts first, before applying the highway filter. Then compare the four historical filter fields separately.
6. For 2013, 2014, and 2019, locate the exact row-level difference; do not assume it is a duplicate or a data correction.
7. Add regression tests for each resolved discrepancy and regenerate the affected QA outputs from a single documented parser/version.
8. Preserve the prior outputs and record any supersession explicitly. Never overwrite a source-vintage result without a reconciliation record.

## Model treatment pending resolution

- **Observed/source-reported:** Published FHWA archive totals and exact archive-member contents, each tied to a named vintage.
- **Calculated/derived:** Recomputed row counts from a documented parser and filter implementation.
- **Unresolved:** The discrepancies listed above.
- Do not use the continuity-screen totals as physical inventory stocks.
- Do not interpret differences between annual totals as construction, removal, replacement, or deterioration.
- Do not calibrate stock-flow or condition-transition parameters from this series until member-level reconciliation and identity/event reconstruction are complete.

## Source artifacts

- [Exploratory state-year continuity screen](state-year-type1-continuity-screen-2004-2025.md)
- [All-state legacy NBI inventory QA report, 2004–2012](legacy-nbi-all-state-inventory-qa-2004-2012.md)
- [Post-2013 all-jurisdiction NBI inventory QA manifest](../../data/bridges/post2013_nbi_all_jurisdiction_qa.json)
- [State-level identifier discontinuity audit](state-level-identifier-discontinuity-audit.md)

**Publication status:** Internal model QA only. Not approved as a public-facing finding.


## Resolution update: 2017 West Virginia member (2026-11-29)

The 2017 discrepancy is resolved. The original ZIP archive SHA-256 is
`1e7a751f29ac3ff26d3c719195766260455464cc30082f035c3ea58b9d7d173c`,
matching the hash already recorded in the manifest. The archive contains
`WV.txt`, rather than the usual year-suffixed `WV17.txt` filename.

The archive has 52 jurisdiction members. The prior member-discovery pattern
recognized only 51 because it required the year suffix. The omitted
`WV.txt` file contains 7,228 data rows, all with
`RECORD_TYPE_005A = 1`. It contains no repeated Item 8 structure numbers
within that member. Adding West Virginia changes the national Type 1 count
from 607,774 to **615,002**, and the member count from 51 to **52**.
The existing four duplicate-ID groups and four excess duplicate rows are
unchanged by this addition.

The machine-readable post-2013 manifest has been corrected accordingly.
This resolves the 2017 +7,228 discrepancy between the continuity screen and
the previous manifest; it does not resolve the smaller differences in 2013,
2014, or 2019, nor the 2004–2012 raw-count differences. Those remain open.

**Disposition:** 2017 corrected manifest count is a calculated/derived result
from the exact archived ZIP, with archive hash retained. Do not interpret the
year-over-year count movement as physical stock flow without identity and
event reconciliation.

# NBI Inventory QA Reconciliation: Corrected Archive Counts (2004–2025)

**Status:** The two known extraction discrepancies described in the prior reconciliation are resolved by the West Virginia member-discovery correction and the FHWA quote-parser correction. This document supersedes the earlier comparison tables below; it does not certify the archive counts as deduplicated physical-bridge stocks.
**Scope:** National Type 1 archive counts from annual FHWA NBI ZIPs, 2004–2025.
**Use:** Internal inventory QA and reproducibility. Not a physical stock-flow series or a calibrated model input.

## Executive finding

The previous reconciliation compared an exploratory continuity screen with archive QA outputs that contained extraction defects. Two causes have since been identified and corrected:

1. **2017 West Virginia member discovery:** The 2017 archive contains `WV.txt`, without the usual year suffix. The earlier member selector omitted it. The member contains 7,228 Type 1 rows. The corrected archive contains 52 members and 615,002 Type 1 records.
2. **FHWA CSV quote handling:** FHWA's comma-delimited NBI files use a single quote as text qualifier. The reader now explicitly uses `quotechar="'"` and `doublequote=False`. This prevents doubled apostrophes in source text from swallowing delimiters and shifting fields.

After these corrections, the archive Type 1 totals match the independent continuity screen for every year from 2004 through 2025. This is a reconciliation of extracted record counts, not proof that each row represents a unique physical bridge or that year-to-year changes represent additions and removals.

## Corrected national Type 1 counts

| Year | Type 1 records | Archive members |
|---:|---:|---:|
| 2004 | 607,338 | 52 |
| 2005 | 608,297 | 52 |
| 2006 | 609,876 | 52 |
| 2007 | 612,204 | 52 |
| 2008 | 613,764 | 52 |
| 2009 | 608,419 | 52 |
| 2010 | 604,493 | 52 |
| 2011 | 605,103 | 52 |
| 2012 | 607,380 | 52 |
| 2013 | 607,751 | 52 |
| 2014 | 610,749 | 52 |
| 2015 | 611,845 | 52 |
| 2016 | 614,387 | 52 |
| 2017 | 615,002 | 52 |
| 2018 | 616,096 | 53 |
| 2019 | 617,084 | 54 |
| 2020 | 618,456 | 54 |
| 2021 | 619,622 | 54 |
| 2022 | 620,669 | 54 |
| 2023 | 621,581 | 54 |
| 2024 | 623,218 | 54 |
| 2025 | 624,193 | 53 |

Member counts vary as the archive's jurisdiction coverage changes. They should not be forced to a constant 52.

## Corrected 2004–2012 historical highway-filter counts

These are derived counts using the historical filter documented in the legacy QA manifest:

- `RECORD_TYPE_005A == 1`
- `STRUCTURE_LEN_MT_049 >= 6.1` metres
- `BRIDGE_LEN_IND_112 == Y`
- `SERVICE_ON_042A` in `[1, 4, 5, 6, 7, 8]`

| Year | Type 1 records | Historical highway filter |
|---:|---:|---:|
| 2004 | 607,338 | 594,100 |
| 2005 | 608,297 | 595,668 |
| 2006 | 609,876 | 597,561 |
| 2007 | 612,204 | 599,880 |
| 2008 | 613,764 | 601,506 |
| 2009 | 608,419 | 603,310 |
| 2010 | 604,493 | 604,493 |
| 2011 | 605,103 | 605,103 |
| 2012 | 607,380 | 607,380 |

The 2008 Type 1 and historical highway-filter totals match the FHWA-published 2008 archive counts.

## Disposition of prior discrepancies

- **2004–2012:** The former one-to-three-record raw Type 1 differences are resolved. Corrected archive totals match the continuity screen in all nine years.
- **2013:** Corrected Type 1 count is 607,751; the prior manifest value 607,750 was one low.
- **2014:** Corrected Type 1 count is 610,749; the prior manifest value 610,748 was one low.
- **2017:** Corrected Type 1 count is 615,002; the prior manifest omitted the 7,228-row West Virginia member.
- **2019:** Corrected Type 1 count is 617,084; the prior manifest value 617,082 was two low.
- **Other 2015–2016 and 2018, 2020–2025 totals:** The corrected parser did not change their Type 1 totals.

The original archive hashes and byte counts remain the source-vintage anchors. The fixes change member discovery and parsing behavior, not the archived source bytes.

## QA limits and model treatment

- These are **archive Type 1 record counts**, not deduplicated physical bridge counts.
- The pre-2013 highway-filter totals are a separate derived population and must not be conflated with raw Type 1 totals.
- Duplicate Item 8 diagnostics are exact source-key diagnostics. They are not proof of duplicate physical structures. The post-2013 duplicate diagnostics were separately checked for the affected years inspected; the pre-2013 duplicate diagnostics should remain treated as provisional until explicitly re-audited under the corrected parser.
- The 2024 Pennsylvania one-row width anomaly remains preserved and flagged; it is not silently repaired.
- Annual snapshot count differences must not be interpreted as construction, replacement, removal, or closure without asset identity and event reconciliation.
- NBI annual snapshots are not annual inspections. Condition-transition work must use actual inspection dates and comparable rating definitions.
- Do not calibrate stock-flow or deterioration parameters from these totals alone.

## Evidence classification

- **Observed/source-reported:** Archive bytes, archive hashes, member names, and source-row contents.
- **Calculated/derived:** Parsed Type 1 counts, member counts, and the pre-2013 historical highway-filter totals.
- **Unresolved:** Physical identity across years, interpretation of annual count changes, and the status of source-key duplicate groups as physical duplicates.

## Related artifacts

- [FHWA quote-parser reconciliation](nbi-csv-quote-parser-reconciliation.md)
- [2017 West Virginia archive-member resolution](2017-west-virginia-archive-member-resolution.md)
- [Legacy NBI aggregate QA manifest, 2004–2012](../../data/bridges/legacy_nbi_all_state_2004_2012_qa.json)
- [Post-2013 aggregate QA manifest](../../data/bridges/post2013_nbi_all_jurisdiction_qa.json)
- [Exploratory state-year continuity screen](state-year-type1-continuity-screen-2004-2025.md)
- [State-level identifier discontinuity audit](state-level-identifier-discontinuity-audit.md)

**Publication status:** Internal model QA only. Not approved as a public-facing finding.

# All-State Legacy NBI Inventory QA and National Benchmark Reconciliation, 2004–2012

**Prepared:** 2026-11-28  
**Status:** All archive members scanned; aggregate inventory benchmark close but not exact. State-level reconciliation remains open.  
**Coverage:** 52 state/territory members in each annual ZIP, 2004–2012.

## Scope and method

The local archive set was expanded from the six-state pilot to every matching state/territory member in the nine annual ZIPs. All 52 members were found in every year (468 member-years).

The historical highway-bridge filter follows FHWA's published instruction for pre-2013 archives:
- Item 5A = 1;
- Item 49 >= 6.1 metres;
- Item 112 = Y;
- Item 42A in {1,4,5,6,7,8}.

The parser uses the field names `RECORD_TYPE_005A`, `STRUCTURE_LEN_MT_049`, `BRIDGE_LEN_IND_112`, and `SERVICE_ON_042A`. It preserves raw source records; this scan counts passing records and does not deduplicate them into physical assets.

All nine archive ZIP SHA-256 hashes, byte sizes, annual totals, duplicate group counts, and malformed-length counts are preserved in `data/bridges/legacy_nbi_all_state_2004_2012_qa.json`. No raw bridge records are committed.

## Annual national totals from local archives

| Year | Raw Type 1 records | Filtered highway records | Type 1 rows with unusable length | Duplicate ID groups | Duplicate excess rows |
|---:|---:|---:|---:|---:|---:|
| 2004 | 607,335 | 594,092 | 147 | 6 | 6 |
| 2005 | 608,295 | 595,662 | 101 | 6 | 6 |
| 2006 | 609,874 | 597,555 | 32 | 69 | 70 |
| 2007 | 612,202 | 599,875 | 20 | 69 | 70 |
| 2008 | 613,762 | 601,502 | 12 | 68 | 69 |
| 2009 | 608,417 | 603,306 | 18 | 62 | 62 |
| 2010 | 604,492 | 604,490 | 0 | 37 | 37 |
| 2011 | 605,102 | 605,100 | 0 | 36 | 36 |
| 2012 | 607,379 | 607,377 | 0 | 35 | 35 |

Duplicate group count is the number of exact raw Item 8 keys occurring more than once among Type 1 rows. Duplicate excess rows are the sum of occurrences beyond the first. These are source-key diagnostics, not confirmed duplicate physical bridges.

## 2008 raw Type 1 validation against FHWA

FHWA's 2008 archive page publishes state-level Item 5A=1 counts and a national total of 613,764. The local archive reproduces the state values for 50 of 52 members exactly. Two one-record differences remain:

| State | FHWA published Item 5A=1 | Local archive | Difference |
|---|---:|---:|---:|
| Kentucky | 13,682 | 13,681 | -1 |
| Tennessee | 20,169 | 20,168 | -1 |
| All other 50 members | Exact match | Exact match | 0 |
| **Total** | **613,764** | **613,762** | **-2** |

This is a materially stronger test than the earlier six-state spot check. The two one-record differences need to be traced to the exact state member rows and archive publication/vintage before being called source corrections or parser errors.

## Comparison with published national highway-bridge totals

FHWA's 23rd Conditions and Performance Report exhibits the following national bridge totals for selected years. The local filter results are close but not identical:

| Year | Local filtered archive count | FHWA CPR published total | Local minus CPR |
|---:|---:|---:|---:|
| 2004 | 594,092 | 594,100 | -8 |
| 2006 | 597,555 | 597,561 | -6 |
| 2008 | 601,502 | 601,506 | -4 |
| 2010 | 604,490 | 604,493 | -3 |
| 2012 | 607,377 | 607,380 | -3 |

The small residuals are not yet explained. Potential causes to test include archive vintage, corrected submissions, inclusion/exclusion handling, and publication cut-off. Do not force the local count to the benchmark by adding or dropping records without row-level evidence.

A separate BTS Pocket Guide series reports 2008 total bridges as 601,396, 110 fewer than the FHWA CPR total of 601,506. This confirms that published products can differ by vintage/definition even when describing the same nominal year. Preserve both source series with their own definitions rather than selecting whichever matches the local result.

## Important 2005 and 2009 vintage caution

The local filtered series has sharp differences between adjacent annual observations in some years. Those are record-population changes, not proof of physical additions/removals. The local archive 2005 filtered total (595,662) is notably higher than the BTS published 2005 total (590,553), while the 2009 local filtered total (603,306) differs from BTS's 603,259. The BTS table's 2005 and 2009 figures should not be treated as an exact archive-vintage validator until publication dates and underlying data snapshots are aligned.

## Data-quality observations

- Each annual ZIP contained 52 matching state/territory members.
- All member records were decoded using UTF-8-sig with Latin-1 fallback where required.
- Type 1 rows with missing/nonnumeric Item 49 were counted separately and cannot pass the length filter.
- 2010–2012 archive rows show only a two-record difference between raw Type 1 and filtered highway totals at national scale. This is an observed property of these archive files, not an assumption to carry forward to other years.
- No deduplication was applied to the inventory counts.
- The previously documented Pennsylvania 2024 long-row anomaly is outside this 2004–2012 scan and remains open.

## Next validation steps

1. Investigate Kentucky and Tennessee 2008 one-record discrepancies at row level.
2. Obtain the current FHWA Bridges by NHS and State CSV/API export and test its exact year/state/NHS semantics against these archive counts. Its metadata defines Year as year of data publication and coverage 2000–2025; it is not automatically the same as inspection snapshot year.
3. Compare the all-state 2004–2012 state-year panel to FHWA CPR and BTS sources without overwriting source-specific values.
4. Expand full-state QA to 1992–2003 and 2013–2025, using year-specific schema and scope rules.
5. Continue treating inventory counts as observed source-record populations, not physical stock-flow events, until identity continuity is established.

## Sources

- FHWA, [2008 NBI ASCII archive and published state counts](https://www.fhwa.dot.gov/bridge/nbi/ascii2008.cfm)
- FHWA, [Historical highway-bridge filter instructions](https://www.fhwa.dot.gov/bridge/nbi/ascii160927.cfm)
- FHWA, [23rd Conditions and Performance Report, Exhibit 4-13](https://www.fhwa.dot.gov/policy/23cpr/chap4.cfm)
- BTS, [Condition of U.S. Highway Bridges: 2000–2010](https://www.bts.gov/archive/publications/pocket_guide_to_transportation/2012/figure_02_03_table)
- FHWA Data Portal, [Bridges by NHS and State](https://data.transportation.gov/Roadways-and-Bridges/Bridges-by-NHS-and-State/d7et-c3c5)

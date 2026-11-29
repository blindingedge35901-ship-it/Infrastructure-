# State-Year NBI Type 1 Continuity Screen, 2004–2025

**Status: exploratory screening only; not an authoritative inventory baseline.**

## Purpose

Identify state-level annual Type 1 record-count discontinuities that deserve record-level investigation before any physical stock-flow interpretation. This is a screening pass over local annual ASCII archive ZIPs, not a completed bridge identity reconciliation.

## Method

- Streamed each state/jurisdiction text member through Python CSV parsing.
- Counted rows where `RECORD_TYPE_005A` equals `1`; retained total parsed data-row count and header width.
- Identified jurisdiction by the two-letter filename prefix.
- Compared adjacent years only where the jurisdiction member exists in both years.
- Flagged a transition when absolute percentage change was at least 5% **or** absolute count change was at least 500.
- No pre-2013 highway-bridge filter was applied. Pre-2013 Type 1 counts are not equivalent to the highway-bridge inventory measure used in the model.
- This independent pass differs by small amounts from earlier parser/QA manifests for some years. All counts below are provisional until parser discrepancies are reconciled.

## Annual screening totals

| Year | Members | Type 1 rows |
|---:|---:|---:|
| 2004 | 52 | 607,338 |
| 2005 | 52 | 608,297 |
| 2006 | 52 | 609,876 |
| 2007 | 52 | 612,204 |
| 2008 | 52 | 613,764 |
| 2009 | 52 | 608,419 |
| 2010 | 52 | 604,493 |
| 2011 | 52 | 605,103 |
| 2012 | 52 | 607,380 |
| 2013 | 52 | 607,751 |
| 2014 | 52 | 610,749 |
| 2015 | 52 | 611,845 |
| 2016 | 52 | 614,387 |
| 2017 | 52 | 615,002 |
| 2018 | 53 | 616,096 |
| 2019 | 54 | 617,084 |
| 2020 | 54 | 618,456 |
| 2021 | 54 | 619,622 |
| 2022 | 54 | 620,669 |
| 2023 | 54 | 621,581 |
| 2024 | 54 | 623,218 |
| 2025 | 53 | 624,193 |

These are raw Type 1 record counts across available archive members, not deduplicated physical bridge counts and not pre-2013 highway-filtered counts.

## Transitions requiring follow-up

| Jurisdiction | Years | Prior | Current | Change | Change % |
|---|---:|---:|---:|---:|---:|
| AK | 2008–2009 | 1,238 | 1,162 | -76 | -6.14% |
| AK | 2013–2014 | 1,196 | 1,544 | +348 | +29.10% |
| AK | 2016–2017 | 1,488 | 1,569 | +81 | +5.44% |
| GU | 2021–2022 | 10 | 57 | +47 | +470.00% |
| GU | 2022–2023 | 57 | 47 | -10 | -17.54% |
| MN | 2008–2009 | 19,822 | 13,132 | -6,690 | -33.75% |
| NC | 2009–2010 | 19,199 | 18,099 | -1,100 | -5.73% |
| NH | 2009–2010 | 3,840 | 2,409 | -1,431 | -37.27% |
| OH | 2010–2011 | 28,033 | 27,403 | -630 | -2.25% |
| OH | 2015–2016 | 27,104 | 28,284 | +1,180 | +4.35% |
| OH | 2016–2017 | 28,284 | 27,345 | -939 | -3.32% |
| OK | 2012–2013 | 23,781 | 22,912 | -869 | -3.65% |
| OR | 2013–2014 | 7,656 | 8,052 | +396 | +5.17% |
| TX | 2006–2007 | 49,596 | 50,330 | +734 | +1.48% |
| TX | 2008–2009 | 50,646 | 51,173 | +527 | +1.04% |
| TX | 2021–2022 | 55,175 | 55,701 | +526 | +0.95% |
| TX | 2022–2023 | 55,701 | 56,313 | +612 | +1.10% |
| VA | 2009–2010 | 14,272 | 13,522 | -750 | -5.26% |

The table applies the stated threshold: absolute percentage change at least 5% **or** absolute count change at least 500.

### Interpretation guardrails

- A count discontinuity is a QA signal, not evidence of physical bridge loss or gain. Potential causes include reporting scope, record classification, identifier changes, archive extraction, jurisdiction reporting, or actual inventory events.
- Do not convert these differences directly into entry/exit flows, deterioration rates, or forecasts.
- Minnesota 2008–09 remains a major unresolved discontinuity; this independent pass reproduces a 6,690-record Type 1 drop (19,822 to 13,132).
- New high-priority screening signals include New Hampshire 2009–10 (-1,431; -37.27%), North Carolina 2009–10 (-1,100; -5.73%), Virginia 2009–10 (-750; -5.26%), Ohio 2015–17 (+1,180 then -939), and Oklahoma 2012–13 (-869). These require raw-record and state-documentation review before assigning causes.

## Jurisdiction coverage correction

A previous working note said West Virginia was absent from the 2017 archive. Direct member-name inspection disproves that: West Virginia is present in 2016 and 2017 and remains present in all years checked here. The member-set changes observed in this screen are:

- Guam first appears in the local archive member set in 2018 and is absent from the 2025 archive ZIP.
- U.S. Virgin Islands first appears in 2019 and remains present through 2025.
- No West Virginia member gap was found.

These are archive-member observations only; they do not establish the jurisdiction’s full reporting history or whether a missing member represents zero inventory.

## Next validation steps

1. Reconcile this fast CSV screening pass against the established year-versioned parser and prior all-state QA manifest. Do not replace the existing baseline with these totals until differences are explained.
2. For MN, NH, NC, VA, OH, OK, and AK, compare raw record-type distributions, structure identifiers, and field-level changes across adjacent years.
3. Check state-specific NBI submissions, FHWA archive notes, and publication vintages for each flagged transition.
4. Build a versioned identity crosswalk only after record-level matching and confidence scoring; keep unresolved records unresolved.
5. Recompute physical stock-flow measures only after scope and identity changes have been separated from true construction/removal events.

Raw bridge records are not committed.
# NBI CSV Quote-Parsing Reconciliation (2004–2025)

**Status:** Root cause identified; parser fix committed; aggregate QA manifests refreshed for verified years.

## Finding

FHWA specifies that its comma-delimited NBI archive files use the **single quote as the text qualifier**. The archive reader correctly selected a single quote, but Python's default `doublequote=True` behavior treated doubled single quotes inside source text as escaped quote characters. In affected records this could absorb following delimiters, shift fields, and either change Type 1 counts or produce short/long rows.

The reader now uses `quotechar="'", doublequote=False`. This preserves the FHWA single-quote convention while treating a doubled apostrophe as the close/reopen sequence present in the affected records. A regression test covers a source row in which the doubled apostrophe previously swallowed the next field.

FHWA's 2008 archive page explicitly states that comma-delimited files use the single quote as text qualifier and publishes state-level counts. Under the corrected parser, the 2008 archive yields 613,764 Type 1 records and 601,506 records under the historical highway filter, matching FHWA's published totals exactly. The previous parser yielded 613,762 and 601,502 respectively. <https://www.fhwa.dot.gov/bridge/nbi/ascii2008.cfm>

## Corrected 2004–2012 aggregate counts

| Year | Type 1 records | Historical highway filter |
|---|---:|---:|
| 2004 | 607,338 | 594,100 |
| 2005 | 608,297 | 595,668 |
| 2006 | 609,876 | 597,561 |
| 2007 | 612,204 | 599,880 |
| 2008 | 613,764 | 601,506 |
| 2009 | 608,419 | 603,310 |
| 2010 | 604,493 | 604,493 |
| 2011 | 605,103 | 605,103 |
| 2012 | 607,380 | 607,380 |

The corrected Type 1 totals now match the independent continuity screen for every year 2004–2012. The previous one-to-three-record differences were parser artifacts, not inventory changes.

## Corrected 2013–2025 Type 1 totals

The corrected reader also reconciles the prior 2013, 2014, and 2019 differences:

- 2013: 607,751 (previous manifest 607,750)
- 2014: 610,749 (previous manifest 610,748)
- 2019: 617,084 (previous manifest 617,082)

The other annual Type 1 totals are unchanged by this correction. The 2017 West Virginia member issue remains separately resolved: the archive includes `WV.txt` without a year suffix, and the reader now discovers it when the archive year is explicit.

## Validation and limits

- The corrected parser produced zero row-width exceptions in the 2004–2012 annual archives checked.
- The 2008 Type 1 and historical highway-filter totals match FHWA's published archive page.
- Duplicate Item 8 diagnostics were checked separately and remained unchanged for the affected post-2013 years inspected. They remain source-key duplicate diagnostics, not confirmed duplicate physical bridges.
- Archive hashes and byte counts are unchanged; only parsing behavior and derived QA totals changed.
- These counts remain source-reported archive inventory counts. They are not deduplicated physical bridge counts and should not be interpreted as annual additions or removals.
- Historical highway-filter counts are derived using the documented pre-2013 filter: Type 1, structure length at least 6.1 m, bridge-length indicator Y, and service-on code in {1,4,5,6,7,8}.

## Source

- FHWA, 2008 NBI ASCII archive page: https://www.fhwa.dot.gov/bridge/nbi/ascii2008.cfm
- FHWA historical archive download and scope notes: https://www.fhwa.dot.gov/bridge/nbi/ascii160927.cfm

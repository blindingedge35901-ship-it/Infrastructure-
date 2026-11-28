# Historical Highway-Bridge Scope Filter: Six-State Pilot v0.1

**Prepared:** 2026-11-28  
**Status:** Reproducible pilot calculation; external count reconciliation and duplicate-ID discrepancy remain open.  
**Coverage:** California, Colorado, Minnesota, Mississippi, Pennsylvania, and Texas; annual NBI archives 2004–2012.

## Purpose

Legacy NBI archives before 2013 contain Type 1 records that are not all within the highway-bridge population used by FHWA's highway-bridge reporting. Counting every Type 1 row therefore overstates the comparable highway-bridge inventory. This pilot applies the historical scope rule documented in the Bridge Data Dictionary and the 2011–2013 archive-scope audit.

## Applied row filter

A row is included only when all conditions hold:

| NBI item | Archive field | Rule |
|---|---|---|
| Record type (Item 5A) | `RECORD_TYPE_005A` | `1` |
| Structure length (Item 49) | `STRUCTURE_LEN_MT_049` | Numeric value >= 6.1 metres |
| Bridge-length indicator (Item 112) | `BRIDGE_LEN_IND_112` | `Y` |
| Service on (Item 42A) | `SERVICE_ON_042A` | One of `1, 4, 5, 6, 7, 8` |

The Item 112 archive field is specifically `BRIDGE_LEN_IND_112`; it is not `NATIONAL_NETWORK_110`. This was verified directly against the 2004, 2008, 2012, and 2013 archive headers.

The parser preserves raw source values. This pilot strips surrounding whitespace for comparisons; it does not rewrite the source records. Rows with missing or nonnumeric structure length do not pass the filter and should be separately counted in a production QA report.

## Filtered counts

Counts are filtered records in each annual state member, not deduplicated physical assets.

| Year | CA | CO | MN | MS | PA | TX | Six-state total |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2004 | 23,960 | 8,183 | 13,026 | 16,840 | 22,253 | 48,952 | 133,214 |
| 2005 | 24,010 | 8,260 | 13,014 | 16,900 | 22,291 | 49,226 | 133,701 |
| 2006 | 24,120 | 8,326 | 13,033 | 16,952 | 22,327 | 49,522 | 134,280 |
| 2007 | 24,189 | 8,374 | 13,067 | 17,007 | 22,325 | 50,272 | 135,234 |
| 2008 | 24,412 | 8,408 | 13,125 | 17,024 | 22,349 | 50,603 | 135,921 |
| 2009 | 24,463 | 8,476 | 13,131 | 17,038 | 22,293 | 51,146 | 136,547 |
| 2010 | 24,558 | 8,506 | 13,108 | 17,065 | 22,362 | 51,454 | 137,053 |
| 2011 | 24,609 | 8,551 | 13,117 | 17,032 | 22,320 | 51,878 | 137,507 |
| 2012 | 24,812 | 8,591 | 13,121 | 17,061 | 22,669 | 52,260 | 138,514 |

## Interpretation and limitations

1. These are source-record counts after the documented scope filter. They are not yet validated against an independently extracted FHWA state-year benchmark series.
2. Do not interpret annual count differences as physical bridge construction or removal. Structure-number changes, reporting changes, scope changes, and source corrections can all affect record counts.
3. Do not silently deduplicate on Item 8 (Structure Number). The identifier is not a proven immutable physical-asset key.
4. This pilot does not calculate condition, deck area, or deterioration.
5. The six-state series is a parser/filter QA sample, not a national inventory estimate.

## Outstanding reconciliation work

### Published-count comparison

FHWA's current NBI data page identifies historical ASCII archives for 1992–2025 and links its condition reporting. The FHWA Data Portal's “Bridges by NHS and State” dataset describes annual on/off-NHS bridge counts by state beginning in 2000. These sources may not share exactly the same publication vintage, scope, or definition as this filtered archive series. Extract the benchmark data and preserve the source definition and vintage before computing differences.

Sources:
- FHWA, [Download NBI Data Files](https://www.fhwa.dot.gov/bridge/nbi/nbi_data.cfm)
- FHWA Data Portal, [Bridges by NHS and State](https://data.transportation.gov/Roadways-and-Bridges/Bridges-by-NHS-and-State/d7et-c3c5)
- U.S. Census Bureau, [Statistical Abstract 2010, Table 1054](https://www2.census.gov/prod2/2009pubs/10statab/trans.pdf), a historical 2008 state table with an explicitly different “total bridges” presentation.

### Duplicate identifier discrepancy

A fresh 2004–2025 six-state scan found duplicate exact raw Type 1 Structure Number groups in selected state-years, concentrated in MN, PA, and TX for 2006–2012, plus one TX group in 2022. Earlier exploratory notes reported a different pattern, including CA and CO groups. Neither result is accepted as authoritative until the earlier and fresh methods are reproduced against identical archive bytes, archive SHA-256 hashes, member selection, record filters, whitespace treatment, and duplicate-key rules.

Duplicate groups are not equivalent to duplicate rows, and neither proves two records refer to the same physical bridge.

### Pennsylvania 2024 row-width anomaly

The fresh scan found one Pennsylvania 2024 row with 124 values against a 123-column header. Preserve its raw row and ordinal; do not map its shifted values or silently truncate it. It remains an unresolved source-layout anomaly.

## Next validation gates

- Extract and version an official FHWA state-year benchmark series with matching definitions where possible.
- Reproduce duplicate-ID results from a single pinned set of archive hashes and explicit code.
- Add counts for rows rejected by each filter clause and inspect unexpected/missing values.
- Add year-aware layout versions and fixtures for the observed header-width changes.
- Expand beyond the six-state pilot only after these checks are stable.
- Keep deterioration calibration blocked until a longitudinal panel, event linkage, measurement comparability, and validation are adequate.

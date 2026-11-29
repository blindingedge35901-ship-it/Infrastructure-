# 2017 NBI Archive: West Virginia Member Resolution

**Finding:** The 2017 national Type 1 discrepancy was caused by an archive-member filename exception.

- Exact archive: `2017del.zip`
- SHA-256: `1e7a751f29ac3ff26d3c719195766260455464cc30082f035c3ea58b9d7d173c`
- Archive member: `WV.txt` (not the usual `WV17.txt`)
- Member data rows: 7,228
- Item 5A = 1 rows: 7,228
- Duplicate Item 8 keys within the member: 0
- Corrected archive member count: 52
- Corrected national Type 1 count: 615,002

The previous parser's year-suffix-only discovery omitted this member, producing 51 members and 607,774 rows. The corrected machine-readable manifest now includes WV and 615,002. The prior four duplicate-ID groups/four excess rows are unchanged.

This is an archive extraction correction, not evidence of a physical bridge stock increase. Other year-level discrepancies remain open.

**Model treatment:** Use the corrected archive count for the 2017 source snapshot only after reproducing it from the retained archive hash. Do not infer annual physical entries/exits from raw counts.

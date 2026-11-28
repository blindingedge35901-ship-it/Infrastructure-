# FHWA Direct NBI Download Route Audit — 2026-11-28

## Purpose

Record the official FHWA annual download routes checked after the FHWA InfoBridge portal entered maintenance. This is a source-access audit, not a record-level extraction report.

## Official 2026 SNBI state files

FHWA's [2026 NBI download page](https://www.fhwa.dot.gov/bridge/nbi/nbi_data_2026.cfm) lists separate Excel, JSON, and GeoJSON downloads by jurisdiction. Its published highway-bridge inventory total is 624,939. Colorado is listed at 9,018; the District of Columbia at 261; Guam did not submit.

The state JSON URL pattern is confirmed by directly opening these endpoints:

- Colorado: `https://www.fhwa.dot.gov/bridge/nbi/2026/JSON/CO26.json`
- District of Columbia: `https://www.fhwa.dot.gov/bridge/nbi/2026/JSON/DC26.json`

The Colorado JSON endpoint responds with a 27,760,308-byte payload, but the web retrieval layer rejects it because the content length exceeds its limit. The DC JSON endpoint opens in the web document viewer and exposes 226 lines of JSON. Earlier inspection of the viewer output identified the SNBI top-level attributes and nested arrays, but this is not a complete local download, full parse, independent row count, or schema validation.

A third-party research page reports independently running a Python download against the official DC endpoint and obtaining 261 rows. That is a useful corroborating lead, not a substitute for a locally retained FHWA source file, file hash, parser run, and reproducible output. It is not treated as our empirical extraction.

## Official 2025 legacy ASCII files

FHWA's [2025 ASCII download page](https://www.fhwa.dot.gov/bridge/nbi/ascii2025.cfm) states that the files are comma-delimited with a single-quote text qualifier. It offers:
- Highway bridges for all states as individual state files in a ZIP archive (51 MB).
- Highway bridges for all states in one ZIP archive (51 MB).
- All records, including non-highway bridges and routes under bridges, in a ZIP archive (56 MB).

The published 2025 highway-bridge total is 624,193. Colorado is listed at 8,990; Guam did not submit. These are FHWA page aggregates, not counts reproduced from downloaded rows.

The 2025 ASCII page confirms that the download format has been adjusted for the Pavement and Bridge Condition Performance Measures final rule. The year-specific record format must be applied; do not assume the current 445-character layout applies to all historical vintages.

## Acquisition result and limitations

No FHWA JSON or ASCII ZIP bytes were successfully saved into the model's working environment during this audit. The 2026 Colorado JSON request exceeds the web viewer's content-size limit. The DC JSON can be viewed but has not been captured as a complete local file. The 2025 ASCII page times out when opened through the web viewer, although its indexed page content exposes the download options and aggregate totals.

Therefore, this audit does **not** establish:
- A source-file SHA-256 or byte count for an FHWA annual file.
- An independently reproduced 2025 or 2026 row count.
- A complete parse of Colorado 2026 or any other full state file.
- A full schema-validation result.
- A bridge-level 2025-to-2026 identity match or transition analysis.

## Recommended acquisition sequence

1. Prefer the Colorado state JSON file for an initial 2026 SNBI ingestion test because FHWA publishes its expected state count (9,018) and the file endpoint is known.
2. Obtain the file through a normal browser download or a network-enabled execution environment capable of saving the full 27.8 MB response. Preserve the original bytes unchanged.
3. Record retrieval timestamp, exact URL, byte count, SHA-256, HTTP metadata if available, and the FHWA page's stated inventory count.
4. Parse the JSON as a list of bridge objects; retain each raw object and source order. Normalize nested collections into separate child tables rather than flattening them into bridge rows.
5. Run schema/type/domain/conditional checks with the applicable 2026–27 transition schema and validation logic. Preserve nulls and temporary codes.
6. Reconcile row count to 9,018, then reproduce FHWA 2026 Colorado condition totals from records using the applicable FHWA computation procedure. Keep any mismatch as an explicit residual until explained.
7. Obtain the 2025 Colorado legacy ASCII file and use its vintage-specific layout. Compare 2025 and 2026 only after a documented identity crosswalk and measurement-definition audit.
8. Resume the InfoBridge All Submittals export when the user confirms the portal maintenance is over; it remains the preferred route for historical inspection/event records.

## Source register

- FHWA 2026 NBI download page: https://www.fhwa.dot.gov/bridge/nbi/nbi_data_2026.cfm
- FHWA 2025 NBI download page: https://www.fhwa.dot.gov/bridge/nbi/nbi_data_2025.cfm
- FHWA 2025 ASCII download page: https://www.fhwa.dot.gov/bridge/nbi/ascii2025.cfm
- FHWA NBI general download guidance: https://www.fhwa.dot.gov/bridge/nbi/nbi_data.cfm
- FHWA 2026 Colorado JSON: https://www.fhwa.dot.gov/bridge/nbi/2026/JSON/CO26.json
- FHWA 2026 District of Columbia JSON: https://www.fhwa.dot.gov/bridge/nbi/2026/JSON/DC26.json
- FHWA 2026 SNBI schema page: https://www.fhwa.dot.gov/bridge/snbi/schema.cfm
- Third-party reproducibility lead (not an FHWA source): https://signal-lab-jet.vercel.app/datasets/fhwa-national-bridge-inventory

## Evidence classification

- FHWA-published jurisdiction counts and download formats: **source-reported**.
- 27,760,308-byte Colorado response size and web-viewer rejection: **observed retrieval result**.
- DC JSON viewer availability and 226 displayed lines: **observed retrieval result**.
- Third-party report of a 261-row DC download: **third-party reported; not independently reproduced here**.
- Full record-level parsing, validation, and trend analysis: **not yet performed**.

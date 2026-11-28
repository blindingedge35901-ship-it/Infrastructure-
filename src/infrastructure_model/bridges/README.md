# Bridge data ingestion primitives

`nbi_csv.py` is a lossless first-pass reader for legacy NBI CSV exports. It
preserves source values as text, requires exact headers, rejects malformed
rows, and profiles source counts and duplicate keys. Its end-of-read mutation
check completes only when the iterator is fully consumed.

`nbi_json.py` is a lossless first-pass reader for FHWA SNBI state JSON. It
hashes the exact bytes it parses, preserves bridge and Feature objects intact,
and extracts repeating child collections into separate tables. Nested Routes
are linked to Features by source ordinal. The manifest distinguishes missing,
null, empty, and populated states for top-level collections and Routes.
Ordinals are provenance, not stable entity identifiers.

Neither reader infers asset identity, maps legacy NBI to SNBI, coerces codes,
validates all engineering semantics, or claims full FHWA schema compliance.

Synthetic tests exercise parser behavior. Colorado 2026 source-file
reconciliation is documented in
`docs/bridges/colorado-2026-snbi-json-acquisition-qa-audit-2026-11-28.md`.
That count and condition reconciliation is not full schema validation or
longitudinal model validation.

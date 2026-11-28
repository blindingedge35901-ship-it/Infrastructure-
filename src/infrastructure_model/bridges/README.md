# Bridge data ingestion primitives

nbi_csv.py is a lossless first-pass reader for legacy NBI CSV exports. It
preserves source values as text, requires exact headers, rejects malformed
rows, and profiles source counts and duplicate keys. Its end-of-read mutation
check completes only when the iterator is fully consumed.

nbi_archive.py reads FHWA annual legacy NBI ZIP archives. It fingerprints
the exact ZIP bytes, checks ZIP CRC integrity, discovers state members,
profiles each member's own header width, and preserves every non-empty row
with its raw values, source member, and row ordinal. A field dictionary is
provided only for rows whose width matches that year's header. Malformed rows
remain in raw staging. Duplicate Type 1 Structure Numbers are flagged, never
collapsed. The reader does not normalize semantics or infer asset identity.

nbi_json.py is a lossless first-pass reader for FHWA SNBI state JSON. It
hashes the exact bytes it parses, preserves bridge and Feature objects intact,
and extracts repeating child collections into separate tables. Nested Routes
are linked to Features by source ordinal. The manifest distinguishes missing,
null, empty, and populated states for top-level collections and Routes.
Ordinals are provenance, not stable entity identifiers.

These readers do not infer asset identity, map legacy NBI to SNBI, coerce
codes, validate all engineering semantics, or claim full FHWA schema
compliance. Synthetic tests exercise parser behavior. Source-specific audits
are retained under docs/bridges/.

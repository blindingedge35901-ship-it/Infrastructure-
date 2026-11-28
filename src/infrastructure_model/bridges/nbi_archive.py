"""Year-aware, lossless reader for FHWA annual legacy NBI ZIP archives.

This layer preserves raw CSV records and archive provenance. It does not
normalize field meanings, infer physical identity, or repair malformed rows.
"""
from __future__ import annotations

import csv
import hashlib
import io
import re
import zipfile
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


class NbiArchiveError(ValueError):
    """Invalid or ambiguous FHWA annual archive."""


@dataclass(frozen=True)
class NbiArchiveManifest:
    path: str
    year: int
    sha256: str
    byte_count: int
    zip_members: int
    member_names: tuple[str, ...]
    crc_test: str


@dataclass(frozen=True)
class NbiMemberManifest:
    member_name: str
    state_code: str
    year: int
    header_fields: int
    row_count: int
    valid_width_rows: int
    short_rows: int
    long_rows: int
    record_type_counts: dict[str, int]
    type1_duplicate_ids: dict[str, int]
    blank_type1_ids: int


def _archive_year(path: Path, explicit_year: int | None) -> int:
    if explicit_year is not None:
        if not 1900 <= explicit_year <= 2100:
            raise NbiArchiveError(f"Invalid archive year: {explicit_year}")
        return explicit_year
    match = re.search(r"(?<!\d)(19\d{2}|20\d{2})del", path.name)
    if not match:
        raise NbiArchiveError(
            "Archive year is required when filename has no YYYYdel pattern"
        )
    return int(match.group(1))


def read_nbi_archive(
    path: str | Path,
    *,
    year: int | None = None,
    states: tuple[str, ...] | None = None,
):
    """Return archive manifest, member manifests, and lossless raw observations.

    Each observation retains its raw values, header, member, and one-based
    data-row ordinal. A mapped fields dictionary is supplied only when row
    width equals header width. Malformed rows remain in raw_values and are
    never silently dropped.
    """
    source = Path(path)
    if not source.is_file():
        raise NbiArchiveError(f"Archive does not exist: {source}")
    try:
        raw_zip = source.read_bytes()
    except OSError as exc:
        raise NbiArchiveError(f"Unable to read archive: {exc}") from exc
    digest = hashlib.sha256(raw_zip).hexdigest()
    archive_year = _archive_year(source, year)
    try:
        zf = zipfile.ZipFile(io.BytesIO(raw_zip))
    except (zipfile.BadZipFile, OSError) as exc:
        raise NbiArchiveError(f"Invalid ZIP archive: {exc}") from exc

    with zf:
        bad_member = zf.testzip()
        if bad_member is not None:
            raise NbiArchiveError(f"ZIP CRC failure in member: {bad_member}")
        names = tuple(n for n in zf.namelist() if not n.endswith("/"))
        observations: list[dict[str, Any]] = []
        member_manifests: list[NbiMemberManifest] = []
        wanted = {s.upper() for s in states} if states else None

        for name in names:
            base = Path(name).name
            match = re.fullmatch(r"([A-Za-z]{2})\d{2}\.txt", base, re.IGNORECASE)
            if not match:
                continue
            state = match.group(1).upper()
            if wanted is not None and state not in wanted:
                continue
            try:
                raw_member = zf.read(name)
            try:
                text = raw_member.decode("utf-8-sig")
                text_encoding = "utf-8-sig"
            except UnicodeDecodeError:
                # Some legacy state exports contain byte values outside UTF-8.
                # Latin-1 is a lossless byte-to-codepoint fallback; raw field
                # values remain untouched for later semantic review.
                text = raw_member.decode("latin-1")
                text_encoding = "latin-1"
            except UnicodeDecodeError as exc:
                raise NbiArchiveError(
                    f"Member {name} is not UTF-8 text: {exc}"
                ) from exc
            reader = csv.reader(
                io.StringIO(text, newline=""), delimiter=",", quotechar="'"
            )
            try:
                header = next(reader)
            except StopIteration as exc:
                raise NbiArchiveError(f"Member {name} is empty") from exc
            if not header or len(set(header)) != len(header):
                raise NbiArchiveError(f"Member {name} has empty or duplicate headers")
            try:
                id_idx = header.index("STRUCTURE_NUMBER_008")
                type_idx = header.index("RECORD_TYPE_005A")
            except ValueError as exc:
                raise NbiArchiveError(
                    f"Member {name} lacks required identity/type headers"
                ) from exc

            row_count = short = long = valid = blank_ids = 0
            record_types: Counter[str] = Counter()
            type1_ids: Counter[str] = Counter()
            for ordinal, values in enumerate(reader, start=1):
                if not values or (len(values) == 1 and values[0] == ""):
                    continue
                row_count += 1
                width_ok = len(values) == len(header)
                if width_ok:
                    valid += 1
                elif len(values) < len(header):
                    short += 1
                else:
                    long += 1
                record_type = values[type_idx] if type_idx < len(values) else ""
                structure_id = values[id_idx] if id_idx < len(values) else ""
                record_types[record_type] += 1
                if record_type == "1":
                    if structure_id.strip():
                        type1_ids[structure_id] += 1
                    else:
                        blank_ids += 1
                observations.append({
                    "source_year": archive_year,
                    "source_text_encoding": text_encoding,
                    "source_member": name,
                    "state_code": state,
                    "source_row_ordinal": ordinal,
                    "header": tuple(header),
                    "raw_values": tuple(values),
                    "row_width": len(values),
                    "expected_width": len(header),
                    "width_valid": width_ok,
                    "record_type": record_type,
                    "structure_number_raw": structure_id,
                    "fields": dict(zip(header, values)) if width_ok else None,
                })

            member_manifests.append(NbiMemberManifest(
                name, state, archive_year, len(header), row_count, valid, short, long,
                dict(record_types),
                {key: count for key, count in type1_ids.items() if count > 1},
                blank_ids,
            ))

    manifest = NbiArchiveManifest(
        str(source), archive_year, digest, len(raw_zip), len(names), names, "PASS"
    )
    return manifest, tuple(member_manifests), observations


def summarize_archive(
    manifest: NbiArchiveManifest,
    members: tuple[NbiMemberManifest, ...],
) -> dict[str, Any]:
    """Return a compact JSON-serializable archive QA summary."""
    return {
        "archive": asdict(manifest),
        "members": [asdict(member) for member in members],
        "selected_member_count": len(members),
        "all_member_rows": sum(member.row_count for member in members),
        "all_type1_rows": sum(
            member.record_type_counts.get("1", 0) for member in members
        ),
        "all_width_exceptions": sum(
            member.short_rows + member.long_rows for member in members
        ),
        "type1_duplicate_id_groups": sum(
            len(member.type1_duplicate_ids) for member in members
        ),
    }

"""Lossless loader for FHWA SNBI state JSON downloads.

Bridge objects are retained intact. Repeating collections are extracted into
separate child tables with source ordinals; nested routes remain attached to
their feature ordinal. No SNBI values are coerced or semantically mapped.
"""
from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .nbi_csv import file_fingerprint


class NbiJsonError(ValueError):
    """Raised when an FHWA SNBI JSON file has an ambiguous outer structure."""


@dataclass(frozen=True)
class NbiJsonManifest:
    path: str
    sha256: str
    byte_count: int
    bridge_count: int
    bridge_id_field: str
    collection_presence: dict[str, dict[str, int]]
    duplicate_bridge_ids: dict[str, int]


CHILD_COLLECTIONS = (
    "Features",
    "SpanSets",
    "SubstructureSets",
    "PostingEvaluations",
    "PostingStatuses",
    "Inspections",
    "Elements",
    "Works",
)


def read_nbi_json(
    path: str | Path,
    *,
    bridge_id_field: str = "BID01",
) -> tuple[NbiJsonManifest, list[dict[str, Any]], dict[str, list[dict[str, Any]]]]:
    """Load a state JSON file without changing values or dropping duplicates.

    The returned bridge objects preserve every original key/value. Child rows
    carry the source bridge ID and zero-based source ordinal. Missing arrays,
    explicit nulls, empty arrays, and populated arrays are profiled separately.
    Routes are split from Features into their own child collection and linked
    by the source feature ordinal; ordinals are provenance, not stable IDs.
    """
    source = Path(path)
    if not source.is_file():
        raise NbiJsonError(f"JSON source does not exist: {source}")
    before = file_fingerprint(source)
    try:
        with source.open("r", encoding="utf-8-sig") as stream:
            payload = json.load(stream)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise NbiJsonError(f"Unable to decode FHWA JSON: {exc}") from exc
    after = file_fingerprint(source)
    if before != after:
        raise NbiJsonError("JSON source changed during ingestion; discard this read")
    if not isinstance(payload, list):
        raise NbiJsonError("FHWA state JSON outer value must be an array")
    if any(not isinstance(record, dict) for record in payload):
        raise NbiJsonError("Every FHWA bridge record must be a JSON object")

    presence = {name: Counter() for name in CHILD_COLLECTIONS}
    child_rows: dict[str, list[dict[str, Any]]] = {
        name: [] for name in CHILD_COLLECTIONS if name != "Features"
    }
    child_rows["Features"] = []
    child_rows["Routes"] = []
    ids: Counter[str] = Counter()

    for bridge_ordinal, record in enumerate(payload):
        bridge_id = record.get(bridge_id_field)
        if bridge_id is not None and str(bridge_id).strip():
            ids[str(bridge_id)] += 1
        for collection in CHILD_COLLECTIONS:
            if collection not in record:
                presence[collection]["missing"] += 1
                continue
            value = record[collection]
            if value is None:
                presence[collection]["null"] += 1
                continue
            if not isinstance(value, list):
                raise NbiJsonError(
                    f"Bridge record {bridge_ordinal} collection {collection} is not an array or null"
                )
            if not value:
                presence[collection]["empty"] += 1
                continue
            presence[collection]["populated"] += 1
            for item_ordinal, item in enumerate(value):
                if not isinstance(item, dict):
                    raise NbiJsonError(
                        f"Bridge record {bridge_ordinal} collection {collection} item {item_ordinal} is not an object"
                    )
                row = {
                    "bridge_id": bridge_id,
                    "bridge_source_ordinal": bridge_ordinal,
                    "item_source_ordinal": item_ordinal,
                }
                raw_item = dict(item)
                if collection == "Features":
                    routes = raw_item.pop("Routes", None)
                    row["raw_data"] = raw_item
                    child_rows["Features"].append(row)
                    if routes is not None:
                        if not isinstance(routes, list):
                            raise NbiJsonError(
                                f"Bridge record {bridge_ordinal} feature {item_ordinal} Routes is not an array or null"
                            )
                        for route_ordinal, route in enumerate(routes):
                            if not isinstance(route, dict):
                                raise NbiJsonError(
                                    f"Bridge record {bridge_ordinal} feature {item_ordinal} route {route_ordinal} is not an object"
                                )
                            child_rows["Routes"].append({
                                "bridge_id": bridge_id,
                                "bridge_source_ordinal": bridge_ordinal,
                                "feature_source_ordinal": item_ordinal,
                                "item_source_ordinal": route_ordinal,
                                "raw_data": dict(route),
                            })
                else:
                    row["raw_data"] = raw_item
                    child_rows[collection].append(row)

    duplicate_ids = {key: count for key, count in ids.items() if count > 1}
    digest, byte_count = after
    manifest = NbiJsonManifest(
        path=str(source),
        sha256=digest,
        byte_count=byte_count,
        bridge_count=len(payload),
        bridge_id_field=bridge_id_field,
        collection_presence={
            name: {state: counts.get(state, 0) for state in ("missing", "null", "empty", "populated")}
            for name, counts in presence.items()
        },
        duplicate_bridge_ids=duplicate_ids,
    )
    return manifest, payload, child_rows

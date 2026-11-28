"""Lossless first-pass loader for FHWA SNBI state JSON."""
from __future__ import annotations
import hashlib, json
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any

class NbiJsonError(ValueError):
    """Invalid or ambiguous FHWA JSON structure."""

@dataclass(frozen=True)
class NbiJsonManifest:
    path: str
    sha256: str
    byte_count: int
    bridge_count: int
    bridge_id_field: str
    collection_presence: dict[str, dict[str, int]]
    route_presence: dict[str, int]
    duplicate_bridge_ids: dict[str, int]

CHILD_COLLECTIONS = ("Features", "SpanSets", "SubstructureSets", "PostingEvaluations",
                     "PostingStatuses", "Inspections", "Elements", "Works")
STATES = ("missing", "null", "empty", "populated")

def _counts(counter):
    return {state: counter.get(state, 0) for state in STATES}

def read_nbi_json(path: str | Path, *, bridge_id_field: str = "BID01"):
    """Parse the exact hashed bytes; preserve source objects and all raw values.

    Child rows retain source ordinals as provenance, not stable IDs. Feature
    objects retain their original Routes key; nested Routes presence is profiled.
    """
    source = Path(path)
    if not source.is_file():
        raise NbiJsonError(f"JSON source does not exist: {source}")
    try:
        raw = source.read_bytes()
    except OSError as exc:
        raise NbiJsonError(f"Unable to read FHWA JSON source: {exc}") from exc
    digest, byte_count = hashlib.sha256(raw).hexdigest(), len(raw)
    try:
        payload = json.loads(raw.decode("utf-8-sig"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise NbiJsonError(f"Unable to decode FHWA JSON: {exc}") from exc
    if not isinstance(payload, list):
        raise NbiJsonError("FHWA state JSON outer value must be an array")
    if any(not isinstance(r, dict) for r in payload):
        raise NbiJsonError("Every FHWA bridge record must be a JSON object")

    presence = {name: Counter() for name in CHILD_COLLECTIONS}
    route_presence = Counter()
    children = {name: [] for name in CHILD_COLLECTIONS}
    children["Routes"] = []
    ids = Counter()

    for bi, record in enumerate(payload):
        bridge_id = record.get(bridge_id_field)
        if bridge_id is not None and str(bridge_id).strip():
            ids[str(bridge_id)] += 1
        for collection in CHILD_COLLECTIONS:
            if collection not in record:
                presence[collection]["missing"] += 1
                continue
            values = record[collection]
            if values is None:
                presence[collection]["null"] += 1
                continue
            if not isinstance(values, list):
                raise NbiJsonError(f"Bridge record {bi} collection {collection} is not an array or null")
            if not values:
                presence[collection]["empty"] += 1
                continue
            presence[collection]["populated"] += 1
            for ii, item in enumerate(values):
                if not isinstance(item, dict):
                    raise NbiJsonError(f"Bridge record {bi} collection {collection} item {ii} is not an object")
                row = {"bridge_id": bridge_id, "bridge_source_ordinal": bi,
                       "item_source_ordinal": ii, "raw_data": dict(item)}
                children[collection].append(row)
                if collection != "Features":
                    continue
                if "Routes" not in item:
                    route_presence["missing"] += 1
                    continue
                routes = item["Routes"]
                if routes is None:
                    route_presence["null"] += 1
                    continue
                if not isinstance(routes, list):
                    raise NbiJsonError(f"Bridge record {bi} feature {ii} Routes is not an array or null")
                if not routes:
                    route_presence["empty"] += 1
                    continue
                route_presence["populated"] += 1
                for ri, route in enumerate(routes):
                    if not isinstance(route, dict):
                        raise NbiJsonError(f"Bridge record {bi} feature {ii} route {ri} is not an object")
                    children["Routes"].append({
                        "bridge_id": bridge_id, "bridge_source_ordinal": bi,
                        "feature_source_ordinal": ii, "item_source_ordinal": ri,
                        "raw_data": dict(route),
                    })

    manifest = NbiJsonManifest(
        str(source), digest, byte_count, len(payload), bridge_id_field,
        {name: _counts(counts) for name, counts in presence.items()},
        _counts(route_presence),
        {key: n for key, n in ids.items() if n > 1},
    )
    return manifest, payload, children

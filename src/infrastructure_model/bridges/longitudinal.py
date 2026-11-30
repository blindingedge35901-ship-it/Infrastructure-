

def compare_adjacent_inventory_records(
    prior_records: Iterable[dict[str, Any]],
    current_records: Iterable[dict[str, Any]],
    *,
    identifier_field: str = "structure_number_raw",
    jurisdiction_field: str = "state_code",
) -> dict[str, Any]:
    """Compare two inventory snapshots by exact, jurisdiction-scoped raw key.

    Only one-to-one keys are paired. Duplicate-key groups are quarantined as
    ambiguous; blank identifiers are retained in a separate unresolved list.
    Returned pairs are record links for QA only, never confirmed physical-asset
    identity links. Source records are copied, not mutated.
    """
    def bucket(records: Iterable[dict[str, Any]], label: str):
        grouped: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
        blank: list[dict[str, Any]] = []
        for position, record in enumerate(records):
            row = dict(record)
            jurisdiction = row.get(jurisdiction_field)
            identifier = preserve_structure_number(row.get(identifier_field))
            if not jurisdiction or identifier is None:
                blank.append({"position": position, "record": row,
                              "reason": "missing_jurisdiction_or_identifier"})
                continue
            grouped[(str(jurisdiction), identifier)].append(row)
        duplicates = {
            key: rows for key, rows in grouped.items() if len(rows) > 1
        }
        unique = {key: rows[0] for key, rows in grouped.items() if len(rows) == 1}
        return grouped, unique, duplicates, blank

    prior_grouped, prior_unique, prior_duplicates, prior_blank = bucket(prior_records, "prior")
    current_grouped, current_unique, current_duplicates, current_blank = bucket(current_records, "current")

    duplicate_keys = sorted(set(prior_duplicates) | set(current_duplicates))
    quarantined = []
    for key in duplicate_keys:
        quarantined.append({
            "jurisdiction": key[0],
            "structure_number_raw": key[1],
            "prior_records": prior_grouped.get(key, []),
            "current_records": current_grouped.get(key, []),
            "reason": "non_unique_exact_key",
        })

    # Keys duplicated on either side must not be reclassified as unmatched.
    prior_duplicate_set = set(prior_duplicates)
    current_duplicate_set = set(current_duplicates)
    prior_unmatched = [
        {"jurisdiction": key[0], "structure_number_raw": key[1], "record": row}
        for key, row in sorted(prior_unique.items())
        if key not in current_grouped
    ]
    current_unmatched = [
        {"jurisdiction": key[0], "structure_number_raw": key[1], "record": row}
        for key, row in sorted(current_unique.items())
        if key not in prior_grouped
    ]
    matched = []
    for key in sorted(set(prior_unique) & set(current_unique)):
        matched.append({
            "jurisdiction": key[0],
            "structure_number_raw": key[1],
            "prior_record": prior_unique[key],
            "current_record": current_unique[key],
            "link_status": "EXACT_KEY_ONLY",
            "physical_identity_confirmed": False,
        })

    return {
        "prior_record_count": sum(len(rows) for rows in prior_grouped.values()) + len(prior_blank),
        "current_record_count": sum(len(rows) for rows in current_grouped.values()) + len(current_blank),
        "exact_unique_key_matches": matched,
        "prior_only_unique_keys": prior_unmatched,
        "current_only_unique_keys": current_unmatched,
        "ambiguous_duplicate_key_groups": quarantined,
        "prior_blank_or_unkeyed_records": prior_blank,
        "current_blank_or_unkeyed_records": current_blank,
        "identity_warning": "Exact record-key continuity is not proof of physical-asset identity.",
    }

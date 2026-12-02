"""Unit tests for stress_projection.py (MODEL UNDER DEVELOPMENT)."""

from __future__ import annotations

import math
import pytest

from infrastructure_model.bridges.stress_projection import (
    MODEL_CLASSIFICATION,
    BridgeRecordInput,
    ProjectionAssumptions,
    project_bridge_stress_through_2040,
)


def test_projects_through_2040_and_keeps_model_under_development() -> None:
    rec = BridgeRecordInput(
        record_id="MT-001",
        jurisdiction="Montana",
        observed_year=2026,
        base_grade=5.0,
        job_opening_intensity=0.06,
        labor_replacement_ratio=0.85,
    )
    assumptions = ProjectionAssumptions(base_year=2026, target_year=2040)
    rows = project_bridge_stress_through_2040([rec], assumptions=assumptions)

    assert len(rows) == 15  # 2026 through 2040 inclusive
    assert rows[0].year == 2026
    assert rows[-1].year == 2040
    for r in rows:
        assert r.data_regime == "PROJECTED_MODEL_OUTPUT"
        assert r.model_classification == MODEL_CLASSIFICATION
        assert not math.isnan(r.projected_composite_stress)
        assert 0.0 <= r.projected_composite_stress <= 1.0


def test_missing_condition_inputs_produce_nan_instead_of_fabricating() -> None:
    rec = BridgeRecordInput(
        record_id="TX-009",
        jurisdiction="Texas",
        observed_year=2026,
        base_grade=None,
        poor_share=None,
        fair_share=None,
    )
    rows = project_bridge_stress_through_2040(
        [rec], assumptions=ProjectionAssumptions(base_year=2026, target_year=2027)
    )
    assert len(rows) == 2
    assert math.isnan(rows[0].projected_condition_stress)
    assert math.isnan(rows[0].projected_composite_stress)
    assert any("Missing both Base_Grade and Poor_Share" in g for g in rows[0].data_gaps)


def test_post_2035_flags_beyond_bls_window() -> None:
    rec = BridgeRecordInput(
        record_id="IL-002",
        jurisdiction="Illinois",
        observed_year=2026,
        base_grade=6.0,
        job_opening_intensity=0.08,
        labor_replacement_ratio=0.90,
    )
    rows = project_bridge_stress_through_2040(
        [rec], assumptions=ProjectionAssumptions(base_year=2035, target_year=2037)
    )
    assert rows[0].used_assumed_workforce_inputs is False
    assert rows[1].used_assumed_workforce_inputs is True
    assert any("2035" in g for g in rows[1].data_gaps)


def test_invalid_weights_raise_value_error() -> None:
    bad = ProjectionAssumptions(condition_weight=0.7, workforce_weight=0.7)
    with pytest.raises(ValueError, match="Invalid ProjectionAssumptions"):
        project_bridge_stress_through_2040([], assumptions=bad)

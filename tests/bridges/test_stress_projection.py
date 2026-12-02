"""Unit tests for stress_projection.py (MODEL UNDER DEVELOPMENT)."""

from __future__ import annotations

import math
import pytest

from infrastructure_model.bridges.stress_projection import (
    MODEL_CLASSIFICATION,
    BridgeRecordInput,
    ProjectionAssumptions,
    build_bridge_record_from_row,
    build_bridge_records_from_continuity_rows,
    evaluate_historical_condition_backtest,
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


def test_build_record_from_row_preserves_continuity_flag_and_rejects_blank_id() -> None:
    rec = build_bridge_record_from_row(
        {
            "bridge_id": "MT-104",
            "state": "MT",
            "year": 2025,
            "Base_Grade": 6.0,
            "continuity_state": "UNMATCHED_2024_2025",
        }
    )
    assert rec.record_id == "MT-104"
    assert rec.jurisdiction == "MT"
    assert rec.observed_year == 2025
    assert rec.base_grade == 6.0
    assert rec.continuity_flag == "UNMATCHED_2024_2025"

    rows = project_bridge_stress_through_2040(
        [rec], assumptions=ProjectionAssumptions(base_year=2026, target_year=2026)
    )
    assert any("UNMATCHED_2024_2025" in g for g in rows[0].data_gaps)

    with pytest.raises(ValueError, match="record_id"):
        build_bridge_record_from_row({"state": "MT"})


def test_build_records_from_continuity_rows_maps_longitudinal_fields() -> None:
    recs = build_bridge_records_from_continuity_rows(
        [
            {
                "bridge_key": "27:00123",
                "state_code": "27",
                "year": 2025,
                "Base_Grade": 7.0,
                "review_queue_state": "ADJACENT_MATCH_CANDIDATE",
            }
        ]
    )
    assert len(recs) == 1
    assert recs[0].record_id == "27:00123"
    assert recs[0].jurisdiction == "27"
    assert recs[0].continuity_flag == "ADJACENT_MATCH_CANDIDATE"


def test_evaluate_historical_condition_backtest_computes_mae_and_rmse() -> None:
    obs = [
        ("B1", "MT", 2020, 9.0, 0.0),
        ("B1", "MT", 2022, 8.7, 0.03),
    ]
    summary = evaluate_historical_condition_backtest(obs, annual_drift_per_year=0.015)
    assert summary.model_classification == MODEL_CLASSIFICATION
    assert summary.windows_evaluated == 1
    assert math.isclose(summary.mae, 0.0, abs_tol=1e-9)
    assert math.isclose(summary.rmse, 0.0, abs_tol=1e-9)


def test_backtest_flags_nan_and_out_of_range_grades_and_skips_single_points() -> None:
    obs = [
        ("SINGLE", "MT", 2021, 7.0, 0.22),
        ("BAD_OBS", "MT", 2020, 8.0, float("nan")),
        ("BAD_GRADE", "MT", 2020, 12.0, 0.10),
    ]
    summary = evaluate_historical_condition_backtest(obs)
    assert summary.windows_evaluated == 0
    assert math.isnan(summary.mae)
    assert math.isnan(summary.rmse)
    assert summary.gap_flagged_rows == 2

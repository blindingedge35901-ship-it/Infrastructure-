"""Bridge analysis and stress projection utilities (MODEL UNDER DEVELOPMENT)."""

from infrastructure_model.bridges.stress_projection import (
    MODEL_CLASSIFICATION,
    PROJECTION_HORIZON_YEAR,
    AnnualProjectionRow,
    BacktestSummary,
    BridgeRecordInput,
    ProjectionAssumptions,
    build_bridge_record_from_row,
    build_bridge_records_from_continuity_rows,
    evaluate_historical_condition_backtest,
    project_bridge_stress_through_2040,
)

__all__ = [
    "AnnualProjectionRow",
    "BacktestSummary",
    "BridgeRecordInput",
    "MODEL_CLASSIFICATION",
    "PROJECTION_HORIZON_YEAR",
    "ProjectionAssumptions",
    "build_bridge_record_from_row",
    "build_bridge_records_from_continuity_rows",
    "evaluate_historical_condition_backtest",
    "project_bridge_stress_through_2040",
]

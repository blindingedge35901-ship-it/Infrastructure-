"""Bridge stress and workforce replacement projection utilities (MODEL UNDER DEVELOPMENT)."""

from __future__ import annotations

from dataclasses import dataclass, field
import math
from typing import Iterable

MODEL_CLASSIFICATION = "MODEL UNDER DEVELOPMENT"
PROJECTION_HORIZON_YEAR = 2040

# Documented reference anchors (must remain explicitly labeled as external inputs/assumptions):
# - FHWA NBI condition breakdown (~623,000 U.S. bridges: 44.1% Good, 49.1% Fair, 6.8% Poor;
#   SNBI transition submittals starting 2026, transition tool sunset June 2026, verified SNBI due March 15, 2028)
# - BLS Occupational Outlook Handbook (2025-2035): Civil Engineers ~380,600 jobs in 2025,
#   +6% growth (+24,500 jobs), ~22,700 avg annual openings; Civil Engineering Technologists/Technicians +3% growth.


@dataclass(frozen=True)
class ProjectionAssumptions:
    """Explicit assumptions for multi-year stress projections through 2040.

    All rates are modeled scenario assumptions unless replaced by verified empirical inputs.
    """

    base_year: int = 2026
    target_year: int = PROJECTION_HORIZON_YEAR
    annual_condition_drift_per_year: float = 0.015
    snbi_transition_load_factor: float = 0.15
    snbi_compliance_deadline_year: int = 2028
    default_job_opening_intensity: float = 0.06
    default_labor_replacement_ratio: float = 0.85
    post_2035_workforce_step_change: float = 0.01
    condition_weight: float = 0.50
    workforce_weight: float = 0.50

    def validate(self) -> list[str]:
        issues: list[str] = []
        if self.target_year < self.base_year:
            issues.append(
                f"target_year ({self.target_year}) must be >= base_year ({self.base_year})."
            )
        if not (0.0 <= self.condition_weight <= 1.0) or not (0.0 <= self.workforce_weight <= 1.0):
            issues.append("Component weights must lie within [0.0, 1.0].")
        if not math.isclose(
            self.condition_weight + self.workforce_weight, 1.0, rel_tol=1e-6, abs_tol=1e-6
        ):
            issues.append(
                f"condition_weight + workforce_weight must equal 1.0 (got {self.condition_weight + self.workforce_weight})."
            )
        if not (0.0 <= self.default_labor_replacement_ratio <= 2.0):
            issues.append("default_labor_replacement_ratio must lie within [0.0, 2.0].")
        if self.default_job_opening_intensity < 0.0:
            issues.append("default_job_opening_intensity must be >= 0.0.")
        return issues


@dataclass
class BridgeRecordInput:
    """Observed baseline record for a bridge, state, or jurisdiction."""

    record_id: str
    jurisdiction: str
    observed_year: int
    base_grade: float | None = None
    poor_share: float | None = None
    fair_share: float | None = None
    job_opening_intensity: float | None = None
    labor_replacement_ratio: float | None = None
    continuity_flag: str = "OBSERVED"
    extra_notes: dict[str, str] = field(default_factory=dict)


@dataclass
class AnnualProjectionRow:
    """Modeled trajectory row for a single year (strictly separated from observed inputs)."""

    record_id: str
    jurisdiction: str
    year: int
    data_regime: str
    model_classification: str
    projected_condition_stress: float
    projected_workforce_stress: float
    projected_composite_stress: float
    used_assumed_workforce_inputs: bool
    data_gaps: list[str]


def _clamp01(value: float) -> float:
    return max(0.0, min(1.0, value))


def _derive_condition_stress(
    record: BridgeRecordInput,
    year: int,
    assumptions: ProjectionAssumptions,
    gaps: list[str],
) -> float:
    """Compute a 0.0-1.0 condition stress score without fabricating missing values."""
    years_elapsed = max(0, year - assumptions.base_year)

    # Base_Grade expected on a 0..9 NBI component scale (lower grade = higher stress).
    # If base_grade is absent, fall back to poor_share + 0.35 * fair_share if present.
    if record.base_grade is not None:
        if not (0.0 <= record.base_grade <= 9.0):
            gaps.append(f"Base_Grade out of expected 0-9 range ({record.base_grade}); clamped.")
        clamped_grade = max(0.0, min(9.0, record.base_grade))
        base_stress = 1.0 - (clamped_grade / 9.0)
    elif record.poor_share is not None:
        fair_component = 0.35 * (record.fair_share if record.fair_share is not None else 0.0)
        if record.fair_share is None:
            gaps.append("Fair_Share missing; treated as 0.0 in condition fallback.")
        base_stress = _clamp01(record.poor_share + fair_component)
    else:
        gaps.append("Missing both Base_Grade and Poor_Share; condition stress marked NaN.")
        return float("nan")

    drift_add = years_elapsed * assumptions.annual_condition_drift_per_year
    snbi_add = (
        assumptions.snbi_transition_load_factor
        if assumptions.base_year <= year <= assumptions.snbi_compliance_deadline_year
        else 0.0
    )
    return _clamp01(base_stress + drift_add + snbi_add)


def _derive_workforce_stress(
    record: BridgeRecordInput,
    year: int,
    assumptions: ProjectionAssumptions,
    gaps: list[str],
) -> tuple[float, bool]:
    """Compute a 0.0-1.0 workforce/replacement stress score and flag assumed inputs."""
    used_assumption = False

    if record.job_opening_intensity is not None:
        intensity = record.job_opening_intensity
    else:
        intensity = assumptions.default_job_opening_intensity
        used_assumption = True
        gaps.append("Job_Opening_Intensity missing; using scenario assumption.")

    if record.labor_replacement_ratio is not None:
        replacement_ratio = record.labor_replacement_ratio
    else:
        replacement_ratio = assumptions.default_labor_replacement_ratio
        used_assumption = True
        gaps.append("Labor_Replacement_Ratio missing; using scenario assumption.")

    if year > 2035:
        extra_years_past_2035 = year - 2035
        intensity = intensity + (extra_years_past_2035 * assumptions.post_2035_workforce_step_change)
        replacement_ratio = max(
            0.0, replacement_ratio - (extra_years_past_2035 * assumptions.post_2035_workforce_step_change)
        )
        used_assumption = True
        gaps.append(
            f"Year {year} is beyond BLS 2025-2035 projection window; post-2035 step assumption applied."
        )

    # Replacement deficit: when replacement_ratio < 1.0, deficit grows toward 1.0.
    replacement_deficit = _clamp01(1.0 - min(replacement_ratio, 1.5) / 1.5)
    opening_pressure = _clamp01(intensity)
    score = _clamp01(0.55 * replacement_deficit + 0.45 * opening_pressure)
    return score, used_assumption


def project_bridge_stress_through_2040(
    records: Iterable[BridgeRecordInput],
    assumptions: ProjectionAssumptions | None = None,
) -> list[AnnualProjectionRow]:
    """Generate annual modeled stress rows from assumptions.base_year through target_year (default 2040).

    Observed inputs are never mutated or overwritten; every output row carries
    `data_regime="PROJECTED_MODEL_OUTPUT"` and `model_classification="MODEL UNDER DEVELOPMENT"`.
    """
    cfg = assumptions or ProjectionAssumptions()
    validation_errors = cfg.validate()
    if validation_errors:
        raise ValueError("Invalid ProjectionAssumptions: " + "; ".join(validation_errors))

    rows: list[AnnualProjectionRow] = []
    for rec in records:
        for year in range(cfg.base_year, cfg.target_year + 1):
            gaps: list[str] = []
            if rec.continuity_flag != "OBSERVED":
                gaps.append(f"Continuity flag is '{rec.continuity_flag}' (not 'OBSERVED').")

            cond_stress = _derive_condition_stress(rec, year, cfg, gaps)
            work_stress, used_assumption = _derive_workforce_stress(rec, year, cfg, gaps)

            if math.isnan(cond_stress) or math.isnan(work_stress):
                comp_stress = float("nan")
            else:
                comp_stress = _clamp01(
                    cfg.condition_weight * cond_stress + cfg.workforce_weight * work_stress
                )

            rows.append(
                AnnualProjectionRow(
                    record_id=rec.record_id,
                    jurisdiction=rec.jurisdiction,
                    year=year,
                    data_regime="PROJECTED_MODEL_OUTPUT",
                    model_classification=MODEL_CLASSIFICATION,
                    projected_condition_stress=cond_stress,
                    projected_workforce_stress=work_stress,
                    projected_composite_stress=comp_stress,
                    used_assumed_workforce_inputs=used_assumption,
                    data_gaps=gaps,
                )
            )
    return rows

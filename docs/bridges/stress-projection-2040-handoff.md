# Bridge Stress Predictive Model — Handoff & Status Report

* **Project Name:** Infrastructure and Bridge Stress Predictive Model (`src/infrastructure_model/bridges/stress_projection.py`)
* **Classification:** `MODEL UNDER DEVELOPMENT`
* **Date:** 2026-12-02
* **Target Audience:** ChatGPT (review, documentation organization, and publication workflow for The Foundry)

## 1. Current Status & Scope Boundaries
This module is an initial **MODEL UNDER DEVELOPMENT** projection scaffold built on top of existing repository ingestion, coordinate decoding, and longitudinal matching modules in `src/infrastructure_model/bridges/`. It is **not** an `OPERATIONAL MODEL` and is **not** ready to be presented as validated empirical forecasting.

## 2. Documented Reference Anchors Used
* **FHWA National Bridge Inventory (NBI) & SNBI Transition:** ~623,000 U.S. bridges overall (~44.1% Good, ~49.1% Fair, ~6.8% Poor by lowest component rating); SNBI transition submittals starting in 2026, transition tool sunset in June 2026, and verified SNBI compliance due March 15, 2028.
* **U.S. Bureau of Labor Statistics (BLS OOH, 2025–2035):** Civil engineers (~380,600 jobs in 2025; +6% projected growth / +24,500 jobs; ~22,700 average annual openings); civil engineering technologists and technicians (+3% projected growth).

## 3. Observed vs. Projected Separation & Gap Handling
* Every output row is explicitly tagged with `data_regime="PROJECTED_MODEL_OUTPUT"` and `model_classification="MODEL UNDER DEVELOPMENT"`.
* Missing condition inputs (`Base_Grade` and `Poor_Share`) emit `NaN` and record a data-gap note rather than fabricating scores.
* Missing workforce inputs (`Job_Opening_Intensity`, `Labor_Replacement_Ratio`) and years past 2035 (outside the BLS 2025–2035 window) flag `used_assumed_workforce_inputs=True` and log explicit gap/assumption messages.

## 4. Known Limitations & Next Validation Steps
* Condition drift, SNBI transition load, and workforce weights are scenario parameters requiring empirical calibration against multi-year observed bridge condition histories and state/regional labor data.
* Out-of-sample backtesting and error metrics have not yet been run on full state-level panels.

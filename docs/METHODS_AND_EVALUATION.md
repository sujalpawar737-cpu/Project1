# Methods and evaluation plan

## Research alignment
The approved synopsis frames AdaptTwin as a data-sparse manufacturing Digital Twin framework for MSMEs, using existing manual/Excel records, machine-risk analysis, bottleneck identification, lightweight what-if simulation and an accessible decision dashboard. The synopsis explicitly positions the prototype as an early Digital Shadow rather than a fully connected real-time Digital Twin.

## Research questions
1. Can heterogeneous, incomplete factory records be normalised with visible quality checks while retaining source provenance?
2. Can machine/event histories support useful risk or anomaly signals under chronological, leakage-aware evaluation?
3. Can a transparent process model expose bottlenecks and compare operational what-if decisions using measured data plus editable assumptions?
4. Can the resulting interface communicate evidence and uncertainty to a non-specialist operator?

## Evaluation principles
- Profile each source independently: schema, units, timestamps, missingness, duplicates, labels, provenance and licence.
- Use chronological train/validation/test splits for temporal machine histories. Do not randomly split adjacent windows.
- For event-risk classification report class prevalence, precision, recall, average precision / PR-AUC, calibration where meaningful and alert burden per exposure period.
- For scheduling, first reproduce the published/reference baseline and objective definitions. Compare feasible schedules using the same constraints and objective calculations.
- For simulation, test invariants (capacity non-negative, unavailable resources not scheduled, no processing outside configured shifts once shift logic is implemented) and compare with historical cases where enough records exist.
- Report confidence limits and small-sample limitations. Do not claim generalisation to Indian MSME factories from public datasets alone.

## Current status
The initial repository implementation contains a deterministic aggregate capacity estimate and a configurable scenario calculation. It does not yet contain the source-specific ML pipelines, published cheese scheduling reproduction or calibrated discrete-event model. No predictive performance figures are claimed.

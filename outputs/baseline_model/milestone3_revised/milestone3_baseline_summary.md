# Milestone 3 — Baseline Model Evaluation

- Source: `outputs\census_transit_integration\data\hamilton_census_transit_integrated.csv`
- Method: deterministic 75th/25th percentile screening
- Census tracts: 150; core eligible: 139
- High-growth cutoff: 6.599%
- Low-access cutoff: 0.000 scheduled boardable departures
- Growth–Transit Gap tracts: 11 (7.33% of all tracts)
- Zero-departure tracts: 54
- Percentile scenarios evaluated: 9
- Scenario gap counts: 10–12
- Spatial output: validated_and_exported

## Interpretation and limitations
This is an internally validated descriptive screening model, **not** a supervised predictor. It does not have an independent target, test-set accuracy, or causal interpretation. Population growth (2016–2021) and scheduled GTFS accessibility (2026) refer to different periods. Accessibility represents scheduled service rather than reliability, capacity or door-to-door travel time. Percentile ties and zero-service concentrations affect group sizes. Review the 90% coverage screen and population-normalized sensitivity files before policy conclusions.

## Milestone 3 follow-up
Confirm the exact Tuesday service date and GTFS calendar exception handling in the upstream notebook; document source licenses and environment installation commands; commit the notebook, README, and appropriately licensed data links; provide the required demonstration video and coding-assistance declaration. If the rubric requires supervised machine learning, develop and evaluate that separately using a non-circular target and a leakage-aware validation split.

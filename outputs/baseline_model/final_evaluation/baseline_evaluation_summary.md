# Hamilton Transit Accessibility
## Baseline Model Evaluation Summary

### Model Definition
- Geographic units: 150 census tracts
- Model type: Deterministic rule-based classification
- Population growth period: 2016–2021
- Transit reference year: 2026
- High-growth threshold: 6.784%
- Low-accessibility threshold: 0 departures

### Baseline Findings
- Growth–Transit Gap tracts: 11
- Percentage of census tracts: 7.33%
- Reference gaps stable across all nine percentile scenarios: 10

### Sensitivity Analysis
- Threshold scenarios evaluated: 9
- Gap count range: 10–12
- The 90% coverage screen excludes all 11 reference gaps.
- Population normalization retains the original 11 reference gaps.
- Nearest-stop proximity is not equivalent to scheduled accessibility.

### Spatial Findings
- Reference gaps with nearest-stop distance above 800 m: 6
- Reference gaps below 90% reported service coverage: 11

### Validation
- Internal evaluation validation: Passed
- Spatial validation: Passed
- Mapping export validation: Passed

### Limitations
The results are conditional on the selected GTFS service date,
spatial catchment methodology, classification thresholds,
and the interpretation of the service-coverage indicator.

The 2016–2021 population growth period and 2026 transit
reference year are not contemporaneous.

Alternative catchment radii and GTFS service dates have
not yet been evaluated.

### Conclusion
The baseline identifies potential mismatches between
historical population growth and scheduled transit
accessibility. The findings are suitable for preliminary
planning investigation but do not independently establish
that identified areas are underserved.

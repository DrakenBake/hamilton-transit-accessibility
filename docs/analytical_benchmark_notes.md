# Analytical benchmark notes

Historical transcription, not a new analytical run. M2 and M3 are reported results; M4 values are from Phase 2 saved-output audits, with tagged artifact reconciliation pending. The commit is a preservation reference, not proof that each value was generated at that commit.

- Preserve M2 June 30, M4 July 7 and October 20 EDA, and November 3 primary service separately. Scheduled events are not regular boardable departures.
- Exclude the unvalidated M2 GTFS correlation of 0.616 from accepted benchmarks.
- M3 uses population-only labels; M4 expands to population or dwelling growth. Both historical ML experiments use full-cohort reference thresholds. Their metrics are not independent future-demand predictions.
- Historical M4 champion: random forest by training CV average precision. Reassess prospectively.
- Exact counts are regression checks only when source, cohort and definitions are unchanged. Rounded values require precision-aware comparison; timings are comparative, not equality tests.
- Preserve undefined dwelling growth and adjustment flags. Do not infer flag code meanings.
- Final results must be stored separately; do not overwrite this historical register.

# GTFS Final Audit — Analytical Limitations

## Analysis scope
- Agency: Hamilton Street Railway (HSR)
- Selected service date: Tuesday, November 3, 2026
- Data source: GTFS static scheduled-service feed

## Temporal representativeness
The results describe one selected Tuesday, not every weekday,
weekend, holiday, or seasonal service period.

## Service calendar
Calendar rules and date exceptions determine eligible trips.
Trips without established operating dates are excluded from
date-specific calculations pending verification.

## Scheduled versus observed service
Scheduled events and boardable departures represent planned
service supply, not observed reliability or passenger demand.

## Boarding restrictions
Regular boarding indicators exclude events where GTFS pickup
restrictions prohibit regular passenger boarding.

## Shared-coordinate stops
Distinct stop identifiers sharing coordinates are retained.
Spatial analysis must distinguish stop identifiers from unique
physical coordinate locations.

## Expected missingness
Service span remains undefined at stops without regular
boardable departures; missing spans are not replaced with zero.

## Temporal indicator definitions
GTFS times beyond 24:00 are retained. The current overnight
indicator covers times at or beyond 24:00, rather than all
clock-time events between midnight and early morning.

## Spatial accessibility
Stop-level indicators do not measure walking-network access,
barriers, observed service performance, or passenger demand.
Census tract-level accessibility depends on subsequent spatial
aggregation assumptions and distance thresholds.

## Baseline model
The GTFS indicators support the subsequent Growth–Transit Gap
analysis but do not independently validate the baseline model.

## Reproducibility
Passing validation checks does not replace a successful
fresh-kernel, top-to-bottom notebook execution.

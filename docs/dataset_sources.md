# Hamilton Transit Accessibility — Dataset Source Registry

## 1. Purpose and scope

This registry documents primary, supporting and candidate datasets identified during the project. It supports Milestone 4 reproducibility, attribution and data governance.

The analytical study concerns 2016–2021 demographic growth and scheduled HSR accessibility in 2026 across the 150-tract Hamilton study cohort.

Paths are relative to the project root. Availability indicates local file presence, not analytical validation.

Acquisition dates are not inferred from file modification timestamps. Exact dates remain unconfirmed unless supported by original acquisition records.

## 2. Dataset inventory

| ID | Dataset | Analytical role |
| --- | --- | --- |
| DS01 | 2021 Census Profile | Primary census input |
| DS02 | Combined 2016–2021 Census Dataset | Supporting historical and exploratory input |
| DS03 | GeoSuite Adjusted Historical Census Counts | Primary harmonized growth input |
| DS04 | 2021 Census Tract Boundary File | Primary spatial input |
| DS05 | 2021 Census Subdivision Boundary File | Geographic validation input |
| DS06 | HSR GTFS Static Schedule Feed | Primary transit input |
| DS07 | HSR Bus Routes Spatial Dataset | Supplementary spatial source |
| DS08 | HSR Bus Stops Spatial Dataset | Supplementary spatial source |
| DS09 | Hamilton 2016 Census Profile | Original Milestone 1 candidate source |

## 3. Dataset provenance and availability

### DS01 — 2021 Census Profile

- **Provider:** Statistics Canada
- **Analytical role:** Primary census input
- **Source:** https://www12.statcan.gc.ca/census-recensement/2021/
- **Temporal coverage:** 2021, including historical comparison fields
- **Geographic coverage:** Canadian census geography; Hamilton subset
- **Analytical purpose:** Census characteristics and geographic reconciliation.
- **Licence:** Statistics Canada Open Licence
- **Licence reference:** https://www.statcan.gc.ca/en/terms-conditions/open-licence
- **Acquisition date:** Not independently confirmed.
- **Limitations:** Exact original download URL and acquisition date require confirmation. Historical comparisons must use harmonized geography.
- **Local source files:**
  - `data/census/2021_Hamilton_census.csv` — Present

### DS02 — Combined 2016–2021 Census Dataset

- **Provider:** Original provenance to confirm
- **Analytical role:** Supporting historical and exploratory input
- **Source:** Exact source URL requires confirmation.
- **Temporal coverage:** 2016–2021
- **Geographic coverage:** Hamilton-related census records
- **Analytical purpose:** Initial historical comparison and profiling.
- **Licence:** Source-specific licence requires confirmation
- **Licence reference:** Pending provenance confirmation
- **Acquisition date:** Not independently confirmed.
- **Limitations:** Not the authoritative source for final harmonized tract-level growth calculations.
- **Local source files:**
  - `data/census/2016_2021_census.csv` — Present

### DS03 — GeoSuite Adjusted Historical Census Counts

- **Provider:** Statistics Canada
- **Analytical role:** Primary harmonized growth input
- **Source:** https://www12.statcan.gc.ca/census-recensement/2021/geo/index-eng.cfm
- **Temporal coverage:** 2016 and 2021
- **Geographic coverage:** 2021 census tract geography
- **Analytical purpose:** Harmonized population, total dwelling and occupied dwelling counts for growth calculations.
- **Licence:** Statistics Canada Open Licence
- **Licence reference:** https://www.statcan.gc.ca/en/terms-conditions/open-licence
- **Acquisition date:** Not independently confirmed.
- **Limitations:** Exact export URL and acquisition date require confirmation. Adjustment flags and undefined percentage changes require appropriate treatment.
- **Local source files:**
  - `data/census/CT2021_2016.csv` — Present

### DS04 — 2021 Census Tract Boundary File

- **Provider:** Statistics Canada
- **Analytical role:** Primary spatial input
- **Source:** https://www12.statcan.gc.ca/census-recensement/2021/geo/sip-pis/boundary-limites/index2021-eng.cfm?year=21
- **Temporal coverage:** 2021 census geography
- **Geographic coverage:** Canadian census tracts
- **Analytical purpose:** Identify the Hamilton tract cohort and support spatial integration and accessibility mapping.
- **Licence:** Statistics Canada Open Licence
- **Licence reference:** https://www.statcan.gc.ca/en/terms-conditions/open-licence
- **Acquisition date:** Not independently confirmed.
- **Limitations:** Source geometry validity and Hamilton boundary membership are addressed in WP1.
- **Local source files:**
  - `data/census/CT_2021/lct_000b21a_e.shp` — Present
  - `data/census/CT_2021/lct_000b21a_e.shx` — Present
  - `data/census/CT_2021/lct_000b21a_e.dbf` — Present
  - `data/census/CT_2021/lct_000b21a_e.prj` — Present

### DS05 — 2021 Census Subdivision Boundary File

- **Provider:** Statistics Canada
- **Analytical role:** Geographic validation input
- **Source:** https://www12.statcan.gc.ca/census-recensement/2021/geo/sip-pis/boundary-limites/index2021-eng.cfm?year=21
- **Temporal coverage:** 2021 census geography
- **Geographic coverage:** Canadian census subdivisions
- **Analytical purpose:** Identify the City of Hamilton using CSDUID 3525005 and validate tract membership.
- **Licence:** Statistics Canada Open Licence
- **Licence reference:** https://www.statcan.gc.ca/en/terms-conditions/open-licence
- **Acquisition date:** Not independently confirmed.
- **Limitations:** Boundary-crossing tracts require explicit inclusion criteria.
- **Local source files:**
  - `data/census/CSD_2021/lcsd000b21a_e.shp` — Present
  - `data/census/CSD_2021/lcsd000b21a_e.shx` — Present
  - `data/census/CSD_2021/lcsd000b21a_e.dbf` — Present
  - `data/census/CSD_2021/lcsd000b21a_e.prj` — Present

### DS06 — HSR GTFS Static Schedule Feed

- **Provider:** City of Hamilton / Hamilton Street Railway
- **Analytical role:** Primary transit input
- **Source:** https://opendata.hamilton.ca/GTFS-Static/
- **Temporal coverage:** 2026-06-28 to 2026-12-26; primary service date 2026-11-03; supplementary date 2026-07-07
- **Geographic coverage:** HSR service network
- **Analytical purpose:** Date-specific scheduled boarding opportunities, route availability and spatial accessibility.
- **Licence:** Feed-specific licensing requires confirmation
- **Licence reference:** https://www.hamilton.ca/city-council/data-maps/open-data/open-data-licence-terms-and-conditions
- **Acquisition date:** Not independently confirmed.
- **Limitations:** Static schedules do not measure observed reliability, ridership or actual passenger travel times. The current online feed may differ from the archived 2026 feed used in this project.
- **Local source files:**
  - `data/gtfs_static/stops.txt` — Present
  - `data/gtfs_static/routes.txt` — Present
  - `data/gtfs_static/trips.txt` — Present
  - `data/gtfs_static/stop_times.txt` — Present
  - `data/gtfs_static/calendar.txt` — Present
  - `data/gtfs_static/calendar_dates.txt` — Present
  - `data/gtfs_static/feed_info.txt` — Present

### DS07 — HSR Bus Routes Spatial Dataset

- **Provider:** City of Hamilton
- **Analytical role:** Supplementary spatial source
- **Source:** https://open.hamilton.ca/datasets/hsr-bus-routes/explore
- **Temporal coverage:** Snapshot date requires confirmation
- **Geographic coverage:** HSR route network
- **Analytical purpose:** Supporting geographic and route context.
- **Licence:** Municipal open-data licence; item terms to confirm
- **Licence reference:** https://www.hamilton.ca/city-council/data-maps/open-data/open-data-licence-terms-and-conditions
- **Acquisition date:** Not independently confirmed.
- **Limitations:** Not designated as an essential final pipeline input. Actual analytical use and local filename require confirmation.
- **Local source files:**
  - Local path and final usage not confirmed.

### DS08 — HSR Bus Stops Spatial Dataset

- **Provider:** City of Hamilton
- **Analytical role:** Supplementary spatial source
- **Source:** https://open.hamilton.ca/datasets/hsr-bus-stops/explore
- **Temporal coverage:** Snapshot date requires confirmation
- **Geographic coverage:** HSR stop network
- **Analytical purpose:** Supporting stop geography and comparison.
- **Licence:** Municipal open-data licence; item terms to confirm
- **Licence reference:** https://www.hamilton.ca/city-council/data-maps/open-data/open-data-licence-terms-and-conditions
- **Acquisition date:** Not independently confirmed.
- **Limitations:** GTFS stops.txt is the primary scheduled-service stop source. Actual supplementary use and local filename require confirmation.
- **Local source files:**
  - Local path and final usage not confirmed.

### DS09 — Hamilton 2016 Census Profile

- **Provider:** City of Hamilton
- **Analytical role:** Original Milestone 1 candidate source
- **Source:** https://open.hamilton.ca/datasets/census-profile-2016/explore
- **Temporal coverage:** 2016
- **Geographic coverage:** City of Hamilton
- **Analytical purpose:** Original historical demographic context.
- **Licence:** Municipal open-data licence; item terms to confirm
- **Licence reference:** https://www.hamilton.ca/city-council/data-maps/open-data/open-data-licence-terms-and-conditions
- **Acquisition date:** Not independently confirmed.
- **Limitations:** Final pipeline dependency not established. Do not assume this is the source of DS02.
- **Local source files:**
  - Local path and final usage not confirmed.

## 4. Data governance and attribution

Statistics Canada datasets must be attributed to their original provider in accordance with the applicable Statistics Canada Open Licence.

Municipal datasets must comply with the applicable City of Hamilton and dataset-specific licensing terms. Public availability does not establish unrestricted redistribution rights.

The HSR GTFS feed licence must be confirmed before redistributing the archived feed.

Original source files should remain unchanged. Cleaning, transformation and integration should produce separate derived analytical datasets.

Census tract results describe geographic aggregates, not individual residents. Avoid stigmatizing geographic areas or interpreting scheduled accessibility as observed passenger demand.

## 5. Outstanding source documentation

- Confirm the original provenance and licence of DS02.
- Confirm exact Census Profile and GeoSuite acquisition links.
- Recover acquisition dates where records are available.
- Confirm the HSR GTFS feed-specific licence.
- Confirm actual use of supplementary spatial datasets.
- Resolve missing required inputs before pipeline execution.

These items are tracked here rather than in a separate source-validation register.

## 6. Reproducibility references

- `config/project_config.json`: shared analytical settings.
- `docs/environment/`: environment and dependency records.
- `docs/analytical_benchmark_register.csv`: historical results.
- `README.md`: installation and execution instructions.

Final analytical validity is established through the census, GTFS, integration and model evaluation work packages, not by source-file presence alone.

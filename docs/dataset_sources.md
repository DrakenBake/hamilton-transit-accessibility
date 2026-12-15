# Hamilton Transit Accessibility — Dataset Source Registry

## 1. Purpose and scope

This registry documents primary, supporting and candidate datasets identified during the project. It supports Milestone 4 reproducibility, attribution and data governance.

The analytical study concerns 2016–2021 demographic growth and scheduled HSR accessibility in 2026 across the 150-tract Hamilton study cohort.

Paths are relative to the project root. Availability indicates local file presence as documented in the registry and December 14, 2026 inventory, not analytical validation. Product URLs identify sources, not proof of the exact downloaded archive. Raw source datasets are Git-ignored in the supplied inventory; preserve local originals and document access and reconstruction requirements.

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
- **Source:** Census Profile, 2021 Census of Population
- **Product page:** https://www12.statcan.gc.ca/census-recensement/2021/dp-pd/prof/index.cfm?Lang=E
- **Download page:** https://www12.statcan.gc.ca/census-recensement/2021/dp-pd/prof/details/download-telecharger.cfm?Lang=E
- **Temporal coverage:** 2021, including historical comparison fields
- **Geographic coverage:** Canadian census geography; Hamilton subset
- **Analytical purpose:** Census characteristics and geographic reconciliation.
- **Licence:** Statistics Canada Open Licence
- **Licence reference:** https://www.statcan.gc.ca/en/terms-conditions/open-licence
- **Acquisition date:** Not independently confirmed.
- **Limitations:** Exact downloaded archive version and acquisition date require confirmation. Historical comparisons must use harmonized geography.
- **Local source files:**
  - `data/census/2021_Hamilton_census.csv` — Present

### DS02 — Combined 2016–2021 Census Dataset

- **Provider:** Statistics Canada
- **Analytical role:** Supporting historical and exploratory input
- **Source:** Population and dwelling counts: Census metropolitan areas, tracted census agglomerations and census tracts
- **Table identifier:** 98-10-0014-01
- **Source URL:** https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=9810001401
- **DOI:** https://doi.org/10.25318/9810001401-eng
- **Temporal coverage:** 2016–2021
- **Geographic coverage:** Census metropolitan areas, tracted census agglomerations and census tracts; Hamilton-related records used for exploratory analysis
- **Analytical purpose:** Initial historical comparison and profiling.
- **Licence:** Statistics Canada Open Licence
- **Licence reference:** https://www.statcan.gc.ca/en/terms-conditions/open-licence
- **Acquisition date:** Not independently confirmed.
- **Limitations:** Not the authoritative source for final harmonized tract-level growth calculations.
- **Local source files:**
  - Original source filename (reported): `98100014.csv`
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
- **Boundary type:** Cartographic Boundary File (CBF)
- **Boundary format:** ESRI Shapefile
- **Configured census CRS:** EPSG:3347 (source projection metadata not independently inspected)
- **Distance-analysis CRS:** EPSG:26917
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
- **Boundary type:** Cartographic Boundary File (CBF)
- **Boundary format:** ESRI Shapefile
- **Configured census CRS:** EPSG:3347 (source projection metadata not independently inspected)
- **Distance-analysis CRS:** EPSG:26917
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
- **Feed publisher:** HSR
- **Feed version:** 2026 Summer & 2026 Fall Merged
- **Feed language:** English
- **Temporal coverage:** 2026-06-28 to 2026-12-26
- **Primary service date:** 2026-11-03
- **Supplementary service date:** 2026-07-07
- **Representative weekday:** Tuesday
- **Version evidence:** Previously supplied `feed_info.txt` metadata; original archive checksum not independently verified.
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
  - `data/census/Census Profile 2016/Census_Profile_by_Census_Tract_2016.csv` — Listed in December 14, 2026 inventory; final usage not confirmed.
  - Associated shapefile components and `OH_CENSUS_2016_TRACT_metadata.pdf` are also listed in the same directory.

## 4. Data governance and attribution

Statistics Canada datasets must be attributed to their original provider in accordance with the applicable Statistics Canada Open Licence.

Municipal datasets must comply with the applicable City of Hamilton and dataset-specific licensing terms. Public availability does not establish unrestricted redistribution rights.

The HSR GTFS feed licence must be confirmed before redistributing the archived feed.

Original source files should remain unchanged. Cleaning, transformation and integration should produce separate derived analytical datasets.

Census tract results describe geographic aggregates, not individual residents. Avoid stigmatizing geographic areas or interpreting scheduled accessibility as observed passenger demand.

## 5. Outstanding source documentation

- Confirm the exact downloaded Census Profile archive and GeoSuite export/acquisition links.
- Preserve the original DS02 archive or acquisition record where available; product identity is documented from the reported original filename and table URL.
- Confirm source boundary CRS against the original `.prj` files.
- Recover acquisition dates where records are available.
- Confirm the HSR GTFS feed-specific licence.
- Confirm actual use of DS07–DS09; DS07 and DS08 local paths remain unconfirmed.
- Establish the provenance and role of `data/census/2021_Hamilton_CMA_Census_Tracts.csv`, listed in the inventory but not assigned a source ID pending verification.
- Resolve missing required inputs before pipeline execution.

These items are tracked here rather than in a separate source-validation register.

## 6. Reproducibility references

- `config/project_config.json`: shared analytical settings.
- `docs/environment/`: environment and dependency records.
- `docs/analytical_benchmark_register.csv`: historical results.
- `README.md`: installation and execution instructions.

Final analytical validity is established through the census, GTFS, integration and model evaluation work packages, not by source-file presence alone.

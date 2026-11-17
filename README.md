# Hamilton Transit Accessibility

## CIND820 — Big Data Analytics Capstone | Milestone 3

## Study area: City of Hamilton, Ontario, Canada

**Analysis unit:** 150 census tracts (2021 geography)

### Project overview

This project examines where 2016–2021 population growth in Hamilton coincides with relatively limited scheduled public-transit accessibility. It integrates Statistics Canada census information, 2021 census tract geography, and Hamilton Street Railway (HSR) General Transit Feed Specification (GTFS) static schedule data.

The analysis is an exploratory planning-screening exercise, not a causal study or a measurement of observed transit reliability, ridership, or individual travel needs.

### Research objectives

1. Describe population growth and related housing indicators across Hamilton census tracts between 2016 and 2021.
2. Measure the geographic distribution of scheduled transit service using validated HSR GTFS records.
3. Identify tracts where high historical population growth overlaps with low scheduled accessibility.
4. Test the sensitivity of those classifications to alternative thresholds and spatial assumptions.
5. Compare a transparent rule-based screening baseline with machine-learning classifiers, while documenting target construction and leakage limitations.

### Data and reference period

| Input | Role |
| --- | --- |
| Statistics Canada 2021 Census Profile, including 2016 comparison fields | Population, dwellings, density, and population growth |
| GeoSuite / adjusted historical population and dwelling information | Historical comparison and reconciliation, where applicable |
| 2021 census tract boundary files | Tract geometry and spatial integration |
| HSR GTFS static feed | Stops, routes, trips, stop times, service calendars, and exceptions |


The primary scheduled-service reference date is Tuesday, November 3, 2026. The November 2–8, 2026 week is used for temporal checks and comparisons where specified. The analyzed feed's documented coverage is June 28–December 26, 2026; actual date-specific eligibility must also be determined from calendar.txt and calendar_dates.txt.

The 2016–2021 census comparison and 2026 schedule are from different periods. Their combination does not measure a historical change in transit accessibility.

### Methodology

The workflow validates and prepares GTFS and census data, reconciles geographic identifiers, spatially integrates scheduled stop service with Hamilton's 150 census tracts, and computes tract-level indicators. The primary accessibility measure is scheduled boardable departures under the project's spatial-access assumptions. Nearest-stop distance and route availability are supporting indicators, not interchangeable substitutes for boardable service.

The spatial analysis uses a 400 m Euclidean representative-point catchment as the principal specification, with 600 m and 800 m and alternative tract-wide assumptions examined in sensitivity analysis. These distances are not pedestrian-network travel distances.

The reference Growth–Transit Gap category is defined by the intersection of high population growth (at or above the 75th percentile) and low scheduled accessibility (at or below the 25th percentile). Thresholds are relative to the Hamilton study sample and are not external service standards.

The machine-learning evaluation compares a majority-class dummy classifier, logistic regression, and random forest on a held-out set, supplemented by cross-validation and geographic robustness checks. The prediction target is derived from the screening rule; high model accuracy indicates replication of that rule, not independently validated prediction of transit need.

### Selected Milestone 3 findings

- 150 census tracts are included in the validated integrated analysis.
- 11 tracts (7.33%) meet the reference Growth–Transit Gap definition.
- 10 of the 11 reference gap tracts remain classified as gaps across all examined threshold-sensitivity scenarios.
- The held-out evaluation covers 38 tracts. Logistic regression achieves approximately 0.971 balanced accuracy and 0.750 F1-score on the rule-derived target; this is not a claim of predictive validity for real-world unmet demand.
- The technical analysis includes 14 numbered figures, with explanatory notes and saved notebook outputs.
See the technical notebook and Milestone 3 report for full tables, checks, assumptions, caveats, and model comparisons.

### Project stages and notebook execution order

The analysis is organized into 13 numbered notebooks followed by a consolidated Milestone 3 technical analysis. The filenames below are descriptive, stable stems; local working copies may have version suffixes such as (2) or (7).

| Order | Notebook | Purpose / principal deliverable |
| --- | --- | --- |
| 01 | `01_data_exploration` | Inspect and profile the raw GTFS static tables and source structure. |
| 02 | `02_gtfs_data_validation` | Audit identifiers, relationships, geographic coordinates, and service-date eligibility. |
| 03 | `03_gtfs_exploratory_analysis` | Describe route, stop, trip, and service patterns; compare selected summer/fall schedules. |
| 04 | `04_gtfs_cleaning_transformation` | Record cleaning decisions, reconcile service calendars and exceptions, and export validated GTFS tables. |
| 05 | `05_gtfs_spatial_accessibility` | Produce Tuesday stop-level service statistics and tract-level spatial accessibility indicators. |
| 06 | `06_census_profiling` | Profile the census sources, data types, missingness, and quality limitations. |
| 07 | `07_census_geography_validation` | Validate Hamilton census tract selection and geographic identifiers. |
| 08 | `08_census_data_exploration` | Summarize census population, dwelling, density, and related variables. |
| 09 | `09_population_growth_analysis` | Reconcile 2016/2021 population comparisons and analyze growth. |
| 10 | `10_census_spatial_mapping` | Join census measures to 2021 tract boundaries and map growth patterns. |
| 11 | `11_census_transit_integration` | Integrate census and transit accessibility evidence into a 150-tract analytical dataset. |
| 12 | `12_baseline_model_development_evaluation` | Apply Growth–Transit Gap rules and evaluate threshold and spatial sensitivity. |
| 13 | `13_machine_learning_model` | Train and evaluate dummy, logistic regression, and random forest classifiers; audit model features and geographic robustness. |
| Final | `Milestone_3_Technical_Analysis.ipynb` (or final committed name) | Consolidate validated evidence, evaluation results, and 14 captioned figures for Milestone 3. |


**Execution dependency:** Some GTFS and census stages are parallel source-preparation branches. For a straightforward full reproduction, run the numbered notebooks in the order above. The final technical notebook reads previously exported evidence; it does not replace raw-source processing.

### Repository and folder structure

Hamilton_Trans_Access/
├── README.md                          # Project master guide
├── requirements.txt                   # Environment dependencies (create/verify before release)
├── notebooks/                         # Numbered Jupyter notebooks 01–13
│   ├── 01_data_exploration.ipynb
│   ├── ...
│   ├── 13_machine_learning_model.ipynb
│   └── Milestone_3_Technical_Analysis_Figures_Captioned.ipynb
├── outputs/                           # Generated analytical evidence
│   ├── cleaned_gtfs/                  # Cleaned GTFS records, where exported
│   ├── accessibility/                 # Transit accessibility outputs
│   ├── census/                        # Census tables and maps
│   ├── census_transit_integration/    # Integrated tract-level datasets
│   ├── baseline_model/                # Rule classifications and sensitivity plots
│   ├── machine_learning_model/        # Model metrics, predictions, and audits
│   ├── validation_reports/            # GTFS and other validation evidence
│   └── tables/                        # EDA and comparison tables
└── [local source-data directories]    # Raw GTFS, census and boundary inputs
The tree is a logical guide, not a claim that every listed directory or file is already tracked in Git. The actual folder paths and notebook filenames must match the committed repository. Preserve the subfolder layout of validated exports because the consolidated notebook registers some files by explicit project-relative paths. Do not commit .venv/, notebook checkpoints, backups, or redundant large exports.

### Important evidence paths

These project-relative examples are based on the executed technical-analysis evidence and should be verified against the committed repository:

outputs/census_transit_integration/data/hamilton_census_transit_integrated.csv
outputs/machine_learning_model/tables/heldout_model_metrics.csv
outputs/machine_learning_model/tables/reference_target_audit.csv
outputs/machine_learning_model/final_model_selection/final_model_comparison.csv
outputs/machine_learning_model/final_model_selection/logistic_regression_robustness_summary.csv
outputs/census/tables/spatial_join_validation.csv
outputs/tables/bivariate_analysis/gtfs_spearman_correlation_results.csv
outputs/tables/bivariate_analysis/gtfs_correlation_sensitivity_comparison.csv
outputs/tables/seasonal_comparison/gtfs_seasonal_day_type_comparison.csv

### Environment and dependencies

Python 3.13 and Jupyter in Visual Studio Code were used for development. The project uses libraries including pandas, numpy, matplotlib, scikit-learn, and geospatial tools such as geopandas and shapely in the upstream notebooks. Some notebooks may require additional profiling, mapping, and file-format packages.

Use the committed environment specification (requirements.txt or an equivalent environment file) as the authoritative dependency list. If no environment specification has been committed, generate and test one before claiming a fully reproducible environment.

**Example Windows setup:**

py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

The last command assumes requirements.txt exists in the repository. Select the .venv interpreter as the Jupyter kernel in VS Code.

### How to run the project

#### Prerequisites

- Windows, macOS, or Linux with Python 3.13, Jupyter, and a suitable editor (VS Code was used for development).
- The committed notebooks, verified dependency specification, and required source datasets or validated exported evidence.
- Sufficient disk space for the GTFS, census, boundary files, and generated outputs.
From a terminal opened in the project root, create and activate a virtual environment. On Windows PowerShell:

py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

On macOS/Linux, substitute python3.13 -m venv .venv and source .venv/bin/activate. Do not run the requirements command until requirements.txt has been created and tested. Select this environment as the Jupyter kernel in VS Code.

#### Option A — Reproduce the full analytical pipeline

1. Obtain the 2021 Statistics Canada Census Profile, 2016 comparison/GeoSuite inputs, 2021 census tract boundary data, and the HSR GTFS static feed from their official sources. Document source URLs, release/feed version, and retrieval dates; respect redistribution terms.
2. Place raw inputs in the locations expected by the numbered notebooks. Check each notebook's configuration section for exact filenames and paths; there is no verified universal raw-data folder layout.
3. Open the project root in VS Code, select the configured Python kernel, and run notebooks 01–13 in the table above. Each notebook should run from its first cell after a kernel restart, without relying on variables from other open notebooks.
4. Review the saved validation tables and any documented exclusions, especially GTFS calendar/date exceptions, census tract joins, and the 150-tract integrated dataset.
5. Run the final technical analysis notebook and verify the consolidated metrics, charts, and figure notes. Save it with its executed outputs.

#### Option B — Reproduce the Milestone 3 technical analysis from validated outputs

This shorter workflow does not rerun upstream data cleaning or model fitting. It independently summarizes and checks the evidence that those notebooks previously exported.
1. Ensure the validated CSVs and figure files are present in their expected outputs/ subfolders, including the integrated dataset, baseline/sensitivity evidence, and held-out model results.
2. Open the final technical notebook in notebooks/. Confirm that PROJECT_ROOT resolves to the project root and that FILE_PATHS entries use verified, explicit project-relative paths. Do not select duplicate exports by a numeric index.
3. Select the Python kernel, choose Restart Kernel and Run All, and inspect all assertions, tables, and graphics. Confirm that 14 figures have captions directly beneath them.
4. Save the executed notebook with outputs. Review it alongside the milestone report, AI declaration, and video walkthrough.
If a required file is absent, the notebook may stop with FileNotFoundError. That is an evidence-availability issue; obtain or regenerate the validated output rather than bypassing the check. A clean run of Option B does not prove that Option A is reproducible on a new machine.

#### Example portable project-root setup

In a notebook inside notebooks/, this approach works when the Jupyter working directory is either the project root or notebooks/:

from pathlib import Path
cwd = Path.cwd().resolve()
PROJECT_ROOT = cwd.parent if cwd.name.lower() == "notebooks" else cwd
if not (PROJECT_ROOT / "notebooks").is_dir():
    raise FileNotFoundError("Open Jupyter from the project root or notebooks directory")
print("Project root:", PROJECT_ROOT)

The exact path configuration in each committed notebook remains authoritative. An absolute E:-drive path is not portable to another reviewer’s computer.

### Validation and reproducibility safeguards

The technical analysis includes checks for tract count and unique CTUID, GTFS service-date coverage, nonempty evidence exports, baseline category totals, threshold sensitivity, and independent recomputation of held-out classification metrics. Keep CTUID as a string when reading CSVs. Record which duplicate export is canonical and retain provenance for any manual exclusions or reconciliations.

A successful execution of the technical notebook validates its reporting calculations against existing evidence files. It does not, by itself, demonstrate that every upstream transformation can be reproduced from raw data on a new machine.

### Limitations and responsible interpretation

- GTFS represents published scheduled service, not observed reliability, vehicle capacity, or passenger demand.
- Census growth (2016–2021) and GTFS service (2026) are temporally mismatched.
- Euclidean catchments and tract representative points can miss barriers, walk-network effects, and within-tract variation.
- Relative percentile thresholds and zero-heavy service distributions affect screening categories.
- A model trained to reproduce a rule-derived label cannot independently validate the rule or prove unmet transit need.
- Census tract averages do not characterize every resident or establish individual-level accessibility.

### Data provenance, licensing, and privacy

Source data originate from Statistics Canada, City of Hamilton / Hamilton Street Railway, and associated official geographic datasets. Check the current provider-specific attribution, reuse terms, and distribution restrictions before redistributing raw files. Include source URLs and retrieval dates in the Milestone 3 report or a dedicated data-source inventory. No individual-level passenger records are required for this tract-level study.

### AI and coding assistance

AI-assisted support was used during development for code troubleshooting, notebook organization, explanatory Markdown, validation planning, and documentation. Analytical definitions, source provenance, numerical outputs, and conclusions must be checked against the executed code and source evidence. The formal AI-use/coding-assistance declaration accompanying the milestone submission is the authoritative disclosure.

### Submission components

The intended Milestone 3 package consists of the executed technical notebook, compiled milestone report, repository README, code and reproducibility instructions, appropriately shared source data or official download links, an AI/coding-assistance declaration, and the required video walkthrough. Confirm that each component is actually present in the submitted repository or learning platform; this README alone does not verify submission completeness.
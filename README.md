# Hamilton Transit Accessibility

## CIND820 — Big Data Analytics Project

Toronto Metropolitan University

Milestone 4 — Final Results and Report

**Project status:** Analytical refinement and final reporting.

## 1. Project overview

This project examines the relationship between historical
population and dwelling growth and scheduled public transit
accessibility across the City of Hamilton, Ontario, Canada.

The study combines harmonized 2016 and 2021 census information
with 2026 Hamilton Street Railway (HSR) static transit schedules
and census geographic boundaries.

The analytical study cohort consists of 150 census tracts
represented using 2021 census geography.

The project identifies areas where relatively high demographic
growth coincides with comparatively limited scheduled transit
accessibility.

## 2. Stakeholder problem and business value

The intended beneficiaries are municipal urban planners,
transportation planners and HSR service-planning stakeholders.

The stakeholder problem is identifying geographic areas that
may warrant further assessment when prioritizing transit
service planning and infrastructure investment.

The analytical outputs provide a structured screening mechanism
for identifying potential growth-transit accessibility gaps.

The project does not establish actual passenger demand,
optimal route changes or the financial return of transit
investment.

Technical model performance is evaluated separately from
stakeholder decision-making value.

## 3. Research questions

1. Which census tracts within the City of Hamilton experienced
   the greatest population and dwelling growth between 2016
   and 2021?

2. How does scheduled HSR transit accessibility vary across
   Hamilton census tracts in relation to population density
   and historical population and dwelling growth?

3. Which Hamilton census tracts have relatively high
   population or dwelling growth but comparatively low
   scheduled HSR accessibility, and how robust are these
   classifications to alternative analytical assumptions?

Each research question will be addressed using quantitative
results, supporting tables, figures and interpretation.

## 4. Data sources

| Dataset | Provider | Analytical role |
| --- | --- | --- |
| 2021 Census Profile | Statistics Canada | Census characteristics |
| GeoSuite adjusted historical counts | Statistics Canada | Harmonized growth calculations |
| 2021 census tract boundaries | Statistics Canada | Spatial analysis |
| 2021 census subdivision boundaries | Statistics Canada | Geographic validation |
| HSR GTFS static feed | City of Hamilton / HSR | Scheduled transit accessibility |
| Combined census dataset | Provenance under review | Supporting historical analysis |
| Supplementary municipal datasets | City of Hamilton | Supporting context |

The complete dataset inventory, local paths, provenance,
licensing considerations and outstanding documentation
requirements are provided in:

[Dataset source registry](docs/dataset_sources.md)

The archived GTFS feed covers June 28 to December 26, 2026.

The primary service date is Tuesday, November 3, 2026.
Tuesday, July 7, 2026 is retained as a supplementary
temporal sensitivity date.

Source data should remain unchanged. Derived data are
generated through the analytical notebooks.

The archived GTFS feed should not be redistributed until
the applicable feed-specific licensing terms are confirmed.

## 5. Analytical methodology

### 5.1 Census processing

Census records are profiled, geographically validated and
harmonized to the 2021 census tract geography.

GeoSuite adjusted historical population and dwelling counts
support comparable 2016-2021 growth calculations.

The census workflow examines population growth, dwelling
growth, population density, geographic consistency and
consequential data-quality issues.

### 5.2 GTFS processing

The GTFS workflow includes:

- Source profiling and referential integrity validation.
- Service calendar and calendar exception reconciliation.
- Date-specific active trip selection.
- Scheduled stop-event processing.
- Identification of boardable scheduled departures.
- Stop-level and tract-level accessibility aggregation.

Unresolved service dates are not assigned without evidence.

### 5.3 Spatial accessibility

The primary accessibility indicator is:

`accessible_boardable_departures`

This indicator represents scheduled boarding opportunities
associated with eligible transit stops within 400 metres
of a census tract representative point.

The primary distance method is Euclidean proximity rather
than pedestrian-network distance.

Additional indicators include:

- Accessible boardable route count.
- Accessible boarding stop count.
- Nearest stop distance.
- Stop coverage percentage.
- Service coverage percentage.

The workflow uses Python geospatial libraries, including
GeoPandas, Shapely, PyProj and Pyogrio.

The primary distance-analysis coordinate reference system
is EPSG:26917.

The accessibility indicator is a scheduled-service
opportunity proxy. It is not a direct measure of access
to destinations, observed travel times or passenger demand.

### 5.4 Growth-transit gap classification

The descriptive screening methodology identifies census
tracts satisfying both conditions:

- Relatively high population OR dwelling growth.
- Comparatively low scheduled transit accessibility.

The initial descriptive configuration uses the 75th
percentile for high growth and the 25th percentile for
low accessibility.

Sensitivity analysis considers alternative growth
thresholds, accessibility thresholds, spatial distances
and service coverage assumptions.

Tied accessibility values may cause different percentile
settings to produce identical numerical cutoffs. Such
scenarios must not be interpreted as independent evidence
of robustness.

### 5.5 Machine learning

Candidate models include:

- Dummy classifier.
- Logistic regression.
- Random forest.

The machine learning task evaluates the ability of
selected features to reproduce an analytical screening
classification.

It is not a forecast of future transit demand.

Descriptive full-cohort thresholds are distinguished from
machine learning target thresholds.

The corrected evaluation design requires target thresholds
to be derived from training data, with fold-specific
thresholds derived from each cross-validation training
partition.

Preprocessing, model fitting and decision-threshold
selection must not use held-out evaluation observations.

Final implementation and evaluation remain subject to
the analytical verification work packages.

## 6. Repository structure

```text
Hamilton_Trans_Access/
|-- config/
|   `-- project_config.json
|-- data/
|   |-- census/
|   |-- gtfs_static/
|   `-- processed/
|-- docs/
|   |-- dataset_sources.md
|   |-- environment/
|   |-- analytical_benchmark_register.csv
|   |-- analytical_benchmark_notes.md
|   `-- benchmark_reference_manifest.json
|-- notebooks/
|-- outputs/
|-- scripts/
|-- src/
|   |-- __init__.py
|   `-- project_config.py
|-- README.md
`-- requirements.txt
```

The structure identifies the principal analytical and
documentation directories. Some local source files and
generated outputs may not be distributed through GitHub.

Historical supplementary notebooks are not part of the
active numbered execution pipeline.

## 7. Analytical environment

The reference environment is:

- Python 3.13.17.
- Windows 11, 64-bit.
- Visual Studio Code.
- Jupyter Notebook / JupyterLab.
- Git and Git Bash.
- Python environment: hamilton-transit.

The documented reference environment uses an Intel
Core i5-8250U processor and approximately 8 GB RAM.

Hardware details are provided for reproducibility and
interpretation of computational efficiency measurements.

Environment documentation is available in:

[Environment documentation](docs/environment/)

QGIS was not used in the analytical workflow.

## 8. Installation and setup

### 8.1 Obtain the repository

```bash
git clone https://github.com/DrakenBake/hamilton-transit-accessibility.git
cd hamilton-transit-accessibility
```

Repository access requires authorization while the
repository remains private.

### 8.2 Create a Python environment

Use Python 3.13, preferably the documented reference
version where available.

```bash
python -m venv .venv
```

Windows Git Bash:

```bash
source .venv/Scripts/activate
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### 8.3 Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
```

The requirements file contains explicitly identified
analytical, notebook and profiling dependencies.

It does not represent a complete transitive dependency
lockfile. Installation in a clean environment has not
yet been independently verified.

### 8.4 Register the Jupyter kernel

```bash
python -m ipykernel install --user --name hamilton-transit --display-name "Python (hamilton-transit)"
```

Select the registered kernel when opening the notebooks.

### 8.5 Prepare source datasets

Consult `docs/dataset_sources.md` and place the required
source datasets in their documented relative locations.

The exact archived GTFS snapshot is required to reproduce
historical schedule-based results.

Downloading the current online GTFS feed may produce
different results.

## 9. Notebook execution sequence

The following is the planned dependency-based execution
sequence for the final analytical workflow.

Notebook numbering identifies the project organization.
Execution order reflects dependencies between stages.

### Stage A — Census preparation

| Order | Notebook | Purpose |
| --- | --- | --- |
| 1 | 06_census_profiling.ipynb | Census source profiling |
| 2 | 07_census_geography_validation.ipynb | Geographic and historical count validation |
| 3 | 08_census_data_exploration.ipynb | Census exploratory analysis |
| 4 | 09_population_growth_analysis.ipynb | Population and dwelling growth |
| 5 | 10_census_spatial_mapping.ipynb | Spatial census integration and mapping |

### Stage B — GTFS preparation and accessibility

| Order | Notebook | Purpose |
| --- | --- | --- |
| 6 | 01_data_exploration.ipynb | Initial data profiling |
| 7 | 02_gtfs_data_validation.ipynb | GTFS integrity validation |
| 8 | 03_gtfs_exploratory_analysis.ipynb | Transit exploratory analysis |
| 9 | 04_gtfs_cleaning_transformation.ipynb | GTFS cleaning and transformation |
| 10 | 05_gtfs_spatial_accessibility.ipynb | Spatial accessibility calculations |

### Stage C — Integrated analysis and evaluation

| Order | Notebook | Purpose |
| --- | --- | --- |
| 11 | 11_census_transit_integration.ipynb | Census-transit integration and gap screening |
| 12 | 12_baseline_model_development_evaluation.ipynb | Baseline classification and sensitivity analysis |
| 13 | 13_machine_learning_model.ipynb | Machine learning development and evaluation |

Run notebooks in the documented dependency order.

Use the correct Python kernel and restart the kernel
before executing each notebook from beginning to end.

The final dependency sequence and execution instructions
remain subject to end-to-end pipeline verification.

## 10. Shared project configuration

The shared configuration is stored in:

`config/project_config.json`

The configuration defines:

- Project-relative paths.
- Census years and geographic identifiers.
- Primary and supplementary GTFS dates.
- Coordinate reference systems.
- Accessibility distances and indicators.
- Descriptive classification settings.
- Machine learning evaluation settings.

The shared loader is:

`src/project_config.py`

From the project root, configuration can be loaded using:

```python
from src.project_config import (
    load_config,
    get_project_root,
    get_path
)

config = load_config()
project_root = get_project_root()
output_path = get_path("outputs")
```

The loader resolves configured paths relative to the
project directory.

Shared configuration creation and basic validation are
complete. Adoption across the analytical notebooks
remains in progress.

## 11. Model evaluation

Model evaluation is organized around the following
Milestone 4 dimensions.

| Dimension | Evaluation focus |
| --- | --- |
| Effectiveness | Balanced accuracy, precision, recall, F1 and average precision |
| Efficiency | Model fitting time, prediction time and computational resource measurements |
| Stability | Cross-validation variability and geographic validation |
| Interpretability | Feature importance, proxy relationships and actionability |
| Champion selection | Evidence-based comparison of performance and trade-offs |

Class imbalance is explicitly considered because potential
growth-transit gap tracts represent a minority of the
study cohort.

Final model selection will be based on the corrected
evaluation results rather than historical benchmark
performance alone.

Historical held-out results have already been examined.
Consequently, reuse of those observations must not be
described as a completely untouched independent test.

## 12. Results and analytical benchmarks

Historical analytical benchmarks are preserved in:

- [Benchmark register](docs/analytical_benchmark_register.csv)
- [Benchmark notes](docs/analytical_benchmark_notes.md)
- [Benchmark manifest](docs/benchmark_reference_manifest.json)

These records support comparison between milestone
analyses and subsequent methodological corrections.

Historical results are not automatically treated as
final verified findings.

Final quantitative research question answers, classification
results, model metrics and champion selection will be
reported after completion of the remaining analytical
work packages.

## 13. Limitations and ethical considerations

The project recognizes the following limitations:

- Historical census growth and 2026 transit schedules
  represent different reference periods.
- Scheduled departures do not establish actual transit
  reliability, ridership or passenger demand.
- Euclidean proximity does not account for all pedestrian
  barriers or walking-network conditions.
- Census tract representative points may not reflect
  the spatial distribution of all residents.
- Small population denominators can produce extreme
  normalized accessibility indicators.
- Geographic aggregation may conceal within-tract
  differences and individual accessibility barriers.
- Spatial dependence may affect conventional model
  validation assumptions.
- Transit-related features may act as proxies for the
  rule-defined target, limiting predictive interpretation.
- Source licensing and provenance exceptions remain
  documented in the dataset source registry.

The study uses aggregate census and public transit
schedule information rather than individual passenger
records.

Identified geographic areas should be interpreted as
candidates for further planning assessment, not as
definitive evidence of service failure or community need.

## 14. Reproducibility and code integrity

The project maintains:

- A preserved pre-correction repository checkpoint.
- Historical analytical benchmark documentation.
- Environment and dependency documentation.
- A shared configuration and portable path loader.
- Source dataset documentation.
- Version-controlled analytical notebooks.

The exhaustive configuration extraction audit was
deferred in favour of a simplified shared configuration.

Full notebook integration, clean-environment installation
and end-to-end execution remain to be verified.

## 15. Generative AI declaration

Generative AI assistance has been used during project
development for activities including:

- Code development and troubleshooting.
- Notebook organization and documentation.
- Validation procedure development.
- Methodological discussion.
- Report structure and language refinement.

AI-generated suggestions and code require author review,
execution and verification before inclusion in the
submitted analytical workflow.

The final report will include the complete Generative AI
declaration required for Milestone 4 and applicable
Toronto Metropolitan University Policy 60 requirements.

This README statement does not replace that declaration.

## 16. References and attribution

Primary data providers include Statistics Canada and
the City of Hamilton / Hamilton Street Railway.

Source references and licensing considerations are
documented in `docs/dataset_sources.md`.

The final academic report will contain the complete
scholarly literature and dataset references in APA format.

Dataset licensing does not automatically establish a
licence for redistribution of the project source code
or all repository contents.

## 17. Project completion status

| Activity | Status |
| --- | --- |
| Project preservation | Completed |
| Historical benchmark documentation | Completed; reconciliation pending |
| Environment documentation | Completed |
| Shared configuration | Completed; notebook adoption pending |
| Dataset source registry | Completed; provenance exceptions documented |
| README and dependency specification | Initial submission structure prepared |
| Census analytical corrections | Pending final verification |
| GTFS analytical corrections | Pending final verification |
| Integrated and baseline analysis | Pending final verification |
| Machine learning corrections | Pending final verification |
| End-to-end reproducibility | Pending |
| Final Milestone 4 report | In progress |

Target submission date: December 4, 2026.

Final analytical results and completion statuses will be
updated before submission.

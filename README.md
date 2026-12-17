# Hamilton Transit Accessibility

## CIND820 — Big Data Analytics Project

Toronto Metropolitan University

Milestones 4–5 — Final Results, Report and Presentation

**Project status:** Analytical development and controlled technical verification are complete. The original academic report was submitted on December 15, 2026, and revised on December 16, 2026, following feedback received during the Milestone 5 presentation. The repository documents the final analytical methodology, results, reproducibility evidence and methodological limitations.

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

### Business questions

1. Which areas of Hamilton should be prioritized for further transit service evaluation based on historical population and dwelling growth, population density and scheduled public transit accessibility?

2. How can integrated demographic and scheduled transit accessibility information support municipal transportation planning, potential service improvements and coordination between residential development and transit service provision?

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

Each research question is addressed using quantitative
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

### 4.1 Data Sources and Licensing

The Hamilton Transit Accessibility project uses publicly available demographic, geographic and scheduled public transit datasets.

#### Statistics Canada

Census Profile, GeoSuite, population and dwelling counts, and census boundary datasets are subject to the Statistics Canada Open Licence.

Licence: https://www.statcan.gc.ca/en/terms-conditions/open-licence

#### City of Hamilton

Applicable municipal open datasets are subject to the City of Hamilton Open Data Licence, Version 1.1 (January 2017).

Licence: https://www.hamilton.ca/city-council/data-maps/open-data/open-data-licence-terms-and-conditions

The project uses the archived HSR GTFS feed identified as **2026 Summer & 2026 Fall Merged**, covering June 28 to December 26, 2026.

Feed-specific licensing and redistribution permissions remain subject to confirmation. The original archived GTFS files should not be redistributed until the applicable conditions have been established.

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

The machine learning target is a rule-derived, discrete binary 
categorical variable measured on a nominal scale. Class 
labels of 0 and 1 represent non-gap and growth–transit gap 
classifications, respectively.

Five-fold cross-validation was selected to balance training 
sample availability, validation partition size, minority-class 
representation and computational requirements. Ten-fold 
cross-validation was not experimentally evaluated, and no 
claim of empirical superiority is made.

The supplementary machine learning analysis evaluates the 
reproducibility of the analytical screening classification 
rather than independently observed transit demand.

Preprocessing, model fitting and decision-threshold
selection must not use held-out evaluation observations.

The final evaluation uses a CTUID-sorted unstratified outer 
split (seed 42), 112 training and 38 holdout tracts, five 
shuffled random folds and five geographic groups within outer 
training. Balanced and unweighted logistic regression and 
random forest are compared with a majority dummy. Default 
estimator decisions are used without threshold tuning.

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

The repository is publicly accessible. 
Some original source datasets and historical analytical 
artifacts may not be distributed because of licensing, 
privacy or redistribution considerations. Consult the dataset 
source registry before attempting to reproduce the analytical workflow.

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

The following dependency-based execution sequence was used for the
final analytical workflow.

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

All 13 notebooks were reported successfully executed on 12 December 2026 in the existing environment. Preserve the historical Milestone_3_Technical_Analysis.ipynb outside this sequence. Do not delete historical baseline artifacts: Notebook 11 uses the preserved outputs/baseline_model/milestone3_revised/ configuration, classifications and sensitivity tables for reconciliation. This was not a clean-install or empty-output test.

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

Shared configuration creation and basic validation are complete.
The configuration documents the final analytical settings,
although comprehensive adoption across all notebooks has not been
independently verified.

## 11. Model evaluation

Model evaluation is organized around the following
Milestone 4 dimensions.

| Dimension | Evaluation focus |
| --- | --- |
| Effectiveness | Accuracy, balanced accuracy, precision, recall, F1 and average precision |
| Efficiency | Model fitting time, prediction time and computational resource measurements |
| Stability | Cross-validation variability and geographic validation |
| Interpretability | Feature importance, proxy relationships and actionability |
| Champion selection | Evidence-based comparison of performance and trade-offs |

Class imbalance is explicitly considered because potential
growth-transit gap tracts represent a minority of the
study cohort.

The selected ML champion is unweighted logistic regression. Selection excludes the dummy and sorts by mean AP, mean F1, mean recall and mean balanced accuracy (descending), then AP standard deviation, mean fit time and model name (ascending). Model B remains the authoritative deterministic planning framework.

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

### Final analytical findings

- RQ1: Across 150 study tracts, population rose from 536,917 to 569,353 (+6.04%) and total dwellings from 222,918 to 233,564 (+4.78%). These are cohort totals, not official municipal totals. One dwelling growth percentage is undefined because its historical denominator is zero.
- RQ2: The Spearman association of boardable departures with density is 0.572, compared with 0.164 for population growth and -0.037 for dwelling growth. Of 54 zero-departure tracts, 46 have positive area-based service coverage. A zero point-based count does not imply absence of service throughout a tract.
- RQ3: Model A identifies 11 candidates; Model B identifies 14, retaining all 11 and adding three dwelling-driven candidates. Six have stronger convergent evidence: 5370100.04, 5370100.05, 5370144.01, 5370100.03, 5370140.08 and 5370140.05. These are investigation priorities, not automatic service expansion recommendations.

The primary 400 m catchment yields 96 tracts with positive departures; 600 m and 800 m yield 122 and 126. Extended threshold scenarios include accessibility quantiles 0.20, 0.25, 0.30, 0.40 and 0.50; tied cutoffs reduce 45 nominal combinations to 27 distinct scenarios. Stronger evidence requires stability across the extended thresholds, fixed catchments and both dates, with service coverage strictly below 25%.

| Model | Mean CV AP | Mean CV recall | Mean CV F1 | Median fit time (ms) |
| --- | ---: | ---: | ---: | ---: |
| Dummy | 0.098 | 0.000 | 0.000 | 14.71 |
| Logistic regression, balanced | 0.547 | 0.733 | 0.398 | 21.18 |
| Logistic regression, unweighted | 0.563 | 0.067 | 0.100 | 16.08 |
| Random forest, balanced | 0.482 | 0.467 | 0.294 | 1180.22 |
| Random forest, unweighted | 0.425 | 0.267 | 0.200 | 878.34 |

The ML champion has holdout AP 1.000 but recall 0.000 (three false negatives). Its cross-validation AP standard deviation is 0.318; the small AP advantage over balanced logistic regression does not establish statistical superiority. Balanced logistic regression is an operational alternative for investigation, not a retrospectively selected champion. Feature importance is variable across folds and is not causal. Geographic mean and pooled AP give different rankings. No independent ground truth is available.

Latest deterministic median execution times are 1.242 ms (A) and 1.947 ms (B), with peak measured Python memory 6.403 and 8.162 KiB respectively. ML timings use five fits and 100 predictions; Python memory measurements do not represent total process memory.

Evidence locations: `outputs/census_transit_integration/`, `outputs/baseline_model/milestone4_expanded/` and `outputs/machine_learning_model/milestone4_expanded/`. Historical benchmark documents remain preserved.

## 13. Limitations and ethical considerations

The project recognizes the following limitations:

- Rule-derived targets and transit proxy predictors do not establish future demand or independent predictive validity.
- Only three positive holdout cases; default champion recall is zero.
- Threshold, catchment and service-date sensitivity; two Tuesdays do not establish seasonality.
- Aggregate data reduce individual privacy exposure but may obscure disability, socioeconomic disadvantage and pedestrian barriers.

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

All 13 authoritative notebooks completed controlled execution on December 12, 2026, within the existing reference environment.

Technical verification documented:

- 22 of 22 explicitly pinned dependencies matching the reference environment.
- No broken package requirements.
- 32 successful historical geospatial verification checks.
- 39 successful GTFS validation checks.
- 9 successful critical integration validation checks.
- 33 successful technical artifact verification checks.
- Preservation of 223 historical analytical benchmark records.

Independent fresh-environment execution, empty-output regeneration, complete shared configuration adoption and cross-platform compatibility remain unverified.

See [Code evolution](docs/code_evolution.md) and [Environment documentation](docs/environment/) for supporting evidence.

## 15. Generative AI declaration

Generative AI tools, including OpenAI's ChatGPT and GitHub Copilot, were used during Milestones 1–4 of the Hamilton Transit Accessibility project.

Assistance included research planning, methodology, code generation and revision, debugging, validation, spatial and statistical analysis, model development, interpretation, literature discovery and synthesis, repository management, technical documentation, figure development and substantive academic report drafting and editing.

The author executed the analytical notebooks locally and participated in reviewing analytical outputs, technical issues and methodological decisions.

Generative AI assistance does not constitute independent empirical or scholarly evidence. The author remains responsible for the accuracy, integrity and interpretation of the submitted work.

Following the Milestone 5 presentation, ChatGPT supported the review and refinement of technical documentation addressing methodological questions raised during the presentation. These revisions expanded the explanation of the established analytical methodology without changing the underlying implementation, model configurations, evaluation results or champion model selection.

The submitted final report contains the mandatory Generative AI declaration. Further details are provided in the [GenAI declaration](docs/genai_declaration.md).

Disclosure does not replace compliance with CIND820 course-specific permissions or Toronto Metropolitan University Policy 60 — Academic Integrity.

## 16. References and attribution

Primary data providers include Statistics Canada and
the City of Hamilton / Hamilton Street Railway.

Source references and licensing considerations are
documented in `docs/dataset_sources.md`.

The submitted final academic report contains the
scholarly literature, technical documentation and
dataset references in APA format.

Dataset licensing does not automatically establish a
licence for redistribution of the project source code
or all repository contents.

## 17. Project completion status

| Activity | Status |
| --- | --- |
| Research design and methodological development | Complete |
| Historical benchmarks and dataset registry | Complete; provenance exceptions documented |
| Census and GTFS processing | Complete |
| Spatial integration and accessibility analysis | Complete |
| Deterministic baseline development and evaluation | Complete |
| Machine learning development and evaluation | Complete |
| Reference environment verification | 22/22 pinned versions matched at technical checkpoint |
| Shared configuration | Final settings documented; exhaustive adoption unverified |
| Controlled analytical execution | 13/13 authoritative notebooks completed |
| Independent fresh-environment reproduction | Not tested |
| Original Milestone 4 academic report | Submitted December 15, 2026 |
| Milestone 5 presentation | Complete |
| Post-presentation report revision | Completed December 16, 2026 |
| Revised final academic report | Submitted December 16, 2026 |
| Video submission | Pending confirmation |
| Repository visibility | Public |
| Final GitHub repository verification | In progress |
| Academic evaluation | Awaiting results |

The final analytical implementation, results and academic reports are preserved for research traceability. Subsequent analytical changes should be documented separately as post-submission development.

## 18. Final academic report

The original Hamilton Transit Accessibility report was submitted on December 15, 2026, in fulfilment of the CIND820 Milestone 4 reporting requirements.

Following feedback received during the Milestone 5 presentation, the final report was revised on December 16, 2026, to provide additional methodological explanations, technical justification and supporting documentation.

The revisions addressed target variable construction, statistical data types, predictor selection, preprocessing, cross-validation design, classification algorithms, class weighting, evaluation metrics, champion model interpretation and methodological limitations.

The underlying analytical implementation, model configurations, evaluation results and champion model selection remained unchanged.

### Current final report

- [Final Hamilton Transit Accessibility Report (PDF)](docs/final_report/Hamilton_Transit_Accessibility_Final_Report.pdf)

The original December 15, 2026 academic submission is retained separately for historical and academic traceability.

Further information regarding generative AI assistance is provided in the [Generative AI Declaration](docs/genai_declaration.md).
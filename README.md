# SHOTWISE

## Predicting Basketball Shot Success and Optimizing Offensive Shot Selection through Enterprise Analytics

**Student Name:** Darren Nickolas Suciawan  
**NIM:** 2802437096  
**Class:** LA18  
**Course:** Enterprise Analytics (ISYS6933003)  
**Lecturer:** Richard Wiputra  

---

## 1. Project Overview

SHOTWISE is an Enterprise Analytics final project that uses historical NBA shooting data to evaluate shooting efficiency, predict shot success probabilities, and optimize offensive shot selection for the Golden State Warriors.

The project integrates descriptive, predictive, and prescriptive analytics into an interactive decision-support dashboard designed to support data-driven decision-making for coaching staff and basketball analysts.

League-wide NBA data is used for predictive modeling and performance benchmarking, while the Golden State Warriors serve as the primary case study for offensive shot allocation optimization.

---

## 2. Dataset

- **Dataset:** NBA Shot Details
- **Original Source:** NBA Stats
- **Repository:** shufinskiy/nba_data
- **Format:** CSV
- **Granularity:** Individual shot attempt
- **Total Raw Records:** 655,446
- **Original Columns:** 25
- **NBA Teams:** 30
- **Unique Player IDs:** 766

### Selected Seasons

| Season | Dataset File | Analytical Period |
|---|---|---|
| 2022/2023 | shotdetail_2022.csv | Development |
| 2023/2024 | shotdetail_2023.csv | Development |
| 2024/2025 | shotdetail_2024.csv | Independent Evaluation |

**Dataset Source:**  
https://github.com/shufinskiy/nba_data/tree/main/datasets

**License:**  
Apache License 2.0 (source repository; subject to verification). The underlying NBA statistics may be subject to separate usage conditions.

### Dataset Availability and Reproducibility

The raw CSV files are not directly included in this repository due to GitHub browser upload size limitations.

The processed CSV file is approximately 123.90 MiB and exceeds GitHub's standard individual file size limit.

Dataset documentation and reproduction instructions are available in the following directories:

- [Raw Dataset Documentation](data/raw/README.md)
- [Processed Dataset Documentation](data/processed/README.md)

The processed dataset can be reproduced by executing the data loading, preprocessing, and processed dataset export sections of the analysis notebook.

### Data Preprocessing Summary

| Metric | Before Preprocessing | After Preprocessing |
|---|---:|---:|
| Total Records | 655,446 | 655,446 |
| Total Columns | 25 | 28 |
| Missing Values | 0 | 0 |
| Duplicate Records | 0 | 0 |
| Unique Teams | 30 | 30 |
| Unique Player IDs | 766 | 766 |
| Unique Player Names | 790 | 766 |
| Derived Features | 0 | 6 |

The preprocessing pipeline retains 100% of the original records, removes three columns, standardizes player names, transforms data types, and generates six derived features.

The resulting dataset is exported as:

`data/processed/shotwise_processed.csv`

---

## 3. Key Analytical Questions

### Descriptive Analytics

Which shot categories provide the highest historical scoring efficiency for the Golden State Warriors compared with the NBA benchmark?

### Predictive Analytics

How accurately can shot characteristics predict the probability of a successful basketball shot in an unseen NBA season?

### Prescriptive Analytics

How should the Golden State Warriors redistribute their shot attempts to maximize expected points under realistic constraints?

---

## 4. Analytical Methodology

### 4.1 Data Pipeline Design

The SHOTWISE analytical pipeline integrates data acquisition, preprocessing, descriptive analytics, predictive modeling, prescriptive optimization, and interactive visualization.

![SHOTWISE Data Pipeline](pipeline/data_pipeline.png)

### 4.2 Descriptive Analytics

Historical shot distribution and scoring productivity are evaluated across seven basketball shot zones to identify differences in shot frequency and scoring efficiency.

The analysis considers:

- Field goal attempts and field goals made.
- Field goal percentage.
- Shot allocation by zone.
- Points per shot.
- Golden State Warriors performance relative to the NBA benchmark.

### 4.3 Predictive Analytics

Historical NBA shot characteristics are used to estimate the probability of successful basketball shots.

The predictive analysis includes:

- Logistic Regression as the baseline classification model.
- XGBoost as the advanced classification model.
- Season-based model development and independent evaluation.
- Model performance evaluation.
- SHAP-based model explainability.
- Shot success probability estimation.

The 2022/2023 and 2023/2024 seasons are used for model development, while the 2024/2025 season is reserved for independent evaluation.

### 4.4 Prescriptive Analytics

Constrained linear programming and scenario-based optimization are applied to identify alternative offensive shot distributions that maximize expected scoring productivity while limiting changes to historical shot allocation.

The optimization analysis compares four strategies:

- Historical Baseline
- Conservative Scenario
- Moderate Scenario
- Aggressive Scenario

The recommended allocation is evaluated using an independent NBA season to assess its model-based scoring improvement outside the development period.

---

## 5. Interactive Dashboard

The SHOTWISE dashboard is developed using Streamlit and provides three integrated analytical modules.

### Descriptive Analytics Module

- Historical shot distribution.
- Shooting efficiency metrics.
- Scoring productivity by shot zone.
- Performance visualization.

### Predictive Analytics Module

- Shot success probabilities.
- Actual versus predicted scoring.
- Interactive player and shot-zone filters.
- Shot location visualization.

### Prescriptive Analytics Module

- Optimization scenario comparison.
- Optimized shot allocation.
- Shot allocation decision tables.
- Out-of-sample evaluation.
- Strategic recommendations.

**Live Dashboard:**  
[Open SHOTWISE Interactive Dashboard](https://uas-2802437096-shotwise-a96klpgzcoh9ipjj3bthqr.streamlit.app/)

**Platform:** Streamlit Community Cloud

**Status:** Developed and deployed.

---

## 6. Key Analytical Findings

### 6.1 Descriptive Analytics

The historical Golden State Warriors shot allocation analysis identifies differences in scoring productivity across basketball shot zones.

| Shot Zone | Historical FG Percentage | Historical Points per Shot |
|---|---:|---:|
| Restricted Area | 70.15% | 1.403 |
| In The Paint (Non-RA) | 45.68% | 0.914 |
| Mid-Range | 41.13% | 0.823 |
| Above the Break 3 | 38.29% | 1.149 |
| Left Corner 3 | 36.45% | 1.094 |
| Right Corner 3 | 42.44% | 1.273 |
| Backcourt | 5.26% | 0.158 |

The restricted area provides the highest historical scoring productivity, followed by the right corner three-point zone.

**Business Implication:**

Coaching staff should consider prioritizing efficient scoring opportunities while accounting for defensive pressure, player capabilities, and practical offensive constraints.

### 6.2 Predictive Evaluation

| Metric | Result |
|---|---:|
| Golden State Warriors Evaluation Shots | 7,412 |
| Actual Field Goal Percentage | 45.09% |
| Mean Predicted Shot Success Probability | 46.59% |

The predictive model provides shot-level probability estimates that can support the evaluation of shooting opportunities and expected scoring productivity.

**Business Implication:**

Coaching staff and basketball analysts can use predicted shot success probabilities as an additional decision-support indicator when evaluating offensive performance.

### 6.3 Prescriptive Optimization Results

| Strategy | Expected Points per 100 FGA | Relative Improvement |
|---|---:|---:|
| Historical Baseline | 111.36 | 0.00% |
| Conservative Scenario | 112.56 | +1.08% |
| Moderate Scenario | 113.63 | +2.03% |
| Aggressive Scenario | 114.00 | +2.37% |

### 6.4 Recommended Strategy

The Moderate Scenario is recommended as a model-based alternative to the historical shot distribution while limiting the magnitude of shot reallocation.

| Performance Indicator | Result |
|---|---:|
| Historical Baseline | 111.36 |
| Recommended Expected Points per 100 FGA | 113.63 |
| Development Improvement | +2.03% |
| Out-of-Sample Improvement | +1.96% |
| Reallocated Attempts per 100 FGA | 5.00 |

The recommended strategy increases shot allocation in the restricted area and right corner three-point zone while reducing attempts from the non-restricted paint and mid-range zones.

**Business Implication:**

A moderate redistribution of shot attempts provides a balance between expected scoring improvement and practical offensive adjustments.

These results represent model-based estimates rather than guaranteed or causally established improvements in actual basketball performance.

---

## 7. Dashboard Screenshots

### 7.1 Descriptive Analytics

![Descriptive Analytics](dashboard/screenshots/01_descriptive_analytics.png)

### 7.2 Predictive Analytics

![Predictive Analytics](dashboard/screenshots/02_predictive_analytics.png)

### 7.3 Actual vs Predicted Scoring

![Actual vs Predicted Scoring](dashboard/screenshots/03_actual_vs_predicted_scoring.png)

### 7.4 Interactive Player and Shot Zone Filtering

![Player and Shot Zone Filter](dashboard/screenshots/04_player_zone_filter.png)

### 7.5 Prescriptive Analytics

![Prescriptive Analytics](dashboard/screenshots/05_prescriptive_analytics.png)

### 7.6 Shot Allocation Decision

![Shot Allocation Decision](dashboard/screenshots/06_shot_allocation_decision.png)

### 7.7 Out-of-Sample Evaluation and Strategic Recommendation

![Strategic Recommendation](dashboard/screenshots/07_strategic_recommendation.png)

---

## 8. Repository Structure

```text
uas-2802437096-shotwise/
├── artifacts/
│   ├── baseline_shot_allocation.csv
│   ├── expected_scoring_coefficients.csv
│   ├── gsw_shot_predictions.csv
│   ├── oos_zone_summary.csv
│   ├── optimized_shot_allocation.csv
│   ├── scenario_summary.csv
│   └── shotwise_model.joblib
├── dashboard/
│   ├── app.py
│   └── screenshots/
│       ├── 01_descriptive_analytics.png
│       ├── 02_predictive_analytics.png
│       ├── 03_actual_vs_predicted_scoring.png
│       ├── 04_player_zone_filter.png
│       ├── 05_prescriptive_analytics.png
│       ├── 06_shot_allocation_decision.png
│       └── 07_strategic_recommendation.png
├── data/
│   ├── raw/
│   │   └── README.md
│   └── processed/
│       └── README.md
├── notebook/
│   └── 2802437096_analysis.ipynb
├── pipeline/
│   └── data_pipeline.png
├── README.md
└── requirements.txt
```

### Directory Descriptions

- **artifacts/** — Generated analytical outputs, prediction results, optimization results, and the trained predictive model.
- **dashboard/** — Interactive Streamlit dashboard implementation.
- **dashboard/screenshots/** — Visual documentation of dashboard functionality.
- **data/raw/** — Raw dataset documentation, original data source, and download instructions.
- **data/processed/** — Processed dataset documentation and reproduction instructions.
- **notebook/** — Main analytical notebook containing the complete analytical workflow.
- **pipeline/** — Data pipeline design diagram.
- **README.md** — Main project documentation.
- **requirements.txt** — Required Python dependencies.

### Analytical Artifacts

| File | Description |
|---|---|
| baseline_shot_allocation.csv | Historical shot distribution and scoring productivity |
| expected_scoring_coefficients.csv | Expected scoring coefficients by shot zone |
| gsw_shot_predictions.csv | Shot-level prediction results for the Golden State Warriors |
| oos_zone_summary.csv | Independent evaluation summary by shot zone |
| optimized_shot_allocation.csv | Optimized shot distributions across scenarios |
| scenario_summary.csv | Optimization scenario performance comparison |
| shotwise_model.joblib | Serialized predictive model artifact |

---

## 9. Instructions to Run the Notebook

### Step 1 — Download the Repository

Download the repository using GitHub's Download ZIP option or clone it using:

```bash
git clone https://github.com/darren12nickolas/uas-2802437096-shotwise.git
```

### Step 2 — Install Dependencies

From the project root directory, install the required Python libraries:

```bash
pip install -r requirements.txt
```

### Step 3 — Download the Raw Datasets

Download the following datasets from the original source:

https://github.com/shufinskiy/nba_data/tree/main/datasets

- shotdetail_2022.csv
- shotdetail_2023.csv
- shotdetail_2024.csv

Place all three files in the `data/raw/` directory.

### Step 4 — Open the Analysis Notebook

Open the following notebook using Google Colab:

[2802437096_analysis.ipynb](notebook/2802437096_analysis.ipynb)

The notebook is configured for a Google Colab workflow with Google Drive integration.

When using Google Colab, place the project folder in Google Drive, mount Google Drive, and configure the project directory in the initial setup cell to match the actual folder location.

### Step 5 — Execute the Analytical Workflow

Restart the runtime and execute all notebook cells sequentially from top to bottom.

The analytical workflow includes:

1. Data acquisition and loading.
2. Data cleaning and preprocessing.
3. Feature engineering.
4. Processed dataset export.
5. Descriptive analytics.
6. Predictive modeling and evaluation.
7. Model explainability.
8. Prescriptive optimization.
9. Out-of-sample evaluation.
10. Model and artifact export.

### Step 6 — Generate the Processed Dataset

The processed dataset export cell generates:

`data/processed/shotwise_processed.csv`

The expected output contains:

- 655,446 records.
- 28 columns.
- Zero missing values.
- Zero duplicate records.
- Approximately 123.90 MiB of data.

### Step 7 — Access the Dashboard

The deployed dashboard can be accessed directly through:

[SHOTWISE Interactive Dashboard](https://uas-2802437096-shotwise-a96klpgzcoh9ipjj3bthqr.streamlit.app/)

Alternatively, the dashboard can be executed locally from the project root directory using:

```bash
streamlit run dashboard/app.py
```

Ensure that the required dependencies and analytical artifacts are available before running the local dashboard.

---

## 10. AI Usage Disclosure

OpenAI ChatGPT has been used to assist with project planning, analytical methodology, Python code development, debugging guidance, and documentation drafting.

The student is responsible for reviewing the generated code, validating the analytical results, interpreting the findings, and understanding all submitted work.

No AI-generated or synthetic data is used in this project.

---

## 11. Project Status

The analytical notebook, data preprocessing pipeline, predictive modeling, prescriptive optimization, analytical artifacts, and interactive dashboard have been developed.

Final report preparation and submission verification are the remaining project completion activities.

---

**SHOTWISE | Enterprise Analytics Final Project**

**Academic Year 2026/2027**

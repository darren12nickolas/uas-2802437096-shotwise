# SHOTWISE

## Predicting Basketball Shot Success and Optimizing Offensive Shot Selection through Enterprise Analytics

**Student Name:** Darren Nickolas Suciawan  
**NIM:** 2802437096  
**Class:** LA18  
**Course:** Enterprise Analytics (ISYS6933003)  
**Lecturer:** Richard Wiputra  

## 1. Project Overview

SHOTWISE is an Enterprise Analytics final project that uses historical NBA shooting data to evaluate shooting efficiency, predict shot success probabilities, and optimize offensive shot selection for the Golden State Warriors.

The project integrates descriptive, predictive, and prescriptive analytics into an interactive decision-support dashboard designed to support data-driven decision-making for coaching staff and basketball analysts.

League-wide NBA data is used for predictive modeling and performance benchmarking, while the Golden State Warriors serve as the primary case study for offensive shot allocation optimization.

## 2. Dataset

- **Dataset:** NBA Shot Details
- **Original Source:** NBA Stats
- **Repository:** shufinskiy/nba_data
- **Format:** CSV
- **Granularity:** Individual shot attempt
- **Total Raw Records:** 655,446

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

## 3. Key Analytical Questions

### Descriptive Analytics

Which shot categories provide the highest historical scoring efficiency for the Golden State Warriors compared with the NBA benchmark?

### Predictive Analytics

How accurately can shot characteristics predict the probability of a successful basketball shot in an unseen NBA season?

### Prescriptive Analytics

How should the Golden State Warriors redistribute their shot attempts to maximize expected points under realistic constraints?

## 4. Analytical Methodology

### Descriptive Analytics

Historical shot distribution and scoring productivity are evaluated across seven basketball shot zones to identify differences in shot frequency and scoring efficiency.

### Predictive Analytics

Historical NBA shot characteristics are used to estimate shot success probabilities using Logistic Regression and XGBoost. The 2022/2023 season is used for initial training and the 2023/2024 season for validation and model selection. The selected model is retrained on the development seasons and evaluated on the independent 2024/2025 season. SHAP supports model explainability.

### Prescriptive Analytics

Scenario-based optimization is applied to identify alternative offensive shot distributions that maximize expected scoring productivity while limiting changes to historical shot allocation.

The optimization analysis compares four strategies:

- Historical Baseline
- Conservative Scenario
- Moderate Scenario
- Aggressive Scenario

## 5. Interactive Dashboard

The SHOTWISE dashboard is developed using Streamlit and provides three integrated analytical modules:

- **Descriptive Analytics:** Historical shot distribution and scoring productivity.
- **Predictive Analytics:** Shot success probabilities, interactive player and shot-zone filters, shot location visualization, and actual versus model-based scoring.
- **Prescriptive Analytics:** Scenario comparison, optimized shot allocation, decision tables, independent evaluation, and strategic recommendations.

**Live Dashboard:**  
https://uas-2802437096-shotwise-a96klpgzcoh9ipjj3bthqr.streamlit.app/

**Status:** Developed and deployed.

## 6. Key Analytical Findings

### Predictive Evaluation

| Metric | Result |
|---|---:|
| Golden State Warriors Evaluation Shots | 7,412 |
| Actual Field Goal Percentage | 45.09% |
| Mean Predicted Shot Success Probability | 46.59% |

### Optimization Results

| Strategy | Expected Points per 100 FGA |
|---|---:|
| Historical Baseline | 111.36 |
| Conservative Scenario | 112.56 |
| Moderate Scenario | 113.63 |
| Aggressive Scenario | 114.00 |

### Recommended Strategy

The Moderate Scenario is recommended as a model-based alternative to the historical shot distribution while limiting the magnitude of shot reallocation.

| Performance Indicator | Result |
|---|---:|
| Historical Baseline | 111.36 |
| Recommended Expected Points | 113.63 |
| Development Improvement | +2.03% |
| Out-of-Sample Improvement | +1.96% |
| Reallocated Attempts per 100 FGA | 5.00 |

The recommended strategy increases shot allocation in the restricted area and right corner three-point zone while reducing attempts from the non-restricted paint and mid-range zones.

These results represent model-based estimates rather than guaranteed or causally established improvements in actual basketball performance.

## 7. Dashboard Screenshots

### Descriptive Analytics

![Descriptive Analytics](dashboard/screenshots/01_descriptive_analytics.png)

### Predictive Analytics

![Predictive Analytics](dashboard/screenshots/02_predictive_analytics.png)

### Actual vs Predicted Scoring

![Actual vs Predicted Scoring](dashboard/screenshots/03_actual_vs_predicted_scoring.png)

### Interactive Player and Shot Zone Filtering

![Player and Shot Zone Filter](dashboard/screenshots/04_player_zone_filter.png)

### Prescriptive Analytics

![Prescriptive Analytics](dashboard/screenshots/05_prescriptive_analytics.png)

### Shot Allocation Decision

![Shot Allocation Decision](dashboard/screenshots/06_shot_allocation_decision.png)

### Out-of-Sample Evaluation and Strategic Recommendation

![Strategic Recommendation](dashboard/screenshots/07_strategic_recommendation.png)

## 8. Repository Structure

```text
SHOTWISE/
├── pipeline/
│   └── data_pipeline.png
├── artifacts/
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
├── notebook/
│   └── 2802437096_analysis.ipynb
├── README.md
└── requirements.txt
```

- **pipeline/** — Analytical pipeline files.
- **artifacts/** — Generated analytical artifacts.
- **dashboard/** — Interactive Streamlit dashboard implementation.
- **dashboard/screenshots/** — Visual documentation of dashboard functionality.
- **notebook/2802437096_analysis.ipynb** — Main analytical notebook.
- **requirements.txt** — Required Python dependencies.

## 9. Instructions to Run the Notebook

1. Download or clone this repository.
2. Install the required Python libraries:

```bash
pip install -r requirements.txt
```

3. Download the three selected CSV files from the dataset source and place them in `data/raw/`.
4. For Google Colab, place the project folder in Google Drive at `MyDrive/SHOTWISE`, or configure the `SHOTWISE_PROJECT_DIR` environment variable to the actual project root. For local Jupyter, start from the project root or its `notebook/` directory.
5. Open `notebook/2802437096_analysis.ipynb`.
6. Restart the runtime and run all cells sequentially. Save the notebook with outputs visible.
7. The notebook writes processed data, the pipeline diagram, and analytical artifacts to their respective project directories. The complete artifact ZIP is saved in the project root.

To launch the dashboard locally from the project root:

```bash
streamlit run dashboard/app.py
```

The raw datasets must be obtained separately if not included. Local execution requires compatible dependencies.

## 10. AI Usage Disclosure

OpenAI ChatGPT has been used to assist with project planning, analytical methodology, Python code development, debugging guidance, and documentation drafting.

The student is responsible for reviewing the generated code, validating the analytical results, interpreting the findings, and understanding all submitted work.

No AI-generated or synthetic data is used in this project.

## 11. Project Status

**Analytics and dashboard developed — final submission verification pending.**

The project includes descriptive analytics, predictive modeling, prescriptive optimization, independent seasonal evaluation, an interactive dashboard, and supporting documentation.

---

**SHOTWISE | Enterprise Analytics Final Project**

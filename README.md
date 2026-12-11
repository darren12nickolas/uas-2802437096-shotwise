# SHOTWISE

## Predicting Basketball Shot Success and Optimizing Offensive Shot Selection through Enterprise Analytics

**Student Name:** [Darren Nickolas Suciawan]  
**NIM:** [2802437096]  
**Class:** LA18  
**Course:** Enterprise Analytics (ISYS6933003)  
**Lecturer:** Richard Wiputra  

## 1. Project Overview

SHOTWISE is an Enterprise Analytics final project that uses historical NBA shooting data to evaluate shooting efficiency, predict shot success probabilities, and optimize offensive shot selection for the Golden State Warriors. The project integrates descriptive, predictive, and prescriptive analytics to support data-driven decision-making for coaching staff and basketball analysts. League-wide NBA data is used for predictive modeling and performance benchmarking.

## 2. Dataset

- **Dataset:** NBA Shot Details
- **Original Source:** NBA Stats
- **Repository:** shufinskiy/nba_data
- **Format:** CSV
- **Granularity:** Individual shot attempt
- **Total Raw Records:** 655,446

### Selected Seasons

| Season | Dataset File |
|---|---|
| 2022/2023 | shotdetail_2022.csv |
| 2023/2024 | shotdetail_2023.csv |
| 2024/2025 | shotdetail_2024.csv |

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

## 4. Dashboard

**Planned dashboard location:** `dashboard/dashboard.html`

The interactive dashboard will present shooting performance, predictive insights, and recommended shot allocation strategies.

**Status:** Under development.

## 5. Instructions to Run the Notebook

1. Download or clone this repository.
2. Install the required Python libraries using `pip install -r requirements.txt`.
3. Download the selected datasets from the source repository if they are not included.
4. Place the CSV files inside the `data/raw/` directory.
5. Open `notebook/2802437096_analysis.ipynb` using Google Colab or Jupyter Notebook.
6. Configure the project working directory if necessary.
7. Restart the runtime and run all cells sequentially.

These instructions will be finalized after notebook development and testing.

## 6. AI Usage Disclosure

OpenAI ChatGPT has been used to assist with project planning, analytical methodology, Python code development, debugging guidance, and documentation drafting.

The student is responsible for reviewing the generated code, validating the analytical results, interpreting the findings, and understanding all submitted work.

No AI-generated or synthetic data is used in this project.

## 7. Project Status

Under development — Enterprise Analytics UAS Take-Home Project.

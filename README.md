# Milk Collection Reconciliation & Data Analytics

**A business-focused data analytics project investigating milk collection discrepancies across 14 collection centres.**

## Project Overview

This project analyses and reconciles milk collection data against plant receipt records for November 2026.

The objective was to investigate an initially reported shortage of approximately 1.4%, identify data-quality and measurement issues, and determine whether the remaining variance was within the organisation's normal handling-loss tolerance.

The project was completed using **Google Sheets, Microsoft Excel, and Python**, combining spreadsheet-based analysis, data cleaning, reconciliation logic, exception investigation, sensitivity analysis, and dashboard development.

## Business Problem

The organisation reported a discrepancy between the quantity of milk recorded at collection centres and the quantity received at the processing plant.

The investigation focused on:

- Duplicate centre uploads.
- Incorrect measurement units.
- Plant receipt timing differences.
- Multiple receipts for individual shifts.
- Diversion of milk outside the normal plant route.
- Plant weighing-scale measurement differences.
- Milk quality discrepancies.

## Tools & Technologies

- Google Sheets
- Microsoft Excel
- Python
- Pandas
- Spreadsheet formulas and functions
- Pivot tables
- Data cleaning and validation
- Data reconciliation
- Data visualisation
- Git and GitHub

## Project Workflow

1. **Data Understanding:** Examined centre collection summaries, plant dock receipts, reconciliation rules, and operational notes.
2. **Data Cleaning:** Identified duplicate uploads and retained the latest valid records.
3. **Unit Standardisation:** Applied the 1.030 litres-to-kilograms conversion while handling manual kilogram entries separately.
4. **Plant Receipt Processing:** Classified receipts by shift and collection date, including overnight receipts.
5. **Reconciliation:** Matched centre collections against plant receipts by centre, date, and shift.
6. **Exception Analysis:** Investigated duplicate uploads, unit inconsistencies, timing differences, diversions, and measurement issues.
7. **Sensitivity Analysis:** Evaluated how alternative conversion factors and exclusion of selected centres affected the final variance.
8. **Dashboard Development:** Created an executive dashboard to communicate the findings.
9. **Python Implementation:** Developed a Python script to perform the reconciliation and generate analytical outputs.

## Key Findings

| Metric | Result |
|---|---:|
| Collection centres | 14 |
| Reconciled shifts | 839 |
| Centre collection weight | 2,036,312.376 kg |
| Recorded plant receipt weight | 2,024,255.500 kg |
| Adjusted plant receipt weight | 2,029,544.871 kg |
| Adjusted variance | -0.3323% |
| Rejected milk | 554 kg |
| Diverted milk | 1,449 litres |
| Duplicate C07 upload rows superseded | 9 |

### Main Finding

The initial apparent shortage of approximately **1.4%** reduced to an adjusted variance of approximately **-0.3323%** after correcting identified data issues and applying an estimated S2 dock-scale adjustment.

The adjusted variance falls within the stated normal handling-loss tolerance of 0.5%.

The S2 correction is an estimate because the actual calibration amount was not documented.

## Important Investigation

C11 was the only centre with an overall monthly **INVESTIGATE** status.

Its evening shifts showed significant fat and SNF deficits:

- Fat deficit: approximately 159.9 kg.
- SNF deficit: approximately 278.0 kg.

These results require further investigation of sampling, handling, and route records.

## Sensitivity Analysis

The adjusted variance was tested under alternative conversion-factor assumptions and with C04 and C07 excluded.

The resulting variance ranged from **-0.1393% to -0.5247%**.

The result is reasonably stable, but approaches or slightly exceeds the 0.5% threshold under the higher conversion-factor assumption. The conclusion also remains dependent on the estimated S2 scale correction.

## Dashboard Visualisations

### Executive Dashboard

![Executive Dashboard](executive-dashboard.png)

### Centre Variance Analysis

![Centre Variance Analysis](centre-variance-analysis.png)

## Project Files & Deliverables

### Excel Workbook

[Download the Complete Milk Collection Reconciliation Workbook](https://github.com/gunturuyaswanth840-netizen/milk-collection-reconciliation/raw/refs/heads/main/workbook/Task%202_%20Milk%20Collection%20Reconciliation.xlsx)
Contains the completed spreadsheet analysis and dashboard.

### Python Implementation

- `reconciliation.py` – Python reconciliation and analysis script.
- `reconciliation.csv` – Centre-wise reconciliation output.

### Analysis Outputs

- `outputs/Task 2_ Milk Collection Reconciliation - Duplicate_Log.csv` – Duplicate upload investigation.
- `outputs/Task 2_ Milk Collection Reconciliation - Exception_Log.csv` – Exception investigation log.
- `outputs/sensitivity-analysis.csv` – Sensitivity analysis results.

### Documentation & Reports

- `reports/memo.md` – Management findings and recommendations.
- `documentation/formula-methodology.md` – Calculation methodology.
- `documentation/business-rules.md` – Applied business rules.
- `documentation/findings-and-recommendations.md` – Key findings and recommended actions.

## Running the Python Analysis

Install the required dependency:

```bash
pip install pandas
```

Run the script from the repository root:

```bash
python reconciliation.py
```

Ensure the required source CSV files are available in the expected `data/` directory before running the script.

## Limitations

The S2 dock-scale correction is estimated from observed reconciliation patterns rather than a documented calibration amount. Therefore, the remaining variance should not be interpreted as proven physical milk loss.

## Skills Demonstrated

- Data cleaning and validation
- Python data analysis
- Pandas
- Data reconciliation
- Spreadsheet analysis
- Business problem-solving
- Exception investigation
- Quantitative analysis
- Sensitivity analysis
- Dashboard development
- Business reporting

## Author

**Gunturu Yaswanth Sri Sai Charan**


[GitHub](https://github.com/gunturuyaswanth840-netizen)

[LinkedIn](https://www.linkedin.com/in/yaswanth-sri-sai-charan-gunturu-9b565138b/)

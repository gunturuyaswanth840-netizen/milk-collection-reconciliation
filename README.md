# Milk Collection Reconciliation & Data Analytics

**A business-focused data analytics project investigating milk collection discrepancies across 14 collection centres.**

## Project Overview

This project analyses and reconciles milk collection data against plant receipt records for November 2026.

The objective was to investigate an initially reported shortage of approximately 1.4%, identify data-quality and measurement issues, and determine whether the remaining variance was within the organisation's normal handling-loss tolerance.

The analysis was performed using Google Sheets, data-cleaning techniques, reconciliation logic, exception analysis, and an executive dashboard.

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
- Spreadsheet formulas and functions
- Pivot tables
- Data cleaning and validation
- Data reconciliation
- Data visualisation
- Git and GitHub

## Project Workflow

1. **Data Understanding:** Examined centre collection summaries, plant dock receipts, and operational notes.
2. **Data Cleaning:** Identified duplicate uploads and retained the latest valid records.
3. **Unit Standardisation:** Applied the 1.030 litres-to-kilograms conversion while handling manual kilogram entries separately.
4. **Plant Receipt Processing:** Classified receipts by shift and collection date, including overnight receipts.
5. **Reconciliation:** Matched centre collections against plant receipts.
6. **Exception Analysis:** Investigated nine data, operational, and measurement exceptions.
7. **Sensitivity Analysis:** Evaluated how changes in assumptions affected the final variance.
8. **Dashboard Development:** Created an executive dashboard to communicate the findings.

## Key Findings

| Metric | Result |
|---|---:|
| Collection centres | 14 |
| Reconciled shifts | 839 |
| Centre collection weight | 2,036,312.376 kg |
| Adjusted plant receipt weight | 2,029,544.871 kg |
| Adjusted variance | -0.3323% |
| Rejected milk | 554 kg |
| Diverted milk | 1,449 litres |
| Exceptions identified | 9 |

### Main Finding

The initial apparent shortage of approximately 1.4% reduced to an adjusted variance of approximately **-0.3323%** after correcting identified data issues and applying an estimated S2 dock-scale adjustment.

The adjusted variance falls within the stated normal handling-loss tolerance of 0.5%.

The S2 correction is an estimate because the actual calibration amount was not documented.

## Important Investigation

C11 was the only centre with an overall monthly INVESTIGATE status.

Its evening shifts showed significant fat and SNF deficits, requiring further investigation of sampling, handling, and route records.

## Sensitivity Analysis

The adjusted variance was tested under alternative conversion-factor assumptions and with C04 and C07 excluded.

The results remained within the stated 0.5% handling-loss threshold, although the final conclusion depends partly on the estimated S2 adjustment.

## Project Deliverables

- Centre-wise reconciliation report.
- Shift-level reconciliation.
- Duplicate and exception logs.
- Sensitivity analysis.
- Management findings and recommendations.
- Executive dashboard.

## Dashboard Preview
![Executive Dashboard](executive-dashboard.png)
<!-- Add your executive dashboard screenshot here -->

## Limitations

The S2 dock-scale correction is estimated from observed reconciliation patterns rather than a documented calibration amount. Therefore, the remaining variance should not be interpreted as proven physical milk loss.

## Skills Demonstrated

- Data cleaning and validation
- Data reconciliation
- Spreadsheet analysis
- Business problem-solving
- Exception investigation
- Quantitative analysis
- Dashboard development
- Business reporting

## Author

**Gunturu Yaswanth Sri Sai Charan**

[GitHub](https://github.com/gunturuyaswanth840-netizen)

[LinkedIn](https://www.linkedin.com/in/yaswanth-sri-sai-charan-gunturu-9b565138b/)

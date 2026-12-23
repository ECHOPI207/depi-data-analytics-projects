# DEPI Data Analytics Projects

Two applied data-analytics projects from the DEPI Data Analytics programme
(Google Data Analyst track), by Mohamed Mostafa.

## 1. HR Attrition — Employee Turnover & Retention (`hr-attrition/`) · DEPI, 2025

Attrition analysis over 1,470 employees. Headline: 16.12% overall attrition
(237 leavers); overtime is the strongest driver (30.5% vs 10.4%); Sales is the
highest-risk department (20.6%); risk concentrates in the first year since
promotion (37.9%) and with a new manager (27.3%); distance from home has no
effect (r ≈ −0.01).

- `analysis.py` — recomputes every published figure from the 22 CSV report
  outputs in `findings/` (standard library only).
- `make_drivers_chart.py`, `make_charts.py` — generate the SVG charts used in
  the case study.
- Case study: https://echopi207.github.io/biomedical-informatics-portfolio/assets/pdf/HR_Attrition_Case_Study.pdf

## 2. Nova Commerce — Café Performance & Marketing ROI (`nova-commerce/`) · DEPI, 2025

Marketing ROI analysis over 2,000 campaign records (6 campaigns, 4 channels):
14.78M spend → 38.46M revenue, ROAS 2.60. Shop Smart leads (ROAS 2.71,
conversion 53.9%); Paid Ads buys the cheapest conversions (CPA 0.38 vs Email
0.45). Metrics follow the project brief: CTR, conversion rate, CPC, CPA, ROAS
by channel, campaign, demographic segment and month.

- `analysis.py` — computes all metrics from `data/Nova_Sheet.xlsx` and writes
  the segment tables to `results/` (requires pandas + openpyxl).
- `make_charts.py` — generates the SVG charts used in the case study.
- Case study: https://echopi207.github.io/biomedical-informatics-portfolio/assets/pdf/Nova_Commerce_Case_Study.pdf

## 3. Customer Churn Analysis (`customer-churn/`) · 2024

Churn-driver analysis on the public IBM Telco Customer Churn dataset
(7,032 customers analysed; overall churn 26.6%). Month-to-month contracts
churn at 42.7% vs 2.8% for two-year contracts; 53.3% of customers leave
within six months; churned customers hold 30.5% of monthly revenue. A
logistic-regression benchmark reaches AUC 0.841.

- `analysis.py` — segment churn rates, revenue at risk and the model
  (requires pandas + scikit-learn). Data in `data/`, tables in `results/`.
- Case study: https://echopi207.github.io/biomedical-informatics-portfolio/assets/pdf/Churn_Case_Study.pdf

## 4. Data Professional Survey (`data-professional-survey/`) · 2024

Analysis of a public survey of 630 data professionals (Alex The Analyst,
2022): Data Scientists average $91.1k (band midpoints) vs Data Analysts
$55.5k; US respondents $79.1k vs India $29.9k; Python is the favourite
language of 66.7% (420 of 630); salary is the lowest-rated happiness dimension
(4.27/10) and the top reason to change jobs (47.1%).

**Corrected language counts.** Q5 is a radio list with a free-text "Other:..."
escape, and the cleaning function matched substrings. The letter "r" sits inside
the word "Other", so every free-text answer was counted as R: it read R as 201
respondents, 31.9%, and dropped SQL and JavaScript to zero. Matching the answers
exactly gives Python 420 (66.7%), R 101 (16.0%), Other 52 (8.3%), SQL 43 (6.8%),
C/C++ 7, JavaScript 6, Java 1. R is the second choice at 16%, not a third of the
field, and the published case study still carries the old figures and the reading
built on them, so it needs the same correction.

SQL's 43 counts only answers that say nothing but SQL. Several of the 52 in Other
mention it in a sentence ("Excel/SQL", "mostly work in SQL and its variants?"),
so 43 is a floor; they are left in Other rather than read for intent.

- `analysis.py` — cleaning (role/language/country consolidation, salary-band
  midpoints) and all segment tables (requires pandas + openpyxl).
- Case study: https://echopi207.github.io/biomedical-informatics-portfolio/assets/pdf/Survey_Case_Study.pdf

## Provenance note

The analysis code in this repository was reconstructed on 2026-12-05/06, after the
Drive copies of the original files would not open. Intact copies turned out to
exist all along, and they are now in `hr-attrition/original-deliverables/`: the
cleaning and EDA scripts and the Power BI file, which opens (the archive passes
`zipfile.testzip()` and carries `DataModel` and `Report/Layout`). So the earlier
wording here, that the originals were lost and the code had to be rebuilt from
the 22 CSV outputs alone, was wrong, and the reconstruction can now be read
against the originals instead.

`hr-attrition/data/Employee.csv` is the raw employee table, 1,470 rows. The
`findings/` CSVs hold it only in aggregate, so until now nothing upstream of
those aggregates could be checked here.

Both datasets are programme analysis datasets; findings demonstrate method and
relative ranking, as documented in each case study's limitations section.

Portfolio: https://echopi207.github.io/biomedical-informatics-portfolio/data-analyst.html

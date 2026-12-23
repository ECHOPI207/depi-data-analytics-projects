# Original DEPI deliverables

The files the HR attrition project was delivered with, as delivered:

- `data_cleaning.py`, `eda_analysis.py` — the cleaning and EDA scripts.
- `HR_Analytics_Dashboard.pbix` — the Power BI file. It opens: the archive passes
  `zipfile.testzip()` and carries `DataModel`, `Report/Layout` and `DiagramLayout`.

They are kept here unchanged, next to the reconstruction in the parent folder, so the two
can be compared. `../data/Employee.csv` is the raw employee table they were written
against: 1,470 rows, which the `findings/` CSVs only contain in aggregate, so the steps
upstream of those aggregates can now be checked rather than taken on trust.

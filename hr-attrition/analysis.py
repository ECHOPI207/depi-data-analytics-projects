#!/usr/bin/env python3
"""HR attrition analysis — recomputes every published finding from the
project's 22 CSV report outputs in findings/.

Original project: DEPI Data Analytics programme (2024-25), four-week
pipeline: Python data cleaning -> analysis questions -> EDA -> Power BI
dashboard. The original scripts and dashboard file were lost to a Drive
upload corruption; this script (reconstructed 2026-12-05) recomputes the
findings from the surviving CSV outputs so each figure can be verified.

Attrition columns in the CSVs are fractions (0.206 = 20.6%).

Run: python3 analysis.py   (standard library only)
"""
import csv
from pathlib import Path

F = Path(__file__).parent / "findings"
EDUCATION = {1: "No formal qualifications", 2: "High school", 3: "Bachelors",
             4: "Masters", 5: "Doctorate"}


def rows(name):
    with open(F / name, newline="", encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


def pct(frac):
    return f"{100 * frac:.1f}%"


# --- Overall attrition cross-check -------------------------------------
# Department headcounts (06) x department attrition rates (05) must
# reproduce the headline 237 leavers / 1,470 employees = 16.12%.
dept_n = {r["Department"]: int(float(r["count"])) for r in rows("06. Salary_By_Department.csv")}
dept_attr = {r["Department"]: float(r["Attrition"]) for r in rows("05. Attrition_By_Department.csv")}
total = sum(dept_n.values())
leavers = round(sum(dept_n[d] * dept_attr[d] for d in dept_n))
print(f"Employees: {total:,}  Leavers: {leavers}  Overall attrition: {100 * leavers / total:.2f}%")
for d in sorted(dept_attr, key=dept_attr.get, reverse=True):
    print(f"  {d}: n={dept_n[d]:,}  attrition={pct(dept_attr[d])}")

# --- Strongest driver: overtime ----------------------------------------
ot = {r["OverTime"]: float(r["Attrition"]) for r in rows("19. Attrition_By_Overtime.csv")}
print(f"\nOvertime attrition: {pct(ot['Yes'])} vs {pct(ot['No'])} without  (x{ot['Yes'] / ot['No']:.1f})")
for r in rows("20. Overtime_By_Department.csv"):
    print(f"  {r['Department']}: {r['Yes']} on overtime of {int(r['Yes']) + int(r['No'])}")

# --- Business travel -----------------------------------------------------
tr = {r["BusinessTravel"]: float(r["Attrition"]) for r in rows("04. Attrition_By_TravelFrequency.csv")}
print("\nBusiness travel:", ", ".join(f"{k} {pct(v)}" for k, v in sorted(tr.items(), key=lambda x: -x[1])))

# --- Distance: the null result ------------------------------------------
dist = rows("03. Distance_Attrition_Correlation.csv")
r_val = float(dist[0]["Attrition"])
print(f"\nDistance-from-home correlation with attrition: r = {r_val:.3f} (no effect)")

# --- Timing: promotion and manager tenure --------------------------------
promo = [(int(float(r["YearsSinceLastPromotion"])), float(r["Attrition"]))
         for r in rows("11. Attrition_By_YearsSinceLastPromotion.csv")]
print("\nAttrition by years since promotion:", ", ".join(f"{y}y {pct(v)}" for y, v in sorted(promo)[:5]), "...")

mgr = [(int(float(r["YearsWithCurrManager"])), float(r["Attrition"]))
       for r in rows("12. Attrition_By_YearsWithCurrManager.csv")]
print("Attrition by years with manager:", ", ".join(f"{y}y {pct(v)}" for y, v in sorted(mgr)[:5]), "...")

# --- Stock options --------------------------------------------------------
stock = {r["StockOptionLevel"]: float(r["Attrition"]) for r in rows("09. Attrition_By_StockOptionLevel.csv")}
print("\nStock option level:", ", ".join(f"L{k} {pct(v)}" for k, v in sorted(stock.items())))

# --- Salary context --------------------------------------------------------
print("\nMean salary by education:")
for r in rows("22. Salary_By_Education.csv"):
    print(f"  {EDUCATION[int(float(r['Education']))]}: {float(r['Salary']):,.0f}")
print("\nMedian salary by department:")
for r in rows("06. Salary_By_Department.csv"):
    print(f"  {r['Department']}: {float(r['50%']):,.0f}  (n={int(float(r['count'])):,})")

ten = rows("10. Avg_Years_At_Company.csv")
print(f"\nAverage tenure: {float(ten[0]['Average Years at Company']):.2f} years")

#!/usr/bin/env python3
"""Extra HR charts from intact DEPI CSV outputs (hr_reports/)."""
from pathlib import Path

VIO, TEAL, CORAL, GOLD, INK, MUT = "#5e17eb", "#2dd4bf", "#ff5c39", "#e8c15a", "#17122b", "#6b6494"
FONT = "Arial, Helvetica, sans-serif"
OUT = Path(__file__).parent


def header(title, sub):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" font-family="{FONT}">
<rect width="800" height="450" fill="#ffffff"/>
<rect x="0" y="0" width="800" height="10" fill="{VIO}"/>
<text x="48" y="62" font-size="28" font-weight="bold" fill="{INK}" letter-spacing="1">{title}</text>
<text x="48" y="96" font-size="17" fill="{MUT}">{sub}</text>"""


def footer(text):
    return f'<text x="48" y="424" font-size="14" fill="{MUT}">{text}</text>\n</svg>'


# Chart A: attrition by years since last promotion (11. Attrition_By_YearsSinceLastPromotion.csv)
promo = [(0, 37.9), (1, 24.6), (2, 10.0), (3, 12.0), (4, 7.5), (5, 9.5), (6, 4.6), (7, 4.5), (8, 2.9), (9, 3.9), (10, 0.0)]
parts = [header("ATTRITION BY YEARS SINCE LAST PROMOTION", "Attrition rate (%) within each group · 1,470 employees")]
x0, ybase, maxv = 90, 360, 40.0
for i, (yr, v) in enumerate(promo):
    x = x0 + i * 62
    h = 220 * v / maxv
    color = CORAL if yr == 0 else VIO if yr == 1 else TEAL
    parts.append(f'<rect x="{x}" y="{ybase - h:.0f}" width="42" height="{h:.0f}" rx="5" fill="{color}"/>')
    parts.append(f'<text x="{x + 21}" y="{ybase - h - 8:.0f}" font-size="13" font-weight="bold" fill="{INK}" text-anchor="middle">{v:.1f}</text>')
    parts.append(f'<text x="{x + 21}" y="{ybase + 22}" font-size="14" fill="{MUT}" text-anchor="middle">{yr}</text>')
parts.append(f'<line x1="70" y1="{ybase}" x2="760" y2="{ybase}" stroke="#d9d2f7" stroke-width="3"/>')
parts.append(f'<text x="415" y="{ybase + 48}" font-size="15" fill="{MUT}" text-anchor="middle">Years since last promotion</text>')
parts.append(footer("Source: 11. Attrition_By_YearsSinceLastPromotion.csv (DEPI HR analytics project outputs)"))
(OUT / "HR-promo.svg").write_text("\n".join(parts))

# Chart B: stock options + manager tenure (09 + 12 CSVs)
parts = [header("STOCK OPTIONS &amp; MANAGER TENURE", "Attrition rate (%) within each group")]
stock = [("Level 0", 24.4, CORAL), ("Level 1", 9.4, TEAL), ("Level 2", 7.6, TEAL), ("Level 3", 17.6, GOLD)]
parts.append(f'<text x="48" y="142" font-size="16" font-weight="bold" fill="{INK}">STOCK OPTION LEVEL</text>')
y = 156
for label, v, color in stock:
    w = 400 * v / 32
    parts.append(f'<text x="200" y="{y + 14}" font-size="15" fill="{MUT}" text-anchor="end">{label}</text>')
    parts.append(f'<rect x="212" y="{y}" width="{w:.0f}" height="19" rx="5" fill="{color}"/>')
    parts.append(f'<text x="{212 + w + 10:.0f}" y="{y + 14}" font-size="15" font-weight="bold" fill="{INK}">{v:.1f}%</text>')
    y += 27
mgr = [(0, 27.3), (1, 17.5), (2, 13.1), (3, 8.6), (4, 3.9), (5, 8.2), (6, 9.5), (7, 4.1)]
parts.append(f'<text x="48" y="{y + 24}" font-size="16" font-weight="bold" fill="{INK}">YEARS WITH CURRENT MANAGER</text>')
base = y + 118
x0 = 90
for i, (yr, v) in enumerate(mgr):
    x = x0 + i * 82
    h = 82 * v / 32
    color = CORAL if yr == 0 else VIO if yr == 1 else TEAL
    parts.append(f'<rect x="{x}" y="{base - h:.0f}" width="52" height="{h:.0f}" rx="5" fill="{color}"/>')
    parts.append(f'<text x="{x + 26}" y="{base - h - 7:.0f}" font-size="13" font-weight="bold" fill="{INK}" text-anchor="middle">{v:.1f}</text>')
    parts.append(f'<text x="{x + 26}" y="{base + 20}" font-size="14" fill="{MUT}" text-anchor="middle">{yr}</text>')
parts.append(footer("Sources: 09. Attrition_By_StockOptionLevel.csv · 12. Attrition_By_YearsWithCurrManager.csv"))
(OUT / "HR-stock-manager.svg").write_text("\n".join(parts))

# Chart C: salary by education + department medians (22 + 06 CSVs)
parts = [header("SALARY CONTEXT", "Mean salary by education level · median salary by department")]
edu = [("No formal qualifications", 94983), ("High school", 105181), ("Bachelors", 115405), ("Masters", 117641), ("Doctorate", 154269)]
parts.append(f'<text x="48" y="142" font-size="16" font-weight="bold" fill="{INK}">MEAN SALARY BY EDUCATION</text>')
y = 156
for label, v in edu:
    w = 360 * v / 160000
    parts.append(f'<text x="300" y="{y + 14}" font-size="14" fill="{MUT}" text-anchor="end">{label}</text>')
    parts.append(f'<rect x="312" y="{y}" width="{w:.0f}" height="19" rx="5" fill="{VIO}"/>')
    parts.append(f'<text x="{312 + w + 10:.0f}" y="{y + 14}" font-size="14" font-weight="bold" fill="{INK}">{v:,}</text>')
    y += 26
dept = [("Human Resources (n=63)", 70395), ("Sales (n=446)", 88006), ("Technology (n=961)", 64887)]
parts.append(f'<text x="48" y="{y + 22}" font-size="16" font-weight="bold" fill="{INK}">MEDIAN SALARY BY DEPARTMENT</text>')
y += 36
for label, v in dept:
    w = 360 * v / 160000
    parts.append(f'<text x="300" y="{y + 14}" font-size="14" fill="{MUT}" text-anchor="end">{label}</text>')
    parts.append(f'<rect x="312" y="{y}" width="{w:.0f}" height="19" rx="5" fill="{TEAL}"/>')
    parts.append(f'<text x="{312 + w + 10:.0f}" y="{y + 14}" font-size="14" font-weight="bold" fill="{INK}">{v:,}</text>')
    y += 26
parts.append(footer("Sources: 22. Salary_By_Education.csv · 06. Salary_By_Department.csv · currency as recorded in dataset"))
(OUT / "HR-salary.svg").write_text("\n".join(parts))
print("wrote HR-promo.svg HR-stock-manager.svg HR-salary.svg")

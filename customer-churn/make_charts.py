#!/usr/bin/env python3
"""SVG charts for Survey + Churn projects (site palette)."""
from pathlib import Path

OUT = Path("/home/hatch/workspace/biomedical-informatics-portfolio/site-repo/assets/img")
INK, TEAL, AMBER, MUTED, GRID = "#12262b", "#0f7a6d", "#e8a33d", "#5d737a", "#e3ecea"
FONT = "font-family=\"'Segoe UI', Arial, sans-serif\""

def hbars(title, sub, rows, unit, fname, w=720, xmax=None, accent_idx=0, footnote=""):
    rowh, top, left, right = 34, 86, 210, 86
    h = top + rowh * len(rows) + 56
    xmax = xmax or max(v for _, v in rows) * 1.18
    bw = w - left - right
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">',
         f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
         f'<text x="24" y="34" font-size="19" font-weight="700" fill="{INK}" {FONT}>{title}</text>',
         f'<text x="24" y="56" font-size="12.5" fill="{MUTED}" {FONT}>{sub}</text>']
    for i, (label, v) in enumerate(rows):
        y = top + i * rowh
        color = TEAL if i == accent_idx else (AMBER if v == max(x for _, x in rows) else "#9fc4bd")
        p.append(f'<text x="{left-10}" y="{y+17}" font-size="12.5" text-anchor="end" fill="{INK}" {FONT}>{label}</text>')
        p.append(f'<rect x="{left}" y="{y+3}" width="{bw*v/xmax:.1f}" height="18" rx="4" fill="{color}"/>')
        p.append(f'<text x="{left+bw*v/xmax+8:.1f}" y="{y+17}" font-size="12.5" font-weight="600" fill="{INK}" {FONT}>{v:g}{unit}</text>')
    p.append(f'<text x="24" y="{h-14}" font-size="11" fill="{MUTED}" {FONT}>{footnote}</text></svg>')
    (OUT / fname).write_text("\n".join(p), encoding="utf-8")
    print("wrote", fname)

# Survey: avg salary by role (USD k, band midpoints)
hbars("Average salary by role", "Data Professional Survey · 630 respondents · salary bands converted to midpoints (USD thousands)",
      [("Data Scientist (n=28)", 91.1), ("Data Engineer (n=38)", 66.1), ("Data Architect (n=3)", 63.7),
       ("Other (n=83)", 59.8), ("Data Analyst (n=383)", 55.5), ("Database Developer (n=5)", 33.2),
       ("Student / looking (n=90)", 26.6)], "k", "SURVEY-salary.svg", xmax=105,
      footnote="Public survey dataset (Alex The Analyst, 2022). Small-n roles (Architect, Database Developer) are indicative only.")

hbars("Happiness at work (0–10)", "Data Professional Survey · mean score per dimension",
      [("Coworkers", 5.86), ("Work / life balance", 5.74), ("Learning new things", 5.61),
       ("Management", 5.33), ("Upward mobility", 4.76), ("Salary", 4.27)], "", "SURVEY-happiness.svg", xmax=7,
      footnote="Salary is the lowest-rated dimension; 47.1% name better salary as the top reason to change jobs.")

# Churn drivers
hbars("Churn rate by contract and tenure", "IBM Telco Customer Churn · 7,032 customers analysed · overall churn 26.6%",
      [("Tenure 0–6 months", 53.3), ("Electronic check", 45.3), ("Month-to-month contract", 42.7),
       ("Fiber optic internet", 41.9), ("No online security", 41.8), ("Senior citizen", 41.7),
       ("No tech support", 41.6), ("Tenure 49+ months", 9.5), ("Two-year contract", 2.8)], "%", "CHURN-drivers.svg", xmax=62,
      footnote="Public IBM dataset. Contract type and early tenure dominate churn risk; two-year contracts churn at 2.8%.")

hbars("Churn by tenure band", "IBM Telco Customer Churn · share of customers who left, by months with the company",
      [("0–6 months", 53.3), ("7–12 months", 35.9), ("13–24 months", 28.7), ("25–48 months", 20.4), ("49+ months", 9.5)],
      "%", "CHURN-tenure.svg", xmax=62,
      footnote="More than half of new customers leave within six months; retention effort pays back earliest here.")

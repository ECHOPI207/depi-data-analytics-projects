#!/usr/bin/env python3
"""Additional charts for the professional case-study rebuild."""
from pathlib import Path
OUT = Path("/home/hatch/workspace/biomedical-informatics-portfolio/site-repo/assets/img")
INK, TEAL, AMBER, MUTED = "#12262b", "#0f7a6d", "#e8a33d", "#5d737a"
FONT = "font-family=\"'Segoe UI', Arial, sans-serif\""

def hbars(title, sub, rows, unit, fname, w=720, xmax=None, accent_idx=0, footnote=""):
    rowh, top, left, right = 34, 86, 230, 90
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
    (OUT / fname).write_text("\n".join(p), encoding="utf-8"); print("wrote", fname)

hbars("Overtime load by department", "Share of employees working overtime · HR attrition project (n=1,470)",
      [("Sales (128 of 446)", 28.7), ("Technology (271 of 961)", 28.2), ("Human Resources (17 of 63)", 27.0)], "%",
      "HR-overtime-dept.svg", xmax=35, footnote="Overtime load is uniform across departments, yet Sales attrition (20.6%) far exceeds Technology (13.8%) — load alone does not explain the department gap.")

hbars("Conversion rate by age group", "Nova Commerce · 2,000 campaign records · conversions per click",
      [("35–44", 51.3), ("18–24", 51.0), ("45–54", 50.6), ("25–34", 50.3), ("55+", 48.1)], "%",
      "NOVA-age.svg", xmax=60, footnote="Age 35–44 converts best with the cheapest CPA (0.37); 55+ is the most expensive segment (CPA 0.48), driven by Email (41.8% conversion).")

hbars("Favourite programming language", "Data Professional Survey · 630 respondents",
      [("Python", 421), ("R", 201), ("C/C++", 7), ("Java", 1)], "", "SURVEY-language.svg", xmax=480,
      footnote="Python leads in every role (Data Scientists 78.6%, Data Engineers 76.3%, Data Analysts 66.8%).")

hbars("Difficulty breaking into data", "Data Professional Survey · share of respondents",
      [("Neither easy nor difficult", 42.7), ("Difficult", 24.8), ("Easy", 21.3), ("Very difficult", 7.0), ("Very easy", 4.3)], "%",
      "SURVEY-difficulty.svg", xmax=50, footnote="Only 25.6% found entry easy; 31.8% found it difficult or very difficult.")

hbars("Average salary by country", "Data Professional Survey · USD thousands (band midpoints)",
      [("United States (n=261)", 79.1), ("Canada (n=32)", 67.8), ("United Kingdom (n=40)", 46.4), ("Other (n=224)", 32.0), ("India (n=73)", 29.9)], "k",
      "SURVEY-country.svg", xmax=92, footnote="Geography prices the same skills differently: US average is 2.6× India's.")

hbars("Churn by contract type", "IBM Telco Customer Churn · 7,032 customers",
      [("Month-to-month (n=3,875)", 42.7), ("One year (n=1,472)", 11.3), ("Two year (n=1,685)", 2.8)], "%",
      "CHURN-contract.svg", xmax=50, footnote="Contract commitment is the strongest single retention lever in the data (15× spread).")

hbars("Churn by support services", "IBM Telco Customer Churn · customers with vs without each service",
      [("No online security", 41.8), ("No tech support", 41.6), ("No online backup", 39.9), ("No device protection", 39.1),
       ("With device protection", 22.5), ("With online backup", 21.6), ("With tech support", 15.2), ("With online security", 14.6)], "%",
      "CHURN-services.svg", xmax=50, footnote="Support-style services roughly halve churn; streaming add-ons show the opposite pattern (engagement without protection).")

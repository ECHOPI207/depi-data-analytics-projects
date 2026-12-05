#!/usr/bin/env python3
"""HR attrition drivers chart built ONLY from the intact DEPI CSV report outputs
(hr_reports/*.csv, downloaded 2026-12-05; overall 237/1470 = 16.12% recomputed)."""
from pathlib import Path

VIO, TEAL, CORAL, GOLD, INK, MUT = "#5e17eb", "#2dd4bf", "#ff5c39", "#e8c15a", "#17122b", "#6b6494"
FONT = "Arial, Helvetica, sans-serif"

groups = [
    ("Overtime", [("Overtime", 30.5, CORAL), ("No overtime", 10.4, TEAL)]),
    ("Department", [("Sales", 20.6, CORAL), ("Human Resources", 19.0, GOLD), ("Technology", 13.8, TEAL)]),
    ("Business travel", [("Frequent traveller", 24.9, CORAL), ("Some travel", 15.0, GOLD), ("No travel", 8.0, TEAL)]),
]

parts = [f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" font-family="{FONT}">
<rect width="800" height="450" fill="#ffffff"/>
<rect x="0" y="0" width="800" height="10" fill="{VIO}"/>
<text x="48" y="62" font-size="30" font-weight="bold" fill="{INK}" letter-spacing="1">EMPLOYEE TURNOVER — ATTRITION DRIVERS</text>
<text x="48" y="96" font-size="18" fill="{MUT}">1,470 employees · overall attrition 16.12% (237 leavers)</text>"""]

y = 122
maxv = 32.0
x0, x1 = 260, 660
for gname, bars in groups:
    parts.append(f'<text x="48" y="{y + 12}" font-size="16" font-weight="bold" fill="{INK}">{gname.upper()}</text>')
    y += 22
    for label, val, color in bars:
        w = (x1 - x0) * val / maxv
        parts.append(f'<text x="248" y="{y + 14}" font-size="15" fill="{MUT}" text-anchor="end">{label}</text>')
        parts.append(f'<rect x="{x0}" y="{y}" width="{w:.0f}" height="19" rx="5" fill="{color}"/>')
        parts.append(f'<text x="{x0 + w + 10:.0f}" y="{y + 14}" font-size="15" font-weight="bold" fill="{INK}">{val:.1f}%</text>')
        y += 27
    y += 8

parts.append(f'<text x="48" y="424" font-size="15" fill="{MUT}">Attrition rate by group, computed from the project\'s CSV report outputs (DEPI HR analytics project)</text>')
parts.append("</svg>")
out = Path(__file__).parent / "HR-drivers.svg"
out.write_text("\n".join(parts))
print("wrote", out)

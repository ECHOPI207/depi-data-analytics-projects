#!/usr/bin/env python3
"""Nova Commerce charts from recovered Sheet analysis (nova_by_*.csv)."""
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


# Chart A: channel ROAS + CPA
chan = [("Email", 2.62, 0.45), ("Influencer Marketing", 2.61, 0.40), ("Paid Ads", 2.61, 0.38), ("Social Media", 2.56, 0.40)]
parts = [header("CHANNEL PERFORMANCE — NOVA COMMERCE", "2,000 campaign records · ROAS (revenue per unit spend) and CPA (cost per conversion)")]
parts.append(f'<text x="48" y="142" font-size="16" font-weight="bold" fill="{INK}">ROAS BY CHANNEL</text>')
y = 156
for name, roas, cpa in chan:
    w = 420 * (roas - 2.4) / 0.3
    parts.append(f'<text x="300" y="{y + 14}" font-size="15" fill="{MUT}" text-anchor="end">{name}</text>')
    parts.append(f'<rect x="312" y="{y}" width="{w:.0f}" height="19" rx="5" fill="{VIO}"/>')
    parts.append(f'<text x="{312 + w + 10:.0f}" y="{y + 14}" font-size="15" font-weight="bold" fill="{INK}">{roas:.2f}</text>')
    y += 27
parts.append(f'<text x="48" y="{y + 22}" font-size="16" font-weight="bold" fill="{INK}">COST PER CONVERSION (CPA)</text>')
y += 36
for name, roas, cpa in sorted(chan, key=lambda c: c[2]):
    w = 420 * cpa / 0.5
    color = TEAL if cpa <= 0.40 else CORAL
    parts.append(f'<text x="300" y="{y + 14}" font-size="15" fill="{MUT}" text-anchor="end">{name}</text>')
    parts.append(f'<rect x="312" y="{y}" width="{w:.0f}" height="19" rx="5" fill="{color}"/>')
    parts.append(f'<text x="{312 + w + 10:.0f}" y="{y + 14}" font-size="15" font-weight="bold" fill="{INK}">{cpa:.2f}</text>')
    y += 27
parts.append(footer("Source: Nova Commerce Marketing dataset (recovered Google Sheet) · ROAS axis truncated at 2.40"))
(OUT / "NOVA-channel.svg").write_text("\n".join(parts))

# Chart B: campaign ROAS + revenue
camp = [("Shop Smart", 2.71, 6.11), ("Exclusive Access", 2.70, 7.10), ("Fresh Finds", 2.58, 6.92),
        ("Trending Now", 2.57, 6.53), ("Customer Appreciation Week", 2.53, 5.90), ("Bundle Bonanza", 2.52, 5.90)]
parts = [header("CAMPAIGN PERFORMANCE", "ROAS by campaign · revenue in millions (currency as recorded)")]
y = 150
for name, roas, rev in camp:
    w = 360 * (roas - 2.4) / 0.35
    color = TEAL if roas >= 2.70 else VIO if roas >= 2.57 else GOLD
    parts.append(f'<text x="340" y="{y + 14}" font-size="14" fill="{MUT}" text-anchor="end">{name}</text>')
    parts.append(f'<rect x="352" y="{y}" width="{w:.0f}" height="20" rx="5" fill="{color}"/>')
    parts.append(f'<text x="{352 + w + 10:.0f}" y="{y + 14}" font-size="14" font-weight="bold" fill="{INK}">{roas:.2f} · {rev:.2f}M</text>')
    y += 34
parts.append(f'<text x="48" y="{y + 16}" font-size="15" fill="{MUT}">Shop Smart converts best (53.9%); Exclusive Access earns most revenue (7.10M).</text>')
parts.append(footer("Source: Nova Commerce Marketing dataset (recovered Google Sheet) · ROAS axis truncated at 2.40"))
(OUT / "NOVA-campaign.svg").write_text("\n".join(parts))

# Chart C: monthly ROAS + spend/revenue trend
months = [("Oct 22", 2.45), ("Nov 22", 2.57), ("Dec 22", 2.58), ("Jan 23", 2.57), ("Feb 23", 2.71),
          ("Mar 23", 2.69), ("Apr 23", 2.53), ("May 23", 2.53), ("Jun 23", 2.65), ("Jul 23", 2.70), ("Aug 23", 2.52)]
parts = [header("MONTHLY ROAS TREND", "By campaign start month · overall ROAS 2.60")]
x0, ybase = 80, 350
pts = []
for i, (m, v) in enumerate(months):
    x = x0 + i * 62
    yy = ybase - (v - 2.3) * 380
    pts.append((x, yy))
    parts.append(f'<circle cx="{x}" cy="{yy:.0f}" r="6" fill="{VIO}"/>')
    parts.append(f'<text x="{x}" y="{yy - 12:.0f}" font-size="12" font-weight="bold" fill="{INK}" text-anchor="middle">{v:.2f}</text>')
    parts.append(f'<text x="{x}" y="{ybase + 22}" font-size="12" fill="{MUT}" text-anchor="middle">{m}</text>')
line = " ".join(f"{x},{yy:.0f}" for x, yy in pts)
parts.append(f'<polyline points="{line}" fill="none" stroke="{TEAL}" stroke-width="3"/>')
parts.append(f'<line x1="60" y1="{ybase}" x2="760" y2="{ybase}" stroke="#d9d2f7" stroke-width="3"/>')
parts.append(f'<text x="48" y="392" font-size="15" fill="{MUT}">ROAS stays in a narrow 2.45–2.71 band — no strong seasonal peak in this dataset.</text>')
parts.append(footer("Source: Nova Commerce Marketing dataset (recovered Google Sheet)"))
(OUT / "NOVA-monthly.svg").write_text("\n".join(parts))
print("wrote NOVA-channel.svg NOVA-campaign.svg NOVA-monthly.svg")

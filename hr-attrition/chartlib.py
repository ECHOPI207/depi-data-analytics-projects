#!/usr/bin/env python3
"""Professional chart library — chart type matched to data type.
Palette matches portfolio identity. All figures carry title, subtitle,
value labels and a source footnote."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

OUT = Path("/home/hatch/workspace/depi-review/charts_png"); OUT.mkdir(exist_ok=True)
TEAL, TEAL_L, AMBER, INK, MUTED, CORAL, SLATE = "#0f7a6d", "#9fc4bd", "#e8a33d", "#12262b", "#5d737a", "#d95f4b", "#7d99a3"
plt.rcParams.update({"font.family": "DejaVu Sans", "axes.edgecolor": "#c9d8d4", "axes.linewidth": 0.8,
                     "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
                     "text.color": INK, "figure.facecolor": "white", "axes.facecolor": "white"})

def _save(fig, name):
    fig.tight_layout(); fig.savefig(OUT / f"{name}.png", dpi=200, bbox_inches="tight"); plt.close(fig); print("chart", name)

def _head(ax, title, sub):
    ax.text(0, 1.13, title, transform=ax.transAxes, fontsize=13, fontweight="bold", color=INK, va="bottom")
    ax.text(0, 1.045, sub, transform=ax.transAxes, fontsize=9, color=MUTED, va="bottom")

def _foot(fig, text):
    fig.text(0.01, -0.01, text, fontsize=7.5, color=MUTED, ha="left", va="top", wrap=True)

def bars(name, title, sub, labels, values, unit="%", footnote="", highlight=0, fmt="{:g}"):
    fig, ax = plt.subplots(figsize=(7.2, 0.62 * len(labels) + 1.6))
    colors = [TEAL if i == highlight else TEAL_L for i in range(len(values))]
    if highlight is None: colors = [TEAL_L]*len(values)
    y = np.arange(len(labels))
    ax.barh(y, values, color=colors, height=0.62)
    for i, v in enumerate(values):
        ax.text(v + max(values)*0.015, i, fmt.format(v)+unit, va="center", fontsize=9.5, fontweight="bold")
    ax.set_yticks(y); ax.set_yticklabels(labels, fontsize=9.5); ax.invert_yaxis()
    ax.set_xlim(0, max(values)*1.22); ax.grid(axis="x", color="#e3ecea", lw=0.7); ax.set_axisbelow(True)
    for s in ["top", "right", "left"]: ax.spines[s].set_visible(False)
    ax.tick_params(left=False)
    _head(ax, title, sub); _foot(fig, footnote); _save(fig, name)

def grouped(name, title, sub, cats, series, unit="%", footnote=""):
    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    x = np.arange(len(cats)); w = 0.8 / len(series)
    cols = [TEAL, AMBER, SLATE, CORAL]
    for j, (sname, vals) in enumerate(series.items()):
        b = ax.bar(x + (j - (len(series)-1)/2)*w, vals, w*0.92, label=sname, color=cols[j % 4])
        for r in b: ax.text(r.get_x()+r.get_width()/2, r.get_height()+max(max(v) for v in series.values())*0.015,
                            f"{r.get_height():g}{unit}", ha="center", fontsize=8, fontweight="bold")
    ax.set_xticks(x); ax.set_xticklabels(cats, fontsize=9.5)
    ax.set_ylim(0, max(max(v) for v in series.values())*1.22)
    ax.grid(axis="y", color="#e3ecea", lw=0.7); ax.set_axisbelow(True)
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
    ax.legend(frameon=False, fontsize=9, loc="upper left")
    _head(ax, title, sub); _foot(fig, footnote); _save(fig, name)

def line(name, title, sub, xs, series, ylabel="", footnote="", band=None, fmt="{:g}"):
    fig, ax = plt.subplots(figsize=(7.2, 4.0))
    cols = [TEAL, AMBER, CORAL, SLATE]
    if band: ax.axhspan(band[0], band[1], color="#e9f2f0", zorder=0)
    for j, (sname, vals) in enumerate(series.items()):
        ax.plot(xs, vals, marker="o", ms=4.5, lw=2.2, color=cols[j % 4], label=sname)
        for x, v in zip(xs, vals): ax.text(x, v + (max(vals)-min(vals))*0.04, fmt.format(v), ha="center", fontsize=8, fontweight="bold", color=cols[j % 4])
    ax.set_ylabel(ylabel, fontsize=9.5); ax.grid(color="#e3ecea", lw=0.7); ax.set_axisbelow(True)
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
    if len(series) > 1: ax.legend(frameon=False, fontsize=9)
    plt.setp(ax.get_xticklabels(), fontsize=9)
    _head(ax, title, sub); _foot(fig, footnote); _save(fig, name)

def donut(name, title, sub, labels, values, footnote="", center=""):
    fig, ax = plt.subplots(figsize=(5.6, 4.2))
    cols = [TEAL, AMBER, SLATE, TEAL_L, CORAL, "#c9d8d4", "#5d737a"]
    wedges, _ = ax.pie(values, colors=cols[:len(values)], startangle=90, counterclock=False,
                       wedgeprops=dict(width=0.42, edgecolor="white", linewidth=2))
    tot = sum(values)
    ax.legend([f"{l} — {v:,} ({100*v/tot:.1f}%)" for l, v in zip(labels, values)], loc="center left",
              bbox_to_anchor=(0.92, 0.5), frameon=False, fontsize=9.5)
    if center: ax.text(0, 0, center, ha="center", va="center", fontsize=13, fontweight="bold", color=INK)
    ax.text(0, 1.13, title, transform=ax.transAxes, fontsize=13, fontweight="bold", color=INK, va="bottom")
    ax.text(0, 1.045, sub, transform=ax.transAxes, fontsize=9, color=MUTED, va="bottom")
    _foot(fig, footnote); _save(fig, name)

def diverging(name, title, sub, labels, values, footnote=""):
    fig, ax = plt.subplots(figsize=(7.2, 0.62*len(labels)+1.6))
    y = np.arange(len(labels))
    cols = [CORAL if v > 0 else TEAL for v in values]
    ax.barh(y, values, color=cols, height=0.62)
    for i, v in enumerate(values):
        ax.text(v + (0.03 if v > 0 else -0.03), i, f"{v:+.2f}", va="center", ha="left" if v > 0 else "right", fontsize=9.5, fontweight="bold")
    ax.axvline(0, color=INK, lw=1)
    mx = max(abs(v) for v in values); ax.set_xlim(-mx*1.45, mx*1.3)
    ax.set_yticks(y); ax.set_yticklabels(labels, fontsize=9.5); ax.invert_yaxis()
    ax.set_xlabel("Log-odds coefficient  (right = higher churn risk · left = protective)", fontsize=9)
    ax.grid(axis="x", color="#e3ecea", lw=0.7); ax.set_axisbelow(True)
    for s in ["top", "right", "left"]: ax.spines[s].set_visible(False)
    _head(ax, title, sub); _foot(fig, footnote); _save(fig, name)

def heatmap(name, title, sub, row_labels, col_labels, matrix, footnote="", fmt="{:.1f}"):
    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    m = np.array(matrix, dtype=float)
    im = ax.imshow(m, cmap="YlGnBu", vmin=m.min()-2, vmax=m.max()+2, aspect="auto")
    ax.set_xticks(range(len(col_labels))); ax.set_xticklabels(col_labels, fontsize=9.5)
    ax.set_yticks(range(len(row_labels))); ax.set_yticklabels(row_labels, fontsize=9.5)
    for i in range(m.shape[0]):
        for j in range(m.shape[1]):
            ax.text(j, i, fmt.format(m[i, j]), ha="center", va="center", fontsize=9.5, fontweight="bold",
                    color="white" if m[i, j] > (m.min()+m.max())/2 else INK)
    ax.set_xticks(np.arange(-.5, len(col_labels), 1), minor=True); ax.set_yticks(np.arange(-.5, len(row_labels), 1), minor=True)
    ax.grid(which="minor", color="white", lw=1.5); ax.tick_params(which="minor", length=0)
    fig.colorbar(im, ax=ax, shrink=0.85, label="Conversion %")
    _head(ax, title, sub); _foot(fig, footnote); _save(fig, name)

def scatter(name, title, sub, xs, ys, labels, sizes=None, xlabel="", ylabel="", footnote=""):
    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    s = [v*2.2 for v in sizes] if sizes else 90
    ax.scatter(xs, ys, s=s, color=TEAL, alpha=0.75, edgecolors="white", linewidths=1.2, zorder=3)
    xr = max(xs) - min(xs); yr = max(ys) - min(ys)
    ax.set_xlim(min(xs) - xr*0.12, max(xs) + xr*0.38); ax.set_ylim(min(ys) - yr*0.14, max(ys) + yr*0.14)
    offs = [(8, 8), (8, -14), (8, 8), (8, 8), (8, 8), (8, 8)]
    for k, (x, y, l) in enumerate(zip(xs, ys, labels)):
        ax.annotate(l, (x, y), textcoords="offset points", xytext=offs[k % len(offs)], fontsize=9, fontweight="bold")
    ax.set_xlabel(xlabel, fontsize=9.5); ax.set_ylabel(ylabel, fontsize=9.5)
    ax.grid(color="#e3ecea", lw=0.7); ax.set_axisbelow(True)
    for sp in ["top", "right"]: ax.spines[sp].set_visible(False)
    _head(ax, title, sub); _foot(fig, footnote); _save(fig, name)

def funnel(name, title, sub, stages, values, rates, footnote=""):
    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    cols = [TEAL, "#2a9d8f", AMBER]
    vmax = max(values)
    for i, (s, v) in enumerate(zip(stages, values)):
        w = v / vmax
        ax.barh(i, w, height=0.58, color=cols[i % 3])
        ax.text(w + 0.02, i, f"{v:,.1f}M" + (f"  ({rates[i]})" if rates[i] else ""), va="center", fontsize=10, fontweight="bold")
    ax.set_yticks(range(len(stages))); ax.set_yticklabels(stages, fontsize=10); ax.invert_yaxis()
    ax.set_xlim(0, 1.35); ax.set_xticks([])
    for s in ["top", "right", "bottom", "left"]: ax.spines[s].set_visible(False)
    _head(ax, title, sub); _foot(fig, footnote); _save(fig, name)

def hist(name, title, sub, edges_labels, counts, footnote="", xlabel=""):
    fig, ax = plt.subplots(figsize=(7.2, 4.0))
    x = np.arange(len(counts))
    ax.bar(x, counts, color=TEAL_L, edgecolor=TEAL, linewidth=1.1, width=0.86)
    for i, c in enumerate(counts): ax.text(i, c + max(counts)*0.015, f"{c:,}", ha="center", fontsize=9, fontweight="bold")
    ax.set_xticks(x); ax.set_xticklabels(edges_labels, fontsize=9)
    ax.set_xlabel(xlabel, fontsize=9.5); ax.set_ylim(0, max(counts)*1.18)
    ax.grid(axis="y", color="#e3ecea", lw=0.7); ax.set_axisbelow(True)
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
    _head(ax, title, sub); _foot(fig, footnote); _save(fig, name)

def dual(name, title, sub, cats, bar_vals, line_vals, bar_label, line_label, footnote=""):
    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    x = np.arange(len(cats))
    ax.bar(x, bar_vals, color=TEAL_L, edgecolor=TEAL, width=0.58, label=bar_label)
    for i, v in enumerate(bar_vals): ax.text(i, v + max(bar_vals)*0.015, f"{v:g}", ha="center", fontsize=9, fontweight="bold", color=TEAL)
    ax2 = ax.twinx()
    ax2.plot(x, line_vals, color=CORAL, marker="o", lw=2.2, ms=5, label=line_label)
    for i, v in enumerate(line_vals): ax2.text(i, v + (max(line_vals)-min(line_vals))*0.05, f"{v:g}", ha="center", fontsize=9, fontweight="bold", color=CORAL)
    ax.set_xticks(x); ax.set_xticklabels(cats, fontsize=9.5)
    ax.set_ylabel(bar_label, fontsize=9.5, color=TEAL); ax2.set_ylabel(line_label, fontsize=9.5, color=CORAL)
    ax.grid(axis="y", color="#e3ecea", lw=0.7); ax.set_axisbelow(True)
    for s in ["top"]: ax.spines[s].set_visible(False); ax2.spines[s].set_visible(False)
    _head(ax, title, sub); _foot(fig, footnote); _save(fig, name)

def stacked100(name, title, sub, cats, series, footnote=""):
    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    cols = [TEAL, AMBER, SLATE, TEAL_L]
    left = np.zeros(len(cats))
    for j, (sname, vals) in enumerate(series.items()):
        ax.bar(cats, vals, bottom=left, color=cols[j % 4], label=sname, edgecolor="white", linewidth=1.2)
        for i, (v, l) in enumerate(zip(vals, left)):
            if v >= 7: ax.text(i, l + v/2, f"{v:g}%", ha="center", va="center", fontsize=8.5, fontweight="bold", color="white")
        left += np.array(vals, dtype=float)
    ax.set_ylim(0, 100); ax.set_ylabel("Share within role (%)", fontsize=9.5)
    ax.grid(axis="y", color="#e3ecea", lw=0.7); ax.set_axisbelow(True)
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
    ax.legend(frameon=False, fontsize=9, ncol=3, loc="upper center", bbox_to_anchor=(0.5, -0.09))
    plt.setp(ax.get_xticklabels(), fontsize=9, rotation=18, ha="right")
    _head(ax, title, sub); _foot(fig, footnote); _save(fig, name)

def roc(name, title, sub, fpr, tpr, auc, footnote=""):
    fig, ax = plt.subplots(figsize=(5.8, 4.6))
    ax.plot(fpr, tpr, color=TEAL, lw=2.4, label=f"Logistic regression (AUC = {auc:.3f})")
    ax.plot([0, 1], [0, 1], color=MUTED, lw=1.2, ls="--", label="Chance (AUC = 0.500)")
    ax.fill_between(fpr, tpr, alpha=0.12, color=TEAL)
    ax.set_xlabel("False positive rate", fontsize=9.5); ax.set_ylabel("True positive rate (churn recall)", fontsize=9.5)
    ax.grid(color="#e3ecea", lw=0.7); ax.set_axisbelow(True)
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
    ax.legend(frameon=False, fontsize=9, loc="lower right")
    _head(ax, title, sub); _foot(fig, footnote); _save(fig, name)

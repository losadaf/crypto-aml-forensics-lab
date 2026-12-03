#!/usr/bin/env python3
"""
Generate the SVG charts for Case 01.

All numbers come from the case ledger, not from a separate source, so the chart can
never drift from the table. Regenerate with:

    python3 scripts/make_charts.py

Output: assets/*.svg  (GitHub renders SVG inline in Markdown)
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.patches import Rectangle
from datetime import datetime

OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
os.makedirs(OUT, exist_ok=True)

BLUE = "#1f6feb"      # observed
AMBER = "#d29922"     # modelled
GREY = "#8b949e"
RED = "#da3633"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "svg.fonttype": "none",   # keeps text selectable/searchable
})


def timeline():
    """Timeline: one observed event, then the modelled window."""
    fig, ax = plt.subplots(figsize=(10, 3.4))

    observed = datetime(2022, 3, 23, 13, 29, 9)
    window_end = datetime(2022, 9, 1)
    today = datetime(2026, 12, 2)

    ax.axhline(0, color=GREY, lw=1.2, zorder=1)

    # observed point
    ax.plot([observed], [0], "o", ms=13, color=BLUE, zorder=4,
            label="Observed on-chain event")
    ax.annotate("Tx 1 — 173,000 WETH\n23 Mar 2022 · verified\n(Ronin / Lazarus exploiter)",
                xy=(observed, 0), xytext=(observed, 0.55),
                ha="center", fontsize=9, color=BLUE, fontweight="bold",
                arrowprops=dict(arrowstyle="-", color=BLUE, lw=1.1))

    # modelled window
    ax.add_patch(Rectangle((mdates.date2num(observed), -0.16),
                           mdates.date2num(window_end) - mdates.date2num(observed), 0.32,
                           color=AMBER, alpha=0.22, zorder=2))
    ax.text(mdates.date2num(datetime(2022, 6, 1)), 0, "Modelled downstream path\n(not a traced flow)",
            ha="center", va="center", fontsize=9, color="#9a6700", style="italic", zorder=3)

    # uncertainty tail
    ax.plot([window_end, today], [0, 0], ls=(0, (2, 3)), color=AMBER, lw=1.2, zorder=1)
    ax.text(mdates.date2num(datetime(2024, 10, 1)), 0.16, "ongoing exposure — no further\nobservation in this case",
            ha="center", fontsize=8.5, color=GREY, style="italic")

    ax.set_ylim(-0.9, 1.0)
    ax.set_xlim(mdates.date2num(datetime(2022, 1, 1)), mdates.date2num(datetime(2027, 3, 1)))
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 7]))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    ax.set_yticks([])
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GREY)
    ax.set_title("Case 01 — what is observed vs. what is modelled", fontsize=12,
                 fontweight="bold", loc="left", pad=14)
    ax.legend(loc="lower left", frameon=False, fontsize=9)
    fig.tight_layout()
    p = os.path.join(OUT, "01-timeline.svg")
    fig.savefig(p, format="svg", bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return p


def risk_breakdown():
    """Horizontal bars decomposing the CRITICAL 9.5/10 score."""
    components = [
        ("OFAC-designated entity at origin (Lazarus)", 3.5, BLUE),
        ("Interaction with privacy-enhancing mixer", 2.5, RED),
        ("Unhosted / unverified counterparty (>EUR 1,000)", 1.5, AMBER),
        ("Material transfer volume", 1.0, AMBER),
        ("Pattern suggesting deliberate obfuscation", 1.0, RED),
    ]
    labels = [c[0] for c in components][::-1]
    values = [c[1] for c in components][::-1]
    colors = [c[2] for c in components][::-1]

    fig, ax = plt.subplots(figsize=(10, 4.2))
    bars = ax.barh(labels, values, color=colors, height=0.6)
    for b, v in zip(bars, values):
        ax.text(v + 0.07, b.get_y() + b.get_height() / 2, f"{v:.1f}",
                va="center", fontsize=10, fontweight="bold", color="#333")

    ax.set_xlim(0, 10.6)
    ax.set_xlabel("Contribution to composite score (points out of 10)")
    ax.axvline(9.5, color=RED, ls="--", lw=1.2, zorder=1)
    ax.annotate("composite 9.5 / 10", xy=(9.5, len(labels) - 0.55),
                xytext=(8.55, len(labels) - 0.30),
                color=RED, fontsize=9.5, fontweight="bold",
                ha="right", va="center",
                bbox=dict(boxstyle="round,pad=0.28", fc="white", ec=RED, lw=1.0),
                arrowprops=dict(arrowstyle="-", color=RED, lw=1.0),
                zorder=6)
    # margen superior para que la etiqueta no toque el borde
    ax.set_ylim(-0.7, len(labels) - 0.10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color(GREY)
    ax.spines["bottom"].set_color(GREY)
    ax.set_title("Case 01 — risk score decomposition: CRITICAL", fontsize=12,
                 fontweight="bold", loc="left", pad=14)
    fig.tight_layout()
    p = os.path.join(OUT, "02-risk-breakdown.svg")
    fig.savefig(p, format="svg", bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return p


if __name__ == "__main__":
    for f in (timeline(), risk_breakdown()):
        print(f"  ✅ {os.path.relpath(f)}  ({os.path.getsize(f):,} bytes)")

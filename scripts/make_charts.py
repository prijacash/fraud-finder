"""
make_charts.py - draw example charts from the SYNTHETIC sample data.

Run:  python scripts/make_charts.py
Writes PNGs to visualizations/. Every chart is stamped "Synthetic data".
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from example_thresholds import EXAMPLE as T
from ff_metrics import (
    implied_hours_per_day,
    max_area_from_application_codes,
    per_patient_month,
    product_to_area_multiple,
)

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "sample-data"
OUT = ROOT / "visualizations"
BLUE, GREY, RED = "#1D4ED8", "#94A3B8", "#DC2626"


def stamp(ax):
    ax.text(0.99, 0.02, "Synthetic data - not real providers", transform=ax.transAxes,
            ha="right", va="bottom", fontsize=8, color="#64748B", style="italic")
    ax.spines[["top", "right"]].set_visible(False)


def chart_area_ratio():
    df = pd.read_csv(DATA / "synthetic_skin_substitutes.csv")
    counts = df[[c for c in df.columns if c.startswith("cpt_152")]].rename(columns=lambda c: c[4:])
    ratio = product_to_area_multiple(df.product_sqcm, max_area_from_application_codes(counts))
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)
    bins = np.arange(0, 5.01, 0.1)
    ax.hist(ratio.clip(upper=5), bins=bins, color=GREY, edgecolor="white")
    cut = T["area_ratio"]  # EXAMPLE value, not the real cutoff
    ax.hist(ratio[ratio > cut].clip(upper=5), bins=bins, color=RED, edgecolor="white",
            label=f"Flagged for review (> {cut}x, example cutoff)")
    ax.axvline(1.0, color=BLUE, ls="--", lw=1)
    ax.axvline(cut, color=RED, ls="--", lw=1)
    ax.text(1.02, ax.get_ylim()[1] * 0.92, "1.0x = product matches\nthe area billed", fontsize=8, color=BLUE)
    ax.set_title("Skin substitutes: product billed vs. wound area the application codes allow")
    ax.set_xlabel("Product sq cm / max application area (sq cm)")
    ax.set_ylabel("Providers")
    ax.legend(frameon=False)
    stamp(ax)
    fig.tight_layout()
    fig.savefig(OUT / "skin_substitute_area_ratio.png")
    plt.close(fig)


def chart_resp_panels():
    m = pd.read_csv(DATA / "synthetic_medicaid_resp_panels.csv")
    m["rate"] = per_patient_month(m.claim_lines, m.patients)
    prov = m.groupby("provider_id").agg(lines=("claim_lines", "sum"), pm=("patients", "sum"))
    prov["rate"] = prov.lines / prov.pm
    med = prov.rate.median()
    top = prov[prov.rate >= T["x_peer_median"] * med].index  # example rule, as in run_screens.py
    pivot = m.pivot(index="month", columns="provider_id", values="rate")
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)
    for pid in pivot.columns:
        if pid not in top:
            ax.plot(pivot.index, pivot[pid], color=GREY, alpha=0.15, lw=0.8)
    for pid in top:
        ax.plot(pivot.index, pivot[pid], color=RED, lw=2)
    ax.axhline(med, color=BLUE, ls="--", lw=1.2, label=f"Peer median {med:.2f}")
    ax.set_title("Respiratory panels: claim lines per patient-month, by month")
    ax.set_ylabel("Panels per patient-month")
    ax.set_xticks(range(len(pivot.index)))
    ax.set_xticklabels([p[5:] for p in pivot.index])
    ax.set_xlabel("Month (synthetic year)")
    ax.plot([], [], color=RED, lw=2, label="Sustained outliers (flagged for review)")
    ax.legend(frameon=False, loc="center right")
    stamp(ax)
    fig.tight_layout()
    fig.savefig(OUT / "resp_panels_per_patient_month.png")
    plt.close(fig)


def chart_hours():
    df = pd.read_csv(DATA / "synthetic_practitioner_time.csv", dtype={"code": str})
    df["hours"] = implied_hours_per_day(df.units, df.min_minutes_per_unit)
    top = df.sort_values("hours", ascending=False).head(15).iloc[::-1]
    fig, ax = plt.subplots(figsize=(8, 5), dpi=150)
    colors = [RED if h > T["hours_flag"] else (BLUE if h > T["hours_watch"] else GREY) for h in top.hours]
    ax.barh(top.provider_id + " (" + top.code + ")", top.hours, color=colors)
    ax.axvline(24, color=RED, ls="--", lw=1)
    ax.text(24.3, 0.2, "24 h", color=RED, fontsize=8)
    ax.set_title("Implied practitioner hours per calendar day (top 15)")
    ax.set_xlabel("Units x minimum minutes / 60 / 366 days")
    stamp(ax)
    fig.tight_layout()
    fig.savefig(OUT / "implied_hours_per_day.png")
    plt.close(fig)


def main():
    OUT.mkdir(exist_ok=True)
    chart_area_ratio()
    chart_resp_panels()
    chart_hours()
    for p in sorted(OUT.glob("*.png")):
        print("wrote", p.relative_to(ROOT))


if __name__ == "__main__":
    main()

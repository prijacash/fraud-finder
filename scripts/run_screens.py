"""
run_screens.py - run every example screen against the SYNTHETIC sample data.

Each screen mirrors one method family documented in methodology/. The logic
(peer groups, ratios, flags, multi-measure scoring) follows the methodology
docs; the inputs here are fake, and every threshold comes from
example_thresholds.py, which holds EXAMPLE values, not the real cutoffs.

Run:  python scripts/run_screens.py
Reads  sample-data/synthetic_*.csv
Writes sample-data/results/*.csv  (ranked screen output, still SYNTHETIC)
"""

from pathlib import Path

import numpy as np
import pandas as pd

from example_thresholds import EXAMPLE as T
from ff_metrics import (
    capped_z_composite,
    growth_multiple,
    implied_hours_per_day,
    max_area_from_application_codes,
    multi_measure_score,
    peer_percentile,
    peer_rank,
    peer_zscore,
    per_patient_month,
    product_to_area_multiple,
    ratio_to_median,
)

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "sample-data"
RESULTS = DATA / "results"

# Example dollar floors for the synthetic data (see example_thresholds.py).
LEAD_FLOOR = T["lead_floor"]
PEER_FLOOR = T["peer_floor"]


def load(name: str) -> pd.DataFrame:
    df = pd.read_csv(DATA / name, dtype={"code": str})
    assert df["is_synthetic"].all(), f"{name} must be synthetic"
    return df


def save(df: pd.DataFrame, name: str, cols: list[str]) -> None:
    RESULTS.mkdir(exist_ok=True)
    out = df[cols].copy()
    num = out.select_dtypes("number").columns
    out[num] = out[num].round(3)
    out.insert(0, "note", "SYNTHETIC - not a real provider")
    out.to_csv(RESULTS / name, index=False)


def banner(title: str) -> None:
    print("\n" + "=" * 72 + f"\n{title}\n" + "=" * 72)


# ---------------------------------------------------------------------------
def screen_skin_substitutes() -> pd.DataFrame:
    banner("Skin substitutes: product sq cm vs application-code wound area")
    df = load("synthetic_skin_substitutes.csv")
    app_cols = [c for c in df.columns if c.startswith("cpt_152")]
    counts = df[app_cols].rename(columns=lambda c: c.replace("cpt_", ""))
    df["max_area_sqcm"] = max_area_from_application_codes(counts)
    df["product_to_area"] = product_to_area_multiple(df.product_sqcm, df.max_area_sqcm)
    df["paid_per_patient"] = df.product_paid / df.patients
    df["sqcm_per_patient"] = df.product_sqcm / df.patients
    df["product_share_of_total"] = df.product_paid / df.total_medicare_paid
    df["growth"] = growth_multiple(df.product_paid, df.product_paid_prior_year, floor=T["growth_prior_floor"])

    peers = df[df.product_paid >= PEER_FLOOR].copy()
    for col in ["paid_per_patient", "sqcm_per_patient"]:
        peers[f"{col}_pct_nat"] = peer_percentile(peers, col)
        peers[f"{col}_pct_state"] = peer_percentile(peers, col, ["state"])
    peers["area_ratio_rank"] = peer_rank(peers, "product_to_area")

    scored = multi_measure_score(
        peers,
        {
            "area_ratio_high": peers.product_to_area > T["area_ratio"],
            "paid_per_pt_top_nat_and_state": (peers.paid_per_patient_pct_nat >= T["top_pct"])
            & (peers.paid_per_patient_pct_state >= T["top_pct"]),
            "sqcm_per_pt_top": peers.sqcm_per_patient_pct_nat >= T["top_pct"],
            "product_dominant_share": peers.product_share_of_total >= T["dominant_share"],
            "sudden_onset": peers.growth >= T["growth_multiple"],
        },
    )
    leads = scored[(scored.product_paid >= LEAD_FLOOR) & (scored.flag_area_ratio_high == 1)]
    leads = leads.sort_values(["n_flags", "product_to_area"], ascending=False)
    print(f"peer set (>= ${PEER_FLOOR:,}): {len(peers)} | over lead floor: "
          f"{(peers.product_paid >= LEAD_FLOOR).sum()} | area ratio > {T['area_ratio']} and over floor: {len(leads)}")
    print(f"median product-to-area multiple: {peers.product_to_area.median():.2f}")
    save(leads, "skin_substitute_screen.csv",
         ["provider_id", "state", "provider_type", "product_paid", "patients", "product_sqcm",
          "max_area_sqcm", "product_to_area", "area_ratio_rank", "paid_per_patient_pct_nat",
          "n_flags", "flags_hit"])
    return df


# ---------------------------------------------------------------------------
def screen_labs() -> pd.DataFrame:
    banner("Clinical labs: tests per patient, CLIA volume, growth, panel uniformity")
    df = load("synthetic_lab_billing.csv")
    df["tests_per_patient"] = df.services / df.patients
    # Risk adjustment: payment per patient divided by average patient risk score
    df["risk_adj_paid_per_patient"] = df.paid / df.patients / df.avg_risk_score
    df["medicare_to_clia_volume"] = df.services / df.clia_reported_annual_volume
    df["growth"] = growth_multiple(df.paid, df.paid_prior_year)

    peers = df[df.paid >= PEER_FLOOR].copy()
    peers["tpp_pct"] = peer_percentile(peers, "tests_per_patient")
    peers["tpp_robust_z_state"] = peer_zscore(peers, "tests_per_patient", ["state"])
    peers["rapp_pct"] = peer_percentile(peers, "risk_adj_paid_per_patient")
    peers["tpp_x_median"] = ratio_to_median(peers, "tests_per_patient")

    scored = multi_measure_score(
        peers,
        {
            "tests_per_pt_top": peers.tpp_pct >= T["tests_per_pt_pct"],
            "risk_adj_pay_top": peers.rapp_pct >= T["top_pct"],
            "medicare_far_above_clia_volume": peers.medicare_to_clia_volume >= T["clia_volume_multiple"],
            "multi_fold_growth": peers.growth >= T["growth_multiple"],
            "pathogen_panels_dominant": peers.pathogen_panel_share_of_paid >= T["dominant_share"],
            "same_panel_most_pts": peers.top_panel_patient_share >= T["dominant_share"],
        },
    )
    scored["z_composite"] = capped_z_composite(scored[["tpp_robust_z_state"]])
    leads = scored[(scored.paid >= LEAD_FLOOR) & (scored.n_flags >= T["lab_min_flags"])]
    leads = leads.sort_values(["n_flags", "paid"], ascending=False)
    print(f"peer set: {len(peers)} | median tests/patient {peers.tests_per_patient.median():.2f} "
          f"| >= {T['lab_min_flags']} flags and over floor: {len(leads)}")
    save(leads, "lab_screen.csv",
         ["provider_id", "state", "paid", "patients", "tests_per_patient", "tpp_x_median",
          "tpp_robust_z_state", "medicare_to_clia_volume", "growth", "n_flags", "flags_hit"])
    return df


# ---------------------------------------------------------------------------
def screen_resp_panels() -> pd.DataFrame:
    banner("Medicaid respiratory panels: claim lines per patient-month")
    m = load("synthetic_medicaid_resp_panels.csv")
    m["lines_per_pm"] = per_patient_month(m.claim_lines, m.patients)
    prov = (
        m.groupby("provider_id")
        .agg(paid=("paid", "sum"), claim_lines=("claim_lines", "sum"),
             patient_months=("patients", "sum"),
             months_billed=("month", "nunique"),
             min_month_rate=("lines_per_pm", "min"),
             max_month_rate=("lines_per_pm", "max"))
        .reset_index()
    )
    prov["lines_per_pm"] = per_patient_month(prov.claim_lines, prov.patient_months)
    peers = prov[prov.paid >= PEER_FLOOR].copy()
    med = peers.lines_per_pm.median()
    peers["x_peer_median"] = ratio_to_median(peers, "lines_per_pm")
    peers["rank"] = peer_rank(peers, "lines_per_pm")
    peers["robust_z"] = peer_zscore(peers, "lines_per_pm")
    # Persistence check: a real outlier is high in (nearly) every month,
    # not just one flu-season spike.
    peers["sustained"] = peers.min_month_rate >= T["x_peer_median"] * med
    leads = peers[(peers.x_peer_median >= T["x_peer_median"]) & peers.sustained].sort_values("lines_per_pm", ascending=False)
    print(f"peer billers: {len(peers)} | peer median {med:.2f} lines per patient-month "
          f"| >= {T['x_peer_median']}x median in every month: {len(leads)}")
    save(leads, "resp_panel_screen.csv",
         ["provider_id", "paid", "claim_lines", "patient_months", "lines_per_pm", "x_peer_median",
          "rank", "robust_z", "min_month_rate", "max_month_rate", "months_billed"])
    return m


# ---------------------------------------------------------------------------
def screen_practitioner_time() -> pd.DataFrame:
    banner("Practitioner time: implied hours per calendar day")
    df = load("synthetic_practitioner_time.csv")
    df["hours_per_day"] = implied_hours_per_day(df.units, df.min_minutes_per_unit, days=366)
    df["units_pct_code"] = peer_percentile(df, "units", ["code"])
    df["units_x_code_median"] = ratio_to_median(df, "units", ["code"])
    for h in (T["hours_watch"], T["hours_flag"], 24):
        print(f"  > {h:>2} h/day: {(df.hours_per_day > h).sum()}")
    leads = df[df.hours_per_day > T["hours_flag"]].sort_values("hours_per_day", ascending=False)
    save(leads, "practitioner_time_screen.csv",
         ["provider_id", "state", "code", "units", "min_minutes_per_unit", "hours_per_day",
          "units_x_code_median", "units_pct_code", "paid"])
    return df


# ---------------------------------------------------------------------------
def screen_home_health() -> pd.DataFrame:
    banner("Home health: periods per patient, risk-adjusted pay, therapy mix")
    df = load("synthetic_home_health.csv")
    df["periods_per_bene"] = df.periods / df.beneficiaries
    df["pay_per_bene"] = df.paid / df.beneficiaries
    df["pay_per_risk"] = df.pay_per_bene / df.avg_risk_score
    peers = df[df.beneficiaries >= 30].copy()  # example minimum patient count
    peers["ppb_pct_nat"] = peer_percentile(peers, "periods_per_bene")
    peers["ppb_z_state"] = peer_zscore(peers, "periods_per_bene", ["state"])
    peers["ppr_z_state"] = peer_zscore(peers, "pay_per_risk", ["state"])
    # Low therapy is the anomalous direction here, so negate it before the composite.
    peers["low_therapy_z"] = -peer_zscore(peers, "therapy_minutes_per_period", ["state"])
    peers["composite"] = capped_z_composite(peers[["ppb_z_state", "ppr_z_state", "low_therapy_z"]])
    scored = multi_measure_score(
        peers,
        {
            "periods_per_bene_top_nat": peers.ppb_pct_nat >= T["top_pct"],
            "periods_per_bene_high_vs_state": peers.ppb_z_state >= T["state_z"],
            "pay_per_risk_high_vs_state": peers.ppr_z_state >= T["state_z"],
            "low_risk_heavy_use": (peers.avg_risk_score < T["low_risk_score"]) & (peers.ppb_pct_nat >= T["top_pct"]),
        },
    )
    leads = scored[(scored.paid >= LEAD_FLOOR) & (scored.n_flags >= T["hh_min_flags"])].sort_values("composite", ascending=False)
    print(f"agencies: {len(peers)} | >= {T['hh_min_flags']} flags and over floor: {len(leads)}")
    save(leads, "home_health_screen.csv",
         ["provider_id", "state", "paid", "beneficiaries", "periods_per_bene", "avg_risk_score",
          "pay_per_risk", "therapy_minutes_per_period", "composite", "n_flags", "flags_hit"])
    return df


# ---------------------------------------------------------------------------
def screen_nemt() -> pd.DataFrame:
    banner("NEMT: $ per claim line vs same-state, same-code peers")
    df = load("synthetic_nemt.csv")
    df["paid_per_line"] = df.paid / df.claim_lines
    df["trips_per_pm"] = per_patient_month(df.claim_lines, df.patient_months)
    df["x_state_median"] = ratio_to_median(df, "paid_per_line", ["state", "code"])
    df["x_nat_median"] = ratio_to_median(df, "paid_per_line", ["code"])
    # Dollars above what the same volume would cost at the state-median price
    state_med = df.groupby(["state", "code"]).paid_per_line.transform("median")
    df["excess_vs_state"] = df.paid - df.claim_lines * state_med
    scored = multi_measure_score(
        df,
        {
            "price_high_vs_state": df.x_state_median >= T["x_state_price"],
            "price_high_vs_national": df.x_nat_median >= T["x_national_price"],
            "high_trips_per_pm": df.trips_per_pm >= T["trips_per_pm"],
        },
    )
    leads = scored[scored.n_flags >= T["nemt_min_flags"]].sort_values("excess_vs_state", ascending=False)
    print(f"billers: {len(df)} | >= {T['nemt_min_flags']} flags: {len(leads)}")
    save(leads, "nemt_screen.csv",
         ["provider_id", "state", "code", "paid", "claim_lines", "paid_per_line", "x_state_median",
          "x_nat_median", "trips_per_pm", "excess_vs_state", "n_flags", "flags_hit"])
    return df


def main() -> None:
    np.seterr(all="ignore")
    screen_skin_substitutes()
    screen_labs()
    screen_resp_panels()
    screen_practitioner_time()
    screen_home_health()
    screen_nemt()
    print(f"\nResults written to {RESULTS.relative_to(ROOT)}/ (all SYNTHETIC)")


if __name__ == "__main__":
    main()

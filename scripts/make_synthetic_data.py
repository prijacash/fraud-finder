"""
make_synthetic_data.py - generate the SYNTHETIC sample data used by this repo.

*** ALL DATA PRODUCED HERE IS FAKE. ***
Provider IDs look like PROV-0001, states are placeholders (STATE_A ... STATE_F),
and every number is drawn from a random generator with a fixed seed. A handful
of rows are deliberately planted as outliers so the screens have something to
find. No row corresponds to any real provider, and the distributions are only
loosely shaped like public CMS / HHS files.

Run:  python scripts/make_synthetic_data.py
Writes CSVs to sample-data/.
"""

from pathlib import Path

import numpy as np
import pandas as pd

SEED = 20261129
OUT = Path(__file__).resolve().parents[1] / "sample-data"
STATES = ["STATE_A", "STATE_B", "STATE_C", "STATE_D", "STATE_E", "STATE_F"]
rng = np.random.default_rng(SEED)


def ids(prefix: str, n: int, start: int = 1) -> list[str]:
    return [f"{prefix}-{i:04d}" for i in range(start, start + n)]


def lognormal(median: float, sigma: float, n: int) -> np.ndarray:
    return rng.lognormal(np.log(median), sigma, n)


# ---------------------------------------------------------------------------
# 1. Skin substitutes: product sq cm vs application-code area
# ---------------------------------------------------------------------------
def skin_substitutes(n: int = 400) -> pd.DataFrame:
    df = pd.DataFrame({"provider_id": ids("PROV", n, 1)})
    df["state"] = rng.choice(STATES, n)
    df["provider_type"] = rng.choice(
        ["Podiatry", "General Surgery", "Nurse Practitioner", "Physician Assistant", "Family Practice"],
        n, p=[0.35, 0.2, 0.2, 0.1, 0.15],
    )
    df["patients"] = rng.integers(12, 220, n)
    # Each patient gets several applications; small-wound codes dominate.
    apps_per_patient = lognormal(4.0, 0.4, n)
    first_small = np.round(df["patients"] * apps_per_patient * 0.85).astype(int)
    df["cpt_15271"] = first_small
    df["cpt_15272"] = np.round(first_small * rng.uniform(0.1, 0.6, n)).astype(int)
    df["cpt_15275"] = np.round(df["patients"] * rng.uniform(0, 0.4, n)).astype(int)
    df["cpt_15276"] = 0
    df["cpt_15273"] = np.round(df["patients"] * rng.uniform(0, 0.3, n)).astype(int)
    df["cpt_15274"] = np.round(df["cpt_15273"] * rng.uniform(0, 1.5, n)).astype(int)
    df["cpt_15277"] = 0
    df["cpt_15278"] = 0
    max_area = 25 * (df.cpt_15271 + df.cpt_15272 + df.cpt_15275) + 100 * (df.cpt_15273 + df.cpt_15274)
    # Normal practice: product roughly matches area (0.6x - 1.2x).
    usage = rng.uniform(0.6, 1.2, n)
    # Planted anomalies: product far beyond the area the applications allow.
    planted = rng.choice(n, 14, replace=False)
    usage[planted] = rng.uniform(1.8, 4.5, len(planted))
    df["product_sqcm"] = np.round(max_area * usage).astype(int)
    price = lognormal(120.0, 0.35, n)  # $ per sq cm
    df["product_paid"] = np.round(df.product_sqcm * price, 2)
    df["total_medicare_paid"] = np.round(df.product_paid * rng.uniform(1.03, 1.6, n), 2)
    growth = rng.uniform(0.8, 1.4, n)
    onset = rng.choice(n, 25, replace=False)  # sudden starters
    growth[onset] = rng.uniform(8, 40, len(onset))
    df["product_paid_prior_year"] = np.round(df.product_paid / growth, 2)
    df["is_synthetic"] = True
    return df


# ---------------------------------------------------------------------------
# 2. Clinical labs: tests per patient, CLIA volume, growth, panel uniformity
# ---------------------------------------------------------------------------
def labs(n: int = 300) -> pd.DataFrame:
    df = pd.DataFrame({"provider_id": ids("PROV", n, 1001)})
    df["state"] = rng.choice(STATES, n)
    df["patients"] = np.round(lognormal(2500, 0.9, n)).astype(int) + 50
    tpp = lognormal(6.0, 0.35, n)
    planted = rng.choice(n, 10, replace=False)
    tpp[planted] = rng.uniform(18, 45, len(planted))
    df["services"] = np.round(df.patients * tpp).astype(int)
    df["paid"] = np.round(df.services * lognormal(38.0, 0.3, n), 2)
    df["avg_risk_score"] = np.round(rng.uniform(0.9, 2.2, n), 3)
    # CLIA certificate: self-reported annual test volume. Normal labs report
    # comfortably more than their Medicare volume.
    clia_ratio = rng.uniform(0.05, 0.9, n)
    clia_ratio[planted[:6]] = rng.uniform(6, 30, 6)
    df["clia_reported_annual_volume"] = np.round(df.services / clia_ratio).astype(int)
    df["pathogen_panel_share_of_paid"] = np.round(rng.uniform(0.05, 0.6, n), 3)
    df.loc[planted, "pathogen_panel_share_of_paid"] = np.round(rng.uniform(0.9, 0.995, len(planted)), 3)
    # share of patients receiving the lab's single most common panel
    df["top_panel_patient_share"] = np.round(rng.uniform(0.15, 0.6, n), 3)
    df.loc[planted[3:9], "top_panel_patient_share"] = np.round(rng.uniform(0.9, 0.99, 6), 3)
    growth = rng.uniform(0.7, 1.5, n)
    growth[planted[::2]] = rng.uniform(5, 12, len(planted[::2]))
    df["paid_prior_year"] = np.round(df.paid / growth, 2)
    df["is_synthetic"] = True
    return df


# ---------------------------------------------------------------------------
# 3. Medicaid respiratory multiplex panels: provider x month
# ---------------------------------------------------------------------------
def resp_panels(n: int = 120) -> pd.DataFrame:
    months = pd.period_range("2024-01", "2024-12", freq="M").astype(str)
    rows = []
    base_rate = lognormal(1.05, 0.12, n)
    planted = rng.choice(n, 5, replace=False)
    base_rate[planted] = rng.uniform(2.6, 4.2, len(planted))
    size = np.round(lognormal(900, 0.8, n)).astype(int) + 30
    for i, pid in enumerate(ids("PROV", n, 2001)):
        season = 1 + 0.6 * np.cos(np.arange(12) / 12 * 2 * np.pi)  # winter peak
        pts = np.maximum(5, np.round(size[i] * season * rng.uniform(0.8, 1.2, 12))).astype(int)
        rate = np.clip(base_rate[i] * rng.uniform(0.9, 1.1, 12), 1.0, None)
        lines = np.round(pts * rate).astype(int)
        price = rng.uniform(120, 160)
        for m, p, l in zip(months, pts, lines):
            rows.append((pid, m, p, l, round(l * price, 2)))
    df = pd.DataFrame(rows, columns=["provider_id", "month", "patients", "claim_lines", "paid"])
    df["is_synthetic"] = True
    return df


# ---------------------------------------------------------------------------
# 4. Practitioner time codes (units billed under one individual)
# ---------------------------------------------------------------------------
TIME_CODES = {  # code: (description, minimum minutes per unit)
    "99091": ("Remote monitoring data review, practitioner time", 30),
    "90837": ("Psychotherapy, 60 min", 53),
    "97110": ("Therapeutic exercise, per 15 min", 8),
}


def practitioner_time(n: int = 250) -> pd.DataFrame:
    rows = []
    for pid in ids("PROV", n, 3001):
        st = rng.choice(STATES)
        code = rng.choice(list(TIME_CODES), p=[0.3, 0.35, 0.35])
        typical_units = {"99091": 150, "90837": 700, "97110": 2500}[code]
        units = int(lognormal(typical_units, 0.7, 1)[0])
        rows.append([pid, st, code, units])
    df = pd.DataFrame(rows, columns=["provider_id", "state", "code", "units"])
    planted = rng.choice(len(df), 6, replace=False)
    df.loc[planted, "units"] = (df.loc[planted, "units"] * rng.uniform(8, 25, 6)).astype(int)
    price = df.code.map({"99091": 45.0, "90837": 140.0, "97110": 30.0})
    df["paid"] = np.round(df.units * price, 2)
    df["min_minutes_per_unit"] = df.code.map({k: v[1] for k, v in TIME_CODES.items()})
    df["is_synthetic"] = True
    return df


# ---------------------------------------------------------------------------
# 5. Home health agencies (periods per patient, risk-adjusted pay)
# ---------------------------------------------------------------------------
def home_health(n: int = 350) -> pd.DataFrame:
    df = pd.DataFrame({"provider_id": ids("PROV", n, 4001)})
    df["state"] = rng.choice(STATES, n)
    df["beneficiaries"] = np.round(lognormal(300, 0.8, n)).astype(int) + 30
    ppp = lognormal(2.4, 0.25, n)
    risk = rng.uniform(0.9, 2.4, n)
    planted = rng.choice(n, 8, replace=False)
    ppp[planted] = rng.uniform(5.5, 8.5, len(planted))
    risk[planted] = rng.uniform(0.9, 1.3, len(planted))  # heavy use, low acuity
    df["periods"] = np.round(df.beneficiaries * ppp).astype(int)
    df["avg_risk_score"] = np.round(risk, 3)
    df["paid"] = np.round(df.periods * rng.uniform(1800, 2300, n), 2)
    df["nurse_visits_per_period"] = np.round(rng.uniform(3, 7, n), 2)
    df["therapy_minutes_per_period"] = np.round(rng.uniform(60, 160, n), 1)
    df.loc[planted, "therapy_minutes_per_period"] = np.round(rng.uniform(5, 20, len(planted)), 1)
    df["is_synthetic"] = True
    return df


# ---------------------------------------------------------------------------
# 6. NEMT (non-emergency medical transportation): $ per claim line vs state
# ---------------------------------------------------------------------------
def nemt(n: int = 300) -> pd.DataFrame:
    df = pd.DataFrame({"provider_id": ids("PROV", n, 5001)})
    df["state"] = rng.choice(STATES, n)
    df["code"] = rng.choice(["NEMT_TRIP_A", "NEMT_TRIP_B"], n)
    state_price = {s: p for s, p in zip(STATES, rng.uniform(25, 70, len(STATES)))}
    price = df.state.map(state_price) * rng.uniform(0.8, 1.25, n)
    planted = rng.choice(n, 6, replace=False)
    price[planted] *= rng.uniform(5, 11, len(planted))
    df["patient_months"] = np.round(lognormal(1500, 0.9, n)).astype(int) + 20
    tppm = lognormal(6, 0.35, n)
    df["claim_lines"] = np.round(df.patient_months * tppm).astype(int)
    df["paid"] = np.round(df.claim_lines * price, 2)
    df["is_synthetic"] = True
    return df


def main() -> None:
    OUT.mkdir(exist_ok=True)
    files = {
        "synthetic_skin_substitutes.csv": skin_substitutes(),
        "synthetic_lab_billing.csv": labs(),
        "synthetic_medicaid_resp_panels.csv": resp_panels(),
        "synthetic_practitioner_time.csv": practitioner_time(),
        "synthetic_home_health.csv": home_health(),
        "synthetic_nemt.csv": nemt(),
    }
    for name, df in files.items():
        df.to_csv(OUT / name, index=False)
        print(f"wrote sample-data/{name}: {len(df):,} rows (SYNTHETIC)")


if __name__ == "__main__":
    main()

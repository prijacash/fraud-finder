"""
ff_metrics.py - reusable peer-comparison metrics for billing-anomaly screening.

Every function here is generic: it takes a pandas DataFrame of provider-level
(or provider x code) rows and returns new columns. Nothing in this module knows
about any real provider. In this repo the functions are only ever run against
the SYNTHETIC files in sample-data/.

Design principles used throughout the project:
  * Compare like with like. Every metric is computed against a peer group
    (same code family, same state, same provider type, same dollar tier).
  * Prefer robust statistics (median, MAD, percentiles) over mean/std, because
    billing distributions are extremely right-skewed.
  * A single extreme metric is never enough. Leads are ranked on how many
    independent measures are extreme at once (see `multi_measure_score`).
"""

from __future__ import annotations

import numpy as np
import pandas as pd

# 1.4826 rescales the median absolute deviation so it estimates the standard
# deviation of a normal distribution. This makes robust z-scores comparable to
# ordinary z-scores.
MAD_SCALE = 1.4826


# ---------------------------------------------------------------------------
# Peer statistics
# ---------------------------------------------------------------------------
def _group(df: pd.DataFrame, peer_cols: list[str] | None):
    """Return a groupby object, or a single pseudo-group when no peer columns."""
    if not peer_cols:
        return df.assign(_all=1).groupby("_all")
    return df.groupby(peer_cols)


def peer_zscore(
    df: pd.DataFrame,
    value_col: str,
    peer_cols: list[str] | None = None,
    robust: bool = True,
    min_peers: int = 5,
) -> pd.Series:
    """Z-score of `value_col` within its peer group.

    robust=True  -> (x - median) / (1.4826 * MAD)   (default; resists outliers)
    robust=False -> (x - mean) / std

    Groups with fewer than `min_peers` members return NaN, because a z-score
    against two or three peers is not meaningful.
    """
    g = _group(df, peer_cols)[value_col]
    n = g.transform("count")
    if robust:
        center = g.transform("median")
        mad = g.transform(lambda s: (s - s.median()).abs().median())
        scale = MAD_SCALE * mad
    else:
        center = g.transform("mean")
        scale = g.transform("std")
    z = (df[value_col] - center) / scale.replace(0, np.nan)
    return z.where(n >= min_peers)


def peer_percentile(
    df: pd.DataFrame, value_col: str, peer_cols: list[str] | None = None
) -> pd.Series:
    """Percentile rank (0-1) of `value_col` within its peer group.

    0.99 means the provider is higher than 99% of its peers.
    """
    return _group(df, peer_cols)[value_col].rank(pct=True, method="average")


def peer_rank(
    df: pd.DataFrame, value_col: str, peer_cols: list[str] | None = None
) -> pd.Series:
    """1-based rank (1 = highest) within the peer group, e.g. '3rd of 98'."""
    return _group(df, peer_cols)[value_col].rank(ascending=False, method="min")


def ratio_to_median(
    df: pd.DataFrame, value_col: str, peer_cols: list[str] | None = None
) -> pd.Series:
    """Value divided by the peer-group median (2.0 = twice the typical peer)."""
    med = _group(df, peer_cols)[value_col].transform("median")
    return df[value_col] / med.replace(0, np.nan)


# ---------------------------------------------------------------------------
# Rate metrics
# ---------------------------------------------------------------------------
def per_patient_month(claim_lines, patient_months):
    """Claim lines (or services) per patient-month.

    Many public Medicaid files are aggregated to provider x code x month with a
    count of distinct patients. Summing those monthly patient counts gives
    patient-months; dividing lines by patient-months gives a frequency that can
    be compared across providers of very different size.
    """
    pm = pd.Series(patient_months, dtype="float64").replace(0, np.nan)
    return pd.Series(claim_lines, dtype="float64") / pm


def implied_hours_per_day(units, minutes_per_unit, days: int = 366):
    """Hours per calendar day implied by time-based billing codes.

    units * minimum minutes per unit / 60 / days in the year.
    2024 had 366 days. Using every calendar day (weekends and holidays
    included) is deliberately generous to the provider: real working days are
    fewer, so real hours per working day would be higher.
    """
    units = pd.Series(units, dtype="float64")
    minutes = pd.Series(minutes_per_unit, dtype="float64")
    return units * minutes / 60.0 / days


def max_area_from_application_codes(counts: pd.DataFrame) -> pd.Series:
    """Largest wound area (sq cm) that the skin-substitute application codes allow.

    CPT 15271/15272/15275/15276 each cover up to 25 sq cm;
    CPT 15273/15274/15277/15278 each cover up to 100 sq cm.
    Missing columns are treated as zero.
    """
    small = ["15271", "15272", "15275", "15276"]
    large = ["15273", "15274", "15277", "15278"]
    c = counts.reindex(columns=small + large, fill_value=0).fillna(0)
    return 25 * c[small].sum(axis=1) + 100 * c[large].sum(axis=1)


def product_to_area_multiple(product_sqcm, max_area_sqcm):
    """Product billed (sq cm) / maximum area the application codes support.

    > 1.0 means more product was billed than the applications could cover.
    Some excess is expected (discarded product, rounding to sheet sizes), so
    a screen should flag only values with a clear margin above 1.0.
    """
    area = pd.Series(max_area_sqcm, dtype="float64").replace(0, np.nan)
    return pd.Series(product_sqcm, dtype="float64") / area


def growth_multiple(current, prior, floor: float = 100_000.0):
    """Year-over-year growth with a floor on the prior year.

    The floor stops a provider that went from $1,000 to $50,000 from showing
    a meaningless 50x jump.
    """
    prior = pd.Series(prior, dtype="float64").fillna(0).clip(lower=floor)
    return pd.Series(current, dtype="float64") / prior


# ---------------------------------------------------------------------------
# Combining measures
# ---------------------------------------------------------------------------
def multi_measure_score(
    df: pd.DataFrame, flags: dict[str, pd.Series]
) -> pd.DataFrame:
    """Count how many independent outlier flags each row trips.

    `flags` maps a short flag name to a boolean Series aligned with `df`.
    Returns `df` with one 0/1 column per flag, a `n_flags` total and a
    `flags_hit` text column listing the names, which is handy for review.
    """
    out = df.copy()
    names = []
    for name, s in flags.items():
        col = f"flag_{name}"
        out[col] = s.fillna(False).astype(int)
        names.append(name)
    flag_cols = [f"flag_{n}" for n in names]
    out["n_flags"] = out[flag_cols].sum(axis=1)
    out["flags_hit"] = out[flag_cols].apply(
        lambda r: ";".join(n for n, v in zip(names, r) if v), axis=1
    )
    return out


def capped_z_composite(z_frame: pd.DataFrame, cap: float = 4.0) -> pd.Series:
    """Sum of positive z-scores, each capped at `cap`.

    Capping stops one absurd metric from dominating the ranking; only the
    'too high' direction counts, so being unusually low never adds points.
    For metrics where LOW is the anomalous direction, pass the negated z-score.
    """
    return z_frame.clip(lower=0, upper=cap).sum(axis=1, min_count=1)

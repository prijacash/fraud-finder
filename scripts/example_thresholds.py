"""
example_thresholds.py - ILLUSTRATIVE parameters for the synthetic demo.

*** These are EXAMPLE VALUES chosen to make the synthetic data produce a
readable result. They are NOT the cutoffs used in the real project. ***

The methodology docs describe the real thresholds only in general terms
("well above the peer median", "a high dollar floor"). Change these freely to
see how the screens respond.
"""

EXAMPLE = {
    # dollar floors, sized for the small synthetic files
    "lead_floor": 1_500_000,          # minimum $ for a row to be listed as a lead
    "peer_floor": 250_000,            # minimum $ to be part of the peer set
    "growth_prior_floor": 50_000,     # minimum prior-year $ used in growth ratios

    # skin substitutes
    "area_ratio": 2.0,                # product sq cm / max application area
    "top_pct": 0.85,                  # "near the top of the peer distribution"
    "dominant_share": 0.85,           # "almost all of" a total

    # labs
    "tests_per_pt_pct": 0.90,
    "clia_volume_multiple": 4.0,      # Medicare services / CLIA-reported volume
    "growth_multiple": 4.0,
    "lab_min_flags": 3,

    # respiratory panels
    "x_peer_median": 2.0,             # rate vs peer median, every month

    # practitioner time
    "hours_watch": 10.0,              # implied hours per calendar day
    "hours_flag": 20.0,

    # home health
    "state_z": 2.0,
    "low_risk_score": 1.3,
    "hh_min_flags": 3,

    # NEMT
    "x_state_price": 2.5,
    "x_national_price": 3.5,
    "trips_per_pm": 12.0,
    "nemt_min_flags": 2,
}

# 5. Hospice and home health

**Tips from this family:** 4 · **Billing flagged for review:** $32.8M (Medicare)

## Signal
- **Hospice:** very long average stays with very few visits per day, a pattern consistent with
  enrolling patients who are not terminally ill and providing little care.
- **Home health:** many 30-day payment periods per patient for low-acuity patients, with little
  of the therapy that their diagnoses would call for. A second signal was **networks**: several
  agencies sharing an owner, an address or a suite, billing in sequence or in parallel.

## Data source
- CMS Post-Acute Care & Hospice by Provider (PAC PUF), CY2022-2024
- CMS Hospice and Home Health Agency Enrollments (quarterly snapshots 2024-2026) and HHA All
  Owners files
- Hospice and Home Health Care Compare (quality and spending measures)

## Metrics
```
Hospice:      days_per_bene   = service days ÷ beneficiaries
              visits_per_day  = (nursing + aide visits) ÷ service days
              pay_per_bene, growth vs prior year
Home health:  periods_per_bene = payment periods ÷ beneficiaries
              pay_per_risk     = (paid ÷ beneficiaries) ÷ average HCC risk score
              nurse visits per period, therapy minutes per period
              outlier-payment share, LUPA rate
              low-risk-heavy-use = low risk score AND high periods per beneficiary
```

## Peer comparison
- National percentiles **and** state z-scores (agencies above a minimum patient count)
- Regional peers where practice norms differ (some regions have long-stay norms for everyone)
- Diagnosis-matched peers: for example agencies with a musculoskeletal-heavy case mix compared on
  therapy minutes per period with other MSK-heavy agencies
- Composite: sum of positive, capped state z-scores

## Thresholds
- Hospice: days per beneficiary near the top nationally **and** well above state peers (state
  z-score) **and** visits per day near the bottom
- Home health: periods per beneficiary near the top nationally **and** well above state peers
  **and** pay per unit of risk well above state peers
- Networks: agencies linked through the owners file or the same suite, with combined billing
  above a high dollar floor and the same outlier profile

## Innocent explanations checked
- **Dementia and assisted-living populations** legitimately have long hospice stays.
- **Regional norms:** where the whole region looks the same, an agency is not tipped.
- **Changes of ownership, MAC changes and voluntary closures** explain many enrollment exits.
- **Management companies** can explain a shared address or official.
- **Agencies already terminated** from enrollment were skipped (many top outliers already were).

## Limitations
- No patient-level data, so live-discharge and re-admission cycles cannot be traced.
- Owner files are snapshots; ownership timing may not line up with billing years.
- Large legitimate chains can look like networks; network leads needed specific facts beyond
  co-ownership.

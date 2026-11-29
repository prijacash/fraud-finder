# 2. Clinical lab bundling and tests per patient

**Tips from this family:** 17 · **Billing flagged for review:** $316.6M (Medicare)

## Signal
Independent labs that run the **same large panel on nearly every patient**, bill **many more
units per patient than peers**, or report **far more Medicare tests than their own CLIA certificate
says they perform** in a year. Pathogen PCR panels (for example 87798 "infectious agent, not
otherwise specified" stacked many times per specimen) were the main pattern.

## Data source
- CMS Physician & Other Practitioners by Provider and Service / by Provider, CY2022-2024
  (provider type = Clinical Laboratory)
- CMS CLIA Provider of Services file (Form 116 self-reported annual test volume, certificate type,
  termination code), matched to NPIs by normalized name + ZIP
- NPPES, CMS enrollment and revocation files, OIG LEIE

## Metric
```
tests_per_patient        = services ÷ beneficiaries                 (overall and per code)
risk_adj_pay_per_patient = (paid ÷ beneficiaries) ÷ avg HCC risk score
medicare_to_clia_ratio   = Medicare services ÷ CLIA-reported annual test volume
pathogen_share           = pathogen-panel paid ÷ total paid
panel_uniformity         = share of patients who received the lab's most common code
growth                   = paid(year) ÷ max(paid(prior year), a minimum prior-year amount)
```

## Peer comparison
Organization clinical labs above a peer-set dollar floor in Medicare pay, ranked
nationally and within state. Code-level comparisons (for example units of 87798 per patient) used
all billers of that code.

## Thresholds (any two or more, plus a high dollar floor)
- Tests or units per patient near the top of the peer distribution nationally or in-state
- Medicare services far above the lab's own CLIA-reported annual volume
- A multi-fold jump year over year, or a large first full billing year
- Pathogen panels making up almost all of the lab's pay
- One panel billed to almost every patient (a "uniform kit")

## Innocent explanations checked
- **National reference labs, hospital and academic labs** were excluded up front by name.
- **Genomics and liquid-biopsy labs** have high per-test prices for legitimate reasons and were
  dropped when that was their business.
- **CLIA volume is self-reported** and often stale. Where a later CLIA file corrected the volume
  upward, the volume flag was dropped.
- **Nursing-home or outbreak testing** can produce legitimate repeat testing. Patient age, dual
  eligibility and seasonality were reviewed.
- **Corporate reorganizations** can produce a new NPI at the same address (see [08](08-lab-successor-shells.md)).

## Limitations
- Units per claim are not visible, only totals per code per year.
- Ordering physicians are not in the public file, so referral patterns cannot be tested.
- Name + ZIP matching between CMS and CLIA can miss or mismatch; matches were checked by hand from
  the official records before use.

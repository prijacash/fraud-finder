# 1. Skin substitutes: product-to-wound-area ratio

**Tips from this family:** 22 · **Billing flagged for review:** $510.4M (Medicare)

## Signal
Skin substitutes (cellular and tissue-based products, HCPCS Q4100-Q4999) are billed **per square
centimeter of product**. Applying them is billed with separate CPT codes (15271-15278) that are
defined by **wound surface area**. So the claims carry two independent measurements of the same
wound. If a provider bills far more product than the application codes say the wounds could hold,
the two numbers disagree. Skin substitutes were the fastest-growing Part B spending category in
2023-2025, which made them a priority.

## Data source
- CMS Medicare Physician & Other Practitioners by Provider and Service, CY2022-CY2024
  (Q-code rows for product, 1527x rows for applications)
- CMS by Provider file (total paid, beneficiaries, average risk score)
- NPPES (enumeration date, specialty)

## Metric
```
max_area_sqcm   = 25 × (15271 + 15272 + 15275 + 15276)       # each unit ≤ 25 sq cm
                + 100 × (15273 + 15274 + 15277 + 15278)      # each unit ≤ 100 sq cm
product_to_area = Q-code units (sq cm) ÷ max_area_sqcm
```
`max_area_sqcm` is an **upper bound**: it assumes every application unit was used to its full
size. That makes the ratio conservative.

Supporting measures:

| Code | Measure | Flag |
|---|---|---|
| E1 | Onset: prior two years of product pay both small | Sudden start |
| E2 | Product $ per patient | Near the top of the peer distribution nationally **and** in-state |
| E3 | Product sq cm per patient | Near the top of the peer distribution |
| E4 | Product share of total Medicare pay | Almost all of the practice's Medicare pay |
| E5 | One product's share of product pay | Almost all product pay in a single product |
| E6 | Product-to-area multiple | Well above 1.0, with margin for allowed waste |
| E7 | Specialty | Non-wound specialty or NP/PA (context only) |
| E8 | New NPI | Recently enumerated |

A risk-adjusted version (product $ per patient ÷ average HCC risk score) was also ranked.

## Peer comparison
All skin-substitute billers above a peer-set dollar floor in 2024, ranked nationally and within
state, and also within specialty (for example podiatrists against podiatrists). Product pay per
patient is extremely right-skewed, so ranks and percentiles were used rather than means.

## Thresholds
- 2024 product pay above a high dollar floor
- Product-to-area multiple well above 1.0 (the typical biller sits near 1.0), **or** extreme
  risk-adjusted $/patient together with onset or specialty signals
- The number of flags tripped (out of 8) was used to rank the build order

Funnel: all billers with public Q-code rows → those above the dollar floor → removal of revoked,
charged and excluded providers → those with an elevated product-to-area multiple → manual review.

## Innocent explanations checked
- **Large-wound practices** (burn, surgical, limb-salvage programs) legitimately use a lot of product.
  The ratio handles this, because big wounds also produce big application codes.
- **Discarded product (JW modifier):** some waste is billable. That is why the threshold leaves a margin above 1.0.
- **Suppressed rows:** hidden add-on application codes could lower the ratio. Every packet stated
  the suppressed-dollar gap and the worst-case ratio if all hidden rows were application codes.
- **Reassignment:** the provider may bill under a group; reassignments were checked.
- **Clinical trials and mobile wound programs:** checked from public profiles where available.

## Limitations
- Annual aggregates only. The data cannot tie a product unit to a specific wound or date.
- Providers with a ratio ≤ 1 but extreme spend were usually left on the watch list. The ratio is
  the strongest single fact, and without it the case rests on volume alone.
- Payment policy for these products changed after 2024, so the pattern may not persist.

# 6. Durable medical equipment (DME)

**Tips from this family:** 2 · **Billing flagged for review:** $23.0M (Medicare)

## Signal
Short-lived, high-volume suppliers that ramp from almost nothing to millions in one year, bill a
**uniform kit** (for example two knee braces plus a back brace) to most patients, bill near-
bilateral rates on every major code, attach add-on codes at the same rate, and often leave Medicare
enrollment soon after. This is a classic pattern for telemarketing-driven brace billing.

## Data source
- CMS Medicare DMEPOS by Supplier and by Supplier and Service, CY2022-2024
- CMS Medicare Fee-For-Service Public Provider Enrollment (multiple quarterly extracts)
- NPPES (enumeration date, phone, address)

## Metrics
```
growth                 = paid(2024) ÷ max(paid(2023), floor)
family_share           = paid in one product family (for example orthotic braces) ÷ total paid
services_per_patient   = per code (≈ 2.0 means bilateral on nearly every patient)
add_on_rate            = add-on code patients ÷ base code patients
kit_uniformity         = share of patients receiving each code in the top kit
custom_fit_share       = custom-fitted codes ÷ all brace codes
charge_to_allowed      = submitted charges ÷ allowed amount
```

## Peer comparison
Organization DME suppliers above a peer-set dollar floor, national percentiles; local
peers for shared-address clustering; national HCPCS benchmarks for per-code rates.

## Thresholds
- Above a high dollar floor in the year
- A multi-fold jump in billing (or a large first meaningful year), **and**
- Almost all pay in one product family, **and**
- At least one implausibility fact: a uniform kit billed to most patients, near-bilateral rates on every
  major code, add-on volume matching base volume, or rotation of billing across co-located NPIs

## Innocent explanations checked
- **National chains, pharmacies and manufacturer-direct suppliers** were excluded by name.
- **Legitimate growth** of an orthotics shop: per-patient pay was checked, and growth alone was
  never enough.
- **Custom-fit codes** can be legitimate if a fitting occurred.
- **Mail-order fulfillment** can explain large, uniform volume.
- **Shared answering services or billing offices** can explain a shared phone.

## Limitations
- No referring-physician or patient overlap in public data.
- Address clusters can be ordinary multi-tenant buildings.
- Ownership is not public for most suppliers, so "rotating front" patterns stayed on the watch list
  unless enrollment or registry records showed a link.

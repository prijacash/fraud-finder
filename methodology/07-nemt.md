# 7. Non-emergency medical transportation (NEMT)

**Tips from this family:** 2 · **Billing flagged for review:** $20.0M (Medicaid)

## Signal
Transportation providers paid **many times more per trip** than every other provider billing the
same code in the same state, sustained over several years. Without mileage codes to explain the
difference, the price per trip is hard to explain.

## Data source
- HHS Medicaid Provider Spending (billing NPI × HCPCS × month; patients, claim lines, paid)
- NPPES (state, taxonomy, enumeration date)
- State Medicaid enrolled-provider lists and fee schedules
- A state auditor's report on transportation mileage overbilling, used to recognize (and skip)
  a pattern the state already knew about

## Metrics
```
paid_per_line    = paid ÷ claim lines                       (per code)
x_state_median   = paid_per_line ÷ median for the same state and code
x_nat_median     = paid_per_line ÷ national median for the code
trips_per_pm     = claim lines ÷ patient-months
excess_vs_state  = paid − claim lines × state-median price
growth           = paid ÷ max(prior paid, a minimum prior-year amount)
```

## Peer comparison
Billers of the same HCPCS code in the same state, above a small minimum on that code. Brokers,
ambulance companies, government agencies and hospital transport were excluded from the screen.

## Thresholds
Flags: price well above the same-state median; price well above the national median; unusually
high trips per patient-month; multi-fold growth. A lead needed price flags sustained across years,
billing above a high dollar floor over the period, and
supporting facts such as no mileage billed, or absence from the state's enrolled-provider list.

## Innocent explanations checked
- **Brokers and transport coordinators** bill bundled or monthly lines that are not comparable, so
  they were excluded.
- **Wheelchair/stretcher mix** and rural distances raise legitimate prices, so codes and states
  were kept separate.
- **State-specific code use** (one code meaning different things in different states).
- **Patterns already under state audit** were skipped, not re-reported.

## Limitations
- **No units or miles** in the Medicaid file, so miles per trip cannot be computed.
- Claim lines are not trips; a line may bundle several legs.
- Per-line prices are confounded by state fee schedules, which is why peers are same-state only.

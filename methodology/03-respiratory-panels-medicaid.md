# 3. Respiratory-panel repeat testing per patient-month (Medicaid)

**Tips from this family:** 1 · **Billing flagged for review:** $37.1M (Medicaid)

## Signal
Multiplex respiratory panels (COVID-19 / influenza / RSV, for example CPT 87636, 87637) are
diagnostic tests for a symptomatic patient. A patient might reasonably get one, occasionally two,
in a month. A lab whose patients average **three or four panels every month, all year**, is
billing at a frequency that is hard to explain clinically.

## Data source
HHS Medicaid Provider Spending (opendata.hhs.gov): billing NPI × servicing NPI × HCPCS × month,
with distinct patients, claim lines and amount paid, 2018-2024. The production screen loaded the
full file (~238M rows) into DuckDB.

## Metric
```
patient_months = Σ over months of (distinct patients that month)
lines_per_pm   = Σ claim lines ÷ patient_months
```
Computed per biller per year, and per month to check that the rate is persistent and not a single
seasonal spike. Codes included: 87631-87633, 87636, 87637, 0202U, 0223U, 0225U, 0240U, 0241U.

## Peer comparison
All billers above a peer-set dollar floor for these codes in the year. The typical peer is close
to one panel per patient-month. Each biller was ranked by rate and by dollars, and the Medicare side
(tests per beneficiary for the same codes) was used as a second, independent dataset.

## Thresholds
- Above a high dollar floor in the year
- Well above the peer median, sustained in nearly every month (not a single flu-season spike)
- Corroboration from a second source, such as the Medicare by-provider file showing the same
  pattern

## Innocent explanations checked
- **Serial testing in congregate settings** (group homes, nursing facilities) during outbreaks.
  This was disclosed in the tip as a possible explanation.
- **Public-health testing contracts** billed through Medicaid.
- **Pharmacy-partner or school testing programs** that test the same people repeatedly.

## Limitations
- The file has **no state** field (state comes from NPPES), **no units** and **no day-level dates**.
- Lines are not units. A claim line may carry more than one unit, so the rate is a lower bound on
  tests, but price per line varies by state.
- Covers 2018-2024 only.

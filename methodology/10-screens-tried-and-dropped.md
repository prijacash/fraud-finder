# 10. Screens tried and dropped, and why

Knowing when to stop is part of the method. These screens were built or scoped and then dropped
or parked, usually because the public data could not support a test that would hold up.

| Screen | What was tried | Why it was dropped |
|---|---|---|
| **PPP loans** (SBA FOIA, 11.5M loans, $796.8B) | Amount per reported job; entities registered after the Feb 15, 2020 eligibility cutoff (joined to four state business registries); "address rings" of many borrowers at one address | Most hits had ordinary explanations: successor entities re-registered after a loan, registered-agent and virtual-office addresses, or registry coverage gaps (one large state's download was incomplete). It is pandemic-era data that federal agencies have already worked extensively, and there is no peer benchmark comparable to medical billing. No lead met the bar. |
| **Daycare subsidies** (state child-care licenses + PPP + federal award data) | PPP dollars per licensed slot; shared addresses and phones; licensees on probation or closed | The per-provider subsidy payments (vouchers, food program reimbursements) are **not public**, and federal child-care funds go to states with no provider-level sub-awards. The biggest PPP-per-slot outliers were multi-site organizations, which is a data artifact. Citation data sat behind a JavaScript-only site. |
| **Mental health, physical therapy and dialysis** | Impossible-hours test on psychotherapy, psych testing and PT units; dialysis patient-years per station | No psychotherapy, testing or PT biller came near the dollar floor, so even extreme hours were small dollars. Dialysis facility files have stations and patients but **no dollars**. |
| **Medicare Part D pharmacies** | Pharmacy-level drug payment outliers | **No public pharmacy-level Part D payment data exists.** CMS publishes Part D by prescriber, not by dispensing pharmacy. |
| **Medicaid ABA (autism therapy)** | $ and lines per patient-month vs state peers, growth, supervision-code share | No units or hours in the Medicaid file, so no impossible-hours test. The top outliers were already under state audit or public investigation, and the rest were only modestly above peers. |
| **General impossible hours** | All personally performed timed codes, all specialties | Dozens of practitioners showed implausible daily hours, but all were far below the dollar floor. Kept only the remote-monitoring extension ([04](04-practitioner-time-and-rpm.md)). |
| **Ambulance** | Trips per beneficiary, miles per trip | The strongest outliers matched legitimate repetitive dialysis transport, or were already in bankruptcy. |
| **Adult day health** | Licensed capacity vs participants | The licensed-capacity field was zero for every center, and per-center payments run through managed care and are not public. |
| **Veteran-owned set-aside contracts** | Large set-aside recipients vs the SBA certification search | Uncertified recipients were mostly joint ventures with certified partners, or pre-certification awards. That is a strong innocent explanation, and ownership documents are not public. |
| **Homeless-services grants** | Young or linked nonprofits receiving large grants | Funds went to governments and long-established nonprofits. No candidates. |
| **Lab urine PCR panels** | Lines and $ per patient-month | Units are hidden per line and per-line prices vary 30x by state, which confounds the metric. |
| **Care-management monthly caps** | Units above the monthly limit | Only a handful of violations, all small dollars. |
| **Medicaid home and community services** | $ per patient-month vs state-code peers | State-specific code meanings made peers non-comparable; the results were noise. |

## Lessons

- **Start from a physical or rule-based limit.** The productive methods (wound area, hours,
  tests per patient-month, CLIA capacity) all had one. Pure "bills more than peers" screens
  mostly found big, legitimate organizations.
- **Check the data has the field you need before building.** Units, dollars and the
  per-provider level were the most common missing pieces.
- **Validate on known cases.** A good screen ranks already-charged providers near the top. When it
  didn't, that was a sign the metric was measuring something else.
- **Respect the dollar floor.** Extreme but small anomalies are real, but they are not where
  investigators will spend time.
- **Diminishing returns are a signal.** By the end, each refill of the best pools produced about
  one new lead. That, plus the lag until the next data release, is why the project closed at 50.

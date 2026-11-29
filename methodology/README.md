# Methodology

Each method doc follows the same outline:

1. **Signal:** the billing pattern, and why it is hard to explain clinically
2. **Data source:** which public file, and which fields
3. **Metric:** the formula
4. **Peer comparison:** who the provider is compared against
5. **Thresholds:** what counts as flagged for review
6. **Innocent explanations checked:** the ordinary reasons the number could be high
7. **Limitations:** what the public data cannot show

| Doc | Method family |
|---|---|
| [01](01-skin-substitutes.md) | Skin substitutes: product-to-wound-area ratio |
| [02](02-lab-bundling-tests-per-patient.md) | Lab test bundling and tests per patient |
| [03](03-respiratory-panels-medicaid.md) | Respiratory-panel repeat testing per patient-month (Medicaid) |
| [04](04-practitioner-time-and-rpm.md) | Impossible practitioner hours and RPM 99091 time math |
| [05](05-hospice-home-health.md) | Hospice and home health |
| [06](06-dme.md) | Durable medical equipment (DME) |
| [07](07-nemt.md) | Non-emergency medical transportation (NEMT) |
| [08](08-lab-successor-shells.md) | Lab successor shells |
| [09](09-ready-bar-and-verification.md) | The ready bar and the verification checklist |
| [10](10-screens-tried-and-dropped.md) | Screens tried and dropped, and why |

Shared rules used by every method:

- **Billing conduct only.** No screen uses race, ethnicity, national origin, surname or any other
  identity attribute.
- **Dollar floor:** a high dollar floor in the measured year for a lead (with a lower tier allowed
  only for unusually strong facts), and a lower floor for membership in the peer set.
- **Multi-measure:** at least two independent measures must be extreme.
- **Already handled = skip:** anything excluded, revoked, charged or settled is removed.
- **Language:** results are "flagged for review" billing anomalies, never conclusions.

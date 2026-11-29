# Data sources

Every source used is public. Versions are the ones current during the project (Nov 2026).
The most recent full year of Medicare and Medicaid provider payment data at the time was
**calendar year 2024**.

## Billing and payment data

| Dataset | Publisher | What it gives | Used for |
|---|---|---|---|
| [Medicare Physician & Other Practitioners: by Provider and Service](https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners/medicare-physician-other-practitioners-by-provider-and-service) | CMS | Per NPI x HCPCS code: beneficiaries, services, beneficiary-days, average payment. Rows with fewer than 11 beneficiaries are suppressed. | Skin substitutes, labs, practitioner time, RPM |
| [Medicare Physician & Other Practitioners: by Provider](https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners/medicare-physician-other-practitioners-by-provider) | CMS | Per NPI totals, average beneficiary risk score, dual-eligible share, age | Risk adjustment, totals, suppression gap |
| [Medicaid Provider Spending](https://opendata.hhs.gov/datasets/medicaid-provider-spending) | HHS (opendata.hhs.gov) | Billing NPI x servicing NPI x HCPCS x month: patients, claim lines, paid, 2018-2024. No units, no day-level dates, no paying state. | Respiratory panels, NEMT, ABA, bust-out screens |
| [Medicare Durable Medical Equipment, Devices & Supplies: by Supplier](https://data.cms.gov/provider-summary-by-type-of-service/medicare-durable-medical-equipment-devices-supplies/medicare-durable-medical-equipment-devices-supplies-by-supplier) | CMS | Per supplier and per supplier x HCPCS | DME |
| [Medicare Post-Acute Care & Hospice: by Geography & Provider](https://data.cms.gov/provider-summary-by-type-of-service/medicare-post-acute-care-hospice/medicare-post-acute-care-utilization-hospice-by-geography-and-provider) | CMS | Hospice and home health per provider: days, episodes/periods, visits, payment, risk score | Hospice / home health |

## Enrollment, ownership and certification

| Dataset | Publisher | Used for |
|---|---|---|
| [NPPES NPI Registry API](https://npiregistry.cms.hhs.gov/api-page) and [NPPES full download](https://download.cms.gov/nppes/NPI_Files.html) | CMS | Enumeration date, taxonomy, addresses, phones, authorized official |
| [Provider of Services File: Clinical Laboratories (CLIA)](https://data.cms.gov/provider-characteristics/hospitals-and-other-facilities/provider-of-services-file-clinical-laboratories) | CMS | Certificate type, status, termination code, self-reported annual test volume |
| [Medicare Fee-For-Service Public Provider Enrollment](https://data.cms.gov/provider-characteristics/medicare-provider-supplier-enrollment/medicare-fee-for-service-public-provider-enrollment) | CMS | Whether a provider is still enrolled |
| [Revoked Medicare Providers and Suppliers](https://data.cms.gov/provider-characteristics/medicare-provider-supplier-enrollment/revoked-medicare-providers-and-suppliers) | CMS | Remove providers CMS has already acted on |
| [Hospice Enrollments](https://data.cms.gov/provider-characteristics/hospitals-and-other-facilities/hospice-enrollments), [Home Health Agency Enrollments](https://data.cms.gov/provider-characteristics/hospitals-and-other-facilities/home-health-agency-enrollments), [Home Health Agency All Owners](https://data.cms.gov/provider-characteristics/hospitals-and-other-facilities/home-health-agency-all-owners) | CMS | Enrollment exits and owner networks across quarterly snapshots |

## Enforcement and exclusion

| Source | Used for |
|---|---|
| [HHS-OIG List of Excluded Individuals/Entities (LEIE)](https://oig.hhs.gov/exclusions/exclusions_list.asp) (monthly [downloadable file](https://oig.hhs.gov/exclusions/downloadables/UPDATED.csv)) | Remove excluded providers (NPI match first, name match as a secondary flag) |
| [HHS-OIG enforcement actions](https://oig.hhs.gov/fraud/enforcement/) | Remove providers already charged or settled |
| [U.S. Department of Justice press releases](https://www.justice.gov/news) | Same; also used to validate that a screen finds known cases |

## Non-healthcare spending (screens that were scoped and dropped)

| Dataset | Publisher | Notes |
|---|---|---|
| [PPP loan-level FOIA data](https://data.sba.gov/dataset/ppp-foia) | SBA | 11.5M loans, $796.8B. See [screens dropped](methodology/10-screens-tried-and-dropped.md). |
| [USAspending.gov](https://www.usaspending.gov/) ([API](https://api.usaspending.gov/)) | U.S. Treasury | Federal awards and sub-awards (child-care and contract screens) |

## Licensing and business registries

State medical, nursing and podiatry license lookups and state Secretary of State / franchise-tax
business registries were used to confirm that a provider was licensed and that the business was
registered. These vary by state and several block automated access; see the
[no-hand-check rule](methodology/09-ready-bar-and-verification.md#the-no-hand-check-rule).

## Known limits of the public data

- **Suppression:** CMS hides rows with fewer than 11 beneficiaries, so per-code sums can be below
  the provider total. Every packet disclosed the size of that gap.
- **Lag:** the newest full year is usually 18+ months old. Many flagged providers had already
  changed status by the time the data was published.
- **No units in the Medicaid file:** claim lines are not units, so time- and mileage-based tests are
  not possible there.
- **Aggregation:** no claim-level, patient-level or day-level detail, so patterns such as the same
  patient seen by two providers on one day cannot be tested.

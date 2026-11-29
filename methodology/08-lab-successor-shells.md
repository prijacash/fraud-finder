# 8. Lab successor shells

**Tips from this family:** 1 · **Billing flagged for review:** $9.1M (Medicare)

## Signal
A lab bills heavily, then stops abruptly (often around an audit, payment suspension or
revocation), and a **new entity** at the same address, with the same phone, the same authorized
official or the same CLIA certificate, starts billing the same tests at similar or higher volume.
The new NPI starts with a clean record.

## Data source
- CMS Physician & Other Practitioners (clinical labs, 2022-2024)
- NPPES API (addresses, phones, authorized official)
- CMS CLIA file (facility name, address, phone, certificate number)
- CMS revocation and enrollment files

## Metric
```
predecessor : large paid(2022)  AND  paid(2024) a small fraction of paid(2022)   (billing collapsed)
successor   : large paid(2024)  AND  paid(2022) a small fraction of paid(2024)   (new or newly large)
link types  : same_suite | same_building | same_phone | same_official | same_name_core | same_clia
```
Addresses were normalized (suite/floor tokens, street suffixes, directionals) before matching,
and business names were reduced to a "name core" by removing words like LLC, LAB and DIAGNOSTICS.
Phones and officials that appear across many unrelated entities (billing companies, registered
agents) were down-weighted using frequency counts.

## Peer comparison
The successor's tests per patient, code mix and growth were compared with the predecessor's
history and with lab peers (see [02](02-lab-bundling-tests-per-patient.md)). A real successor
shell looks like the predecessor's billing moved over.

## Thresholds
- At least two independent link types (for example same suite and same official), **or** a
  shared CLIA certificate
- Successor above a high dollar floor and an outlier on at least one lab measure
- Predecessor drop not explained by a documented acquisition

## Innocent explanations checked
- **Legitimate acquisitions and mergers** (checked through business registries and news).
- **Multi-tenant medical buildings:** same building alone is weak; same suite is stronger.
- **Shared billing vendors:** frequent phones were filtered.
- **Ordinary rebranding** where the old entity closed cleanly.

## Limitations
- Ownership is not in public lab data. Links are circumstantial and were described that way.
- NPPES records are self-reported and may be out of date.

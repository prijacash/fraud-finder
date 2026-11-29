# Fraud Finder: AI-Agent-Driven Healthcare Billing Analytics

**An AI-agent research workflow screened public Medicare and Medicaid data, flagged
$955.3M in billing for review, and produced 50 tips verified against public records in
19 days (Nov 11-29, 2026).**

Built and directed by **Prija** ([@prijacash](https://github.com/prijacash)). AI agents did the
heavy lifting on data and paperwork. I designed the methods, reviewed every lead, held the
evidence bar and submitted every tip myself.

> **Disclaimer.** Billing that is *flagged for review* is **not proven fraud**. A statistical
> outlier can have an innocent explanation that public data cannot show. All leads were
> reported **privately** to the appropriate government channels, and **no findings, provider
> names or identifiers are published here** or anywhere else. Every dollar figure in this repo
> is either an aggregate total or comes from synthetic data. Nothing here is a legal conclusion.

| 50 tips submitted | $955.3M flagged for review | 10 states | 8 method categories | 19 days |
|:---:|:---:|:---:|:---:|:---:|

This repository documents the **workflow, methods and analytics**: how the agents and I split the
work, how the screens work, what they measure, how candidates were checked, and which ideas I dropped
and why. The code runs only on synthetic data.

---

## How the AI agents worked

I ran the project as a human-in-the-loop agent workflow. The agents did the repetitive,
high-volume work. I made every judgment call.

| AI agents automated | Prija, the human in the loop |
|---|---|
| **Data pulls:** downloading and refreshing public CMS, HHS, OIG and state files, including files with 200M+ rows | **Method design:** choosing which billing patterns to screen and what counts as implausible |
| **Peer screens:** building peer groups, computing rates, z-scores and percentiles, and ranking multi-measure outliers | **Reviewing every lead:** reading each candidate's numbers, peers and innocent explanations |
| **Record checks:** exclusion lists, revocations, DOJ/OIG releases, enrollment, CLIA, NPPES, licensing and business registries | **Holding the [ready bar](methodology/09-ready-bar-and-verification.md):** promoting, parking or dropping each lead, and saying no when the evidence was thin |
| **Packet drafting:** evidence summaries with sources, peer context, weak points and paste-ready tip text | **Submitting each tip myself** through the official government channel |
| **Tracking:** a live tracker, daily lead refills, weekly checks for new data, and the report card | **Deciding when to stop:** closing the project when the data stopped supporting new leads |

**Why it matters:** the agents handled the scale (national files, dozens of record checks per lead,
consistent paperwork). Human review kept the quality high and the reporting responsible. Agents
proposed; I decided.

## The problem

Medicare and Medicaid publish provider-level payment data, but it is huge (hundreds of millions of
rows), aggregated, partly suppressed, and has no labels. Improper billing does not announce itself.
The question was:

**Can one person, using only public data, consistently find billing patterns that are hard to
explain clinically, and package them well enough that an investigator could act on them?**

## The approach

```
 public datasets ──► peer-group metrics ──► multi-measure outlier score ──► dollar floor
                                                                              │
     report privately ◄── ready bar ◄── verification checklist ◄──────────────┘
```

1. **Pick a billing category where the data supports a physical or clinical limit.**
   For example: a wound can only be so big, a practitioner only has 24 hours a day, and
   a patient rarely needs four flu/COVID/RSV panels every month.
2. **Build a peer group** of the same code family, provider type, state and dollar tier.
3. **Compute rate metrics** that normalize for size: per patient, per patient-month, per claim
   line, per unit of risk score, per hour of available time.
4. **Score against peers** with robust z-scores (median/MAD), percentiles and ratio-to-median.
5. **Require several independent measures** to be extreme at once. One outlier metric alone is
   never a lead.
6. **Apply a high dollar floor** so effort goes where it matters.
7. **Verify** each candidate against exclusion lists, revocations, DOJ/OIG actions, licensing and
   business registries, and document the innocent explanations considered.
8. **Hold the line on the [ready bar](methodology/09-ready-bar-and-verification.md).** Anything
   that cannot be verified from an official public source stays on a watch list.

## Methods

| # | Method family | Core metric | Doc |
|---|---|---|---|
| 1 | Skin substitutes | Product sq cm ÷ max wound area allowed by application codes | [01](methodology/01-skin-substitutes.md) |
| 2 | Clinical lab bundling | Tests per patient, Medicare volume vs CLIA-reported volume, panel uniformity | [02](methodology/02-lab-bundling-tests-per-patient.md) |
| 3 | Respiratory panels (Medicaid) | Claim lines per patient-month vs peer median | [03](methodology/03-respiratory-panels-medicaid.md) |
| 4 | Practitioner time / RPM | Implied hours per day from time-based codes; 99091 time math | [04](methodology/04-practitioner-time-and-rpm.md) |
| 5 | Hospice / home health | Days or periods per patient, risk-adjusted pay, visit/therapy mix | [05](methodology/05-hospice-home-health.md) |
| 6 | DME | Growth, product-family concentration, bilateral and add-on rates | [06](methodology/06-dme.md) |
| 7 | NEMT (Medicaid) | $ per claim line vs same-state, same-code peers; trips per patient-month | [07](methodology/07-nemt.md) |
| 8 | Lab successor shells | Predecessor stops billing, successor starts, shared address/phone/official | [08](methodology/08-lab-successor-shells.md) |
| - | Ready bar and verification | Evidence standard and checklist before anything counts as a lead | [09](methodology/09-ready-bar-and-verification.md) |
| - | Screens tried and dropped | PPP, daycare subsidies, mental health/PT/dialysis, Part D, and more | [10](methodology/10-screens-tried-and-dropped.md) |

Data sources are listed in [data-sources.md](data-sources.md).

## Results (completed work only)

![Fraud Finder final report card](reports/report_card_final.png)

| Measure | Result |
|---|---|
| Tips submitted | **50** |
| Billing flagged for review | **$955.3M** (exact sum $955,331,921) |
| By program | Medicare **47** tips ($898.2M) · Medicaid **3** tips ($57.1M) |
| States covered | **10** (AZ, CA, FL, IL, MI, NJ, NV, NY, PA, TX) |
| Method categories | **8** |
| Filing window | **19 days**, Nov 11-29, 2026 (tips filed on 12 of them; 11 on the busiest day) |

**Tips by method category**

| Method category | Tips | Billing flagged for review |
|---|---:|---:|
| Skin substitutes | 22 | $510.4M |
| Labs | 17 | $316.6M |
| Respiratory panel lab (Medicaid) | 1 | $37.1M |
| Hospice / home health | 4 | $32.8M |
| DME | 2 | $23.0M |
| NEMT (Medicaid) | 2 | $20.0M |
| Lab successor shell | 1 | $9.1M |
| Remote patient monitoring | 1 | $6.4M |
| **Total** | **50** | **$955.3M** |

Amounts are each tip's 2024-period program payment (Medicare for 47 tips, Medicaid for 3). Method
amounts are rounded, so they may not add exactly to the total. "Flagged for review" means the
billing was reported for investigators to examine. It is not a finding of wrongdoing, a
recovery, or a confirmed loss.

## Try it on synthetic data

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cd scripts
python make_synthetic_data.py   # writes sample-data/synthetic_*.csv (fake providers PROV-0001 ...)
python run_screens.py           # runs all six example screens -> sample-data/results/
python make_charts.py           # draws charts -> visualizations/
```

| Path | What it is |
|---|---|
| [`scripts/ff_metrics.py`](scripts/ff_metrics.py) | Reusable metrics: robust peer z-scores, percentiles, ratio-to-median, per-patient-month rates, implied hours per day, product-to-area multiple, multi-measure score |
| [`scripts/run_screens.py`](scripts/run_screens.py) | Six example screens wired together from those metrics |
| [`scripts/make_synthetic_data.py`](scripts/make_synthetic_data.py) | Seeded generator for the fake data, with planted outliers |
| [`scripts/make_charts.py`](scripts/make_charts.py) | Example charts |
| [`sample-data/`](sample-data/) | Synthetic CSVs and synthetic screen results |
| [`visualizations/`](visualizations/) | Charts generated from synthetic data |

| | |
|---|---|
| ![](visualizations/skin_substitute_area_ratio.png) | ![](visualizations/resp_panels_per_patient_month.png) |

The production screens ran against the real public files with the same logic, plus a lot of
data-cleaning code that is not reproduced here. They are deliberately not published, because their
outputs point at real, identifiable providers.

## Skills demonstrated

- **AI agent orchestration:** directing agents through a multi-week research pipeline (data pulls,
  screens, record checks, drafting, tracking) with human review gates at every step
- **Large-scale data analysis:** pandas and DuckDB over public files with 200M+ rows
  (provider x code x month), Parquet, joins across CMS, HHS, OIG and state datasets
- **Statistical anomaly detection:** robust z-scores, percentiles, ratio-to-median, risk
  adjustment, multi-measure outlier scoring, persistence checks
- **Domain modeling:** turning billing rules (CPT/HCPCS unit definitions, time requirements,
  monthly caps) into testable physical limits
- **Entity resolution:** address normalization, phone/official matching, NPI/CLIA/enrollment
  crosswalks to link related entities
- **Verification and OSINT:** exclusion lists, revocations, DOJ/OIG actions, licensing boards,
  business registries
- **Analytical judgment:** knowing when a screen is noise, and dropping it
  ([10](methodology/10-screens-tried-and-dropped.md))
- **Automation and project management:** daily and weekly refresh routines, a tracked pipeline
  from screen to watch list to ready to submitted, and a 19-day delivery window
- **Responsible disclosure:** private reporting, careful language, and no public naming
- **Data visualization and reporting:** packaged evidence and the summary report card

## Responsible-use notes

- Only public, aggregated data was used. No patient-level or inside information.
- Results were reported privately. This repo contains no provider names, identifiers, addresses,
  tip contents, reference numbers or real screening output.
- If you reuse these methods, treat every hit as a question, not an answer.

## License

[MIT](LICENSE). Code and docs only. The report card image is © Prija.

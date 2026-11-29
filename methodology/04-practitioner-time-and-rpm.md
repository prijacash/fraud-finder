# 4. Impossible practitioner hours and RPM 99091 time math

**Tips from this family:** 1 (remote patient monitoring) · **Billing flagged for review:** $6.4M (Medicare)

## Signal
Many CPT codes are defined by **time the practitioner personally spends**. Multiply the units
billed by the minimum minutes each unit requires, and you get a floor on hours worked. When that
floor exceeds the hours in a day, the billing cannot all have been personally performed as described.

Remote patient monitoring code **99091** is a sharp case: it pays for at least **30 minutes of the
physician's or qualified professional's own time** reviewing monitoring data, at most once per
30 days, and CMS has said it is practitioner time, not clinical-staff time.

## Data source
- CMS Physician & Other Practitioners by Provider and Service, CY2024, **individual** NPIs only
- NPPES and CMS reassignment data (which group each practitioner bills through)

## Metric
```
implied_hours_per_day = Σ(units × minimum minutes per unit) ÷ 60 ÷ 366
```
- 2024 had 366 days. Dividing by every calendar day, weekends and holidays included, is
  deliberately generous to the provider.
- **Minimum** minutes per CPT time rules were used (for example 53 minutes for a 60-minute
  psychotherapy code, 8 minutes for a 15-minute therapy unit, 30 minutes for 99091), not typical times.

Code families tested: psychotherapy, psychological/neuropsych testing, PT/OT timed units,
health-behavior codes, critical and prolonged care, ABA, acupuncture, and the practitioner-time
care-management codes (99091, 99491, 99437, 99424, 99425).

## Peer comparison
Hours per day is an absolute test and needs no peer group. Units were also ranked against all
billers of the same code nationally and in-state, as ratio-to-median and percentile.

## Thresholds
- Implied hours per calendar day well beyond a plausible working day on personally performed
  codes (a somewhat lower level put a practitioner on the watch list)
- Plus a high dollar floor (or an unusually strong case in a lower tier)

Result: the general hours screen found implausible hours, but only at small dollar amounts, so it
produced no leads on its own. The practitioner-time care-management extension is where this
family's tip came from.

## Innocent explanations checked
- **Clinical-staff ("incident-to") codes** (99490, 99487, 99457, 99458) can be performed by staff
  under supervision, so they were **excluded**: no impossibility can be shown.
- **Group billing under one NPI:** checked via reassignment records.
- **Data errors:** units were cross-checked across years and against the by-provider totals.
- **Monthly caps:** 99091 is once per 30 days, so more units per patient per year than that
  limit allows is a second check.

## Limitations
- Annual totals only: the exact day-level hours cannot be computed, only the average.
- Some codes allow time to be split across days or shared with staff; only codes defined as the
  practitioner's own time were used for conclusions.

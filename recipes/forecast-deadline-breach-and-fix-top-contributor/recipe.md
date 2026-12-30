---
id: forecast-deadline-breach-and-fix-top-contributor
title: Forecast when a pipeline will miss its deadline, then fix the step driving the slip and re-project, or escalate it
trigger:
  - Nothing has failed, but a pipeline finishes a little later every night and is creeping toward the time its outputs must be ready.
  - A freshness deadline is still being met, but the margin shrinks run by run and nobody can say when it will be missed or which step is to blame.
  - Someone must decide what to fix first before a deadline is missed, with a forecast and evidence rather than a guess.
description: From recorded run and step times, project, where the trend is proven, when a pipeline's finish or output age will cross its approved deadline, find what drives the slip, a step's growth on the path that sets the finish, a later start or older data, fix it in a non-production run and re-project, escalate it, or leave it as approved, stopping at a pull request, an escalation or the forecast.
pitch: See when a pipeline will miss its deadline, then fix the step behind the slip and re-project the finish, or escalate it with evidence.
search_title: Find the step putting a pipeline deadline at risk
job_category: maintain
area: orchestration
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - job_run
  - dbt_model
  - deadline_breach_forecast
  - critical_path_step
  - source_freshness_sla
  - fix_pull_request
  - escalation
works_with:
  platforms:
    - duckdb_local
    - motherduck
    - fabric_lakehouse
    - fabric_warehouse
    - redshift
    - databricks
    - snowflake
  tools:
    - dbt
qualifiers:
  - Needs each run's and each step's start and finish times as landed tables; keeping that run history is separate.
  - Needs each step's dependencies, from the run records or the project, to find the path that sets each finish.
  - An output-age deadline needs each run's data as-of time; without one, that deadline is judged unknown.
  - Stops at a fix pull request proven off production, an escalation or the forecast; it sets up no recurring alert.
  - Declaring freshness limits and the gates that enforce them belongs to source-freshness-sla.
  - A run that already failed belongs to fix-failed-dbt-run; moving schedules or adding capacity is outside this Recipe.
  - Converting a model to incremental as its own goal belongs to dbt-full-refresh-to-incremental.
  - Fixing a model that slowed against its own baseline, with no deadline at stake, is a separate outcome.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - source-freshness-sla
  - fix-failed-dbt-run
  - dbt-full-refresh-to-incremental
  - readiness-gated-orchestration
evidence:
  features:
    - diagnosing
    - generating-dbt-model
    - running-dbt-in-sandbox
    - verifying
    - shipping
  evals: []
---

## Prompt

Find whether and when <pipeline_name> will miss <deadline>, from the run and step times in <run_history>, and <data_as_of> where the deadline is an output age. Measure each eligible run's finish or output age against the deadline, report any deadline already missed, fit the approved trend and, where it is proven, project it over the approved horizon and name the first run expected to miss under the approved miss rule, or state none is. Find the path of steps that sets each run's finish and what drives the slip, a step on it, a later start or wait, or older data, with evidence for its cause. Where the approved boundary lets the repository fix that step and a fix is approved, fix it without changing what it publishes beyond the approved tolerance, listed changes and approved old-code self-difference, prove the fix in an approved non-production run and, where the trend is proven, re-project the finish with the approved estimate of the fix's effect; otherwise escalate the driver with the evidence, or leave it as approved, and keep the forecast as is. Where approved, open a pull request with the results and what only production can confirm. Do not change, rerun or reschedule production.

## Verified by

- Each deadline in the records' span is judged met, missed or unknown by its output's ready time, or age where the deadline is one, from whichever run delivered it, in the approved time zone; an observed miss is reported; runs left out of the trend are counted with reasons; gaps are never filled.
- Where the trend is proven, the trend and projected finish or output age for each approved day type over the approved horizon equal values derived independently from the run records under the approved trend basis and miss rule; the first projected miss is dated, or none is stated within the horizon.
- With fewer runs in the fit than the approved minimum, or a fit the approved rule calls unproven, the trend is reported as unproven and nothing is projected; a projection is never presented as an observed miss.
- For each run in the fit, the path that sets its finish is shown, with each step's time on it across the fit; each step named is on that path, or on the path projected for the first miss where approved, and ranked by the approved rule; a step growing off them is reported to watch, never named.
- Lateness from a later start, input data older by its as-of time, or waiting the records show, such as a queue, is reported apart from a step's own run time by the approved rule, and is named and escalated, or left as approved, where it drives the slip; waiting they cannot separate is stated as such.
- Each named step's cause is shown with evidence at the step, such as its rows read or plan, that accounts for its growth across the fit, not only its cost, or that link and any re-projection on it are reported unproven; each is classed under the approved boundary as fixed, escalated or left.
- Where a fix ships, each published relation it changes equals its pre-fix output within the approved tolerance, apart from approved listed changes, in full rebuilds, ordinary runs and approved late and restated cases; a difference the old code shows between its own builds passes only where approved.
- Where a fix ships, the fixed step's measured work, such as rows read or time on the same data, is shown before and after in the non-production run and changes as the named cause says it should.
- Where a fix ships and the trend is proven, the re-projection applies the approved estimate over the same horizon along the dependencies, to the step that sets the approved finish, and equals a value derived independently; a run still projected to miss is reported with what now drives it.
- The result stays a projection until production runs on the new code meet the approved confirmation rule, such as a number of runs each inside the deadline and a refit on them projecting no miss over the horizon, and says so; a non-production ratio is never a production result.
- A change that only hides the slip fails: moving the deadline, leaving late runs out other than by the approved rule, or skipping a check or dropping work a consumer reads other than as an approved listed change.
- Where a pull request is approved and opened, it states the trend, the forecast where proven, the named step and its evidence, the fix or escalation, the re-projected finish where made, and what stays unproven; production is not changed.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and sources. Read the run records the user names and the job's steps and dependencies, settle with the user what is still open about the deadline, eligible runs, trend and contributor rules, and report the runs left out and the gaps before fitting anything. Derive each run's finish against the deadline and the path that set it from the records themselves, fit the approved trend, and compute the forecast independently of any model you change. Find why the named step grows from evidence at the step, such as its plan or rows read, and decide fix or escalate against the approved boundary before changing code. Fix only the approved scope, prove parity with the pre-fix output on the approved run types in a non-production run, measure the step's work before and after on the same data, repeating timings enough to trust the ratio, and, where the trend is proven, re-project with the approved estimate. State what only production runs can confirm, then open the pull request where approved.

### Compose

- diagnosing
- generating-dbt-model
- running-dbt-in-sandbox
- verifying
- shipping

### Ask first

- If not given, which jobs and output mark the pipeline finished, how each run links to the deadline it serves and on which days one applies, and is the deadline a clock time in which time zone or a maximum output age measured when; is a finish exactly on it inside?
- Which runs count toward the trend, such as scheduled runs that succeeded, and how are failed runs, retries, backfills, manual reruns, holidays and gaps in the records treated?
- Is the trend fitted on finish time, duration or, for an age deadline, output age; in what form, over how many runs, by day of week or month end; how are schedule, clock, code or capacity changes treated; how far ahead; what makes it unproven, such as too few runs; does a margin count as a miss?
- How is a step's share of the slip measured, such as growth of its time on the path that sets the finish, does the path projected for the first miss count, and how are a later start, waiting, parallel steps, a step retried, failed or skipped within a run and a partial run treated?
- Which causes may the repository fix, such as a model's materialization, selection or SQL, which are escalated, to whom and how, which may be left as they are, may more than the top step be fixed, and is a fix still made where the trend is unproven or no miss is projected?
- What may change in what the fixed step publishes or which checks it runs, within what tolerance, may a difference the old code shows between its own builds pass, and if the fix makes the step incremental, how must late, changed or deleted rows and restatements reach it?
- How is the fix's effect estimated before production confirms it, such as a non-production before and after ratio at stated data volume, and how many production runs on the new code, showing what, confirm it?
- May the pull request open while a cause is escalated, which non-production target and data may the proof use, and where and for how long may pre-fix output copies, run records or timings be kept, including in the pull request or a fixture?

### Guardrails

- Do not choose the deadline, the runs that count, the trend basis, window, seasonality, horizon or minimum, or the contributor rule without approval.
- Do not name a step as the driver from its own growth unless it is on the path that sets the finish, or on the path projected for the first miss where that is approved, and do not charge a later start, a wait or older data to a step other than by the approved rule.
- Do not fill missing run records, invent timings, or project from fewer runs than the approved minimum or from a fit the approved rule calls unproven.
- Do not move the deadline, leave late runs out other than by the approved rule, or skip a check or drop work a consumer reads other than as an approved listed change, to bring the forecast inside.
- Do not change what the fixed step publishes beyond the approved tolerance, listed changes and any approved difference the old code shows between its own builds.
- Do not report a non-production timing ratio or a projection as a measured production finish.
- Do not commit run records, timings or output copies, or keep them past the approved place and time, unless approved.
- Do not change, rerun, reschedule or resize anything in production; the pull request is the stop-line.

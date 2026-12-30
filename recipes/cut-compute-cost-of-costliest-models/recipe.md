---
id: cut-compute-cost-of-costliest-models
title: Cut the build cost of the costliest and fastest-growing dbt models, output unchanged, with build time before and after
trigger:
  - Cost by model is reported and the nightly build keeps costing more, but nobody has ranked the models or acted on it.
  - A cost report names the models that cost the most, but nobody has changed them or shown what a change saves.
  - A model's cost grows every week with its history, and the team wants it cheaper without changing what consumers read.
description: From landed per-model cost history, rank models by current cost and cost growth under approved rules, pick the approved few, change each that can safely build cheaper and leave the rest with a reason, prove what consumers read is unchanged, and show dbt build time before and after, measured the same way.
pitch: Find the dbt models that cost most or grow fastest, make the picked ones cheaper to build, and prove output unchanged with build time before and after.
search_title: Cut the build cost of your costliest dbt models
job_category: maintain
area: governance-cost
readiness: supported
surfaces:
  - intent
output: action
function:
  - it-finops
domain_objects:
  - model
  - dbt_model
  - job_run
  - cost_attribution
  - consumer_contract
  - approved_baseline
  - runtime_measurement
  - follow_up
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
  - Needs cost history by model as a landed table; attributing a bill to models is cost-attribution-by-model-job.
  - Before and after are dbt-recorded build times of both versions; a billed saving waits for the changed model's cost rows.
  - Converting one chosen model with no ranking belongs to the dbt-full-refresh-to-incremental Recipe.
  - A model that slowed without matching input growth belongs to fix-runtime-growth-against-baseline.
  - A pipeline nearing its deadline belongs to forecast-deadline-breach-and-fix-top-contributor.
  - Schedules, freshness, warehouse sizing, budgets and table layout are separate outcomes.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - cost-attribution-by-model-job
  - dbt-full-refresh-to-incremental
  - dbt-refactor-output-identical
  - prove-dbt-change-safe
evidence:
  features:
    - capturing-requirements
    - profiling-source-data
    - generating-dbt-model
    - dbt-unit-testing
    - running-dbt-in-sandbox
    - verifying
  evals: []
---

## Prompt

From <cost_source>, rank the dbt models in <project_scope> by current cost and by cost growth over <window> under the approved ranking rules, pick the approved models, and change each that can safely build cheaper while <consumers> still read what they read today under the approved contract. Keep every cost the approved scope leaves out of the ranking visible with its reason. For each picked model, either change it in an approved way and show what it cost to build before and after, measured the same way on the same input and conditions, or leave it unchanged with an approved reason, such as a saving below the approved bar. Prove the changed models' consumer output matches a baseline of the unchanged code, report any defect or wanted output change as separate work, and state the billed saving as unproven until the changed models' own cost rows land. The work stops at a pull request; confirming the billed saving after merge stays with the owner.

## Verified by

- Each cost row in the window is ranked or shown with its approved exclusion reason; ranked, excluded and any approved labelled share add back to the source total per currency unless a conversion is approved; idle or untied cost counts toward a model only as a share the source labels, as approved.
- Each ranking shows every eligible model's cost and growth on the approved basis, and the picks follow the approved count, floor and rule, with the models not picked listed with their rank.
- Published rankings and growth equal values derived independently from the cost source and the approved rules, including how a re-sent or revised cost row is counted.
- Each pick is changed in an approved way, with why it cuts build cost and what it relies on, such as an append-only source, and would miss if that fails; or left unchanged with its reason and figures labelled with how they were measured, as approved.
- Each changed model's consumer-read columns and object type keep their approved contract; its rows match the unchanged code's baseline on the approved slice at approved precision after a full rebuild, and after a routine run over new data with the approved cases bar only approved differences.
- A rerun with nothing new changes no row a consumer reads, and each approved difference from a full rebuild is listed with the cases, any rows it affects and the full rebuild that closes it, stated as a hand-off.
- Before and after compare dbt-recorded build time in the approved run modes on the same input and conditions, with the approved runs and statistic, and count any helper or upstream model added or altered; each figure names its run, with full-rebuild cost beside any routine run that is not one.
- A change counts as a saving only if it meets the approved bar on the approved basis; a miss, or a change whose moved cost that basis needs is unproven, is reverted, kept and reported as a miss, or fails the run as approved, with figures and cause; no change is claimed as a saving it did not show.
- Figures are in the measured unit, priced only at an approved rate; a figure scaled onto billed cost is a labelled projection, and the billed saving is stated as unproven until the changed models' own cost rows land.
- Nothing outside the picked models, their tests and any approved helper or upstream change is altered; consumers of an approved upstream change read what they read before, under its contract; no consumer-read column or object type is added, removed or changed; output changes are follow-up work.
- Any data added to time a routine run, and any baseline copy, lives only where the approved retention rule allows and is removed or kept as approved.
- The outcome states what the inputs cannot prove, such as cost the source cannot tie to a model, the gap between observed build time and the billed charge, and what drives each ranked model's growth, such as data volume, or that it is unexplained.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, sources and every semantic decision its approved requirements already record; do not ask the user to confirm them again. Profile the cost source before proposing rules: its grain, window, currency, how a row names a model and a run, status, re-sent or revised rows, and cost that no model carries. Fix the expected ranking and growth independently from the source before publishing them, and reconcile ranked and excluded cost to the source total. For each pick, read the model and every consumer, find what its build spends work on, and choose a change the evidence supports, such as an incremental build, reading fewer rows or columns, or removing a repeated scan; if none is safe or none can meet the bar, leave the model unchanged on the approved terms and say why. Compare both versions' dbt-recorded build time as approved on the same input, add new data for a routine run only where the approved retention allows, and remove or keep it as that rule says. Compare consumer-visible output with a baseline of the unchanged code after a full rebuild, a routine run over new data and a rerun with nothing new, and add tests for any new build path. Where another job also builds a changed model, state the change's effect on it or mark it unproven. State any full rebuild a change needs, and how often, as a hand-off. Report defects, wanted output changes, a missed bar and anything the comparison cannot prove.

### Compose

- capturing-requirements
- profiling-source-data
- generating-dbt-model
- dbt-unit-testing
- running-dbt-in-sandbox
- verifying

### Ask first

- If unresolved, the cost source and measure (billed, net of credits, attributed per run), currency and any conversion, the window and how days whose cost has not fully landed are treated, which fields tie a cost row to a model and a run, and which revision of a re-sent row governs.
- If unresolved, which runs and costs are ranked (scheduled, manual, backfill, other environments, tests, ad hoc, system, failed, unknown model, idle), which models are eligible, and whether an idle or untied share the cost source already labels counts toward a model's rank.
- If unresolved, how cost and growth combine into the picks, the growth basis (absolute or relative, periods, trend fit and threshold, currency or usage units where rates or warehouse size changed), how renamed, versioned or partial-history models count, the size floor, pick count and tie-breaks.
- If unresolved, which kinds of change are allowed, such as materialization, reading fewer rows or columns, or pre-aggregation, which models or interfaces must not change, and whether a change may add a helper model or alter an upstream one.
- If unresolved, the consumer contract of each pick and changed upstream model: the columns and object type consumers read, the slice compared, precision, the cases covered (late, changed, deleted rows, a new fleet, tenant or partition in the batch key), and accepted differences from full rebuilds.
- If unresolved, how build time is compared: run mode on each side, input, runs and statistic, conditions, whether picks that feed one another are timed together, how often an approved full rebuild runs, and whether results are priced, at what rate, or projected.
- If unresolved, the saving a change must reach to be kept and its basis (routine runs alone, or net of approved full rebuilds and cost moved to other models, readers or jobs), whether a miss is reverted, kept and reported, or fails, and whether a pick may stay unchanged on an estimate.
- If unresolved, where data added for timing and baseline copies may live and for how long, and whether either may be committed.

### Guardrails

- Do not spread idle, unattributed or excluded cost onto a model; count only a labelled share the cost source carries, as approved, and keep the rest visible with its reason.
- Do not change what a consumer reads beyond the approved precision and accepted differences, even to fix a wrong number; route any output change or defect to separate work.
- Do not cut cost by changing a schedule, freshness target, warehouse size or the model's grain; those are separate outcomes.
- Do not compare before and after on different data or conditions or in unapproved run modes, or report predicted or start-up-dominated time as a saving.
- Do not choose a change that relies on a load marker, key or window new data can fall behind, unless an approved difference from a full rebuild covers it; state each such case.
- Do not present a projected or synthetic cost as a billed saving.
- Do not commit data added for timing or a baseline copy to a source, seed or fixture unless approved.
- Do not extend the work to models that were not picked, or to downstream, upstream or helper models outside the approved scope.

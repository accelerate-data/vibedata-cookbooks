---
id: fix-volume-anomaly-after-successful-load
title: Find why a count or total moved after loads that succeeded, reconcile it, then open a fix pull request or escalate
trigger:
  - Every load and test is green, yet a table's row count or a key total jumped or dropped against its usual range.
  - A figure moved on some dates and nobody can say whether the source, a filter, a join or a repeated load caused it.
  - The movement must be reconciled, with before and after counts that add up where a before figure is readable, and fixed where the cause is in the project.
description: Attribute each movement of a published table's counts and named totals to named causes such as a source, filter, join fan-out, duplicate load, late arrival or real business change, reconcile it from each approved before figure, open a fix pull request where the approved boundary lets a fix ship, and escalate the rest with evidence.
pitch: Trace a count or total that moved after green loads to its cause where evidence allows, reconcile it, and open a fix or hand it to its owner.
search_title: Reconcile unexpected totals after a successful load
job_category: fix
area: data-quality
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - volume_movement
  - root_cause
  - reconciliation_bridge
  - set_aside_record
works_with:
  platforms:
    - duckdb_local
    - motherduck
    - fabric_lakehouse
    - fabric_warehouse
    - redshift
    - databricks
  tools:
    - dbt
qualifiers:
  - Needs readable load history, prior published figures, a snapshot or a baseline; otherwise the before figure is unproven.
  - Needs the tables landed and read by the dbt project; landing them belongs to an ingestion Recipe.
  - Compares against an approved usual range; it sets up no monitor or alert.
  - A failed run is outside this Recipe; fix-failed-dbt-run owns it.
  - Stale data with no new load belongs to source-freshness-sla.
  - Two reports that disagree belong to explain-report-number-differences.
  - A column whose unit, code set or meaning changed is outside this Recipe.
  - Consolidating overlapping extracts as a standing model belongs to consolidate-duplicate-source-extracts.
  - Stops at a fix pull request or an escalation; restating history after it lands is bounded-partition-backfill.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - fix-failed-dbt-run
  - source-freshness-sla
  - bounded-partition-backfill
  - explain-report-number-differences
  - cross-platform-live-reconciliation
  - consolidate-duplicate-source-extracts
evidence:
  features:
    - diagnosing
    - generating-dbt-model
    - verifying
  evals: []
---

## Prompt

Find why <moved_table> moved against <usual_range> although every load reported success, starting from <movement_evidence> such as the dates and figures that look wrong. For each moved date, attribute the movement to named causes such as a source, a filter, a join fan-out, a duplicate load, a late or restated arrival or a real business change, with evidence by key or count as approved, and report any share nothing explains as inconclusive; reconcile each approved before figure to the published figure at the approved grain: for the count and each additive named total the measured effects and any unexplained remainder add up to the movement, and a non-additive total is attributed by recomputing it with and without each cause, not claimed to add up; report a date with no readable before figure as unreconciled; fix each cause the approved boundary lets ship, keeping its published columns, types and grain unless a change is approved; and open a pull request for a person to land where a fix ships. Prepare an escalation for each cause outside the boundary, such as a source that delivered fewer rows than it reported, and leave real business change reported as explained, not fixed.

## Verified by

- Each moved figure in the approved scope is shown against the approved usual range or other approved reference, such as the count the source reports, with its dates, counts and named totals; one inside the range or with no approved reference is reported so and diagnosed only as approved.
- Each moved date's movement is attributed to named causes, such as source, filter, join fan-out, duplicate load, late arrival or real business change, each measured by key or count; an effect found only as the leftover is inconclusive, not explained.
- Per moved date with a readable approved before figure, at the approved grain, that figure plus each cause's signed effect (interactions as approved or labelled) plus any unexplained remainder equals the published figure for the count and each additive total; a remainder over tolerance is unverified.
- A real business change is reported as explained with its evidence and its effect stays in the figures; a change nobody confirms is reported as suspected, within the inconclusive share, under the approved rule, not as fixed or ruled out.
- Records a fix drops, holds aside or excludes, such as repeated arrivals or values outside a list, are shown or counted as approved, with their reason and which copy or rule applied; none is silently dropped or coerced.
- For each fix that ships, the pull request changes only what its cause requires, and rebuilt counts and totals for the affected dates equal values derived independently from the sources and approved rules and dispositions, not the fixed code; a fix held back is reported unshipped.
- A change that only restores the expected number fails: loosening or deleting a filter, deleting source or published rows, relaxing a test or widening a test tolerance passes only for an established cause, with that exact change approved and recorded.
- A check that fails on the defective data and passes on the fix guards each repaired cause, or, as approved, the outcome says why none applies; no check is weakened to pass.
- A cause outside the boundary gets no fix: its escalation names the cause, the evidence by key or count and who should hear it, and its effect stays in the figures, flagged in the report, not in published columns unless approved, never filled in.
- Published columns, types and grain are unchanged unless an approved change says otherwise; outputs the change reaches by lineage that no cause moved keep their values, or are named unverified.
- What remains unproven is named: dates with no readable before figure, reported unreconciled; run history that could not be read; restatements with no version identifier; periods not rebuilt; and published history that still carries the old figures with the approved recovery step.
- Each rebuilt figure equals the pre-fix published figure less the effects of the causes the fix removed and any interaction share assigned to them, at the same grain; a non-additive total is attributed by recomputing it with and without each cause, interaction as approved or labelled.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and sources. Start from the movement evidence the user gives and read the load records and run history the platform keeps. Establish the usual range or other approved reference, then measure each moved date against it before naming a cause. Trace each movement by comparing what landed, what each model keeps and what it publishes, row by row, at the key level, so each cause shows by count and key; look for repeated arrivals of one source record, rows a list or filter leaves out, keys that match more than one reference row, and a source that delivered fewer or more rows than it reported. Account for every date as landed, less rows set aside or filtered out, plus fan-out, and tie each total, because causes can cancel in the count. Decide fix or escalation against the approved boundary before changing code, keep what is set aside visible, add a check that would have failed on the defect unless approved otherwise, rebuild the affected dates in the Intent's working target, never production, and verify the figures from the sources and the approved rules rather than from the fixed code. Name what stays unproven, then stop at the pull request or the escalation.

### Compose

- diagnosing
- generating-dbt-model
- dbt-unit-testing
- running-dbt-in-sandbox
- verifying
- shipping

### Ask first

- If not given, which tables, counts and named totals are in scope, on which date basis and time zone, at what grain, including currency or unit, and against what usual range, tolerance or other reference, such as a source-reported count; if none, is the movement diagnosed or reported unproven?
- How is a real business change, an intended change to the project's own logic, a restated source or rows inside a late-arrival window told from a defect, and who confirms it; is an unconfirmed one reported as suspected and left in the figures?
- Which fields make two arrivals the same record, which copy is kept, and are the other copies dropped in the model, held aside or left to the source owner; where may held records live and for how long?
- When records appear that a list or filter leaves out, or that may not belong in the count, such as test, cancelled or soft-deleted ones, are they admitted, excluded, held aside or escalated, and who confirms it?
- When a join matches several reference rows, is the reference data corrected, is the model made to choose one row by a stated rule, or is it escalated; may this repository change that reference data?
- Which causes may the repository fix and which go to an owner, who owns each escalated one and in which channel; may a fix ship while another is escalated or inconclusive, or without a guarding check; what recovery step covers published history?
- When several causes act on one record, are shares attributed in an approved order or as a labelled interaction; what before figure is each date reconciled from, such as the prior published figure, a snapshot or a baseline; what remainder is tolerated?
- May record values appear in the pull request, an escalation or a fixture?

### Guardrails

- Do not make the number look right by hiding the cause: no loosened or deleted filter, deleted source or published rows, relaxed test or widened tolerance unless that exact change is approved and recorded.
- Do not silently drop, null or coerce records to correct a count; what is dropped, held aside or excluded follows the approved disposition and stays visible.
- Do not fill in, estimate or fabricate rows a source never delivered; the shortfall is escalated and stays visible in the figure.
- Do not treat a real business change as a defect, and do not call a movement explained without the evidence for it.
- Do not judge a movement against a range nobody approved; the usual range is an approved input, not inferred from the data in question.
- Do not ship a change for a cause that was not established.
- Do not commit or post record values unless approved, and never a credential or a secret.
- Do not land the fix, rerun or change production, run a recovery step against it, or send an escalation; the pull request or the prepared escalation is the stop-line.
- Do not publish a reconciliation whose remainder was forced to zero or hidden in a rounding choice.

---
id: fix-volume-anomaly-after-successful-load
title: Find why a table's count or total moved after loads that succeeded, then open a fix pull request or escalate the cause
trigger:
  - Every load and test is green, yet a table's row count or a key total jumped or dropped against its usual range.
  - A figure moved on some dates and nobody can say whether the source, a filter, a join or a repeated load caused it.
  - The movement must be reconciled, with before and after counts that add up where a before figure is readable, and fixed where the cause is in the project.
description: Attribute each movement of a published table's counts and named totals to named causes such as a source, filter, join fan-out, duplicate load, late arrival or real business change, reconcile it from each approved before figure, open a fix pull request for each cause the approved boundary lets this repository fix, and escalate the rest with evidence.
pitch: Trace a count or total that moved after green loads to its cause, reconcile it, and open a fix or hand it to its owner.
job_category: fix
area: data-quality
readiness: supported
function:
  - cross-functional
domain_objects:
  - volume_movement
  - cause_attribution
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
  - Needs readable load or run history, or prior published figures; otherwise the before figure is unproven.
  - Needs the tables landed and read by the dbt project; landing them belongs to an ingestion Recipe.
  - Compares against an approved usual range; it sets up no monitor or alert.
  - A failed run is outside this Recipe; fix-failed-dbt-run owns it.
  - Stale data with no new load belongs to source-freshness-sla.
  - Two reports that disagree belong to explain-report-number-differences.
  - Stops at a fix pull request or an escalation; restating history after it lands is bounded-partition-backfill.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - fix-failed-dbt-run
  - source-freshness-sla
  - bounded-partition-backfill
  - explain-report-number-differences
  - cross-platform-live-reconciliation
evidence:
  features:
    - diagnosing
    - generating-dbt-model
    - verifying
    - shipping
  evals: []
---

## Prompt

Find why <moved_table> moved against its usual range although every load reported success, starting from <movement_evidence> such as the dates, the counts and the totals that look wrong. For each moved date, attribute the movement to named causes such as a source, a filter, a join fan-out, a duplicate load, a late or restated arrival or a real business change, with evidence by key and count, and report any share nothing explains as inconclusive; reconcile each approved before figure to the after figure, for the counts and each named total, so the explained pieces and any unexplained remainder add up to the movement, and report a date with no readable before figure as unreconciled; fix each cause the approved boundary lets this repository fix, keeping its published columns, types and grain unless a change is approved; and open a pull request for a person to land where a fix ships. Prepare an escalation for each cause outside the boundary, such as a source that delivered fewer rows than it reported, with the evidence, and leave real business change reported as explained, not fixed.

## Verified by

- Each moved figure in the approved scope is shown against the approved usual range with its dates, counts and named totals; a movement inside the range, or one with no established usual range, is reported as such and is not diagnosed as a defect.
- Each moved date's movement is attributed to named causes, such as source, filter, join fan-out, duplicate load, late arrival or real business change, with key, count or other approved evidence; a share nothing explains is inconclusive.
- Per moved date with an approved before figure, that figure plus the explained pieces plus any unexplained remainder equals the after figure, for the count and each named total; interacting causes follow the approved attribution or a labelled share; a remainder above tolerance is unverified.
- A real business change is reported as explained with its evidence and is left as published; a change nobody confirms is reported as suspected, within the inconclusive share, under the approved rule, not as fixed or ruled out.
- Records a fix drops, holds aside or excludes, such as repeated arrivals or values outside a list, are shown with their count, their reason and which copy or rule applied as approved; none is silently dropped or coerced.
- For each cause the repository may fix, the pull request changes only what it requires, and rebuilt counts and totals for the affected dates equal values derived independently from the sources and approved rules and dispositions, not the fixed code; unfixed causes stay labelled.
- A change that only restores the expected number fails unless that exact change is approved and recorded: loosening or deleting a filter without establishing the cause, deleting source or published rows, relaxing a test or widening a tolerance.
- A check that fails on the defective data and passes on the fix guards each repaired cause, or the outcome says why none applies; no check is weakened to pass.
- A cause outside the boundary gets no fix: its escalation names the cause, the evidence by key or count and who should hear it, and the figures it affects stay as published, flagged in the report and not in published columns, never filled in.
- Published columns, types and grain are unchanged unless an approved change says otherwise, and outputs no cause reaches keep their values.
- What remains unproven is named: dates with no readable before figure, reported unreconciled; run history that could not be read; periods not rebuilt; and published history that still carries the old figures with the approved recovery step.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and sources. Start from the movement evidence the user gives and read the load records and run history the platform keeps. Establish the usual range from the approved rule, then measure each moved date against it before naming a cause. Trace each movement by comparing what landed, what each model keeps and what it publishes, row by row, at the key level, so each cause shows by count and key; look for repeated arrivals of one source record, rows a list or filter leaves out, keys that match more than one reference row, and a source that delivered fewer or more rows than it reported. Account for every date as landed, less rows set aside or filtered out, plus fan-out, and tie each total, because causes can cancel in the count. Decide fix or escalation against the approved boundary before changing code, keep what is set aside visible, add a check that would have failed on the defect, rebuild the affected dates in the Intent's working target, never production, and verify the figures from the sources and the approved rules rather than from the fixed code. Name what stays unproven, then stop at the pull request or the escalation.

### Compose

- diagnosing
- generating-dbt-model
- dbt-unit-testing
- running-dbt-in-sandbox
- verifying
- shipping

### Ask first

- If not given, which tables, counts and named totals are in scope, on which date basis and time zone, at what grain (source, entity, currency, status), and against what usual range and tolerance; if none is agreed, is the movement reported unproven?
- How is a real business change or a restated source told from a defect, such as a calendar event or the count the source reports, and who confirms it; is an unconfirmed one reported as suspected and left as published?
- Which fields make two arrivals the same record, which copy is kept, and are the other copies dropped in the model, held aside or left to the source owner; where may held records live and for how long, and may record values appear in the pull request, an escalation or a fixture?
- When a value appears that a list or filter leaves out, is it admitted, held aside or escalated, and who confirms that the new value belongs?
- When a join matches several reference rows, is the reference data corrected, is the model made to choose one row by a stated rule, or is it escalated; may this repository change that reference data?
- Which causes may the repository fix and which go to an owner; who owns each escalated cause and in which channel; may a fix ship while another is escalated or inconclusive, and what recovery step covers history already published: a bounded backfill, a restatement note or none?
- When several causes act on one record, are shares attributed in an approved order or is the interaction its own labelled share; is a gap between the explained pieces and the movement accepted up to a tolerance?
- What before figure is each date reconciled from: the prior published figure, a snapshot or an approved baseline; if none can be read, is the date reported unreconciled and unproven?

### Guardrails

- Do not make the number look right by hiding the cause: no loosened or deleted filter, deleted source or published rows, relaxed test or widened tolerance unless that exact change is approved and recorded.
- Do not silently drop, null or coerce records to correct a count; what is dropped, held aside or excluded follows the approved disposition and stays visible.
- Do not fill in, estimate or fabricate rows a source never delivered; the shortfall is escalated and the figure stays visibly short.
- Do not treat a real business change as a defect, and do not call a movement explained without the evidence for it.
- Do not judge a movement against a range nobody approved; the usual range is an approved input, not inferred from the data in question.
- Do not ship a change for a cause that was not established.
- Do not commit or post record values, a credential or a secret unless approved.
- Do not land the fix, rerun or change production, run a recovery step against it, or send an escalation; the pull request or the prepared escalation is the stop-line.
- Do not publish a reconciliation whose remainder was forced to zero or hidden in a rounding choice.

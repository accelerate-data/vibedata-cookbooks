---
id: explain-and-fix-changed-past-metric-value
title: Explain why a governed metric changed for a past period, and fix the change where it was wrong
trigger:
  - A governed metric gave one number for a finished period last week and gives another today, and nobody can say why.
  - A figure already sent out in a report no longer matches what the metric returns for the same period.
  - The metric's definition, a model under it and its source rows may all have changed since the last reading, and one is blamed without evidence.
  - A past figure moved after a release, and someone proposes to undo the whole release or put the old number back.
description: Rebuild one governed metric's value for one past period at an earlier and a later reading, name each cause of the move (changed definition or model, restated or late source rows) with its amount, records and evidence, judge each against the approved rules, and open a change that fixes only what was wrong, with the corrected value.
pitch: Find what moved a past figure of a governed metric, measure each cause, and fix only the changes that were wrong.
search_title: Explain why a metric changed for a past period
search_description: Trace a revised figure to changes in the data or calculation. Measure how much each change contributed and correct the errors.
job_category: fix
area: semantic-layer
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - governed_metric
  - semantic_model
  - reporting_period
  - difference_cause
  - restatement
  - published_history
  - dbt_model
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
    - ossie
qualifiers:
  - Needs the metric in a semantic model, with its definition and the models under it in version control.
  - Needs the source rows each reading saw, such as dated loads or table history; else source causes stay unproven.
  - Needs a record of which revision each reading ran on; without one, the causes that rest on it stay unproven.
  - Stops at an open change; landing it, rerunning production and sending reports again belong to their owners.
  - Two different reports that disagree belong to explain-report-number-differences.
  - A table count or total judged against its usual range belongs to fix-volume-anomaly-after-successful-load.
  - A source column whose unit or meaning changed belongs to catch-silent-source-meaning-change.
  - Proving a planned model change before it lands belongs to keep-semantic-model-in-step-with-mart.
  - Keeping metric sign-offs current belongs to recertify-governed-metrics-after-change.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - explain-report-number-differences
  - fix-volume-anomaly-after-successful-load
  - catch-silent-source-meaning-change
  - keep-semantic-model-in-step-with-mart
  - recertify-governed-metrics-after-change
  - trace-governed-metric-to-sql-and-sources
  - audit-semantic-model-against-sql-and-warehouse
  - bounded-partition-backfill
evidence:
  features:
    - diagnosing
    - shipping
  evals: []
---

## Prompt

Explain why <governed_metric> for <past_period> was <earlier_value> at <earlier_reading> and is <later_value> at <later_reading>, and fix any change that was wrong. Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. Rebuild each value from the definition, models and source rows in force at that reading, or mark it unproven where not kept. Name each cause of the move, such as a changed definition or model, or source rows restated, removed or delivered late, with when it reached the metric, its signed amount, records and evidence, so that causes, rounding residual and any unexplained remainder equal the move, and show where causes touch the same records. Judge each cause right, wrong or undecided against the approved rules. Where one is wrong and still in force, open a change, unless held as approved, that corrects only that one, and show the corrected value for the period and each other published figure in the approved scope; hand a fix the repository cannot make to its owner with the evidence. Leave landed rows, published reports and right changes alone. Deliver the explanation as <deliverable_form>.

## Verified by

- Each reading's value, taken through the metric's governed definition over the models and source rows in force then, equals the recorded value within the approved tolerance; a reading that cannot be rebuilt, or that misses it, is marked unproven, and so is every cause that rests on it.
- Each cause states its kind, the change, the revision, load, rebuild or reading setting that carried it, when it reached the metric from the run or deployment record, not a commit date, its signed amount and the records it touched, listed or counted as approved; a part no record shows is unproven.
- Causes plus residual plus unexplained equal the move at the approved grain and precision. Residual is rounding only and opposite signs are shown apart. A remainder above the threshold stops the run or is reported partly explained, as approved; an approved estimate labels it, never becomes a cause.
- A release or load that changed several things is split, with an amount and a verdict for each part; a change that went live between the readings and moved nothing is listed as moving nothing.
- Where causes touch the same record, its amount follows the approved order and is counted once, with the overlap shown. For a non-additive metric, such as a ratio, distinct count or balance, it is recomputed at each step of that order, never summed from record amounts.
- Each cause is judged right or wrong for the period by a named approved rule. Where correct data moves the metric wrongly through an older model defect, that defect is a wrong cause to fix. A cause no rule settles is undecided and goes to its approved decider; size or direction decides nothing.
- With the fix applied, the period's value, its correction shown apart where approved, equals one derived independently from source rows and approved rules, but for held, undecided, unproven or handed-off causes and older defects outside the move, each named with any amount shown; right changes stay.
- Where the wrong change costs a different amount in the later value than when it went live, both amounts are shown, so the later and corrected values reconcile to the approved precision, with any unexplained remainder shown.
- Each other published figure in the approved scope that the wrong change reached has its published and corrected value; other figures and governed metrics that read the changed model but are outside the scope or not checked are listed as such, never as unaffected.
- Where a fix is made in the repository, a check fails on the code and rows before the fix and passes with it; any test, contract rule or column promise the fix has to alter changes in the same open change, with the reason and the approved version, and nothing else is relaxed.
- A wrong change the repository cannot fix, such as a wrong source restatement, goes to its owner with the records and evidence, its corrected value labelled expected, not delivered; stored rows the landed fix will not rewrite, such as an incremental model's, are named for a backfill.
- Where no wrong cause is in force, or each fix is held as approved, no change is opened; the later value stands but for named older defects, held, undecided or unproven causes, any remainder and wrong causes since corrected, with the corrected value; landed rows, reports and production never change.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, semantic model and approved requirements, and resolve only the semantics they leave open. Pin the two readings first: the value each reported, when it was taken, the revision its run used and the loads it had seen, from run or deployment records. Rebuild each reading in a place separate from production and take its value through the metric's definition at that revision, so that a changed definition is seen as well as a changed model. List everything that went live or arrived between the readings, then step from the earlier state to the later one in the approved order, changing one thing at a time, and record the amount and the records each step moves; read each release for parts that act separately. Close the steps to the move before judging any of them. Judge each cause against the approved rules, not against the earlier value. For a wrong one, write the smallest change that restores the rule and keeps everything else, trace the other figures it reached, other metrics on the same model included, derive the corrected values by a method that does not reuse the fixed model, and show the new check failing before the fix and passing after it. Report what could not be rebuilt or checked.

### Compose

- diagnosing
- querying-semantic-model
- reconciliation
- running-dbt-in-sandbox
- generating-dbt-model
- validating-semantic-model
- data-contract
- validating-data-contract
- verifying
- shipping

### Ask first

- If unresolved, which metric, period, grain and filters are examined, and which two readings: when each was taken, in which report or query, time zone and viewer role, and on which revision and loads?
- If unresolved, which approved rules decide whether a change was right, who owns them, from when do they apply and to past periods too, do mappings and rates apply as of the period or as now, may a finished period change at all, and who settles a cause no rule covers?
- If unresolved, in what order are causes measured when they touch the same records, arrive together or move a non-additive metric, such as the order they reached the metric or a fixed order by kind?
- If unresolved, what tolerance and rounding apply, what happens to a remainder above it (stop, or report partly explained), and may a fix for one cause be opened while another is undecided or unproven, or is it held?
- If unresolved, where the earlier rows, revision or value cannot be recovered, does the work stop, or go on from the recorded value with the affected causes unproven, and is an estimate by elimination allowed if labelled as one?
- If unresolved, how is a wrong change corrected (a forward fix, or a revert where nothing right is lost), is the past figure restated or the correction shown apart, and which other published figures, metrics and periods are checked?
- If unresolved, which published promises may the fix alter, such as a column that may now be empty, what version change does that need and who approves it, and which lasting check is added?
- If unresolved, in what form and to whom is the explanation delivered, are records listed or only counted, which values are masked, and where may rebuilt states and copies of source rows live, and for how long?

### Guardrails

- Do not call a change wrong because the number moved, or take the earlier value as the correct one; cite the rule.
- Do not undo a change that was right to remove a wrong one that shipped with it.
- Do not book any part of the move as late data, timing or rounding without the rows or the amount that show it.
- Do not net causes of opposite sign, or give one release a single amount when its parts act separately.
- Do not rebuild an earlier state over production or over the rows kept for it, or edit a landed row or a published report.
- Do not present a hand-written calculation as the metric's governed value; label it as a check.
- Do not relax a test, contract rule or tolerance to let the fix pass unless that exact change is approved and stated.
- Do not commit copies of source rows, or show record values, except as approved.
- Do not land the change, rerun production or send a report again.

---
id: lock-closed-periods-show-late-changes
title: Lock closed periods so a later load cannot change reported figures, and show late changes as adjustments
trigger:
  - A month that was already reported shows a different figure today, because every load or full rebuild counts it again.
  - Late, corrected or deleted source rows keep moving past periods, and nobody can say which figure was reported.
  - Anyone can change a closed period by rerunning a model, and no record shows who closed or reopened it.
description: Keep the reported figure of each closed period in an existing report fixed through later loads and full rebuilds, show later changes as adjustments with amount and reason at the approved detail, and let only approved people close or reopen a period, with every close, reopening and earlier figure kept on record.
pitch: Keep reported figures fixed once a period closes, and show later changes as adjustments, with amount and reason, at the approved detail.
search_title: Lock closed periods and show late changes
job_category: build
area: transformation
readiness: supported
surfaces:
  - intent
output: action
function:
  - finance
domain_objects:
  - reporting_period
  - period_close
  - reported_figure
  - adjustment
  - restatement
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
qualifiers:
  - Needs a published report by period, built by dbt from landed rows; landing them belongs to an ingestion Recipe.
  - Needs storage that later builds and full refreshes do not rewrite, and a place to keep a copy of the close record.
  - Giving each change its reason needs a stable record key and kept detail; else only an unexplained total shows.
  - A change made and undone between two runs is seen only where the source keeps its history.
  - A trial balance and close pack with ledger checks belong to finance-trial-balance-close.
  - Finding why one past figure moved belongs to explain-and-fix-changed-past-metric-value.
  - Answering what was known at any past date belongs to bitemporal-business-history.
  - Rows the load kept after the source deleted them belong to fix-incremental-load-missing-source-deletes.
  - Restating a chosen past range under a corrected rule belongs to bounded-partition-backfill.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - finance-trial-balance-close
  - explain-and-fix-changed-past-metric-value
  - bitemporal-business-history
  - fix-incremental-load-missing-source-deletes
  - bounded-partition-backfill
  - make-control-tables-recoverable
evidence:
  features:
    - capturing-requirements
    - generating-dbt-model
    - running-dbt-in-sandbox
    - verifying
    - shipping
  evals: []
---

## Prompt

Make <period_report> keep the reported figure of every closed period, and show what changed afterwards as adjustments. Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. Lock <reported_measures> for each period at the approved figure when an approved person closes it, starting with <periods_already_reported>, so that no later load, rerun, full rebuild or model change moves it. Show each later change at the approved detail with its signed amount, its reason and when it was noticed, so that the reported figure and its adjustments lead to the figure counted from today's data under the approved rules. Let only the approved people close or reopen a period, and keep each close, reopening and earlier figure on record. Refuse any other request visibly. Keep the close record where builds cannot rewrite it, and make a run that finds it missing or changed act as approved, never lock a period again by itself. Leave source rows as they are, and open periods too apart from adjustments approved to show there.

## Verified by

- After a later load that changes a closed period, a rerun and a full rebuild, the period's reported figure equals the approved figure locked at its close, at the approved grain; only an approved reopening can lead to another reported figure.
- At the approved grain, each closed period's reported figure plus all its adjustments equals an independent count from today's source rows and approved rules, rows removed by retention treated as approved; a measure that does not add up is recounted, not summed; an unexplained part shows its amount.
- Each later change to a closed period that the source and the kept detail show is recorded with its signed amount, reason and date noticed, and shown at the approved detail; what a total or a threshold holds back is stated with its count and amounts up and down, so cancelling changes stay visible.
- An adjustment already shown keeps its amount, reason and date in later runs and full rebuilds; a later reversal is a new adjustment, and a rerun on unchanged data adds none.
- A record that moves from one period to another changes each closed period it touches once, and the open period follows its new place.
- A change in the report's own rules or models leaves every reported figure as locked and is shown apart from a change in the source, also when both arrive in one run.
- A close or reopening by someone not approved, or one that breaks an approved condition, has no effect, is reported with its reason when refused, and does not take effect later by itself; where the approved route cannot prove who made a request, the outcome says so.
- The record shows for each close who closed it, when and at which figure, and for each reopening who, when and the approved reason; after a new close, the earlier figure and its adjustments can still be read, and each change made while it was reopened is shown at the approved detail.
- Each period in the approved starting scope is locked at its approved figure, including one that moved before the lock existed; its changes since then are shown as adjustments, and a figure the data cannot reproduce is labelled as stated, not as rebuilt.
- Open periods keep their figures; an adjustment approved to show there stays apart, labelled with its own period and counted once, also after that open period closes; a reopened one shows what was approved; each known reader of a column whose meaning changes is named, with any not checked listed.
- When the close record is missing, incomplete or changed outside the approved route, the next run says so and acts as approved, never taking today's figures as reported; a restore gives back what its copy held, and entries made since that copy are named as lost or not provable.
- A run that stops partway leaves no half-recorded close or adjustment in the report, and running it again gives the same record and report as one clean run.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. First show where a past period can move today: rows that arrive late, change, move or disappear, full rebuilds and the report's own rules. Compare the figures already reported with today's, and ask which to lock wherever they differ. Keep the locked figures, the recorded state of each counted record and the adjustments outside anything a build replaces, and write each run's entries so that a stopped run can be repeated safely. Compare each record with its last recorded state, not only with its state at the close, so that a source change and a rule change are told apart. Check the close record before the report is rebuilt. Make starting the record for the first time a separate, deliberate step that cannot be used to get past a missing record, and settle how a new or test environment starts. Prove the result on data with late, changed, deleted, moved and cancelling records, a rule change, a refused request, a reopening, a lost record and a stopped run, with expected figures worked out apart from the models. Report what the data cannot prove, and give the steps for the first production run and for undoing the change.

### Compose

- capturing-requirements
- profiling-source-data
- generating-dbt-model
- dbt-unit-testing
- running-dbt-in-sandbox
- verifying
- shipping

### Ask first

- If unresolved, which report, measures, grain and kind of period are locked, does each entity close on its own, how is a measure that does not add up (ratio, distinct count, balance) adjusted, do existing columns keep the reported figure or today's, and which readers must be told?
- If unresolved, which figure is locked at a close (the one stated by the person who closes, or the one the report shows then), and how is a gap between the two shown?
- If unresolved, which past periods are locked at the start and at which figure, above all where a reported figure has already moved, and who confirms those figures?
- If unresolved, who may close, who may reopen and who may change that list, where are requests recorded and what proves who made them, when may a period close at the earliest, which reasons are required, and who hears about a refused request?
- If unresolved, where do adjustments show (beside their own period, in the open period, or apart), by record or in total, above which amount, and who may see the record detail?
- If unresolved, which reasons can an adjustment carry, is a changed rate or mapping a source or a rule change, are rule changes shown to the same readers, what is done with an amount no record explains, and how are rows our own retention or archiving removed treated in a closed period?
- If unresolved, what does a reopened period show, which figure counts after it is closed again, and how are the earlier figure, its adjustments and the changes made while it was open shown?
- If unresolved, what does a run do when the close record is missing or changed (stop and keep the last report, or publish with a warning), where are it and its copy kept, how long are old copies and record detail kept, who decides on a restore, and how is an erasure request met?

### Guardrails

- Do not choose which figure to lock, who may close or reopen, or where adjustments show; never take today's figure as the reported one because it is at hand.
- Never rewrite or delete a locked figure, a recorded adjustment or an earlier version to make the totals agree.
- Never net changes that cancel each other out of sight, or give an unexplained amount a likely reason.
- Do not call a change in our own rules or models a source change, or the reverse.
- Do not accept a refused close or reopening later because conditions have changed since; it needs a new request.
- Never let a full rebuild, a first-run setting or an empty close record lock periods again by itself.
- Do not change, restore or remove source rows to keep a closed period still.
- Do not fill in names of approvers or reported figures the user has not given or approved; mark them as placeholders.
- Do not run the first production lock or a restore without the approved person's go-ahead.
- Do not commit the close record's record-level detail, or a copy of it, to the repository unless approved.

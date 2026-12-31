---
id: fix-incremental-load-missing-source-deletes
title: Fix an incremental load that misses source deletes, and correct the tables and reports it feeds
trigger:
  - A report counts orders, bookings or payments that the source system no longer has, while every load finished green.
  - Row counts in an incrementally loaded table keep running ahead of the source, and a full reload would bring them back in line.
  - The source erases rows outright, and the load only picks up rows that are new or changed.
description: Find the rows an incremental database load kept after the source deleted them, tell them apart from rows the source archived or never sent, correct the table and the approved downstream relations as approved, and change the load so later deletes arrive, a source read found to have failed deletes nothing, and an abnormal drop deletes nothing unless released.
pitch: Correct the rows an incremental load kept after the source deleted them, and carry later deletes without acting on a source read found to be bad.
search_title: Fix an incremental load that misses source deletes
job_category: fix
area: ingestion
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - dlt_pipeline
  - bronze_table
  - incremental_model
  - deleted_row
  - reconciliation_report
  - fix_pull_request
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
    - dlt
    - dbt
qualifiers:
  - Needs an existing dlt load of a source database, read access to the keys it holds now, and a non-production target.
  - Needs a stable key per table; a table without one is reported, not matched on guessed columns.
  - Stops at a tested fix and ordered steps; a person runs the production correction.
  - Building a new database load belongs to database-tables-to-bronze.
  - A total that moved after green loads for another cause belongs to fix-volume-anomaly-after-successful-load.
  - Applying exported change events belongs to batch-cdc-current-state.
  - Erasing a person's data with proof belongs to erase-person-from-every-layer-with-proof.
  - On Snowflake a credentialed source loads only in a scheduled SPCS task graph using the Domain's image, pool and secrets.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - fix-volume-anomaly-after-successful-load
  - database-tables-to-bronze
  - batch-cdc-current-state
  - dbt-full-refresh-to-incremental
  - erase-person-from-every-layer-with-proof
evidence:
  features:
    - diagnosing
    - generating-dlt-pipeline
    - verifying
  evals: []
---

## Prompt

Fix <load_name>, the incremental load of <source_tables>, so rows the source deleted stop counting in <downstream_relations>, starting from <wrong_result_evidence>. Inherit the Intent's context and approved requirements, and resolve only what they leave open. Before changing anything, compare landed keys with every place the source still holds them, and class each extra row as deleted, held elsewhere, aged out, outside the approved scope, or unexplained. Correct the deleted rows as approved, removed or kept and marked, including child rows deleted alone. Change the load so later deletes and returned rows arrive under the approved timing rule, still incrementally unless a full reload is approved, and so a source read found failed or incomplete never deletes, and a refused drop only with an approved release. Carry each correction to the approved downstream relations, treat closed periods as approved, and list every changed period and amount. Prove it in an approved non-production run that starts from the tables as the old load left them, and hand over ordered production steps for a person, with a pull request where approved. If evidence shows another cause, report it instead.

## Verified by

- Each key the table holds and the source's live table does not is classed on evidence as deleted at the source, held elsewhere such as in an archive, aged out by the source, outside the approved scope, or unexplained; an unexplained row is listed and changed only as approved.
- After the correction, landed keys compared with the source both ways, over the approved scope and as of the same read, leave only differences the approved rules allow, any unexplained one listed; a row kept after its delete is marked as approved.
- Each deleted row is removed or kept and marked as approved, including a child row deleted while its parent stays; a row the source holds elsewhere or aged out is treated as approved, and a row that moved during the read is not classed as deleted.
- A row deleted at the source after the fix leaves or is marked in the table by the run the approved timing rule names, or the first accepted run after it if that one is refused, and routine runs still load incrementally unless a full reload was approved.
- A read found failed, missing or incomplete never removes or marks a row, even if released; any other refused read, such as an empty table or a drop above the limit, does so only if released as approved. Each refusal names the table and reason, with a drop's count; the rest of the run is as approved.
- A refused large delete goes ahead only under the approved release rule, for the read, tables and rows the release covers, and leaves the record that rule asks for; a later read is judged by the normal rule again.
- A key that returns to the source is handled as approved, under the approved timing rule, and, where it counts again, carries the values the source holds now, even if its change marker is older than the last load.
- Each approved downstream relation equals figures derived independently from the approved rules, the source and any landed rows approved to count after leaving it, including where only a child row was deleted or a row returned.
- Closed periods are restated, adjusted or left as approved; each affected period is listed with its change, and an entry already issued stays as issued unless the approved rule says otherwise.
- Once every pending delete or return has met the approved timing rule, a further run over an unchanged source changes no row, mark, recorded date or listed change.
- The proof starts from the tables as the old load left them, and the handover gives the production steps in order, with any one-time rebuild, what to do when a read is refused, and how to undo the correction as approved; a pull request is opened only where approved.
- The outcome states what the detection cannot see, such as a row created and deleted between two runs, or a bad read that stays within the approved limit.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, sources and approved requirements. Read the load, its saved position and the downstream models first, and learn how the source removes a row: erased outright, flagged, or moved to an archive or another table. Reproduce the wrong result, then compare keys and settle every extra row's class before proposing a change. Match keys on the approved type and format, so a difference in padding, case or type is not read as a delete. Detect deletes in the way the source and the approved timing rule support, such as comparing current keys, a delete flag or a delete log, and state what it relies on. Take the live and archive keys in one consistent read, or in an order in which a moving row cannot be missed, and apply the approved check for a bad read to each table before writing anything. Follow a delete or return through every incremental model downstream: one that selects on the row's or its parent's change marker will not recompute it. Show the correction on a copy of the tables the old load built, with later runs that hold a new delete, a returned row, a child-only delete, a move to the archive where the source has one, a repeat and each kind of bad read. Derive the expected figures from the approved rules, the source and any landed rows approved to count after leaving it, not from the load or models. State which cases the runs did not exercise.

### Compose

- diagnosing
- generating-dlt-pipeline
- dlt-unit-testing
- running-dlt-in-sandbox
- generating-dbt-model
- running-dbt-in-sandbox
- verifying
- shipping

### Ask first

- If unresolved, which tables and downstream relations are in scope, what key identifies a row in each (with its source, where several feed one table) and how is it compared, and in which places, such as an archive or another table, does the source still hold a valid row?
- If unresolved, what does a missing key mean when the source archives or ages rows out, or the load reads only part of a table, how should those rows count, and what happens to a row whose absence cannot be explained?
- If unresolved, is a deleted row removed or kept and marked, may it be kept at all if it was erased for privacy, do its child rows follow it, and what happens when its key returns or is reused for another record?
- If unresolved, how soon must a delete or a return arrive, for how many runs must a key be missing before it counts, and may the source be read for all its current keys that often?
- If unresolved, what makes a read bad for each source and table, such as a lagging replica, narrowed access or a drop above a limit, which rows is the drop measured against, and does a refused run still land new and changed rows, or other tables' deletes?
- If unresolved, may a person release a refused large delete, who, for what, and what is recorded; and how is a backlog of missed deletes above the limit handled on the first run?
- If unresolved, are closed or already reported periods restated, adjusted in an open period or left, who is told, and in what form are the changes listed?
- If unresolved, who runs the production correction, may a pull request be opened, how must the correction be undone, and where and for how long may copies of source, landed or removed rows be kept, including those made for the proof?

### Guardrails

- Do not class a row as deleted only because the live table lacks it; check every approved place the source holds rows and any rule by which it ages them out.
- Do not remove or mark any row from a read found failed, missing or incomplete, or from any other refused read without an approved release.
- Do not measure the drop against a total, such as one that includes a growing archive, that can hide missing live rows, unless that basis is approved.
- Do not replace the incremental load with a full reload without approval.
- Do not choose removing or marking, the drop limit, a release or the treatment of closed periods yourself.
- Do not write to the source or run the production correction.
- Do not commit copies of source or removed rows to the repository unless approved.

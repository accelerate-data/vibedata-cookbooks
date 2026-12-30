---
id: make-control-tables-recoverable
title: Make a pipeline's control and config tables recoverable, with a restore proven through the next run
trigger:
  - A small table that steers a pipeline, such as a watermark, source list, mapping rule or schedule flag, has no backup.
  - A bad update to a control table made a pipeline skip, repeat or misread records, and nobody could put the old values back.
  - People change a pipeline's configuration by hand in the database, and nothing keeps the values they replaced.
  - A review found that losing one control table would stop a pipeline or force a full reload.
description: List the tables and columns that steer the approved pipelines and who changes each, make each recoverable by the approved method, and prove off production that after a bad change the approved state comes back and the next runs skip nothing and load nothing twice, or name what cannot be recovered or shown. A person runs the production restore.
pitch: Put a pipeline's watermarks, source lists and flags back after a bad change, and show the next runs skip and repeat nothing, or name what cannot be recovered.
search_title: Test recovery of pipeline control tables
search_description: Restore pipeline watermarks, source lists and flags after a bad change. Check the next runs for missing or repeated records.
job_category: maintain
area: orchestration
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - control_table
  - incremental_cursor
  - source_list
  - mapping_rule
  - schedule_flag
  - saved_state
  - restore_procedure
  - pull_request
works_with:
  platforms:
    - duckdb_local
    - motherduck
    - fabric_lakehouse
    - fabric_warehouse
    - redshift
    - databricks
    - snowflake
qualifiers:
  - Needs the pipeline's code, read access to its control tables, and a non-production copy of its state and inputs.
  - Values lost before the first saved copy are recoverable only where another record of them exists.
  - Covers tables that steer a pipeline; backing up business data or a whole database is out of scope.
  - Moving one static legacy lookup into dbt belongs to legacy-reference-table-to-dbt-seed.
  - A cursor that passed API records during lost access belongs to restore-source-access-and-backfill-cursor-gap.
  - Restating figures after a business rule changed belongs to bounded-partition-backfill.
  - Stops at a pull request with a restore procedure; a person restores and reruns production.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - legacy-reference-table-to-dbt-seed
  - restore-source-access-and-backfill-cursor-gap
  - governed-spreadsheet-table
  - bounded-partition-backfill
  - fix-volume-anomaly-after-successful-load
  - incident-postmortem-and-recurrence-check
evidence:
  features:
    - capturing-requirements
    - verifying
    - shipping
  evals: []
---

## Prompt

Make the control and config tables <control_tables> that steer <pipeline_name> recoverable. List each table and column the pipeline reads to decide what to load, how to read it, when to run or where to resume, and say whether people, a run or both change it. Keep each recoverable by the approved method, such as a reviewed history for what people edit and saved states around runs for what a run writes. Show any change made outside the approved route. Write a restore that shows what it would do before it changes anything, returns the approved rows and columns to the chosen saved state, and treats data loaded since as approved. Off production, make <bad_change> on purpose, restore after the approved numbers of further runs, and show that the control tables match the saved state and the next runs give what an undamaged pipeline gives, with nothing skipped or loaded twice. Name each approved difference and anything not recovered or not proven. Open a pull request with the change, a restore procedure for a person and its limits. Do not change or restore production.

## Verified by

- Each control table and column the in-scope pipelines read, and any other place that holds the same state, is listed with what it steers, whether people, a run or both change it, its owner and its approved recovery method; one left out as approved, or with an unknown writer, is named with the reason.
- A saved state read back from where it is kept equals the live values it was taken from: missing stays apart from empty, codes keep their type and leading zeros, and times and numbers keep full precision and time zone.
- Each state a person can restore shows when it was held, before or after which run, and any reviewed configuration version in force, so the last state before a bad change can be told from one that already holds it; a save that failed is visible as approved.
- A value changed outside the approved route can be found with its old and new values, in the run's report or by comparing saved states, and is handled as approved; no run or restore loses it without a trace; a change nothing could record, such as one replaced before the next save, is named.
- Before changing anything, the restore shows the values it would change, what happens to data loaded since, any source or column it cannot return exactly and why, and which downstream tables stay wrong or short until the next run, or after it because that run does not rebuild them.
- After the restore, each approved row and column equals the chosen saved state value for value, except as the approved rule for later valid changes or data loaded since says, each exception listed before the restore; every other row and column, such as another pipeline's position, stays as it was.
- For each approved bad change, found at once and after the approved numbers of runs, once sources reload, records, downstream tables and saved positions equal an undamaged pipeline's with the same later changes kept; approved differences, never a skip or repeat, and data left to a person are named.
- Each deliberate bad change is shown where it was made, in the control table or a reviewed file, with whether a run overwrote it and whether it altered what the runs loaded; a case that comes right without the restore is named and does not count as proof of it.
- Where later data is removed as approved, only what later runs loaded goes, and each record comes back once, from source or approved copy. One neither returns, as when its source was since switched off, is named first and kept, or the restore stops; one now served changed follows the approved rule.
- A restore that stops part way leaves the earlier state, or one that repeating it completes; where undo is approved, it returns the control tables and any removed data as they were, and is refused once it would load data twice or skip it.
- Where losing the whole database is in scope, a state kept outside it is restored into an empty or recovered database, with each saved position set to match the data found there; the next runs load every other in-scope record the source still serves, and what it no longer serves is named.
- The pull request holds the change and a restore procedure for a person: choosing the state, keeping runs clear of the restore, reverting a reviewed change, restoring, running next, and what stays unproven. Production was not changed.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and sources. Read the pipeline's code to find every table and column it reads to decide what to do and every place that writes or also holds that state, such as a local state file or scheduler variable; one table can hold columns people edit and columns a run resets. Settle the open choices before building. Where reviewed files are the approved method, keep them in the repository and have each run apply them; save states at the approved points. Read whether loads append, merge or replace before choosing what a restore removes, and show how it tells later rows apart. Build an undamaged run first as the expectation, and check it against the sources apart from the pipeline's own state. Then make each approved bad change on its own copy, run the approved number of times, restore, run on, and compare after every run, not only the last. Where a saved position is in scope, include one moved forward and one moved back, since an exact restore alone can then load later rows twice. Include valid changes made after the saved state, such as a source added and one switched off. Force a failure part way, and withhold a record from the source copy, to show what the restore does. Where approved, restore into an empty database. Report the saved states, the comparisons and what no case covered, then open the pull request with the procedure.

### Compose

- capturing-requirements
- designing
- generating-dbt-model
- generating-dlt-pipeline
- generating-orchestration
- verifying
- shipping

### Ask first

- Which pipelines and control tables are in scope, which may be left out and why, and who owns each table, or each column where both people and a run change it?
- How is each table or column kept recoverable: reviewed files, saved copies, the platform's own history or several; and is a change made outside that route overwritten and shown, kept and flagged, or a reason to stop the run?
- When are states saved relative to each run, and does a failed save stop the run or raise an alert; where are they, and any copy of removed data, kept, including outside the database, who may read them, and for how long?
- Who chooses the state to restore; does it cover the whole table or only the damaged rows, and which other pipelines read the table; and are valid changes made after it, such as a source added or switched off or a requested reload, kept, listed for re-entry or lost?
- Is data loaded from the bad change to the restore removed and loaded again, kept with the saved position moved to match, or left for a person; and if a record is gone or changed at the source, or its source is now switched off, is it kept, put back from a copy, taken as changed, or a reason to stop?
- Which kinds of bad change, after how many runs, must the restore handle; is losing the whole database one; and which differences from an undamaged run, such as load dates, are accepted?
- Who runs and approves a restore, how is a run kept out during it, is undo needed and until when, who tells readers which figures are wrong, and is a downstream table the next run does not rebuild in full, such as an incremental or history table, rebuilt, by whom, or left and named?
- Where off production may the damage be made, on which copy of the data, and may control values or record values appear in the repository or the pull request?

### Guardrails

- Do not take a state saved at the start of a damaged run for a good one; it may already hold the bad change.
- Do not let a deployment or a reviewed file overwrite a value the run itself writes, such as a watermark, unless approved.
- Do not restore a saved position on its own where later runs loaded data, without showing that the next run neither repeats nor skips it.
- Do not pick rows to remove by comparing them with a saved position; after a position moved back, the repeated records are older than the good one.
- Do not remove loaded data without an approved rule and proof that the next runs will load it again or that the restore puts it back from an approved copy; a copy kept only for undo is not proof.
- Do not claim a value recovered that no saved state or other record holds; name it unrecoverable.
- Do not write a credential into a reviewed file or saved copy; name the column and leave its handling to the approved owner.
- Do not report downstream figures as right after a restore until a run has reloaded every source it left short and each table that run does not rebuild in full, such as an incremental or history table, is corrected as approved; name the ones still wrong.
- Do not let the change itself alter the pipeline: list where the reviewed values differ from production's live ones for a person to settle before the merge, and show that with no bad change the records and control values are as before.
- Do not change, restore, pause or rerun production; the pull request and its procedure are the stop-line.

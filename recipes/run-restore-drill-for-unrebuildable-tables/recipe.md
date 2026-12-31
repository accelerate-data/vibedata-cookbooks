---
id: run-restore-drill-for-unrebuildable-tables
title: Run a restore drill for the tables that cannot be rebuilt from source
trigger:
  - A table is the only copy of its data, and nobody has shown that an earlier state of it can be brought back.
  - The source has since deleted or overwritten the records that a table was loaded from.
  - A mistake in a table may go unnoticed for weeks, and nobody knows how many days of its history are kept.
  - An audit or a recovery plan asks for a timed restore, and the only evidence is a retention setting.
description: Mark each table in scope as rebuildable from source, not rebuildable or not shown, check that the state before a mistake stays restorable for the approved time to notice it, and time one restore into a separate copy checked against an agreed state, or name what cannot be restored or shown. A person changes retention and restores live tables.
pitch: Find the tables you could not rebuild, see whether each could be put back after a mistake, and time one restore into a separate, checked copy.
search_title: Restore drill for tables you cannot rebuild
search_description: Find tables that cannot be rebuilt from source, check how far back each can be restored, and time one restore into a separate, checked copy.
job_category: prove
area: data-quality
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - table_inventory
  - table_history
  - retention_setting
  - restore_procedure
  - pull_request
works_with:
  platforms:
    - fabric_lakehouse
    - fabric_warehouse
    - databricks
    - snowflake
qualifiers:
  - Needs read access to the tables, their history and retention settings, and to the code that builds them.
  - Needs an approved place for the restored copy, and approval before any real data is copied there.
  - A state is restorable only while the platform or an approved saved copy still holds it.
  - Tables that steer a pipeline, such as watermarks, belong to make-control-tables-recoverable.
  - Building row history from now on belongs to dbt-snapshot-history.
  - Stops at a pull request; a person changes retention settings and restores live tables.
  - Complete outcome assessed for fabric_lakehouse only; the other listed platforms remain unassessed.
related:
  - make-control-tables-recoverable
  - dbt-snapshot-history
  - bounded-partition-backfill
  - erase-person-from-every-layer-with-proof
  - incident-postmortem-and-recurrence-check
evidence:
  features:
    - capturing-requirements
    - designing
  evals: []
---

## Prompt

Run a restore drill for the tables in <table_scope> that cannot be rebuilt from source. Mark each table as can be rebuilt, cannot be rebuilt or not shown, with evidence that its builder exists and that the inputs it needs are held now and will be past the approved time to notice a mistake. For each table not marked as can be rebuilt, find which earlier states can be restored today, say whether the state before a mistake made now could still be restored after the approved time to notice it, and name each gap and what would close it. Then restore the approved past state of <drill_table> into a separate copy under another name, time it from the request to a checked copy, and compare it with content agreed before the restore. If the platform refuses, the restore fails or none is possible or approved, report that as the result. Keep or delete the copy as approved. Open a pull request with the table list, the gaps, the drill result, a restore procedure for a person and what stays unproven. Do not change a live table or any retention setting that covers it.

## Verified by

- Each table is marked with evidence. Can be rebuilt follows the approved rule, needs a builder and inputs for every period that outlast the noticing time and the approved mistakes, and says if a rebuild ran. Cannot needs proof an input is gone. The rest are not shown; any left out are named with why.
- For each table not marked can be rebuilt, the oldest earlier state restorable today, and any later period with none, are given with their basis: tried in the drill, or worked out from platform rules, history and stored data. The live state, a setting or a listed version is not enough.
- A table counts as protected only if a state from before a mistake made now, no older than the approved spacing, could still be restored after the approved time to notice it, for each approved kind of mistake. If not, or kept only for lack of a clean-up, the gap, remedy and any known cost are named.
- History, access or stored data that could not be read in full is reported as could not check, never as short history, no history or no difference. A table newer than the noticing time is named so: its short history alone is neither a gap nor evidence that it is protected.
- Where a restore is tried, its state is chosen beforehand, with its date. It holds data and differs from the live table, and its expected content and the accepted differences are recorded beforehand from evidence other than the restored copy, with what that evidence cannot show.
- Where a copy was restored, it is read back from where it was written and equals the expected content under the approved comparison, in row count, columns and values. Where the evidence holds only counts or totals, only those are claimed, and the values are reported as unproven.
- A restore the platform refuses, or that fails, stops part way or does not match the expected content, is reported with its reason, not as a pass; any part-written table is found and removed. A result from another approved method or a made-up table is labelled so, with what it leaves unproven.
- Where a copy was restored, its time runs from the request to a checked copy, with the copy, the check and any start-up shown apart, beside the rows and size, and is compared with any approved limit. It is not presented as the time for a larger table.
- Any copy has its own name in the approved place. Two complete readings, before and after the drill, show the live table's history, stored data and settings unchanged, and say what they compared; changes from its normal loads or the platform's own maintenance are listed separately.
- Who can read any copy, and any masking or row rule on it, is compared with the live table, and each difference is named by role or count; rights that could not be read are named too.
- Any copy is kept or deleted as approved. If deleted, it and any part-written table are gone from the catalog and from any storage that can be read, and what the platform still holds of them, such as recoverable history or a snapshot, is named with when it ends, if known.
- The pull request holds the table list, gaps, drill result, what stays unproven, why if no copy was restored, and a procedure for a person: approval, rights, choice of state, holding loads, later and erased records, downstream tables, untried steps. No live table, or retention covering one, changed.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and tables. For each table, look for the code that builds it, then check that its inputs cover every period it holds and outlast the noticing time. Check that the reading of each table's history has no holes. Work out what the platform would really restore today: a version can be listed, with its data still stored, and still be refused as older than the retention setting. Some platforms count that age from when the version was written, so a good state can go out of reach as soon as a mistake replaces it. If every table can be rebuilt, report that and skip the restore. Settle the open choices before copying anything. Record the expected content first, then check before the restore that the state is there, is complete and is inside the platform's limits. Where the platform can restore a made-up table without copying real data, rehearse the restore and a failed one on it, with several states, first. Run every read step before paying for compute. Where retention is too short and a made-up table can have its own setting, show on it whether a longer one alone brings an older state back within reach; elsewhere work it out from the platform's rules. A longer setting never brings back removed data. Clean up even when the drill fails, end any compute session you started and confirm that it has ended. Write the procedure from the approved answers, and name the downstream tables a restore leaves wrong. Then open the pull request.

### Compose

- capturing-requirements
- designing
- verifying
- shipping

### Ask first

- Which tables are in scope, which may be left out and why, who owns each, and what must a rebuild give back for a table to count as rebuildable: the same rows, or only the same totals?
- How long may a mistake go unnoticed, for all tables or for each; which mistakes count, such as changed rows, a dropped or replaced table or a lost database; how far apart may restorable states be; and is there a limit on how long a restore may take?
- Which table and which past state does the drill restore, what evidence, apart from the restored copy, fixes its expected content, and when may its compute run and up to what cost?
- May real data be copied for the drill; if so where, who may read it, and when is it deleted? If not, is a made-up table accepted, with the real restore left unproven? May record values or reader names appear in the pull request?
- What counts as equal, such as column order, number precision or load times, and which differences are accepted?
- If the platform refuses the state or no longer holds it, does the drill stop and report, use a newer state, or use another method such as a saved copy or the stored data files?
- Who decides on longer history for a table with a gap, may a gap be accepted, and does a privacy or legal duty limit how long old data may be kept?
- Who restores a live table and approves it, how are loads kept clear of it, and what happens to changes made since the chosen state, such as new rows, corrections and records erased by legal request, in the copy and in a live restore?

### Guardrails

- Do not change, restore, pause or clean up a live table, or change a retention setting that covers it.
- Do not copy real data without approval for that table, state and place, and do not widen the approval to another one.
- Do not call a table rebuildable because code for it exists, or impossible to rebuild because no code was found; the second is not shown.
- Do not call a state restorable because its version is listed or its files are present.
- Do not take the expected content from the restored copy, or count a state that equals the live table as proof of a restore.
- Do not treat an empty or failed reading as a match, such as two empty listings compared to show that nothing changed.
- Do not present a copy made straight from stored data files as a restore from the platform's history; removing old files ends that route.
- Do not put record values, or the names of people who can read a table, in the repository or the pull request unless approved.
- Do not present one table's result or time as proof for the others.

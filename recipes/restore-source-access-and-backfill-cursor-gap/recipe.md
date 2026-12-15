---
id: restore-source-access-and-backfill-cursor-gap
title: Fix a dlt API load that lost source access, backfill the window its cursor skipped, and surface the next failure
trigger:
  - A dlt load of an API failed, or kept finishing green while landing nothing, after its credential expired or was revoked.
  - A network, firewall, allowlist or connection-limit change cut a dlt load off from its API, and reports built on it went short.
  - Access to an API source is back, but the records from the days it was broken never landed.
description: Name why a dlt API load lost access and the window its saved position moved past without landing records, hand the access fix to a person, prove in an approved non-production run that the approved recovery lands every record the source still serves for that window once, make the next access failure visible without moving the position, and hand over the recovery for a person to run.
pitch: Find why the API load lost access and which days it silently skipped, recover them once with no duplicates, and make the next break visible.
job_category: fix
area: ingestion
readiness: supported
function:
  - cross-functional
domain_objects:
  - dlt_pipeline
  - dlt_resource
  - api_source
  - source_connection
  - incremental_cursor
  - backfill_window
  - bronze_table
  - failed_run
  - fix_pull_request
works_with:
  platforms:
    - duckdb_local
    - motherduck
    - fabric_lakehouse
    - fabric_warehouse
    - redshift
    - databricks
  tools:
    - dlt
qualifiers:
  - Needs the existing dlt load, its run records and saved position, and a non-production target.
  - Needs a person who can restore access, such as by rotating the load's secret or changing the network path.
  - Records the source no longer serves stay unrecoverable; loading them from an export belongs to file-drop-to-bronze.
  - Stops at a fix pull request and a recovery step for a person to run; production is not rerun.
  - A failure caused by a change in the API's structure belongs to fix-dlt-load-after-source-change.
  - Counts that moved after green loads for another cause belong to fix-volume-anomaly-after-successful-load.
  - Restating a window after a business rule changed belongs to bounded-partition-backfill.
  - Building a new API load or its schema contract belongs to api-to-bronze-incremental-contract.
  - Covers a dlt load of an API; restoring a database, file or managed-connector load is outside this Recipe.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - fix-dlt-load-after-source-change
  - fix-volume-anomaly-after-successful-load
  - bounded-partition-backfill
  - api-to-bronze-incremental-contract
  - file-drop-to-bronze
evidence:
  features:
    - diagnosing
    - generating-dlt-pipeline
    - verifying
    - shipping
  evals: []
---

## Prompt

Find why the dlt load <load_name> of <source_name> lost access, starting from <failure_evidence>. Name the cause with evidence and say exactly what a person must change to restore access, such as a secret by name, without handling any credential value. Class each run since the last complete one, per resource, as landed, partly landed, refused or failed, or genuinely empty on the approved evidence, and name the window each resource's saved position moved past without landing records, by start and end. Fix the load so each response the approved rule counts as an access failure is visible as approved and never moves the saved position past unread records. Once the approved person restores access, recover the window in an approved non-production run so each record the source still serves for it lands once per approved version and key, a second run changes nothing, and the next regular run resumes with no gap or duplicate. Where approved, show that <downstream_relations> return the rows the source justifies. Where approved, open a pull request with the cause, window, fix, ordered recovery steps for a person and what is unproven. Do not restore access yourself or rerun production.

## Verified by

- The access cause is named with its evidence, such as the refusal the source returned, the runs that met it and when it began; a cause the evidence cannot establish is reported inconclusive, and the handover names what to change, such as a secret by name, never a credential value.
- Each run since the last complete one is classed per in-scope resource as landed, partly landed, refused or failed, or genuinely empty on the approved evidence; a run shown genuinely empty adds nothing to the window, and one whose class cannot be shown is named unproven.
- Each resource's skipped window is named by its start and end positions, from the classed runs and the saved position's history, covering what a refused or partly read run moved past, or the outcome states the position never passed unread records; a part the records cannot bound is unproven.
- With access restored, in the approved non-production run each record the source still serves for the window lands once per approved version and key, edges included, checked against a source listing or count apart from the recovery's read, or unseen misses are named unprovable.
- Records or approved versions the source no longer serves for the window are named unrecoverable with their reason, never invented or counted as landed; deletions follow the approved rule or are named undetected; records outside the window stay as they were unless the approved recovery covers them.
- With access restored, rerunning the recovery adds, removes and changes nothing, and the next regular run resumes from the approved saved position, lands only what its cursor rule selects and duplicates none at the edge; without restored access, the recovery and both checks are reported unproven.
- In whatever order the recovery and the regular runs go, no recovered record replaces a newer version of it already landed.
- Where the saved position had already passed the window, the outcome states that restoring access alone does not recover it, and the recovery step for a person carries the approved recovery with its exact bounds and its order relative to the regular schedule.
- After the fix, a response the approved rule counts as an access failure, replayed in the approved non-production run, fails the run or raises the approved alert, leaves each refused resource's saved position where it was, duplicates nothing, and the next complete run recovers that window whole.
- Where approved, the relations built on the load return rows equal to values derived from the source for the window, not from the recovered load; otherwise they are named unverified and their rebuild is handed over.
- Where approved, the pull request states the cause, its evidence, the classed runs, the window, the fix, the recovery steps in order and what remains unproven; access is restored only by the approved person, and production is neither rerun nor changed.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and sources. Start from the user's failure evidence and the run records, logs and saved position the platform keeps, and read how the load handles a refused read and when it moves its position before naming a cause. Know secrets by name only and hand any change through the source's settings, never by value. Treat as an access failure what the approved rule names, including a refusal partway through a run. Class each run per resource against the source's own evidence for its period, and build each window from the positions the runs recorded, not a single failure date. Where evidence allows, reproduce the old code first so the recovery starts from the position production really holds. Fix the load so a refused read fails or alerts as approved and the position moves only after a complete read; unit-test the refused read, the retry of its window and the recovery bounds. Ask the approved person to restore access, naming exactly what to change, and wait for their word; where approved, the pull request may open first with the recovery marked unproven. Then run the recovery off production as approved, compare the landed window with a source listing or count apart from the recovery's read, where one exists, run it again, and run the next regular load. Where approved, rebuild the relations on the load in the sandbox and compare their rows with values from the source. Open the pull request or handover with the ordered recovery steps.

### Compose

- diagnosing
- add-or-update-source
- generating-dlt-pipeline
- dlt-unit-testing
- running-dlt-in-sandbox
- ingestion-data-testing
- running-dbt-in-sandbox
- verifying
- shipping

### Ask first

- If not given, which load and resources are in scope, from which run or date to look, and what evidence tells a run the source refused from one where it held nothing, such as the source's own counts per period, its error records or the owner's word?
- Who restores access, by changing what (a secret by name, a network or allowlist rule, a connection limit), through which channel, and how will they confirm it is done?
- Which key identifies a record in the recovery; does each record land at its latest source version only or with every version it had in the window; and how is a record the source deleted inside the window shown, where the source can show it?
- Is the window recovered by a bounded re-read that leaves the saved position alone, by moving the position back to the window's start, or by a wider re-read where the source cannot read by window; when does it run relative to the regular schedule; and where off production is it proved?
- What happens to window records the source no longer serves: reported unrecoverable, or also escalated to the source's owner, and through which channel?
- Which responses count as an access failure, such as 401, 403, 429, a timeout, or a success carrying an error or a scope-limited empty page; should the next one fail the run or hold the saved position and alert, through which channel; and may the load retry first, how often?
- Which relations built on the load define correct again, from which independent source of truth, and are they rebuilt here or handed over as unverified?
- May the pull request open while access is still broken or a cause inconclusive; may record values appear in the pull request, the change record or a fixture; and where may captured or recovered copies outside production live, and for how long?

### Guardrails

- Never ask for, read, write, log, commit or post a credential value; name the secret or rule a person must change, and leave the change to them.
- Do not change a network, firewall, allowlist or connection setting outside the repository yourself; hand the change to the approved person.
- Do not move the load's saved position past a window whose read did not finish, and do not move it back except by the approved recovery.
- Do not class a run that landed nothing as part of the window, or as genuinely empty, without the approved evidence.
- Do not let a response the approved rule counts as an access failure pass as an empty run: it fails the run or raises the approved alert, and a retry never hides a failure it could not clear.
- Do not read or land more than the approved recovery covers, and do not land it from an exported file or another source; an export belongs to file-drop-to-bronze.
- Do not claim a record recovered that the source no longer serves, or a window complete that the run records cannot bound.
- Do not copy record values or captured source copies into the repository, change record or pull request unless approved, and keep any approved copy to its approved place and duration.
- Do not restore access, deploy the fix, run the recovery or rerun the load in production, and do not claim the next scheduled run passes; the pull request or the handover is the stop-line.

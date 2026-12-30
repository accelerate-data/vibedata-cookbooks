---
id: restore-source-access-and-backfill-cursor-gap
title: Fix a dlt API load that lost source access, backfill the window its cursor skipped, and surface the next failure
trigger:
  - A dlt load of an API failed, or kept finishing green while landing nothing, after its credential expired or was revoked.
  - A network, firewall, allowlist or connection-limit change cut a dlt load off from its API, and reports built on it went short.
  - Access to an API source is back, but the records from the days it was broken never landed.
description: Name why a dlt API load lost access and each window its saved positions moved past without landing records, hand the access fix to a person, prove in an approved non-production run that the approved recovery lands every record the source still serves for those windows without duplicates, make the next access failure visible without moving a position, and hand over the recovery.
pitch: Find why the API load lost access and which records it silently skipped, recover them with no duplicates, and make the next break visible.
search_title: Restore source access and backfill skipped records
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
    - snowflake
  tools:
    - dlt
qualifiers:
  - Needs the existing dlt load, its run records and saved position, and a non-production target.
  - Needs a person who can restore access, such as by rotating the load's secret or changing the network path.
  - Records the source no longer serves stay unrecoverable; loading them from an export belongs to file-drop-to-bronze.
  - Stops at a fix pull request or handover with a recovery step for a person; production is not rerun.
  - A failure caused by a change in the API's structure belongs to fix-dlt-load-after-source-change.
  - Counts that moved after green loads for another cause belong to fix-volume-anomaly-after-successful-load.
  - Restating a window after a business rule changed belongs to bounded-partition-backfill.
  - Covers an existing dlt API load; building one is api-to-bronze-incremental-contract; database or file loads are out.
  - On Snowflake the API needs an external access integration, and its credential a SECRET the load names.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - fix-dlt-load-after-source-change
  - fix-volume-anomaly-after-successful-load
  - bounded-partition-backfill
  - api-to-bronze-incremental-contract
  - file-drop-to-bronze
  - source-freshness-sla
evidence:
  features:
    - diagnosing
    - generating-dlt-pipeline
    - verifying
    - shipping
  evals: []
---

## Prompt

Find why the dlt load <load_name> of <source_name> lost access, starting from <failure_evidence>. Name the cause with evidence and say exactly what a person must change to restore access, without handling any credential value. Class each run since the last complete one, per saved position, as landed, partly landed, refused or failed, or genuinely empty on the approved evidence, and name each window that saved position moved past without landing records, by start and end. Fix the load so each response the approved rule counts as an access failure is visible as approved and never moves a saved position past unread records. Once the approved person restores access, recover each window in an approved non-production run so each record the source still serves for it lands once per approved version and key, a second run over an unchanged source changes nothing, and the next regular run resumes with no gap or duplicate. Where approved, show that <downstream_relations> return the rows the source justifies. Where approved, open a pull request with the cause, windows, fix, ordered recovery steps for a person and what is unproven. Do not restore access yourself or rerun production.

## Verified by

- The access cause is named with its evidence, such as the refusal the source returned, the runs that met it and when it began; a cause the evidence cannot establish is reported inconclusive, and the handover names what to change, such as a secret by name, never a credential value.
- Each run since the last that read its window in full is classed per in-scope saved position as landed, partly landed, refused or failed, or genuinely empty on the approved evidence; a run shown empty adds nothing to the window, and one whose class cannot be shown is unproven, handled as approved.
- Each saved position's skipped windows are named by start and end, from the classed runs and that position's history, covering what a refused or partly read run moved past, or the outcome states it never passed unread records; a part the records cannot bound is unproven.
- With access restored, in the approved non-production run each record the source still serves for each window lands once per approved version and key, edges included, checked against a source listing or count apart from the recovery's read, or unseen misses are named unprovable.
- Records or versions the source no longer serves for a window are named unrecoverable with evidence, never invented or counted as landed; deletions follow the approved rule or are named undetected; records outside the windows stay as they were unless the approved recovery covers them.
- With access restored, rerunning the recovery over an unchanged source adds, removes and changes nothing, and the next regular run resumes from the approved saved position, lands only what its cursor rule selects, duplicates none at the edge; without access, all three are unproven.
- In whatever order the recovery and the regular runs go, no recovered record replaces a version of it already landed that the approved version order ranks newer.
- Where a saved position had already passed its window, the outcome states that restoring access alone does not recover it, and the recovery step for a person carries the approved recovery with its exact bounds and its order relative to the regular schedule.
- After the fix, a response the approved rule counts as an access failure, replayed off production and not cleared by an approved retry, fails the run or raises the approved alert, moves no saved position past a record it did not read, and the next complete run recovers it whole without duplicates.
- Where approved, the relations built on the load return rows equal to values derived from the source for the window, not from the recovered load; otherwise they are named unverified and their rebuild is handed over.
- Where approved, the pull request or handover states the cause, its evidence, the classed runs, the windows, the fix, the recovery steps in order and what remains unproven; access is restored only by the approved person.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and sources. Start from the user's failure evidence and the run records, logs and saved positions, and read how the load handles a refused read and when it moves its position before naming a cause. Treat as an access failure what the approved rule names, including a refusal partway through a run. Class each run per saved position against the approved evidence, and build each window from the positions the runs recorded, not one failure date. Reproduce the old code's failure off production where evidence allows, and start the recovery proof from production's saved positions and landed rows, read or copied as approved, else it is unproven; exercise both orders of recovery and regular run where the schedule allows. Fix the load so a refused read fails or alerts as approved and the position moves only after a complete read; unit-test the refused read, its window's retry and the recovery bounds. Ask the approved person to restore access, naming exactly what to change, and wait for their word, or where approved open the pull request first with the recovery marked unproven. Then run the recovery off production as approved, compare each landed window with a source listing or count apart from the recovery's read where one exists, rerun it, and run the next regular load. Where approved, rebuild the relations on the load and compare their rows with source-derived values. Open the pull request or handover with ordered steps.

### Compose

- diagnosing
- add-or-update-source
- generating-dlt-pipeline
- reconciliation
- verifying
- shipping

### Ask first

- If not given, which load, resources and saved positions (such as one per account) are in scope, from which run or date, what evidence tells a refused run from an empty one (source counts, error records, the owner's word), and is a run of unproven class re-read with the window or reported only?
- Who restores access, by changing what (a secret by name, a network or allowlist rule, a connection limit), through which channel, and how will they confirm it is done?
- Which key identifies a record and which field orders its versions in the recovery; does each record land at its latest version only or with every version in the window; and how is a source-deleted record shown, where the source can show it?
- Is the window recovered by a bounded re-read that leaves the saved position alone, by moving the position back to the window's start, or by a wider re-read where the source cannot read by window; when does it run relative to the regular schedule; and where off production is it proved?
- What happens to window records the source no longer serves: reported unrecoverable, or also escalated to the source's owner, and through which channel?
- Which responses count as an access failure, such as 401, 403, 429, a timeout, or a success carrying an error or a scope-limited empty page; should the next one fail the run or hold the saved position and alert, through which channel; and may the load retry first, how often?
- Which relations built on the load define correct again, from which independent source of truth, and are they rebuilt here or handed over as unverified?
- May the pull request open while access is still broken or a cause inconclusive; may record values appear in the pull request, the change record or a fixture; and where may captured or recovered copies outside production live, and for how long?

### Guardrails

- Never ask for, read, write, log, commit or post a credential value; name the secret or rule a person must change, and leave the change to them.
- Do not change a network, firewall, allowlist or connection setting outside the repository yourself; hand the change to the approved person.
- Do not let the fixed load or the recovery move a saved position past records it did not read, or move one back except by the approved recovery; the old code runs only off production.
- Do not class a run that landed nothing as part of a window, or as genuinely empty, without the approved evidence; one whose class cannot be shown follows the approved rule and stays named unproven.
- Do not let the fixed load pass a response the approved rule counts as an access failure as an empty run: it fails the run or raises the approved alert, and a retry never hides a failure it could not clear.
- Do not read or land more than the approved recovery covers, and do not land it from an exported file or another source; an export belongs to file-drop-to-bronze.
- Do not claim a record recovered that the source no longer serves, or a window complete that the run records cannot bound.
- Do not copy record values or captured source copies into the repository, change record or pull request unless approved, and keep any approved copy to its approved place and duration.
- Do not restore access, deploy the fix, run the recovery or rerun the load in production, and do not claim the next scheduled run passes; the pull request or the handover is the stop-line.

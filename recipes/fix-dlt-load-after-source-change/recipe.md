---
id: fix-dlt-load-after-source-change
title: Fix a dlt API load after a source structure change, prove recovery and consumers off production, flag the next change
trigger:
  - A dlt load of an API failed, or finished green, after the API added, removed, renamed or retyped a field.
  - Records are refused or columns went null after an API changed shape, and reports built on the load no longer match the source.
  - The source's owner announced a new API version or response shape that the source now serves, and the load has to take it.
description: Name each structural change an API made to what a dlt load reads, change the load to take it as approved, prove in an approved non-production run that the records it refused, missed or landed wrongly are recovered within scope and the approved relations built on it return the right rows, hand over the recovery step for a person to run, and leave a per-run check that reports the next change.
pitch: Find what the source changed, fix the dlt load, prove in an approved non-production run the approved reports are right again and get warned next time.
search_title: Repair a dlt load after a source schema change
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
  - bronze_table
  - rejected_records
  - schema_change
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
  - Needs the existing dlt load, the source's current structure (sample, schema or live read) and a non-production target.
  - Needs the relations built on the load's tables, so their rows can be checked.
  - Stops at a fix pull request and a recovery step for a person to run; production is not rerun.
  - Building a new load or its schema contract belongs to api-to-bronze-incremental-contract and its source-type siblings.
  - A failed dbt run with no load change belongs to fix-failed-dbt-run.
  - A breaking change to a published relation, planned or forced by the source, belongs to versioned-data-contract-cutover.
  - Covers a dlt load of an API; repairing a file or database load after its layout changed is outside this Recipe.
  - Reports changes from the records the load reads; a field the source never returns cannot be shown absent.
  - A change of meaning or unit with the same name and type is outside what the check can show.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - api-to-bronze-incremental-contract
  - file-drop-to-bronze
  - database-tables-to-bronze
  - fix-failed-dbt-run
  - versioned-data-contract-cutover
evidence:
  features:
    - diagnosing
    - generating-dlt-pipeline
    - verifying
    - shipping
  evals: []
---

## Prompt

Find what changed in the structure of <source_name> and fix the dlt load <load_name> that broke on it or quietly landed different data, starting from <failure_evidence>, such as a failed run, refused records or a mismatching report. Compare what the source serves now with what the load last landed and name each change by resource and field path as added, removed, renamed or retyped, with the evidence. Change the load so each change is absorbed as approved, keeping the published columns of <downstream_relations> unless a change is approved. Recover, within the approved scope, each record the load refused, missed or landed wrongly since the change without losing or duplicating any, and show that <downstream_relations> return the rows the source and approved rules justify. Add a per-run check that reports the next structural change while the load stays green. Open a pull request, where approved, with each change, its evidence, the recovery for a person to run and what is unproven. Report a change that cannot be established as inconclusive and raise one the repository may not absorb, with the evidence, in the approved channel or ready to send. Do not land the fix or rerun production.

## Verified by

- Each structural change between what the source serves and what the load last landed, even a whole resource, is named by resource and field path as added, removed, renamed or retyped, with its evidence; one the evidence cannot show is inconclusive, and a field never returned is not claimed absent.
- A rename is reported as one only on the approved evidence, such as values agreeing on shared keys after any approved conversion, or the source owner's documentation; otherwise it is a removal plus an addition, and no mapping is applied unless approved.
- Each change follows the approved rule: an added field lands, waits or is refused; a removed field follows its approved disposition (null and flagged, stop, or a labelled carry-forward), never an invented value; a value that cannot be converted stays visible, never silently nulled or coerced.
- Where a removed field is nulled, that null can be told from a null the source sent, by a record of the field, the first run that lacked it and the evidence.
- In the approved run, each in-scope record the load refused, missed or landed wrongly since the change ends landed correctly, held as approved or shown unrecoverable, with its reason; none is lost or duplicated bar an approved version; others are counted with reason; the rest is unproven.
- In that run, rerunning the fixed load with no new source records and no structural change leaves landed rows and refused records as they were and adds no new change entry; a change not yet absorbed shows as still open, not new.
- Where the source still serves it, the fixed load reads the previous structure unless its removal is approved, and the outcome states which structures it reads.
- In the approved non-production run, the approved relations on the load keep published columns, types and grain bar an approved compatible change, and their rows equal values derived from the source and approved rules, not the fixed load, exclusions counted by reason; others are named unverified.
- A change that only hides the symptom is not a fix: dropping or renaming a published column, relaxing a published relation's contract or a test, or leaving records out of a report fails unless that exact compatible change is approved; a breaking one goes to versioned-data-contract-cutover.
- A structural change in the records a run reads that leaves the load green is reported by the per-run check with its field and run, and the load reports only or stops as approved; a reported change is not new again; an escalated or inconclusive one stays open until settled; no change reports none.
- Each change the approved boundary does not let the repository absorb gets no workaround; its escalation, with the evidence, is raised in the approved channel where the agent can use it, or prepared for a person to send, and the outcome says which.
- Where approved, the pull request states each change, its evidence, the fix, the recovery step for a person to run, the downstream results and what remains unproven; otherwise the escalation carries the same. Production is neither rerun nor changed.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and sources. Start from the failure evidence the user gives and the run records the platform keeps. Establish what the source serves now and what the load last landed, compare them field by field including kinds of value, and read the refused records and the load's saved position before naming a cause. Test a rename against the values both versions carry on shared keys rather than the names. Decide absorb or escalate against the approved boundary before changing code, and keep the load able to read the previous structure unless its removal is approved. Work out which records the load refused, missed or landed wrongly since the change, and recover exactly those on the approved path without widening to records the approved scope leaves out. Unit-test the load's handling of each change and check the landed data with the source's own counts; rebuild the relations built on the load, building dbt models in the sandbox where they are dbt models, and compare their rows with values derived from the source, not from the fixed load. Reproduce the failed load on the old code first, where evidence allows, and show a no-change rerun leaves everything as it was. Open the pull request with the evidence or raise the escalation.

### Compose

- diagnosing
- discovering-source-schema
- generating-dlt-pipeline
- dlt-unit-testing
- running-dlt-in-sandbox
- running-dbt-in-sandbox
- ingestion-data-testing
- verifying
- shipping

### Ask first

- If not given, which resources are in scope; what counts as the current structure, by nested path, and its evidence; from which run or date to look; and what share of records makes a field removed or retyped rather than bad rows?
- For an added field: land, wait or refuse, and who may see personal or sensitive data in which consumer-facing relations? For a removed one: null and flagged, or stop and escalate; may any earlier value be carried forward?
- Is a rename or changed value form mapped, on what evidence and rule; is a value that cannot convert refused visibly, held aside or escalated; and must the load keep reading the previous structure, for how long?
- Which records does recovery cover, from which point; may it reach records the load never saw before the change; in which non-production environment; and does an earlier refusal of a record that now lands stay as history?
- Which relations define correct again, from which independent source of truth, and which records or periods are outside that check, listed or counted; may a compatible published column, type, test or contract change be made here (a breaking one goes to versioned-data-contract-cutover)?
- If a changed field is the load's key or cursor, or a resource has no key, how are identity, saved position and dedup kept; and is a row landed wrongly replaced in place, kept as a labelled new version or removed, given the write mode?
- Which changes may the repository absorb and which go to the source's owner, through which channel; may its pull request open while another change is escalated or inconclusive; does the per-run check report only or stop the load?
- May record values appear in the pull request, the change record or a fixture, and where may captured copies live and for how long?

### Guardrails

- Do not map one field to another because their names look alike; a mapping needs the approved evidence.
- Do not null, coerce, default or carry forward a value to get records through; each follows the approved disposition and stays visible.
- Do not drop or rename a published column, relax a published relation's contract or a test, or leave records out of a report to make it match, unless that exact compatible change is approved; a breaking one goes to versioned-data-contract-cutover.
- Do not move the load's saved position or re-read more than the approved recovery covers; a recovery lands only the records the approved scope includes.
- Do not expose a new field holding personal or sensitive data to consumer-facing relations unless approved.
- Do not ship a speculative fix for a change that was not established; report it inconclusive.
- Do not claim the per-run check proves a change absent that the records the load reads cannot show.
- Do not copy record values, refused-record payloads or captured source copies into the repository, change record or pull request unless approved, and keep any approved copy to its approved place and duration.
- Never commit or post a credential or secret, including one quoted in a log.
- Do not land the fix, rerun or change production, or run the recovery against it, and do not claim the next scheduled run passes; the pull request or the escalation is the stop-line.

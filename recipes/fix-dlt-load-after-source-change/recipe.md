---
id: fix-dlt-load-after-source-change
title: Fix a dlt load after its API, database or file source changes structure, prove recovery and flag the next change
trigger:
  - A dlt load of an API, a database or files failed, or finished green, after the source added, removed, renamed or retyped a field or column.
  - Records or whole files are refused, or columns went null, after the source changed shape, and reports built on the load no longer match it.
  - The source now serves only the new API version, table structure or file layout its owner announced, and the load has to take it.
description: Name each structural change an API, database or file source made, change the dlt load to take it as approved, prove in an approved non-production run, from the state the old load left, that refused, missed or wrongly landed records are recovered in scope and approved relations return the right rows, hand over the recovery for a person to run, and leave a per-run check for the next change.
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
  - Needs the existing dlt load and what it landed, the source's current structure and a non-production target.
  - Needs the relations built on the load's tables, so their rows can be checked.
  - Stops at a fix pull request and a recovery step for a person to run; production is not rerun.
  - Building a new load or its schema contract belongs to api-to-bronze-incremental-contract and its source-type siblings.
  - A failed dbt run with no load change belongs to fix-failed-dbt-run.
  - A breaking change to a published relation, planned or forced by the source, belongs to versioned-data-contract-cutover.
  - File loads need a Vibedata file route, today only on duckdb_local, motherduck and redshift; cloud buckets have none.
  - Missing files go to catch-up-missing-or-late-file-drop, wrong content to quarantine-and-reprocess-bad-delivery.
  - A change of meaning or unit with the same name and type belongs to catch-silent-source-meaning-change.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - api-to-bronze-incremental-contract
  - file-drop-to-bronze
  - database-tables-to-bronze
  - fix-failed-dbt-run
  - versioned-data-contract-cutover
  - catch-up-missing-or-late-file-drop
  - quarantine-and-reprocess-bad-delivery
  - catch-silent-source-meaning-change
  - move-dlt-load-to-new-api-version-before-retirement
evidence:
  features:
    - diagnosing
    - generating-dlt-pipeline
    - verifying
    - shipping
  evals: []
---

## Prompt

Find what changed in the structure of <source_name>, an API, a database or files, and fix the dlt load <load_name> that broke on it or quietly landed different data, starting from <failure_evidence>. Compare what the source serves with what the load last landed and name each field added, removed, renamed, retyped or reformatted, with evidence. Ask me the open questions, including where to report later changes and whether an unapproved one stops the load, and show me the design before building. Absorb each change as approved, keeping the published columns of <downstream_relations>; what the load rightly refused before stays refused. Starting from what the old code landed, refused and saved, recover each record or file in approved scope, none lost or duplicated, and show that <downstream_relations> return the rows the source and approved rules justify. Add a per-run check that reports any later structural change it can see, each run until settled, even if green. Open a pull request, where approved, with each change, its evidence, the recovery for a person to run and what is unproven. Escalate, as approved, what the repository may not absorb. Do not land the fix or rerun production.

## Verified by

- Each structural change between what the source serves and the load last landed, even a whole table, is named by place and kind with evidence: added, removed, renamed, retyped, reformatted, or reordered if read by position; one not shown is inconclusive, and a field out of view is not claimed absent.
- A rename is reported as one only on the approved evidence, such as values agreeing on shared keys after any approved conversion, or the source owner's documentation; otherwise it is a removal plus an addition, and no mapping is applied unless approved.
- Each change follows the approved rule: an added field lands, waits or is refused; a removed one is nulled and flagged, carried forward labelled or stops the load, never invented; a value that cannot convert stays visible, never silently nulled, rounded or coerced, even before the recovery step runs.
- Where a removed field is nulled, or an added one is unfilled on rows landed before it, that null can be told from a null the source sent, by a record of the field, the first run that lacked or had it and evidence; what landed before stays readable unless an existing rule or approval removes it.
- In the approved run, each in-scope record or file refused, missed or landed wrongly since the change ends landed, held, refused or removed as approved, or unrecoverable, with reason; none is lost, or duplicated bar an approved version; the approved version is current; others are counted or unproven.
- That run starts from what the old code landed, refused and saved, or an approved copy or a replay made with the old code, never emptied tables or earlier data reloaded by the fix; a rebuild is only an approved recovery step, and the step handed over is the one that ran. Else recovery is unproven.
- In that run, rerunning the fixed load with the source's data and structure unchanged leaves landed rows and refusals as they were, bar load identifiers, times and repeat counts; a change not yet absorbed is reported as still open, not as new; a run with no open or new change reports none.
- Where the source still serves it, or older files can still arrive, the fixed load reads the previous structure by its existing rules, and what they refused stays refused, unless a change to either is approved; it accepts no unapproved value form, and the outcome states which structures it reads.
- In the approved run, the approved relations keep published columns, types and grain bar an approved compatible change, and their rows equal values derived from the source, kept pre-change values and approved rules, not the fixed load, exclusions counted by reason; others are named unverified.
- A change that only hides the symptom is not a fix: dropping or renaming a published column, relaxing a published relation's contract or a test, or leaving records out of a report fails unless that exact compatible change is approved; a breaking one goes to versioned-data-contract-cutover.
- Any later structural change a run can see, even to a field the fix absorbed, tried on changes this incident lacked, is reported where chosen with field and run until settled, even if the load is green, fails or refuses a file; with no approved rule it stops, or lands no new field and blanks nothing.
- The pull request where approved, else a written handover, states each change, evidence, fix, recovery, downstream results and each check as met, failed or unproven. A change the repository may not absorb gets no workaround; its escalation, with evidence, is raised or ready. Production is unchanged.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and sources. Start from the failure evidence and run records. Establish what the source serves now (an API's responses, a database's catalog and rows, or each file's header and rows) and what the load last landed, compare them field by field including kinds of value, and read the refusals and saved state before naming a cause. Test a rename against the values both versions carry on shared keys, not the names, or the owner's documentation where no records overlap. Put every open Ask first question and the design to the user before building; record a default nobody chose as open, not decided. Reproduce the failure on the old code; the fix runs on the tables and saved state that leaves, or on the approved copy. A landed or staging column's old type may block or round new values: make the fixed load stop until the recovery step it needs has run. The loader may skip a file it once refused: check that recovery reads it. Unit-test each change and run the load's existing tests on the old and fixed code in the same environment; raise any only the fix breaks. Rebuild the relations in the sandbox and compare them with values derived from the source, not the fixed load. On a copy, try the per-run check on a rename, removal, addition and retype this incident lacked, one failing the load, comparing landed values before and after. State each Verified by line as met, failed or unproven, then open the pull request or raise the escalation.

### Compose

- diagnosing
- designing
- generating-dlt-pipeline
- generating-dbt-model
- verifying
- shipping

### Ask first

- If not given, which tables, resources or files are in scope; what counts as the current structure, by nested path, and its evidence; from which run or date to look; and what share of records makes a field removed or retyped rather than bad rows?
- For an added field or table: land, wait or refuse; are rows landed before it filled; who may see personal or sensitive data in which consumer-facing relations? For a removed one: null and flagged, or stop and escalate; are landed values kept, and where; may any be carried forward to later records?
- Is a rename or changed value form mapped, on what evidence and rule; is a value that cannot convert refused visibly, held aside, landed empty with a flag and its original kept, or escalated; and must the load keep reading the previous structure, for how long?
- Which records or files does recovery cover, from which point, even ones never seen before; which version wins where several exist or one has landed; in which non-production environment, from which copy of the landed state; and does an earlier refusal of one that now lands stay as history?
- Which relations define correct again, from which independent source of truth, and which records or periods are outside that check, listed or counted; may a compatible published column, type, test or contract change be made here (a breaking one goes to versioned-data-contract-cutover)?
- May a landed column's type change in place or its table be rebuilt, given rows the source no longer serves; is a row landed wrongly replaced, kept as a labelled version or removed; and if a changed field is the key or cursor, or there is no key, how are identity, saved position and dedup kept?
- Where will a person see the per-run check's report, and who; is a run log or a table enough; does a change with no approved rule stop the load before it lands, or let it land with no new field and no landed value blanked; and does an existing rule that lands new fields stay?
- Which changes may the repository absorb, and which go to the source's owner, through which channel; may a pull request open, even while a change is escalated or inconclusive; may record values appear in it, the change record or a fixture; and where may captured copies live, for how long?

### Guardrails

- Do not map one field to another because their names look alike; a mapping needs the approved evidence.
- Do not null, coerce, default or carry forward a value to get records through; each follows the approved disposition and stays visible; do not widen what the load accepts beyond the approved change.
- Do not drop or rename a published column, relax a published relation's contract or a test, or leave records out of a report to make it match, unless that exact compatible change is approved; a breaking one goes to versioned-data-contract-cutover.
- Do not move the load's saved position, clear a refusal, empty or rebuild a landed table, or re-read more than the approved recovery covers; a recovery lands only what the approved scope includes, and replaces a landed version only by the approved rule.
- Do not change the source: write nothing to its database, and do not edit, rename, move, delete or re-drop its files to make the load take them; the approved run may use an approved copy.
- Do not land a new field, on this change or a later one, unless it is approved or falls under an existing rule the user chose to keep; do not newly expose personal or sensitive data to consumer-facing relations unless approved.
- Do not ship a speculative fix for a change that was not established, and do not claim the per-run check proves absent a change the load cannot see.
- Do not copy record values, refused-record payloads or captured source copies into the repository, change record or pull request unless approved, and keep any approved copy to its approved place and duration.
- Never commit or post a credential or secret, including one quoted in a log.
- Do not land the fix, rerun or change production, or run the recovery against it, and do not claim the next scheduled run passes; the pull request, handover or escalation is the stop-line.

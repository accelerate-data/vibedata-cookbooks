---
id: retire-unread-models-sources-exposures
title: Retire the dbt models, sources and exposures nothing reads, with evidence for each and compared outputs unchanged
trigger:
  - A dbt project has collected models and sources for years, nobody can say which ones anything still reads, and nobody dares delete them.
  - The nightly build keeps building and testing tables whose reports or owners have gone.
  - An exposure still names a dashboard nobody has opened, and it is keeping its models alive.
  - Someone proposes deleting old models and has to show that no report, script, extract or analyst still reads them.
description: List every in-scope model, snapshot, source and exposure with the readers found in the code and in usage evidence, retire from the project those the approved rules show nothing reads, keep the rest with a reason, prove what remains builds and the compared outputs return the same rows in the approved scope, and show the way back; deployed tables are not dropped.
pitch: Remove the dbt models, sources and exposures nothing in the searched scope reads, with evidence for each and proof that the compared outputs are unchanged.
search_title: Retire unused dbt models, sources and exposures
job_category: maintain
area: transformation
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - dbt_model
  - dbt_snapshot
  - source_table
  - exposure
  - usage_log
  - reference_inventory
  - approved_baseline
  - follow_up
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
  - Needs a dbt project that builds today, and usage evidence as landed tables or query history the Intent can read.
  - Gaps in usage evidence leave readers unseen; objects stay unproven unless a named person accepts the gap.
  - A platform's own query history may be shorter than the window; longer windows need history landed over time.
  - Code only; dropping deployed tables, revoking grants and changing loaders or schedules stay with a person.
  - Measures in a semantic model belong to prune-unused-measures-from-semantic-model.
  - An old version with a replacement belongs to retire-superseded-contract-version.
  - Legacy database objects outside dbt belong to inventory-legacy-database-over-mcp.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - prune-unused-measures-from-semantic-model
  - retire-superseded-contract-version
  - assess-consumer-impact-before-relation-change
  - inventory-legacy-database-over-mcp
  - prove-dbt-change-safe
evidence:
  features:
    - capturing-requirements
    - designing
    - planning
    - profiling-source-data
    - evaluating-dbt-project
    - running-dbt-in-sandbox
    - verifying
  evals: []
---

## Prompt

Retire the models, snapshots, sources and exposures in <project_scope> that nothing reads. List every one with the readers found in <reader_scope> and in <usage_evidence> over <usage_window>, and decide for each whether it is retired, kept, pending or unproven under the approved rules. Show the evidence behind each retirement, the reads that were left out and why, and what the evidence does not cover. Remove the approved objects from the project, leave their deployed tables in place, and prove that the remaining project builds and tests with no new failure in the approved build scope and that the kept objects in the approved comparison return the same rows as before, and name what was not built or compared. Show that the approved objects can be brought back, including any history a rebuild cannot recreate. Deliver the changes as code with the inventory, the owners still to ask, and what a person must do before each table can be dropped.

## Verified by

- Every model, snapshot, source and exposure in the approved scope appears once with its readers, named or counted as approved, the places searched and one reasoned disposition: retired, kept, unproven, or pending with its earliest removal date; objects outside the scope are counted and unchanged.
- Each retired model, snapshot or source has no counted reader in the approved places or usage evidence, or only readers retired with it; one read by a kept, pending or unproven object, or named by a kept object's test, is never retired. One with no table or view rests on the code search and says so.
- Each retired exposure rests on the approved evidence that its use has ended, such as its owner's confirmation, or on the approved rule for an owner who is missing or does not reply, shown as such; otherwise it stays and counts as a reader of what it names.
- Each object with a table or view shows the dates, user groups and kinds of read its usage evidence covers. An unread one with a gap in these for the approved window, or an approved place not searched, is unproven and stays, unless the approved acceptor accepted that gap for it by name, as recorded.
- Each logged read is tied to an object by its full name, past names included, even where only the query text names it; a same-named object elsewhere is listed as not counted, and a read that cannot be tied to one object counts as a read of each candidate unless approved otherwise.
- Reads the approved rules leave out, such as the project's own builds, and known reads outside the window are shown beside the object with their count and dates.
- The search is shown to find a known reader of any project object in each kind of place that has one; a kind with none, or a place that could not be read, is reported as such, and no object is called unread there.
- The remaining project parses, and builds and tests with no new failure in the approved build scope; no model, test, exposure or other dbt reference points to a retired object, and any mention left, such as a loader that fills its table or an approved record, is listed.
- Each kept object in the approved comparison has the same columns and rows as before on the same input, apart from approved, listed columns that change on every run; kept objects not built or compared are counted and reported as unproven; no kept definition is edited unless approved and listed.
- No deployed table is dropped: each is listed as not refreshed or still filled, by what, and as staying with no drop planned or with its approved earliest drop date, who drops it and the approved read re-check before then; history no rebuild recreates needs an approved copy or accepted loss first.
- For the approved objects, restoring the code brings them back with the rows they had, compared the same way; one that keeps history continues from its surviving table with earlier versions intact when the input changes, and changes missed while retired are stated; a restore not tried is unproven.
- The outcome names the owners still to answer and the readers it cannot see, and describes no retirement as safe for them.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and approved requirements, and resolve only what they leave open. List the in-scope objects from the project itself, then look for readers of each across the approved places, such as downstream models, tests, exposures, semantic definitions, contracts, scripts, jobs, outside views and other repositories. Profile the usage evidence before relying on it: which schemas, users and dates it covers, which reads it never records, whether the object list can be blank, and which reads are the project's own runs. Prove the search on a reader you already know. Work back from the ends of the lineage, so an object read only by retired objects can be retired with them. Put the full list, with evidence and gaps, to the user before removing anything, and ask each exposure's owner through the user. Before the first edit, build the unchanged project and record the kept objects' columns and rows. Remove the approved objects with their own tests and descriptions, build and test again on the same input, and compare. Try the way back in the sandbox: restore the code, compare with the baseline, run a history-keeping object against its surviving table with a changed input, then return to the retired state. Never write to a deployed table to do this. Report every kept and unproven object with its reason, and list as follow-up any defect found and any seed or macro left unused.

### Compose

- capturing-requirements
- designing
- planning
- profiling-source-data
- evaluating-dbt-project
- running-dbt-in-sandbox
- verifying

### Ask first

- If unresolved, which parts of the project and which kinds of object are in scope, and which places may be searched for readers, such as scripts, jobs, report definitions, views outside the project, open branches and other repositories?
- If unresolved, what usage evidence exists, which users and schemas does it cover, does it miss reads such as data shares or direct file reads, may readers be named, and how long a window catches month-end, quarter-end and year-end readers?
- If unresolved, when an approved place cannot be searched, the usage evidence misses part of the window, some users or some kinds of read, or a read cannot be tied to one object, is the object kept as unproven, or may a named person accept the gap?
- If unresolved, which reads do not count as use, such as the project's own builds, documentation runs, monitoring or one-off exploration, and which unread objects stay anyway, such as one newer than the window, awaiting launch or held for audit or legal reasons?
- If unresolved, what evidence ends a declared exposure with no observed use, such as its owner's word or a deleted report, who is asked, and what happens when the owner is missing or does not reply?
- If unresolved, are objects read only by each other retired together, is an object removed at once or marked and kept pending for a notice period, and what record stays in the project?
- If unresolved, how long does a retired object's table stay, does any cleanup job drop it sooner, who re-checks reads before it is dropped and who drops it, must history that cannot be rebuilt be copied first and where, and who changes a loader that keeps filling it?
- If unresolved, how much of the project is built, which kept objects are compared, at what precision and without which run-time columns, which retired objects must be shown to come back, and where may baseline copies live and for how long?

### Guardrails

- Do not treat silence in usage evidence as proof that nobody reads an object when the evidence misses its schema, some users, some kinds of read or part of the window.
- Do not retire an object that a kept, pending or unproven object reads.
- Do not remove a pending object without checking its readers again on or after its earliest removal date.
- Do not edit or repoint a kept object, script or exposure to make a retirement possible unless the user approved it.
- Do not remove an object a published contract names; report the contract and its owner.
- Do not invent an owner's answer; an owner who has not replied is listed as still to ask.
- Do not drop or overwrite a deployed table, and do not run a retired snapshot from an empty table in place of its surviving one.
- Do not leave out a read without listing it and the approved rule that leaves it out.
- Do not mute, skip or delete a kept object's test to get a clean build or to clear a retirement.
- Do not commit usage extracts or baseline copies, or name individual readers, unless approved.

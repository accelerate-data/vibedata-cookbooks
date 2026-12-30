---
id: incident-postmortem-and-recurrence-check
title: Close out a fixed incident with a postmortem and a check tested on its bad data where kept and on today's data
trigger:
  - A data incident is fixed and shipped, and nobody has written down what happened, what it hit or for how long.
  - The fix restored the figures but added nothing that would catch the same defect next time.
  - The team wants proof that the new check fails on the incident's own bad data and passes on today's data.
description: Write the postmortem of a data incident whose fix has shipped, from its records and data, with each cause, the impact found by lineage, exposure, timeline, fix and what remains to do, and add a check for each approved defect at the approved point and severity, shown failing on the incident's state where it can be rebuilt and passing on today's data bar approved flags, in one pull request.
pitch: Turn a shipped fix into a postmortem and a check that would have caught it, tested on the incident's own bad data where it is kept.
search_title: Write a postmortem and test for a repeat incident
job_category: fix
area: data-quality
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - incident
  - postmortem
  - root_cause
  - dbt_test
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
  - Needs the shipped fix and its records, such as a Case record, an Issue or the fix pull request.
  - Needs the incident's bad inputs kept or reproducible; otherwise the check's failing run is unproven.
  - An incident not yet fixed belongs to fix-failed-dbt-run or another fix Recipe.
  - Covers wrong or missing figures; an access or personal-data exposure incident is out of scope.
  - A defect an existing check already guards reuses that check, proven on the incident's state; no duplicate.
  - Adds a dbt test or contract; a freshness limit belongs to source-freshness-sla, a load's per-run check to its Recipe.
  - Sets up no scheduled monitor or alert; the check runs where the approved build runs it.
  - Correcting published history after the fix belongs to bounded-partition-backfill.
  - Stops at a pull request; it sends no postmortem, notice or alert and changes no production run.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - fix-failed-dbt-run
  - triage-failing-dbt-test
  - fix-volume-anomaly-after-successful-load
  - fix-dlt-load-after-source-change
  - source-freshness-sla
  - bounded-partition-backfill
evidence:
  features:
    - capturing-requirements
    - designing
    - generating-dbt-model
    - verifying
    - shipping
  evals: []
---

## Prompt

Close out the incident recorded in <incident_record>, whose fix shipped in <fix_change>: write a postmortem from its records and the data that states each cause, the outputs and consumers it reached by lineage with the wrong or missing and correct figures, how long they were visible and how long it took to notice, the timeline and the fix, and says what is still to be done; then add a check for each approved defect at the approved point and severity, written against the defect rather than the incident's own keys or dates unless approved, and show it failing on <incident_bad_inputs> as they stood at the approved replay point, such as when the wrong figures were first published, or on an approved labelled reproduction, or report that run unproven, and passing on today's data bar approved flags, all in one pull request for a person to review.

## Verified by

- The postmortem sits at the approved path in the pull request, as a draft for a person to post where approved, and cites the incident's records; each date in it comes from the records or data, is labelled inferred with its basis, or is stated unknown.
- The postmortem states each cause, contributing ones included, with its evidence or as inconclusive, the outputs and consumers reached by lineage, the timeline and the fix, and, where the check uses a reference, how long a defect may last before it moves it.
- Each wrong or missing figure and its correct value, by output at the approved disclosure grain, and the total effect where it adds, equal values recomputed from kept inputs under the fix's rule, not copied from the fix or check; one without kept inputs is from a named record, labelled, or unknown.
- The postmortem says when wrong or missing figures were first published, when noticed and how long they stay visible; its status names each step still to do, such as a production rebuild or telling consumers, and is not resolved while consumers see them, bar an approved closed period named.
- On the incident's state at the approved replay point, such as first publication, rebuilt as approved with inputs, tables and code as they stood, the check fails at its approved severity and names what it caught, such as keys at its grain; a unit test fails on the code then with approved given rows.
- On today's state the check passes, bar flags handled as approved; a flag showing the fix incomplete leaves the check failing, the postmortem open and the case handed back. The outcome states what the next build on today's data does with the check, such as stop the build or warn.
- The check tests the defect's signature, such as a unit or range, so the same defect on another covered key or date fails it, shown on approved planted rows or reported unproven; keys it leaves out or passes, or an approved incident-only scope, are named unguarded.
- When the check fails, consumers of the outputs it guards see what the approved behaviour gives, such as last good figures kept, shown with the approved jobs' run order where readable, else recorded as their requirement; unguarded outputs and jobs left out are named, not claimed protected.
- On today's data, each record or key the check flags is reported with its reason and handled as approved; none is excluded, and no rule, threshold or tolerance changes, to make it pass unless that exact change is approved, recorded and the failing run proven again.
- Where the incident's inputs as they stood, or the code before the fix, cannot be read, rebuilt or copied as approved, the failing run is reported unproven, not passed; a stand-in reproduction counts only where approved and is labelled.
- Each cause or defect left without a new check is named with its reason; one an existing test covers names that test, shown failing on the incident's state as a new check would be or reported unproven; no other is reported as guarded.
- The pull request adds the postmortem, the check and only what the approved check needs; the shipped fix, the incident's records, published columns, types and grain, and existing tests other than an approved change to one are unchanged, bar an approved flag column.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and sources. Read the incident's records, the fix and its verification, the repository history and the lineage from the defect before writing anything, and recompute the impact by output, key and grain from the kept inputs, so the postmortem's figures do not rest on the fix's own numbers; say what lineage cannot show, such as exports or decisions made from the wrong figures, as unknown. Establish from the records and the data when wrong figures were first published, when they were noticed and what is still to do. Name the property each defect broke and agree each check's point, severity, rule, reference and population before writing it. Within the approved copy rule, rebuild the incident's state, the inputs and stored tables as they stood at the approved replay point, such as first publication, with the code then, in the Intent's working target, never production, and run the check there and on today's state. To show reach, where copies are approved, also run it on a labelled copy with the same defect placed on another key or date, beside, never instead of, the run on the incident's own data, else report reach unproven, and show what consumers would see when it fails, in the run order the approved jobs use where it can be read. Restore the working target afterwards, name what stays unproven, then stop at the pull request.

### Compose

- capturing-requirements
- diagnosing
- designing
- generating-dbt-model
- data-contract
- dbt-unit-testing
- running-dbt-in-sandbox
- verifying
- shipping

### Ask first

- If not given, which repository path holds the postmortem and who reads it; where postmortems live elsewhere, such as a wiki, is the pull request's copy a draft for a person to post? May it show record values or only totals; are people named?
- Does the check run before the affected outputs publish, keeping last good figures but holding back ones the defect missed, or after, flagging rows in an approved column or a warning; does a failing test stop the build; which production jobs must run it, and who changes them after the pull request?
- What rule decides that data is wrong, such as a range, a ratio to a key's usual value, an allowed unit, a key property, a contract or a unit test for a logic cause; against what reference, over which window, is it kept free of the data it judges, and with what tolerance?
- Which records, keys or entities does the check cover, and how are those with little or no history treated: checked, passed or held for review? Must it catch the incident's first wrong publication, or may a later approved state do, with the exposure that leaves stated?
- The incident's bad rows may still sit in the raw data or a closed period: does the check judge the data after the fix's correction, or only loads within an approved recent window; may a closed period keep its wrong figures, named; who approves it?
- May the incident's inputs as they stood be copied to the working target or kept as a fixture, where and for how long? If they or the code before the fix cannot be read, rebuilt or copied as approved, may a labelled reproduction stand in, or is the failing run reported unproven?
- If today's or a later run flags a record, is it a genuine case, with the rule changed, the record let through on an approved exception, reported for review or the check set to warn, or a sign the fix is incomplete, handed back to the fix Recipe; who confirms it?
- If the incident had several causes or defects, which get a check; where an existing test already covers one, such as one a fix added or one at warn severity, is it proven, changed as approved or kept, and how is each defect left without a new check recorded?

### Guardrails

- Do not change the shipped fix, the incident's records or the data to make the check pass or the postmortem tidier.
- Do not key the check to the incident's own dates, keys or delivery only, unless that narrow scope is approved.
- Do not widen a threshold, exempt rows or drop a check to make today's run pass without that exact change approved and recorded, and the failing run proven again.
- Do not state an impact, date or cause the records and data do not show; a missing fact is written as unknown.
- Do not prove a data check's failing run on invented data when the incident's own bad inputs can be read and copied as approved; a planted copy only shows reach, and a unit test's given rows mirror the incident's case as approved.
- Do not rebuild the incident's state in production or leave it in a shared target; replay it only in the Intent's working target.
- Do not commit or post record values, people's names, the incident's inputs or a fixture of them unless approved, and never a credential or a secret.
- Do not rebuild production, change a production job, send the postmortem, notify consumers or raise an alert; the pull request is the stop-line.

---
id: triage-failing-dbt-test
title: Decide whether a failing dbt test catches bad data or the test or model is wrong, then fix it or handle the rows
trigger:
  - A dbt test that used to pass now fails, and nobody has said whether the data or the test is at fault.
  - A test fails right after a source added a value, feed, version or record type that the test was written before.
  - The team is about to loosen, disable or work around a failing test, or let its failing rows through, to get a green run.
description: Take one failing dbt test and decide for each group of failing rows or values whether the data is bad or not yet arrived, the test is out of date, the model logic is wrong, the difference is environmental or the cause is unproven, with evidence; ship the change that evidence supports and escalate what the repository cannot fix.
pitch: Decide whether a failing dbt test is catching bad data or is itself wrong, then fix the test or model, or handle and escalate the rows, with evidence.
search_title: Find out why a dbt test failed
job_category: fix
area: data-quality
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - dbt_test
  - dbt_model
  - root_cause
  - rejected_records
  - fix_pull_request
  - escalation
works_with:
  platforms:
    - duckdb_local
    - motherduck
    - fabric_lakehouse
    - fabric_warehouse
    - redshift
    - databricks
  tools:
    - dbt
qualifiers:
  - Starts from one failing dbt data test and the data it ran on in the project the Intent already holds.
  - Judges the test against an approved authority, such as a governed list; the user may supply it during the run.
  - Stops at a pull request for a person to land, handled rows or an escalation; production is not rerun.
  - A run whose only failures are data tests may start here, one test at a time; other failures go to fix-failed-dbt-run.
  - Writing tests from a validation procedure belongs to the validation-procedure-to-dbt-tests Recipe.
  - Stale data with no failing test belongs to the source-freshness-sla Recipe.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - fix-failed-dbt-run
  - validation-procedure-to-dbt-tests
  - prove-dbt-change-safe
  - source-freshness-sla
  - bounded-partition-backfill
evidence:
  features:
    - diagnosing
    - generating-dbt-model
    - running-dbt-in-sandbox
    - verifying
    - shipping
  evals: []
---

## Prompt

Find why <failing_test> fails on <tested_relation> and settle it. Reproduce the failure and group what it returns by the value, row or condition that fails. For each group decide whether the data is bad, has not arrived yet under the approved late-arrival rule, differs only in the sandbox or environment, the test is out of date or wrong in its values, threshold, filter, key, parent or logic, the model's own logic is at fault, or the cause cannot be established, citing evidence from the sources, the approved authority and the model's lineage. Fix what the evidence supports: change the test only where the approved authority shows the change right or that exact change is approved, fix the model only where its own logic creates the failure, and handle bad rows by key, locator or approved scope under the approved disposition, such as holding them aside with reason and source. Raise or prepare the escalation of bad data, or of any cause outside the repository, to the approved owner or report none approved, and leave a group that no evidence settles failing, named as unproven. Report each group's decision and evidence. Do not land the change or rerun or change production.

## Verified by

- Every group that makes the test fail is accounted for with one decision (bad data, not yet arrived as approved, sandbox or environment difference left failing or escalated, test out of date or wrong, model logic, or unproven) and its evidence; a group of mixed causes is split, never settled as one.
- Each change to the test is cited to the approved authority showing it right or to the approval of that exact change; a change judged right on its look or on the agent's say-so is not made, and its group stays failing, unproven or escalated as approved.
- Bad data is identified by key or approved locator and count, or, where rows are missing or the failure is an aggregate, by approved scope and gap, and follows the approved disposition; none is silently dropped, nulled, remapped or accepted, and a duplicate keeps any approved survivor.
- Rows shown valid stay in the model's output, and no row is handled as bad data to hide a defect in the model's own logic; where the model's logic is the cause, it is fixed under an approved rule, or, with none or beyond the approved reach, escalated with its group left failing.
- Where a change ships, the test passes only for groups accepted on evidence, fixed in the model or handled as approved, never by deleting, disabling, loosening or narrowing it unless approved; any group left failing, unproven or with an owner is named, not hidden or downgraded unless approved.
- Every source row behind a failing group is traced to the output, the approved disposition or a group left failing; a count or aggregate failure to its contributing source rows; what the approved data cannot reproduce or trace is reported unproven.
- Where bad rows are held aside or handled in the model, they stay observable with their reason for the approved retention, and a later bad value reaches a person as approved, so a green test never means bad rows go unseen.
- Where a change ships, the output and the handled rows equal expectations derived independently from the sources, the approved authority and rules, not from the changed model.
- Where bad rows already reached incremental, snapshot or published relations, the pull request names the approved recovery step and what it rewrites, or reports it unknown; a sandbox pass is not claimed for stored production state.
- The escalation of a cause outside the repository, such as bad data, names the approved owner or reports none approved, the rows by key, locator or scope, the evidence and what was done with them, and is raised in the approved channel or prepared for a person to send; the outcome says which.
- The failure is reproduced on the data it failed on, or the outcome says why not and each decision resting on it is unproven; a pass on data lacking the failing rows proves no fix.
- Any pull request states each group's decision, evidence, change and test results and what remains unproven; it is left for a person to land, and production is neither rerun nor changed.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and sources. Start from the failing test the user names, reproduce it in the sandbox with what it returns, or record why it cannot be, and group the result by the value, row or condition that fails. For each group record the count, keys or locator, source or feed, first appearance where a load time exists or unproven where none does, and whether the approved authority shows it right and from when. A relationship failure whose parent may not have arrived yet follows the approved late-arrival rule, not a verdict of bad data on sight. Test the other causes before settling: whether the model changes the values, whether the authority itself is stale, and whether the sandbox data, or the dbt, adapter or settings, differ from what failed. Class each group from that evidence, never from how a value looks, then make only the change the approved rules allow: the test, the model, or the handling and escalation of rows. Rebuild the selection and everything the change reaches by lineage; where the approved data allows, run the original check on the original data to show it fails, and the changed check to show it passes for the right reason, and compare outputs with expectations derived from the sources and authority. Open the pull request, or prepare the escalation, with the same evidence.

### Compose

- diagnosing
- generating-dbt-model
- running-dbt-in-sandbox
- verifying
- shipping

### Ask first

- If not given, which test, selection and data are to pass; may the sandbox use a copy of the failing data, kept where and for how long; and may record values appear in the pull request, an Issue, an escalation or a fixture?
- What authority shows what the test should check, such as a governed list, contract or owner statement, and from when each approval applies, by event or load time; who may approve changing, deleting, disabling or downgrading the test; and should it read the authority or list its values?
- For rows of bad data, are they handled in the model, held aside, corrected or remapped, or left with the owner, by which key, locator or scope; and which copy of a duplicate, if any, survives?
- Where and how long may held rows stay, do they return once corrected or approved, and how long may a row, a parent or a whole load be late before it is bad data?
- How is a later bad value flagged once rows are held aside or handled in the model, such as a warning, a failing check, a count or a report, and what severity does the original test keep?
- If a change alters what a consumer reads, or a model fix reaches beyond this model or needs a business rule such as feed precedence or the surviving duplicate, may it ship under which approved rule, or does it escalate?
- Who owns each escalated cause, in which channel, and may a change ship while another group is escalated or unproven?
- If bad rows already reached incremental, snapshot or published relations, which recovery step does the pull request name for a person, such as a full refresh or a bounded backfill, with what rollback?

### Guardrails

- Do not make a test pass by deleting, disabling, relaxing or narrowing it, widening a tolerance, or accepting a value, threshold, filter or key the approved authority does not show right, unless that exact change is approved and recorded.
- Do not silently drop, null, remap or coerce failing rows, and do not correct a value that resembles a valid one without approval; resemblance is not evidence.
- Do not handle as bad data any row the approved authority shows valid, or any row to hide a defect in the model's own logic.
- Do not change source data or fixture rows, or reference data beyond what the approved authority approves, to make a test pass.
- Do not leave bad data held aside or handled in the model with no signal that reaches a person as approved.
- Do not commit or post record values unless approved, and never a credential or secret.
- Do not ship a change that alters what a consumer reads, or a model fix beyond the approved reach, without the approval Ask first requires.
- Do not ship a speculative change for a group whose cause was not established.
- Do not land the change, rerun or change production, or send the escalation unless the approved channel is the agent's own.

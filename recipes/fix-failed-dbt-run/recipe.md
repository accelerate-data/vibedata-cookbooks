---
id: fix-failed-dbt-run
title: Find why a dbt run failed and ship the fix, or escalate the cause with evidence
trigger:
  - A scheduled or manual dbt run failed and someone has the error, the run results or an Issue, but not the cause.
  - A model stopped building after an upstream column or type change, and everything built on it was skipped.
  - A run fails for a reason that may sit outside the project, such as a credential, the platform or an upstream system.
description: Trace a failed dbt run from its failure evidence to each cause, classed as code, data, environment or upstream; open a fix pull request whose rerun on the fixed revision passes, or whose remaining failures and unrun nodes are each named and allowed as approved; and escalate to its owner, with the evidence, each cause the repository may not fix.
pitch: Trace a failed dbt run to its cause and open a fix pull request for review, or hand the cause to its owner with the evidence.
search_title: Find why a dbt run failed and ship the fix
search_description: Trace a failed dbt run to its cause and open a fix pull request whose rerun passes, or hand the cause to its owner with the evidence attached.
job_category: fix
area: orchestration
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - dbt_model
  - failed_run
  - root_cause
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
    - snowflake
  tools:
    - dbt
qualifiers:
  - Starts from failure evidence the user provides, such as an error log, run results or an Issue.
  - Stops at a fix pull request for a person to land, or an escalation; the next scheduled run is outside it.
  - A data test rightly flagging source records is a data cause; the records follow the approved disposition.
  - A failed dlt load is outside this Recipe.
  - Stale data with no failed run is outside this Recipe; source-freshness-sla makes staleness fail early.
  - Restating a date range after the fix lands belongs to the bounded-partition-backfill Recipe.
  - Ships fixes only for a failing test, late data or a model not updated for a column or type change; others escalate.
  - A fix past its approved reach, changing a contract or recorded decision, or merging differing rows on a key, escalates.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - prove-dbt-change-safe
  - source-freshness-sla
  - bounded-partition-backfill
  - explain-report-number-differences
  - versioned-data-contract-cutover
evidence:
  features:
    - designing
    - generating-dbt-model
    - dbt-unit-testing
    - running-dbt-in-sandbox
    - verifying
    - shipping
  evals: []
---

## Prompt

Find why <failed_run> failed, starting from <failure_evidence> such as the error log, the run results or an Issue. Reproduce the failure in the sandbox, trace it to each cause, class each as code, data, environment or upstream, and cite the evidence that produces its error. Fix each cause the approved boundary lets this repository fix: change only what the cause requires, keep what published outputs promise unless a change is approved, rerun the approved selection on the fixed revision, and open a pull request for a person to review and land, with the approved recovery step, if any. Report every failure, skip or unrun node that remains and whether it predates the defect; a fix the approved rules hold back is reported unshipped with its evidence, never as fixed. Escalate each cause outside that boundary to the approved owner with the cause, the reproduction or why there is none, and the evidence. A cause that cannot be established is reported inconclusive with what was ruled out. Do not land the fix or rerun production.

## Verified by

- The failure is reproduced in the sandbox with the reported error, or the outcome says why not; where it was not, or the reproduction or rerun differs from the failed run in versions, settings or state, such as incremental or snapshot tables, other than as approved, the fix is unproven for it.
- Every failure the run's evidence or reproduction shows is traced to a code, data, environment or upstream cause with evidence, or reported inconclusive with what was ruled out; a sandbox-only one is traced to that difference, not escalated; failures the evidence cannot show are reported unknown.
- For each cause the approved boundary lets the repository fix, the pull request changes only what it requires, plus any approved test or recovery step and case notes, and each failed node or job step runs on the fixed revision with tests and contracts passing, bar failures allowed below.
- If a fix ships, its rerun passes only if the approved selection leaves no failure, warnings counted as approved; each failure left is, as approved, from an escalated or inconclusive cause, a node the sandbox cannot run, or shown failing the same way before the defect on the approved baseline.
- On the fixed revision, every node in the selection or reached by the change through lineage, a macro, package or setting is rebuilt and passing, or its failure is traced as above, or, as approved, it is named unverified; a skipped or unrun node never counts as passing, and the fix adds no failure.
- On the fixed revision, outputs the change reaches keep their published columns, types and grain, and rebuilt values, not only row and key counts, match expectations derived from the sources under the approved disposition, not from the fixed code, unless an approved change says otherwise.
- A change that only hides the symptom is not a fix: dropping or renaming a published column, deleting, disabling or relaxing a test or widening a tolerance fails unless that exact change is approved and recorded; removing the failing model from the shipped job or changing a contract always fails.
- For a data cause, the offending records are identified by key, or an approved locator, and by count and follow the approved disposition, such as handling in the model, holding them aside or escalating to the source owner; none are silently dropped, nulled or coerced.
- Each cause outside the approved boundary gets no fix; its escalation, with the cause, the reproduction or why there is none, and the evidence, is raised in the approved channel where the agent can use it, linked to any existing Issue, or prepared for a person to send, and the outcome says which.
- A failure that passes on a retry follows the approved rule for transient errors and is reported as that rule says, with the failed attempt's evidence, never as fixed; a pass on retry alone rules out no cause.
- Relations the failed run left stale or partly or wrongly written, and incremental or snapshot models that missed runs or whose logic the fix changes, are named with the approved recovery step, what it would overwrite or cannot rebuild, and any rollback, or reported unknown; lost history is named.
- Any pull request states each cause, its evidence, the change, the rerun results, any recovery step and what remains unproven; it is left for a person to land, and production is neither rerun nor changed.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and sources. Start from the failure evidence the user gives, and read the run records the platform keeps where they exist. Establish the revision, target, selection and dbt, adapter and package versions that failed and reproduce the failure in the sandbox, or record why it cannot be, before naming a cause; note any state the failing run had that the sandbox lacks, such as existing incremental tables, snapshot history or production-only settings. Trace each failure through recent changes, lineage, settings and the data, class its cause, and decide fix or escalation against the approved boundary before changing code. Rebuild the failed model, the approved rerun selection and job steps, and everything the change reaches by lineage, or through a macro, package or setting it changes, on the fixed revision. Where a failure remains and the approved rule allows it, show it on the approved baseline; where that is a revision, run the same selection on it with its own upstream models rebuilt so like is compared with like, and report each failure as pre-existing or new; name every skipped or unrun node. Check repaired outputs against expectations derived from the sources before trusting the build. Open the pull request with each cause, its evidence, the rerun results, any approved recovery step and the unproven claims, or raise or prepare the escalation with the same evidence.

### Compose

- designing
- generating-dbt-model
- running-dbt-in-sandbox
- dbt-unit-testing
- verifying
- shipping

### Ask first

- If not given, which selection and job steps, such as commands, operations and hooks, must pass; how far may a fix reach in models, macros, packages or settings before it escalates; may it revert the cause or must it fix forward; and should it add a regression test?
- May a fix ship while failures that predate the defect, nodes the sandbox cannot run or an unreproduced failure remain; which baseline shows a failure predates it, such as the last good revision rerun on the same selection and inputs, or earlier run records; and does a warning count as a failure?
- Of the causes the qualifiers let this Recipe fix, which may the repository fix and which go to an owner; who owns each escalated cause, such as a credential, permission, outage, upstream system or package version, and in which channel; may a fix ship while another cause is escalated or inconclusive?
- If the fix would change what a published output promises, such as a column, type, grain or values, or remove or relax a test, tolerance or freshness limit, may that exact change ship with approval, or be escalated? Excluding a model, or any change the qualifiers escalate, is always escalated.
- For a data cause, should the model handle the offending records where the qualifiers allow, hold them aside or leave them to the source owner, and by which key or locator; where and how long may held records stay? For any cause, may record values appear in the pull request, an Issue or a fixture?
- Is a failure that may be transient, such as a lock or a timeout, retried in the sandbox before diagnosis, and how many times, or left for a person to retry on the production job, and how is a pass on retry reported?
- If the failed run left models stale, partly written or written with the defect, incremental or snapshot models missed runs, or the fix changes one, which recovery step does the pull request name for a person, such as a full refresh, a bounded backfill or none, with what rollback, if any?
- If the evidence does not show the failing revision, target, selection or dbt, adapter and package versions, which are reproduced; which sandbox differences from that run leave a fix proven; and may the sandbox copy that run's data or state, where and for how long?

### Guardrails

- Do not make the run pass by hiding the cause: no dropped or renamed published column, deleted, disabled or relaxed test or widened tolerance unless that exact change is approved, and no excluded model or changed contract.
- Do not silently drop, null or coerce offending records to get a build through; a data cause follows the approved disposition.
- Do not commit or post record values, in a test fixture, an escalation or the pull request, unless approved.
- Never commit or post a credential or secret, including one quoted in a log.
- Do not ship a fix or workaround for a cause outside the approved boundary, such as a platform outage; escalate it with the evidence.
- Do not change grants, roles or a target's privileges to get past a permission failure; escalate the cause with the evidence.
- Do not ship a speculative change for a cause that was not established.
- Do not call a failure pre-existing without showing it failing the same way before the defect on the approved baseline, and do not count a skipped or unrun node as passing; a failure in the reported run still gets its cause traced.
- Do not land the fix, rerun or change production, run a recovery step against it, run a hook or operation that writes or sends outside the sandbox, or claim that the next scheduled run passes; the pull request or the escalation is the stop-line.
- Do not report a pass on retry as a fix.

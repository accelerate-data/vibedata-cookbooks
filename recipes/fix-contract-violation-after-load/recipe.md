---
id: fix-contract-violation-after-load
title: Fix a published table that broke its data contract on a load, warn its consumers and prove the next load holds
trigger:
  - A load finished or failed and a published relation no longer keeps its data contract, such as its key, required columns, allowed values or parent rows.
  - Several contract rules broke on the same load, and nobody has said whether the data, the model or the contract is wrong for each.
  - Someone proposes to accept a new value, drop the bad rows or loosen the contract so that the next load passes.
  - Consumers may already have used figures from a relation that broke its contract and need to know what to correct.
description: For a published relation that broke its data contract on a load, decide for each group of violating rows whether the data, the model or the contract is wrong, fix what the evidence supports, prepare a notice for each named consumer with what changes in its figures, and prove the contract holds on that load and the next.
pitch: Settle each contract violation as wrong data, wrong model or outdated contract, fix it, warn the consumers and prove the next load holds.
search_title: Fix a data contract violation after a load
job_category: fix
area: data-quality
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - data_contract
  - contract_violation
  - root_cause
  - rejected_records
  - dbt_model
  - named_consumer
  - consumer_notice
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
    - dbt
qualifiers:
  - Needs a published relation with a data contract in the repository, and the load that broke it or an approved copy.
  - Needs an authority for each disputed rule, such as a governed list; the user may supply it during the run.
  - Needs the next load's data or an approved stand-in; without either, the next load is reported unproven.
  - Stops at a pull request and notices prepared, or sent where approved; a person lands it and reruns production.
  - A failing dbt test with no data contract to restore belongs to triage-failing-dbt-test.
  - A change to the relation's grain, key, shape or a column's meaning belongs to versioned-data-contract-cutover.
  - A source structure change that breaks a dlt load belongs to fix-dlt-load-after-source-change.
  - Writing a missing contract belongs to add-contracts-to-uncontracted-published-relations.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - triage-failing-dbt-test
  - versioned-data-contract-cutover
  - fix-failed-dbt-run
  - fix-dlt-load-after-source-change
  - adopt-boundary-data-contracts-on-existing-dbt-repo
  - add-contracts-to-uncontracted-published-relations
  - bounded-partition-backfill
evidence:
  features:
    - diagnosing
    - generating-dbt-model
    - shipping
  evals: []
---

## Prompt

Restore the data contract of <published_relation>, which <failing_load> broke. Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. Reproduce the load and check every rule of the contract, not only the ones that failed. Group the rows that break a rule by cause and decide for each group whether the data is wrong, the data is late, the load or model is wrong, the contract is out of date, or the cause is unproven, with evidence. Fix what the evidence supports: the load or model where its own logic is at fault, the contract only where the approved authority shows its rule wrong or approves a later rule the user agrees to add now, with the version change the approved rule requires, and wrong or late rows under the approved treatment. Prepare a notice for each of <named_consumers> saying what it could have read, what changes and what to do. In an approved non-production run, show that the contract holds on that load and on the next one, or report the next one unproven where no data for it is supplied. Open a pull request with the evidence; do not land it or change production.

## Verified by

- Every rule of the contract is reported for the failing load as kept, broken or not checked, with the evidence; a rule nothing can check is named unproven, never counted as kept, and a rule that broke without any alarm is reported with the others.
- Every violation is counted by rule and settled with evidence under one cause: data wrong, data late, load or model wrong, contract out of date or unproven; a rule broken for several causes is split, and rows of earlier loads that the failing load changed are included.
- The contract changes only where the approved authority shows its rule wrong, or approves a rule for a later date that the user agrees to add now, and only that rule; the change names the approval, start date and approved version, and accepts nothing earlier on the approved date basis.
- Every source row of the failing load is traced to the published output, a combination or exclusion the approved model rules make, the approved treatment, or a group left unproven; none is silently dropped, nulled, remapped or changed in value.
- Rows held aside show their reason and count and stay as delivered; a held row returns only as approved; an empty or short reference list is handled as approved and moves no published row there unnoticed; where the treatment stops the load, the outcome names the rows, reasons and what consumers read.
- A load or model fault is fixed under an approved rule for every row it reached, earlier loads included; rows left as published, or with no approved rule to fix them, are counted and named with the approved recovery or owner, and nothing is held or loosened to hide the fault.
- Where the failing and next loads publish, rows and totals in the relation and any affected one a named consumer reads equal values derived independently from the sources, approved rules and corrections, except rows reported left as published; a next load with no data or stand-in is named unproven.
- After the fix, all checked rules pass on the failing load, run off production from a copy of what it left or with that state named unproven, and on any next load supplied; an unchanged rerun changes nothing; if a load stops, a rule is unchecked or a group fails, the contract is called not restored.
- Each check that now guards a broken rule fails on the unfixed code or on a case made to break it, and passes after the fix except on a group reported as left failing.
- Each named consumer has a notice stating what it could have read (wrong rows, older or unaffected figures, nothing or unknown), each correction from the figure it read to the fixed one with the rows or amounts between them, or only that it changed where approved, any contract change and what to do.
- Notices match the approved run's figures, call nothing live or corrected in production before it is, and are marked prepared or sent; a known consumer outside the named set is listed as not examined.
- The pull request, or a report where nothing changes, states which contract rules a regular load checks, before or after consumers can read it, and which it does not, how a later violation or held row reaches a person, how wrong rows are recovered, what rerunning an old load does and what stays open.

## Agent guidance

### Instructions

Reproduce the failing load in a non-production copy; if that is not possible, say why and treat what rests on it as unproven. Check the whole contract, because one kind of check can miss a rule another catches: compare the contract's own data check with the dbt tests, and list the rules neither covers. For each group of violating rows record the rule, count, keys or approved locator, source and first load, then test each possible cause in turn, including whether the load or model multiplies, drops or changes rows, whether reference data arrived after the rows that need it, and whether the approved authority allows the value and from when. Look at rows of earlier loads too, since a changed parent or lookup can alter rows already published. A value that is only unusual is a question for its owner, not wrong data on sight. Agree the treatment of each group before changing anything, make only the approved changes, and compare the changed contract with its published version to confirm the version step. Derive the expected rows from the sources and the approved rules, separately from the fixed model, then run the failing load on a copy of what it left behind, not only on a rebuild, then the next load and a rerun of the latest, and find out what an earlier load rerun, or an empty reference list, does. Work out each consumer's notice from what the failed load left in the relations it reads, since one may hold wrong rows while another only stopped updating.

### Compose

- diagnosing
- data-contract
- generating-dbt-model
- verifying
- shipping

### Ask first

- If unresolved, which relation, contract and load are in scope, which data serves as the next load, and may a copy of the data be used, kept where and for how long, with which record values shown in the pull request or notices?
- What authority shows what each disputed contract or model rule should be, from which date and judged by event or load date, who may approve a contract change, and may a rule approved for a future date be added now?
- Are wrong rows held aside, corrected, left with their owner, or a reason to stop the load; what may still publish; and where, how long and for whom are held rows kept?
- How long may a row or its reference data be late; does an empty or shorter reference list stop the load or only raise a flag, and from what size of drop; how does a corrected copy replace a held or published row; and does a held row return by itself once it passes or only when a person releases it?
- Which copy of a repeated row survives, if any, when the copies are identical and when they differ, including where one was already published?
- How is a readable value in an unexpected format or far outside the usual range treated: published as read, published and flagged, or held?
- Which contract changes may be made in place and under which versioning rule, and what happens on a load where the authority allows something the contract does not list yet?
- Who are the named consumers and the owner of each cause, what may each notice show, who sends it and when, how are wrong rows already published recovered, and how does a later violation or held row reach a person?

### Guardrails

- Do not change a contract rule, its severity or its check to make a load pass unless the approved authority shows the rule wrong and that change is approved.
- Do not accept a new value because it looks valid or resembles a valid one, and do not accept it before its approved start date.
- Do not call the contract restored because the build or its tests pass while a contract rule was not checked.
- Do not remove repeated rows by a distinct or a filter before showing whether the source, the load or the model repeated them.
- Do not hold, drop or correct rows the approved authority shows valid unless the approved treatment says so, such as holding them until the contract lists them or a person releases them, and do not use any treatment to hide a fault in the load or model.
- Do not round, null or reinterpret a value on the way to the published relation unless an approved rule says so.
- Do not change the relation's grain, key, shape or a column's meaning in place; hand that change to the contract cutover.
- Do not tell a consumer its figures were right, or that nothing changes, without comparing what it could have read with the fixed output.
- Do not land the pull request, or rerun or change production, and do not send a notice unless the approved requirements give the agent that step.
- Do not commit or post record values, or keep a copy of the data, beyond what is approved.

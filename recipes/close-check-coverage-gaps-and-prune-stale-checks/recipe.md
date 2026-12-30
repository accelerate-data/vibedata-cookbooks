---
id: close-check-coverage-gaps-and-prune-stale-checks
title: Close test and monitor coverage gaps across a dbt project, and prune the checks that no longer apply
trigger:
  - The project grew faster than its checks, and nobody can say which published tables, keys or money columns nothing checks.
  - A published table was half empty, late or double counted, and every test stayed green.
  - The build runs hundreds of tests, and nobody knows which are duplicates, can never fail or check something that has gone.
  - A test exists in the project, but no scheduled job runs it.
description: Map which published relations, keys and money columns in a dbt project are checked by a test or monitor that is set to run and can fail, close the approved gaps with new checks each shown to fail on bad data, and repair or remove those that no longer apply, each with its evidence, without changing the models or, beyond what an approved blocking check holds back, the data they publish.
pitch: Know what your dbt checks cover, close the gaps that matter with checks proven to catch bad data, and remove the ones shown to be redundant, dead or outdated.
search_title: Fill gaps in dbt tests and remove obsolete checks
search_description: Find which dbt models lack tests, prove new checks catch bad data and remove checks that duplicate others or no longer apply.
job_category: maintain
area: data-quality
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - boundary_relation
  - coverage_map
  - coverage_gap
  - dbt_test
  - data_monitor
  - check_evidence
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
  - Needs a dbt project that builds, with data to check; the builds that run its checks must be readable or named by you.
  - A monitor is a row-count, freshness or other check you approve, run with a build or in an approved tool.
  - Adds, repairs and removes checks only; a defect in a model or in the data becomes follow-up work.
  - One failing test, or a decision about its rows, belongs to triage-failing-dbt-test.
  - Freshness limits on declared sources belong to source-freshness-sla.
  - Data contracts for published relations belong to add-contracts-to-uncontracted-published-relations.
  - Checks inside a legacy procedure belong to validation-procedure-to-dbt-tests.
  - Alert grouping, alert ownership and flaky tests are outside this Recipe.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - triage-failing-dbt-test
  - source-freshness-sla
  - add-contracts-to-uncontracted-published-relations
  - validation-procedure-to-dbt-tests
  - fix-volume-anomaly-after-successful-load
  - prove-dbt-change-safe
evidence:
  features:
    - surveying
    - capturing-requirements
    - designing
    - running-dbt-in-sandbox
    - shipping
  evals: []
---

## Prompt

Close the check gaps in <project_scope> and prune the checks that no longer apply. Map every published relation in scope, with its key and money columns, to the tests and monitors that cover it, and count a check only when an approved build or tool selects it to run and it either can fail on bad data or is a guard against a later model change approved as coverage. Rank the gaps by the approved priority and close the approved ones with new checks or by repairing existing ones. Show that each new or repaired check passes on good data and fails on data that breaks its rule, naming the rows, group or relation at fault. Where a new check already fails on current data, report what it found and handle it as approved. Remove a check only on approved evidence that it duplicates another, can never fail or checks a subject or rule that no longer applies, and keep any that is unproven. Deliver the check changes as code, the coverage map before and after on the same scope, the evidence for each check added, repaired or removed, and the gaps left open. Do not change the models or the data they publish, apart from what an approved blocking check holds back.

## Verified by

- Every published relation in the approved scope appears in the map before and after with its key, its money columns, and the checks covering each, or none; a relation added, removed or excluded between the two is named with its reason, so the counts compare like with like.
- A check counts as coverage only for what it would catch and where an approved build or tool selects it; one disabled, selected by none or unable to fail is listed apart, as is a guard against a later model change unless approved as coverage; each check counts once however many columns it reads.
- Each gap in the approved priority set is closed by a check that counts as coverage under the approved rules, or stays open with its approved reason; gaps outside the set are listed as found and not closed.
- A relation's key counts as checked only when checks cover the uniqueness of the whole key at the relation's grain and missing values in every part of it, under the approved rules for parts that may be empty and for how much of the table is read.
- A money rule counts as checked only where a missing or wrong value can still be seen, before any later sum, default or filter that would hide it; one no approved check can see is left open and listed as follow-up work.
- Each new or repaired check passes on data that meets its rule and fails on data that breaks only that rule, naming the rows, group or relation at fault; a check not shown to do both is reported as unproven and not counted as coverage.
- Each new or repaired monitor holds an approved limit or rule at the approved level, and the outcome states what that level would hide, such as part of a day or one missing group under a whole-table total; an empty or stopped relation is handled as approved, never as a pass by default.
- A new or repaired check that fails on current data reports what it found, with the rows or count as approved, its owner and its effect on published amounts where it has one, follows the approved handling, and is never counted as passing.
- Each removed check cites its approved ground with evidence: a named counted check that fails on the same bad data, apart from any approved loss; proof that no data the project can produce makes it fail; or a subject or rule an approved authority shows has ended. One without it stays as unproven.
- Every existing check in scope ends as kept, repaired, removed or unproven, with its reason; whatever bad data a removed or repaired check could still catch, a named counted check catches after it, as often and with the same power to stop the build, unless that loss is approved and listed.
- On the same input models and published data are unchanged, apart from approved run-time columns and named rows or tables a blocking check newly stops or passes; each new or repaired check not held or skipped by a reported block has run in an approved build's selection or tool, all failures reported.
- The outcome names what the checks still cannot see, such as a limit that covers only today's groups or a relation with no load date, says which approved builds are switched off and so not yet running their checks, and does not call the project fully covered.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and approved requirements, and resolve only what they leave open. List the published relations in scope and work out each one's key from its grain, not from the tests it already has. Read every check with its settings: filters, thresholds, severity, enabled state and the builds that select it, and tie each to the columns whose bad values it would catch. Save the before map before changing any check. Look for bad data that today's checks let through, such as a total that hides a missing amount, a comparison of counts that cancel out, or a parent list that is out of date. Repair a check whose purpose still holds but whose parent, limit or schedule has moved; do not remove it. Bring the ranked gaps, the proposed limits with the history behind them, and each removal with its evidence to the user before building. Prove every added and repaired check in a sandbox: break only its rule in an approved copy or made-up rows, see it fail and name the fault, and see it pass on data that meets the rule. For each removal, show the same bad data still being caught by the check that stays, show why nothing can trip it, or cite the authority that ended its rule or subject. Compare the published rows before and after, apart from approved columns that change on every run, rerun the map with the same method and rules, and report the gaps left open and every defect found in a model or in the data as follow-up work.

### Compose

- surveying
- capturing-requirements
- designing
- planning
- profiling-source-data
- generating-dbt-model
- running-dbt-in-sandbox
- verifying
- shipping

### Ask first

- If unresolved, which models, schemas or groups are in scope, which relations count as published, which columns form a key where the grain is unclear and may a part be empty, and which builds or tools count as running a check, such as a nightly job, and does one switched off count?
- If unresolved, which gaps come first, such as keys, money, freshness or tables with many readers; which columns hold money; what makes a value wrong, such as a sign, a null, a currency or a code not on a list, and which list or parent is current; and which gaps may stay open, and why?
- If unresolved, what counts as a monitor, may a package or tool be added for it, do contracts, source checks or constraints the platform enforces count as coverage, and does a check that only warns count?
- If unresolved, what limits does each monitor hold, at what level, such as day, group or whole table, may a tool learn its range, on which date and calendar is lateness judged, and what happens for an empty table, a quiet day or a new group?
- If unresolved, does a new or repaired check stop the build or warn; when it already fails on current data, does it warn, block or wait for the owner; who owns each finding; and may the rows be stored or shown, where and for how long?
- If unresolved, who approves each removal or any loss of coverage, what must they see beyond proof that the check duplicates another, cannot fail or is out of date, who may withdraw a rule, and does a check that only guards against a later model change stay, and does it count as coverage?
- If unresolved, may a check read the whole table or only recent data, which existing build runs it and how much time may it add, and may a check be placed on an unpublished model or source when that is where the bad value shows?
- If unresolved, where may the broken copies of the data live and for how long, or should the bad data be made up; which columns change on every run and are left out of the comparison; and is the change left as a pull request for a person to land?

### Guardrails

- Do not count as coverage a check that is disabled or that no approved build or tool selects to run, nor one that cannot fail unless it is a guard against a later model change approved as coverage; do not add one to raise the count.
- Do not take today's data as the rule: propose a limit, an accepted value or a sign from it, and apply it only once approved.
- Do not loosen, filter, skip or downgrade a new or existing check to make it pass on current data; report what it found.
- Do not remove a check because it is noisy, slow, old or always passes; without approved evidence it stays and is listed.
- Do not treat two checks as duplicates when they read different relations, rows, builds or severities, unless the evidence shows nothing is lost or the loss is approved and listed.
- Do not change a model, a seed, source data or the time a job runs to make a check pass or to close a gap; report it as follow-up work.
- Do not count a declared key or constraint the platform does not enforce as a check.
- Do not break data anywhere but in a sandbox copy or made-up rows, and leave no broken copy behind beyond the approved time.
- Do not put row values in a pull request, a map or a report unless approved.
- Do not add a check that takes a build past the approved added time; report its cost and leave the gap open until the user decides.

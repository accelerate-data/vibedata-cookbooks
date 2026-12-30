---
id: fix-dbt-project-structure-violations
title: Fix the dbt structure violations that matter with outputs unchanged, and give every other finding an owned outcome
trigger:
  - dbt_project_evaluator reports a long list of findings on every run, it only warns, and nobody knows which ones matter.
  - Published models read raw source tables directly, and the same source is cleaned differently in several places.
  - A public dbt model has no enforced contract, so a column can change type without anyone noticing.
  - Someone silenced evaluator findings, and nobody can say which ones, why, or who agreed.
description: Run the dbt_project_evaluator source-read, model-dependency and public-contract rules over an approved set of models, fix in code the findings the approved rule says matter, keep what consumers read unchanged, and give each finding left an exact exception with a reason and owner, an open question with who decides it, or evidence that an approved setting or a false report explains it.
pitch: Turn a wall of dbt structure warnings into fixes that change no published number, and a short list of findings someone owns.
search_title: Fix dbt project structure without changing results
job_category: maintain
area: transformation
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - dbt_project
  - dbt_model
  - structure_finding
  - rule_exception
  - approved_baseline
  - parity_report
  - follow_up
works_with:
  platforms:
    - duckdb_local
    - motherduck
    - redshift
    - databricks
    - snowflake
  tools:
    - dbt
qualifiers:
  - Needs a dbt project that builds today, with dbt_project_evaluator installed or approved for installation.
  - Needs a build of the unchanged code on the same inputs, to compare what consumers read before and after.
  - Fabric targets are not listed because dbt_project_evaluator does not build on their dbt adapters today.
  - Tangled or repeated logic that no rule reports belongs to dbt-refactor-output-identical.
  - Missing tests and unchecked keys belong to close-check-coverage-gaps-and-prune-stale-checks.
  - Freshness limits on declared sources belong to source-freshness-sla.
  - Contract files with business meanings belong to add-contracts-to-uncontracted-published-relations.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - dbt-refactor-output-identical
  - close-check-coverage-gaps-and-prune-stale-checks
  - add-contracts-to-uncontracted-published-relations
  - adopt-boundary-data-contracts-on-existing-dbt-repo
  - source-freshness-sla
  - prove-dbt-change-safe
evidence:
  features:
    - generating-dbt-model
    - shipping
  evals: []
---

## Prompt

Fix the project-structure violations that dbt_project_evaluator reports for <model_scope>, covering how models read sources and each other and public models without an enforced contract. Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. Give every in-scope finding of the first run, including one an existing exception hides, one outcome: fixed in code where the approved rule says it matters, recorded as an exception with its reason and owner, removed by an approved setting change, shown to be a false report, or left open with the person who decides; findings the fixes raise follow the approved treatment. Change nothing a consumer reads. Deliver the changed models, the findings before and after under the same rules and settings, the exceptions working in every approved place the evaluator runs or that place reported as not covered, evidence that each consumer-visible relation matches a baseline of the unchanged code or is reported as not proven, and the counts of findings outside the scope with who receives them. A number that looks wrong is reported and left as it is.

## Verified by

- Findings before and after come from the same evaluator version, rules and settings, on the unchanged and the final code; an approved setting change is shown apart with the findings it removes, and a rule that failed or did not run is reported as not run, never as zero.
- Each in-scope finding of the first run, and each an existing exception hid, appears once with its rule, objects, whether it is on the way to a published relation, and one outcome: fixed, exception, open with the person who decides, removed by an approved setting, or false report with evidence.
- Each finding the approved rule says to fix is gone because its violation is gone, not hidden by an exception, unapproved setting, folder or access change, hard-coded read or misleading label; one shown false, not fixable with outputs unchanged, or awaiting approval is reported so, never as fixed.
- Each consumer-visible relation keeps its name, grants, column names, order and types, and its rows match the baseline of the unchanged code at the approved precision in each approved environment and run mode, apart from approved run-varying columns; one whose baseline varies is reported not proven.
- Models that read the same source with different filters, duplicate handling or value rules each keep their own result after they share a model, including for cases the compared data never reaches.
- Each exception in scope, new or kept, names one rule, its reason, approved owner and any review date, and hides only its exact object; an existing wider one the user approves keeping is shown with every object it hides now, and what any exception can hide later is stated.
- In each approved place and way the evaluator runs, from a clean start, all rules in scope complete and the same exceptions apply; a place that cannot be run, or whose configuration may not change and so fails this, is reported with its reason as not covered, never as passing.
- A normal build with the evaluator off, and each known job or test that selects a changed model by name, tag or path, builds and tests what it did before, apart from the approved model changes; a job that could not be checked is named.
- Each public model in scope follows its approved treatment; where a contract is enforced, its columns and types equal the relation as built, and a wrong declaration was corrected rather than the relation.
- Findings that appear only after the fixes, other than those a removed exception revealed, are listed with the change that caused them and follow the approved treatment.
- Findings outside the scope, under other rules or on other models, are counted per rule before and after, with who receives them or that nobody does yet, and any count the fixes moved is explained.
- Defects and odd numbers found in what consumers read are reported with the relation and size and not changed, and anything the evaluator or the comparison cannot show is stated.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. Find every place that runs the evaluator, such as a pull request check, scheduled job or project audit, with its version, settings and exceptions. Run it on the unchanged code, list what existing exceptions hide, and confirm every rule in scope completed before reading counts. Capture the baseline, then trace each finding to the published relations it reaches and check it is real: lineage rules cannot follow a hard-coded name, and some rules misjudge a project's own macros and tests. Settle which findings must be fixed, and propose the changes before editing. Find what selects a model by name, tag or path before renaming or moving it. Before several models share one, compare how each filters, removes duplicates and treats values, and keep those differences. Compare a public model's declared columns with the built relation before enforcing its contract. Write each exception for one exact object, check that it matches no other object, since an underscore can act as a wildcard, state what else it will hide, such as later readers of the same model, and show that the same violation on a new object is still reported. Rerun every approved evaluator command from a clean start, compare the consumer-visible relations with the baseline, list what the fixes introduced, and state what the evidence cannot show.

### Compose

- capturing-requirements
- generating-dbt-model
- verifying

### Ask first

- If unresolved, which models are in scope, are models from installed packages included, which of the evaluator's source-read, model-dependency and public-contract rules apply, and who receives the counts for the rest?
- If unresolved, which findings must be fixed, such as any on the way to a published relation, which may stay as an exception, what happens to one reported wrongly, may a fix add a model, or rename, move or remove one no consumer reads, is a new one a view or a table, and who may read it?
- If unresolved, who may own and approve an exception, does it need a review date, and who decides a finding that is left open?
- If unresolved, which relations count as consumer-visible, must rows match exactly or within a precision, which columns change on every run and are left out, in which environments and run modes, and where may a baseline copy be kept and for how long?
- If unresolved, do the evaluator's thresholds, naming rules, folders and exclusions stay as they are, or is a change approved; and are exceptions already there kept, narrowed or removed, and who confirms the ones with no reason or owner?
- If unresolved, is a public model without a contract given an enforced one, made less visible after its readers are checked, or left as an exception; and may a model be made public to clear a finding, which is a new promise to readers?
- If unresolved, is a finding that a fix itself raises, such as a new staging model without a key test, fixed here, recorded as an exception or handed over?
- If unresolved, in which places must the exceptions apply, such as the pull request check, scheduled jobs and any project audit, may their configuration change, and if the evaluator is not installed, which version and where may it write its tables?

### Guardrails

- Do not change a value, row, column or type that a consumer reads to clear a finding or to fix a wrong number; report it as separate work.
- Do not lower a count with a wider exception, a changed threshold, a disabled rule or an excluded folder; a setting change needs approval and is shown apart.
- Do not write an exception with a pattern that also hides objects nobody has reviewed.
- Do not read an evaluator run that failed, was skipped or lost its exceptions, or a report that leaves out a rule in scope, as a clean result.
- Do not merge source reads that look alike but filter, deduplicate or convert values differently.
- Do not make a model more or less visible to clear a finding without approval, or less visible until its readers inside and outside the project are known.
- Do not record an undecided question as an exception; keep the finding visible and name who decides.
- Do not delete a source or model because the evaluator calls it unused; a hard-coded name or an outside reader may still use it.
- Do not commit a baseline copy or customer row values to the repository unless approved.
- Do not claim outputs are unchanged when the baseline itself varies from run to run; report that relation as not proven.

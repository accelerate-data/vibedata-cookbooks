---
id: assess-consumer-impact-before-relation-change
title: Classify a change to a published relation or metric as breaking or not, with who it reaches and the safe path
trigger:
  - Someone proposes to change the grain, meaning, name or shape of a published relation or governed metric and nobody has listed who reads it.
  - A change leaves every figure the same, so a reader that only sums would never notice it.
  - Reviewers need to know whether a change is breaking before deciding how to ship it.
  - A new name for a column or metric may already mean something else in the project.
description: Before a change to a published relation or governed metric is made, list every reader of it the project can show, classify each change as breaking or non-breaking and each reader as loud, silent, harmless or not checked, say what the project's own checks would report, and recommend a safe path, changing nothing in the project.
pitch: Know which readers in the project a change to a published relation reaches, how it breaks them and the safe path, before it is made.
search_title: Assess consumer impact before changing a relation
search_description: List every reader of a published relation or metric, class the change as breaking or not, and recommend a safe path before anything changes.
job_category: maintain
area: transformation
readiness: planned
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - published_relation
  - proposed_change
  - reader_inventory
  - impact_classification
  - safe_path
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
  - Needs the project's readers in the repository; readers elsewhere are reported as not checked, never as absent.
  - Vibedata lacks an inventory of every reader kind and a pre-change run of the project's checks on a copy.
  - Making the change belongs to versioned-data-contract-cutover; this Recipe changes nothing in the project.
  - Assessing a change that already exists belongs to prove-dbt-change-safe.
related:
  - versioned-data-contract-cutover
  - prove-dbt-change-safe
  - trace-governed-metric-to-sql-and-sources
evidence:
  features:
    - validating-data-contract
  evals: []
---

## Prompt

Before <proposed_change> is made to <published_relation>, assess who it would reach. Inherit the Intent's repository, platform, Domain and approved requirements, and resolve only the semantics they leave open. Deliver a report that fixes the change and the baseline it is measured against, lists every kind of reader the project can show that the owner has not exempted, with the readers found or none found, and classifies each change as breaking or non-breaking under the approved definition and, per reader, as breaking loudly, breaking silently, harmless or not checked, with the observed message or difference where a copy is approved, otherwise the reasoning from the reader marked unverified against checks. It states what the project's contract checks would report once the change is made (predicted and marked unverified where no copy is approved) and where they would stay quiet, compares any new name with its existing uses, lists what could not be checked, and recommends a safe path with what must be confirmed first. Nothing in the project is changed or built; any approved probe copy lives outside it.

## Verified by

- The report fixes the relation or metric, each proposed change as a grain, meaning, name, shape or population change, and the baseline revision; no model, contract, test, relation, version, grant or selection in the project is changed by the assessment.
- Every reader kind the project can show and the owner has not exempted is listed (models, tests, contracts, semantic-model fields and metrics, exposures, selections, grants, captured outputs, documents) with its readers or none found; exemptions show the approved reason, never harmless.
- Readers are traced directly and through downstream relations, each with its location and its path from the changed relation.
- A reader the owner names that the project holds but does not show is listed as not found, never dropped; one it cannot search (an exposure's own query, another repository) is not checked with who can confirm, and no statement says no other reader exists.
- Each reader is classed by what it would observe (loud, silent, harmless, meaning it observes no difference in what it uses, or not checked), independent of the verdict.
- Each change or approved combination has a breaking or non-breaking verdict under the approved definition, marked unverified where a not-checked reader could be reached or a class was not observed on a copy; an exempted reader or kind does not change it.
- Each class cites the observed error or the computed difference at the approved precision, or with no approved copy the reasoning from the reader's use, marked unverified; a silent break says what a reader would get wrong, and an unchanged figure is never the reason to call a change safe.
- Each class is shown beside what the project's contract and test checks report on an approved copy built from the relation's stored state; where a check reports another class or stays quiet, the class rests on the observed effect; with no checks or no copy, it is marked unverified against checks.
- Counts, totals and populations quoted for readers equal values computed independently from the sources at the baseline revision and data as-of; failures already at the baseline are listed separately, unapproved ones stay in the findings, and only owner-approved known ones are left out.
- The report states which checks run in review or CI and which only run locally, so a quiet check is not read as a passed one.
- A name the change introduces is compared with every existing use the project can show; each use is listed with its population and figure, or none is stated.
- Each change or approved combination gets a recommended path from the approved set, or a statement that none is safe, with the reasons and what must be confirmed first and by whom; the recommendation is not applied.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. Fix the change, the version of a versioned relation, the baseline revision and the data as-of before reading anything, and assess changes that land together both alone and combined where the owner asks. Search each reader kind the project holds, including a semantic model where one exists, readers that join the relation at its old key, parallel copies under the same name, captured outputs, orchestration selections and grants, and record every reader with a location or the plain statement that none was found. Compute counts and totals from the sources, not from the model under assessment. Where a copy is approved, measure each change's effect on one that starts from the published relation's existing stored state and that no published schema, selection or grant can reach, run the project's contract and test checks on it, record what each reports, and keep what already fails at the baseline separate; otherwise reason from the readers and mark the result unverified against checks. Classify by what a reader would observe, not by whether a figure moves, and say which checks run in review and which do not. Recommend a path, state what must be confirmed first, list what could not be checked, and leave the project unchanged.

### Compose

- evaluating-dbt-project
- validating-data-contract
- validating-semantic-model
- running-dbt-in-sandbox

### Ask first

- If unresolved, which relation or metric (and which version of a versioned one) changes and how (grain, meaning, name, shape, population), how it is applied to stored data (rebuild, incremental, backfill), and are several changes assessed separately, together or both?
- If unresolved, which reader kinds count, which named readers the owner adds, and which readers the owner exempts, with the reason for each exemption.
- If unresolved, what makes a change breaking here: does a removed or renamed name with a deprecation period count (how long, set by whom), and does a loud error count the same as a misleading result, and what size or kind of difference counts?
- If unresolved, which sense of a name the change introduces is intended when the project already uses it for other figures?
- If unresolved, which safe paths are allowed (compatible edit beside the old, a new version beside the old, an in-place change with notice, or hold) and who decides between them.
- If unresolved, may a probe copy be made, where may copies, scratch projects, captured outputs and the report be kept and for how long, and who receives the report?
- If unresolved, which baseline revision, data as-of and reporting window are the readers measured against?
- If checks already fail at the baseline, which of those failures does the owner approve as known and leave out of the change's findings?

### Guardrails

- Do not change any model, contract, test, relation, version, grant or selection, and do not build the proposed change in the project; probe copies live outside every published schema, selection and grant.
- Do not say no other reader exists, or that a reader is safe, where the project cannot show it; unchecked stays not checked.
- Do not call a change safe because a figure is unchanged, a build is green or a check is quiet.
- Do not choose which sense of an existing name applies, or which path to ship, for the owner; recommend with reasons.
- Do not copy expected figures from the relation under assessment, and do not commit probe copies or captured outputs to the repository or keep customer data beyond the approved place and period.

---
id: keep-semantic-model-in-step-with-mart
title: Change a mart and its semantic model together, and prove every metric's figures are unchanged or approved
trigger:
  - A mart is about to change by a rename, an added field or a changed grain, and the model, its contracts and report definitions must move with it.
  - A mart change is under review and nobody can say which metrics it moves or which readers and contracts it breaks.
  - A mart change must ship with the model change in one reviewable change, with proof that each metric still returns the agreed figures.
description: Change a mart and bring the Ossie semantic model, the contracts, the report definitions in the repository and the tests that state its shape into line in the same change, then prove each metric returns its agreed figures or, where the change moves one, that the move is named, sized and approved; code only.
pitch: Ship the mart change and the semantic model change as one change, and prove each metric returns its agreed figures or that each change is approved.
job_category: maintain
area: semantic-layer
readiness: supported
function:
  - cross-functional
domain_objects:
  - semantic_model
  - governed_metric
  - data_contract
  - mart_change
  - metric_reconciliation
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
    - ossie
    - odcs
qualifiers:
  - Needs an existing semantic model and the mart it reads; authoring either from nothing is outside this Recipe.
  - A figure that moves is approved as intended or the change stops; none is absorbed under an unchanged name.
  - Metric definitions come from the owner's approved wording; defining new ones is governed-metrics-in-semantic-model.
  - Removing a metric instead of moving it is a metric removal, not this Recipe's change.
  - A second relation or contract version kept beside the old one belongs to versioned-data-contract-cutover.
  - Drift found after a mart change has shipped belongs to the audit Recipe; an unshipped change is finished here.
  - Code only; deploying to a platform's semantic layer or BI tool is outside this Recipe.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - governed-metrics-in-semantic-model
  - audit-semantic-model-against-sql-and-warehouse
  - versioned-data-contract-cutover
  - fabric-direct-lake-semantic-model
  - trace-governed-metric-to-sql-and-sources
evidence:
  features:
    - capturing-requirements
    - designing
    - planning
    - generating-dbt-model
    - semantic-model
    - validating-semantic-model
    - data-contract
    - validating-data-contract
    - running-dbt-in-sandbox
    - verifying
  evals: []
---

## Prompt

Change <mart> as requested, <mart_change> such as a renamed column, an added field or a changed grain, and bring <semantic_model> and every contract, report definition, access declaration and test that states the mart's shape into line in the same change. Inherit the Intent's repository, platform, Domain, marts and approved requirements, and resolve only the semantics they leave open. Deliver one change in which the mart and every artifact that states its shape move together, before and after figures for every metric the model declares, kept only as approved, each unchanged or, where the change moves it, named, sized and approved as intended, each touched published contract at the version the approved rule requires, every reader of what changed in <reader_scope> found and moved as approved or reported to its owner, and the places not checked stated. Deliver the changes as code and publish nothing.

## Verified by

- The mart and every artifact stating its shape move in one change, and a search of the approved surfaces finds no reference to the old shape except one shown at its location to mean something else or left to its owner, or an approved alias equal to the new column on every row and flagged deprecated.
- A renamed or added column equals its approved source or derivation on every row under the approved null, zero and invalid-value treatment, each treated row shown, and stored rows that cannot be rebuilt follow the approved backfill, recompute from kept history or null.
- A changed grain places or sets aside each old row as approved, set-aside rows counted and listed with their reason, additive measures plus the set-aside amount tying to the old total, and row count, key uniqueness and carried measures equal an independent derivation.
- Each declared metric has before and after figures, or the same refusal, from one data state and as-of date at approved grains and precision, else unproven without an unchanged state; before figures are checked against approved expected values or unproven; a move is tied to the change and approved.
- Each metric the model can compile equals a value derived independently from the source records under the approved definition, and a shape it refuses keeps its independent value and refusal; an earlier difference is sized and named, not fixed here, and fixing it belongs to the audit Recipe.
- No metric name, definition, population, binding or compile status differs except as approved; a renamed or new metric shows its link to the old one and its independent value; a held or owner-pending metric lists its reason, before figure and independent value, and the change is reported incomplete.
- Each reader of what changed found in the approved search, such as other models, metrics, saved queries, report definitions, tests and contracts, is moved as approved or reported to its owner with its effect, and readers outside the searched scope are stated unseen.
- Each touched published contract carries the version the approved rule requires with the reason shown, an untouched contract keeps its version, and a removed published column carries the owner's approval of the breaking change.
- Each test, constraint and contract rule on a renamed column follows it, none dropped or weakened beyond a removed column's own; an added field carries the checks its approved type and nullability need and only the access its approved audience needs.
- The model definition kept in the repository for each platform, such as a Fabric semantic model, follows the same change or, where the approved scope leaves it out, is listed with the reason; nothing is deployed or refreshed.
- No mart row, seed or source differs beyond the approved change, and the figures comparison catches a changed value, a duplicate and a mislabelled key.
- The model, data and contract checks pass, and a failing or unrunnable one is reported with whether it fails at the base too, never counted as a pass; a failure outside the changed scope is named, not fixed or hidden, and what the checks could not see is stated.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, marts and approved requirements, and resolve only the semantics they leave open. Settle with the user what the mart change is, which artifacts state the mart's shape, which readers may be searched and which figures are the agreed expected values. Capture the unchanged model's figures for every metric from its own compiled queries, on a fixed data state and as-of date, before the first change, or from the last state without the change where it already exists, else reporting the comparison unproven, and compare them with the agreed expected values, held only where the approved retention allows and for the run at least. Make the mart change, then move the model, the contracts, the report definitions, the access declarations and the tests in the same change, regenerating generated tests by the repository's own check rather than editing them. A binding that names a column the relation no longer has can pass the model's own checks while the metric cannot run, so compare figures, not only checks. Re-run the captures on the same data state, then compare each metric with its earlier figure and an independent computation. Where a figure would move beyond what was approved, stop and put it to the owner with the size of each reading. Search for readers of what changed in the approved scope, and check whether a failing check also fails at the base before attributing it to the change. State what the checks could not see.

### Compose

- capturing-requirements
- designing
- planning
- generating-dbt-model
- semantic-model
- validating-semantic-model
- data-contract
- validating-data-contract
- running-dbt-in-sandbox
- verifying

### Ask first

- If unresolved, what is the change to the mart, a rename, an added field, a changed grain or a combination, and which semantic model, contracts, report definitions, access declarations and tests state its shape?
- If unresolved, may a renamed or removed column keep a deprecated alias for a stated period or leave outright, who approves leaving as a breaking change for each published contract that names it, and who removes an alias at its end point?
- If unresolved, must every metric return identical figures or may one move where intended, who approves it, which are the expected values, at which grains and precision, on what held-fixed data state and as-of date, and where may captured figures be kept?
- If unresolved, what is an added field's source or derivation, how are its nulls, zeros and invalid values treated, is it sensitive, and who may read it?
- If unresolved, how does a changed grain map an old row's measures, place or set aside records that cannot be placed, and read non-additive measures, and is an affected metric renamed, declared new, held or put to the owner?
- If unresolved, how do stored rows that cannot be rebuilt from sources, such as snapshots, history and incremental tables, take the new shape, by backfill, recompute from kept history or null, and is a full refresh allowed?
- If unresolved, which versioning rule moves a touched contract's version, and which changes count as breaking?
- If unresolved, which places may be searched for readers, such as other models, saved queries, report definitions, tests or a usage log, may a found reader be moved here or only reported to its owner, which platform model definitions follow, and is an unsearched reader accepted as unseen?

### Guardrails

- Do not change a metric's name, definition or population to keep its figure unchanged, or let a moved figure sit under an unchanged name unless the move is approved and shown as moved.
- Do not rename or remove a column a published contract names without the version move the approved rule requires, or retire its old name without the owner's approval of the breaking change.
- Do not declare a metric over an added field; that new published promise belongs to governed-metrics-in-semantic-model.
- Do not take a passing model validation as proof that a renamed binding still returns figures.
- Do not take the before figures from the changed code or from a data state the change already touched.
- Do not hand-edit a generated test or artifact; regenerate it from its source by the repository's own check.
- Do not count a check that fails at the base as fixed or caused by this change, and do not count it as a pass.
- Do not drop or weaken a test, constraint or contract rule, or edit a mart row, a seed or a source column, to make the figures or the checks agree.
- Do not deploy, refresh or publish the changed model to a platform service.
- Do not describe a rename as safe for readers outside the searched scope, or commit captured figures unless approved.

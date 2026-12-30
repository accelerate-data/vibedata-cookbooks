---
id: keep-semantic-model-in-step-with-mart
title: Change a mart with its semantic model, contracts and readers, and prove every metric's figures are unchanged or approved
trigger:
  - A mart is about to change by a rename, an added field or a changed grain, and the model, its contracts and report definitions must move with it.
  - A mart change is under review and the model, contracts, report definitions and readers have not yet moved with it.
  - A mart change must ship with the model change in one reviewable change, with proof that each metric still returns the agreed figures.
description: Change a mart and bring the Ossie semantic model, the contracts, the access declarations, the report definitions in the repository and the tests that state its shape into line in the same change, then prove each metric returns its agreed figures or, where the change moves one, that the move is named, sized and approved; code only.
pitch: Make the mart change and the semantic model change as one change, and prove each metric returns its agreed figures or that each move is approved.
search_title: Keep the semantic model in step with the mart
search_description: Change a mart with its semantic model, contracts and tests in one change, and prove each metric returns its agreed figures or an approved move.
job_category: maintain
area: semantic-layer
readiness: supported
surfaces:
  - intent
output: action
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
    - snowflake
  tools:
    - dbt
    - ossie
    - odcs
qualifiers:
  - Needs an existing semantic model and the mart it reads; authoring either from nothing is outside this Recipe.
  - A figure that moves is approved as intended or the change stops; none sits unflagged under an unchanged name.
  - Metric wording comes from the owner; a metric replacing none here belongs to governed-metrics-in-semantic-model.
  - Removing a metric instead of moving it is a metric removal, not this Recipe's change.
  - A second relation or contract version kept beside the old one belongs to versioned-data-contract-cutover.
  - Drift after a mart change has shipped is audit-semantic-model-against-sql-and-warehouse; before that, it is here.
  - Code only; deploying to a platform's semantic layer or BI tool is outside this Recipe.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - governed-metrics-in-semantic-model
  - audit-semantic-model-against-sql-and-warehouse
  - versioned-data-contract-cutover
  - fabric-direct-lake-semantic-model
  - trace-governed-metric-to-sql-and-sources
  - reverse-engineer-semantic-model-from-dbt-marts
  - prove-dbt-change-safe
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

Change <mart> as requested, <mart_change> such as a renamed column, an added field or a changed grain, and bring <semantic_model> and every contract, report definition, access declaration and test that states the mart's shape into line in the same change. Inherit the Intent's repository, platform, Domain, marts and approved requirements, and resolve only the semantics they leave open. Deliver one change in which the mart and every artifact that states its shape move together, any platform definition left out as approved listed, before and after figures or refusals for every metric the model declares, captured figures kept only where approved, each unchanged or, where the change moves it, named, sized and approved as intended, each touched published contract at the version the approved rule requires, every reader of what changed in <reader_scope> found and moved as approved or reported to its owner, and the places not checked stated. Deliver the changes as code and publish nothing.

## Verified by

- Except a platform definition or reader left out as approved, the mart and every artifact stating its shape move in one change, and a search of approved surfaces finds no old-shape reference but one listed at its location as another meaning or an approved deprecated alias equal to what it replaces.
- A renamed column equals the old one and an added one its approved source or derivation on every row it can be rebuilt for, under the approved null, zero and invalid-value treatment, each treated row shown; other stored rows take the approved carry-over, backfill, recompute from kept history or null.
- A changed grain places or sets aside each old row as approved, set-aside rows listed with their reason; additive measures tie to the old total at the approved precision once set-aside amounts and approved moves are shown, and row count, keys and carried measures equal an independent derivation.
- Each declared metric has a figure or refusal before and after, from one data state and as-of date at approved grains and precision, else unproven without an unchanged state; before figures are checked against approved expected values, a difference sized and named, else unproven; a move is approved.
- Each metric the model can compile equals, at approved grains and precision, a value derived independently from the records it rests on under the approved definition, and a refused shape keeps its independent value and refusal; an earlier difference is sized and named and left to the audit Recipe.
- No metric name, definition, binding or compile status differs except as approved; a renamed or replacing metric links to the old one with its independent value; a held or owner-pending metric shows its reason, before figure, independent value and move size, and the change is reported incomplete.
- Each reader of what changed found in the approved search, directly or through downstream relations, such as models, metrics, saved queries, report definitions, tests and contracts, is moved as approved or reported to its owner with its effect; readers outside it are stated unseen.
- Each touched published contract carries the version the approved rule requires with its reason, an untouched one keeps its version, a change the rule counts as breaking, such as a removed column or changed grain, carries the owner's approval to ship in place, and an alias states its end point.
- Each test, constraint, contract rule and access rule on a renamed column or changed key follows it, none dropped or weakened beyond a removed column's own; an added field carries the checks its approved type and nullability need and only the access its approved audience needs.
- The model definition kept in the repository for each platform, such as a Fabric semantic model, follows the same change or, where the approved scope leaves it out, is listed with the reason; nothing is deployed or refreshed.
- No row of the mart or a moved reader, and no seed or source, differs beyond the approved change, and the figures comparison is shown able to fail on a changed value, a duplicate row and a mislabelled key.
- Each model, data and contract check passes, fails identically at the base or is unproven as unrunnable, neither counted as a pass; one the change breaks leaves the change incomplete; a failure outside the changed scope is named, not fixed or hidden, and what the checks could not see is stated.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, marts and approved requirements, and resolve only the semantics they leave open. Capture the unchanged model's figures for every metric from its own compiled queries, recording any refusal, on a fixed data state and as-of date, before the first change, or from the last state without the change where it already exists, else reporting the comparison unproven and the change incomplete, and compare them with the agreed expected values, keeping captured figures only where and as long as approved. Make the mart change, then move the model, the contracts, the report definitions, the access declarations and the tests in the same change, regenerating generated tests from their source rather than editing them. A binding that names a column the relation no longer has can pass the model's own checks while the metric cannot run, so compare figures, not only checks. Re-run the captures on the same data state, then compare each metric with its earlier figure and an independent computation at the approved precision. Where a figure would move beyond what was approved, stop and put it to the owner with the size of each reading. Search for readers of what changed in the approved scope, directly and through downstream relations, and check whether a failing check fails the same way at the base before attributing it to the change; a check the change breaks is fixed or leaves the change incomplete. State what the checks could not see.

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

- If unresolved, what is the change to the mart, a rename, an added field, a removed column, a changed grain or a combination, and which contracts, report definitions, access declarations and tests state its shape?
- If unresolved, may a renamed or removed column keep a deprecated alias for a stated period or leave outright, and who removes an alias at its end point?
- If unresolved, must every metric return identical figures or may one move where intended, who approves it, which are the expected values, at which grains and precision, on what held-fixed data state and as-of date, and where and for how long may captured figures be kept?
- If unresolved, what is an added field's source or derivation and type, how are its nulls, zeros and invalid values treated, is it sensitive, and who may read it?
- If unresolved, how does a changed grain map an old row's measures, place or set aside records that cannot be placed, and read non-additive measures, and is an affected metric re-expressed, renamed or replaced in the owner's wording, held, or put to the owner?
- If unresolved, how do stored rows that cannot be rebuilt from sources, such as snapshots, history and incremental tables, take the new shape, by carrying stored values over, backfill, recompute from kept history or null, and is a full refresh allowed?
- If unresolved, which versioning rule moves a touched contract's version, which changes count as breaking, and who approves shipping a breaking change in place rather than as a version kept beside the old one?
- If unresolved, which places may be searched for readers, such as other models, saved queries, report definitions, tests or a usage log, may a found reader be moved here or only reported to its owner, and which platform model definitions follow?

### Guardrails

- Do not change a metric's name, definition or population to keep its figure unchanged unless that change is approved and shown, or let a moved figure sit under an unchanged name unless the move is approved and shown as moved.
- Do not change a column or the grain a published contract states without the version move the approved rule requires, or ship a change the rule counts as breaking, such as retiring an old name, without the owner's approval.
- Do not declare a metric over an added field unless it re-expresses or replaces an affected metric as approved; a metric replacing none belongs to governed-metrics-in-semantic-model.
- Do not take a passing model validation as proof that a renamed binding still returns figures.
- Do not take the before figures from the changed code or from a data state the change already touched.
- Do not hand-edit a generated test or artifact; regenerate it from its source as the repository's own generator does.
- Do not report a check that fails at the base as passing unless it passes at the head, or excuse a new or larger failure at the head because the base fails too.
- Do not drop or weaken a test, constraint, contract rule or access rule beyond a removed column's own, or edit a mart row, a seed or a source column, to make the figures or the checks agree.
- Do not deploy, refresh or publish the changed model to a platform service.
- Do not describe a change as safe for readers outside the searched scope, or commit captured figures unless approved.

---
id: add-contracts-to-uncontracted-published-relations
title: Add data contracts to published relations that have none, with open business questions queued for their owners
trigger:
  - New relations keep being published, some have a contract, and nobody can say which published relations have none.
  - Matching contracts to relations by model file name gives wrong answers where a relation is published under a different name.
  - A contract tool can draft a contract from the data, but a business meaning it cannot read must be asked of someone, not guessed.
  - Readers of a newly published relation have no stated grain, key, nullability or allowed values until a contract is written.
description: On each run, find the published relations that have no contract by their published name, draft one contract per uncovered relation in the approved scope from its data, queue each business meaning neither the data nor the repository shows with its owner, and report what was left alone.
pitch: Keep contract coverage current as a project grows, with open business questions queued for their owners instead of guessed.
search_title: Add data contracts to uncontracted relations
search_description: Draft a contract for each published relation that has none, and queue every business meaning the data cannot show for its owner to answer.
job_category: build
area: data-quality
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - boundary_relation
  - uncovered_relation
  - data_contract
  - review_queue_item
  - layer_declaration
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
  - Needs a compiled dbt project and contracts kept as files; relations that are not built get no contract.
  - Finishing a skeleton contract, adding dbt enforcement and a CI diff gate belong to the contract adoption Recipe.
  - A breaking change to a contracted relation belongs to the contract cutover Recipe.
  - Repeating the run on a schedule belongs to orchestration; this Recipe delivers one re-runnable pass.
  - Semantic model and ontology authoring are outside this Recipe.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - adopt-boundary-data-contracts-on-existing-dbt-repo
  - versioned-data-contract-cutover
  - publish-boundary-contracts-on-re-engineered-gold
evidence:
  features:
    - capturing-requirements
    - designing
    - planning
    - data-contract
    - validating-data-contract
    - verifying
  evals: []
---

## Prompt

Add a data contract to every published relation in <contract_scope> that has none, so coverage stays current as new relations land. Inherit the Intent's repository, platform, Domain, layers, built relations and approved requirements, and resolve only the semantics they leave open. Work out the uncovered relations from the compiled project by each relation's published name and schema, never its model file name. Deliver, for each uncovered relation in the approved scope, one contract stating its published name, its grain and key as observed or an open key question queued with its owner, and, for each column, its type, nullability and, where approved, allowed values as the built data shows, or the reason it has none; a review queue entry for each business meaning neither the data nor the repository shows, naming who should answer it; each contract's approved status, with a contract that carries an open question counted as not judged; and a report listing the contracts written, the relations set aside or excluded with their reason, the relations already contracted and left unchanged, and the relations not yet in scope. Published models, values and tests stay as they were.

## Verified by

- The uncovered relations are derived, not supplied: each listed name and schema is a built object or marked unbuilt, every other built published relation has a contract declaring that name and schema, rerunning on the same state gives the same list, and each exclusion shows its approved reason.
- Each uncovered relation in the approved scope ends with exactly one contract whose name and schema match the published relation, or is set aside or excluded as approved with its reason and any failing command and error; no other relation gains or loses a contract.
- Each grain, key, null, value and type claim is backed by an observation on the built relation over the approved extent, stated with the contract: a duplicate-key and null count for a key, required and allowed values only in the approved rule form, built types; an unobserved one is not written.
- Each new contract's key, null and allowed-value rules hold, and its columns and types equal the built relation's, by a query independent of the contract tool over the same extent; a claim it contradicts is corrected to what it shows or removed and queued, and recorded as a finding.
- A business meaning that cannot be read from the data, the model SQL, the repository's design records or its glossary is left undescribed and queued with the role that should answer; no contract states a meaning or rule that the data and repository do not support.
- Only a contract whose grain, key, null, value and type claims were all observed carries the approved judged status; one with an open question, a partial measurement or an empty relation carries the approved provisional status, counts as not judged, never passing, and the report counts each status.
- Relations that already hold a contract keep their contract file byte for byte and are listed by schema with whether it still matches the built columns and types; a provisional contract, a drifted one and one naming no built relation are reported and queued where approved, never changed.
- Published models, schema files, tests, values, grain and names are unchanged; each difference between a new contract and what its model already declares is reported as a finding and not fixed.
- Layers are declared only as approved, and a schema only where the run contracts a relation in it unless approved; other schemas holding published relations are listed as not yet in scope, and a relation a declared layer's check flags but the run does not contract is listed with its reason.
- Rerunning the derivation after the run lists none of the relations contracted as uncovered; set-aside, excluded and not-yet-in-scope relations still appear with their reason, and the rerun writes no contract file and adds no queue entry for a question already queued.
- Findings the checks raise and the run does not clear, such as relations no semantic model names, are stated with their count and cause and are not cleared by an unapproved exclusion or document; a gate that did not run is reported unrun.
- The report accounts for every relation the derivation lists exactly once, as contracted, set aside, excluded or not yet in scope, and lists the already contracted relations apart; anything the checks cannot prove is stated.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, layers, built relations and approved requirements, and resolve only the semantics they leave open. Derive the published relations from the compiled project and compare each one's published name and schema with the name and schema each contract declares, never the model file name, so a relation published under an alias reads as covered; a contract that declares a name and schema counts as covering it, and its drift from the built columns is reported. Settle with the owner which layers and relations are in scope, which are excluded and what counts as published, then draft only for the uncovered ones. Measure each built relation's grain, nulls, types and distinct values over the approved extent with queries the contract tool does not write, and state only what those queries show. Queue what neither the data nor the repository's model SQL, design records or glossary shows instead of describing it, naming the role that should answer. Leave contracted relations, models, schema files and tests untouched, compare each new contract with what its model already declares, and report the differences as findings. Record the findings the checks raise rather than clearing them, rerun the derivation to show a clean second run, write the report, and state what the checks cannot prove.

### Compose

- data-contract
- validating-data-contract
- capturing-requirements
- planning
- profiling-source-data
- verifying

### Ask first

- If unresolved, which layers and schemas are in scope, what counts as a published relation (ephemeral models are not; a declared model with no built object is listed as unbuilt, never dropped), which relations are excluded, and are the rest listed as not yet in scope?
- If unresolved, which status marks a contract whose grain, key, null, value and type claims were all observed, and which marks one that carries an open question, a partial measurement or an empty relation?
- If unresolved, who answers each business question in the review queue, by subject area or role, where is the queue kept, and who is the fallback when no role can be named?
- If unresolved, is a relation that cannot be built or read set aside or excluded, which environment's data is measured, and are large relations measured in full or over a window?
- If unresolved, is an existing provisional, drifted or unmatched contract only reported, or also queued with an owner?
- If unresolved, which schemas are declared as contract layers so the project's own check recognises them, and does a declared layer owe a contract on every later run?
- If unresolved, does an observed null-free column become a required rule and an observed value set a closed one, or is each stated as observed and queued, what minimum evidence counts, and where may observed values appear (contract, queue entry or report) and for how long?
- If unresolved, how is a relation identified when it is published under an alias, with per-environment schema names or in another database or catalog, and how are sensitive and loader metadata columns described?

### Guardrails

- Do not decide a relation is covered or uncovered from its model file name; compare the published name and schema.
- Do not write a description, key, null rule or value rule that the data and repository do not support; queue it with the role that should answer.
- Do not change a published model, schema file, test, value, name or existing contract to make a contract or check pass.
- Do not report a contract with an open question, a partial measurement, an empty relation or an unrun gate as passing; state it as not judged or unrun.
- Do not write a contract for a relation that was not built or cannot be read, and do not build one here; set it aside or exclude it as approved, with the failing command and error.
- Do not clear a finding by adding an unapproved exclusion, semantic document or layer declaration; record it with its owner.
- Do not declare a layer the owner has not approved, or put observed values or customer data in a contract, queue entry or report beyond the approved retention.
- Do not add dbt enforcement or edit model files here; enforcement belongs to the contract adoption Recipe.

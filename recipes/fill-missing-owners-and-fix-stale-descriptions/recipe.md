---
id: fill-missing-owners-and-fix-stale-descriptions
title: Fill missing owners and descriptions on published dbt models, and bring stale ones back in line with the SQL
trigger:
  - Published tables have no owner, and nobody knows whom to ask when a number looks wrong.
  - A column is described as days while the SQL returns hours, or a table described as weekly holds a row per day.
  - The team named as a model's owner has closed, or the person has left.
  - A catalog, an assistant or a new analyst relies on descriptions nobody has checked since the models changed.
description: Give each published dbt model in the approved scope an owner with evidence of where it came from, or list it as open where approved, give it a description, describe its in-scope columns, correct the text its SQL no longer matches, and raise any agreed rule the model breaks instead of hiding it, without changing the models, their tests or the data they publish.
pitch: Give the published dbt models in scope an owner and a description people can trust, with each correction proven.
search_title: Update dbt model owners and descriptions
search_description: Find published dbt models with missing owners or descriptions. Check each description against the SQL and correct the differences.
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
  - model_owner
  - model_description
  - column_description
  - documentation_gap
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
  - Needs a dbt project that builds, with data to check the text against.
  - Needs someone who can confirm owners and explain meanings the project does not show.
  - Changes documentation and ownership only; a model that looks wrong becomes follow-up work.
  - Contracts for relations that have none belong to add-contracts-to-uncontracted-published-relations.
  - A unit or code that changed in the source data belongs to catch-silent-source-meaning-change.
  - Metric wording is outside this Recipe; where a model's text is generated from a semantic model, it is corrected there.
  - Owners of checks and alerts, and removing models nothing reads, are outside this Recipe.
  - Covers text kept in this repository; showing it in the warehouse or a catalog follows the project's settings.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - add-contracts-to-uncontracted-published-relations
  - adopt-boundary-data-contracts-on-existing-dbt-repo
  - audit-semantic-model-against-sql-and-warehouse
  - reverse-engineer-semantic-model-from-dbt-marts
  - catch-silent-source-meaning-change
  - close-check-coverage-gaps-and-prune-stale-checks
  - assess-consumer-impact-before-relation-change
evidence:
  features:
    - generating-dbt-model
    - data-contract
    - shipping
  evals: []
---

## Prompt

Fill the missing owners and descriptions on the published dbt models in <project_scope>, and correct the ones that no longer match the SQL. List every published relation in scope with its owner, its description and a description for each in-scope column of the built relation, and sort the owners and texts into missing, wrong, unproven and still true. Give each relation an owner with evidence of where it came from, the approved fallback marked as one, or list it as open where approved, and replace an owner shown to be gone. Write each missing description and correct each wrong one from what the SQL does and the built rows show, in the place where the text is kept. Where a text or an approved document states an agreed business rule the model does not follow, show it to me with the number of rows affected and handle it as approved. Ask about any meaning the project does not show. Leave true text as it is unless an approved rule changes it. Deliver the documentation changes as code, the gap list before and after, each correction with its old text, new text and proof, the source of each owner, and what is still open. Do not change the models, their tests or the data they publish.

## Verified by

- Each published relation in the approved scope is listed before and after with its owner, description and in-scope columns, taken from the built relation, so one with no entry at all still counts as a gap; one set aside because it cannot be built is listed with its reason and never counted as filled.
- Each of those relations ends with an owner and a description, each in-scope column with a description; fallback or unconfirmed owners and texts saying a meaning is not recorded are counted apart; a gap or undecided text is listed with its reason and who can answer, and the scope is then incomplete.
- Each added or changed statement agrees with the SQL and, where testable, separate checks of rows or inputs (grain, filters, units, dates, sources, limits, values), or as approved states an agreed rule or is marked unconfirmed; a meaning cites its source; rows from earlier SQL are worded as approved.
- Each statement in the existing texts is compared with the SQL and ends as kept, corrected, raised as a question or, where nothing confirms or disproves it, handled as approved; each correction shows the old text, the new text and the SQL, data, document or approved answer that proves the old wrong.
- Text that was already true stays word for word, unless an approved wording rule or the approved master place changes it, and each such change is listed.
- An agreed business rule the model does not follow, stated in an existing text or an approved document, is reported with its source and the number of rows affected, or why they cannot be counted, and handled as approved; no text stating one is changed to match the SQL without that approval.
- Each owner shows its source, such as a document or approved answer, and is confirmed in place, and agreed where required, or listed as unconfirmed; one shown to be gone is a gap until replaced, with why, and the old name shown only as approved; a fallback is marked; differing sources are both shown.
- No text added or corrected gives a meaning, unit, reason or rule that the SQL, the data, the project's documents or an approved answer does not support; a meaning nobody can explain, and an existing statement nothing confirms or disproves, are handled as approved and listed.
- Each column entry names a column of the built relation; one for a renamed or dropped column is corrected or removed and listed, or, where it carries a test or a contract promise, left and reported as follow-up work.
- Text generated from another file is corrected where it is kept, so generating it again leaves the new text in place; shared text is changed only where the change is true for every relation that uses it, otherwise the relation it does not fit gets its own text.
- On the same input, published rows, columns, types and names are unchanged apart from approved run-time columns, and so are the SQL each model runs and the tests; besides text and owners, only the version of a contract whose text or owner changed moves, where its own rules require it.
- The outcome lists the gaps filled, the corrections, each owner's source, the models that may be wrong as follow-up work, and the gaps outside the scope as approved, and says what was not compared.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and approved requirements, and resolve only what they leave open. List the published relations in scope, take each one's columns from what was built, and save the gap list before changing anything. Read the SQL back to where each value is set, with the tests, contracts, shared text, reports and documents that mention the model. Compare each existing text with the SQL one statement at a time and test it on the rows, since a text can be wrong while every test passes. Gather the evidence for each owner and check that the team or person is still in place, listing those you cannot confirm. Bring the user one set of questions: owners nobody can show, agreed rules the model may break, with the number of rows affected, and codes or terms nobody has explained. Then write the missing texts and correct the wrong ones where each is kept, and leave true ones alone unless an approved rule changes them. Check every new sentence as strictly as the old ones, then read the whole entry again. Where a contract or shared text feeds the entry, generate it again and check the other relations that use it. Build again, compare the published rows and columns with the state before, make the gap list again with the same method, and report the corrections with their proof, the source of each owner, the models that may be wrong and the gaps left open.

### Compose

- surveying
- capturing-requirements
- generating-dbt-model
- data-contract
- semantic-model
- running-dbt-in-sandbox
- verifying
- shipping

### Ask first

- If unresolved, which models, schemas or groups are in scope, which count as published, must every column be described or only some, is one that cannot be built set aside with its reason, and are gaps in unpublished models listed or only counted?
- If unresolved, when a text and the SQL disagree, which is right and who decides; which documents or people hold the agreed rules, and which reading holds when a rule can be read two ways; does a kept rule text say the model breaks it; and what does a text say where older rows follow earlier SQL?
- If unresolved, what counts as an owner, such as a team, a role or a person, may a model have more than one, and must a named owner agree; what proof is enough; which source wins when two disagree; and does the owner of a report also own the model behind it?
- If unresolved, what shows that an owner has left or closed, and who takes over; when nobody can be shown to own a model, does a fallback team own it, marked as one, or does it stay open?
- If unresolved, who can explain a code, flag or term the project does not define; when nobody can, does the text say the meaning is not recorded or stay empty; and is an existing statement nothing confirms or disproves kept, marked as unconfirmed or removed?
- If unresolved, where are owners and text kept if there is no place yet; which place is the master when there are several, such as model files, contracts, shared text or a semantic model, and may it replace true text elsewhere; and what is recorded beside an owner, such as its source and date?
- If unresolved, may a text hold counts or lists the next load can change; may a text or report hold values from the data or people's names; what language, length and style apply; and may true text be reworded to fit them?
- If unresolved, who approves the texts and owners, which environment's data are they checked against, which columns change on every run, where and how long may a before copy of the rows be kept, do a contract's readers need notice, and is the change left as a pull request for a person to land?

### Guardrails

- Do not change a model, its tests, its names or its data to make a description true; report it as follow-up work.
- Do not rewrite a text to match the SQL where it may state an agreed rule; report it with the number of rows affected, or why they cannot be counted, and follow the approved decision.
- Do not guess an owner, or take one from commit history or a file's author unless that is approved as proof; ask, or use the approved fallback and mark it.
- Do not describe a column from its name alone; read where the SQL sets it and look at its values.
- Do not add a detail that the SQL, the data, a document or an approved answer does not show, such as where or why something happened.
- Do not reword a true text while correcting the one beside it, unless an approved wording rule or the approved master place requires it.
- Do not count an empty text, a placeholder or one that only repeats the name as a description; one saying a meaning is not recorded still says what the rows show.
- Do not write a count, a date range or a list the next load can change into a text unless approved.
- Do not correct only the generated copy of a text, or change shared text to suit one relation while others rely on it.
- Do not put row values or people's details in a text, a report or a pull request, or keep or commit a copy of the published rows, beyond what is approved.

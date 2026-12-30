---
id: take-over-undocumented-pipeline
title: Take over an undocumented pipeline by describing what it does today and holding that behaviour with tests
trigger:
  - The person who built a pipeline has left, and nobody can say why it drops, changes or replaces certain rows.
  - Each past break was patched in place, and the patches were never written down.
  - The team must change an inherited pipeline and cannot tell which published figures the change would move.
  - The comments or documents of a running pipeline no longer agree with what it publishes.
description: Describe what an inherited pipeline does today, from the first input it reads to the outputs people use, with every rule and patch checked against the code and the data, hold the approved behaviours with tests shown to fail when they change, and list what looks wrong or has no known reason, without changing what the pipeline does beyond approved test runs and an approved stop when one fails.
pitch: Turn a pipeline nobody can explain into one with a checked description and tests that guard its next change.
search_title: Document an inherited pipeline and test its behaviour
search_description: Trace an undocumented pipeline from its sources to its outputs. Verify the description and add tests that protect the next change.
job_category: maintain
area: data-quality
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - pipeline
  - pipeline_behaviour
  - behaviour_test
  - source_to_target_map
  - suspected_defect
  - open_question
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
  - Needs the pipeline's code and settings in the repository, and inputs it can be run on.
  - Needs a place to run the pipeline that cannot write to its published outputs or reach anyone it notifies.
  - For a load and dbt models the team runs; converting legacy database code belongs to the legacy Recipes.
  - Describes and holds behaviour as it is; correcting a suspected defect is follow-up work.
  - Restructuring the code while keeping its output belongs to dbt-refactor-output-identical.
  - Judging one proposed change belongs to prove-dbt-change-safe.
  - Checks on whether incoming data is valid belong to close-check-coverage-gaps-and-prune-stale-checks.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - dbt-refactor-output-identical
  - prove-dbt-change-safe
  - close-check-coverage-gaps-and-prune-stale-checks
  - trace-governed-metric-to-sql-and-sources
  - assess-consumer-impact-before-relation-change
  - inventory-legacy-database-over-mcp
evidence:
  features:
    - capturing-requirements
    - running-dbt-in-sandbox
    - verifying
    - shipping
  evals: []
---

## Prompt

Take over <pipeline_name>, which nobody can explain any more. Find out what it does today, from the first input it reads to <published_outputs>, including its load step, schedule, settings and any list or file kept by hand. Run it away from its published outputs and write down each rule, default and patch: where it is, what it does, which rows and amounts it affects, shown as approved, and its reason with the source of that reason, or that the reason is unknown. Show which source columns and rules feed each published column. Add tests that hold the approved behaviours as they are today, and show that each one fails when its behaviour is changed. Where something looks wrong, or a comment or document says something else, show me with the rows and amounts affected and handle it as approved. Ask me about the reasons you cannot find. Deliver the description and the tests as code, the list of what looks wrong, the open questions, and what no test holds. Do not change what the pipeline does or publishes, apart from approved test runs and an approved stop when one fails.

## Verified by

- Every rule, default, patch and setting that can affect the outputs in scope, from the first input to the published column, is one entry with its place in the code, its effect, its reason or "unknown", and its test or why it has none; code that no longer has any effect is an entry too.
- Each statement agrees with the code and with a run on named inputs; counts and amounts affected come from that run and are shown as approved, and a rule that run never reaches, or a step not run, is marked as such instead of described as active.
- Records the pipeline leaves out, merges or never reads, including whole files and missing deliveries where the inputs show them, are counted under the rule or cause responsible, so inputs and outputs reconcile and anything unexplained is listed.
- Each published column in scope is traced to the source columns and rules that feed it, and a column whose source cannot be found is listed as open.
- Expected values in the tests come from known inputs and the described rule worked out separately, not from the pipeline's own calculation or a copy of its output alone, so a test does not repeat the code it checks.
- Each approved behaviour has a test that fails, and names the behaviour, when that behaviour alone is changed in a copy; a change no test catches is listed with the behaviour left unprotected.
- With the pipeline unchanged, the tests give the same result on a second run, on a later date and after a normal new delivery, and an edit that changes no behaviour does not fail them; any exception is listed with its cause.
- A result that depends on the run date, the kind of run, repeated or failed runs, or the order rows are read is described as such, with what varies; any test of it fixes that condition or checks what stays the same, and a kind of run left out as approved is listed as not described.
- Each behaviour that looks wrong, and each comment, document or pair of outputs that disagrees, is listed with evidence and its rows and amounts, shown as approved, or why they cannot be counted, and handled as approved; a test holding one says it records today's behaviour, not a correct one.
- Each reason cites the code, history, document or person it came from; one nobody can give stays "unknown", and a likely explanation is included only where approved and marked as a guess.
- Differences between the published outputs and a run on the same inputs, beyond approved ones such as rounding, are listed and explained by a described behaviour, a hand edit, earlier code or inputs, or an unknown cause, and are never removed to make the two agree.
- The pipeline's code, settings, schedule and published outputs are unchanged, apart from approved corrections to comments or descriptions and approved test runs or stops; the outcome says how to run each test, which run on their own and when, what a failure stops, and what stays unprotected.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and approved requirements, and resolve only what they leave open. Start from the job that runs, not from the models: follow its schedule, settings, load step, files and lists to the published outputs, because a value set by the job can override the one a model shows. Run each approved kind of run in a separate place, on inputs you can name, and check first that it cannot write to published outputs or notify anyone. Read each step for what it drops, replaces, defaults, joins and removes as duplicates, and measure every one on the run; look for rows that a patch catches although they were never part of the problem it was made for, and compare outputs that should agree. Compare the published outputs with your run, and explain each difference. Search history and documents for reasons, then bring the user one short list, ordered by effect on published figures: reasons you could not find, behaviour that looks wrong and texts that disagree. Write the description, then a test for each approved behaviour, using made-up inputs where the real ones never reach a rule. Change each behaviour in a copy and confirm that its test fails; run the tests again on unchanged code, on a later date and with a new delivery, from a plain checkout without your own settings. Prefer tests that check results over tests that search the code's text. Confirm that the pipeline is unchanged, and report what looks wrong, what is unknown and what no test holds.

### Compose

- surveying
- capturing-requirements
- dbt-unit-testing
- running-dbt-in-sandbox
- verifying
- shipping

### Ask first

- If unresolved, where does the pipeline start and end, which outputs and columns are in scope, and are jobs or reports that share its inputs or read its outputs included or only named?
- If unresolved, which behaviours must a test hold: every one that affects a published output or a named set; and are rules the data never reaches, dead code and arbitrary results, such as which of two copies wins, held by a test or only listed?
- If unresolved, is behaviour that looks wrong held as it is and listed, or left without a test until someone decides; who decides, and does anyone need to hear about it before this work is finished?
- If unresolved, who can explain the reasons and patches the repository does not, what counts as proof of a reason, and may a likely explanation be written down as a guess or must it stay unknown?
- If unresolved, may a comment, document or model description that disagrees with the code be corrected here, or only listed; and where a text may state the rule people agreed, who decides which is right?
- If unresolved, where may the pipeline be run, on which inputs, and in which kinds of run, such as a normal, first or full run or a rerun after a failure; which published copy is it compared with, and which differences are accepted, such as rounding or load times?
- If unresolved, may tests use real rows or people's details, or only made-up ones; may the description show measured amounts, only counts, or neither, and where is the rest kept; where may a copy of inputs or outputs be kept, and for how long?
- If unresolved, where are the description and tests kept, when do the tests run, may the pipeline's own job pick them up, does a failure stop the pipeline or only a proposed change, and is the work left as a pull request for a person to land?

### Guardrails

- Do not fix, tidy or remove a rule, patch or dead code while describing it; list it as follow-up work.
- Do not state a reason drawn from a rule's name, its values or the date it was added as fact; write one only where guesses are approved, marked as a guess.
- Do not call a behaviour correct or approved because a test now holds it.
- Do not trust a comment, a description or a model's default over the code and settings the job really uses.
- Do not run the pipeline where it can write to published outputs, move or delete its inputs, or notify anyone.
- Do not weaken or remove a test because it fails on a second run or a later date; find what varies and describe it.
- Do not let a new test join, slow or stop the pipeline's own job unless approved; check what the job's test selection picks up.
- Do not report a behaviour as protected unless its test failed when that behaviour was changed.
- Do not change published rows, or hide a difference that is not approved as accepted, to make the outputs match your run.
- Do not put real rows, amounts or people's details in the description, the tests or a pull request beyond what is approved, and never a password, key or token found in the code or settings; name only where it is kept.

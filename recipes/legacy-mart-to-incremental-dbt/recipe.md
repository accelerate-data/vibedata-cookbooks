---
id: legacy-mart-to-incremental-dbt
title: Migrate a legacy data mart to incremental dbt and reconcile each in-scope table after every compared delivery
trigger:
  - A small mart, from raw load through dimensions, facts and aggregates, still runs as stored procedures or Spark jobs that rebuild every table on each delivery.
  - The team wants the whole mart in dbt as one piece, changing only the rows a delivery affects, and needs proof that every table still matches.
  - Converting the mart object by object would leave open whether late, corrected or re-sent deliveries still give the same result end to end.
description: Move one legacy mart, written as stored procedures or Spark jobs, into dbt models that change only affected rows, bar approved full rebuilds, with every legacy step mapped, every in-scope table reconciled with the legacy result after every compared delivery, failed and repeated ones included, and each difference listed. Stops at accepted parity, before any cutover or history move.
pitch: Move a whole legacy mart to dbt that updates what each delivery changes, with every in-scope table checked against the old job after each compared delivery.
search_title: Move a legacy data mart to incremental dbt
search_description: Update only the data each delivery changes. Compare every table in scope with the old job after each delivery to verify the move.
job_category: re-engineer
area: transformation
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - legacy_mart
  - delivery
  - dbt_model
  - step_map
  - approved_baseline
  - parity_report
  - quality_gate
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
  - Needs the full code of the mart, its run order and its rule tables; unreadable parts are named and left unproven.
  - Needs the deliveries in order and the tables after each, from legacy runs or approved records; gaps stay unproven.
  - Needs each delivery, and other tables the mart reads as they stood then, on the target; an ingestion Recipe lands them.
  - A mart too large for one Intent starts with plan-legacy-warehouse-layers-to-dbt-intents.
  - One procedure that rebuilds its output uses legacy-sql-to-dbt; one that maintains a table, stored-procedure-to-dbt.
  - One table that several jobs write, outside a whole-mart move, belongs to consolidate-legacy-table-writers-to-dbt.
  - One procedure that writes several tables, not a mart of layers, belongs to split-multi-table-procedure-to-dbt.
  - Comparing two live systems at one moment belongs to cross-platform-live-reconciliation.
  - Making an existing dbt model incremental belongs to dbt-full-refresh-to-incremental.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - plan-legacy-warehouse-layers-to-dbt-intents
  - stored-procedure-to-dbt
  - split-multi-table-procedure-to-dbt
  - consolidate-legacy-table-writers-to-dbt
  - legacy-sql-to-dbt
  - notebook-transformation-to-dbt
  - scd-procedure-to-dbt-snapshot
  - validation-procedure-to-dbt-tests
  - dbt-full-refresh-to-incremental
  - cross-platform-live-reconciliation
evidence:
  features:
    - capturing-requirements
    - domain-modeling
    - designing
    - planning
    - generating-dbt-model
    - verifying
  evals: []
---

## Prompt

Move <legacy_mart>, whose <legacy_code> loads <deliveries> into <in_scope_tables>, into dbt in the current Intent. Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. Deliver a map from every legacy step, rule table and quality check to its dbt equivalent or a stated reason none is needed, dbt models that change only rows a delivery or other change affects, except a table approved by name for a full rebuild, and one way to run a delivery through the whole mart and recover it when it stops. After every delivery in the agreed sequence, reconcile every in-scope table with what the legacy code leaves, unchanged bar approved stand-ins, at the approved precision, and list each difference with its rows and cause. Reproduce legacy behaviour, mistakes included, unless the new mart cannot and the difference is approved; which deliveries are refused, what a failed one leaves and how keys are generated follow approved rules, each departure listed. Report each defect as follow-up work. State what stays unproven, and stop at accepted parity: no cutover, no retirement, no history move beyond the starting state.

## Verified by

- Every legacy step, rule table, quality check and column rule maps to a dbt equivalent, a stated reason none is needed, or an approved listed difference; each table, column or side effect left out as approved, and each legacy defect found with the rows it affects, is listed.
- After every delivery or other run in the agreed sequence, every in-scope table matches the legacy result row by row, duplicates counted, on compared columns at the approved precision, apart from approved listed differences; what that result lacks or holds only as totals is stated unproven.
- The comparison holds in each approved environment and time zone and can fail: a compared value changed beyond the approved precision, or a lost or added row in any table with a legacy result, is reported, and a difference is listed with its table, delivery, rows and cause.
- The rows each delivery wrote are shown per table; bar one approved by name for a full rebuild, with its reason, they are only new, changed or removed rows that it, or another change it picks up (an earlier failed delivery, a rule, date or other input), can affect, worked out apart from the models.
- A late line, a corrected or re-sent delivery and a changed rule or other input each reach every table, version, fact and total the legacy result shows them reaching, and no other, apart from approved listed differences; any case the sequence lacks is checked on made-up lines or stated unproven.
- Repeating a delivery leaves the compared columns of every table as the legacy job leaves them after the same repeat, apart from approved listed differences, or is stated unproven where no legacy result exists, and what the repeat writes is stated.
- A delivery the legacy job refuses or stops on, such as a failed quality check, a missing required value or a wrong type, also stops the new mart, which names the reason, reports the failure and leaves the tables as approved; a delivery only one of the two refuses is an approved listed difference.
- A run interrupted at any step, as opposed to stopped by the data, recovers as approved: resuming gives the uninterrupted result, undoing gives the state before the delivery, and no other delivery starts before the interrupted one is resolved.
- After a failed delivery and the next successful one, tables that waited for a passed check match the legacy result, apart from what the approved refusal or failure rule leaves out, which is listed, or are stated unproven where no legacy result exists.
- Each fact row points at the dimension version the legacy rule gives it; generated keys follow the approved key rule, and where that rule is a stable key, no key changes meaning between deliveries.
- Replaying the agreed deliveries in order from the approved starting state into a new, separate copy gives the same compared columns as the mart maintained delivery by delivery, with generated keys compared by the row they identify.
- With no delivery, input change or agreed run waiting, started, interrupted or part-undone, an ordinary build of the project neither fails because of the mart nor changes it; the legacy code in use and its consumers are unchanged, and this work changes legacy tables only through an approved run.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, sources and approved requirements. Read all of the mart's code first: every step in run order, its rule tables, quality checks, column rules, tie-breaks and what a failed run leaves behind. Profile the deliveries for late, corrected, repeated and exceptional lines. Settle the baseline and prove it: replay the legacy code on the agreed deliveries, or use approved recorded results, and keep it apart from the new code. For each table, state which rows a delivery can affect and why, and have any full rebuild approved by table name before building it. Build table by table in dependency order, and compare each with the baseline after every delivery before starting the next. Then prove the whole: all deliveries in order, repeats, a failed delivery, interruptions at different steps, an undo where approved, and a full replay into a new copy. Work out affected rows and expected values by a route that shares no code with the models. For rules the deliveries never exercise, run made-up lines through the legacy code itself where it can run, and state the gap where it cannot. Watch where engines differ: rounding at exact halves, blank against missing values, loose type casts, date order, ties and matching on missing keys. Report legacy defects as follow-up work and state what is not proven.

### Compose

- capturing-requirements
- profiling-source-data
- generating-dbt-model
- running-dbt-in-sandbox
- documenting-dbt-models
- verifying

### Ask first

- If unresolved, which tables and legacy steps are in scope, which tables of the mart are left out and which columns are outside parity, does any other job or manual fix write them and how is that treated, and which project structure and names must the new tables follow?
- If unresolved, where may the legacy code run, or which recorded results stand in for it and who approves them, and where and for how long may copies of deliveries and results be kept?
- If unresolved, which run modes and parameter values are in scope, including runs with no new delivery, which deliveries, in which order and from which starting state, form the comparison, including late, corrected, repeated and failed ones, and is the match exact or within an approved precision?
- If unresolved, may any table be rebuilt in full on each delivery, and which one, given that every other table changes only affected rows?
- If unresolved, must generated keys keep the legacy values, even where the legacy job renumbers many rows on each delivery, or may they follow another rule that stays stable between deliveries?
- If unresolved, what must a failed, stopped or refused delivery leave in each table, does a failed one block the next, may the new mart refuse a delivery the legacy job loads, such as one with an ambiguous date, and is an interrupted one resumed, undone or either?
- If unresolved, which rule decides an outcome the legacy code leaves to chance or the new platform cannot reproduce, such as a tie or a date whose reading depends on a server setting, may that difference be accepted and listed, and who approves it?
- If unresolved, what stands in for any clock, session, random or user value the legacy code reads while comparing, and in which environments and time zones must the match hold?

### Guardrails

- Do not claim parity from the final state alone; every in-scope table is compared after every agreed delivery or run.
- Do not correct a legacy defect the new mart can reproduce, even as a listed difference; report it as follow-up work and route a wanted output change to a separate change. Only the approved refusal, failure and key rules may depart from it, each departure listed.
- Do not edit the legacy code beyond an approved stand-in in a copy, alter its recorded results, widen the precision, or leave out a table, column or delivery to make the comparison pass.
- Do not use a baseline or an expected value that shares logic with the new models.
- Do not rebuild a table in full, or rewrite unchanged rows, unless that table was approved for it by name.
- Do not start a delivery while an interrupted one is unresolved, or treat an interrupted, failed or undone one as loaded, unless the approved failure rule keeps a legacy record that marks a failed one so.
- Do not let made-up lines, comparison runs or a stand-in value such as a fixed date reach the published models or a table people use, or, unless approved, the live legacy database.
- Do not switch consumers, retire the legacy mart or move its history here beyond the approved starting state of the comparison; accepted parity alone authorizes none of them.
- Do not commit copies of deliveries, legacy tables or results to the repository unless approved, or keep them elsewhere or longer than approved.
- Do not change models outside the mart.

---
id: restore-direct-lake-after-directquery-fallback
title: Restore Direct Lake mode on a semantic model that fell back to DirectQuery or failed to refresh
trigger:
  - Reports on a Direct Lake semantic model have slowed, and nobody can say whether its queries still run in Direct Lake or have fallen back to DirectQuery.
  - A Direct Lake model has failed to refresh, or its tables are unframed, and its queries no longer run in Direct Lake or fail.
  - A gold table was swapped for a view, or row-level or object-level security was added at the SQL endpoint, and the model got slower afterwards.
  - Data growth pushed a table past a capacity limit and the model now reads through DirectQuery.
description: Find why a Direct Lake semantic model fell back to DirectQuery or failed to refresh, name the cause for each table, ship the fix where it is safe, escalate with evidence where it is not, and show the model's queries running in Direct Lake again with independently checked values.
pitch: Name why a Direct Lake model fell back to DirectQuery, fix it, and show its queries running in Direct Lake again with independently checked values.
search_title: Restore Direct Lake after a DirectQuery fallback
search_description: Find why a Direct Lake semantic model fell back to DirectQuery, fix the cause, and show its queries running in Direct Lake again with checked values.
job_category: fix
area: semantic-layer
readiness: planned
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - semantic_model
  - gold_table
  - serving_table
  - fallback_cause
  - guardrail_limit
  - acceptance_query
works_with:
  platforms:
    - fabric_lakehouse
    - fabric_warehouse
  tools:
    - dbt
qualifiers:
  - Vibedata reads a Fabric model's definition but not its query mode, refresh state or fallback evidence today.
  - Running queries against a deployed model as a reader needs a Fabric workspace Vibedata cannot reach.
  - Capacity and workspace settings belong to the platform owner; moving security needs its owner's approval.
  - Building the model belongs to fabric-direct-lake-semantic-model.
  - Not assessed on fabric_lakehouse or fabric_warehouse.
related:
  - fabric-direct-lake-semantic-model
  - audit-semantic-model-against-sql-and-warehouse
  - governed-metrics-in-semantic-model
evidence:
  features:
    - capturing-requirements
    - profiling-source-data
    - semantic-model
    - validating-semantic-model
    - verifying
  evals: []
---

## Prompt

Restore Direct Lake mode on <semantic_model> in <workspace>, which has fallen back to DirectQuery or failed to refresh. Inherit the Intent's repository, platform, Domain, gold tables and approved requirements, and resolve only the semantics they leave open. Find the cause for each table and query that is affected, such as a source that is a view, security defined at the SQL endpoint, a table past a capacity limit, a table that is not framed, or a refresh that fails, and ship the fix for each where it is safe and approved. Where a fix cannot safely ship here, escalate it with the evidence, the owner and what would change. Show the model's queries running in Direct Lake after the fix, returning values that match an independent check, and the baseline where the gold data they read is unchanged unless a difference is approved, and deliver a record with each cause, its fix or escalation, the evidence for each and what the evidence cannot prove. Changing capacity or workspace settings, and moving security, deploying or refreshing without approval, are outside this work.

## Verified by

- Each affected table or query has each of its causes named, backed by the platform's own evidence for it, such as the query mode it was served in, the failure message or the measured size against the limit; a cause that no evidence shows is listed as unconfirmed, never assumed.
- Before anything changes, a baseline records for each acceptance query the mode it ran in, its returned values or its failure, its timing and the gold data version it read, so that the fix is compared with what ran before and not with a recollection.
- Where deploying and refreshing the fixed model is approved, every acceptance query without an escalated cause, including one unaffected before, is shown running in Direct Lake on the deployed model; otherwise each is reported unproven and the model is not reported restored.
- Each query the platform serves in DirectQuery, or that fails, after the fix, including one that ran in Direct Lake before, is listed with its cause and owner; a query shown only to run faster is not shown to run in Direct Lake.
- Every acceptance query that ran after the fix matches, at the approved tolerance, a result computed independently from the gold data the model now frames, and its baseline values, if any, where that data is unchanged; any other difference, such as a trim, is listed with its approved reason.
- A fix that replaces a view with a physical table, reshapes a table to fit a limit or moves security out of the endpoint leaves the published gold tables, their consumers and the access each reader had unchanged except by approved differences, shown against a baseline.
- A security rule moved or rebuilt to keep Direct Lake gives each reader the same rows and columns as before, checked for a reader allowed and a reader denied, and any change in access is stated and approved before it ships.
- Where a fix needs a capacity, workspace or security change this work may not make, it is escalated with the evidence, the owner and the setting, and the model is reported as not restored for what depends on it.
- Where the model sets what happens when Direct Lake cannot serve a query, the setting matches the approved policy after the fix and is not loosened to make a query pass.
- A table that is framed but empty, stale or short of rows is reported with its counts and is not treated as restored; where refresh is approved it is shown to succeed and to frame the current gold data; otherwise it is reported unproven.
- A repeat run changes nothing further. Anything the evidence cannot prove, such as a query that only some readers run, is stated.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, gold tables and approved requirements, and resolve only the semantics they leave open. Confirm what is deployed and what the repository says should be. List the model's tables, their sources and the queries that matter, and take from the owner the queries that readers run. Capture a baseline of the mode, values or failure, timing and gold data version of each acceptance query before changing anything. For each affected table, collect the platform's evidence for why it was not served in Direct Lake, then classify it: the source is a view, security is defined at the endpoint, a table is past a capacity limit, a table is not framed, a refresh fails, or another cause the evidence names. Where the cause is in the gold layer or the model code in the repository, make the approved fix, such as a physical table in place of a view, a table reshaped or compacted to fit a limit, or security moved to where Direct Lake can serve it. Where an Ossie model governs the metrics, make the fix there and in the gold layer and regenerate the native model. Where the cause is a capacity or workspace setting or an unapproved security move, write the escalation with its evidence. Where deploying and refreshing is approved, run each acceptance query again on the deployed model, confirm the mode it was served in and compare its values with the baseline and with the independently computed expected result. State what could not be shown.

### Compose

- capturing-requirements
- profiling-source-data
- semantic-model
- validating-semantic-model
- verifying

### Ask first

- If unresolved, which model, workspace and tables are affected, which queries or reports readers run, and which Direct Lake source variant does the model use?
- If unresolved, may queries fall back to DirectQuery or must they fail, and is a fallback acceptable while a table is being fixed?
- If unresolved, may the published gold tables change to fit the model, may rows, columns or history be trimmed to fit a limit, or must fixes go into separate physical serving tables?
- If unresolved, who owns row-level and object-level security, may it move out of the SQL endpoint, and what must each reader still see?
- If unresolved, who owns the capacity and the workspace settings, and who applies a change to either?
- If unresolved, are deploying the fixed model and refreshing it in scope, who runs them, and when may they run?
- If unresolved, to what precision or tolerance must values match the baseline, which differences are accepted by design, and where may the captured baseline results live and for how long?

### Guardrails

- Do not name a cause the platform's own evidence does not show, and do not report a model as restored because a refresh succeeded or queries got faster.
- Do not loosen the approved fallback policy, or switch the model to fail or fall back, to make a query pass.
- Do not move, drop or loosen row-level or object-level security without approval, and do not widen any reader's access to keep Direct Lake.
- Do not change published gold tables or their consumers to fit the model unless approved; a serving table is a physical table that reconciles to its source.
- Do not change capacity or workspace settings, and do not deploy or refresh without approval; escalate with the evidence.
- Do not edit a deployed model by hand where an Ossie model governs it, because the next export overwrites the edit.
- Do not trim rows, columns or history to get under a limit unless approved, and say what the trim removes.
- Do not run a stand-in model or table in a workspace or schema that readers use.
- Do not claim the fix holds for queries or readers that were not run.
- Do not commit captured query results to the repository unless approved.

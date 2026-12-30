---
id: make-fabric-loads-visible-to-sql-and-bi
title: Make freshly loaded Fabric tables visible to SQL and Power BI after each run, and prove they match
trigger:
  - A Fabric pipeline run finishes green, but SQL queries on the Lakehouse or a Power BI report still show the old figures.
  - Reports are right some mornings and a load behind on others, and nobody can say when the new data becomes readable.
  - People wait, or refresh the SQL analytics endpoint or the model by hand, before they trust a finished load.
  - A model refresh step reports success as soon as the refresh is requested, whatever happens to it afterwards.
description: Add a last step to a Fabric pipeline that syncs the Lakehouse's SQL analytics endpoint for the tables a run wrote, refreshes the named Direct Lake models, compares approved proof tables in both with the Lakehouse, and names whatever is still behind under the approved retry and failure rules.
pitch: End each Fabric run with a step that brings SQL and Power BI up to date and proves both match the Lakehouse.
search_title: Verify Fabric loads in SQL and Power BI
search_description: Add a step after each Fabric load to refresh SQL and Power BI and check that both show the same data as the Fabric Lakehouse.
job_category: maintain
area: orchestration
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - fabric_data_pipeline
  - pipeline_activity
  - lakehouse_table
  - sql_analytics_endpoint
  - semantic_model
  - visibility_check
works_with:
  platforms:
    - fabric_lakehouse
qualifiers:
  - Needs a committed Fabric pipeline that already loads Lakehouse tables, and a Fabric workspace to test it in.
  - Needs a run identity that may sync the endpoint, refresh and query each named model, and see all rows in both.
  - Covers Direct Lake tables in a model; refreshing Import models or tables is outside this Recipe.
  - Covers Lakehouse tables; a Fabric Warehouse has no separate SQL analytics endpoint to sync.
  - Building the pipeline belongs to fabric-data-pipeline-as-code.
  - Building the model belongs to fabric-direct-lake-semantic-model.
  - A model that fell back to DirectQuery belongs to restore-direct-lake-after-directquery-fallback.
  - Complete outcome assessed on fabric_lakehouse.
related:
  - fabric-data-pipeline-as-code
  - fabric-direct-lake-semantic-model
  - restore-direct-lake-after-directquery-fallback
  - source-freshness-sla
evidence:
  features:
    - capturing-requirements
    - designing
    - planning
    - generating-orchestration
  evals: []
---

## Prompt

Add a last step to <pipeline_name> that makes the tables each run wrote readable in SQL and Power BI, and proves it. Inherit the Intent's repository, platform, Domain, pipeline and approved requirements, and resolve only the semantics they leave open. After the last activity that writes a table in scope, sync the Lakehouse's SQL analytics endpoint for the tables in scope and read the result for each one, refresh <direct_lake_models>, where named, and read each refresh's final result, then compare <proof_tables> in the Lakehouse, the endpoint and each model that reads them on row count and the approved totals. Where a table or model is still behind or unproven after the approved retries, end the run as the approved rule says and name it, leaving the loaded data as it is. In an approved Fabric test workspace, show which readers were behind before the step and that all match after it, what a failure reports, and that the step can run again on its own without loading again. State what the evidence cannot prove.

## Verified by

- The step starts only after every activity that writes a table in scope, and covers every table the run wrote or the approved named set; a table left out, or a table or model updated without being compared, is listed as such, and no other activity changes except as approved.
- Each table in scope shows its own endpoint sync result; a table that failed, is missing or got no result is named, and an accepted request is never counted as a synced table.
- Each named model's refresh is judged by its final result, down to the tables inside it; a refresh that was only accepted, or is still running at the approved time limit, is not counted as done.
- Where the step reports a match, each proof table gives the same row count and approved totals in the Lakehouse, the endpoint and each named model that reads it, at the approved precision, with all three read after the run's last write.
- A table that changes while it is compared is compared again or reported as not proven, never as matching or as behind.
- A reader left on old figures, on Fabric or in a simulated case labelled as one, is reported by table and place with the figures that differ, and the step does not report a match.
- The evidence states which readers were behind when the step started and which had caught up on their own, and credits the step only with a change shown to come from it.
- Where something is still behind, fails or stays unproven after the approved retries, the run ends, alerts and holds the next load only as approved, naming the table or model, the stage, the reason and any model left unrefreshed; the step changes no rows in the loaded tables.
- After the cause is fixed, the step runs on its own for the same run and passes, with no load repeated and every loaded table unchanged; a run whose data a later load has replaced is reported as such.
- With no model named, the approved rule applies and the run says no model was checked. After a failure, an empty load or a maintenance run the step runs or is skipped as approved; the handover says a skip can leave readers behind, and a passing step never turns a failed run into a success.
- A column a model uses that was removed, renamed or changed type, and a new column a model lacks, is named and handled as approved; the step never edits a model, and column changes the check cannot see are listed.
- Each time the step runs it leaves a record of the tables and models covered, the figures compared, the attempts and the result; everything not shown on Fabric, such as the identity a scheduled run uses, is stated.

## Agent guidance

### Instructions

Find every activity that writes a table, any sync or refresh already there, and where a run records what it wrote, so the step comes last and covers the right tables. Find which model reads which tables and columns, and whether it updates itself, because that can hide a step that does nothing. Show early that the run's identity can sync the endpoint and refresh and query a model from inside the pipeline. Sync before refreshing: a model that reads through the endpoint cannot load a table the endpoint does not know yet. Split the sync where the platform limits the tables in one request, and judge every request by the final result for each table. Read all three places fresh, compare amounts in an exact type, and find the precision the model keeps. On the test workspace, run a small load and read the endpoint and model from outside the step, before it starts and after it ends, without taking capacity from the pipeline; if your own session may not query the model, use a light notebook or ask someone who can. Make one table or model fail, fix it and run only the step again. Try the approved behaviour with no model named. Test offline the faults Fabric will not produce on request, and label them so. Confirm nothing else in the pipeline changed beyond what was approved. Document how to see what is behind and how to run the step again.

### Compose

- capturing-requirements
- designing
- planning
- generating-orchestration
- evaluating-orchestration
- running-orchestration-in-sandbox
- documenting-orchestration
- verifying
- shipping

### Ask first

- If unresolved, does the step cover every table a run writes or a named set, in which Lakehouses, and which tables and totals prove the match, at what precision?
- If unresolved, which Direct Lake models, in which workspaces, are refreshed, is a sync or refresh the pipeline already does kept or replaced, what does a run do while no model is named, and are the other models still refreshed when one table or model fails?
- If unresolved, how many times are a sync, a refresh and a comparison retried, how long may each take, and does something still behind, or a match that could not be proven, then fail the run, only warn, or hold the next load, and what releases a hold?
- If unresolved, does the step run when an earlier activity failed, when a load brought nothing new, or on a run that only does maintenance?
- If unresolved, what happens when a column a model uses is removed, renamed or changes type, who changes the model, and is a new column only reported?
- If unresolved, may the next load start while the step is comparing, and does the step wait, compare again or report the table as not proven?
- If unresolved, does each model keep its automatic update on in production, may it be turned off to test the step, and which identity runs the step on a schedule?
- If unresolved, which workspace, data and capacity may the test use, who is told when something is behind and how, and how long are the run records kept?

### Guardrails

- Do not report a load as visible because the pipeline is green, a request was accepted or enough time has passed.
- Do not credit the step with a reader that caught up on its own, or with a model's automatic update.
- Do not write to, reload or roll back a loaded table from this step.
- Do not edit a model, or change its fallback or automatic update setting, unless approved.
- Do not choose the scope, retry, failure, skip or no-model rule without approval; explain the alternatives if asked.
- Do not compare the endpoint and the model only with each other, since the Lakehouse table is the reference, or claim more than the compared counts and totals show, since a changed row can leave both the same.
- Do not round or widen the approved precision to make figures match; where a model keeps fewer decimals than the table, say so instead of calling it behind.
- Do not commit a workspace, endpoint or model id or a credential; bindings are supplied at deployment.
- Do not test in a workspace that readers use, or against a model they use.
- Do not present a fault tested only offline as shown on Fabric.

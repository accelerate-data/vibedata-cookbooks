---
id: attribute-spend-to-readers-and-cut-top
title: Attribute warehouse spend to the readers behind it and make the top one cheaper, or show why it stays as it is
trigger:
  - The warehouse bill grows with use, and nobody can say which dashboards, people, apps or agents are behind it.
  - Cost by model is known, but most of the bill comes from queries that read the data rather than build it.
  - One dashboard or app runs the same heavy query all day, and nobody has shown what a cheaper version would save.
description: Share a warehouse bill among the dashboards, people, apps and agents that query it, keep build, idle and unattributed cost beside them so that it adds up within the approved tolerance, then make the costliest reader cheaper with its results unchanged and compare the whole bill for the same work, or show why it stays as it is.
pitch: See which dashboards, people, apps and agents drive the warehouse bill, then make the costliest one cheaper with the same results, or see why it stays.
search_title: Attribute warehouse spend to readers and cut the top one
job_category: maintain
area: governance-cost
readiness: supported
surfaces:
  - intent
output: action
function:
  - it-finops
domain_objects:
  - warehouse_bill_interval
  - query_log_entry
  - warehouse_reader
  - cost_attribution
  - idle_cost
  - unattributed_cost
  - approved_baseline
  - runtime_measurement
works_with:
  platforms:
    - motherduck
    - fabric_lakehouse
    - fabric_warehouse
    - redshift
    - databricks
    - snowflake
  tools:
    - dbt
qualifiers:
  - Needs billed cost and query history the Intent can read; landing them is platform-billing-and-query-history-to-bronze.
  - Needs the picked reader's query text and someone who can switch that reader to the cheaper version.
  - Names a reader only as well as the log does; a wrong but valid user, application or tag is not detectable.
  - Splitting cost by model and job run belongs to cost-attribution-by-model-job.
  - Cutting what a model costs to build belongs to cut-compute-cost-of-costliest-models.
  - Changing how a table is stored to suit its queries belongs to change-table-layout-to-cut-scans.
  - Where compute is a fixed or reserved price, the bill may not fall; the gain is then freed capacity, not a billed saving.
  - Warehouse size, suspend settings, budgets and chargeback are separate outcomes.
  - Complete outcome assessed for snowflake only; the other listed platforms remain unassessed.
related:
  - platform-billing-and-query-history-to-bronze
  - cost-attribution-by-model-job
  - cut-compute-cost-of-costliest-models
  - change-table-layout-to-cut-scans
  - finops-cloud-allocation
evidence:
  features:
    - capturing-requirements
    - designing
    - generating-dbt-model
    - verifying
  evals: []
---

## Prompt

From <billing_source> and <query_history_source>, share the cost of <warehouse_scope> over <window> among the dashboards, people, apps and agents that queried it, under the approved rule for what names a reader. Keep the cost of the team's own builds, idle time and work nobody can be named for visible beside the readers, so that together they add up to the bill within the approved tolerance, and report closure as failed where they do not. Show cost by person only if it is approved, and only to the approved audience. Rank the readers, pick the costliest under the approved rule, and either make it cheaper in an approved way, with the results it returns unchanged under the approved comparison, or leave it unchanged with the reason. Where it is changed and both versions have run, compare the whole bill for the same work before and after, counting every table the change adds and showing any cost that moved to other readers. Stop at a pull request that says what the reader's owner has to change, or at the report where nothing changes, and state any saving not yet seen in the bill as unproven.

## Verified by

- For each billed period, reader, build, idle and unattributed cost, with separately billed charges shown as approved, add up to the approved bill figure within the approved tolerance; a larger gap stays visible with its amount, and closure is reported failed or the run fails, as approved.
- Summed query cost agrees with the platform's own figure for query cost, where it gives one, within the approved tolerance. Idle found by subtraction is labelled as a remainder, one below zero by more than that tolerance fails the check, and it is not offered as proof that the split is right.
- Every query in scope has a cost or is listed as having none. A period whose costs are not yet published is reported as not settled; zero query cost while queries ran is not agreement until the source shows costs are published.
- Each query's cost is counted once, under one reader, the builds or unattributed with a reason. A statement run inside another, and a query that spans billed periods, follow the approved rules, and a cost with no matching query stays in the total.
- Work with no reader the approved rule can name is unattributed with its reason. Build work is never in a reader's cost, and any approved share of idle or unattributed cost is a separate labelled share.
- Cost by person, user names and query text appear only where approved and to the approved audience; otherwise people appear only in the approved grouping, never below its approved smallest size, and no published output holds the split.
- Each reader's cost, runs and cost per run equal values derived independently from the sources and the approved rules, and the pick follows the approved rule with the readers not picked listed by rank.
- The picked reader is changed in an approved way, with what made it expensive and why the change reads or computes less, or is left unchanged with its reason and figures.
- Each changed query of the reader returns its original results, bar approved differences, at the approved precision on the same data, for each approved filter value and viewer role, and again after the data changes and any approved refresh has run; how far it can lag is stated.
- Where both sides have run, before and after cover the same runs, input data, cache setting, compute size, suspend setting and other readers, or each difference is named and handled as approved. No total saving is claimed while a named difference, such as unequal runs, could still explain it.
- Where both sides have run, the result leads with the change in the whole bill for that work, including building anything added and its approved refreshes, then shows the picked reader, the other readers and idle; cost that only moved is not a saving. Otherwise no saving is claimed as shown.
- Each saving says whether it was billed, measured in a test, projected, or only capacity freed under a fixed price, and is judged by the approved bar; a miss is reported with its approved disposition. A saving in live use is unproven until the reader has switched and its costs have landed.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, sources and every decision its approved requirements already record. Profile the sources before proposing rules: billing period and unit, how late query costs are published, which queries get no cost of their own, which field names a user, application or tag and how often it is blank, and how a procedure and the statements inside it are logged. Check that the platform reports cost per query for this kind of warehouse; if it does not, propose a sharing basis and label it. Add up the bill per period before joining it to queries. Fix the expected split independently before publishing it, with cases for a cost with no query, a query with no cost, a parent outside the window, an unknown tag and a period with several bill rows. For the pick, read its query and find what it spends work on before choosing a change, and confirm from what was actually scanned that the new version does less. Where a total such as a distinct count cannot be added up from finer rows, keep the grain the reader shows. Compare results both ways between the original query and the new one, and as each approved viewer role. Run or select the same work before and after, wait until costs are settled, then compare the whole bill first, because a shared warehouse charges its running time to whoever is still on it. Report what the sources cannot prove.

### Compose

- capturing-requirements
- profiling-source-data
- designing
- generating-dbt-model
- verifying
- shipping

### Ask first

- If unresolved, which warehouses, window, time zone and bill figure the split must add up to, in which unit or currency, how separately billed charges are shown, the tolerances, when a period counts as settled, and whether a larger gap fails the run or is published as failed.
- If unresolved, what counts as one reader when user, application and tag disagree, which identities are people, services or the team's own builds, how a statement inside a procedure and a query that spans billed periods are assigned, and what counts as one run.
- If unresolved, whether cost by person is shown, to whom, in what grouping, how small a group may be and what happens to a smaller one, and who may see user names and query text.
- If unresolved, whether idle and unattributed cost stay as their own lines or are also shown as a labelled share, and the sharing basis where the platform gives no cost per query.
- If unresolved, how the costliest reader is picked, which readers cannot be picked (such as a person whose cost may not be shown), and whether the next one is taken when the first cannot safely be made cheaper.
- If unresolved, which changes are allowed (which of the reader's queries, an added table), who owns anything added and how often it is refreshed, how far the reader may lag behind the data, and who switches the reader.
- If unresolved, what the same results means: columns, types, rows, order, precision, the filter values and viewer roles compared, and any accepted difference other than correcting a wrong number.
- If unresolved, how before and after are compared (a staged run of the same work, or live use once switched), its runs, conditions and cost limit, how unequal live runs are adjusted, the saving that counts, what happens to a miss, and where copied history, data and results may live and for how long.

### Guardrails

- Do not spread idle or unattributed cost over readers without approval and a label, and never plug a gap to reach the bill.
- Do not charge a procedure's whole running time on top of the statements inside it.
- Do not publish cost by person, user names or query text, in a pull request included, before they are approved, or commit copied history, data or results to the repository unless approved.
- Do not let an added table or a rewritten query show anyone rows or columns that the original query's access rules hide from them.
- Do not report the picked reader's own drop as the saving; on a shared warehouse part of it can move to other readers.
- Do not make a reader look cheaper by running it less often, using cached results, serving older data than approved or leaving out what an added table costs.
- Do not correct a wrong number in the reader's results as part of this change; report it as separate work.
- Do not switch a live reader, schedule a refresh, or add a role or grant without its owner's approval.
- Do not present staged or sample readers as real business use.

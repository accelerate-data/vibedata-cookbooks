---
id: change-table-layout-to-cut-scans
title: Change how a table is stored so its named queries scan less, results unchanged, or show that no layout earns it
trigger:
  - The queries people run most against a table read nearly all of it to return a small part.
  - A large table was never given a sort order, clustering or partitioning, or has one that no longer matches how it is queried.
  - Someone proposes a cluster key, sort key or partition, and nobody has shown which queries gain and which lose.
description: From the queries that matter on one table, show how much each reads today, compare candidate layouts on the same data, apply in the repository the one that earns the change under the approved rules, and show scanned data and query time before and after for every named query, with results unchanged, or leave the table as it is and say why.
pitch: Store a table to match how it is queried, and show what every named query scans and takes before and after, with the same results.
search_title: Reduce query scans by changing the table layout
job_category: maintain
area: transformation
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - dbt_model
  - query_pattern
  - table_layout
  - runtime_measurement
  - approved_baseline
  - consumer_contract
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
  - Needs the queries that matter, named by the team or read from a query log, with real filter values.
  - Needs a per-query scan figure the platform reports, such as bytes, rows or blocks; without it the scan cut is unproven.
  - Stops at a pull request or a report; rewriting rows already in production stays with the owner after the merge.
  - Changes how one table is stored, not what it holds and not the queries that read it.
  - A model that slowed without matching input growth belongs to fix-runtime-growth-against-baseline.
  - Cutting what a model costs to build is a separate outcome; build cost here is only kept within its limit.
  - Compacting files or expiring old versions under a layout that stays the same is a separate outcome.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - fix-runtime-growth-against-baseline
  - dbt-refactor-output-identical
  - prove-dbt-change-safe
  - cost-attribution-by-model-job
evidence:
  features:
    - capturing-requirements
    - generating-dbt-model
    - running-dbt-in-sandbox
    - verifying
    - shipping
  evals: []
---

## Prompt

Check whether the queries that matter on <table_name>, given in <query_list_or_log>, read much more of it than their filters, joins and totals need, and if they do, change how the table is stored so they scan less under the approved rules. Show what each named query reads today beside what it needs, compare candidate layouts on the same data, including what each query would lose, and pick by the approved rule. Apply the chosen layout in the repository so it reaches the rows the approved scope names, whether already stored, newly loaded or restated, and say which rows it does not reach. Show scanned data and query time before and after for every named query, right after the change and again after the approved routine loads, with the added cost of loading and upkeep. Keep the table's rows, values, columns and types, and every named query's results, unchanged under the approved comparison. If no layout earns the change under the approved rules, leave the table as it is and report the figures. Stop at a pull request or the report, with the steps the owner still has to run.

## Verified by

- Each named query shows what it reads today beside the rows and columns its filters, joins and totals need, and is called over-reading or not by the approved rule or, with none set, by the owner; if none over-reads, the table is left unchanged, the outcome says so and no layout is compared.
- Where a query over-reads, candidate layouts and the current one are compared on the same rows and queries; the choice follows the approved rule, each rejected layout is listed with what every named query would gain or lose, and if none earns the change the table is left unchanged with those figures.
- Where a layout is applied, every named query shows scanned data and query time before and after, measured alike on the same rows, engine and cache state with the approved filter values, runs and statistic, beside the spread seen when the unchanged table is measured twice.
- Each scan figure says what it counts, such as bytes, rows or blocks; where two measures disagree both are shown, and a missing figure, or a zero that metadata or cache does not explain, is unproven, not a saving.
- Where a layout is applied, each named query meets the approved scan and time limits at the points and on the rows approved for judging them, or is listed as a miss with figures and approved disposition; filter values that read more are treated as approved, and no gain hides another query's loss.
- Where a layout is applied, each named query returns the same results under both layouts at the approved precision, and the table's rows, values, columns, types, constraints, permissions and any change history the owner asked to keep match those before the change under the approved comparison.
- The outcome says which rows the applied layout reaches: those already stored, newly loaded and restated; rows it does not reach are named, with what queries on them read.
- With the layout applied, the named queries and the newest data are measured again after the approved routine loads and reruns of older data, and judged by the limits approved for that point; gain that wears off is shown, beside the approved upkeep and what that upkeep changes.
- For an applied layout, load, rerun and upkeep time and stored size before and after are shown and judged by any approved limits; any charge for layout upkeep the platform runs itself is named, or stated as unproven.
- A rewrite of stored rows leaves rows and values unchanged under the approved comparison; a step the change supplies is shown to do so if it fails or stops, with the layout it leaves; for a step the platform runs, that is unproven unless observed; concurrent loads or reads are handled as approved.
- Every other reader the project or its records show is listed with its measured speed and results, judged by any approved limit, or marked unverified; one relying on stored row order, a tool that can no longer read it and whether the layout can be undone are named; no other model or query is edited.
- Figures taken outside production are labelled with where they ran and on what data volume; the production gain stays unproven until the owner's remaining steps have run and the named queries are measured there.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and approved requirements. Start from the queries, not from a layout: measure what each reads today against what it needs before proposing a change, because the premise may be wrong. Read how the platform skips data and how the table is loaded, since a layout set in the model may reach only new rows and a full rebuild may restate history. Compare several candidates that serve the most important queries first, with the current layout, and measure every named query on each, expected losers too. Use several filter values per query, repeat the runs, and measure the unchanged table twice to learn the noise before trusting a small difference. Bring the owner the measured trade-offs before the limits or choice are fixed. Build the choice in the Intent's working target, never production, through the project's own load path, then run routine loads and an approved rerun and measure again, the newest data included. Where the change supplies its own rewrite step, make it fail and change one value on purpose, confirm which table each trial ran against, and show rows and values unchanged after it. Compare rows and results with a copy of the table from before the change. Take the other readers from the project's lineage, and look for one that relies on stored row order, such as a limit with no sort. Write down what the owner must run after the merge, when it is safe, and what undoes the gain, then stop at the pull request or the report.

### Compose

- capturing-requirements
- generating-dbt-model
- running-dbt-in-sandbox
- verifying
- shipping

### Ask first

- If unresolved, which queries matter, whether named or taken from a query log over which period, their order of importance, the filter values to test, and how much more than its filters, joins and totals need counts as over-reading, or whether the owner decides on the figures.
- If unresolved, which changes are allowed, such as row order, clustering, partitioning, sort or distribution keys or an index; may one be hard to undo or limit which tools read the table; may the model's load change; and how is a winner chosen when layouts favour different queries?
- If unresolved, how scan and time are measured: which scan figure governs, elapsed or engine time, data volume and compute size, cache state, runs and statistic, and whether a limit is judged on a query's average or on every single filter value.
- If unresolved, the scan cut that earns the change and any query time that must go with it, how much a named query or another known reader may get worse, how small a rise counts as none, and whether a miss is accepted, reverted or stops the change.
- If unresolved, what counts as the same result: precision of sums, row order, columns such as load stamps, constraints and permissions, and whether the whole table or an approved slice is compared.
- If unresolved, are rows already stored rewritten or only new ones laid out; by which step; which owner runs it in production and when; may loads or reads run meanwhile; may a full rebuild be used where it gives the same rows, and what change history or time travel must survive it?
- If unresolved, when and on which rows the limits are judged (right after the change, once the platform has reorganised, after which routine loads and reruns), what upkeep follows (none, on request, scheduled, platform-run), who owns it, any limits on load, rerun and upkeep time, size and charges.
- If unresolved, where copies of the table and rows added for testing may live and for how long, and whether query text, filter values or record values may appear in the pull request.

### Guardrails

- Do not change what the table holds beyond the approved comparison: no dropped, added, rounded or altered value, and no rebuild that restates history, even to apply the layout.
- Do not report only the queries that gained; every named query and every miss stays in the figures.
- Do not call a difference within the measured noise a gain, or present a scan estimate as a measured scan.
- Do not make a query scan less by rewriting it, narrowing its filter or reading a different table.
- Do not run a rewrite or upkeep against production; name the steps and leave them to the owner, and put an upkeep schedule in the pull request only where approved.
- Do not claim the gain for rows the layout does not reach, or as lasting before it is measured after routine loads.
- Do not commit copies of the table, added test rows or record values unless approved, and do not keep them past the approved time.

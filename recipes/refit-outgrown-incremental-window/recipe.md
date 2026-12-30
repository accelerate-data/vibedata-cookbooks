---
id: refit-outgrown-incremental-window
title: Re-fit an incremental model's outgrown load window and name the late data it no longer reaches
trigger:
  - An incremental model is correct, but each normal run re-reads far more history than it writes, and the gap has grown with the data.
  - A lookback, scan window or merge was sized at launch to catch late records, and now costs more each run than those records justify.
  - A wide load window needs narrowing, and nobody can say how late records really arrive or what a narrower window would miss.
description: Re-fit an incremental model's window or strategy from measured lateness and an approved bound so a normal run reads less, show what a normal run reads and writes before and after on the same data, name each late record or change, or the row holding it, that the load no longer reaches, and prove the table matches a full rebuild once those are counted, reporting any gap the old loading already had.
pitch: Re-fit an incremental model whose window has outgrown its data, show what a normal run reads before and after, and name the late data it now misses.
search_title: Re-fit an incremental model's outgrown load window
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
  - incremental_strategy
  - late_arrival
  - consumer_contract
  - restatement_window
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
  - Lateness is measured only where the source records when each record arrived; otherwise the bound is unverified.
  - Converting a full-refresh model to incremental belongs to the dbt-full-refresh-to-incremental Recipe.
  - Restating a date range after a logic change belongs to the bounded-partition-backfill Recipe.
  - Downstream incremental models may miss a restated or late row; they are listed, and fixing them is separate work.
  - A filter or prune lost in a change is fix-runtime-growth-against-baseline; this re-fits a window that works as designed.
  - Ranking models by cost to choose which to change belongs to cut-compute-cost-of-costliest-models.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - dbt-full-refresh-to-incremental
  - bounded-partition-backfill
  - incremental-dbt-model-with-contract
  - dbt-refactor-output-identical
evidence:
  features:
    - diagnosing
    - generating-dbt-model
    - dbt-unit-testing
    - generating-orchestration
    - running-dbt-in-sandbox
    - verifying
  evals: []
---

## Prompt

Re-fit how <target_model> loads incrementally so that a normal run reads much less, because each run now re-reads far more than it writes, while <consumers> keep the table they read under the approved contract. Measure how late records arrive and what a normal run reads and writes, then choose a re-fit the evidence and the approved requirements support, such as a narrower window set by an approved lateness bound, an arrival or change marker, partition pruning, microbatches or a different merge. Late records and source changes that the re-fitted load no longer reaches are found and named, or the published rows holding them are, and handled as approved, never dropped silently. Deliver the re-fitted model, what a normal run reads and writes in the approved measure before and after on the same data, and evidence that the new loading gives the old loading's table apart from the listed records and any old gap it closes, and equals a full rebuild once the listed records are counted as approved, with any gap the old loading already had reported. A defect found along the way is reported as separate work.

## Verified by

- A normal run's reads and writes on the same data, in the approved measure, are recorded before and after with how they were counted, a filter count only where the plan shows it bounds the scan; with the check and any catch-up it costs less, or ships only as approved with the shortfall shown.
- The re-fitted load states what it relies on and what anchors its window, such as an approved lateness bound or a reliable arrival or change marker, which records it would miss if that does not hold, and that a missing, invalid or future event time cannot move it.
- How late records arrive is shown from the source's own arrival evidence, over event days old enough for each candidate bound to be seen, with the share each reaches and arrivals not yet seen stated; with no such evidence the bound rests on the user's word and what the re-fit misses is unproven.
- Replayed over the same runs and starting table, each seeing only what had arrived by then, the new loading's completed runs publish the old loading's rows at the approved precision, except rows holding late records or changes they no longer reach as approved, or where only they match a full rebuild.
- Each late record or change no longer reached stays listed until counted, or where the approved disposition fails the check or run, the failure names it: the record or change where the data and the approved detail allow, otherwise its published row; the list names only what the load does not reach.
- Once the listed records are counted as the approved disposition says, the table equals a full rebuild at the approved precision; any row where the old loading already differed from a full rebuild is shown and reported as a pre-existing gap, closed by the re-fit or still open.
- A full rebuild still runs and gives that table, bar any earlier gap reported as still open, and a rerun with nothing new changes no published row at the approved precision.
- A restatement of an approved range re-derives exactly that range and nothing outside it; an incomplete, reversed or otherwise invalid range is refused, never run as a normal load or as a no-op reported as success.
- Every column a consumer reads keeps its approved contract, grain and key; a record with no usable event time that the old loading publishes stays published, and any other stays out of the table and is counted with its reason or flagged in a separate list, as approved.
- The check for what the re-fitted load no longer reaches runs at the approved cadence over the approved reach, at least the old load's own plus the time between checks, declared where the pipeline's runs are defined, or a cutover requirement if nothing runs it; anything older is stated as unchecked.
- Defects found, downstream incremental models that would miss a restated row, and output changes requested during the re-fit are reported as follow-up work and not applied, and anything the comparison cannot prove is stated.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. Read the target model, its incremental strategy and window, why the window was set, and every consumer with the columns it reads. Learn from the source how records arrive: whether a landed time, batch id or arrival log shows when each record arrived, how late records come, and whether corrections or deletes also reach history the window covers. Measure what a normal run reads and writes, check in the plan whether each candidate bound or strategy narrows the scan, and show the user the measured lateness beside each one's cost before anything changes. Re-fit the load as approved, keep a bounded restatement path for records past its reach, and build the check that finds and lists them. Replay the same runs from the same starting table under the old and the new loading, compare the two tables, then count the listed records as approved and compare again with a full rebuild, reporting where the old loading already differed from one. Where the platform does not reproduce floating-point sums bit for bit, show that with two full rebuilds of the unchanged code and compare measures at the approved precision. If corrections or deletes must keep being absorbed and the source carries no reliable change marker, keep the load's reach, or report that no safe narrower one exists by the normal run alone. Report follow-up work and anything left unproven.

### Compose

- profiling-source-data
- diagnosing
- generating-dbt-model
- dbt-unit-testing
- generating-orchestration
- running-dbt-in-sandbox
- verifying

### Ask first

- If unresolved, which model is re-fitted, which columns its consumers read, and must they match exactly or within an approved precision?
- If unresolved, how is a normal run's cost compared, as rows read and written, bytes or partitions scanned, or run time, over which data and runs, and may a re-fit that does not cost less still ship?
- If unresolved, how late may a record arrive, measured from which event time to which arrival time and in which time zone, and still be counted by the normal run, and may the load rely on an arrival or change marker the source carries in production?
- If unresolved, what happens to a record that arrives later than that: counted at once by a separate catch-up, listed and left until a restatement counts it, or the run fails; how often is it checked for, and how far back, at least the old load's own reach plus the time between checks?
- If unresolved, besides late arrivals, which source changes did the old window absorb, such as corrected, deleted or re-delivered records, and must the re-fitted load still absorb them?
- If unresolved, how are records with a missing, invalid or future event time, which no window can place and the old loading does not publish, treated: left out and counted with their reason, or flagged in a separate list?
- If unresolved, is any other change to schedules or to what consumers read actually wanted? If so, it belongs in a separate change.
- If unresolved, where may the starting table, replay copies and comparison snapshots be kept, and for how long; where is the list of late records kept until each is counted, and may it name the record itself or only its published row?

### Guardrails

- Do not choose the lateness bound, the disposition of later records or the check's cadence yourself; show the measured lateness and the cost of each option, and wait for approval.
- Do not let a record or change the old loading counted vanish under the re-fitted one: it is listed, or named by the approved failure, until it is counted as the approved disposition says.
- Do not drive the load from an arrival or change marker that only a test harness, replay or fixture carries, or that the source does not reliably fill in production.
- Do not change the grain, key, columns or meaning of what consumers read beyond the approved disposition of later records, and do not extend the re-fit to other models.
- Do not claim bit-for-bit equality the platform cannot reproduce, and do not report a wall-clock difference dominated by start-up time as the saving.
- Do not commit copies of source or published data to the repository unless approved.

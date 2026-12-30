---
id: recover-failed-incremental-batches
title: Recover the batches a failed incremental run left missing, partly written or doubled, with proof each holds records once
trigger:
  - An incremental or microbatch dbt run failed part-way, leaving some batches written, one partly written and the rest missing.
  - Reports show a missing or short day after a catch-up or backfill run that failed part-way, although every run since has been green.
  - A failed incremental run was retried, and nobody can show each period now holds every record once, none skipped and none doubled.
description: Find every batch a failed incremental or microbatch run left missing, partly written or doubled, judged from the relations against the source, not the run's status; prove off production that rerunning those batches, any batch an approved rule adds and, as approved, what is built on them leaves each holding its records once and other batches as they were; hand a person the recovery step.
pitch: Find the batches a failed incremental run left short, rerun them without a full refresh, and prove each holds its records once.
search_title: Recover missing or partial incremental batches
job_category: fix
area: transformation
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - dbt_model
  - incremental_model
  - incremental_batch
  - failed_run
  - reconciliation_report
  - pull_request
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
  - Needs the incremental relations the failed run wrote, their sources and a non-production target; its run records help.
  - Where the non-production target starts empty, the failed state is copied there as approved or replayed.
  - Changes in the source since the failed run are shown only where it records them; otherwise they are reported unproven.
  - Needs the failure's cause fixed or shown transient; finding or fixing it belongs to fix-failed-dbt-run.
  - Stops at a pull request with a recovery step a person runs; production is not rerun.
  - Restating a range after a business rule changed belongs to bounded-partition-backfill.
  - Covers dbt incremental and microbatch models; a gap in a dlt or file-drop load that lands source data is out.
  - A short or missing period with no failed run belongs to fix-volume-anomaly-after-successful-load.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - fix-failed-dbt-run
  - bounded-partition-backfill
  - dbt-full-refresh-to-incremental
  - incremental-dbt-model-with-contract
  - fix-volume-anomaly-after-successful-load
evidence:
  features:
    - diagnosing
    - running-dbt-in-sandbox
    - verifying
    - shipping
  evals: []
---

## Prompt

Recover the batches the failed run <failed_run> of <incremental_models> left missing, partly written or doubled, starting from <failure_evidence>, once its cause is fixed or shown transient. Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. Class every batch in <batch_range>, per relation, by comparing the relations with their source, not by the run's status, and say whether a normal load would refill each. In an approved non-production run that starts from the failed state, rerun the affected batches and any batch an approved rule adds, then, as approved, what is built on them by lineage, without fully refreshing an incremental relation. Prove each recovered batch holds each record the approved placement puts in it once, bar approved source repeats, other batches are unchanged except as approved, rebuilt downstream results match the recovered detail, a second recovery changes nothing beyond the approved reproducibility and the next normal load resumes with no gap or duplicate. Open a pull request with the evidence and the exact recovery step for a person to run; do not rerun or change production.

## Verified by

- Every batch in the approved range is classed per relation as complete, missing, partly written (records or newer versions absent), doubled, or both, from its keys, counts and, where comparable, values against the source, not the run's status; one the evidence cannot class is unknown.
- Each affected batch is named with its relation and evidence, and the outcome states whether a normal load would refill it, as one behind the load's saved position, watermark and any lookback would not, and what the failed run left in it where the evidence shows it.
- The proof starts from the failed state, reproduced off production from an approved copy or replay; where that state cannot be reproduced, the recovery is reported unproven, never proven on a fresh build.
- No incremental relation is fully refreshed; only the affected batches, any batch an approved rule adds (an overlap, a wider partition, an unclassed batch or one built from a failed one), named, and relations built on them by lineage are rerun; every other batch keeps its records and values.
- In the approved non-production run, each recovered or rerun batch holds each record the approved placement puts in it once on the approved key, edges included, its keys, counts and values equal to those derived apart from the recovery from the approved source state, keep, delete and repeat rules.
- A partly written batch ends complete under the approved source and deletion rules whatever part the failed run wrote, none doubled and none missing bar records named under those rules, and the relations one batch writes agree on it afterwards.
- Records changed, arriving late or deleted in the source since the failed run follow the approved rule and are shown or counted with their batch as approved, or reported unproven where the source cannot show them; records it no longer serves are named, kept or removed as approved, never invented.
- Each relation built on the batches matches values derived from the recovered detail, not counts alone, at the approved reproducibility, other periods moving only by its effect, as in a running total, or is named stale and handed over as approved; history of the short state follows the approved rule.
- Running the recovery again over an unchanged source changes nothing beyond the approved reproducibility, and a recovery that fails part-way ends failed, naming the batch and relation it stopped at, never reported complete.
- Whichever order the recovery and regular loads run in, as the step allows, a normal load adds only what its own rule selects, with no gap or duplicate at the recovered edges, and no recovered record replaces a version already loaded that the approved field orders as newer.
- Records the approved placement puts in no batch, or outside the approved range, are shown or counted with their reason as approved, and none joins a batch unless an approved rule places it there.
- The pull request states the cause the recovery relies on being fixed or transient, each affected batch with its evidence, the exact recovery step with its bounds, its order against the regular schedule and any approved rollback, the checks to run before and after it and what remains unproven.

## Agent guidance

### Instructions

Start from the user's failure evidence and the run records, then read the relations themselves: compare each batch, per relation, with keys, counts and values derived from the source, because a batch the run reported successful can be short, one it reported failed can be complete, and relations one batch writes can disagree. Read how each model chooses what to load next, such as a watermark, a saved position or batch bookkeeping, to show whether a normal load would refill a gap. Reproduce the failed state off production from an approved copy or replay before rerunning anything, or report the recovery unproven. Rerun the affected batches and any batch an approved rule adds with a method the model and the platform support, such as the model's own retry of failed batches, a run bounded to those batches or a replacement of each batch on its key, rerunning together the relations one batch writes, then rebuild what is built on them by lineage as approved. Compare each recovered batch with keys, counts and values derived from the source, every other batch with its state before the recovery, and downstream results with values derived from the recovered detail; show each check can fail, such as on a doubled batch. Rerun the recovery to show it changes nothing beyond the approved reproducibility, run a normal load after it and, where the schedule allows, one before it, and open the pull request with the recovery step, its exact bounds and the checks to run before and after it.

### Compose

- diagnosing
- generating-dbt-model
- running-dbt-in-sandbox
- verifying
- shipping

### Ask first

- If not given, which run, relations and range of batches are in scope, and which run records, such as logs or batch results, help locate the affected batches? Is a batch the comparison with the source cannot class rerun or reported only?
- Which field and time zone place a record in a batch, are both edges inclusive, are records with no placement value, or outside the range, reported apart or counted with their reason, and may an approved rule place them in a batch?
- Which key makes a record a duplicate, such as the model's unique key or the whole row; may the source legitimately repeat a record; and is a partly written batch replaced whole, merged on that key, or completed with its missing records only?
- Does the recovery read the source as it is now, or as the failed run would have read it; how are records changed, arrived late or deleted since the failure shown; which field orders a record's versions; and are records the source no longer serves, such as after retention, kept or removed?
- May the recovery rerun batches that succeeded, such as an overlapping lookback, a partition wider than the batch, or a batch built from a failed one, such as a running total?
- Which relations built on the affected batches are rebuilt off production and which are named stale and handed over; what reproducibility applies, exact or a stated precision; and does a snapshot or other history that recorded the short state keep that version, named, or get corrected?
- Where off production may the recovery be proved, may it copy production's relations or state there, and for how long; and may record values appear in the pull request or a fixture?
- Which recovery step does the pull request hand a person, such as the run's own retry of failed batches, a bounded rerun or the catch-up job over those batches; when does it run against the regular schedule; and with what rollback, if any?

### Guardrails

- Do not fully refresh an incremental relation as the recovery; relations that always rebuild in full rebuild as they normally do, and do not rerun a batch that succeeded unless the approved rule covers it.
- Do not take a run's status as a batch's state; class each batch from the relations against the source.
- Do not rerun a partly written batch in a way that keeps what the failed run wrote and adds it again, and remove a record only where the approved key shows it doubled or an approved deletion rule removes it, showing or counting each as approved.
- Do not leave the relations one batch writes disagreeing, or report a batch recovered while a relation built on it still publishes it short, unless that relation is named stale and handed over as approved.
- Do not absorb source changes since the failure silently, invent records the source no longer serves, or fill a batch with zeros or another batch's records.
- Do not change a model's logic or its normal load rule to force a refill; adding a way to rerun chosen batches that leaves normal loads unchanged is allowed; a code cause belongs to fix-failed-dbt-run and a rule change to bounded-partition-backfill.
- Do not claim a batch complete from row counts alone, or from keys alone where its values can be compared, or from a fresh build that never held the failed state.
- Do not copy production records into the repository, a fixture or the pull request unless approved, and keep any approved copy off production to its approved place and duration.
- Do not rerun, backfill or change production, or run the recovery against it, and do not claim the next scheduled run passes; the pull request and the recovery step for a person are the stop-line.

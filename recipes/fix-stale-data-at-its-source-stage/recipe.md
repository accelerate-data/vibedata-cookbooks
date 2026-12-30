---
id: fix-stale-data-at-its-source-stage
title: Find the stage where stale data starts, fix what the repository owns, prove it current, or escalate with evidence
trigger:
  - A report or table shows old figures and nobody can say whether the source sent late, a load or build did not pick the data up, or a schedule did not fire.
  - Several columns of one report stop on different days while every recorded run is green.
  - A person must tell a data provider or owner what is late, since when and against what limit, with evidence.
description: Find, for each stale relation a consumer reads, each stage where its data stops being current (source, load, transform selection or schedule) with evidence at each boundary, fix what the repository owns in an approved non-production run, show each relation current or still stale with the reason, and escalate the rest.
pitch: Find each stage where stale data starts, fix what the repository owns, show what is then current and hand the rest to its owner with evidence.
search_title: Trace stale data to the first affected pipeline stage
job_category: fix
area: orchestration
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - stale_relation
  - root_cause
  - scheduled_job
  - source_freshness_sla
  - fix_pull_request
  - escalation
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
    - dlt
    - dbt
qualifiers:
  - Needs the stale relations, their loads, builds and schedule definitions as committed code, and a non-production target.
  - Needs run records, load times or a landing log; a stage they cannot show is inconclusive, or inferred where approved.
  - Stops at a fix pull request, a person-run production recovery as approved, and escalations; production is never rerun.
  - A failed dbt run belongs to fix-failed-dbt-run; a source structure change to fix-dlt-load-after-source-change.
  - Limits and gating on upstream readiness belong to source-freshness-sla and readiness-gated-orchestration.
  - Rebuilding what the fixed stage missed is here; restating published history beyond it is bounded-partition-backfill.
  - A moved count or total after green loads belongs to fix-volume-anomaly-after-successful-load.
  - Changes a schedule only as committed code; deploying it or running a scheduler is outside this Recipe.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - source-freshness-sla
  - fix-failed-dbt-run
  - fix-dlt-load-after-source-change
  - fix-volume-anomaly-after-successful-load
  - bounded-partition-backfill
  - readiness-gated-orchestration
  - motherduck-flight-scheduling
  - cross-platform-scheduled-job
evidence:
  features:
    - diagnosing
    - generating-dlt-pipeline
    - verifying
    - shipping
  evals: []
---

## Prompt

Find why <stale_relations> are not current, starting from <staleness_evidence> and <run_records> where kept. Judge each as of the approved instant against its approved limit and measure, then trace it back through <load_names>, <build_selection>, <schedule_definition> and <source_name> through every stage on each input path, judging each against its own input and approved lag, and name each stage that lags, in stage order, or report that no stage is at fault, with the evidence at each boundary: last delivery, last landed data, last run, last build. Fix, as approved, each cause the repository owns, such as a schedule or trigger definition, a selection that leaves a model out or a load position held past valid data. Recover in an approved non-production run what each missed within scope without losing or duplicating any, and show each relation current, or still stale with the reason. Hand over production recovery as approved, escalate each cause outside the repository, such as a provider that stopped delivering, with the evidence, and report a stage the records cannot show as inconclusive. Open a pull request where approved. Do not land the fix, rerun or reschedule production.

## Verified by

- Each stale relation is judged at the approved grain, as of the approved instant and time zone, against its approved limit and measure; one with no approved limit is reported as having none; a column, partition or entity below that grain that stopped is reported as not judged.
- Each stage on a stale relation's input paths is judged against its own input and approved lag, with evidence at each boundary; each stage lagging beyond that is named, none is blamed for staleness it inherits, and one stale only for a limit tighter than its cadence has no stage at fault.
- A feed idle by its approved cadence or calendar is not reported as stopped; a stage the records cannot place is inconclusive, or labelled inferred from table timestamps where approved; no run is asserted missing, and no record absent, from absence alone.
- Each cause is classed as the repository's to fix or outside it as approved, a stage beyond source, load, transform and schedule, such as a consumer extract, being named as such; a failed dbt run or structure change is handed to its owning Recipe with the evidence.
- Off production, a relation with all causes fixed is current at the approved instant, stated; one kept past its limit by an open cause, a held or unrecovered record or a limit tighter than its cadence is reported stale, its recovered paths current; rows equal values derived apart from the fixed code.
- Each record a stage missed within the approved scope ends landed once on the approved record key and update and delete rule, held as approved or shown unrecoverable with its reason, such as expired retention; none is lost or duplicated, and the rest are counted with reason or unproven.
- A record that holds a load past valid data, such as a timestamp far ahead of its own period, follows the approved disposition and stays visible with its reason; a relation it keeps past its limit, whether it is set aside or stops the load, stays reported stale.
- For a schedule or trigger fix, the outcome shows the committed definition yields the expected run times, or an event trigger's firing condition, under the approved schedule, time zone and clock-change rule, and states firing is unverified until deployed; the recovery run is not proof of it.
- Production recovery follows the approved handling, a step for a person to run or the next scheduled run, with who and when stated, or unknown until deployed, or the outcome says none is needed with the evidence; correcting or enabling a schedule alone is not shown to recover what was missed.
- A cause outside the repository, or a job off for an unconfirmed reason, gets no workaround and is not enabled: the escalation says what is late, since when, against what limit and what the owner must do, in the approved channel or ready to send; a relation it keeps past its limit is reported stale.
- A change that only hides the staleness fails: skipping a check, excluding stale rows, moving the clock outside the approved instant, or changing a limit other than through its approved, recorded change, after which the relation is judged by the new limit, never reported fixed by it.
- Where a pull request is approved and opened, it states each stage, its evidence, the fix, the production recovery, what stays stale and what is unproven, and names relations and jobs the fix also changes, by lineage; otherwise the outcome carries the same. Production is not rerun or changed.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and sources. Start from the staleness evidence the user gives and read the run records, load times and landing logs the platform keeps or the user provides. Judge each relation the consumer reads against its approved limit, not only its source tables, because a source can be current while the relation built on it is not. Walk back from the relation through every stage on each input path, judge each against its own input and approved lag, and name every stage that lags, collecting the last delivery, last landed data, last run and last build at each boundary. Read the schedule and selection definitions as committed and compare them with what ran. Decide fix or escalate against the approved boundary before changing code. Fix each cause the repository owns, recover only what the approved scope covers in a non-production run, and show each relation current, or still stale with the reason, from values derived from the sources, not from the fixed code. Reproduce the failing state first, where evidence allows, and where a check would fail on the old behaviour, commit one built from synthetic or approved data. Prove a schedule fix by the run times its committed definition yields. Write the production recovery as approved, then open the pull request or raise the escalation.

### Compose

- diagnosing
- generating-dlt-pipeline
- dlt-unit-testing
- running-dlt-in-sandbox
- generating-dbt-model
- dbt-unit-testing
- running-dbt-in-sandbox
- generating-orchestration
- verifying
- shipping

### Ask first

- If not given, which relations consumers read, by when each must be current, which limit applies and whether it is measured from load time or event time; what is reported for a relation with no declared limit?
- At what instant and in which time zone is a relation judged current, at what grain (relation, column, partition or entity), and which input governs when several feeds build one relation?
- What are each feed's cadence and calendar, which time zone do timestamps that carry none hold, and how is a quiet interval told from a stopped delivery; if run history is unavailable, may the stage be inferred from table timestamps?
- What lag may each load, build and schedule add, what run times and time zone does each job intend, and how are clock changes and missed runs handled?
- Which causes may the repository own, such as a schedule, trigger, selection or load position, and which go to an owner, through which channel; may a limit change and who records it; who confirms why a job was turned off; may the pull request open while a cause is escalated?
- For a record or condition that holds a load past valid data, such as a future-dated timestamp, is it set aside, corrected, kept with its timestamp altered or does the load stop; how far ahead counts as implausible; to what point may the load position go back?
- Which records does recovery cover, from which point, in which non-production environment; what identifies a landed record and how are source updates and deletes of landed records treated; is production recovery a person-run step or left to the next scheduled run?
- May record values or captured source copies appear in the pull request, the escalation or a fixture, and where may a copy live and for how long; delivery and run times are evidence, not record values, and are always stated?

### Guardrails

- Do not skip a check, exclude stale rows or move a clock outside the approved instant to make a relation look current, and do not loosen or remove a freshness limit except through its approved, recorded change.
- Do not name a stage as the cause without evidence at its boundary, and do not assert a missing run from absence alone.
- Do not report a quiet feed as stopped, or an event-time gap as a delivery gap, without saying which measure and cadence were used.
- Do not enable, disable, rerun or reschedule anything in production, move a load position there or run the recovery against it; the pull request or escalation is the stop-line.
- Do not drop, clamp, correct or null a record's value to get a load past it unless approved; it stays visible with its reason.
- Do not re-read or backfill more than the approved recovery covers, and do not land a record twice.
- Do not work around a provider's late or stopped delivery; escalate it with the evidence.
- Do not enable a job that was turned off without approval from whoever owns the reason it was turned off.
- Do not copy record values or captured source copies into the repository, pull request or escalation unless approved, and keep any approved copy to its approved place and duration.
- Never commit or post a credential or secret, including one quoted in a log.

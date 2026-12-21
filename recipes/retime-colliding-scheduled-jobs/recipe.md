---
id: retime-colliding-scheduled-jobs
title: Re-time colliding scheduled jobs so each run finishes before the runs that need it, or report what cannot fit
trigger:
  - A nightly rebuild sometimes runs into the morning, so dashboards or KPI tables built after it show half-built or missing data.
  - A job sometimes takes longer than its interval, so its runs queue behind each other and fall further behind.
  - Jobs that read each other's output start on their own clocks, and on long nights a reader starts before the writer it needs has finished.
description: From each job's committed schedule and recorded run times, lay every run over an approved full cycle, name each collision, change start times, consolidate or split jobs, or change cadences as approved so no run starts before a run it needs has finished under the approved runtime budget, prove it on every day of the cycle, and report what no allowed change can fit, stopping at a pull request.
pitch: Find where scheduled jobs collide, re-time them so each run finishes before the one that needs it, prove it over a full cycle, or say what it would take.
job_category: maintain
area: orchestration
readiness: supported
function:
  - cross-functional
domain_objects:
  - scheduled_job
  - schedule
  - job_run
  - schedule_collision
  - runtime_budget
works_with:
  platforms:
    - duckdb_local
    - motherduck
    - fabric_lakehouse
    - fabric_warehouse
    - redshift
    - databricks
    - snowflake
qualifiers:
  - Needs each job's schedule as committed code or declarations that the repository owns.
  - Needs the recorded runs each job has, with trigger, start, finish and status, as landed tables.
  - Needs what each job reads and writes or waits on, from its declarations, the orchestrator or lineage.
  - Stops at a pull request; activating the new schedule and watching a production cycle stay with the owner.
  - Starting a consumer on upstream readiness instead of a clock belongs to readiness-gated-orchestration.
  - Cutting a job's own runtime, or adding capacity, is outside this Recipe; it re-times what already runs.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - readiness-gated-orchestration
  - cross-platform-scheduled-job
  - motherduck-flight-scheduling
evidence:
  features:
    - diagnosing
    - verifying
    - shipping
  evals: []
---

## Prompt

Find where the runs of <jobs_in_scope> collide with each other and with the jobs they read, write or share a limit with over <cycle>, from their schedules in <schedule_definitions> and their recorded run times in <run_history>, and re-time them. Size each job with the approved runtime budget for each approved kind of day, lay every run over the full cycle in the approved time zone, and list each current collision of an approved kind with the jobs and days it hits. Change start times, consolidate or split jobs, or change cadences, only as approved, keeping every approved deadline and earliest start, then show on every day of the cycle, including days the clocks change, that no collision of an approved kind remains, on the budgets and, for recorded days and jobs whose work per run is unchanged, on the recorded runs replayed, at the firing times the changed text gives, unproven where no scheduler confirms them. Report each collision or deadline miss no allowed change can remove, with its numbers and approved disposition. Where approved, open a pull request with the change, the proof and what only a production cycle can confirm; do not activate or change production schedules.

## Verified by

- Each job's runtime budget per approved kind of day equals the value derived independently from its recorded runs under the approved estimate, margin, method and eligibility, or the approved rule where runs are too few or absent; runs left out are counted with reasons; gaps are never filled.
- Each collision under the current schedule is listed with its approved kind, such as a run overlapping its own next run or a reader starting before a writer it needs has finished, the jobs and the days, and matches an independent recount from the recorded runs.
- On every day of the approved cycle, no budgeted run under the new schedule collides, in an approved kind, with its own next run, a protected window, or a job in or out of scope that it needs, that needs it or that shares its limit, apart from residuals handled as approved; gaps are stated.
- Replaying eligible runs at the new trigger for their own period, with each run's duration and only the start delay its old queue does not explain, shows no approved-kind collision apart from residuals and over-budget runs, each counted and handled as approved; before figures match the recount.
- Clock-change days in every time zone a schedule, deadline or earliest start uses are judged on elapsed time and on how the scheduler runs a local time the clocks skip or repeat, never on wall-clock arithmetic; a day no allowed change can fit is a residual.
- Every approved deadline is met by the budgeted finish on each kind of day, apart from residuals handled as approved, and no job starts before its approved earliest start, such as when an input it reads becomes available.
- Only approved changes are made: cadences, deadlines, what each job reads and writes, its other settings and jobs outside the approved scope stay as they were, and a run moved across a day boundary keeps its period and day-dependent behaviour, unless a change is approved.
- A consolidated, split or re-cadenced job, whose recorded runs no longer show the work each run does, is sized by the approved rule and runs its members in the approved order; its runtime stays unproven until a production cycle, never proven by replaying the old runs.
- A collision or deadline miss no allowed change removes is a residual: reported with its jobs, days, budget, the gap it needs and what blocks it, escalated, accepted or left open only as approved, never shown as fitting or left uncounted.
- The changed schedule passes its scheduler's own validation where one exists, and the firing instants the proof uses are those the scheduler gives the committed text under its cron dialect and time-zone rules; what cannot be checked is reported unproven.
- A change that only hides a collision fails: moving a deadline, changing a cadence, dropping a job or a run, or leaving runs out of a budget, other than as approved.
- Where a pull request is approved and opened, it states, as approved retention allows, collisions before and after, budgets, changes, residuals, any activation time at which a moved run would run twice or not at all under the scheduler's catch-up rules, and what stays unproven.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and sources. Read the schedules, what each job reads, writes or waits on, and the recorded runs the user names, settle what is still open about scope, dependencies, collisions, budgets, cycle, deadlines and allowed changes, and report runs left out and gaps in the records before sizing anything. Derive budgets and the collisions under the current schedule from the run records themselves, independently of any schedule you change. Lay runs out in instants, not wall-clock arithmetic, so clock-change days are judged correctly, and in every time zone a schedule, deadline or earliest start uses, check both the day the clocks go back and the day they go forward even when the records hold only one. Change only what the approved moves allow, validate the changed text with the scheduler's own tools where they exist, prove the new schedule on the budgets and by replaying the recorded runs of jobs whose work per run is unchanged, each for its own period, report each residual with its numbers, then open the pull request where approved.

### Compose

- diagnosing
- generating-orchestration
- evaluating-orchestration
- verifying
- shipping

### Ask first

- If not given, which jobs are in scope, which jobs outside it read, write or share a limit with them and must be checked but not moved, and who owns them?
- How does one job need another: declared reads and writes, orchestrator dependencies, event triggers or lineage; may a job started by another's completion move with it; does a reader of an append-only feed need it finished; when is each input no job in scope writes available?
- Which collisions count, from what lateness, such as a run overlapping its own next run, a reader starting before a writer it needs has finished, a run in a protected window, or more runs at once than a shared resource allows; if not declared, does the scheduler queue, skip or overlap late runs?
- How is each runtime budgeted: estimate, margin, start delay, method, eligible runs (failed, retried, manual, backfill), few or no runs, a consolidated, split or re-cadenced job; which kinds of day, from which calendar, and does a run's kind follow its period or its start date?
- What is a full cycle, such as a day, a week or a month with its month end; in which time zone is each deadline and earliest start kept; how does the scheduler run local times the clocks skip or repeat; which deadlines and earliest starts apply; does a finish exactly on a deadline count?
- Which changes are allowed: moving start times, including across midnight where a job takes its period or behaviour from its start, consolidating jobs with their order, failure handling and retries, splitting a job, or changing a cadence or a deadline; where several fit, which is preferred?
- When no allowed change fits a collision or deadline, or a recorded run longer than its budget collides in the replay, is it escalated, to whom, or accepted as a named limit, and may the pull request open with it unresolved?
- Where and for how long may copies of run records or timings be kept, including in the pull request or a fixture?

### Guardrails

- Do not choose the jobs in scope, the dependencies, the collision kinds, the runtime estimate, margin or kinds of day, the cycle, deadlines or earliest starts, or which fitting schedule to prefer, without approval.
- Do not change a cadence, a deadline, what a job reads or writes, a job outside the approved scope, or the period a moved run processes, and do not consolidate or split jobs, unless approved.
- Do not report a schedule as fitting from wall-clock arithmetic across a clock change, from averages, from fewer kinds of day than the approved cycle holds, or from old runs of a job whose work per run changed.
- Do not leave runs out of a budget other than as approved, or fill gaps in the run records or invent run times to make a schedule fit.
- Do not show a residual as fitting, call a collision or deadline miss a residual while an allowed change removes it, or escalate, accept or leave one open without approval.
- Do not commit run records or timings, or keep them past the approved place and time, unless approved.
- Do not activate, change or rerun production schedules or jobs; the pull request is the stop-line.

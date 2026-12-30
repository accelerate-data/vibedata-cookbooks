---
id: scheduled-runtime-health-review-to-issues
title: Review the Domain's run health on a schedule and raise one GitHub Issue per finding
trigger:
  - Failed runs, rising retries, late starts and jobs that stopped succeeding are found by the people who read the reports, not by the team that runs the jobs.
  - Someone checks the run history by hand when they remember to, and a slow drift such as a model taking longer each week is never seen.
  - Each run-health problem needs a tracked owner and evidence, once, rather than a fresh alert every time the check runs.
description: Set up a review that reads the Domain's run record on the approved schedule, judges each in-scope job against the approved health rules, gives each finding one GitHub Issue with its evidence as the approved repeat rule says, raises none when health is clean except an approved gap Issue, and records what each review found.
pitch: Review the Domain's run health on a schedule and raise one GitHub Issue per finding, with its evidence, and none when the runs are healthy.
search_title: Schedule a review of Domain runs with GitHub Issues
search_description: Create a skill that checks Domain runs on a schedule and raises one GitHub Issue per finding with the evidence behind it.
job_category: maintain
area: orchestration
readiness: supported
surfaces:
  - intent
output: skill
function:
  - cross-functional
domain_objects:
  - scheduled_job
  - job_run
  - runtime_measurement
  - runtime_health_finding
  - runtime_health_review
  - github_issue
  - dbt_test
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
    - github
qualifiers:
  - Needs a run record carrying what the approved signals use, such as schedules, run times, status, tries and test results.
  - Needs GitHub access, as the review's user, to list and create Issues, and to update them if the repeat rule does.
  - Stops at raised Issues; fixing each one belongs to fix-failed-dbt-run, triage-failing-dbt-test or another fix Recipe.
  - Spend and cost trends are outside it; cost-attribution-by-model-job explains where warehouse spend goes.
  - Declaring source freshness limits and holding builds back on them belongs to source-freshness-sla.
  - Delivers findings as GitHub Issues only; paging, chat alerts and dashboards are separate outcomes.
  - The schedule runs the review from the default branch, so its pull request must merge before the first scheduled run.
  - Needs the run record landed or readable in place for the whole baseline; keeping run history is a separate outcome.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - fix-failed-dbt-run
  - triage-failing-dbt-test
  - source-freshness-sla
  - cost-attribution-by-model-job
  - readiness-gated-orchestration
evidence:
  features:
    - writing-skills
    - verifying
  evals: []
---

## Prompt

Set up a review of the Domain's run health that runs on <review_schedule> as the approved user, reads the Domain's run record for the approved window, judges each in-scope job's eligible runs against the approved rules for the approved signals, such as failed runs, failing tests, retries, late starts, stale data and runtime growth, and gives each finding one Issue in <github_repository> as the approved repeat rule says, with the evidence a person needs to act on it and no more data than the approved evidence rule allows. Inherit the Intent's repository, platform, Domain, run record and approved requirements, and resolve only the semantics they leave open. A review that finds nothing and could judge every in-scope job raises no Issue except an approved gap Issue and says the jobs are healthy; a review that cannot read the run record says so and never reports the jobs as healthy, and one that cannot reach the repository says so and names each finding it could not raise. Deliver the review definition, the schedule, and for each review a result that names what it read, every finding with its Issue, every in-scope job's verdict, and the jobs left out with their reason.

## Verified by

- The review runs on the approved schedule as the approved user without anyone starting it, and each run records its result: the window it read, the Issues it raised or updated, the findings already open, and the jobs it judged healthy.
- Each review's window meets or overlaps the previous review's as the approved rule says, and any runs left between two reviews, such as those of a review that did not run, are reported in the next result, never passed over silently.
- The findings equal those derived independently from the run record and the approved rules for the same window: the same jobs and signals, with no extra finding and none missing.
- Each finding gets one Issue in the approved repository, new, reopened, already open or left closed as the approved repeat rule says, unless the repository refuses or cannot be reached; symptoms the approved grouping rule makes one problem, such as a failing test and its run, are one finding.
- On a run record where every in-scope job is healthy under the approved rules, the review raises no Issue, other than a gap Issue the approved rule calls for, such as when two surfaces disagree, and reports the jobs as healthy.
- A later review handles a finding whose Issue is open or closed, or whose problem has cleared, as the approved repeat rule says, such as skipping, commenting, reopening or closing, and opens a second Issue only where that rule says so.
- Each finding's Issue names the job, the signal, its figures against the approved limit and any baseline, the affected runs, models, tasks or tests with their errors, times with their zone and the approved routing, within the approved evidence rule; a gap Issue names what could not be read.
- Every in-scope job appears in each result as raised, updated, already open, held back by the approved repeat rule or a repository failure, healthy, or not judged with its reason; a job left out, or a new one the approved rule does not bring into scope, is listed with its reason or as not reviewed.
- Runs count and outcomes are failures as the approved rules say, such as manual, backfill, rerun or cancelled runs; a run in progress, overlapping or never started is judged as approved, and one that should have finished or started is never read as a healthy run and is named in the result.
- A comparative check with less history than the approved minimum is reported as not judged for lack of history, never as healthy; a fixed limit is judged on its own only where the approved rule applies it before there is enough history.
- A run-record surface that is missing, empty or behind, or two surfaces that disagree, are handled as the approved rule says, and a job is never read as having no failures because its surface could not be read.
- A review that cannot list, create or update Issues in the repository fails or reports that, as approved, and never reports a finding as raised without the Issue it created.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, run record and approved requirements, and resolve only the semantics they leave open. Read the run record first and say which surfaces carry each signal, how current they are and which runs they hold, such as scheduled, manual, backfill and rerun runs; a signal no surface carries is a gap, not a healthy result. Agree the signals, run eligibility, window, baseline, limits, grouping, repeat handling, evidence rule and schedule with the user before building, and write the agreed rules where the team can read and change them. Package the review so the schedule runs it unattended as the approved user, make each Issue carry a stable identity for its finding so a later review recognises it, and check for an existing Issue before creating one. Before declaring the work done, run the review on the current record, raising Issues only where the user approves for testing, compare its findings with ones derived independently from the same record, run it again to show the approved repeat rule holds, show a clean result where the record allows one, and show one review that the schedule started on its own.

### Compose

- reading-runtime-audit
- analyzing-runtime-health
- raising-triaged-issue
- writing-skills
- verifying

### Ask first

- If unresolved, which signals the review covers, such as failed runs, failing tests, retries, late starts, stale data and runtime growth, which jobs are in scope or left out and why, and how a job added, paused or retired later is treated?
- If unresolved, which runs count, such as manual, backfill or rerun runs; which outcomes are failures, such as cancelled, timed-out or partly completed runs, skipped tasks or warn-level tests; whether a recovered failure counts; and how a run in progress, overlapping or never started is judged?
- If unresolved, how long the recent window and its baseline are, how each review's window meets the previous one, how much history a check needs, and what resets or excludes baseline history, such as a schedule or code change?
- If unresolved, what limit each signal uses, such as a fixed floor, a multiple of the baseline or both, whether a fixed limit applies before there is enough history, whether a value on a limit is a finding, and when a job is stale?
- If unresolved, which symptoms count as one problem, what identifies the same finding across reviews, whether a later review skips, comments, reopens or raises a new Issue while one is open or after it is closed, and whether an open Issue is closed or commented when its problem clears?
- If unresolved, what a review does when the run record is missing, empty or behind, or two surfaces disagree: fail, raise a gap Issue or report only, and which surface wins; and what it does when the repository cannot be reached?
- If unresolved, what error text, values or compiled code an Issue may carry, given who can read the repository, and where each review's result is kept and for how long, at least until the next review has read the window it follows?
- If unresolved, when the review runs and as whom; in which time zone the jobs' schedules and zoneless times are read, and how a schedule or daylight-saving change moves an expected start; what each Issue carries for routing, such as owner or labels; and where test runs may raise Issues?

### Guardrails

- Do not choose a signal, run rule, window, limit, grouping, repeat or evidence rule without approval; recommend one and explain the alternatives if asked.
- Do not set or move limits yourself to fit the incidents in the current run record; calibrating them on past runs needs the user's approval.
- Do not report a job as healthy when its signal could not be read, its history is too short to judge, or a run that should have finished or started had not, unless the approved rule tolerates that run and the result names it.
- Do not open a second Issue for a finding that already has one unless the approved repeat rule says so, or claim an Issue was raised without its number.
- Never put credentials in an Issue, a review result or the repository; put row values or customer data there only as the approved evidence rule allows.
- Do not change the jobs, their schedules, or the models or data the review reads; fixing a finding belongs to the fix Recipes.

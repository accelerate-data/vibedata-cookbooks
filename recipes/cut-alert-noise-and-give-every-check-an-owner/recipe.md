---
id: cut-alert-noise-and-give-every-check-an-owner
title: Cut alert noise by grouping duplicate alerts, giving each one owner, and fixing or retiring flaky checks
trigger:
  - A pipeline's checks send so many alerts that people stop reading them, and a real failure was missed.
  - One bad load sets off several checks at once, and the same known problem alerts again every night.
  - A check fails, and nobody can say which team should act on it.
  - A check passes and fails on the same data, or has warned for weeks and everyone ignores it.
description: Turn the results of a dbt project's own checks into one incident per problem with one owner, alert again only as approved, and fix or retire checks that flip or warn without meaning, showing alert volume before and after on the same days and that real failures are still raised to their owner, without changing the models or, beyond what approved check changes stop or let through, their data.
pitch: Turn a flood of check failures into one incident per problem with the team that owns it, and proof that real failures still show.
search_title: Cut data alert noise and give every check an owner
job_category: maintain
area: data-quality
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - check_result
  - alert
  - incident
  - check_owner
  - alert_routing
  - dbt_test
  - check_evidence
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
  - Needs a dbt project whose checks run in a build or job you can read, and past days it can replay.
  - Needs someone who can say which team owns each kind of problem and which results are normal.
  - Covers the project's own checks; it traces alerts to problems but does not find their root cause or fix them.
  - Delivers owned incidents as project output; sending them to a chat or paging tool is a separate step.
  - One failing test, or a decision about its rows, belongs to triage-failing-dbt-test.
  - Missing coverage, and pruning checks that add no noise, belong to close-check-coverage-gaps-and-prune-stale-checks.
  - Freshness limits on declared sources belong to source-freshness-sla.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - close-check-coverage-gaps-and-prune-stale-checks
  - triage-failing-dbt-test
  - source-freshness-sla
  - incident-postmortem-and-recurrence-check
evidence:
  features:
    - capturing-requirements
    - designing
    - planning
    - running-dbt-in-sandbox
    - verifying
    - shipping
  evals: []
---

## Prompt

Cut the alert noise from the checks in <project_scope> that run in <job_or_build>, and keep every real problem raised to the team that owns it. Trace the alerts of <replay_period> to their problems, and say which were real, which were repeats or duplicates, and which came from a check that flips or flags something normal. Give every check an approved owner or owner rule. Turn each run's results into incidents, one per problem under the approved grouping rule, each with its owner and what is wrong, and alert again only as the approved repeat rule says. Fix a check that itself gives different answers on the same data, correct one that flags what is approved as normal, and retire a check only on an approved ground with evidence. Replay the same days before and after, show what became of every earlier alert, and show injected failures of several kinds still raised to the right owner. Deliver the check changes, the owner list and the incident step as code, with the comparison and the evidence for each check changed or retired. Do not change the models or, beyond what approved check changes stop or let through, the data they publish, and do not send anything outside the project.

## Verified by

- Every check in the approved scope has one owner from the approved teams, or an approved rule giving each problem it reports one, marked as named by the project, inferred and approved, or decided by the user; a check without one is found even while it passes, and is shown and handled as approved.
- Every alert in the before period is traced to a new problem, a repeat, a duplicate, a false alarm, a check that could not run or an approved normal result, or to each that applies; one that cannot be traced is reported as unexplained, not counted as noise.
- Failures the approved grouping rule treats as one problem form one incident; those it separates stay apart, even on one table or one row, and each incident reaches its approved owner; an overlap removed between owners is approved and listed.
- An owner is alerted when a problem opens and again as the approved repeat rule says; where that rule covers new bad rows, they are told apart by identity, not count, so one bad row replacing another is not missed; what it does not alert on still shows on the open incident.
- A problem closes only as approved; one that returns is alerted as approved, one whose bad rows only left the check's window is not reported as repaired, and an old fault never repaired does not hide a later, separate one on the same subject.
- A check that errors, is skipped, gives no result or fails on rows it cannot identify is never read as clean and does not close an open problem; it is reported as approved, and neither it nor a check that fails the build stops the other checks' alerts from being written.
- A rerun, a late run or one that stops halfway loses no alert and repeats one only as approved; a lost history is handled as approved, with any gap named; what a skipped run missed is alerted where the data still shows it, else reported as not seen; an alert is given only once its owner can see it.
- A kept check that gave different answers on the same data now gives one per approved cut-off time and judges every row in its approved scope, or, where the cause is a model or a job's timing, stays as listed follow-up work; where a rule changed, the approval and what it no longer flags are listed.
- Each retired check cites its approved ground, such as kept or new checks shown to catch every bad case it caught, as often and with the same power to stop the build; a check without a ground stays, and any loss of coverage or stopping power is approved and listed.
- The comparison uses the same days and data, gives both the raw check failures and the alerts an owner would get before and after, and the alerts after the change equal those worked out independently from the delivered data and the approved rules.
- Injected failures of several kinds that owned checks in scope can see, including two at once and one that earlier noise would have hidden, each alert the right owner, or show on the open incident, as the approved rules say; a failure no check can see is reported as missing coverage, never as raised.
- On the same input the models are unchanged, and so is published data apart from named rows or tables an approved change newly stops or lets through; the outcome names the problems still open, what the checks cannot see, and any job change or delivery step left to the user.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and approved requirements, and resolve only what they leave open. List every check in scope with its rule, severity, the runs that select it and any owner the project names. Rebuild the alert history from the runs' own results or by replaying the approved days, and trace each alert to the rows behind it before proposing any change. Look for what noise hides: a real fault inside a check that always warns, a second cause behind a familiar one, and a check that reads a sample or the clock. Bring the owners that are missing or disputed, the grouping, the repeat rule and what counts as normal to the user, with the alerts each choice would give. Name what identifies a bad row or group for every check, blank keys included, and confirm the stored results carry it as approved. Work out the expected alerts from the delivered data and the approved rules, apart from the job's code. Prove the incident step on the replayed days, then on injected failures in a sandbox copy: a problem that grows, one row replaced by another, two faults on one row, an old unrepaired fault followed by a new one, a check that errors, a check with no owner, and runs that are repeated, skipped, late or cut short. For each check retired because another covers it, show the kept check catching the same bad data on the same days and on a made-up case. Compare published data before and after, and report every real problem found as follow-up work for its owner.

### Compose

- surveying
- capturing-requirements
- designing
- planning
- profiling-source-data
- running-dbt-in-sandbox
- verifying
- shipping

### Ask first

- If unresolved, which checks, jobs and past days are in scope, and what counts as an alert: a failure, a warning, a check that errored, was skipped or did not run?
- If unresolved, which teams can own a problem; who owns it when the table's owner, the source's team and the team it hurts differ, one check covers several teams' rows, or the named owner is not listed; and does a check with no owner stop the load, fail the run after it, or only show on the list?
- If unresolved, what makes several failures one problem, such as the same cause, rows, source or upstream outage; and when one row is wrong in two ways, does each owner hear, or is one overlap removed?
- If unresolved, when is an owner alerted again: on new bad rows, a rising count, a return, a reminder or every run; what closes a problem, such as one clean run, several or its owner's word; is a long outage one alert or one a day; and does a check that keeps erroring alert once or each time?
- If unresolved, which results that alert today are normal, who approves that, how late may data arrive before it counts as missing, and must a check read every row or an approved part?
- If unresolved, on what grounds may a check be retired, such as another check catching the same bad data or its owner's word; who approves it; may any coverage or power to stop the build be lost; and may a check's severity change?
- If unresolved, where do incidents, the alert history and the checks' stored bad rows live, in what form and for how long, who may read them, where does each owner see incidents, what happens if the history is lost, and may each hold row keys or values?
- If unresolved, where may the replayed and deliberately broken copies live and for how long, which kinds of failure must be shown to alert, and is the change left as a pull request for a person to land?

### Guardrails

- Do not cut the count by loosening a limit, lowering a severity, sampling, muting or filtering a check, unless that exact change is approved and listed.
- Do not retire a check because it is noisy, flaky or ignored; without an approved ground it is fixed or stays.
- Do not call a repeated warning harmless before looking at the rows behind it; a real fault can sit inside a familiar one.
- Do not invent an owner or fall back to a default team unless approved; an inferred owner is marked as inferred and approved.
- Do not merge two causes because they hit the same table or the same run, unless the approved grouping rule says so.
- Do not decide that a problem is unchanged from its row count alone, unless the approved repeat rule goes by count.
- Do not record an alert as given before it is written where its owner can see it.
- Do not change a model, source data or the time a job runs to quiet a check; report it as follow-up work.
- Do not inject failures anywhere but a sandbox copy, and leave no broken copy beyond the approved time.
- Do not put row keys or values in an incident, a report or a pull request, or commit stored bad rows, unless approved.

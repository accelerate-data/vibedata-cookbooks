---
id: fix-runtime-growth-against-baseline
title: Fix a model that slowed without more data, output kept as approved, run time measured against baseline, or escalate it
trigger:
  - A job or model takes longer run after run, or jumped to a slower level, while its landed input has not grown to match.
  - Every run still succeeds and the output looks right, so nobody has noticed which model slowed down or why.
  - A slowdown must be traced to its cause, such as a dropped filter, a join fan-out or a lost partition prune, and fixed without changing what consumers read.
description: From recorded run times, find the models that run slower than their approved baseline without matching input growth, name each cause with evidence, fix what the approved boundary gives the repository with consumer output unchanged apart from approved differences and run time measured against the baseline, escalate the rest, and report growth the design explains.
pitch: Find the model that slowed down without more data, fix the cause with output unchanged as approved and measure its run time against baseline, or escalate it.
search_title: Diagnose a slower model against its baseline
search_description: Find why a model takes longer to process the same volume of data. Measure the fix against the baseline and compare the results.
job_category: maintain
area: orchestration
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - dbt_model
  - job_run
  - approved_baseline
  - runtime_measurement
  - root_cause
  - consumer_contract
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
    - dbt
qualifiers:
  - Needs readable run history with each model's or step's run time per run; without it the baseline is unproven.
  - Needs an input measure per run, such as rows landed in the model's sources; without it data growth cannot be ruled out.
  - Stops at a fix pull request, an escalation or a report; it sets up no runtime monitor or alert.
  - A failed run belongs to fix-failed-dbt-run.
  - Fixes dbt models and hooks; any other slow step, such as a load, snapshot, test or script, is escalated or reported.
  - Forecasting when a pipeline misses its deadline is a separate outcome; this Recipe starts from each model's baseline.
  - A count or total that moved belongs to fix-volume-anomaly-after-successful-load.
  - Growth by design, such as a full rebuild over history, is reported; dbt-full-refresh-to-incremental owns that.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - dbt-full-refresh-to-incremental
  - fix-volume-anomaly-after-successful-load
  - fix-failed-dbt-run
  - cost-attribution-by-model-job
evidence:
  features:
    - diagnosing
    - generating-dbt-model
    - dbt-unit-testing
    - running-dbt-in-sandbox
    - verifying
    - shipping
  evals: []
---

## Prompt

From <run_history>, find which models or steps in <job_scope> run slower than their approved baseline without matching growth in <input_measure>, tell each apart from growth the design explains, such as a full rebuild over a growing history, and find each slowdown's cause with evidence at the model, such as the rows it reads and the code or plan change on the run or period where it began. Where the approved boundary lets the repository fix a cause, fix it so the model does only the work it needs, keep what consumers read unchanged under the approved contract, show its measured work and run time before and after, measured the same way on the same data, related to the approved baseline as approved, and, where the approved rules let it ship, open a pull request for a person to land; report a held fix unshipped with its evidence. Prepare an escalation for each cause the approved boundary sends to an owner, report growth the design explains without changing it, and name what stays unproven.

## Verified by

- Each in-scope model's or step's eligible runs are shown against its approved baseline, with models, steps and runs left out by the approved rule named or counted with reasons; the flagged ones and their slowdowns equal values derived independently from the run history and the approved rules.
- A model or step with fewer baseline runs than the approved minimum, or with no recorded input measure, is reported unproven, neither flagged nor cleared.
- Each flagged slowdown is compared with its input measure over the same runs; growth in step under the approved rule that the design explains, such as a full rebuild over history, or an intended step the approved rule explains, is reported as explained with that evidence and left unchanged.
- Each slowdown not reported as explained is tied to named causes, such as a dropped filter, a lost watermark or partition prune, a join fan-out or a plan change, with evidence at the model and the run or period where each began; a slowdown or part no evidence explains is inconclusive.
- A cause the approved boundary sends to an owner, such as capacity, queueing or a platform plan change, gets no code fix and an escalation naming cause, evidence and owner as approved; a fix changing output beyond the approved differences is held or handed off and reported unshipped.
- For each fix, work, such as rows read, and run time under old and fixed code are shown, measured alike on the same data, host and cache state with the approved runs and statistic, against the baseline as approved; old code not slow there leaves the gain unproven; a time above tolerance is a miss.
- Each fixed model's output equals its pre-fix output at the approved scope and precision in a routine run over new data, a run with nothing new and any approved case, apart from approved differences, such as late, restated or deleted records, each listed or counted as approved.
- A shipped fix changes only what its cause requires and no consumer-read column, type, grain or unique key; models sharing its changed code, outputs reached by lineage in the approved scope and other jobs building the model keep values apart from approved differences; others are named unverified.
- A check that fails on the slow code and passes on the fix guards each repaired cause, or, as approved, the outcome says why none applies; no check is weakened to pass; each approved difference the fix keeps making after it ships is named in the pull request with what shows it, or as unseen.
- A change that only hides the slowdown fails: a baseline moved other than by the approved rule, runs left out other than by it, a model skipped, a check relaxed, work moved to another model, job or background service untimed, or work a consumer reads dropped beyond approved differences.
- A run time measured outside production is labelled with where it ran; any one-time rebuild the fix needs is named in the pull request; production run time stays unproven until production runs on the fixed code meet the approved confirmation rule; a held fix is reported unshipped.
- The outcome names what stays unproven, such as runs with no recorded time or input measure, inconclusive causes, growth left as explained, and any measurement made on a different host from the history.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and run history. Rows a model reads are a symptom to explain, not the input measure: a model that stopped reading only new data grows with its history. Read the recorded run times and input measures before naming any cause, establish each model's baseline under the approved rule, and compare every model in scope, not only the slowest, because a full rebuild that grows with history can look like a regression. Separate a step at one run from a steady rise, and the model's own work from queueing, concurrent load or a cold cache, line it up with the code, plan or platform changes recorded around that run, and confirm the cause at the model by its work, such as rows read or the query plan, compared with what the model's design says it should read. Decide fix or escalation against the approved boundary before changing code. Fix the cause in the Intent's working target, never production, add a check that fails on the slow code unless the approved rule says none applies, measure the old and the fixed code the same way on the same data, host and cache state, and prove the output unchanged apart from approved differences from values derived independently of the fixed code, including runs with new data and with none. Name what stays unproven, then stop at the pull request, the escalation or the report.

### Compose

- diagnosing
- generating-dbt-model
- dbt-unit-testing
- running-dbt-in-sandbox
- verifying
- shipping

### Ask first

- If not given, which jobs, models or steps are in scope, which run history and input measure apply, and which runs are eligible; are failed, retried, backfill, restatement or manual runs, or models known to be changing, left out, and are they listed with a reason?
- What baseline does each model compare with, kept apart by job, run mode or day type, such as a fixed band before a date or a rolling window, with which statistic, minimum runs and slow rule; how are one slow run, a gradual rise and a renamed or versioned model judged?
- When run time rises with the input measure, how close counts as in step, and which designs should grow with it, such as full rebuilds; is in-step growth in a model meant to read only new data a slowdown; is a step from an intended change, confirmed by whom, a slowdown, explained or a new baseline?
- Of the causes the qualifiers allow, which may the repository fix and which go to an owner, such as capacity or a plan change; who owns each, in which channel; may a fix ship while another cause is escalated or inconclusive, without a check failing on the slow code, or needing a one-time rebuild?
- How is the fixed time shown: runs, data, host, cache state and statistic; how is it related to a baseline from another host, such as re-timing the pre-change code there; what tolerance counts as back on it; does a fix ship that misses it or whose gain is unproven; what production runs confirm it?
- Which outputs and columns, such as run stamps, stay unchanged, at what precision and run modes; where the fix treats records unlike the slow code, such as late, restated or deleted ones or rows a dropped filter let in, is that kept, held or handed off, approved by whom, and how seen after ship?
- Which time is compared, such as the model's execution time or elapsed time with queue, compile and wait, and how is a slowdown from concurrent load, a cold cache, a resized or shared warehouse or a retry inside the run told apart from the model's own work?
- Where may pre-fix output copies, replayed runs, data added to time a run or timing data live and for how long, and are approved differences listed by record or only counted, and may record values appear in the pull request or the escalation?

### Guardrails

- Do not make the run time look right by hiding work: no skipped model, relaxed check, filter narrower than the cause requires, or rows or work a consumer reads dropped beyond the approved differences.
- Do not change the baseline other than by the approved rule to absorb slow runs, or leave models or runs out of the comparison other than by the approved rule.
- Do not treat growth the approved rule calls explained as a regression, and do not call a slowdown explained without evidence.
- Do not change what consumers read beyond the approved differences; each follows the approved rule and stays listed or counted, and any other output change is held or handed off as separate work.
- Do not present a run time measured outside production as the production result.
- Do not commit or post record values, or keep pre-fix output copies, replayed runs or timings past the approved place and time, unless approved; never a credential or a secret.
- Do not land the fix, run it against production or send an escalation; the pull request, the prepared escalation or the report is the stop-line.

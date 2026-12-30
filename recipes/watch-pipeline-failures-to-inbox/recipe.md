---
id: watch-pipeline-failures-to-inbox
title: Watch scheduled pipelines and send each failing pipeline's cause and proposed fix to the Inbox
trigger:
  - A scheduled pipeline fails overnight and nobody knows until a report is late or a user complains.
  - Someone opens the orchestration tool and reads the logs of every failed run to learn why it failed.
  - The orchestrator's alerts say that a run failed, once for every run, but not why or what to change.
description: Set up a skill and an Automation that check the Domain's production pipelines on the approved schedule, send one Inbox message for each pipeline with new failed runs, naming the runs, the likely causes and the proposed fixes, stay silent when nothing new failed, and never report pipelines they could not read as healthy.
pitch: Get one Inbox message for each failing pipeline, with the failed runs, the likely cause and a proposed fix, and none when nothing new failed.
search_title: Send pipeline failures and proposed fixes to the Inbox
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
  - failed_run
  - root_cause
  - inbox_message
works_with:
  platforms:
    - motherduck
    - fabric_lakehouse
    - fabric_warehouse
    - snowflake
qualifiers:
  - Needs read access, as the check's user, to the production pipelines' runs, errors and definitions.
  - Runs unattended, so reading the runs and the Inbox and sending the message must be allowed without a person.
  - The skill must be on the default branch before the first scheduled check.
  - Messages reach only the Inbox of the user who owns the Automation; paging, chat and email are outside it.
  - Each check opens a new Intent, so frequent checks cost more; failures older than the look-back stay unreported.
  - Snowflake needs a role that may monitor the tasks; MotherDuck needs the Flight's owner or an organization admin.
  - Databricks jobs, MWAA Serverless workflows and Airflow are outside it; none was assessed.
  - Stops at the message; fixing a failed dbt run belongs to fix-failed-dbt-run.
  - Late or never-started runs, run health and GitHub Issues belong to scheduled-runtime-health-review-to-issues.
  - Complete outcome assessed for fabric_lakehouse only; the other listed platforms remain unassessed.
related:
  - scheduled-runtime-health-review-to-issues
  - fix-failed-dbt-run
  - triage-failing-dbt-test
  - source-freshness-sla
evidence:
  features:
    - writing-skills
  evals: []
---

## Prompt

Set up a skill in the Domain's repository and an Automation without resources that runs it every <check_interval> as the approved user. Each check reads the production runs of the approved pipelines from the Domain's orchestrator, finds the failed runs still unreported under the approved rules, reads each one's error and the pipeline's definition, and sends one Inbox message for each pipeline with new failures. Within the approved content and length rules, the message names the pipeline, each failed run with its start time, failed step and error, the likely causes, the proposed fixes, and the address of the run history or the latest failed run. A later check sends another only for failures still unreported under the approved rules. A check that finds none sends no failure message and says so in its result; a check that cannot read the orchestrator, a pipeline or the Inbox names it and never reports it as healthy. Inherit the Intent's repository, platform, Domain, orchestrator and approved requirements, and resolve only the semantics they leave open. Deliver the skill, the Automation and its schedule, and for each check a result that names what it read, reported and could not read.

## Verified by

- The Automation starts a check on the approved schedule as the approved user, with nobody starting it, and each check leaves a result that names what it read, reported and could not read, and any pipeline it found that is not watched.
- The failed runs reported equal those the orchestrator's history shows for the approved pipelines, failure rule and look-back, less those a kept earlier message reports or from before the approved counting start; a retry or rerun failing again under the same run id counts as the approved rule says.
- Several failed runs of one pipeline in one check give one message that covers them all, and failures in two pipelines give two messages.
- Each run id, start time, failed step and error in a message matches the orchestrator's own record of that run.
- Each stated cause agrees with both the run's error and the pipeline's definition or code; where they do not settle it, or one could not be read, the message says the cause is not clear and what is missing.
- Each proposed fix addresses the stated cause and is worded as a proposal, and the check changes nothing in the pipeline, its code or its data.
- The address in each message opens the run history of that pipeline or its latest failed run for a person with access.
- A check that finds no unreported failure sends no failure message, and one new failure in a pipeline already reported gives one message that lists only that run and any the approved rule still owes from an earlier message; a notice of a failed read follows its own approved rule.
- When a message cannot list every new failure, it says how many it leaves out and which runs that covers, and later checks treat them as the approved rule says.
- When the orchestrator or a pipeline cannot be read, or its history is cut short or does not reach back over the look-back, the result names it with the error or the period not covered and does not call it healthy, and what could be read is still reported.
- When earlier messages cannot be read, or only in part, the check sends no failure message and says why; when a message cannot be sent or confirmed in the Inbox, the result says so and names the runs it covers.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, orchestrator and approved requirements, and resolve only the semantics they leave open. First show, from an Intent without resources and as the user the check will run as, that the production runs, their errors and the pipeline definitions can be read; if they cannot, stop and name the missing access. Check that an empty answer means no runs rather than a read that is not supported, and how many runs and days the history holds. Agree the scope, failure rule, look-back, interval, message content and unattended permissions with the user before building. Take run ids, times and errors from the orchestrator's output by script, never by retyping them, and write each run id, with its attempt where ids repeat, into the message, because a check without resources keeps no files and recognises a reported failure only from an earlier message, archived or in the trash included; one deleted for good is reported again within the look-back. Write any approved counting start into the skill for the same reason. Read each message back after sending it, and allow for the delay before it appears. Before declaring the work done, and with the user's approval for any failure planted on purpose, show a scheduled check that reports several failures of one pipeline and one of another, a check with nothing new, and a check after one more failure, and compare each message with the orchestrator's own run history.

### Compose

- writing-skills
- verifying

### Ask first

- If unresolved, which pipelines and environments are watched, which are left out and why, whether a parent and the pipelines it calls count as one, and whether a pipeline added later is watched by default?
- If unresolved, which outcomes are failures, such as cancelled, timed-out or partly failed runs; whether manual runs, reruns and retries count, and what tells two attempts of one run apart; and whether a failure that a later run recovered is still reported?
- If unresolved, how often the check runs, as each costs an Intent; how far back it looks, so a gap or a long run loses nothing; from when failures count, so whether the first check reports those already there; and what a check does while an earlier one is still running?
- If unresolved, which user owns the Automation and so receives the messages, which existing message type they use, and what else that person already receives or mutes under that type?
- If unresolved, what error text, data values or code a message may carry, and whether its address opens the run history or the latest failed run?
- If unresolved, how a later check treats failures that a message left out for length: as already reported, or in a further message?
- If unresolved, which actions the check may take with nobody watching, and who changes that permission if the current setting refuses them?
- If unresolved, who is told, how and how often, when a check fails or cannot read the orchestrator, given that nobody watches its result?

### Guardrails

- Do not report a pipeline as healthy, or say that nothing failed, when its runs could not be read, its history was cut short or the read is not supported.
- Do not rerun, cancel, change or fix a pipeline, its code or its data; the outcome stops at the message.
- Do not state a cause as fact when the error and the definition do not settle it.
- Do not send a failure message before the earlier messages have been read, and do not report again a failed attempt that an earlier message already lists.
- Do not widen the user's unattended permissions or approval setting yourself; name what the check needs and let the user decide.
- Do not choose the failure rule, look-back, interval or message content without approval; recommend one and explain the alternatives.
- Never put credentials in a message, the skill or the repository; put data values there only as the approved rule allows.
- Do not plant a failure or start a run in a production environment without the user's approval, and remove test pipelines when the user says so.

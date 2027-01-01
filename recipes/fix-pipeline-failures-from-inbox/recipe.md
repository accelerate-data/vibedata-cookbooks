---
id: fix-pipeline-failures-from-inbox
title: Turn pipeline failures in the Inbox into one Intent for each pipeline that ends in a fix pull request or a report
trigger:
  - Pipeline failure messages arrive in the Inbox, and someone still opens an Intent by hand and pastes in the error for each one.
  - A pipeline keeps failing overnight, and nobody can say whether anyone is already working on it.
  - The same failure is picked up twice, or a proposed fix in a message is never tried.
description: Set up a skill and an Automation that read the pipeline failure messages in the Inbox on the approved schedule and keep one Intent, within the approved limits, on each failing pipeline, which finds each cause, waits for approval, tests the fix in its sandbox and opens a pull request, or reports the cause with evidence where the repository cannot fix it.
pitch: Turn each failing pipeline in your Inbox into one Intent that finds the cause, waits for your approval, and opens a tested fix or a report.
search_title: Turn pipeline failures into fix pull requests
job_category: fix
area: orchestration
readiness: supported
surfaces:
  - intent
output: skill
function:
  - cross-functional
domain_objects:
  - failed_run
  - inbox_message
  - root_cause
  - fix_pull_request
  - escalation
works_with:
  platforms:
    - motherduck
    - fabric_lakehouse
    - fabric_warehouse
    - snowflake
qualifiers:
  - Needs pipeline failure messages that name the pipeline and its failed runs, as watch-pipeline-failures-to-inbox sends.
  - The same user must own the Automation that sends the messages and this one, because a check reads only its user's Inbox.
  - Runs unattended, so reading the Inbox and opening and messaging Intents must be allowed without a person.
  - Needs that user's read access to production runs, errors and definitions, and a sandbox for each opened Intent.
  - The skill must be on the default branch before the first scheduled check.
  - Each check and each opened Intent has a model cost, even when a check finds nothing new.
  - Ships a fix only for a pipeline, notebook or model held in the Domain's repository; every other cause ends in a report.
  - Stops at the pull request or the report; merging, deploying and rerunning production are outside it.
  - A dbt failure that a person brings with its evidence belongs to fix-failed-dbt-run.
  - Complete outcome assessed for fabric_lakehouse only; the other listed platforms remain unassessed.
related:
  - watch-pipeline-failures-to-inbox
  - fix-failed-dbt-run
  - triage-failing-dbt-test
  - scheduled-runtime-health-review-to-issues
evidence:
  features:
    - writing-skills
  evals: []
---

## Prompt

Set up a skill in the Domain's repository and an Automation without resources that runs it every <check_interval> as the approved user. Each check reads the pipeline failure messages in that user's Inbox, groups the failed runs by pipeline, and keeps one Intent, within the approved limits, on each pipeline with runs still due under the approved rules: it opens one where the approved rule calls for a new one, and otherwise sends the new runs to the open one. That Intent reads each failed run and the pipeline's definition and code, and reports each cause with its evidence. Where the repository can fix a cause within the approved limits, it asks for approval of the exact change, changes nothing until the answer is clear, tests the change in its own sandbox, and opens a pull request for a person to merge. Any other cause ends in a report with its evidence and what its owner can do. A check with nothing new opens no Intent and sends no run; each check names what it could not read. Inherit the Intent's repository, platform, Domain and approved requirements, and resolve only what they leave open. Deliver the skill, the Automation with its schedule, and a result for each check.

## Verified by

- The Automation starts a check on the approved schedule as the approved user, with nobody starting it; each check that runs to the end names every pipeline it acted on or skipped, with the Intent opened, the runs sent or the reason, and says if the rest had nothing new; one that stops early says why.
- In each check that runs to the end, the pipelines and failed runs acted on equal those in the messages that count under the approved scope and period, less those an earlier Intent keeps under the approved rule; each one held back, skipped or not opened is named in the result with its reason.
- Several messages or runs for one pipeline in one check lead to one Intent at most; each pipeline acted on has its own; similar names, or one name in two environments, are never mixed; a cause shared by several pipelines never has two open pull requests, and other Intents name where it is fixed.
- A later check with no new failure, and none still due under the approved rules, opens no Intent and sends no run; an approved reminder or notice follows its own rule. A run that is due goes to the pipeline's open Intent, or to a new one as the approved rule says, with only the runs still due.
- Each stated cause agrees with the failed run's own error in the orchestrator and with the pipeline's definition or code; an error, input or definition that could not be read is named as not read, and a cause they do not settle is reported unproven.
- The approval request alone lets a person decide: it holds each cause, the exact change, the error as far as the approved content rule allows, where the change goes and how it will be tested; until a clear approval, and after a refusal or no answer, no code, branch or pull request changes.
- For each approved change, the unfixed item fails in the sandbox as production did; the fixed one then runs without error and gives the result stated before the run from the inputs and the rule, not from the changed code; otherwise no pull request is opened and the Intent says why.
- Each pull request changes only what the approved causes need, gives both sandbox runs with the inputs and results the approved content rule allows, names the causes and runs it does not cover and any other pipeline or output using the changed item, tested or not, and is left for a person to merge.
- A cause the repository cannot or may not fix, that stays unproven, or that needs a business decision no documented rule settles, ends in a report with the evidence, the places searched and the choices or next step; no value is picked and no pull request opened for it until its owner decides.
- Each pull request or report says what the failed runs may have left missing, partly written or duplicated and which rerun or backfill a person would need, or that this could not be told; no recovery is run.
- When the Inbox cannot be read in full, the check opens and messages no Intent and says why as approved; a pipeline whose earlier Intents cannot be read is skipped and named; a message whose pipeline or runs cannot be read, or that says it leaves runs out, is named with what is missing.
- Production is unchanged by every check and every opened Intent: no pipeline, schedule, code or data was run, cancelled or edited there. No sandbox test wrote or sent anything else outside the sandbox unless approved, and each step replaced or left out for that is named.

## Agent guidance

### Instructions

First show, as the check's user in an Intent without resources, that the failure messages, archived and deleted ones if they count, and earlier Intents with their conversations can be read, and that an Intent opened there gets a branch and a sandbox and can read the failed runs; if not, stop and name the gap. Keep the grouping and new-run rules in a tested script. Take the runs an Intent was given from its own record, not memory, and give each Intent a fixed key for its pipeline, so later checks find it in any state; search again before retrying one that failed to open. Write into the skill all an opened Intent must do, as it knows nothing else: read the run itself, not only the message; search the whole repository for a documented rule before calling a cause a business decision; look for another Intent, an open pull request or an undeployed fix on the same cause or item before proposing one; do not take diagnosing's own fix route, which pushes a file before approval and refuses most pipeline faults; before any sandbox run, the unfixed one too, repoint or switch off each step that writes or sends outside unapproved; and state the expected result first. Where a run's input cannot be read, test with one that fails the same way and the normal one, and say so. Before finishing, with approval for any planted failure, show one failure taken from message to approved pull request, one ending in a report, a check with nothing new that opens no Intent, and one started by the schedule.

### Compose

- writing-skills
- generating-orchestration
- generating-dbt-model
- verifying
- shipping

### Ask first

- If unresolved, which pipelines and environments are picked up, and which are left out and why; how far back messages count; and whether an archived or deleted message, a failure that a later run recovered, or one already there at the first check still counts?
- If unresolved, how often the check runs, as each one costs money; how many Intents one check may open and what happens to the rest; what a check does while an earlier one still runs; and where one cause fails several pipelines, such as a parent and one it calls, which Intent proposes the fix?
- If unresolved, which states count as an open Intent, such as archived or waiting for an answer; and does a new failure go to it, to a new one or to none, also where the pipeline was renamed, or a fix was refused, or merged but not yet deployed, or the cause already reported to its owner?
- If unresolved, which user owns the Automation and gives the approvals; what counts as a clear approval; how that person learns that one is waiting; and what happens to an Intent, and its runs, when nobody answers or it stops with no report or pull request?
- If unresolved, which causes may the repository fix and how far may a fix reach, also in an item several pipelines share; who owns the others, such as access, capacity, source data or a business rule; and where is a report delivered?
- If unresolved, which inputs and data may a sandbox test use, may production data be copied there and for how long, and which result shows that the fix is right; and is a step that writes or sends outside the sandbox, such as an export, an email or an API call, replaced, left out or allowed?
- If unresolved, what error text, data values or code may be copied from a message or a run into an Intent, an approval request, a report or a pull request?
- If unresolved, which actions may a check and an opened Intent take with nobody watching; who changes that permission if the current setting refuses them; and who is told when a check fails or cannot read the Inbox?

### Guardrails

- Do not change code, push a branch or open a pull request before a clear approval of that change; silence, a timeout or an unclear answer is not approval.
- Let no check or opened Intent merge a pull request, deploy, or run, cancel or edit anything in production; and start no sandbox test while a step in it would still write there, or write or send anything else outside the sandbox without approval.
- Do not open a second Intent for a pipeline whose open Intent should take the run under the approved rule, act when the search for earlier Intents was cut short, or open a second pull request for a cause that already has one open.
- Do not open a pull request for a fix whose sandbox run failed, gave a wrong result or could not be made; checking the text of a change is not a test.
- Do not make a run pass by weakening or removing a check, test or contract, or dropping records that differ, unless its owner approved that exact change; never edit source data.
- Do not pick a value for a business decision that no documented rule settles; give the choices and what each one does.
- Do not say that a run's error or input was checked when it could not be read, and do not take the cause from the Inbox message alone.
- Do not close, delete or complete an Intent unless an approved rule says so, and never widen the user's unattended permissions or approval setting yourself; name what is needed and let the user decide.
- Never put credentials in the skill, an Intent or a pull request; put error text, code and data values there only as the approved rule allows.
- Do not plant a failure or start a run in production without the user's approval, and remove test pipelines when the user says so.

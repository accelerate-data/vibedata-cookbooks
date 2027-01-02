---
id: move-databricks-jobs-off-all-purpose-compute
title: Move scheduled Databricks jobs off all-purpose compute
trigger:
  - Production jobs still run on the cluster that people develop on, and are billed at its higher rate.
  - The all-purpose part of the Databricks bill keeps growing, and nobody knows which scheduled jobs are behind it.
  - A shared cluster has to stay on overnight only because scheduled jobs use it.
description: Find each scheduled Databricks job task that runs on all-purpose compute. Move each approved one to job or serverless compute, prove that its output is the same and that it met its deadline, and compare the full cost for the same period of work. A job defined in a repository goes to an Intent. What stays has an owner and a reason.
pitch: Find scheduled Databricks jobs on all-purpose compute, move them to job or serverless compute, and show the same output and the cost before and after.
job_category: maintain
area: data-platform
readiness: planned
surfaces:
  - doctor
output: action
function:
  - it-finops
domain_objects:
  - scheduled_job
  - job_run
  - schedule
  - compute_cost
  - follow_up
works_with:
  platforms:
    - databricks
qualifiers:
  - Needs an operator who can read and manage the jobs and query the Databricks job, compute and billing system tables.
  - Needs permission to run jobs on job or serverless compute; serverless also needs Unity Catalog.
  - A job defined in a repository, or one whose code must change, goes to an Intent.
  - Databricks does not record which job used an all-purpose cluster's cost, so the cost before is a labelled estimate.
  - Making a model cheaper to build is cut-compute-cost-of-costliest-models.
  - Changing when jobs run is retime-colliding-scheduled-jobs.
  - Changing or removing the all-purpose cluster itself is separate work.
  - Planned until a Vibedata release keeps Doctor Recipes out of Intents and its sign-in can read compute policies.
related:
  - cut-compute-cost-of-costliest-models
  - cost-attribution-by-model-job
  - keep-workloads-inside-capacity-budget
  - retime-colliding-scheduled-jobs
---

## Prompt

Move the scheduled jobs in <workspaces_in_scope> that run on all-purpose compute to job or serverless compute, with the same output. First change nothing: write one file with one row for each task of each scheduled job: the compute it is set to use, the compute its runs really used, what it reads and writes, where the job is defined, and what could not be read. Then ask every open question together. For each task on all-purpose compute, propose job or serverless compute with the exact settings and why, or an exception with an owner, reason and review date. Show what the task relies on from the old cluster, how its output will be compared, its deadline, its estimated cost before and after, and the way back. Wait for my approval of that list. Prove each job on the new compute as approved before its schedule uses it, change only its compute, and read the settings back. Hand a job that is defined in a repository, or that needs a code change, to an Intent with your findings. After the next scheduled runs and once their cost has landed, report for each job its compute, output check, finish time and cost before and after for the same period of work, and what is still open.

## Verified by

- One file has a row for each task of each scheduled job in scope, with its job and task identifiers, how it starts, the compute it is set to use and the compute its runs really used. A called job has its own rows. What was left out is named with the approved reason.
- The rows on all-purpose compute equal a list worked out separately from the platform's run and compute records for the approved period. A workspace, job or run that could not be read is listed as not checked, never as free of all-purpose compute.
- Runs that an outside tool starts on an all-purpose cluster without a saved job are listed with that tool, or named as not checked. They count as scheduled if the approved rule says so.
- Nothing changed or ran before the list was approved. Each task that was on all-purpose compute ends in one state: moved and proven, handed to an Intent, approved exception with owner, reason and review date, or open with its reason and who has it next.
- For each moved job, settings saved before and read after differ only in the approved compute, libraries, environment and platform-retry setting. Schedule, time zone, paused state, parameters, retry counts, alerts, permissions and run identity are the same. No retry was added without approval.
- For each moved job, a run recorded on the new compute gives the same output as the old compute on the same input, by the approved comparison. Outputs left out are named with the approved reason; each difference is listed and only approved ones pass. Equal row counts alone are not proof.
- The proving run left no extra, missing or doubled data in what readers use, and any test copy is kept or removed as approved.
- For each moved job, the first run its own schedule or trigger started after the change completed on the approved compute by its approved deadline, start-up included. A continuous job instead stays within its approved delay for the approved time. Until then the job is open.
- Cost before and after covers the same approved period of work and the same cost parts: Databricks units, and cloud machines where they are billed apart, at the approved prices. The estimate of a job's share of an all-purpose cluster shows its rule and is labelled as an estimate.
- The change in the old cluster's own cost is shown beside the jobs' new cost. A saving is claimed only on the two together. If the cluster stays on for other users, the report says that the old cost has not gone away.
- A job handed to an Intent has the job and task identifiers, the proposed compute, what it relies on, the comparison, the deadline and the cost before. It stays open until its deployed definition and a scheduled run show the new compute.
- The final report names every exception, handed-off, open and unchecked job. It says that a job no longer uses all-purpose compute only when a scheduled run after its change was read. Cost that has not landed is shown as pending, not as zero.

## Agent guidance

### Instructions

Read in current Databricks documentation what each task type can run on and what serverless lacks. Read lists to the end; build the file by script. Limit system tables to the workspaces in scope. Take each run's compute from the task run records, and which clusters are all-purpose from the cluster table. All-purpose billing rows name no job, so estimate a job's share from its run times and the cluster's cost. Check what each task's code takes from the old cluster: libraries, start-up scripts, Spark settings, runtime version, secrets, storage access, and data left by an earlier task. On serverless, also check languages, caching, streaming, time zone, stricter number and date rules, and automatic platform retries. A cluster assigned to one identity can run the job as that identity; check it. A bundle or Terraform resets its jobs at the next deployment; code in Git alone does not mean the job is defined there. Where both targets fit, prefer the one needing no code change. Before each change, save the full settings; stop if they differ from the approved list. Change it between runs and read it back: an update can succeed yet keep the old cluster; then send the full saved settings with only that change. Compare unscheduled copies on old and new compute, on the same input, each writing to its own approved test place. If the code names its target, change only that name in the copy. A one-time run takes its cluster inside the task; check in its record which compute it used.

### Compose

- capturing-requirements
- diagnosing
- verifying

### Ask first

- Which workspaces and jobs are in scope, and which starts count as scheduled: time, file or table arrival, continuous, called by another job, or started by an outside tool? Are paused and failing jobs included, and over which period are runs read?
- Which target is preferred, job or serverless compute, and what limits apply, such as allowed policies, machine sizes, regions, cost tags, network access and the serverless speed setting?
- How is each job proven: by copies that write to a test place (a changed copy of the code where it names its target), which place, data and identity, or by an approved run on its real targets? What may an extra run load, send or cost, and may test copies stay, where and for how long?
- What counts as the same output for each job: which tables, files or messages, which columns and precision, and which differences are accepted, such as load times, random values or row order?
- What is each job's deadline, or allowed delay and watch time if it runs continuously, when may it change, in which order, and what sends it back to its old compute, by whom? On serverless, may the platform add its own retries?
- For the cost, which period of work is compared, at list or contract price, how are cloud machine costs found, and how is a shared cluster's cost, idle time included, divided between jobs and people?
- Which tasks may stay on all-purpose compute, who owns each exception, why, and when is it reviewed? Who receives the jobs that go to an Intent?
- Do you approve this exact list, with its compute, proving runs and way back?

### Guardrails

- Never change a job, start a run or create a copy before the operator approves the exact list. Ask again if the list changes.
- Never edit a deployed job whose definition is in a repository. Hand it to an Intent, even when the platform allows the edit.
- Never change a job's code, schedule, parameters, permissions or run identity to make it work on the new compute. Report what it needs.
- Never run a job a second time on real targets unless its effect there was approved. Appends, sent messages and moved load markers cannot be assumed safe. After an unclear answer to a start request, read all recent runs, finished ones too, before sending it again.
- Never treat a run that succeeded, or a run on different input, as proof that the output is the same.
- Never compare Databricks units alone when one side also pays for cloud machines, or present an estimate as a billed amount.
- Never stop, resize or delete the all-purpose cluster. Report who else uses it and what keeps it on.
- Never enable, repair or start a paused or failing job unless that was approved.
- Never show or save a secret found in code, parameters or cluster settings. Record only where it is.
- Never treat a refused, partial or empty answer as proof that no job uses all-purpose compute.

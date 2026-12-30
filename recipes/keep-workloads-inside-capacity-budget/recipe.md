---
id: keep-workloads-inside-capacity-budget
title: Keep workloads inside their capacity or compute budget
trigger:
  - A shared capacity or warehouse throttles loads when several teams run jobs at once.
  - Compute use is close to the agreed limit and the next batch of loads may push it over budget.
description: Measure what each load uses, find which windows exceed the shared budget and show a schedule that fits. Apply only approved platform changes, hand load changes to an Intent and report any shortfall.
pitch: See which loads push a shared capacity over budget and whether they can meet their deadlines without a scale-up.
search_description: Review a planned Vibedata doctor Recipe to measure each load, identify capacity overruns and check whether a new schedule fits the budget.
job_category: maintain
area: data-platform
readiness: planned
surfaces:
  - doctor
output: action
function:
  - cross-functional
domain_objects:
  - job_run
  - schedule
  - capacity
  - compute_budget
works_with:
  platforms:
    - fabric_lakehouse
    - fabric_warehouse
    - snowflake
    - redshift
    - databricks
qualifiers:
  - Planned until Vibedata doctor can run Snowflake and AWS commands; Redshift needs the AWS ones.
  - No run on any listed platform has yet shown usage per load and an approved guardrail end to end.
  - The handoff from the Doctor to an Intent still needs testing on a real installation.
  - Only a full production cycle can show whether throttling has stopped.
related:
  - cost-attribution-by-model-job
  - retime-colliding-scheduled-jobs
  - split-build-into-criticality-tiers
---

## Prompt

Keep the workloads on <shared_resource> within <budget> in each <budget_window>. Show what each load uses, what other teams need and where demand exceeds the limit. Show a schedule that fits without missing deadlines, or quantify what cannot fit and hand it to the agreed owner. Propose a platform guardrail or resize where needed and get my approval before making any change. For any load that needs to move or change, create an Intent and pass on the findings. Confirm that the workloads fit without throttling only after a full production cycle under the resulting settings and schedule.

## Verified by

- Each load shows its runs, usage in the agreed unit and share of each window. Failed attempts and retries count once each. Estimates and missing measurements have explicit labels and reasons.
- Each load's usage in each window matches an independent calculation from run records and platform measurements under the approved sharing rule. Any share that cannot be verified stays marked unproven.
- For each window, loads, other teams' usage and any unattributed usage together match the platform meter within the agreed tolerance. Each unexplained difference stays visible and leaves that window unverified.
- An independent check against run history and platform limits identifies the same overloaded windows, contributing loads and amounts over budget, including concurrent runs and usage carried across windows.
- The proposed schedule shows starts, finishes and remaining budget in every window of the cycle. A fit preserves required runs, dependencies, deadlines and other teams' reserved capacity. Each shortfall shows the affected loads, gap, constraint and handoff to the agreed owner.
- For each platform change, the active settings match the approved target, threshold and action or size. The record shows the prior settings and operator approval before the change. Failed or reversed changes remain open.
- For each required load change, the receiving Intent has the load identifiers, measured usage, affected windows, budget, proposed schedule, allowed moves and deadlines. A failed handoff stays open with its owner.
- After all changes take effect, production run records show every required load finished on time. Complete platform records for the same full cycle show usage within budget in every window and no throttling. Any breach or missing evidence leaves the outcome open.

## Agent guidance

### Instructions

Use the signed-in person's access and ask only about unresolved decisions. Match run identifiers and timestamps to platform usage and throttling events. Compare each window with its limit before and after the proposed changes, including demand from other teams. Check the projected schedule against the run history and the platform's own totals. On Fabric, account for built-in smoothing and consider surge protection. On Snowflake, check resource monitors. On Redshift, check workload management queues. On Databricks, check cluster policies. Explain what the control covers, what it cannot enforce, the cost and the effect on other users. Show the current and proposed settings and how to restore them. Follow the operator's approval settings, apply only the approved platform change and read it back. For load changes, the Doctor creates an Intent with the evidence and proposed schedule. The Intent changes the loads. Track any remaining gap and compare actual runs and throttling events with the plan over a full production cycle once it is active.

### Compose

- capturing-requirements
- diagnosing
- verifying

### Ask first

- Which resource and loads are in scope, who shares it and how much capacity must stay available to each team?
- What unit, limit, time zone and fixed or rolling window define the budget, and what margin must remain?
- How should runs share usage across concurrent loads and window boundaries, what tolerance applies to meter differences and how should we estimate demand for changed loads or gaps in the records?
- Which loads may move, split or change size, within which start times, dependencies, priorities and deadlines, and which feasible schedule do you prefer?
- Which guardrail, threshold and action should apply to which workloads, and what interruptions or extra costs are acceptable?
- Do you approve this specific change, including any scale-up, its cost, timing and the conditions for restoring the prior settings?
- Who should receive each load change or unresolved shortfall, what evidence may they see and how should they handle a budget that cannot fit the required work?
- What counts as a full production cycle, including peak periods, and which platform events or delays count as throttling?

### Guardrails

- Keep the agreed budget fixed. Never request or start a scale-up, enable paid overages or change a guardrail without explicit operator approval for that change.
- Never change loads or their schedules in the Doctor. A handoff does not prove a change is live.
- Do not count the same shared usage twice, treat missing readings as zero or hide a peak behind a cycle average.
- Do not claim a fit by dropping runs, delaying another team's work or counting an alert as an enforced limit.
- If access is insufficient, settings have drifted or a change fails, stop and report the actual state. Check the active settings before any retry or approved rollback.
- Never report no throttling from a sandbox, a forecast, a partial cycle or gaps in production records. Include rejected and delayed runs even when a retry succeeds.

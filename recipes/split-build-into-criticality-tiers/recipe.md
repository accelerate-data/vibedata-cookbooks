---
id: split-build-into-criticality-tiers
title: Split one monolithic build into criticality tiers, each with its own schedule and response route
trigger:
  - One scheduled build runs the whole project, so a failure in a rarely read model fails the run that feeds the morning reports.
  - Every failure pages the same people at the same urgency, whether it breaks an executive report or a weekly backlog table, and alerts are ignored.
  - The critical outputs cannot be refreshed earlier or more often without rebuilding everything else with them.
description: Split one scheduled build into approved criticality tiers derived from lineage, each with its own schedule, failure handling and response route, show that a failure in a lower tier leaves higher tiers on schedule and that lower tiers handle a higher-tier failure as approved, stopping at a pull request.
pitch: Split one all-or-nothing build into tiers, so a broken backlog table no longer stops or pages for the morning reports.
search_title: Schedule pipeline jobs by criticality
search_description: Group jobs by deadline and response needs. Give each group a schedule so a backlog failure leaves the morning reports running.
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
  - scheduled_job
  - schedule
  - build_tier
  - alert_route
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
  - Needs the existing build's definition and the project's lineage, both owned by the repository.
  - Needs a scheduler, or committed schedule declarations, that can express each tier's own time and order.
  - Commits each tier's response route as configuration; connecting a real pager or ticket system is the owner's.
  - Stops at a pull request; enabling the tiers and retiring the single build stay with the owner.
  - Fixing a model that fails belongs to fix-failed-dbt-run; this Recipe only contains where its failure reaches.
  - Starting after the load or a higher tier is in scope; other readiness gates belong to readiness-gated-orchestration.
  - Re-timing jobs whose runs collide belongs to retime-colliding-scheduled-jobs; this Recipe splits by criticality.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - readiness-gated-orchestration
  - fix-failed-dbt-run
  - retime-colliding-scheduled-jobs
  - cross-platform-scheduled-job
  - source-freshness-sla
evidence:
  features:
    - diagnosing
    - verifying
    - shipping
  evals: []
---

## Prompt

Split the scheduled build <build_name>, which today runs <build_scope> in one run, into criticality tiers so that <critical_outputs> and everything they are built from refresh on their own schedule and no lower-tier failure can stop or delay them, bar approved exceptions. Place every node the build runs (models, seeds, snapshots, tests) in one tier, bar approved exceptions, by the approved tier rule on lineage, so no model, seed or snapshot reads what only a lower tier builds, and give each tier its approved schedule, order relative to the load and the other tiers, failure handling, response route and service level, with tests that hold back a node, cadence-sensitive nodes, run-level hooks and non-dbt steps changed only as approved. Show, without touching production, that a failure in a lower tier leaves each higher tier running on schedule, that a higher-tier failure is routed and its lower-tier dependents treated as approved, that no tier's ordinary run adds a failure, and list what must happen before the tiers are enabled. Where approved, open a pull request with the tiers, their schedules, routes and proof; do not enable the tiers, change the existing build or page anyone.

## Verified by

- Every node the existing build runs is in exactly one tier, or is listed as left out or repeated with its approved reason; tier counts, less repeats and plus left-out nodes, equal the build's node count, and each node's tier equals an independent derivation from lineage under the approved tier rule.
- No model, seed or snapshot in a tier reads what only a lower tier builds, including reads lineage does not declare, such as a source a model or hook writes; each shared node sits in the tier the approved shared-input rule names, so on an ordinary day every tier's inputs exist before it runs.
- Every test of the existing build, including tests on sources, freshness checks and tests spanning tiers, runs in the tier or tiers the approved rule names, or is listed as left out as approved; a test that held back a node still runs before it and holds it back unless approved otherwise.
- Each tier's committed schedule, read under its scheduler's documented rules, gives the approved start order and the approved firing instants, or start on another run's finish, in the approved time zone on ordinary and clock-change days; live firing stays unproven unless a run shows it.
- Bar an approved cross-tier test placed in a higher tier, a failure injected in a lower tier leaves every higher tier's run on its approved schedule with the same result as without it, and is reported on the lower tier's approved route, naming the failing node, with no higher tier reporting it.
- A failure in a higher tier is reported on its approved route with its failing nodes; each lower tier handles every node that depends on a higher-tier node that failed, was skipped or has no result as approved, such as skipping it and naming it, never building it unflagged.
- A failure inside a tier is contained to that tier as approved, such as the rest of the tier continuing and only the failed node's dependents skipping; a failed load is handled by each tier as approved, and skipped nodes are rebuilt as approved and stay named until then.
- A tier not finished, or never started, by its approved ready-by time is recorded as late where a run can observe it, and reported on its route if approved; lower tiers wait, start or give up as approved, never ahead of an unfinished higher tier unless approved; overlaps follow the approved rule.
- A tier run, or approved rebuild, is reported successful only when it built every node due, less those skipped, or known to fail before the split, and named as approved; a selection matching no nodes, or nodes outside the tier, fails; on an ordinary day no tier fails where the existing build did not.
- No model's logic changes; each node whose result depends on how often it runs, each run-level hook and each non-dbt step of the build, such as its load or a report refresh, keeps its place, cadence and scope or changes only as approved, with any step left out or history lost named.
- Each tier's committed route names its approved receiver and service level; each failure emits an event naming the tier, route, failing nodes and the dependents it cost, with no live connection committed; delivery to a real pager, ticket system or digest stays unproven unless a run delivers it.
- Everything authored is committed and, where approved, a pull request opens listing the steps before enabling, such as how the tiers and existing build never both run; the existing build stays until the owner enables the tiers; production on-schedule behaviour stays unproven until a cycle shows it.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and approved requirements. Read the existing build as it runs, not as documented: what it selects, what it loads first, which tests hold back which nodes, which hooks run around it, and what happens today when one node fails. Find the reads lineage does not declare, such as a source that a model or hook of this project writes, and the nodes whose result depends on when or how often they run, such as snapshots and incremental models. Settle what is still open about tiers, schedules, order, failure handling and routes before changing anything. Derive tier membership from lineage, from the outputs each tier must protect, so a new model lands in the right tier without being placed by hand, and count models, seeds, snapshots and tests separately. Before trusting any selection, check the nodes a tier run actually built against the nodes the tier holds. Prove behaviour in a sandbox by injecting failures into named nodes of each tier and restoring them, by running each tier whole on an ordinary day, and by simulating a late higher tier, and record each scenario's expected outcome before running it. Leave model logic alone.

### Compose

- diagnosing
- generating-orchestration
- evaluating-orchestration
- running-orchestration-in-sandbox
- verifying
- shipping

### Ask first

- Which build is split, how many tiers, and which outputs define each tier (named reports, freshness or revenue impact, or an owner's list); where does an output no rule names go, and may any node or check be left out of every tier or run in more than one?
- Where does a node that several tiers read go (the highest tier that reads it, or a shared base tier built first); where do tests on sources, freshness checks and tests spanning tiers run, and must a test that held back a node still run before it?
- What is each tier's schedule, time zone and ready-by time; does it start on its own clock or after the load and higher tiers finish, waiting how long if one is late or never runs; if a tier, or a job on the same nodes, still runs when a run is due, what happens; may a lower tier delay a higher one?
- Which nodes change result if run less or more often or at another time (snapshots, append-only incrementals, run-date models); which run-level hooks (grants, audits, state saves) or non-dbt steps (the load, a report refresh) assume the whole build; where does each run, and may it change?
- When a higher-tier node fails, is skipped or has no result, does a lower tier skip and name its dependents, build them on the last good input with a flag, or fail whole; which higher-tier run decides; and after a fixed rerun, are skipped dependents rebuilt then or on their next schedule?
- What is each tier's response route and service level, such as paging on-call with an acknowledgement and fix-by time, a ticket for the next business day, or a weekly digest, and who receives it; does a run that is late or never starts go there too, or is it only recorded as late?
- When a node fails inside a tier, does the rest continue or the tier stop, is it retried, and when the upstream load fails, which tiers stop or skip what depends on it, and on which route; how are nodes that already fail today treated?
- Where may failures be injected and the proof run, and what data may that sandbox hold?

### Guardrails

- Do not choose the tiers, the outputs that define them, schedules, start order, failure handling, cross-tier handling or response routes without approval.
- Do not change a model's logic, rename a model or remove an existing tag or selector to make tiers fit; tiering adds selection, schedules and routes, plus only approved changes to cadence, hook scope, test placement or non-dbt steps.
- Do not leave a node or test out of every tier, or put it in two, unless approved and listed with its reason; do not move a test that held back a node to run after it without approval.
- Do not let a lower tier build on a higher-tier input that failed, was skipped or has no result in the run the approved rule counts without the approved flag, or start ahead of an unfinished higher tier unless approved.
- Do not change the cadence of a node whose result depends on it, or run a hook that assumes the whole project after a partial run, without approval.
- Do not report a tier run as successful from its exit status alone when the nodes it built differ from the nodes its tier holds.
- Do not inject failures outside the approved sandbox, and restore every injected break before anything is committed.
- Do not enable the tier schedules, disable or edit the existing build, connect a live alert route or page anyone; the pull request is the stop-line.
- Do not claim production on-schedule behaviour or alert delivery from a sandbox proof.

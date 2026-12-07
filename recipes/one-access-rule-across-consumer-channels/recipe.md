---
id: one-access-rule-across-consumer-channels
title: Declare one access rule, render it to each consumer channel and fail any readable channel that departs from it
trigger:
  - The same people read one data product through a report, an application and an agent, and each channel's access is set up separately.
  - A change to one channel, or to the warehouse table's row security, leaves another channel showing rows or columns the rule withholds.
  - A reviewer asks for one place that says who sees what, and proof that every channel obeys it.
description: Declare once, per role, which rows and columns it may see; render each consuming channel's rule from it, such as the views an application and an agent read and the semantic model's roles; read the warehouse and each channel that can be read as a role, and fail naming the channel and role when one differs from the declaration.
pitch: Write the access rule once and fail any readable channel that shows a role different rows or columns.
job_category: build
area: governance-cost
readiness: planned
function:
  - cross-functional
domain_objects:
  - access_declaration
  - access_channel
  - access_role
  - row_security_policy
  - audience_reading
works_with:
  platforms:
    - fabric_warehouse
    - fabric_lakehouse
    - redshift
    - databricks
  tools:
    - sql
qualifiers:
  - Needs a way to read each channel as each role, such as impersonating the role or a test sign-in per consumer.
  - Needs row security already on the warehouse table; it is compared with the declaration, changed only if approved.
  - Needs the entitlements the rule rests on to exist; keeping them current is a separate Recipe.
  - A semantic model is read as a role where a test sign-in exists; else it is written and reported as approved.
  - Access listing, past-reading gates, tag-bound policies and masking by kind of data are separate Recipes.
  - DuckDB and MotherDuck have no row security, so they are excluded.
  - Only SQL reads are covered; OneLake, Spark, datashare, file and Direct Lake reads are not.
  - Planned until Studio can read as a role and deploy semantic-model roles; no listed platform is assessed yet.
related:
  - pii-classification-and-masking
evidence:
  features:
    - capturing-requirements
    - designing
    - planning
    - executing-the-plan
    - verifying
  evals: []
---

## Prompt

Declare once, for each role in <roles>, the rows it may see, using <entitlement_source>, and the columns it may see, for <secured_relation>. Render from that declaration, where it can be expressed, the rule of each consuming channel in <channels>, such as the view an application reads, the view an agent reads and the semantic model's roles, so none states a rule of its own. Deliver the declaration, the channel artifacts it renders, and a check that reads the warehouse relation and each readable channel as each role and fails, naming the channel and the role, when any shows rows or columns different from the declaration, and that reports a channel it cannot read as failed or unproven as approved and never as passed. Show the check passing when every channel is in step and failing on each kind of drift the approved rule counts. Where reading as a role is approved, read each readable channel as each role; otherwise compare the artifacts and catalog with the declaration and report effective access with the approved disposition (failed or unproven). Applying artifacts or changing any existing grant or policy follows approval.

## Verified by

- The rule is written once, naming each role's rows and columns; no channel artifact states a rule of its own, and a hand edit to a rendered artifact is detected and names the artifact.
- Each readable channel is read as each approved role, by a recorded identity, never as the login that runs the check unless a session is observed as that role, and the output shows the identity, data source and time; a reading older than the approved limit or from another data source fails.
- For each role and readable channel the check compares rows reached by the approved scope rule, rows with no key as their own group, and columns exposed; any difference the approved sameness rule counts fails, in the directions it counts, naming channel and role.
- A channel is judged against the declaration, never against another channel: two channels that agree with each other but not with the declaration fail.
- A column withheld from a role gives it no clear value in any readable channel and no route to the clear value on the warehouse relation, showing the approved treatment; a role that reaches no rows has its column list compared, and whether a value is withheld is reported unproven.
- The warehouse's own row policy is compared with the declaration too, so a policy admitting a different scope fails even when every other channel agrees with the declaration.
- A grant with an end date admits nothing on any readable channel once the approved date and lag have passed, graded on the approved date; a channel still admitting it then fails naming channel and role.
- A channel absent, unreadable or not runnable as a role, including a semantic model with no route to read it as a role, is reported failed or unproven as approved, never passed; a truncated or malformed reading is unjudgeable and never counts as no difference.
- A channel that cannot be read as a role is compared as a written artifact with the declaration and shown beside its approved disposition (failed or unproven), never proven or passed, unless read as the role with identity, source and time recorded.
- The check passes on an in-step set of readings and fails on each drift kind the approved rule counts, naming only the differing channel and role: scope moved, an exposed withheld column, the policy diverging; an unreadable channel follows the approved disposition.
- Each role's expected reading equals values derived independently from the entitlements and the platform catalog, not from the check's own output.
- The outcome states the channels, roles and read paths it could not cover, including that a widening in a channel whose access another channel bounds cannot show.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and approved requirements, and resolve only the semantics they leave open. Derive each role's expected reading independently from the entitlements and catalog before the check exists. Write the rule once and render every channel artifact from it, with a check that refuses a hand-edited artifact. Read each channel through the platform's own way of acting as the role, record the identity, data source and time of each reading, and make a channel that cannot be read visible. Prove the check passes on an in-step reading and fails on each drift kind using readings kept where approved. State every limit where the evidence stops and change no existing grant or policy except as approved.

### Compose

- capturing-requirements
- designing
- verifying

### Ask first

- If unresolved, which roles are tested and what each should reach, including one with no entitlement and one that gets past row security; which role reaches rows with no scope key; what a column or principal the declaration omits may see?
- If unresolved, which channels are in scope, such as the warehouse table, an application view, an agent view, a semantic model or an export, which relations, and what governs tables a channel reaches by join; which are only written, not read?
- If unresolved, which columns each role may see, and whether a withheld column is hidden, shown empty or masked in each channel?
- If unresolved, what counts as the same, such as the scope key, exact rows or counts, growth within reach, narrowing and widening; how several roles, groups or keys combine?
- If unresolved, which identity reads each channel, who runs the readings, where its credential is held, may they touch the live system; does each channel run as the end user or a shared service identity that may bypass row security?
- If unresolved, how old may a reading be, how long may a channel lag after a change, which date, time zone and inclusivity grade a grant, and is an unreadable channel failed or unproven?
- If unresolved, where may readings and the declaration be kept, for how long, and may they be committed, given they record who reaches which rows?
- If unresolved, what approves a change to the declaration and who, may the rendered artifacts be applied to the live system, and may an existing grant or policy, including the warehouse policy, change?

### Guardrails

- Do not state a channel's rule beside the declaration; every channel artifact is rendered from it, and a hand edit to one is a failure, not a fix.
- Do not take a privileged login's own view as any role's reading; observe a session as that role, and do not read an unavailable, truncated or stale reading as no difference.
- Do not alter, enable or disable any role, grant or policy except a change that is approved; the check only reports.
- Do not keep a privileged login's credential or connection string in the repository, or in a pipeline other than an approved secret store.
- Do not leave an impersonation or a session in effect after a reading, and show it was undone where one was used.
- Do not let a row count decide a verdict unless the approved rule says so; a count is evidence beside the scope.
- Do not commit a reading, extract or declaration that names who reaches which rows unless it is approved.

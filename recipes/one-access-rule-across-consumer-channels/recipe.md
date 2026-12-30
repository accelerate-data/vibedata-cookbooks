---
id: one-access-rule-across-consumer-channels
title: Declare one access rule, render it to each consumer channel and fail any readable channel that departs from it
trigger:
  - The same people read one data product through a report, an application and an agent, and each channel's access is set up separately.
  - A change to one channel, or to the warehouse table's row security, leaves another channel showing rows or columns the rule withholds.
  - A reviewer asks for one place that says who sees what, and proof that every channel obeys it.
description: Declare once, per role, which rows and columns it may see; render each consuming channel's rule from it, such as the views an application and an agent read and the semantic model's roles; read the warehouse and each channel that can be read as a role, and fail naming the channel and role when one differs from the declaration.
pitch: Write the access rule once and fail any readable channel that shows a role different rows or columns.
search_title: Enforce one access rule across every channel
search_description: Declare once which rows and columns each role may see, render it to each consuming channel, and fail any channel that shows a role something else.
job_category: build
area: governance-cost
readiness: planned
surfaces:
  - intent
output: action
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
  - Access listing, past-reading gates, tag-bound policies, column policy by audience and PII masking are separate Recipes.
  - DuckDB and MotherDuck have no row security, so they are excluded.
  - Only reads through a channel's own query path as a role are covered; OneLake, Spark, datashare and file reads are not.
  - Planned until Vibedata can read as a role and deploy semantic-model roles; no listed platform is assessed yet.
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

Declare once, for each role in <roles>, the rows it may see, using <entitlement_source>, and the columns it may see, for <secured_relations>. Render from that declaration, where it can be expressed, the rule of each consuming channel in <channels>, such as the view an application reads, the view an agent reads and the semantic model's roles, so none states a rule of its own. Deliver the declaration, the channel artifacts it renders, and a check that reads the warehouse relation and each readable channel as each role and fails, naming the channel and the role, when any shows rows or columns different from the declaration, and that reports a channel it cannot read as failed or unproven as approved and never as passed. Show the check passing when every channel is in step and failing on each kind of drift the approved rule counts, on readings or a copy as approved. Where reading as a role is approved, read each readable channel as each role; otherwise compare the artifacts and catalog with the declaration and report effective access with the approved disposition (failed or unproven). Applying artifacts or changing any existing grant or policy follows approval.

## Verified by

- The rule is written once, naming each role's rows and columns; a channel artifact states no rule of its own, a hand edit to one is detected naming it, and a channel the rule cannot be rendered to is named and still judged against the declaration.
- Each readable channel is read as each approved role, by a recorded identity, never as the login that runs the check unless a session is observed as that role, and the output shows the identity, data source and time; a reading older than the approved limit or from another data source fails.
- For each role and readable channel the check compares rows reached by the approved scope rule, where a scope key applies, rows with no key as their own group, and columns exposed; any difference the approved sameness rule counts fails, in the directions it counts, naming channel and role.
- A channel, including the warehouse's own row policy, is judged against the declaration, never another channel: two channels agreeing with each other but not the declaration fail, and a policy admitting a different scope fails even when every other channel agrees.
- A column withheld from a role shows it only the approved treatment in every readable channel, and the warehouse relation gives it no route to a clear value the approved recoverability rule forbids, else it fails naming channel, role and column; a role with no rows has it reported unproven.
- An entitlement with an end date admits nothing through that entitlement on any readable channel once the approved date and lag have passed, graded on the approved date; a channel still admitting it then fails naming channel and role.
- A channel absent, unreadable or not runnable as a role is compared as a written artifact and reported failed or unproven as approved, never proven or passed, unless read as the role with identity, source and time recorded; a truncated or malformed reading never counts as no difference.
- On approved readings or an approved copy, never counted as a live verdict, the check passes when in step and fails on each drift kind the approved rule counts, naming only the differing channel and role; with none approved the demonstration is synthetic and proves nothing for a platform.
- Each role's expected reading is derived independently by applying the declaration to the entitlements and the relation's own data, never from a channel's artifact, the platform's policy or grants, or the check's own output.
- A channel that serves a role through another identity, such as a shared service identity, is read through that identity with the role's context, or reported failed or unproven as approved; a reading impersonating the role never stands in for it.
- A principal in several roles or groups reads, in every readable channel, what the approved combining rule gives it; a channel that combines them otherwise, such as intersecting filters meant as a union, fails naming channel, role set and principal.
- Each identity that passes the rule is an approved bypass or a finding. The outcome states the channels, roles and read paths it could not cover, including that a widening in a channel whose access another channel bounds cannot show.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and approved requirements, and resolve only the semantics they leave open. Derive each role's expected reading from the declaration, the entitlements and the relation's data, never from any channel's artifact or policy, before the check exists. Write the rule once and render every channel artifact from it, with a check that refuses a hand-edited artifact. Read each channel through the platform's own way of acting as the role, record the identity, data source and time of each reading, and make a channel that cannot be read visible. Prove the check passes on an in-step reading and fails on each drift kind using readings kept where approved. State every limit where the evidence stops and change no existing grant or policy except as approved.

### Compose

- capturing-requirements
- designing
- planning
- executing-the-plan
- verifying

### Ask first

- If unresolved, which roles are tested and what each should reach, including one with no entitlement and one that gets past row security; which role reaches rows with no scope key; what a column or principal the declaration omits may see (never visible by default)?
- If unresolved, which channels are in scope, such as the warehouse table, an application view, an agent view or a semantic model, which relations, and what governs tables a channel reaches by join; which are only written, not read?
- If unresolved, which columns each role may see, whether a withheld column is hidden, shown empty or masked in each channel, and must its clear value be unrecoverable by any query (filter, join, count), or is masking what is displayed enough?
- If unresolved, what counts as the same, such as the scope key, exact rows or counts, growth within reach, narrowing and widening; how several roles, groups or keys combine?
- If unresolved, which identity reads each channel, who runs the readings, where its credential is held, may they touch the live system; does each channel run as the end user or a shared service identity that may bypass row security?
- If unresolved, how old may a reading be, how long may a channel lag after a change, which date, time zone and inclusivity grade a grant, and is an unreadable channel failed or unproven?
- If unresolved, which identities pass the rule (owners, administrators, owner-rights views, service identities) as an approved bypass or a finding, and where may drift be demonstrated: the live system, an approved copy or only a labelled synthetic reading?
- If unresolved, where may readings and the declaration be kept, for how long and may they be committed; what approves a change to the declaration and who; may artifacts be applied; may an existing grant or policy, including the warehouse policy, change?

### Guardrails

- Do not state a channel's rule beside the declaration; every channel artifact is rendered from it, and a hand edit to one is a failure, not a fix.
- Do not take a privileged login's own view as any role's reading; observe a session as that role, and do not read an unavailable, truncated or stale reading as no difference.
- Do not alter, enable or disable any role, grant or policy except a change that is approved; the check only reports.
- Do not keep a privileged login's credential or connection string in the repository, or in a pipeline other than an approved secret store.
- Do not leave an impersonation or a session in effect after a reading, and show it was undone where one was used.
- Do not let a row count decide a verdict unless the approved rule says so; a count is evidence beside the scope.
- Do not choose the roles, channels, rows, columns or treatment a role gets without approval; recommending one is fine.
- Do not commit a reading, extract or declaration that names who reaches which rows unless it is approved.

---
id: access-regression-gate
title: Gate each change on what every test role can see, failing it when what a role reads moves without approval
trigger:
  - A rebuild, rename or new join could drop a row-security policy or widen a role's view while every existing test still passes.
  - A change to a model, policy, grant or role needs proof that each audience still reads what was last approved.
  - Reviewers approve changes to a secured table but have no check that shows what each role actually reads before and after.
description: Capture what each approved test role reads from the approved scope of relations, the changed ones and what reads them or an approved list, as the platform answers for that role, with the policies, grants and role memberships behind it; compare it with the approved reading and fail the change when anything the approved rule counts moves without approval; access is left unchanged.
pitch: Fail a change that changes what a role can see without approval, before a reviewer has to spot it.
search_title: Fail a change that moves what a role can see
search_description: Capture what each test role reads, compare it with the approved reading, and fail any change that moves what a role can see without approval.
job_category: maintain
area: governance-cost
readiness: planned
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - access_regression_gate
  - access_role
  - audience_reading
  - access_baseline
  - row_security_policy
  - access_difference
works_with:
  platforms:
    - fabric_warehouse
    - fabric_lakehouse
    - redshift
    - databricks
  tools:
    - sql
qualifiers:
  - Needs a way to read as each test role, such as impersonating it or signing in as a test principal.
  - Needs the platform's access catalog readable, including policies, predicates, masks, grants, role members, columns.
  - Needs row security or an equivalent already in place; the gate checks access and never creates it.
  - Drift against declared access, and one access rule across channels, are separate outcomes.
  - Listing who can see what, and why, is a separate access-review Recipe; this one compares readings.
  - Correcting access that the gate finds is outside this Recipe.
  - On Fabric only SQL connection reads are covered; OneLake, shortcut and Spark reads are not.
  - DuckDB and MotherDuck have no row security, so they are excluded.
  - Planned until Vibedata can read as each test role on a listed platform end to end.
  - No listed platform is assessed end to end yet.
related:
  - pii-classification-and-masking
  - prove-dbt-change-safe
evidence:
  features:
    - capturing-requirements
    - designing
    - verifying
  evals: []
---

## Prompt

For each change to <changed_relations> or to the policies, grants or roles over them, capture what each role in <test_roles> reads from them and from the other relations in the approved scope, as the platform answers for that role, with the policies, predicates, grants and role members behind it, and compare it with the approved reading in <approved_baseline> where one exists. Deliver the check bound where approved, a comparison that fails the change with one line per difference, where keeping is approved the capture and the approved baseline written from the platform's own answers, and a demonstration that the gate fails on a change that drops a policy and passes on one that does not touch access. Access is left unchanged.

## Verified by

- Each approved role has, per relation in scope, a reading taken as that role, shown acting as it, on the change under review once its access changes took effect: rows it reaches, columns it can select and masks, or a denial as no access; one not taken is unavailable with the platform's reason.
- A role or relation that is unavailable or missing from the capture fails the gate naming it, unless an approved exception lists it unproven, which is never read as no change; a truncated, stale or malformed capture fails the gate as unjudgeable, with the reason, and lists no differences.
- The approved baseline holds each role's reach and columns per relation with the policies, predicates, masks, grants, role members and column types, taken from the platform's answers, and only an approved change edits it; where none may be kept, the gate says it has no comparison and passes nothing.
- A dropped or disabled row-security policy fails unless approved or the approved rule counts no movement from it, naming the policy and each role whose reach moved, approved and current side by side; a role it never affected is not named.
- A change that does not touch access, with every reading taken and baselined, passes under the approved rule on what counts as a movement and says so, including data that changed within each role's reach where that rule lets it pass.
- Every movement the approved rule counts, whether rows reached, columns, masks, policy, grant, role member or column type, fails unless approved, in each approved direction, one line per difference with role, relation, what moved, approved and current value.
- Except for the first capture, which is shown beside what each role should read and becomes the baseline once approved, a role or relation with no approved baseline fails as unbaselined, naming it; a rename is judged against the approved mapping from its old name.
- Where reach is judged by an approved scope key, rows it leaves null or unmatched are reported as their own group, and a role gaining or losing them is judged under the approved rule, never invisible.
- The expected reading of each role and the outcome of each demonstration equal values derived independently from the catalog, policy definitions and entitlement data, not the gate's own output; a reading that depends on session values beyond the role's identity, or unread data, is marked unproven.
- The policy-dropped reading is taken with the policy off, as approved, and its state after equals before with nothing left in effect, shown; a change touching no access is shown passing; with none approved, a labelled synthetic reading is unproven for the platform.
- The check runs at the approved binding point; a change to a policy, grant or role member brings the relations it reaches into scope as the approved scope rule says, naming any left out as unverified; a change that produces no capture follows the approved disposition and is never read as no change.
- The deliverable states what the gate cannot cover: a change that commits no capture, a role outside the approved list unless approved as a finding, routes through procedures or owner-rights objects unless in scope, and the right the capture needs.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, relations and approved requirements, and resolve only the semantics they leave open. Derive each role's expected reading independently from the catalog, policy definitions and entitlement data before writing the capture. Read each role's view through the platform's own way of acting as that role, on the change under review once its access changes take effect, with each relation's catalog facts beside it, and make a role that cannot be read visible. Where an approved location keeps them, write the baseline from the first real capture there once approved and compare every later capture with it. Prove the gate fails on a policy-dropped reading and passes on an access-neutral one, using readings kept where approved, and show any policy is unchanged after a demonstration. State every limit where the evidence stops and change no access.

### Compose

- capturing-requirements
- designing
- verifying

### Ask first

- If unresolved, which roles are tested, such as roles, test principals or resolved people, with inherited membership as the platform resolves it; is one with no entitlement and one that gets past row security included, what should each read, and is a role outside the list ignored or a finding?
- If unresolved, which relations does each run read, such as the changed ones with everything that reads them or a fixed list, how does the gate learn what a change touches, how is a rename mapped from the old name, and are procedures and owner-rights views in scope?
- If unresolved, what counts as a movement, such as the scope of rows a role reaches and the key that defines it, exact rows, counts, columns or masks; does data growth within reach pass, do narrowing and widening both fail, and how is a movement the change did not cause treated?
- If unresolved, what approves a movement and who approves it, such as an edit to the baseline in the reviewed change or a separate sign-off; how long does it last, how is the first baseline taken, and may a role or relation that cannot be read be listed unproven as an approved exception?
- If unresolved, how does the run act as each role, who runs it, who grants the right to do so and where its credential is held, such as an operator on a privileged connection, a pipeline login or a sandbox copy, and may it touch the live system?
- If unresolved, may a policy be switched off to demonstrate the gate, on the live system or an approved copy, who approves it, and if not, is the demonstration shown only on a synthetic reading?
- If unresolved, where may captures and the baseline be kept, for how long, and may they be committed, given they record who reaches which rows?
- If unresolved, where does the gate bind, such as every pull request, a deployment step or a schedule, what happens to a change that commits no capture, and how is a capture shown to be taken on the change it judges?

### Guardrails

- Do not grant, revoke, alter, enable or disable any role, grant or policy, except in a demonstration that is approved and reversible; the gate only reports.
- Do not read an unavailable role, a missing record or a truncated or stale capture as no change, and do not report differences from a capture that cannot be judged.
- Do not write the approved reading from declared rules or entitlement data, and do not take a privileged login's own view as any role's reading; each comes from the platform's answer for that role.
- Do not keep a privileged login's credential or connection string in the repository, or in a pipeline unless an approved secret store holds it.
- Do not leave an impersonation, a session or a policy change in effect after a capture or demonstration, and show that it was undone.
- Do not let a row count decide the verdict unless the approved rule says so; a count is evidence beside the scope.
- Do not commit a capture, baseline or extract that names who reaches which rows unless it is approved.

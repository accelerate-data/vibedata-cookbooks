---
id: row-security-from-entitlement-table
title: Build row-level security from an entitlement table, write the policy as code and check each test person's rows
trigger:
  - A table must show each person or team only its own rows, such as by region or business unit, and no table says who may see what.
  - Row filters are written against a person's name or email, with the rules spread across the code.
  - A reviewer asks, for each test person, which rows the rule lets them read and which it keeps from them, and whether someone not listed reads nothing.
description: Hold a table of who may read which rows of a secured relation, write the platform's own row policy to read it as reviewable code and, where applying is approved, show per test identity the rows read and not read, with a person holding no entitlement or approved bypass reading nothing.
pitch: Drive row-level security from an entitlement table, write the policy as code and, where applying is approved, show what each test person reads.
search_title: Row-level security from an entitlement table
search_description: Write the platform's row policy as code that reads your entitlement table, and show the rows each test person reads. No entitlement means no rows.
job_category: build
area: governance-cost
readiness: planned
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - entitlement_table
  - group_membership
  - row_security_policy
  - secured_relation
  - test_identity
  - access_role
works_with:
  platforms:
    - fabric_warehouse
    - redshift
    - databricks
  tools:
    - sql
qualifiers:
  - Needs a secured relation with an entity column, such as region or business unit, that grants can name.
  - Needs identities the platform can tell apart, groups it can resolve, and a way to read as each test identity.
  - Applying the policy and querying as each test identity need a live warehouse and approval to change access.
  - DuckDB and MotherDuck have no identities or row policies; the Fabric Lakehouse SQL endpoint does not govern OneLake.
  - With no write control, inserts and updates that move a row outside a person's rows stay open; the result says so.
  - Aggregates, error messages and statistics can still hint at withheld rows; the result names routes not attempted.
  - Grants name a flat entity; hierarchies, HR upkeep, column or tag policies, channel parity and gating are separate.
  - Planned, as Vibedata cannot yet write or apply row policies or query as each identity; no listed platform is assessed.
related:
  - pii-classification-and-masking
evidence:
  features:
    - capturing-requirements
    - designing
    - verifying
  evals: []
---

## Prompt

For <secured_relations>, hold a table of who may read which rows (named by <entitlement_grain>, for each person and group in <identities>), write the platform's own row policy to read it as code a reviewer can read and change, and show for <test_identities> the rows each reads and does not read, as approved. A person with no entitlement or approved bypass reads no row, and access never comes from a missing value. Query as each test identity where applying is approved, with each reading otherwise reported unproven. State what the evidence cannot prove, including whether writes are stopped.

## Verified by

- Each person's and group's reach is held in a readable entitlement table, and membership in a table or the approved directory, stated once; the policy's predicate reads them and names no person or entity, and any grant rows the policy script carries agree with them both ways, a difference named.
- Where applying is approved, a query as each test identity shows its rows read equal the rows its grants reach under the approved rules, derived independently; otherwise that reach is derived and reported unproven, never as observed access. Rows read and not read are shown or counted as approved.
- A person with no entitlement reads no row unless an approved, listed bypass covers them; no other path admits a row without an entitlement row behind it, an empty table gives restricted identities nothing, and all-rows holders and an identity acting for a person read as approved and are listed.
- A person holding several grants reads what the approved combining rule gives, shown with an identity whose grants reach different rows; grant dates and denies follow the approved rule, and a grant naming no existing entity value, other than the approved marker, is reported.
- A group grant reaches a member only through membership, nested as approved, and removing a member's membership changes no one else.
- A row whose entity value is blank or unlisted follows the approved disposition, and each identity's reading shows whether it reads such a row.
- A grant's missing, blank or unrecognised value never stands for all values: all values, including for a grant's unnamed part, need the approved explicit marker; a row's blank value is read only as the approved disposition gives, and an identity that cannot be resolved reads none.
- The entitlement and membership records are readable and changeable only as approved; a restricted test identity cannot change them or the policy, alter or own the relation, or widen its own reach, shown by a query as it, else unproven, and one approved to do any is a listed bypass.
- Where writes must be controlled, a restricted identity cannot add, change, delete or move a row outside its rows; where the platform offers no such control, that is reported unmet, never met by a read filter. Where not required, the result states which writes the platform stops and which not.
- Every view, routine, share and copy the platform's catalog shows reading the secured relation returns only rows the policy allows or is reported as an unfiltered route, else unproven; routes it cannot show are named, and every identity past the policy is an approved bypass or a finding.
- Where row filters or policies already exist, each test identity's reading under them and under the new policy is compared, each difference is approved or reported, and each filter retired is named; unqueried readings are unproven.
- After the secured relation is recreated by a build the approved binding covers, each identity reads what the records say with no unfiltered interval unless an approved one is stated, an unqueried reading unproven; a rebuild outside the binding is blocked or named unprotected.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. Read the secured relations' real columns and entity values, the views, routines, shares and copies that read them, and any row policy, grant or role already on them before deciding with the user. Hold the entitlement records, and any membership kept outside the directory, where approved maintainers can change them through review, write the platform's row policy in the form the target offers so its predicate reads those records and names no person or entity, and check the records against the policy in both directions. Derive each test identity's rows independently from the records and the approved rules, with identities that hold several grants, belong through a group, hold none, and rows with a blank entity value among them. Where applying is approved, query as each test identity and attempt the routes to unfiltered rows. Say what the platform's filter does and does not stop, and report the checks that could not run.

### Compose

- capturing-requirements
- designing
- verifying

### Ask first

- If unresolved, which relations are secured, which entity (region, business unit or an owner) a grant names, may queried rows be shown or only counted, which identities test it, is applying approved or only authored, and where may the records and queried rows be kept and for how long?
- If unresolved, does a grant name a person, a group or both, does a group grant reach nested members, how is membership held and by whom, which key a signed-in person resolves to, and whose identity is read when a service account acts for a person?
- If unresolved, when a person holds several grants does each add rows or must a row satisfy them all, may a grant carry end dates or deny rows and how are they judged, and how does a grant naming one part of a two-part entity cover the other part (never by leaving it blank)?
- If unresolved, who may read every row, how is all values of an entity stated in a grant, how is a grant's value matched to a row's (case, spacing), and is a row with a blank or unlisted entity value read by the all-rows holders only, by holders of a wildcard grant on that part, or by no one?
- If unresolved, must the policy also stop a person adding or changing a row outside their rows, or is filtering reads enough, are row filters already on the relations, their views or code replaced, kept or retired, and must each identity keep its current reading?
- If unresolved, who may read or change the entitlement and membership records, including directory groups, who seeds and maintains them, and may a person read their own grants?
- If unresolved, which identities lie outside the rule (owners, administrators, build and service identities), are they listed as approved bypasses or narrowed, and may any identity the rule restricts own or alter the secured relation or the policy?
- If unresolved, where is the policy held, does it run with every build that recreates a secured relation (else is that rebuild blocked or reported), and may a re-apply leave rows unfiltered for an interval?

### Guardrails

- Do not decide who reads which rows, how grants combine, who reads every row or a blank-entity row without approval; recommending one is fine.
- Do not let a missing, blank or unrecognised value in a grant or identity stand for all values or widen access; access comes only from an entitlement row or an approved, listed bypass.
- Do not put a person, region or unit in the policy's predicate; an approved bypass is held as a record or a platform role.
- Do not give a restricted identity access to the entitlement or membership records unless approved.
- Do not claim what a person reads from the policy text, a derived reading or a stand-in; only a query as that identity shows it, and a read filter is not write control.
- Do not apply the policy, run grants or alter roles unless applying is approved, or leave rows unfiltered during a re-apply unless approved; any change tried as a test identity must not persist: try it only where it is undone, such as in a rolled-back transaction, else leave it unproven.
- Do not change what an identity reads through an existing filter, view or policy beyond the approved changes, and do not retire one unless approved.
- Do not take a privileged login's view as a test identity's reading, leave an impersonation or session in effect after a reading, or keep a login's credential in the repository; record who each reading ran as.
- Do not copy clear row values or queried results into the repository unless approved.
- Do not extend this Recipe to row hierarchies, column or object security, masking, tag-bound policies, access review packs, entitlement upkeep from HR, one rule across channels, gating changes or query cost.

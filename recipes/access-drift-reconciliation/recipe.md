---
id: access-drift-reconciliation
title: Reconcile live grants, row policies and masks with the declared access, a person deciding to undo or declare each drift
trigger:
  - Someone granted access by hand in the warehouse, and nobody knows whether it should be removed or written down.
  - A grant, row policy or column mask the repository declares is missing live, or works differently from what was approved.
  - After an urgent access fix, a rebuild or a restore, live access and the declared access must say the same thing again.
description: Read the live grants, row policies and column masks on the approved tables, list every difference from the declared access in both directions, have a person decide to undo, declare or leave open each one, give exact statements for a person to run, update the declaration where live access is right, then read live access again and list what still differs. The agent never changes live access itself.
pitch: Find every grant, row policy and mask that differs from what you declared, decide to undo or declare each, then check they agree again.
search_title: Reconcile live data access with what you declared
job_category: maintain
area: governance-cost
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - declared_access
  - access_difference
  - access_role
  - row_security_policy
  - column_mask
works_with:
  platforms:
    - fabric_lakehouse
    - fabric_warehouse
    - redshift
    - databricks
    - snowflake
  tools:
    - sql
qualifiers:
  - Needs the declared access in the repository, naming tables and roles and the grants, row policies and masks it covers.
  - Needs a login that can read the platform's access catalog for the tables in scope.
  - Needs a person with the right to change access to run the statements; the agent never runs them.
  - On Redshift, policy views are empty without a superuser or security-admin login, so empty is not read as none.
  - On Fabric only SQL access is compared, not workspace, OneLake or Spark; a Lakehouse needs delegated identity mode.
  - DuckDB and MotherDuck have no roles, grants or row policies, so they are excluded.
  - A signable pack of who sees what is access-review-pack; gating a change on access is access-regression-gate.
  - Designing new access rules, and testing access by signing in as each role, are outside this Recipe.
  - Complete outcome assessed for fabric_lakehouse only; the other listed platforms remain unassessed.
related:
  - access-review-pack
  - access-regression-gate
evidence:
  features:
    - shipping
  evals: []
---

## Prompt

For <governed_tables>, compare live access with the declared access in <declared_access>: the permissions that reach each table, and the row policies and column masks with their rule, state and the roles they apply to. List every difference in both directions with its declared and live value, and list apart what could not be read or compared. For each difference, have a person decide whether to undo it, so live access returns to the declared value, or to declare it, so the declaration takes the live value; one may be left open where approved. For each one to undo, give the exact statement for a person with the right to change access to run, or name the declared rule text it lacks; for each one to declare, update the declared access; and record every decision. Then read all live access in scope again, not only the first list, and report what now agrees, what still differs and anything new. Do not change live access yourself, and call only what was read and compared in line, and only when the new reading shows no difference in it.

## Verified by

- Each difference in scope has its own line with the table or level, what differs (a permission, policy, mask, owner or role member), the declared value, the live value and the direction: live but not declared, declared but not live, or both but not the same.
- Every declared entry and every live entry in scope ends as matching, different, not read or not compared, the last two with their reason, and what the approved scope leaves out is listed or counted with its reason, so nothing is dropped without a word.
- A grant is compared by permission and at its own level: a grant on some columns is never read as the whole table, and a grant, denial or right past a policy or mask that reaches the table from a schema, database or role counts as the approved scope says, as does a default or future grant.
- A row policy or mask matches only when its rule, columns, on or off state and the roles it applies to, where the platform has them, do, under the approved view of equal forms; the same name with a different rule is a difference, and a rule whose text is not declared is reported as not compared.
- Each list of differences, the first and any later one, equals one worked out separately from the live catalog and the declared access, not from the agent's own comparison.
- Access the login cannot see comes from an approved export, shown with its date, is reported as not read with the reason, or stops the run, naming what is missing, as approved; an empty answer counts as none only where that login is shown, or the platform is known, to list such entries for it.
- Each difference carries the decision, who made it and when; one with no decision, left open as approved with any end date, or whose undo needs a rule nobody has supplied, stays listed as open, and is neither undone nor declared.
- Each undo statement, run in the order given, brings its difference to the declared value and gives nobody, even between steps, access that neither the live nor the declared state gives; where the platform, or a difference not yet undone, prevents that, the exposure is named before anyone runs it.
- Where a statement also changes access beyond its difference, such as a schema-level grant that covers other tables, everything else it changes is named before the person decides.
- For each difference to declare, the declared access takes the live value, which removes an entry for access that is not live, and its decision is on record; the declared access holds no other change.
- The new reading covers the whole approved scope, taken after any statements ran and the declared access was updated; an export older than that leaves its entries not read again. A decided difference still shown is listed as remaining, and one not there before as new, needing its own decision.
- Only the access read and compared is called in line, and only when the new reading shows no difference, open ones included; the result names what is left out of scope, not read or not compared, role members and lists a rule reads unless read, and what a person signing in would see.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, tables and approved requirements, and resolve only the semantics they leave open. Check first what the reading login is able to see, then read the permissions, and the row policies and column masks with the text of their rules, from the platform's own catalog, using reads only. Compare them with the declared access in both directions and at the level each grant was given. Show the person each difference with both values, what undoing and declaring would each do, and any build, deployment or provisioning job known to bring the difference back. Write each undo statement for that platform in the form that changes access in place, say whether it has been tried there, and keep statements that nobody asked for, such as removing a leftover rule, apart as a separate decision. Once the person says the statements ran, or none are needed, read everything in scope again and judge only by that reading. Record the decisions where approved, and state who ran the statements and which version of the declared access each reading was compared with.

### Compose

- capturing-requirements
- verifying
- shipping

### Ask first

- If unresolved, which tables, which access (granted, denied or default permissions, rights past a policy or mask, row policies, masks, ownership, role members) and which levels (column, table, schema, database, nested role) count, and are built-in and service identities compared, listed or counted?
- If unresolved, which file or record is the declared access, does it hold the text of each row and mask rule or only its name, and does its silence about a table, role or kind of access mean none is allowed or that nothing was declared?
- If unresolved, is each difference undone or declared, and why; may one stay open, until when and with whom; and who decides for each table or policy?
- If unresolved, who runs the undo statements, when may they run on the live system, may some wait for a later round, and is an exposure that cannot be avoided, or that lasts until a later round, acceptable?
- If unresolved, what happens to access the login cannot read: is it supplied from an export and how old may that be, listed as not read, or a reason to stop?
- If unresolved, when do two forms count as the same access, such as a rule written differently with the same effect, a grant on every column against one on the table, or the same access reached through another role?
- If unresolved, what happens to a declared entry whose table, column or role no longer exists, and to a leftover live object nothing uses, such as an old rule: is it created, removed, left or reported?
- If unresolved, where may the readings, the list and the decisions be kept, for how long, and may they be committed, given they show who can read what?

### Guardrails

- Do not run a statement that grants, revokes, denies or changes access, a policy or a mask on the live system, and do not have a build or deployment do it; give it to the person.
- Do not choose between undoing and declaring; recommending one, with the reason, is fine.
- Do not write a row or mask rule from its name or by guess; where an undo needs a rule whose text is neither declared nor supplied by the person, name what is missing and leave the difference open.
- Do not read an empty or partly visible catalog answer as no access or as a match.
- Do not count a difference as closed because its statement was written, handed over or reported as run; only the new reading closes it.
- Do not drop or switch off a row policy or mask to replace it where the platform can change it in place.
- Do not edit the declared access to make a difference disappear without the decision that declares it.
- Do not say what a named person can or cannot read from the catalog alone.
- Do not commit a reading, export or list that names people unless it is approved.

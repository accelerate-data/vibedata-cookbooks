---
id: column-and-object-security-by-audience
title: Set columns and objects clear, masked or hidden per audience, write the policy and, where applied, show what each reads
trigger:
  - Some audiences must not see some columns or whole tables at all, and others may see a changed form of them.
  - A masked column is still filterable or joinable, and nobody has decided which sensitive columns must be hidden instead.
  - A reviewer asks, for each audience, which columns and objects it reads clear, changed or not at all, and what that was checked against.
description: Hold an approved matrix of what each audience reads for every governed column and object (visible, a changed form or hidden), write the platform's access policy to match it as reviewable code and, where applying is approved, show per test identity what each audience reads.
pitch: Decide per audience what is visible, masked or hidden, write the access policy as code and, where applying is approved, show what each reads.
search_title: Set column and object security per audience
search_description: Decide per audience which columns and objects are visible, masked or hidden, write the access policy as code, and show what each audience reads.
job_category: build
area: governance-cost
readiness: planned
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - audience
  - access_role
  - visibility_matrix
  - masked_column
  - hidden_object
  - test_identity
works_with:
  platforms:
    - fabric_warehouse
    - redshift
    - databricks
qualifiers:
  - Needs roles or groups, object grants, and column grants, masks or views; DuckDB and MotherDuck have no roles or grants.
  - Applying the policy and querying as each test identity need a live warehouse and approval to change access.
  - Planned as Vibedata cannot yet apply column and object permissions or query as each test identity on these platforms.
  - Fabric Lakehouse is excluded because its SQL endpoint permissions do not govern OneLake or Spark reads.
  - Assumes no audience has a storage-level read path that bypasses the warehouse permissions.
  - Masking one audience by kind of personal data, and finding personal-data columns, is pii-classification-and-masking.
  - Row filters, tag-bound policies, encryption, erasure and access auditing are outside this Recipe.
  - Not yet assessed end to end on fabric_warehouse, redshift or databricks.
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

For <governed_relations> and each of <audiences>, record whether every column and object is visible, shown in a changed form or hidden, as approved, and write the platform's access policy to match as code a reviewer can read and change, authored so an audience reads nothing the record does not list. Show for each changed form the approved rule's output, and show each route found by which a hidden or replaced value can still be reached, and name any not attempted. Query as <test_identities> where applying is approved, with audience access otherwise reported unproven. State what the evidence cannot prove.

## Verified by

- Every governed relation and audience has a held record of each column and object as visible, in a changed form or hidden, as approved; one with no record is reported, never read as visible, and an entry whose column or object is gone is reported or removed as approved.
- Read with the existing grants, role and group nesting, schema- or catalog-level and default permissions the platform shows, what the policy grants each audience equals the record both ways; an existing grant reaching a hidden column or object is a difference, and one not read is unproven.
- Each column or object hidden from an audience cannot be read by it by select, filter, order, join or count through any relation, routine or share that reaches it; until that route is changed, replaced or withdrawn as approved, it is reported not hidden, never passed.
- Each changed form equals the approved rule applied independently to the source values, edges, nulls and blanks included, and where approved joins or counts as those values do; the value it replaces is not published to that audience; one shown only to a queried identity, not so queried, is unproven.
- A column or object added later reads as its record says or, until recorded, follows the approved non-visible default; where the platform's grant form would expose one before it is recorded, the exposure is reported, never passed.
- Where applying is approved, querying as each test identity shows each column and object read clear, in the approved form, or withheld or refused as approved; an identity in several audiences reads what the platform combines, and a difference names identity, audiences and column or object.
- Where display masking is approved as enough, the ways a filter or join can still infer a masked value on that platform are reported; elsewhere no filter, order, join or count recovers more of a replaced value than its approved form shows, and a route not attempted is unproven.
- Where the policy is not applied, each audience's effective access is reported unproven and the unapplied policy as a blocker to granting access.
- After a recreation the approved binding covers, each audience reads what the record says, queried as its identity, and no interval exposes a value the record withholds, shown by how it is recreated, else each is unproven; an unbound rebuild path is blocked or named unprotected, as approved.
- Where the policy only adds permissions, each permission removed from it is reported as pending until the platform shows it revoked.
- The result lists every identity the platform lets past the policy (owners, administrators, superuser or workspace roles, unmask rights) as an approved bypass or a finding, and states what it cannot show: storage-level reads, membership held outside the platform and any route not attempted.
- Where a hidden column's or object's name must not be listed to an audience, the platform's catalog read as that test identity does not list it, or the listing is reported, never passed; one not read so is unproven.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. Read the governed relations' real columns, the views, routines, shares and copies that read them, and the existing grants, role nesting, ownership and schema-level permissions on them before deciding anything with the user. Record the approved reading per audience, column and object where a reviewer can change it, then write the platform's policy in the form the target offers and check the two against each other in both directions. Prove each changed form against the approved rule on values derived independently, edges and missing values included. Where applying is approved, query as each test identity and attempt the routes to a hidden or replaced value the platform offers. Say what the platform's masking does and does not protect, and report the checks that could not run.

### Compose

- capturing-requirements
- designing
- verifying

### Ask first

- If unresolved, which relations, views and schemas are governed, which audiences read them, which identity tests each, is applying the policy approved or only authored, and where may the record, queried results and copied clear values be kept, and for how long?
- If unresolved, for each audience and each column or object, is it read clear, in a changed form (a fixed mask, a partial value, a band with its edges, how nulls and blanks show) or not at all (refused or left out), and at which grain (column, object or schema)?
- If unresolved, must a masked value be unrecoverable by any query (filter, join, order, count), or is masking what is displayed enough for some columns, may a hidden column's or object's name still be listed, and must a changed form stay joinable or countable?
- If unresolved, how is a hidden column or object kept from an existing view, routine, share, derived relation or copy that reads it (changed, replaced per audience, withdrawn, or kept and reported not hidden), and may consumers move from a relation they query to a per-audience view?
- If unresolved, which identities are outside the policy (owners, administrators, build and service identities), are they listed as bypasses or narrowed, and may any audience own, create or alter objects in the governed schemas?
- If unresolved, which existing grants (schema, catalog, default, inherited) may be narrowed or revoked, and where an identity in several audiences reads differently from the approved reading, is it moved, the policy restructured or the conflict reported?
- If unresolved, until a column or object nobody has recorded (one added later included) is recorded, is it hidden, refused or does the build fail (never visible), who records it, and what happens to a record entry whose column or object no longer exists?
- If unresolved, where is the policy held, does it run with every build that recreates a governed relation (else is that rebuild blocked or reported), who adds role members, and how does the platform lose access the policy removes?

### Guardrails

- Do not decide who reads a column or object, or the form it takes, without approval; recommending one is fine.
- Do not treat a column or object with no record as visible, and do not grant more than the record allows at the approved grain.
- Do not rely on masking what is displayed where a value must be unrecoverable by query.
- Do not claim what an audience reads from the policy text or a stand-in; only a query as that identity shows it.
- Do not report a route to a hidden value as closed until it is changed, replaced or withdrawn as approved; a route kept open as approved stays reported as not hidden.
- Do not change what existing audiences or identities outside the policy read beyond the approved changes, and do not run grants or alter roles unless applying is approved.
- Do not copy clear values or queried results into the record or commit them unless approved.
- Do not extend this Recipe to row filters, tag-bound policies, classifying personal data, encryption, erasure or access auditing.

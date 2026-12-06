---
id: access-review-pack
title: Produce a signable pack of who sees which rows and columns, who gets past row security and what is undeclared
trigger:
  - Auditors ask the data team to recertify who can see which rows and columns of each data product, and to sign it off.
  - Nobody can say why a principal holds a grant, or whether the access in the warehouse still matches what the repository declares.
  - Row security is in place, but nobody has listed who gets past it, such as workspace administrators, owners or principals that ignore the policy.
description: For each approved data product, produce a pack a reviewer can sign showing which rows and columns each audience can see, the role, grant, policy, ownership or workspace role behind each, and the declaration that explains it or an undeclared finding, with everyone who gets past row security, as approved, listed apart and the limits of the evidence stated; access is left unchanged.
pitch: Show reviewers who can see which rows and columns, why, and who gets past row security, in a pack they can sign.
job_category: maintain
area: governance-cost
readiness: supported
function:
  - cross-functional
domain_objects:
  - access_review_pack
  - access_path
  - access_role
  - row_security_policy
  - row_security_bypass
  - access_finding
works_with:
  platforms:
    - fabric_warehouse
    - fabric_lakehouse
    - redshift
    - databricks
  tools:
    - sql
qualifiers:
  - Needs read access to the platform's access catalog, such as principals, grants, row-security policies and owners.
  - Redshift row-security views and some admin and group assignments need a privileged login or a supplied export.
  - Fabric workspace and OneLake roles are not readable from SQL; without a supplied export they follow the approved rule.
  - Names the people inside directory groups only where a membership export is supplied.
  - DuckDB and MotherDuck have no row security or per-object grants, so they are excluded.
  - Correcting grants, policies or declarations the review finds is outside this Recipe.
  - Testing access by querying as each user or role is outside this Recipe.
  - Not yet assessed end to end on fabric_warehouse, fabric_lakehouse, redshift or databricks.
related:
  - pii-classification-and-masking
evidence:
  features:
    - capturing-requirements
    - designing
    - planning
    - verifying
  evals: []
---

## Prompt

For each data product in <data_products>, produce an access-review pack a reviewer can sign off: which rows and which columns each audience can see, through which role membership, grant, row-security policy, ownership or workspace role, and why, citing the approved reason, such as the declaration in <declared_access> that grants it, or marking it undeclared. Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. Read the platform's access catalog read-only, and take what it cannot expose, such as workspace roles or directory group members, from <supplied_exports> where they are supplied. List apart everyone who gets past row security under the approved definition, with the mechanism, its basis and the tables it reaches, and each in-scope route to a table's data through another object or engine. Deliver the readable pack with a sign-off block per data product, a machine-readable register with one row per access path that reconciles to the pack, the findings where the catalog and the declarations disagree, left uncorrected, the evidence dates, and what the evidence cannot prove.

## Verified by

- Every table of each approved data product appears in that product's section, and tables the approved scope leaves out are shown or counted with their reason as approved.
- Each permission, role membership, ownership and supplied role or membership assignment in the evidence is accounted for exactly once, in the register or among the approved exclusions with their reason, and the register's counts per data product and per mechanism equal the pack's.
- A table under an enabled row-security policy states the predicate, what it filters on and, as far as the predicate and its reference data determine, the rows each audience sees; what depends on session values or unread data is unproven; a disabled or absent policy is not row-filtered.
- Column reach is stated per table and audience: each column-level grant, deny or mask is named, an audience holding a table grant narrowed by a column deny reads every column except the denied ones, and who reads a masked column unmasked is named.
- Each audience's row and column reach and each bypass entry equal what is recomputed independently from the catalog, the policy definitions and the supplied exports, not from the pack's own tally.
- Every principal the evidence shows can read past, alter, widen or switch off row security, such as through its policy, predicate function or mapping data, is in the bypass list or the class the approved definition gives it, with mechanism, basis and tables reached.
- A bypass entry's basis is the catalog, a policy definition, a supplied export or cited platform behaviour; one resting only on the approved definition is marked unproven, and an owner's entry claims no read path the evidence does not show.
- Each in-scope route to a table's data through another object or engine, such as an owner-rights view or function, impersonation, a storage or Spark read or a share, is its own path with the reach it gives past denies, masks or row policy; routes left out are named not reviewed.
- Every access path cites its approved reason, such as a declaration or an owner's justification, or is marked undeclared with its catalog evidence, each undeclared path the approved rule covers is a finding with evidence, and no grant, role, policy or declaration is changed.
- What the agent cannot read, such as workspace roles, group members or the person behind a principal, comes from a supplied export with its date and supplier within the approved age, or is stated unproven or stops the review as approved; an empty read the credential may not see is never clean.
- Each data product's section carries the product, its owner or approved signer, the evidence dates and the approved sign-off fields, and the pack states in one place what it could not prove.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. Read the access catalog read-only: principals, role memberships, permissions down to column level, row-security policies with their predicates and the functions they call, column masks, and schema and object ownership, resolving ownership as the platform does. Before trusting an empty result, check what the reading credential is allowed to see. Agree the data products, the bypass definition and the evidence the person supplies before writing. Trace each access path to the declaration behind it, following a rendered grant back to the registry it is generated from. Derive each audience's expected reach independently of the register, then write the register, then the pack, and reconcile both to the catalog source by source. State every limit where the evidence stops, and report each finding without changing access.

### Compose

- capturing-requirements
- designing
- verifying

### Ask first

- If unresolved, what is a data product for this review, such as a schema, a semantic model or a set of tables one owner answers for, and which products and tables are in scope?
- If unresolved, who counts as getting past row security, such as workspace or platform administrators, owners or privileges that ignore the policy, and are principals the policy's own predicate admits listed as bypasses or as access the policy grants?
- If unresolved, what will the person supply where the platform does not expose it, such as workspace, OneLake or admin assignments and group members, nested included, how old may it be, which key links it to the catalog, and does a missing piece leave lines unproven or stop the review?
- If unresolved, what counts as the reason access exists, such as declared access or an owner's justification register, and is access nothing declares, including ownership or workspace roles the declarations never cover, a finding or a stated gap?
- If unresolved, which routes to a table's data are in scope beyond its own grants, such as owner-rights views, functions or procedures, impersonation, storage or Spark reads, and shares to other workspaces or accounts, and is a route left out named as not reviewed?
- If unresolved, where may the pack, the register, the supplied exports and any mapping data shown be kept, for how long, and may any be committed to the repository?
- If unresolved, what sign-off does each data product need, such as reviewer, decision values and signature date, and who signs for a product with no named owner?
- If unresolved, which principals and permission kinds are left out, such as built-in roles, service identities or connect-only permissions, and are they listed with their reason or only counted? A grant to everyone is never left out.

### Guardrails

- Do not grant, revoke, alter, enable or disable any role, grant, policy or declaration; the review reports what it finds.
- Do not claim a principal reads unfiltered rows or reaches a table unless the catalog, a policy definition, a supplied export or cited platform behaviour shows how.
- Do not read an empty catalog view or a missing export as no access; state what could not be seen.
- Do not join principals from separate evidence, such as a workspace export and the database catalog, on name likeness; state them apart unless an approved key links them.
- Do not copy values from the reviewed tables into the pack or register beyond a predicate's mapping data where approved; describe access by object, column and predicate.
- Do not commit a supplied export, or mapping data naming people, to the repository unless approved.
- Do not merge several paths to one table into one line; each path is its own register row, and an audience's reach is their combination with denies applied as the platform applies them.

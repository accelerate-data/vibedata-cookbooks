---
id: retire-superseded-contract-version
title: Retire the old version of a published relation once every named consumer has moved to the new one
trigger:
  - A breaking new version of a published relation has run beside the old one, and the named consumers say they have moved.
  - Someone has to say the old version is safe to remove, and nobody can show that every reader has left it.
  - The old version is still built, granted, scheduled and tested, and readers cannot tell which version to trust.
  - A removal that breaks a forgotten reader would show up as a wrong or missing number in a report, not as a failed build.
description: Show that each named consumer reads and returns its expected results on the new version, mark the old version deprecated in its contract, list every other reference to it as unknown, and remove it only when the contract keeps that state and a check finds nothing that still names it.
pitch: Retire the old version of a contract only when each named consumer is shown on the new one and nothing is left that still reads the old one.
search_title: Retire a superseded contract version
search_description: Retire the old version of a contract once each named consumer runs on the new one and a check finds nothing that still reads the old version.
job_category: maintain
area: transformation
readiness: planned
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - previous_version
  - new_version
  - named_consumer
  - reference_inventory
  - removal_condition
  - retirement_criteria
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
  - Removal needs a contract that carries and keeps a deprecated state, which Vibedata does not write or keep today.
  - Consumers are the bounded set the owner names; every other reference is reported as unknown.
  - Building the new version and moving consumers belong to versioned-data-contract-cutover.
related:
  - versioned-data-contract-cutover
  - prove-dbt-change-safe
  - dbt-refactor-output-identical
evidence:
  features:
    - evaluating-dbt-project
    - running-dbt-in-sandbox
    - verifying
  evals: []
---

## Prompt

Retire <old_version> of <published_relation> now that <new_version> replaces it and the consumers in <named_consumers> have moved. Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. Show each named consumer reading the new version and returning its approved expected result, mark the old version deprecated in its contract and confirm the state survives every rebuild and contract regeneration, list every other reference to the old version with the verdict unknown, and remove the old version's definition, its contract entry and its own tests only when the contract keeps the deprecated state and nothing else is left that names it. Deliver a retirement record with every reference, its class and verdict, the state of each removal condition and what the checks cannot prove. Building the new version, moving the consumers, dropping the deployed relation and revoking its grants are outside this work.

## Verified by

- Each named consumer's revised query returns the approved expected result on the new version, derived independently of the old output; a difference by design is stated. One that cannot be run here is unproven and one that returns another result goes to its owner unfixed; each blocks removal.
- While deprecated, the old version keeps its name, columns, types, grain and rows unchanged by the deprecation, and its contract keeps the deprecated state through every rebuild and contract regeneration; else removal is blocked and the missing state named. An announcement elsewhere is no substitute.
- The new version and every relation outside the retirement are unchanged by it, shown against a baseline taken before anything was edited.
- Where the old version is derivable from the new one, the two reconcile per key within the approved history and population, and each one-sided key or differing measure is listed with its amount and approved reason.
- Every in-repository reference to the old version (model, test, exposure, semantic definition, grant, selection, copy, contract) is listed with a class and a verdict; moved needs evidence, none is safe for lack of a finding, and a form the scan cannot resolve is listed as not examined.
- A reference still on the old version blocks removal: the old version stays populated and the blocker is listed with its owner or unknown. A reader naming no version that resolves to the old one blocks removal; after removal it fails loudly or resolves as its owner repointed it, never safe.
- The removal check fails while any other reference remains, such as a selection, grant or another model's test, and fails when its scan is blind; once the definition, contract entry and own tests are removed it finds nothing but an approved tombstone, reported as such.
- Each removal condition is stated with its state, or with who can observe it; a contract that keeps the deprecated state is required and no one can waive it; another unobservable one is unmet unless the approved acceptor records acceptance; old-only rows are met only by an approved drop or archive.
- Where removal is carried out, every named consumer then builds and returns its expected result, the old version's versioned name no longer resolves unless an approved tombstone remains, an unversioned name fails loudly or resolves as approved, a repeat run changes nothing, and it can be reverted.
- References outside the named set are listed as not examined with the reason; no statement says no other reader exists.
- A defect found in either version is reported as follow-up, not applied; anything the checks cannot prove is stated.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. Confirm both versions are published and the new one is the approved replacement. Take the named consumers from the owner and find every other reference the repository shows, such as downstream models, tests, exposures, semantic-layer and dashboard definitions, grants, orchestration selections, copies and contracts, including any that join the old version to other relations at its key, and give each a class and a verdict. Capture a baseline of the new version and of the old one before editing anything. Write each named consumer's expected result by hand from the approved dataset, then show the revised query returning it on the new version. Mark the old version deprecated in its contract without changing a column, type, grain or row, and rebuild and regenerate the contract to confirm the state is kept; if it is not, that removal condition stays unmet. Build the removal check, run it against a stand-in that fails each way it must and against the real state, treating a grant or schedule that names the old version as a blocker for the harness owner, record the state of each removal condition, including any rows only the old version holds and what an unversioned name resolves to, and remove the old version's repository definition only when all are met. State what the checks cannot prove, including readers in systems this repository does not show.

### Compose

- evaluating-dbt-project
- running-dbt-in-sandbox
- verifying

### Ask first

- If unresolved, which version is retired, which version replaces it, and are both still published?
- If unresolved, which consumers are named, who owns each, and how are other references found and dispositioned (moved, to be moved, unexamined)?
- If unresolved, what dataset, history, population and independent expected results prove each named consumer on the new version, why an unmatched key is acceptable, and may a labelled synthetic dataset stand in, never as proof for a production consumer?
- If unresolved, what are the other removal conditions beyond the required kept deprecated state: must the new version be deployed first, who clears which reader, how are reads of the old version observed, and how long is the observation window, including month-end and quarter-end readers?
- If unresolved, how is deprecation announced and where, and for how long; and what does the repository hold after removal: nothing, or an approved tombstone?
- If unresolved, what happens to a reference that cannot move (old version kept, or repointed by its owner or the cutover), and who is the acceptor for readers this repository cannot show, such as BI tools or extracts?
- If unresolved, what does an unversioned name resolve to after removal, who is told, and what happens to rows or history only the old version holds: approved as dropped, or archived, and does a retention or legal hold apply?
- If unresolved, where may baselines and any archive live and for how long, and who applies the drop, revocation, grants, selections and deployments?

### Guardrails

- Do not remove the old version's definition, contract entry or own tests while a reference to it remains or a removal condition is unmet; only the approved acceptor may accept one not observable here, never an unproven consumer, a found reference, the deprecated state or old-only rows.
- Do not call a reference safe because no reader was found; unexamined stays unknown.
- Do not edit a reference to make the removal check pass, and do not edit or move a consumer; moving belongs to the cutover.
- Do not claim a deprecated or retired contract status where the contract tooling cannot carry it or resets it.
- Do not change the new version or what it returns, and do not copy expected results from its output.
- Do not treat removal as ready while rows only the old version holds are neither approved as dropped nor archived.
- Do not let a synthetic or stand-in relation land in a schema, selection or grant that published relations reach.
- Do not commit baselines or archives to the repository unless approved.
- Do not drop the deployed relation or change deployments, grants or schedules; the harness owns them.
- Do not fix a defect found in either version; report it as follow-up with the output it affects.

---
id: erase-person-from-every-layer-with-proof
title: Erase one person's data from every layer and prove nothing is left beyond the approved exceptions
trigger:
  - A customer, employee or member has asked for their personal data to be erased, and the privacy team needs it done and shown.
  - A person was deleted from the main tables, and nobody can say whether files, history, old versions or shared copies still hold them.
  - Someone erased from the warehouse came back with the next load, because the source still sends them.
  - Deleting a person's rows would change published figures, so nobody knows what may be removed.
description: List every place one person's data is kept, delete it or strip it of personal details as approved, deal with history, old versions and retained files, make later loads treat the person as approved, and prove with a search that worked before the erasure that only the approved exceptions remain.
pitch: Take one erasure request through every layer, settle what later loads do with the person, and prove what is gone and what is not.
search_title: Verify an erasure request across every data layer
job_category: maintain
area: governance-cost
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - erasure_request
  - data_subject
  - location_inventory
  - erasure_treatment
  - approved_exception
  - erasure_proof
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
  - Needs a verified request and someone with authority to decide what is deleted, stripped or kept.
  - Needs read access to every layer in scope, including landed files, old versions and shared copies.
  - The agent builds and proves the erasure on an isolated copy; a person runs it and the proof in production.
  - Source systems, repository history and copies held elsewhere are listed for their owners, not erased here.
  - Old versions a platform cannot purge on demand keep the erasure incomplete until they expire.
  - Masking what a reader may see, with the data kept, belongs to pii-classification-and-masking.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - pii-classification-and-masking
  - customer-consent-preferences
evidence:
  features:
    - capturing-requirements
    - designing
    - shipping
  evals: []
---

## Prompt

Erase the person in <erasure_request> from every place <governed_scope> keeps them, and prove that only the approved exceptions remain. Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. List every location that can hold the person, including landed files, tables, history, published outputs, shared copies, old versions, logs and backups, and give each its approved treatment: delete, strip of personal details, or keep with a reason. Deliver an erasure that can be stopped and run again safely, loads that treat the person as approved if a source sends them again, a proof that searches every location before and after and says what it could not search, and written steps for <production_operator>. Build and prove it on an isolated copy. A person runs it in production, and production counts as erased only once the proof has passed there. List source systems and copies held elsewhere with their owners.

## Verified by

- Every location in scope that can hold the person is listed with how it was searched, what was found before, its approved treatment and its state after; one that could not be searched is listed as unproven, with its owner, never as clean.
- The search that finds nothing after the erasure found the person in that location before it; where it never found them, a known value shows that it can read that location, or the result there is unproven.
- Which records are the person's is fixed before the first change, follows the approved matching rule and agrees with an independent check of the data that still holds them; a record matched only by a shared or unclear detail follows an approved decision, and none is undecided at completion.
- Each of those records, followed by its own key where it has one, is deleted, stripped or kept as approved in every location and readable version; an unapproved detail left in one of them fails the proof, even in another format or shared with someone else.
- Another person's record changes only where it mentions the erased person or holds a figure the approved treatment changes, and as approved; outside versions, files and history removed as approved, every other record equals that of a copy that was not erased.
- Published figures equal those of a copy that was not erased, except for approved changes, and each of those is listed with its reason.
- No old version, replaced file or storage remnant within reach still returns the person beyond the approved exceptions; one that can only expire is listed with its expiry date, and the erasure is reported incomplete until then.
- A later load, a repeated old one and a full rebuild, unless refused, treat the person as approved, also in a record that arrives late; none restores a cleaned detail unapproved or drops other people's corrections, save one named and held back as approved; a record not recognised is a stated limit.
- An erasure stopped at any point, including partway through a location, reaches the same end state when run again and is not reported complete before that; one that is refused changes nothing.
- Whatever still identifies the person, such as an entry that blocks their return or a record kept by duty, is named as an approved exception with its reason, who can read it and when it ends, if it ends.
- The conversation, requirements, code, commits, run output and proof hold none of the person's identifiers beyond what is approved.
- Production is reported erased only when a person has run the approved steps there and the proof has passed on production, with every unproven location named beside the claim; until then it is proven on a copy only, and each backup, working copy and outside copy is listed as open with its owner.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. Find the person through lineage and by searching content, including free text, other people's records, derived values such as hashes, kept files, history, old versions, tool output and backups, and establish whose each hit is. Fix the list of their records before the first change, because a partly erased copy can no longer tell you. Show that each search can find the person: compressed storage can hide a value from a plain search, and a deleted value can stay in the files underneath. Choose a removal that reaches old versions and storage, and say what can only expire. Make every check that can refuse the erasure run before anything changes. Change the loads to treat the person as approved, also when an older period is loaded again and says less about them than was known at the erasure, when a record arrives after the one it belongs to, and when everything is rebuilt from the source, and say what restoring a backup would bring back. On an isolated copy, run the erasure, stop it partway and run it again, run a normal and a repeated load, compare other people's records and the published figures with a copy that was not erased, and put a detail back to see the proof fail. Write the production steps, including who is told first, any backup and when it is deleted, and report what the proof cannot show.

### Compose

- capturing-requirements
- designing
- profiling-source-data
- running-dbt-in-sandbox
- verifying

### Ask first

- If unresolved, where is the verified request, which kinds of identifier does it hold, including earlier names, addresses and numbers, who verified it, and by when must it be met? Point to the request; do not type the person's details here.
- If unresolved, for each kind of record, is it deleted, stripped of personal details or kept under a duty, who decides, until when is it kept, and which published figures may change?
- If unresolved, may the records that stay be linked to each other, may anything lead from them back to the person, such as a record number the source also holds, and which remaining details still count as identifying?
- If unresolved, which matches make a record the person's, who decides one matched only by a shared name, number, household or free text, and what happens to a mention of them in someone else's record or a record they share?
- If unresolved, may old versions, kept files and history be removed for every reader, who must be told first, and how long may a version that can only expire remain?
- If unresolved, what happens when a source sends the person again, they return as a new customer or a cleaned text changes at the source (blocked, stripped, held for review, let in), and what may be kept to recognise them, where, for how long and read by whom?
- If unresolved, which locations are in scope, who owns each copy outside it, such as source systems, extracts and repository history, and how does each owner confirm?
- If unresolved, who runs the erasure in production, who accepts the proof, what may the proof and the request record about the person, and where may backups and working copies that hold them be kept, and until when?

### Guardrails

- Do not decide what is deleted, stripped or kept, whether a request is valid, or what the law requires; recommend, and leave the decision to its owner.
- Do not treat a shared name, phone number, address or household as proof that a record is the person's.
- Do not run the erasure in production, or remove versions, files or backups there; a person does that from the approved steps.
- Do not report a location as clean because a delete succeeded, the latest version is clean, or a search found nothing where it was never shown to work.
- Do not remove versions or files other readers use before those readers have been told as approved.
- Do not let a removal change a published figure unless that change is approved.
- Do not put the person's identifiers in the conversation, requirements, code, commits, test inputs, run output or the proof beyond what is approved.
- Do not keep a key, code or mapping that leads back to the person, or any detail to recognise them by, beyond the approved exception.
- Do not let the isolated copy, a backup or a work file that holds the person outlive its approved time.
- Do not let keeping the person out freeze or drop other people's records or corrections; a change to a cut text is held back only as approved, and named.

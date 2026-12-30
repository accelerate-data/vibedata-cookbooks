---
id: governance-tag-driven-access-policies
title: Tag columns, bind access policies to the tags, check tag defects and, where approved, show a new column covered
trigger:
  - Access policies are attached column by column, so each new sensitive column needs a new policy and a missed one is exposed.
  - Nobody can show which tags reach which policies, so a mistyped or edited tag can silently remove a column's protection.
  - An auditor asks whether a column added last week is protected and what each test person reads.
description: Author column tags and the policies bound to them as approved, hold a record of each column's tags, reaching policies and test-person treatment, report tag defects as approved, and show a newly tagged column covered by an unchanged policy where applying is approved.
pitch: Tag columns once, bind policies to the tags and, where applying is approved, show a new tagged column is covered with no new policy.
search_title: Apply access policies to columns by tag
job_category: build
area: governance-cost
readiness: planned
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - tag_vocabulary
  - column_tag
  - tag_bound_policy
  - access_record
  - approved_tag_baseline
  - test_identity
works_with:
  platforms:
    - databricks
  tools:
    - dbt
qualifiers:
  - Applying tags and policies and querying as each test person need a live Databricks and approval to change access.
  - Needs governed tags, serverless or Runtime 16.4+ (dedicated with fine-grained filtering; views 19+ and a preview).
  - Planned as Vibedata cannot yet query as each test person or apply governed tags and tag-bound policies on Databricks.
  - DuckDB and MotherDuck have no access policies; Fabric and Redshift bind masks and row filters to objects, not tags.
  - A policy reaches a column by the governed tag name, or name and values, it lists; an uncovered value is reported.
  - Per-relation masked views and grants by kind of personal data are pii-classification-and-masking, not this Recipe.
  - Encryption, erasure, sensitivity labels and access auditing are outside this Recipe.
  - Assumes the lower-privilege audience has no storage-level read path that bypasses the policies.
  - Clones need an identity every applicable policy excepts, and a tag change can take minutes to take effect.
  - Not yet assessed end to end on databricks.
related:
  - access-review-pack
  - pii-classification-and-masking
evidence:
  features:
    - capturing-requirements
    - generating-dbt-model
    - running-dbt-in-sandbox
    - verifying
  evals: []
---

## Prompt

Deliver for <governed_relations> the column tags from <tag_vocabulary> and the access policies bound to those tags, as approved and held where a reviewer can change them, then hold a record of every governed column, the tags it carries, the policies that reach it and what each of <test_people> sees, and check on every build which policies are bound to tags and which to columns, reporting column-bound ones as approved. Report, failing the build or warning as approved and naming the column, a tag value outside the vocabulary, a tag recorded in <approved_tag_baseline> that is no longer carried, and personal data that no policy applying to a lower-privilege audience reaches, and report every untagged column for classification without treating it as safe. Show, where applying is approved, that a column added later and tagged within the approved policy scope is covered by the existing policies with no new policy, list the exceptions <privileged_audience> holds, and state what the record cannot show. Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open.

## Verified by

- Every governed column's tags and reaching policies are held for a reviewer, a tag set on a table or schema shown apart from one set on the column, and equal a recomputation from the catalog's own tags and policies.
- Each policy attached directly to a column is listed apart from tag-bound ones and handled as approved: kept, migrated to a tag or reported; a table or column where two distinct masks or filters resolve for one person is reported as a conflict naming them.
- The approved tags and tag-bound policies are authored where a reviewer can change them, and no new policy is bound to a single column.
- Where applying is approved, a later column tagged with an approved value in the approved scope, queried once the tag takes effect, reads the existing policy's treatment with no policy changed; a person reading otherwise is reported failed naming the column, and unqueried coverage unproven.
- Where applying is approved, queried as each test person, each value equals the approved treatment applied independently to its source, nulls and blanks included, and rows equal as a set those the approved condition selects without the policy; a difference fails naming person, relation and column.
- A tag value outside the vocabulary, a tag no longer governed, a recorded tag the column no longer carries and a baseline entry whose column is gone are reported as approved, naming column and values; the last two judged against the approved baseline alone.
- A column with no tag is reported for classification and never read as safe, and it fails or warns as approved when its name or type looks personal.
- A personal-data column that no policy applying to a lower-privilege audience reaches is reported as approved naming the column, an unreached tag that is not personal data is handled as approved, and a value no condition covers is stated uncovered.
- After a rebuild of a governed relation, or a column added to one, each column's tags and any policy attached to the relation are those recorded or approved, or the mismatch is reported as approved and the relation is withheld from each lower-privilege audience where approved.
- Exceptions of the privileged audience and each build, pipeline or share identity are listed per policy and changed as approved; a relation a masked identity wrote, an untagged copy an excepted identity built from a governed column, and a share or index serving governed data unmasked are reported.
- The record states what it cannot show: the treatment and rows of a person nobody was queried as, which stay unproven, a group beyond its queried stand-in, tag or group-membership changes between builds, and policy history where the catalog keeps none, a before-and-after capture labelled as such.
- Where the policies are not applied, each person's access is reported unproven and the unapplied policies as blockers to granting a lower-privilege audience access; where they are applied, each known workload they cut off is reported.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. Author the approved column tags and the policies bound to tag names, or names and values, and read the catalog's tags, vocabulary, policies and group membership to resolve for each governed column which policies reach it, which audience each applies to and which group each excepts. Hold the record and the approved tag baseline in the approved location, and make the checks run on every build with no check skipped when another fails. Where applying is approved, show the newly tagged column against the unchanged policies, query as each test person and compare each value and relation's rows with an expected result derived from the approved treatment and condition without the policy function. On every build, handle existing column-attached policies, rebuilt relations and untagged, out-of-vocabulary, edited-away and unreached tags as the approved policy says, state every limit the catalog cannot settle, and report access unproven wherever the policies are not applied and queried as each test person.

### Compose

- capturing-requirements
- generating-dbt-model
- running-dbt-in-sandbox
- verifying

### Ask first

- If unresolved, which relations are governed, including views, materialised views, clones, derived copies, relations added later and other environments, which tag names and values the organisation recognises, and which tag value each column carries?
- If unresolved, which tag name, or name and values, does each policy match, what does it mask, nulls and blanks too, or filter to, for which audience and excepted group, at which catalog, schema or relation scope, and may a table or schema tag pick a policy's relations (masks need column tags)?
- If unresolved, which identities are the test people for each audience, including service principals and nested groups, are owners and administrators subject to the policies, and which build, pipeline-owner, clone or share identities are excepted?
- If unresolved, is applying the tags and policies approved, which workloads on older compute, clones or shares must keep access and how, where may the test column live, and where may queried results, the record and any copied group membership be kept and for how long?
- If unresolved, does a column with no tag fail or warn, which name terms or data types make it look personal, and what happens to a tag outside the vocabulary or no longer governed, a removed or changed recorded tag and a baseline entry whose column is gone?
- If unresolved, where are the record and approved tag baseline held, who may change them, who may assign or remove the governed tags or alter the policies, are tags the platform's own classification adds accepted or reported, and does a new value need a vocabulary entry and policy first?
- If unresolved, what happens to a policy already attached to a column, and when overlapping policies or several tags on a column would resolve two distinct masks or filters for one person, which blocks access on Databricks, is that failed, reported or avoided by narrowing a policy?
- If unresolved, which tags no policy matches are personal-data tags to report as personal, which are only listed, and is a new or rebuilt relation, a relation gaining a column, or one whose tags were lost, withheld from the lower-privilege audience until its tags take effect, and how?

### Guardrails

- Do not attach a policy to a column; bind it to a tag name, or name and values, so a new tagged column needs no new policy.
- Do not treat a column with no tag as not personal or as safe.
- Do not match a tag by prefix, wildcard or case folding unless the platform's policy does, and do not invent a tag value or vocabulary entry.
- Do not weaken, skip or downgrade a check beyond the approved failure or warning policy.
- Do not claim a policy masks or filters on the platform from a catalog snapshot or fixture; a queried identity standing in for a group counts only as that identity's result.
- Do not state a row count for a row filter's effect unless it was queried as that person.
- Do not change the catalog or the privileged audience's access beyond the approved tag, policy, test-column and withholding changes; report each workload the approved policies would cut off, such as older compute or clones.
- Do not claim no policy or policy function changed between two snapshots unless their history or a labelled capture shows it.
- Do not copy clear values, queried results or group membership into the record or commit them unless approved.
- Do not extend this Recipe to encryption, erasure, sensitivity labels, access auditing or per-relation masked views and grants.

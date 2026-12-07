---
id: governance-tag-driven-access-policies
title: Tag sensitive columns, bind access policies to the tags and show where approved that a new tagged column is covered
trigger:
  - Access policies are attached column by column, so each new sensitive column needs a new policy and a missed one is exposed.
  - Nobody can show which tags reach which policies, so a mistyped or edited tag can silently remove a column's protection.
  - An auditor asks whether a column added last week is protected and what each test person reads.
description: Author column tags and the policies bound to them as approved, hold a record of each column's tags, reaching policies and test-person treatment, report tag defects as approved, and show a newly tagged column covered by an unchanged policy where applying is approved.
pitch: Tag columns once, bind policies to the tags and, where applying is approved, show a new tagged column is covered with no new policy.
job_category: build
area: governance-cost
readiness: planned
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
  - Needs governed tags, a supported compute version and permission to read tags and policies as each test person.
  - Planned because no Vibedata capability yet creates governed tags or tag-bound policies from a column classification.
  - Only Databricks attribute-based policies are on the cookbook platform list; Snowflake and BigQuery tag policies are not.
  - A policy reaches a column by the governed tag name, or name and values, it lists; an uncovered value is reported.
  - Per-relation masked views and grants by kind of personal data are pii-classification-and-masking, not this Recipe.
  - Encryption, erasure, sensitivity labels and access auditing are outside this Recipe.
  - Assumes the lower-privilege audience has no storage-level read path that bypasses the policies.
  - Not yet assessed end to end on databricks.
related:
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

Deliver for <governed_relations> the column tags from <tag_vocabulary> and the access policies bound to those tags, as approved and held where a reviewer can change them, then hold a record of every governed column, the tags it carries, the policies that reach it and what each of <test_people> sees, and check on every build which policies are bound to tags and which to columns, reporting column-bound ones as approved. Report, failing the build or warning as approved and naming the column, a tag value outside the vocabulary, a tag recorded in <approved_tag_baseline> that is no longer carried, and personal data that no policy reaches, and report every untagged column for classification without treating it as safe. Show, where applying is approved, that a column added later and tagged within the approved policy scope is covered by the existing policies with no new policy, list the exceptions <privileged_audience> holds, and state what the record cannot show. Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open.

## Verified by

- Every governed column's tags and reaching policies are held for a reviewer, a tag set on a table or schema shown apart from one set on the column, and recompute from the catalog's own tags and policies.
- Each policy attached directly to a column is listed apart from tag-bound ones and handled as approved: kept, migrated to a tag or reported.
- The approved tags and tag-bound policies are authored where a reviewer can change them, and no new policy is bound to a single column.
- Where applying is approved, a column added later and tagged with an approved vocabulary value within the approved scope reads the treatment the existing policy gives it with each policy definition unchanged, otherwise coverage is reported unproven.
- Where applying is approved, each test person's treatment of each column and rows from each governed relation, clear, masked or filtered as approved, is read by querying as that person, or a named member or service principal standing in for a group, otherwise it is reported unproven.
- A tag value outside the vocabulary, a recorded tag the column no longer carries and a baseline entry whose column is gone are reported as approved, naming column and values, judged against the approved baseline alone.
- A column with no tag is reported for classification and never read as safe, and it fails or warns as approved when its name or type looks personal.
- A personal-data column that no policy applying to a lower-privilege audience reaches is reported as approved naming the column, an unreached tag that is not personal data is handled as approved, and a value no condition covers is stated uncovered.
- After a rebuild of a governed relation each column's tags are those recorded, or the mismatch is reported as approved and the relation is withheld from each lower-privilege audience only where that is approved.
- The exceptions the privileged audience holds are listed per policy in the record and are changed only as approved.
- The record states what it cannot show: a row filter's effect on rows unless queried as a person, tag changes made between builds, and policy history where the catalog keeps none, a definition capture before and after tagging being labelled as such.
- Where the policies are not applied, or not applied as approved, each person's effective access is reported unproven and the unapplied policies are reported as blockers to granting a lower-privilege audience access.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. Author the approved column tags and the policies bound to tag names, or names and values, and read the catalog's tags, vocabulary, policies and group membership to resolve for each governed column which policies reach it, which audience each applies to and which group each excepts. Hold the record and the approved tag baseline in the approved location, and make the checks run on every build with no check skipped when another fails. Show the newly tagged column against the unchanged policies, handle existing column-attached policies, rebuilt relations and untagged, out-of-vocabulary, edited-away and unreached tags as the approved policy says, state every limit the catalog cannot settle, and report access unproven where the policies are not applied and queried as each test person.

### Compose

- capturing-requirements
- generating-dbt-model
- running-dbt-in-sandbox
- verifying

### Ask first

- If unresolved, which relations are governed, including views, materialised views, clones, derived copies, relations added later and other environments, which tag names and values the organisation recognises, and which tag value each column carries?
- If unresolved, which tag name, or name and values, does each policy match, what does it mask or filter to, for which audience, with which excepted group, at which catalog, schema or relation scope, and may a tag on a table or schema reach its columns?
- If unresolved, which identities are the test people for each audience, including service principals and nested groups, and are owners and administrators subject to the policies?
- If unresolved, is applying the tags and policies on the platform approved, where may the test column live and is it removed afterwards, and where may queried results be kept and for how long?
- If unresolved, does a column with no tag fail or warn, which name terms or data types make it look personal, and what happens to a tag outside the vocabulary, a removed or changed recorded tag and a baseline entry whose column is gone?
- If unresolved, where is the approved tag baseline held, who may change it, and does a new tag value need a vocabulary entry and a policy before use?
- If unresolved, what happens to a policy already attached to a column, and when policies overlap or a column carries several tags, does the platform allow it, which treatment applies, or is it a conflict to report?
- If unresolved, which tags that no policy matches are personal-data tags to report as personal, which are only listed, and is a relation whose tags were lost withheld from the lower-privilege audience, and how?

### Guardrails

- Do not attach a policy to a column; bind it to a tag name, or name and values, so a new tagged column needs no new policy.
- Do not treat a column with no tag as not personal or as safe.
- Do not match a tag by prefix, wildcard or case folding unless the platform's policy does, and do not invent a tag value or vocabulary entry.
- Do not weaken, skip or downgrade a check beyond the approved failure or warning policy.
- Do not claim a policy masks or filters on the platform from a catalog snapshot or fixture; a queried identity standing in for a group counts only as that identity's result.
- Do not state a row count for a row filter's effect unless it was queried as that person.
- Do not change the catalog or the privileged audience's access beyond the approved tag, policy and test-column changes.
- Do not claim no policy changed between two snapshots unless the policy history or a labelled capture shows it.
- Do not copy clear values or queried results into the record or commit them unless approved.
- Do not extend this Recipe to encryption, erasure, sensitivity labels, access auditing or per-relation masked views and grants.

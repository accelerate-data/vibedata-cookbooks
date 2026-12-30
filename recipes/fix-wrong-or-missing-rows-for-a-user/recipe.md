---
id: fix-wrong-or-missing-rows-for-a-user
title: Find why row security gives a user too few, too many or no rows, and open a fix pull request or escalate the cause
trigger:
  - A user says a report or query shows too few rows, too many or none, and the load and tests behind it are green.
  - A manager or analyst sees another team's rows, or misses their own, after a move, a reorganisation or a policy change.
  - Someone proposes to give a user wider access to end a complaint, and nobody has shown which rule or record is wrong.
description: Trace a user's wrong or missing rows to the row policy, the entitlement, membership or hierarchy record, or the route past the policy behind them, compare the rows approved access gives with those the policy gives before and after a fix, list everyone else in scope it changes, and open a fix pull request or escalate the cause with evidence; the user confirms their own view.
pitch: Trace a user's wrong or missing rows to the rule or record behind them, then open a fix for review or hand the cause to its owner.
search_title: Fix wrong or missing rows for a user in row security
job_category: fix
area: governance-cost
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - row_security_policy
  - entitlement_table
  - group_membership
  - hierarchy_node
  - secured_relation
  - root_cause
  - escalation
works_with:
  platforms:
    - fabric_lakehouse
    - fabric_warehouse
    - redshift
    - databricks
    - snowflake
  tools:
    - sql
    - dbt
qualifiers:
  - Needs row security already defined for the relation, with its policy text and entitlement records readable.
  - Needs approved access stated outside the policy and the grants it reads; the user may supply it during the run.
  - Where a login cannot read the policies or their text, as on Redshift without a privileged role, use an export.
  - The affected user must check their own view; the agent does not sign in or query as them.
  - Stops at a pull request or a prepared escalation; a person lands it and applies any policy that builds do not.
  - Rows missing for everyone after a load belong to fix-volume-anomaly-after-successful-load.
  - Building row security belongs to row-security-from-entitlement-table; a new hierarchy, to hierarchy-security-bridge.
  - Keeping entitlements in step with HR belongs to entitlement-table-refresh; masked or hidden columns are out.
  - DuckDB and MotherDuck have no row policies, so they are excluded.
  - Complete outcome assessed for fabric_lakehouse only; the other listed platforms remain unassessed.
related:
  - row-security-from-entitlement-table
  - hierarchy-security-bridge
  - entitlement-table-refresh
  - access-regression-gate
  - access-review-pack
  - one-access-rule-across-consumer-channels
  - fix-volume-anomaly-after-successful-load
evidence:
  features:
    - diagnosing
    - generating-dbt-model
    - verifying
    - shipping
  evals: []
---

## Prompt

Find why <affected_users> see <reported_symptom> when they read <secured_relation>, and fix the cause where this repository holds it. For each user, work out the rows they should read from <approved_access>, and the rows the row policy gives them now from its own text and the entitlement, membership and hierarchy records it reads. Name the policy, record, missing record or route past the policy that drives each wrong row, and why it is wrong. Open a pull request that fixes each cause the approved boundary lets this repository fix, show, as approved, each user's rows before and after, list everyone else in the approved scope whose rows the fix changes, and count anyone outside it as unchecked. For a cause held elsewhere, such as an identity provider, a workspace role or a route past the policy, change nothing here and prepare an escalation with the evidence. Where the policy already gives a user the approved rows, say so, fix nothing here and name what else could explain the complaint. Say which results were read from the platform, and as whom, and which were worked out; each user's own view stays unproven until they confirm it.

## Verified by

- For each user the result names each policy that applied, or none, and why each row is wrong: policy text, a policy dropped, disabled or not applied, a grant, membership or hierarchy record, or a route past policy. A gap between deployed and repository policy is named; unseen policies are unproven.
- The rows each user should read come from the approved access, not from the policy or records in question; where that is silent, out of date or contradicts itself, they follow the approver's recorded answer, labelled so, or are reported undecided.
- The rows before and after come from running the policy as deployed, state and text (else the repository's, labelled), and as fixed, over the old and new records, never from the approved access; compared as sets with the approved rows. What cannot be read as approved is unproven, not a match.
- The rows before reproduce each complaint, or the result says it was not reproduced and what was checked, such as the sign-in used, the time or a filter in the report.
- Every missing or extra row is traced to a cause, or to each of several; one nothing explains is reported inconclusive, with no fix shipped for it. Rows a user could read against the approved access are marked as exposed, with who is to be told.
- With the fixes applied, each user's rows equal the approved rows, except rows listed as still wrong, each with its open or held cause and owner, or marked inconclusive, undecided or unproven.
- Everyone in scope whose rows a fix changes is listed with rows gained and lost, by name or masked key as approved, and checked against the approved access; a fix found to go against it is not shipped. Anyone else it reaches, or left unproven, is counted as unchecked; it ships only if accepted.
- Rows with a blank or unknown entity value are judged against the approved rule; the result counts them, or says the count is unproven, and says, by name or count as approved, who reads them and why.
- Each fix changes only what its cause requires and leaves no moment without the policy, or names that moment, and a check that reads the shipped policy and records fails on the faulty version and passes on the fixed one, or, as approved, the result says why none applies.
- An unapproved route past the policy, a cause outside the approved boundary, or a policy whose text the repository does not hold, gets no change or workaround here; its escalation names the cause, the evidence, the owner and what that owner should check or change.
- A user whose worked-out rows already match the approved access gets no fix; the complaint stays open, naming what else could explain it, such as a bypass, a cached copy, a report role or an old sign-in, and who checks it. A dispute about the approved access itself goes to its owner.
- Each result says whether it was read from the platform, and as which login, or worked out; no user's own view is called confirmed before they confirm it; the result says whether the fix is in force, who must still apply it and whether the next build keeps the policy.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, sources and approved requirements. Start from the complaint: who, which relation, by which route and sign-in, and when. Read the policy as deployed where the login can, else from the repository or a supplied export, and compare the two. Then read the grants, membership and hierarchy records it uses, and any route past it. Check early whether your own login is held to the policy: a filtered read hides the rows you need, so take the secured relation from a read the policy does not filter, such as an approved policy-free copy or another engine's approved read; without one, report the rows unproven. An empty policy list may mean your login cannot see policies. Derive the approved rows first and separately, then run the policy's own text for each user and compare the sets, because a wrong record can be valid in form and pass every test. Work out the same comparison for everyone in scope, since one wrong record or rule usually moves others too. Decide fix or escalation per cause against the approved boundary; a copy that another system refreshes is corrected there. Where approved, apply the policy off production and read it as your own login holding one user's entitlement at a time, before and after, then remove those test entitlements. That shows the policy works, not what the user sees. Stop at the pull request or the prepared escalation, and name who must apply the fix, who must confirm it and what stays unproven.

### Compose

- diagnosing
- generating-dbt-model
- verifying
- shipping

### Ask first

- If unresolved, what states the approved access for these users, apart from the policy and the grants it reads, who signed it off, and who settles it where it is silent, out of date or contradicts itself?
- If unresolved, what does a grant reach (its own node, or everything under it), how do several grants combine, do groups nest, and do dated, delegated or deny rules apply, judged at what time?
- If unresolved, who reads a row whose entity value is blank or unknown, or that no grant reaches, and which identities or routes may read past the policy (owners, administrators, service or report identities, copies, file reads), each as an approved bypass or a finding for its owner?
- If not given, which sign-in, report and route did each user use, which key ties that sign-in to the grants and directory records (and how are case or renamed logins matched), does the report add its own filter or role, and does a shared or service login stand in for them?
- If unresolved, which causes may this repository fix (the policy, a grant, a hierarchy record), which records are copies owned elsewhere, who owns each outside cause, who is told of rows wrongly exposed, and may one fix ship while another stays open or without a check?
- If unresolved, whose rows are in scope beyond the users who complained, what states their approved access, who accepts a fix that reaches people left unchecked, and may one that changes other people's rows ship once it matches the approved access, or does it need its own approval and notice?
- If unresolved, may the policy be applied off production with a temporary test entitlement for your own login, who applies the fix where builds do not, and who asks each user to confirm?
- If unresolved, may the agent read or copy the secured rows past the policy, where may a copy live, who may read it and for how long; and may names, row values or access lists appear in the pull request, an escalation or a check, or only counts and masked keys?

### Guardrails

- Do not widen a grant, group or policy to end a complaint; a fix gives a person only what the approved access gives, and one that reaches people left unchecked ships only where that is accepted.
- Do not take the policy, the current grants or another user's rows as proof of what is approved.
- Do not treat rows or a policy list read through a login the platform filters as the full set, and do not read or copy the secured rows past the policy unless approved.
- Do not claim what a user sees from the policy text, a worked-out result or your own login's read.
- Do not edit a copy of a directory, HR or other source to make a user's rows appear; the owner corrects the source.
- Do not settle a question the approved access leaves open; record the answer as the approver's decision.
- Do not change, disable or drop a policy in production, or run grants there; hand those steps to the person who may.
- Do not leave a test entitlement, test policy or unfiltered copy in place past its approved use; one that cannot be removed is reported as open, with its owner.
- Do not call the fix in force because it was merged, or for a route the policy does not govern, such as a direct file read.
- Do not commit or post real names, row values or access lists beyond the record being corrected unless approved.

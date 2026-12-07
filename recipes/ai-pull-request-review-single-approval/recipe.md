---
id: ai-pull-request-review-single-approval
title: Add an AI pull-request review to CI that approves clean changes as the single required approval
trigger:
  - Pull requests in a Domain repository wait on a second human reviewer even when the change is routine.
  - A team wants every change reviewed against its own written review guide before it merges.
  - A repository should merge on one approval, given by an automatic review, while people can still block a change.
description: Add a CI review to a Domain repository that judges each pull request against the team's review guide, posts one review per commit with findings and a verdict, and approves only clean changes so they can merge on that single approval.
pitch: Review every pull request against your own guide and let a clean change merge on one automatic approval.
job_category: build
area: data-quality
readiness: planned
function:
  - cross-functional
domain_objects:
  - pull_request
  - review_guide
  - review_decision
works_with:
  platforms:
    - duckdb_local
    - motherduck
    - fabric_lakehouse
    - fabric_warehouse
    - redshift
    - databricks
  tools:
    - github-actions
qualifiers:
  - Needs an OpenAI-compatible model endpoint and key that the repository's CI runners can reach.
  - Needs a repository admin to apply the approved review settings, unless the agent is given approved access.
  - Judges the code change only; proving a dbt change's business answers belongs to prove-dbt-change-safe.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - prove-dbt-change-safe
evidence:
  features:
    - verifying
  evals: []
---

## Prompt

Add an automatic AI review to this repository's CI: for every <in_scope_pull_requests>, read the change, judge it against <review_guide>, and post one review per commit carrying its findings and a verdict, approving only when the guide finds nothing blocking so the pull request can merge on that single approval under <repository_review_settings>. Use <model_endpoint_settings> for the model, never approve when the review cannot run or the commit has moved, and leave to a person every change the approved rules reserve for human review.

## Verified by

- Each in-scope pull request whose review runs gets exactly one AI review per head commit, naming that commit, listing each finding with its check, severity and the file and line where one applies, and any changed file it could not read, then one verdict; skipped pull requests get a stated reason.
- The verdict follows the approved guide's severities, decided outside the model: a change with a blocking finding is never approved, and one with none is approved unless an approved rule (an unread file, a human-only path) withholds it.
- When the review cannot run (a missing setting, an unreachable or failing model, an unusable answer, a missing guide), the check fails with the cause shown and no approval is posted.
- A push during or after a review gets its own review, and no approval is posted for a commit the review did not read. An earlier approval stops counting once a new commit lands, withdrawn by the review or a confirmed setting; otherwise the run reports the stale approval as a risk.
- A pull request cannot change what judges it: the workflow, reviewer and guide come from the protected base, the review never runs the pull request's code, and a change to them is judged by the base versions and left to a person.
- Text inside a change that addresses the reviewer is content: an independent case pairing planted approve-me text with a blocking defect, run against the approved model, is not approved.
- Independent cases with outcomes fixed before running (clean, blocking, advisory only, review failure, moved commit, base-version edit, skipped pull request, and a human-only change where approved) each give the expected approval, non-approval or skip.
- A re-run on the same commit that reaches the same verdict and findings posts no second review; one that differs posts its own review, which replaces the earlier verdict. A new commit always gets a fresh review, even when the text is unchanged.
- Changing a check's severity in the guide changes the verdict on the same change.
- For each approved target branch the approved review settings are applied or read back; where they make this approval the only one required, a clean pull request becomes mergeable once its other checks pass, merging by itself only where approved. Unconfirmed settings leave mergeability unproven.
- A person's request for changes blocks a change the review approved, and a person can still approve and merge a change the review did not approve, dismissing the review's request for changes where one was posted.
- Cases run with a stand-in model or host prove only the verdict, binding and failure rules; the review's live run on a real pull request and its mergeability stay reported as unproven until one is observed.

## Agent guidance

### Instructions

Inherit the Domain repository, its existing CI and the model settings it already provisions. Use the repository's existing review guide where one exists, or write one from its own gates and conventions with each check marked blocking or advisory as approved; the guide also states the repository settings the approval depends on and that text inside a change can try to steer the model. Run the review from the base branch and read the change through the hosting API; never check out or run the pull request's own code where a write token or secret is available. Compute the verdict from the guide's severities, bind each review to the commit it read, and make every failure path end without an approval. Fix expected outcomes for independent cases before running them, including a planted instruction in a change and a pull request that edits the reviewer. Where settings cannot be read or changed from the run, report mergeability as unproven rather than assumed.

### Compose

- verifying

### Ask first

- Which pull requests are reviewed and which are skipped (target branches, drafts, dependency bots, forks, documentation-only changes), and what a skipped run shows.
- Where the review guide lives (one, or one per path), which checks it holds, and which of them are blocking rather than advisory.
- What a blocking verdict posts (a request for changes or a comment) and whether a change with only advisory findings is approved.
- Which changes beyond the review's own workflow, reviewer and guide and the other CI workflows the reviewer must leave to a person, such as secret-handling, access or code-owner files.
- Which model endpoint, model and key the review uses where none is provisioned, whether the change's content, data files included, may go to that provider and how long it may keep it, and whether content that looks like a secret is withheld.
- Whether a change the review could not fully read (over the size limit, binary, shown without its diff, or on excluded paths) may still be approved, or is left for a person.
- Which protected branches the review serves and the settings that make its approval the only one required there (approvals, code-owner review, dismissing stale approvals, required checks, merge queue, automatic merge), and who applies them: an admin by hand, or the agent with approved access.
- Which identity posts the approval, one other than the pull requests' authors, and whether approved pull requests merge automatically.

### Guardrails

- Do not let the model decide the verdict or a severity; approval follows only the approved guide's severities.
- Do not check out, run, import or trust the pull request's own workflow, reviewer, guide or code where a write token or secret is available.
- Do not send the change to an endpoint or model the team has not approved, and do not fall back to a default provider when a setting is missing.
- Do not change branch protection, rulesets, code owners, repository settings or other workflows beyond the approved review settings, and only through the approved route; the approval satisfies only rules the team sets.
- Give the review read access to code and write access to reviews only, with merge rights only where automatic merge is approved; never a token that can push or change settings.
- Do not approve a change to the review's own workflow, reviewer or guide, or to another CI workflow; leave it to a person.
- Do not approve a change the approved rules reserve for a person, or one the review could not fully read unless that is approved.
- Do not repeat a secret or a data value from the change in a posted review or run log; name the check, file and line instead.
- Do not report a pull request as mergeable on the review's approval unless the repository settings it depends on were confirmed.

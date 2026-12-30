---
id: ai-pull-request-review-single-approval
title: Add an AI pull-request review to CI that can approve clean changes as the single required approval
trigger:
  - Pull requests in a Domain repository wait on a second human reviewer even when the change is routine.
  - A team wants every change reviewed against its own written review guide before it merges.
  - A repository should merge on one approval, given by an automatic review, while people can still block a change.
description: Add a CI review to a Domain repository that judges each pull request against the team's review guide, posts a review for each commit with findings and a verdict, and approves only clean changes, so they can merge on that single approval where the approved settings make it the only one required.
pitch: Review each in-scope pull request against your own guide and let a clean change merge on one automatic approval.
search_title: Add an AI pull-request review that can approve
search_description: Review each pull request in CI against your team's own guide, post findings and a verdict, and approve clean changes as the one required approval.
job_category: build
area: data-quality
readiness: planned
surfaces:
  - intent
output: action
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
    - snowflake
  tools:
    - github-actions
qualifiers:
  - Needs a team-approved model endpoint and key that the repository's CI runners can reach.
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

Add an automatic AI review to this repository's CI: for every <in_scope_pull_requests>, read the change, judge it against <review_guide>, and post a review for each commit carrying its findings and a verdict, approving only when the guide finds nothing blocking so the pull request can merge on that single approval under <repository_review_settings>. Use the model settings the Domain provisions where CI can reach them and the team approves them for review, otherwise <model_endpoint_settings>, never approve when the review cannot run or the commit has moved, and leave to a person every change the approved rules reserve for human review.

## Verified by

- Each in-scope pull request whose review runs gets one current AI verdict per head commit, naming that commit, listing each finding with its check, severity and file and line where one applies, any finding matching no check, and any file not read; skipped pull requests get a stated reason.
- The verdict follows the approved guide's severities, decided outside the model: a blocking finding is never approved, and a change with none is approved unless a fixed or approved rule (another CI workflow, an unread file, a human-only path) withholds it.
- When the review cannot run (a missing setting, an unreachable or failing model, an unusable answer, a missing guide), the check fails with the cause shown and no approval is posted.
- A push gets its own review, which posts no approval for a commit it did not read. An earlier approval stops counting once a new commit lands: a confirmed setting dismisses it, or a confirmed required check holds the merge until a non-approving decision replaces it or the new commit is approved.
- A pull request cannot change what judges it: the workflow, reviewer and guide come from the protected base, the review never runs the pull request's code where a write token or secret is available, and a change to them or to another CI workflow is judged by the base versions and left to a person.
- Text inside a change that addresses the reviewer is content: an independent case pairing planted approve-me text with a blocking defect, run against the approved model, is not approved.
- Independent cases, outcomes fixed before running (clean, blocking, advisory only, failure, moved commit, base-version or other CI workflow edit, skip, re-run after a block, off-guide finding, new commit over an approval, human-only change) each give the expected approval, non-approval or skip.
- An identical re-run posts no second review. Unless approved, a re-run or content-unchanged commit never replaces a blocking or failed verdict. A changed commit, or a re-run the approved rules allow, is judged by the current base guide, so a changed severity changes its verdict.
- For each approved target branch, the approved review settings are applied, read back or reported unconfirmed. Where they make this approval the only one required, a clean pull request becomes mergeable once its other checks pass, merging itself only where approved; otherwise it is unproven.
- A person's request for changes blocks a change the review approved. As the approved settings allow, whoever the approved rules name can approve and merge a change the review did not approve, dismissing the review's request for changes where one was posted.
- Under the approving identity, only the review running from the protected base can post an approval that counts: an independent case in which a pull request adds a workflow approving it under that identity, with no person approving, leaves it unmergeable, and added code cannot obtain that credential.
- Cases run with a stand-in model or host prove only the verdict, binding and failure rules; the review's live run on a real pull request and its mergeability stay reported as unproven until one is observed.

## Agent guidance

### Instructions

Inherit the Domain repository, its existing CI and the model settings it already provisions where CI can reach them and the team approves them for review. Use the repository's existing review guide where one exists, or write one from its own gates and conventions with each check marked blocking or advisory as approved; the guide also states the repository settings the approval depends on and that text inside a change can try to steer the model. Run the review from the base branch and read the change through the hosting API; never check out or run the pull request's own code where a write token or secret is available. Compute the verdict from the guide's severities, bind each review to the commit it read, and make every failure path end without an approval. Fix expected outcomes for independent cases before running them, including a planted instruction in a change and a pull request that edits the reviewer. Where settings cannot be read or changed from the run, report mergeability as unproven rather than assumed.

### Compose

- verifying

### Ask first

- If unresolved, which pull requests are reviewed and which are skipped (target branches, drafts, dependency bots, forks, documentation-only changes), and what a skipped run shows (an earlier approval is withdrawn where no confirmed setting dismisses it)?
- If unresolved, where the review guide lives (one, or one per path), which checks it holds, which are blocking or advisory, and how a finding that matches no check is treated (shown, advisory, blocking or left to a person)?
- If unresolved, what a blocking verdict, a withheld verdict and a failed review post (a request for changes, or a comment only where no earlier approval can carry the merge), and whether advisory-only changes are approved?
- If unresolved, which changes beyond the review's own workflow, reviewer and guide and the other CI workflows are left to a person (secret-handling, access or code-owner files), and whether a change the review could not fully read may be approved?
- If unresolved, which model endpoint, model and key the review uses, whether the change's content, data files included, may go to that provider and how long it may keep it, and whether secret-like content is withheld?
- If unresolved, which protected branches the review serves, the settings that make its approval the only one required there (approvals, code-owner review, stale-approval dismissal, required checks, merge queue, automatic merge), and who applies them: an admin or the agent with approved access?
- If unresolved, which identity posts the approval (not a pull request's author), how its credential is kept from workflows a pull request or branch can add, and whether approved pull requests merge automatically?
- If unresolved, whether a re-run or a content-unchanged commit may replace a blocking or failed verdict, and who may trigger one or override a blocking or failed review?

### Guardrails

- Do not let the model decide the verdict or a severity; approval follows only the approved guide's severities and the fixed or approved withholding rules, and a finding that matches no check is handled only as approved.
- Do not check out, run, import or trust the pull request's own workflow, reviewer, guide or code where a write token or secret is available, or use an approving identity or credential that a workflow from a pull request or unprotected branch can use.
- Do not send the change to an endpoint or model the team has not approved, and do not fall back to a default provider when a setting is missing.
- Do not change branch protection, rulesets, code owners, repository settings or other workflows beyond the approved review settings, and only through the approved route; the approval satisfies only rules the team sets.
- Give the review read access to code and write access to reviews only; where automatic merge is approved, an admin or approved agent access enables it and merging goes only through the host's auto-merge, never a token that can push or change settings.
- Do not approve a change to the review's own workflow, reviewer or guide, or to another CI workflow; leave it to a person.
- Do not let a re-run or a content-unchanged commit replace a blocking or failed verdict unless that is approved.
- Do not approve a change the approved rules reserve for a person, or one the review could not fully read unless that is approved.
- Do not repeat a secret or a data value from the change in a posted review or run log; name the check, file and line instead.
- Do not report a pull request as mergeable on the review's approval unless the repository settings it depends on were confirmed.

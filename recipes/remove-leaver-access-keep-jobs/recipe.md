---
id: remove-leaver-access-keep-jobs
title: Remove a leaver's platform access without stopping the jobs they own
trigger:
  - Someone is leaving, and their access to the data platform must go.
  - Someone has left, and nobody knows which jobs, schedules or tables still run under their name.
  - A nightly job stopped after a person's account was closed, and the rest of what they owned is still at risk.
description: List the roles, grants, group memberships and tokens a leaver holds and the jobs, schedules and objects they own. Give each item an approved new owner or retire it, prove that what stays still runs, then remove the access, in that order unless an earlier cut-off is approved. Read it back and name anything that could not be checked.
pitch: Find everything a leaver owns and can reach on the data platform, hand over their jobs first, then remove the access and check it is gone.
search_title: Remove a leaver's access without stopping their jobs
job_category: maintain
area: data-platform
readiness: planned
surfaces:
  - doctor
output: action
function:
  - cross-functional
domain_objects:
  - user
  - platform_role
  - access_token
  - job
  - schedule
works_with:
  platforms:
    - fabric_lakehouse
    - fabric_warehouse
    - snowflake
    - redshift
    - databricks
    - motherduck
qualifiers:
  - Needs an operator whose own sign-in can read and change access and ownership on each platform in scope.
  - Needs each new owner to be available, because some platforms let only that person take an item over.
  - Blocking the person's sign-in belongs to the team that runs the identity provider, not to this Recipe.
  - Vibedata access is bulk-update-vibedata-users; a Domain's entitlement table is entitlement-table-refresh.
  - A change to pipeline code, or to a deployment that sets the owner, goes to an Intent.
  - Planned until a Vibedata release has Doctor commands for all listed platforms and keeps Doctor Recipes out of Intents.
  - No run on any listed platform has yet handed over a job and removed the access end to end.
related:
  - bulk-update-vibedata-users
  - entitlement-table-refresh
  - access-review-pack
  - access-drift-reconciliation
---

## Prompt

Remove the access that <leaver> holds on <platforms_in_scope> without stopping the jobs they own. First change nothing: list every role, direct grant, group membership, token and other sign-in key they hold, and every job, schedule, connection and object they own or that runs with their sign-in. Show how you read each one, and name what you could not check. Propose for each item a new owner or sign-in, a copy under a new owner where ownership cannot move, or retirement, and for each access when it can go. Wait for my approval of that list. Then hand over the items. Where the platform lets only the new owner take an item over, tell that person exactly what to do and wait. Prove that each item meant to keep running still runs without the leaver. Only then remove the approved access, unless I approve an earlier cut-off that names the jobs it may stop and any unchecked area it accepts. Read everything again and report what is gone, what remains and what nobody could check.

## Verified by

- The list names each access, each owned item and each item, whoever owns it, that runs with the leaver's sign-in or token, with its platform, how it was read and whether access is direct or through a group. Any kind that could not be read is listed as not checked with its reason, never as none.
- The list equals one worked out separately from the platform's own records. An item whose owner the platform does not show is marked owner unknown, with any other evidence of who owns it, and is not left out.
- Nothing changed before the operator approved the list, and every change made is on the approved list.
- Each listed item ends in exactly one state: handed over, moved off the leaver's sign-in, replaced by an approved copy, retired as approved, or open with its reason and who has it next. An item that must keep running stays open until its run, or its copy's run, is proven.
- For each item handed over or replaced, the owner read back from the platform is the approved one. Where the platform does not show an owner, the new owner's confirmation is recorded and labelled as a confirmation, not a reading.
- Schedules, connections, saved credentials and called items each have their own line; a pipeline's handover never counts as theirs. A copy holds what the original held, what used the original uses the copy, and the two never both run for the same work unless approved.
- Each item reported as still running has, since its handover, move or replacement, completed a run started in its normal way, without the leaver's sign-in, token or permissions. Other proof counts only where approved, and is labelled. A run started by hand leaves the schedule labelled unproven.
- An item that was failing, paused or disabled before the handover is shown as such. It is not enabled, run or called proven unless that was approved.
- No access that an item needs was removed before it was retired, or was handed over, moved or replaced and, where it must keep running, proven. The only exception is an approved earlier cut-off that names the items that may stop and any unchecked area where unknown items may stop.
- Read again after the removal and any platform delay, the leaver holds only access approved to stay, in every kind that could be read, and each user approved to be disabled or deleted reads back so. Access or items new since the approved list stay open until approved and dealt with.
- The new owners and the jobs gained no access beyond what the approved list gives them, and each resource that needs an administrator or owner still has one.
- The final report gives each access and item its state before and after, the reason for any that remains, including a shared secret the leaver knew, and what was not checked. It calls access removed only for the platforms and kinds of access read again.

## Agent guidance

### Instructions

Start with reads only. Match the leaver by the platform's own user identifier, not by display name. Read lists to the end. Look for what runs with the leaver's sign-in as well as what they own: the run-as user, the schedule's owner, connections, saved credentials and tokens used by other people's jobs. Check the current platform documentation for how each kind of item changes owner, because an administrator role on a workspace is not ownership of its items. On Fabric, most items are taken over by the new owner in the portal, schedules stay with the old owner, and a warehouse has its own take-over call. On Databricks, check both the job's owner and its run-as user, because jobs can fail once that user is deactivated or deleted. On Snowflake, roles own most objects, and a task runs with a role or as a named user. On Redshift, ownership must move before a user can be dropped, and in every database. On MotherDuck, removing a member deletes their databases for good, so rebuild them under the new owner first; deprovisioning keeps the databases but ends the member's tokens. Record the prior state and last run of each item before touching it. Just before each change, read the item again and stop on that item if it differs from the approved list. Hand over, prove, then remove, unless an earlier cut-off is approved. When a person says a step is done, read the result yourself. Where code or a deployment would set the old owner or access again, create an Intent with the findings.

### Compose

- capturing-requirements
- diagnosing
- verifying

### Ask first

- Which accounts belong to the leaver, including administrator, guest or shared ones, and which platforms, workspaces, accounts and databases are in scope?
- When must the access end, and does a late handover or something that could not be checked delay it, or does the access go anyway, with which jobs and unchecked areas at risk?
- Who becomes the owner of each item, or the sign-in it runs with: a named person, a service identity or, where the platform uses them, a role or group that someone still holds, with what access, and which items are retired instead, by whom and after how long?
- What proves that an item still runs: its next normal run, or an approved run now, given what an extra run could load, send or cost?
- Should an item that was already failing, paused or disabled be handed over as it is, repaired in an Intent or retired?
- Does removal mean taking away the access, disabling the platform user or deleting it, what happens to the leaver's personal workspace, private files and unshared work, and where may any copy be kept, by whom and for how long?
- Which access stays, for whom and until when, and what happens to access that comes through a group, a shared account or a secret other people also use?
- Do you approve this exact list, and who may receive a report that names these people and their access?

### Guardrails

- Never change ownership or access before the operator approves the exact list, and ask again if the list, a new owner or the timing changes.
- Never remove access first to see what breaks.
- Never say that an administrator role or workspace membership hands over the items in it.
- Never sign in as the leaver, use their token or ask anyone for their password. Do not get around a refusal by another route.
- Never take an item over in the operator's own name because the new owner is not available, unless the operator is the approved owner.
- Never delete a user, workspace, database or item when only the removal of access was approved. Say first what a deletion destroys and that it may not be undone.
- Never remove or change a group's own access, or another member's place in it, in order to remove one person.
- Never show the value of a token or secret, and never revoke one that a running job uses before its replacement works, unless an approved earlier cut-off covers that job, by name or as part of a named unchecked area.
- Never treat a refused, partial or empty answer as proof that no access or owned item exists.
- Never say that the person can no longer sign in anywhere. A disabled platform user shows that for that platform only; the rest is for the identity provider's records to show.

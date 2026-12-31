---
id: remove-unused-platform-access
title: Remove platform access that nobody has used, each with its owner's decision
trigger:
  - Access to the data platform only grows, and reviews end with a report but nothing is removed.
  - Old accounts and tokens still work, and nobody can say when each one was last used.
  - A security review asks for proof that unused accounts, tokens and grants are taken away.
description: Take a dated list of who holds which role and grant, add the tokens, and give each line a last-use date or mark it not recorded. Where a complete record shows no use in the agreed period, ask its owner to keep or remove it, then remove what the owner approves and read it back. Yearly and emergency access never goes by the time rule alone, and a record shorter than the period is never proof.
pitch: Check who still uses the access on a dated list, ask each owner to keep or remove what nobody used, and take away only what they approve.
search_title: Remove unused data platform accounts, tokens and grants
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
  - service_identity
  - access_token
  - platform_role
  - access_grant
  - last_use
works_with:
  platforms:
    - fabric_lakehouse
    - fabric_warehouse
    - snowflake
    - redshift
    - databricks
    - motherduck
qualifiers:
  - Needs a dated list of roles and grants, made separately; accounts and tokens with no grant are not on it or covered.
  - Needs an operator whose own sign-in can read use records and remove access on each platform in scope.
  - No use found needs a complete use record as long as the period; on Fabric and Redshift, usually kept audit logs.
  - No listed platform was found to record a grant's last use; it is judged by its holder's use of what the grant reaches.
  - Which rows and columns each audience sees, with sign-off, is access-review-pack.
  - Removing one leaver's access, and handing over the jobs they own, is a separate job.
  - Vibedata's own users are bulk-update-vibedata-users; a Domain's entitlement table is entitlement-table-refresh.
  - Access that code or a deployment grants again goes to an Intent.
  - Planned until a release has Snowflake and MotherDuck Doctor commands, longer replies and no Doctor Recipes in Intents.
  - Complete outcome assessed on no listed platform yet.
related:
  - access-review-pack
  - access-drift-reconciliation
  - bulk-update-vibedata-users
  - entitlement-table-refresh
---

## Prompt

Start from <access_list>, a dated list, with its gaps, of who holds which role and grant on <platforms_in_scope>. Find the access on it that nobody has used in <unused_period>, and remove only what its owner approves. Change nothing yet. Check its date, gaps, and places new or gone since. Do not rebuild it; if missing or too old, stop. Ask all open questions before you read use. Then write a call list: for each kind of access in each place, the calls for the date it was given, its last use, its tokens and what depends on it, each with the vendor page you opened, or from memory. Make every call and note its real answer there. Return the list as a file with columns for those results, a line for each account, token and saved credential, and: used, no use found, too new to judge or not recorded; possible yearly or emergency access; what removal does and whether it can be undone. Say "no use found" only where a complete record covers the whole period. Write each owner's questions and wait: keep, with a reason, or remove. No reply means it stays. Just before each removal, check again for use. Remove only what was approved, read it back, and report what was removed, kept or left open.

## Verified by

- Every line of the supplied list is in the file once, unchanged, with the added columns filled or marked left out with the approved reason. The listed identities' accounts, and the tokens and saved credentials found for them, have their own lines, tokens and credentials by label and date only.
- The file states the list's date, what the list could not cover, and each place that is new or gone since. Access that is not on the list is named as not covered, never as reviewed.
- Each line not left out has a last-use date with its record, no use found with the records and days read, too new to judge, or not recorded with the reason: no such record, one shorter than the period, switched on too late or leaving out this kind of use, or a read refused, failed or not approved.
- The call list has no call left untried, except one that needed approval and did not get it, marked so. Each shows the vendor page opened or that it is from memory, its time and real answer, and for a use record the days covered, its delay and what it leaves out. Every refusal reported is in it.
- No use found appears only where the records together cover the whole period and every way that access can be used, by every member of a group. A grant's date is labelled as its holder's use of what the grant reaches, never as use of the grant itself.
- Each line not left out has the date the access was given, from the platform or a grant event in the records, or says neither shows it. Access given within the period, or a longer approved age, is too new to judge and not proposed for removal. A date that may be a failed sign-in is named as such.
- What depends on an access names the job, schedule, connection or owned object that was read, or says none found after a read, or not recorded with the refusal. A guess is labelled. Where code or a deployment is found to grant the access again, the report says that its removal will not last.
- Each owner question gives in its own words, not by pointing to the file, the holder and the access by platform identifier, what depends on it, and whether its use or the date it was given is unknown. The report names each place with only one administrator.
- Each line with no use found, or put to its owner for another reason, ends removed as approved, or kept with a named owner and a reason. One with no decision, or whose removal failed, was partial or was stopped by a guardrail, is shown as open with its state, and the work is not reported as complete.
- Each removal has the approved owner's dated decision for that exact line, made knowing whether it is yearly, seasonal, emergency or long-leave access, as the approved person confirmed. Where use was not recorded, the owner decided knowing that, and not because of the period.
- Just before each removal the line and any use record it has were read again; a changed or used line went back to its owner. Read again after the platform's delay, each access reported removed is gone or disabled as approved, and this work changed nothing that was not approved.
- No job, schedule, connection or owned object found to depend on a removed access lost it, unless its owner approved that. What could not be read is named as a risk, not as safe. Each place still has an administrator. Every name and count in the report comes from the file.

## Agent guidance

### Instructions

Write the call list as a file before its first call. Open vendor pages one at a time, only for calls you doubt. Save each answer as it arrives, in parts if it times out. Before approval, use only calls that read. Read settings, such as logging, with no filter: a wrong one prints a blank. Repeat each blank that way before you write the file. Ask at each resource; asking its subscription can hide grants. In each listed place, read jobs, schedules with their owners, connections and owned objects, to the last page. With one script, add the columns under new names, check that no list value changed, compare places and holders by identifier, and write the questions in full. Have it write the report from that file too: every count, used line and place with one administrator. Answer with that report, no count from memory. Snowflake keeps a year; object access needs Enterprise, and secondary roles have their own column. Databricks audit events are regional; lineage misses reads. Fabric activity events go back 28 days and miss some OneLake access: use audit records already exported, and OneLake diagnostics if on; a connection shows its credential's last use. Azure roles and app secrets have dates; activity logs omit most reads: use kept resource logs. An Entra sign-in is not platform use. Redshift needs exported audit logs and IAM last use. MotherDuck query history names the user. With no removal call, tell an administrator what to do. If code would grant it again, offer an Intent.

### Compose

- capturing-requirements
- verifying

### Ask first

- How old may the list be, which of its lines are left out, such as built-in roles or the identities Vibedata uses, and does a place that is new since then stop the work until there is a new list, or is it only named as not covered?
- What counts as use (a failed sign-in never does), what period without it counts, is it the same for every kind of access, and how much older than that period, if at all, must access be before it is judged?
- Who decides for each access, such as the holder's manager or the owner of the data, and who decides when no owner is found, or the owner is the holder or has left?
- Which access is yearly, seasonal or for emergencies, or belongs to someone on long leave, and who confirms it?
- Where use is not recorded or a read is refused, will someone supply kept logs, should its owner be asked whether it is still needed, or does it stay as it is?
- Does removal mean disabling, revoking or deleting, is there a wait before deleting, and what happens to anything the identity owns? For access through a group, does the person leave the group, who decides, and what else does it open? Who restores access if something stops?
- How are owners asked, by you or by me, by when must they answer, who follows up when they do not, and when is kept access looked at again?
- Who may see the file and the raw records, which show when named people worked, where may they be kept, and for how long?

### Guardrails

- Never remove, disable or change access before its owner has approved that exact line, and ask again if the line changes. Silence is not approval.
- Never call access unused because a record is short, empty, partial, delayed or refused, or because the holder did not sign in by one route.
- Never call a read refused or impossible when you did not make that exact call; a refused call says nothing about another one. A blank or "not found" answer may mean a wrong call or filter: check the page, repeat it unfiltered, and never report a blank as none.
- Never remove the last administrator of anything, and never remove an emergency account without the approval of the person who answers for that platform.
- Never take away a whole group's access because one member did not use it, or one member's place because the group's grant looks unused. Never make a change that also removes other access, inside or outside the platform, unless each access it reaches is named and approved. Never remove a deny.
- Never call a grant open to everyone, such as one to PUBLIC or the whole tenant, unused without a record of everyone it reaches. Never say a person lost access while another route on the list, such as a group, still gives it; name that route to the owner and in the report.
- Never delete an identity when only its access was approved to go.
- Never show any part of a token, key or secret, and never use one to test whether it still works.
- Never contact an owner, send the file, open an Intent, switch on logging or start a search that the platform saves, such as an audit search, without approval, and never give yourself more access to read a record.

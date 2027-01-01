---
id: run-production-jobs-as-service-identity
title: Move production jobs from people's sign-ins to service identities
trigger:
  - Production jobs run under the name of the engineer who built them, and would stop if that person left.
  - A schedule stopped because its owner had not signed in, and nobody knows how many others could do the same.
  - An audit asks for proof that no production job, item or connection depends on a person's sign-in.
description: Find each production schedule, item and connection in scope that runs with a person's sign-in. Move each approved one to a service identity that has only the access its work needs, naming any that must be wider, and prove a run under that identity. Whatever stays with a person is listed with its owner and reason, and whatever could not be read is named.
pitch: Find every production job that runs as a person, move it to a service identity with the least access the platform allows, and prove that it still runs.
search_title: Run production jobs as a service identity
job_category: maintain
area: data-platform
readiness: planned
surfaces:
  - doctor
output: action
function:
  - cross-functional
domain_objects:
  - service_identity
  - scheduled_job
  - schedule
  - source_connection
  - job_run
works_with:
  platforms:
    - fabric_lakehouse
    - fabric_warehouse
    - snowflake
    - redshift
    - databricks
    - motherduck
qualifiers:
  - Needs an operator whose own sign-in can read jobs, run identities and access on each platform in scope.
  - Needs someone who may create service identities and grant access; Fabric tenant settings must also allow them.
  - Some moves must be made while signed in as the service identity, by a person or automation that already holds it.
  - Items that cannot move are recreated under the service identity or stay as approved exceptions.
  - A change to pipeline code, or to a deployment that sets the run identity, goes to an Intent.
  - Removing a person's own access is a separate job; this Recipe takes no access away from people.
  - Vibedata's own automations are outside this Recipe; its users are bulk-update-vibedata-users.
  - Planned until a Vibedata release has Doctor commands for all listed platforms and keeps Doctor Recipes out of Intents.
  - No run on any listed platform has yet moved a job and proven it end to end.
related:
  - access-review-pack
  - access-drift-reconciliation
  - bulk-update-vibedata-users
---

## Prompt

Move the production work on <platforms_in_scope> that runs with a person's sign-in to service identities, without stopping it. First change nothing: write one file with one row, never grouped, for each production schedule, item and connection: its full identifier, the identity it really runs with, how you read it, and what it calls. Finish every read, code and run history included, before you stop; retry in smaller parts what timed out or was cut; name what stays unread. Then ask every open question together. In the file, for each row tied to a person or unknown, propose the service identity, the exact access it needs, where and why, who moves it and how, how to go back, and what will prove it; or propose an exception with an owner, reason and review date. Wait for my approval of that list. Have access given, move items in approved order, each proven before what depends on it moves, or with it where one run identity covers both. Where only the service identity can make the change, write the exact steps for whoever holds it, wait, and read the result yourself. Read every identity again. Report what moved with proof, what still runs as a person and why, and what nobody could check.

## Verified by

- One file has a separate line for each production schedule, item and connection in scope with its platform identifier, the identity it runs with, whether that is a person, a service identity, a role or unknown, and how and when that was read. What was left out is named with the approved reason.
- The list equals one worked out separately from the platform's own records. A place, kind of item or identity that could not be read is listed as not checked with its reason, never as running under a service identity. A read that timed out or was cut is "not checked" only if smaller reads failed.
- The run identity is the one the platform's documentation says a run uses, such as the last editor of a schedule or a separate run-as setting. Where the owner differs, both are shown. An item that would stop when its owner leaves still depends on a person, whatever it runs as.
- Each schedule, item, called item, connection and saved credential has its own line and result. Moving a job never counts as moving what it calls or the sign-in stored in its connection. Owning a connection does not show whose key it stores: unless something else does, that is unknown.
- Nothing changed before the list was approved, and every identity, grant and move made is on the approved list. For each job, the list names the tables, files and services its code or settings use, and what could not be read. A keyword search, or one text for jobs whose code differs, is not reading.
- Each item that ran as a person, still depends on one or has an unknown identity ends in one state: moved and proven, replaced by an approved copy and proven, approved exception with owner, reason and review date, or open with its reason and who has it next.
- Each item called moved or replaced has completed, or was used by, a run after its last change, started in its normal way, and the platform's record shows the service identity, or the approved role. Other proof counts only where approved, and is labelled. A run by hand leaves the schedule unproven.
- The proving run did the item's approved work: what it wrote or refreshed is there and passes the approved check. A run marked successful that wrote nothing is not proof, unless having nothing to do is shown to be right. Unless approved, a copy holds what the original held and readers keep access.
- The access of each service identity, read back with what it gets through groups and roles, equals the approved list, and each entry names the work that needs it and where that work is. Access that is wider than the work needs, or could not be read, is named, and least access is then not claimed.
- Read again at the end, no person is the run identity of a moved item, its schedule or its connections, or an owner it would stop without, except one on its own line as an approved exception or open, and any later save by a person that took it back is reported as open.
- Each schedule keeps its times, time zone, settings and enabled or paused state unless a change was approved. What used an original now uses its copy, or is listed as open with who changes it. An original and its copy never both run for the same work unless approved.
- The final report gives each item's identity before and after, its proof, and counts that equal the list. It claims that no work runs as a person only for places and kinds read in full, with exceptions and unknowns beside it. It names who renews each identity's secret and by when, or none or unknown.

## Agent guidance

### Instructions

Note from current platform documentation which identity each kind of run uses, which call shows it and how it changes. Read lists to the end in small batches, save each answer and build the file by script, not by hand. Before proposing access or proof, read each job's code to name what it reads and writes. On Fabric, a scheduled notebook runs as whoever last saved its schedule, and one in a pipeline as whoever last changed the pipeline, unless its activity's connection sets another identity. Where the last save sets the identity, the service identity must make it. The owner stays the same: a warehouse has a take-over call and a lakehouse a beta assign-identity call, but only a person can take over most items: recreate those or list an exception. A workspace's Livy session list names who submitted a notebook run; its job run records name nobody, so a pipeline without a notebook needs other proof. A notebook with no session under its own id is unknown, unless its schedule or caller shows who runs it. On Databricks, set the run-as identity, not the owner; pipelines have their own, and a query shared to run as its owner ignores the job's. On Snowflake, a task usually runs with its owner role; look for tasks and outside tools that run as a user. On Redshift, check each scheduled query's role and how it signs in. On MotherDuck, ownership cannot move: recreate the item under a service account. Before each change, save the item's settings; stop if they differ from the approved list.

### Compose

- capturing-requirements
- diagnosing
- verifying

### Ask first

- Which platforms, workspaces, accounts and databases are in scope, which outside tools start or deploy their items, and what makes a schedule, item or connection production, including report refreshes and ones that are paused or failing?
- Which service identities may be used, existing or new, one for all jobs or one for each group of jobs, who creates and owns them, and who holds and renews their secret? Does a shared or generic user account count as a person or a service identity?
- What access may each identity get, at which level where the platform cannot grant only what the job needs, and who approves and gives it?
- What proves each move: the next normal run or an approved run now, given what an extra run could load, send or cost, and which check shows that the work was done?
- When may each item change, in which order, and how long may it be paused? If its proving run fails, does it go back to the person's sign-in, and who does that?
- Which items may stay with a person, including those that only a person can take over, who owns each exception, why, and when is it reviewed?
- Where an item cannot move, may it be recreated under the service identity, what happens to the original and its history, and who must point their reports or jobs at the copy?
- Do you approve this exact list, who may see the files, which name people, their jobs and settings, and may any be kept outside this chat, where and for how long?

### Guardrails

- Never create an identity, give access, or change an item, schedule or connection before the operator approves the exact list. Never ask for that approval while something readable in scope is unread, and ask again if the list changes.
- Never ask for, show or save a password, token, key or other secret, in the chat or in a file. Where code or settings hold one, record only where it is.
- Never call an item moved because you saved it. Read who it runs as after every save, because on some platforms the save itself makes the operator the run identity.
- Never copy a person's access to a service identity, and never give it an administrator role to make a failing run pass. Report the missing access and ask.
- Never reuse an identity that other work depends on, or widen its access, without saying which work shares it.
- Never call an item moved because its owner changed, or on a run started by hand unless that proof was approved. Its schedule then stays unproven.
- Never enable, run or repair an item that was paused or failing unless that was approved.
- Never delete an original before its copy is proven and the deletion is approved. Say first what is lost.
- Never remove a person's access, or disable their account, as part of this work.
- Never treat a refused, partial or empty answer as proof that nothing runs as a person.

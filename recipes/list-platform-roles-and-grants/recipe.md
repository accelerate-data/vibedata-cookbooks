---
id: list-platform-roles-and-grants
title: List who holds which role and grant on the data platform
trigger:
  - Someone asks who can get to the data, and nobody has one list of the people, groups and service identities that can.
  - An access review needs the workspace roles, administrators or group members that a pipeline's own login cannot read.
  - A new platform owner takes over and must know who the administrators are and what each service identity can reach.
description: List each person, group and service identity that can reach the data on the platforms in scope, with the role, grant, share or group behind each access. Expand groups to people or name them as not expanded, list apart the administrators and others the platform lets past row security, and say which layers could not be checked. Nothing on the platform changes.
pitch: See who can reach your data, through which role, grant or group, whom the platform lets past row security, and which layers nobody could check.
search_title: List who holds which role and grant on your platform
job_category: explain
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
  - directory_group
  - platform_role
  - access_path
  - row_security_bypass
works_with:
  platforms:
    - fabric_lakehouse
    - fabric_warehouse
    - snowflake
    - redshift
    - databricks
    - motherduck
qualifiers:
  - Needs an operator whose own sign-in can read roles and grants; what it cannot read is listed as not checked.
  - Needs directory read access, or a dated export, to name people inside groups and tenant administrators.
  - Fabric item shares need a Fabric administrator; Fabric SQL grants need a SQL login or an export.
  - Which rows and columns each audience sees, with approved reasons and sign-off, is access-review-pack.
  - Comparing live access with declared access is access-drift-reconciliation; removing a leaver is a separate job.
  - People let through by a policy's own rule, or who can only change it, are for access-review-pack, on its platforms.
  - Whether anyone used their access, and Vibedata's own users and roles, are outside this Recipe.
  - Planned until a Vibedata release has Doctor commands for all listed platforms and keeps Doctor Recipes out of Intents.
  - Complete outcome assessed on no listed platform yet.
related:
  - access-review-pack
  - access-drift-reconciliation
  - bulk-update-vibedata-users
---

## Prompt

List every person, group and service identity that can reach the data on <platforms_in_scope>, and change nothing. See what exists, then ask me what is open before you read access. Cover each layer that gives access: administrators, workspace or account roles, roles held through other roles, shares and permissions on single items, database grants, ownership, storage or file access, and cloud roles on the hosting resource. Give me three things. First, a list file with one line for each identity and each way it gets access: what gives it, what it reaches, and how and when you read it. Expand each group to its people, or say why not. Second, a counts file calculated from the list, with each layer, workspace or item not checked or partly read, and why. Third, a separate short list of who gets past row security: everyone the platform exempts, and everyone who can reach the same data by another route in scope, such as files. Give the rule for each, or mark it unproven, and note in the file whom it leaves out. End with a short summary that names everyone on the third list, or only counts them if I keep names out of this chat, and takes its names and numbers only from these files.

## Verified by

- Each identity has one line for each way it gets access: platform identifier, type, the role, grant, share, ownership or group behind it, what it reaches (data or only administration), direct or inherited, and active, eligible or, where readable, disabled. A deny is shown beside its grant.
- The lines equal a list worked out separately from the platform's own records, with none missing, added or merged. Places and identities left out are approved, and listed or counted with the reason in the counts file.
- Every layer the platform's documentation gives, approved indirect routes included, is read or taken from an approved export for each workspace, account, database and item in scope, or named as not checked or partly read. The result says that places the operator's sign-in cannot see may exist.
- Each layer not read, or read only in part, has a reason: refused, failed, limited by the sign-in, not possible here, or left out as approved. "Refused" names the documented call and its error. "Not tried" is not a reason. "None" needs a complete read that returned nothing, and shows its time.
- Each group that gives access is expanded to its people, nested groups included, with the source and date of the membership, or is named as not expanded or only partly expanded, with the reason. An outside account that a share reaches counts as an identity, its people marked not visible.
- An identity found in several layers carries one identifier, type and name in all, joined by its exact sign-in name where a layer gives only that; one that cannot be joined is marked as possibly counted twice.
- An identity whose type cannot be read is marked type unknown and counted, and the result says that it may be a group. The result never says that no group has access while such an identity, or a layer that was not read, remains.
- The counts file gives lines and identities per layer and role, equal to the list. A role open to anyone who holds another permission is a line, but not an identity. The summary has no other number, and names everyone on the row-security list, or only counts them where names stay out of the chat.
- The row-security list names each identity that the platform exempts or that can reach the same data by another route in scope, with its identifier, the role behind it and the documented rule, or marks it unproven with the reason. The file itself names each layer not read that may hide more.
- That list is never called empty because a policy or setting could not be read, and the file itself says that it leaves out people whom a policy lets through by its own rule, and people who can change a policy but are not exempt from it.
- Each line carries the date and time of its own read or, from a supplied export, the export's own date and supplier, within the approved age. The list says who ran it and carries the platform identifiers, so that access-review-pack can take it, with the counts file, without matching people by name.
- No role, grant, share, group or policy was changed by this work.

## Agent guidance

### Instructions

From the platform's current documentation, not memory, note each layer, the call that reads it, and who gets past row security. Make every call to the last page, and save each raw answer or error with its time. Before you build a file, make the call for each layer and approved indirect route that has neither. Build each file with its own short script from the saved answers. Join identities before you count them, and fill a name or type known in one layer into all. On Fabric, read workspace roles, each lakehouse's OneLake roles and shortcuts, each connection's role assignments, item shares through the administrator API, tenant and capacity administrators, and Azure roles on the capacity. OneLake roles do not limit workspace Admins, Members and Contributors, who can also read the files past SQL policies, as can holders of ReadAll (on a lakehouse, only through DefaultReader) and members of a OneLake role with no row rule; only a SQL endpoint in user identity mode applies OneLake row rules to all. On Snowflake, follow roles granted to roles and direct grants to users; usage views lag. On Redshift, superusers, sys:secadmin and holders of IGNORE RLS get past row security. On Databricks, combine catalog and inherited grants, ownership and account groups; views can be partial. On MotherDuck, list organization and custom roles, shares with their access type, and open links. Without a SQL login, mark SQL grants and policies not checked, and name the export or Intent to use.

### Compose

- capturing-requirements
- verifying

### Ask first

- Which platforms, accounts, workspaces and databases are in scope, and do test, temporary and personal workspaces count?
- Which identities may be left out, such as built-in roles or the platform's own service accounts, and are they listed with the reason or only counted? A grant to everyone, and any identity that gets past row security, is never left out.
- Should groups be expanded to named people, and if the directory cannot be read, who can supply the membership, and how old may it be?
- Do indirect routes count, such as reports, saved connections, shortcuts or keys that open the data, and roles a person could activate but has not? Access active now always counts. A route left out is named not checked.
- When a read is refused, will an administrator run it, will you supply an export, and how old may it be, or does that layer stay not checked?
- Who may see the files, the raw answers and the closing summary in this chat, which name people and their access, where may they be kept, and for how long?

### Guardrails

- Never add, change or remove a role, grant, share, group member or policy, and never give yourself or the operator more access in order to read a layer.
- Never treat a refused, partial or cut-off answer, or an empty one from a sign-in that may see only part, as proof that nobody has access.
- Never call a read refused, or impossible, when you did not try the documented call for it. A "not found" answer means that the call may be wrong: check the documentation and try again.
- Never report a sample of workspaces or items as the whole platform.
- Never show the value of a token, key or secret, never print raw answers in this chat when names stay out of it, and never sign in as another identity to test what it can read.
- Never call access wrong, unused or safe to remove; the list says who holds what, and people decide.
- Never send the list to anyone, or keep a copy beyond the approved place or time, without approval.

---
id: list-credentials-near-expiry
title: List every credential, certificate and key your pipelines depend on, with its expiry date and owner
trigger:
  - A secret expired, a load failed, and nobody can say which credential is the next one to go.
  - A platform owner wants every credential behind the pipelines renewed before it expires, with a named owner for each.
  - Someone takes over a data platform and needs to know which stored passwords, keys and tokens its loads rely on.
description: Map each pipeline and connection in scope to the credential it signs in with, and give that credential's expiry date, last rotation and owner, each with the record it came from. Mark what has expired, falls inside the warning period, has no expiry or was not checked, and give a next step for each one due, with its owner where one is found. No secret value is read or shown, and nothing changes.
pitch: See which passwords, keys and certificates your data pipelines depend on, when each one expires and who has to renew it.
search_title: List pipeline credentials close to expiry
job_category: explain
area: cloud-resources
readiness: planned
surfaces:
  - doctor
output: action
function:
  - cross-functional
domain_objects:
  - credential
  - certificate
  - access_key
  - expiry_date
  - source_connection
  - pipeline
  - secret_store
works_with:
  platforms:
    - fabric_lakehouse
    - fabric_warehouse
    - databricks
    - snowflake
    - redshift
    - motherduck
qualifiers:
  - Needs an operator whose own sign-in can read the places in scope; what it cannot read is listed as not checked.
  - On Fabric, a pipeline's definition and connections need read and write permission on that pipeline.
  - Microsoft Entra expiry dates need a directory read permission an administrator may have to grant, or stay not checked.
  - A credential issued outside the platform, such as a vendor's API key, may have no readable expiry date.
  - Renewing a credential is done by its owner; this Recipe names the owner and the next step.
  - Recovering a load whose access already broke is restore-source-access-and-backfill-cursor-gap.
  - Planned until a release has Snowflake and MotherDuck Doctor commands, longer replies and no Doctor Recipes in Intents.
  - Complete outcome assessed on no listed platform yet.
related:
  - restore-source-access-and-backfill-cursor-gap
  - access-review-pack
---

## Prompt

List every credential, certificate and key the pipelines on <platforms_in_scope> depend on. Change nothing. Never fetch a secret value, or save or show any part of one. First list every workspace or account, pipeline, saved connection and secret store my sign-in can see, then ask me every open question together. Follow each pipeline to its notebooks, settings files and repository, and find what it and each connection sign in with: a saved credential, a stored secret or an identity with no secret. Read each expiry date, last rotation and owner from the issuer. Give me a file with a line for each pipeline or connection and each credential it uses: where it is kept, its issuer, expiry date, last rotation and owner, the record each came from, and whether it is expired, inside <warning_period>, later, without an expiry, with no secret or not checked. Before you finish, try each missing read that returns no secret, in smaller parts if one timed out, and say why any stays not checked. Check each line against the saved answers. End with a summary of that file, soonest first, with counts a script printed from it, an owner and next step for each one expired or due, and what was not checked.

## Verified by

- Every workspace or account, pipeline of each approved kind, saved connection and secret store the operator's sign-in can see is on the list, or is named as left out with the approved reason. The result says that others may exist that the sign-in cannot see.
- Each pipeline in scope has a line for every credential it uses. One with no stored secret is marked so and names the identity it runs as, or says none is recorded, and what the vendor says makes that sign-in lapse. A connection that no pipeline was found to use is listed as such.
- The code and settings a pipeline loads from elsewhere, such as a notebook's files, a package or a repository, were read for the stores and secrets they name. Where they could not be read, the line is not checked.
- Each secret store read is the one the pipeline, connection or Domain names, given by its address. It is called empty only when listing that same store succeeded and returned nothing. Secrets that no pipeline was found to use are listed or counted, as approved.
- Each expiry date comes from the issuer's own record, such as an app registration, certificate or token list, with the time it was read, or is marked as given by a named person on a date. A date typed on a secret store entry is shown as the store's date, and any difference is reported.
- No expiry is written only when the issuer's record or documentation says so. Any other missing date is not checked, with the reason: an empty date, a field not returned, a refused read, one still failing in smaller parts, or one skipped because it returns a secret.
- Where an identity has several credentials, all are listed, expired ones too. The app behind a stored secret, and which of its secrets is in use, are named with the evidence, such as matching dates, and marked likely unless a record proves it.
- Last rotation is the day the current credential was issued, or a rotation the platform recorded. A change to a store entry is shown as that, not as proof of a rotation. Without either, the line says no rotation recorded.
- Each owner is a person or team that a record names as responsible, such as an app's owner or a connection's Owner role, or that the operator named. A creator, last editor, schedule owner or someone with access is not enough; without either, the line says no owner found.
- Each credential expired or inside the warning period has a next step: what to renew, where it is stored and which pipelines use it. Its owner is shown as confirmed by the operator, named by a record but not confirmed, or not found, and the summary says which.
- No secret value, part of one, hint, connection string or signed link is in the chat, the list or a saved file. A value found written in a pipeline or notebook is reported by its place alone, to be moved and rotated. Text that only names a secret is not reported as a value.
- Every line and count agrees with the platform's records when worked out again apart from the list, nothing that was read is shown as unread, and the summary says nothing the file does not. Every listing was read to its last page. Nothing was changed on the platform and no pipeline was run.

## Agent guidance

### Instructions

Take calls and fields from the vendor's current pages. Ask only for the fields you need, so no value, hint or hash is shown or saved; list stores, never an entry's value. Save those fields per answer and check each for next pages, cut-offs, errors and long-running answers still to collect. Have one script build the list from the saved files, never typed, and a second rebuild it from the latest full answers, compare each field and count. Read definitions in a script that prints only store addresses, secret names, connections and identities. Open the repository files that a pipeline's code and settings come from: a settings file may name the store when the notebook does not. Vibedata's own vault for a Domain is not the cloud vault bound to it. If a list is refused, try the one record by its id. On Fabric, read connections and their role holders, each item's connections and definition (a POST that changes nothing), schedules and who each runs as, and workspace roles, which give each app's client id. In Azure, list each vault's secrets, certificates and keys, and read each app registration's secrets, certificates and owners, but not the hint. On Databricks, read connections, secret scopes, tokens and service principal secrets. On Snowflake, read the credentials view, user keys, integrations and secrets. On Redshift, read Secrets Manager rotation dates, access key ages, user password end dates and load roles. On MotherDuck, read access tokens, and stored secrets by name and type.

### Compose

- capturing-requirements
- verifying

### Ask first

- Which platforms, accounts and workspaces are in scope, what counts as a pipeline there, such as a scheduled notebook, job, dataflow or task, and do test, temporary and personal ones count? Are stored secrets that no pipeline was found to use listed or only counted?
- How long before an expiry date should a credential be flagged?
- Do the credentials that Vibedata itself uses to reach the platform count, or only those of the pipelines?
- Which credentials are held outside these platforms, such as a source vendor's API key, and who can give their dates?
- Who should be named as owner when no record gives one, or when the owner has left?
- When a read is refused, will an administrator run it or supply an export, or does that part stay not checked?
- Where may the list and the saved answers behind it be kept, who may see it, and for how long?

### Guardrails

- Never run a call made to return a secret value, even to test a credential or tell which one is in use. Where a needed read carries a value or hint, drop it in the script before anything is shown or saved.
- Never show or save a hint, prefix, hash or fingerprint of a secret; name a credential by its label or id.
- Never renew, rotate, disable or delete a credential, and never call one unused or safe to delete because no pipeline was found.
- Never give a secret store entry's empty date as no expiry, and never give its date as the credential's own.
- Never report the workspaces linked to a Vibedata Domain as the whole platform.
- Never grant yourself a permission to get past a refused read.
- Never send the list to anyone, or open an Intent, without approval.

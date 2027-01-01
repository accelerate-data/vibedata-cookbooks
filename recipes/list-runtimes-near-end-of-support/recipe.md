---
id: list-runtimes-near-end-of-support
title: List every runtime close to its end of support, with the date and what runs on it
trigger:
  - A vendor announces that a runtime version is ending, and nobody knows which workspaces, clusters or jobs still use it.
  - A platform owner wants to plan this year's upgrades before a runtime stops being patched or stops running jobs.
  - Someone takes over a data platform and needs to know which versions it runs and how long each one is supported.
description: List each runtime, engine and client version that the platforms in scope are set to use or have used, with the vendor's end-of-support date, the page that states it and the workloads on it. Mark what is past its date, out of support, inside the warning period, without a published date or not checked, and offer to hand an upgrade to an Intent. Nothing on the platform changes.
pitch: See which runtimes on your data platform are close to losing vendor support, the date for each one, and which jobs and notebooks still depend on it.
search_title: List runtimes close to their end of support
job_category: explain
area: data-platform
readiness: planned
surfaces:
  - doctor
output: action
function:
  - cross-functional
domain_objects:
  - runtime_version
  - end_of_support_date
  - workspace
  - compute_cluster
  - workload
works_with:
  platforms:
    - fabric_lakehouse
    - databricks
    - snowflake
    - redshift
    - motherduck
qualifiers:
  - Needs an operator whose own sign-in can read the places in scope; what it cannot read is listed as not checked.
  - Run history covers only what the platform keeps, so a job that has not run lately may show only its setting.
  - On Fabric, a notebook's Python version or environment needs read and write permission on that notebook.
  - MotherDuck client versions need its Business plan and a role that can read the organization's query history.
  - Upgrades go to upgrade-engine-keep-files-readable; it does not list Snowflake or Redshift.
  - Versions pinned only in a repository, such as dbt or a local DuckDB, are checked in an Intent, not here.
  - Fabric Warehouse is not listed, because Microsoft's documentation shows no engine version that a customer manages.
  - Planned until a release adds Snowflake and MotherDuck commands and the surface check, and a doctor run passes.
  - Complete outcome assessed on no listed platform yet.
related:
  - upgrade-engine-keep-files-readable
  - upgrade-dbt-and-clear-deprecations
---

## Prompt

List every runtime, engine and client version in use on <platforms_in_scope>, and change nothing. First list every workspace, account and cluster my sign-in can see, then ask me every question that is still open, together, before you read versions. For each place, read the version it is set to use, any setting that overrides it, and the version its recent runs used, and label which is which. Find each version's end-of-support date on the vendor's own page. Give me a list file with one line per place, runtime kind and version, and one for each place not checked: the version, each way you know it, the workloads on it, every end date the vendor gives, the link, and whether it is past its date, inside <warning_period>, later, out of support with no date, without a published date or not checked. Include old versions nothing runs on, and deleted workloads that have run. Before you give me the list, have a second script check it against the saved answers, and correct it. Then have a script print a short summary from the finished file and the saved answers, soonest date first, with names, counts and what was not checked, and give me that. Offer to open an Intent for each upgrade I choose.

## Verified by

- Every workspace, account and cluster that the operator's sign-in can see has a line, even one that could not be read, or is named as left out with the approved reason. The result says that places the sign-in cannot see may exist.
- There is one line for each version of each runtime kind in each place. It names each source of the version (default setting, override or recorded run) and says whether each workload is set to it or ran on it. A default alone is never given as the version a workload ran on.
- Each workload that counts under the approved history rule is under the version of its latest recorded run, and any other it is set to or ran on in the approved period, with its last run date. No run found, or since deleted, is marked. Those left out are counted. An unknown version is not checked.
- Kinds of runtime with separate support dates, such as Spark, Python notebooks, serverless environments, container runtimes, functions, apps and client drivers, are listed separately. No workload is put under a kind it did not use, and each kind not read in a place is named.
- A version that is set somewhere but has no workload is still listed, with no workload found and the records that were searched. No workload found is written only when none is set to or ran on that version of that kind in that place. A version found nowhere has no line.
- The lines equal a list worked out separately from the platform's own records, with none missing, added or merged. Workloads that share a name stay separate. Every place and item was read to its last page or is listed as not checked, and the summary gives the number of runs read in each place.
- Each end date matches the vendor page linked on its line, with the date the page was read. The page is for the same product, cloud and version.
- Where the vendor gives more than one date, such as end of standard support, extended support and removal, all are shown and named. A date given as a month stays a month.
- Each line has one state: past its date, inside the warning period, later, out of support with no date, no date published or not checked. The state follows from the vendor's page, the approved date, warning period and reading of a month-only date, and the day of the check.
- Out of support with no date means that the page gives no date of the approved kind but says support has ended, such as below a minimum version. No date published means that it says neither. Any other date is shown. Not checked gives the call or page and the error, or why it was not read.
- For each version past its date, out of support or inside the warning period, the summary says what the vendor says happens once support ends. It is in date order, every count, name and statement in it matches the finished file and the saved answers, and each upgrade handed over names its Intent.
- No runtime, setting, environment, job or cluster was changed by this work. Any compute it started for a read is named, with the approval for it.

## Agent guidance

### Instructions

Take dates and calls from the vendor's current lifecycle and API pages, not memory. Save each raw answer with its time. Before building the list, have a script match the answers to every place and item to be read, look for next-page markers, cut-offs and errors, and fetch what is missing. Build the list by script, with items told apart by ID; one with no answer is not checked, never given the default. On Fabric, read each workspace's Spark settings, each environment's published Spark compute, which overrides the workspace default, the environment each notebook and Spark job uses, and each workspace's spark/livySessions, which also has deleted items and lakehouse sessions; a Python notebook is not on Spark: kernel_info in its definition, read by a POST that only reads, gives its version. On Databricks, read all-purpose, job, pipeline and past clusters, job settings, and the environment version of serverless jobs and notebooks. On Snowflake, read the runtime of functions, procedures and Streamlit apps, the Container Runtime of notebooks and ML jobs, and client driver versions in login history. On Redshift, read the cluster version and track, and dated features, such as Python functions and drivers. On MotherDuck, read each client's DuckDB version in query history. Before any summary, have a separate second script rebuild the lines and workloads from the answers; correct what differs and print each count. Give each approved Intent its version, places, workloads, dates and links.

### Compose

- capturing-requirements
- verifying

### Ask first

- Which platforms, accounts and workspaces are in scope, and do test, temporary and personal ones count?
- How long before an end date should a version be flagged, and when the vendor gives only a month, is the date its first or its last day?
- When a vendor gives several dates, such as end of standard support, extended support and removal, which one sets the state?
- How far back should run history go, and does a workload that has not run in that time still count?
- When a read is refused, will an administrator run it or supply an export, or does that place stay not checked?
- May a stopped cluster or warehouse, or a paused capacity, be started when a read needs one, which one, and up to what cost?
- Where may the list and the saved raw answers, which can hold notebook code, user names and addresses, be kept, who may see them, and for how long?

### Guardrails

- Never change a runtime, setting, environment, cluster or job, and never start compute for a read without approval.
- Never report the workspaces linked to a Vibedata Domain as the whole platform.
- Never say that an old version is not in use while a place in scope is unread; say which places were read.
- Never give an end date from memory, from a blog or from another vendor's schedule for the same software.
- Never pick one of several vendor dates without showing the others, and never show a month as a day; only the state and the date order use the approved reading.
- Never call a runtime, workspace or job unused or safe to delete because no run was found.
- Never give the summary before the second script has checked the finished list. Apart from the vendor's own words, never state a count, a name or what was read or not read unless a script printed it.
- Never record a call as refused or not found unless that exact call was made, with its address checked on the vendor's page.
- Never open an Intent, send the list or a raw answer to anyone, or keep either beyond the approved place and time, without approval.
- Never print a password, key or token found in a raw answer, such as in a notebook's code.

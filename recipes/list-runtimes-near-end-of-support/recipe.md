---
id: list-runtimes-near-end-of-support
title: List every runtime close to its end of support, with the date and what runs on it
trigger:
  - A vendor announces that a runtime version is ending, and nobody knows which workspaces, clusters or jobs still use it.
  - A platform owner wants to plan this year's upgrades before a runtime stops being patched or stops running jobs.
  - Someone takes over a data platform and needs to know which versions it runs and how long each one is supported.
description: List each runtime, engine and client version that the platforms in scope are set to use or have used, with the vendor's end-of-support date, the page that states it and the workloads on it. Mark what is past its date, inside the warning period, without a published date or not checked, and offer to hand an upgrade to an Intent. Nothing on the platform changes.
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
  - Doing the upgrade, with file and output checks, is upgrade-engine-keep-files-readable.
  - Versions pinned only in a repository, such as dbt or a local DuckDB, are checked in an Intent, not here.
  - Fabric Warehouse is not listed, because Microsoft's documentation shows no engine version that a customer manages.
  - Planned until a release has Snowflake and MotherDuck Doctor commands and keeps Doctor Recipes out of Intents.
  - Complete outcome assessed on no listed platform yet.
related:
  - upgrade-engine-keep-files-readable
  - upgrade-dbt-and-clear-deprecations
---

## Prompt

List every runtime, engine and client version in use on <platforms_in_scope>, and change nothing. First list every workspace, account and cluster my sign-in can see, then ask me every question that is still open, together, before you read versions. For each place, read the version it is set to use, any setting that overrides it, and the version its recent runs used, and keep these three apart. Find each version's end-of-support date on the vendor's own page. Give me a list file with one line for each version in each place, and one for each place not checked: the version, how you know it, the workloads on it, every end date the vendor gives, the link, and whether it is past its date, inside <warning_period>, later, without a published date or not checked. Include an old version even when nothing runs on it, and a workload that has run but has since been deleted. Compare the finished list with the saved answers and correct it, then end with a short summary, soonest date first, that takes its names from the file, and its date order and counts from a script that reads the finished file, says what was not checked, and offers to open an Intent for each upgrade I choose.

## Verified by

- Every workspace, account and cluster that the operator's sign-in can see has a line, even one that could not be read, or is named as left out with the approved reason. The result says that places the sign-in cannot see may exist.
- Each line says whether its version comes from a default setting, an override or a recorded run. A default alone is never given as the version a workload ran on.
- Each workload is under the version of its latest recorded run, and under any other version it is set to or ran on in the approved period, with the last run date of each. One with no run is marked no run found, one since deleted is marked deleted, and one whose version cannot be told is not checked.
- Kinds of runtime with separate support dates, such as Spark, Python notebooks, serverless environments, container runtimes, functions and client drivers, are listed separately, and no workload is put under a kind it did not use.
- A version that is set somewhere but has no workload is still listed, with no workload found and the records that were searched. A version found nowhere has no line.
- The lines equal a list worked out separately from the platform's own records, with none missing, added or merged. Workloads that share a name stay separate. A script showed an answer for every place and item, read to its last page, and the summary gives the number of runs read in each place.
- Each end date matches the vendor page linked on its line, with the date the page was read. The page is for the same product, cloud and version.
- Where the vendor gives more than one date, such as end of standard support, extended support and removal, all are shown and named. A date given as a month stays a month.
- Each line has one state: past its date, inside the warning period, later, no date published or not checked. The state follows from the approved date, the warning period and the day of the check.
- No date published means that the vendor's page was read and gives no date of the approved kind; any other date it gives is still shown and named. Not checked means that a version or page could not be read, and gives the call or page and the error.
- For each version past its date or inside the warning period, the summary says what the vendor says happens after the date. Its date order and every count in it were printed by a script from the finished file, and each upgrade handed over names its Intent.
- No runtime, setting, environment, job or cluster was changed by this work. Any compute it started for a read is named, with the approval for it.

## Agent guidance

### Instructions

Take dates and calls from the vendor's current pages, not memory, and follow them to the lifecycle pages. Save each raw answer with its time. Before building the list, have a script match the answers to every place and item to be read, look for next-page markers, cut-offs and errors, and fetch what is missing. Build the list by script, with items told apart by ID; one with no answer is not checked, never given the default. On Fabric, read each workspace's Spark settings, each environment's published Spark compute, which overrides the workspace default, the environment each notebook and Spark job uses, and the Spark sessions; a Python notebook is not on Spark: kernel_info in its definition, read by a POST that changes nothing, gives its version. On Databricks, read all-purpose, job and past clusters, job settings, and the environment version of serverless jobs and notebooks; a non-admin may see only some. On Snowflake, read the runtime of functions and procedures, the Container Runtime of notebooks and ML jobs, and client driver versions in login history; support and removal have separate dates. On Redshift, read the cluster version and track, and features with an end date, such as Python functions and drivers. On MotherDuck, read each client's DuckDB version in query history. Then have a separate second script rebuild the lines and workloads from the answers; correct what differs and print each count. Give each approved Intent its version, places, workloads, dates and links.

### Compose

- capturing-requirements
- verifying

### Ask first

- Which platforms, accounts and workspaces are in scope, and do test, temporary and personal ones count?
- How long before an end date should a version be flagged?
- When a vendor gives several dates, such as end of standard support, extended support and removal, which one sets the state?
- How far back should run history go, and does a workload that has not run in that time still count?
- When a read is refused, will an administrator run it or supply an export, or does that place stay not checked?
- May a stopped cluster or warehouse be started when a read needs one, which one, and up to what cost?
- Where may the list be kept, who may see it, and for how long?

### Guardrails

- Never change a runtime, setting, environment, cluster or job, and never start compute for a read without approval.
- Never report the workspaces linked to a Vibedata Domain as the whole platform.
- Never say that an old version is not in use while a place in scope is unread; say which places were read.
- Never give an end date from memory, from a blog or from another vendor's schedule for the same software.
- Never pick one of several vendor dates without showing the others, and never turn a month into a day.
- Never call a runtime, workspace or job unused or safe to delete because no run was found.
- Never open an Intent, or send the list to anyone, without approval.

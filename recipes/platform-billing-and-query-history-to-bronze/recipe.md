---
id: platform-billing-and-query-history-to-bronze
title: Land platform billing and query history as tables, kept for the approved period and checked against the platform
trigger:
  - A cost or usage question reaches back further than the platform still keeps its query history.
  - Cost attribution or cloud cost allocation needs billing lines and a query log as tables, and nothing loads them.
  - Billing lines are restated and queries are logged late, so a one-time export no longer agrees with the platform.
  - Nobody can say whether the usage history already saved has gaps.
description: Load the platform's billing records and query history, with run or object-access history where approved, into tables on an approved cadence, pick up late and restated records, keep them for the approved period, agree each closed period with the platform's own record, and report every period that cannot be shown complete.
pitch: Keep billing and query history as tables for as long as you approve, with each closed period checked against the platform and every gap reported.
search_title: Keep platform billing and query history as tables
job_category: build
area: ingestion
readiness: supported
surfaces:
  - intent
output: action
function:
  - it-finops
domain_objects:
  - billing_line
  - query_log_entry
  - job_run
  - bronze_table
  - load_log
  - reconciliation_report
works_with:
  platforms:
    - motherduck
    - fabric_lakehouse
    - fabric_warehouse
    - redshift
    - databricks
    - snowflake
qualifiers:
  - Needs an identity that can read the platform's billing records and query history; the two often need separate access.
  - Records the platform dropped before the first load cannot be recovered.
  - Billing that arrives only as exported files belongs to file-drop-to-bronze.
  - Stops at the landed tables; attribution, allocation, budgets and tuning are separate outcomes.
  - Complete outcome assessed for fabric_lakehouse only; the other listed platforms remain unassessed.
related:
  - cost-attribution-by-model-job
  - finops-cloud-allocation
  - api-to-bronze-incremental-contract
  - database-tables-to-bronze
  - file-drop-to-bronze
  - retire-unread-models-sources-exposures
evidence:
  features:
    - capturing-requirements
    - generating-orchestration
    - verifying
  evals: []
---

## Prompt

Land the billing records and query history of <platform_scope>, with run history or object-access history where approved, as tables in the current Intent, and define the load that keeps them current at the approved cadence. Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. Establish how late each source publishes, how long and how many records it keeps, and what it leaves out, then set the cadence and the re-read window so that no record expires unread between loads, or name where the approved cadence allows it. Land each record once under its approved key, pick up late and restated records on a later load, remove records only under the approved retention rule, and restrict query text, user names and cost to the approved audience before they are first loaded. Agree each closed period with the platform's own record at the approved measure and tolerance, and report every period that is incomplete or cannot be shown complete.

## Verified by

- Each approved record type is a table at its approved grain, and no approved key occurs twice, including after the same window is loaded again.
- For each closed period the source still holds and retention keeps, every id it lists is saved, and current billing lines and totals per unit and currency match the approved figure. A missing id, or a gap above tolerance, is listed and the period reported not agreed, or the load fails, as approved.
- A period is closed only after the approved delay, and an open one is never reported as agreed. One whose source expired before it was checked is unproven; an earlier agreement stands with the date it was checked.
- A record that arrives late or changes inside the approved re-read window, such as a run that finishes or a restated charge, is right after the next complete load, under the approved restatement rule, with no duplicate; what a later change would miss is stated.
- A record that first appears, changes or is withdrawn in a period already agreed is reported against that period, and the report survives a load that later fails.
- Where records may have expired or been cut off by the source's limits before they were read, the load reports a possible gap with its scope and period; a first load is marked as such, and a quiet source alone is not a gap.
- A failed or refused read is recorded with its scope and never counts as coverage; whether it fails the whole load follows the approved rule. The next successful load covers all since the last complete one that the source still holds, a part-finished load included, with no loss or duplicate.
- Records past the approved retention, query text included, are gone from every table or listed as awaiting removal. Inside the retention period, none is removed because its source expired it, and a withdrawn one follows the approved rule. Older table versions or backups still holding them are named.
- Query text, user names and cost are returned to the approved audience and refused to others, checked as each role on each read path in scope; a role or path that could not be checked is reported as not proven.
- The load definition carries the approved cadence, and the outcome shows that no source limit is reached between two loads at the observed peak rate, or names each scope where one could be; whether the schedule is on is stated.
- The tables carry the fields the approved consumers need, such as ids, times, amounts, unit, currency, account or workspace, resource, tags, invoice reference and job or model references, or the outcome names each one the source does not provide.
- The outcome states what each source leaves out, such as work on another engine, system queries, truncated text, or accounts and workspaces found but not loaded, and that records the source never listed cannot be detected.

## Agent guidance

### Instructions

Inherit the Intent's context and approved requirements. Read each source before proposing rules: its grain and key, the time field it can be filtered on, how late records appear, how records change, how long it keeps them, any cap on the number returned, the role it needs, whether a weaker role gets a partial answer instead of an error, and what it leaves out. Take those limits from the platform's current documentation; report a source the identity cannot read as blocked, not as empty. Confirm that what came back spans the period asked for, and find the longest period and the request rate the source allows. Propose the cadence from the busiest scope, and start each read from the last complete load rather than from today. Set up the approved access rule before the first load of query text, user names or cost. Record for each load the scope, window, rows read, added and changed, and its outcome. Check a closed period by reading the saved tables back and comparing them with a fresh read of the source, never with the loader's own copy. Show a late record, a changed record, a repeated load, a failed read, a part-way failure, a possible gap and the retention rule, using controlled records where the real source offers none, and keep those records out of the approved tables. Make the loader's own queries identifiable, because they appear in the history it loads. Leave the schedule off until its owner approves it, and report untested cases as incomplete verification.

### Compose

- capturing-requirements
- discovering-source-schema
- add-or-update-source
- generating-orchestration
- ingestion-data-testing
- verifying

### Ask first

- If unresolved, which record types are kept (billing, invoices, query, run or object-access history), for which accounts, workspaces or warehouses, whether new ones join automatically, how renamed or deleted ones are shown, and which consumers must be able to use them?
- If unresolved, how long each record type is kept, from which date the period counts, whether query text and user names have a shorter period, and whether removal needs a separate approval?
- If unresolved, who may read query text, user names and cost, on which read paths, in which region or workspace each is stored, and whether text is kept in full, masked or left out?
- If unresolved, when a period counts as closed for each source, in which time zone, and how far back each load re-reads for late records?
- If unresolved, which platform figure billing must agree with (metered usage, billed cost, invoice), at what grain, currency and tolerance, and how credits, tax and adjustments are treated?
- If unresolved, whether a restated, changed or withdrawn record is replaced, marked or kept in versions, which version counts in totals, what identifies a record where the source's id is missing or repeats, and what the load does when the platform adds, renames or retypes a field?
- If unresolved, how often each record type loads, which identity runs it, who turns the schedule on, and what the load may cost?
- If unresolved, whether a possible gap, a refused scope or a closed period that does not agree fails the load or is published with the failure shown, and who is told?

### Guardrails

- Do not report a period as complete because the load succeeded or the row counts match.
- Do not read a missing permission, a partial answer or an empty one as no usage.
- Do not let a source's record cap, paging or time filter drop records without reporting it.
- Do not load query text, user names or cost before the approved access rule is in place, or copy real ones into test files, the repository or a log that rule does not cover.
- Do not delete landed records for any reason other than the approved retention or restatement rule.
- Do not add or convert amounts across currencies or usage units without an approved rate, or plug a difference from the platform's figure.
- Do not widen an identity's access, turn on a schedule or change a platform setting without its owner's approval.
- Do not present sample or controlled records as the platform's real usage.

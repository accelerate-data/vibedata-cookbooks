---
id: catch-up-missing-or-late-file-drop
title: Hold file-drop reports while a delivery is missing or incomplete, then catch up with exactly-once proof
trigger:
  - An expected file in a recurring drop never arrived, and reports built on the drop published the period anyway, partial or empty, with nothing to show it was incomplete.
  - Several late deliveries landed at once, or out of order, after an outage, and nobody can show every expected period was loaded once, none skipped and none doubled.
  - A delivery arrived but does not agree with its own control count, or the vendor re-sent it, and reports kept using it as complete.
description: Fix the reports built on a recurring file drop so a period whose deliveries are missing or fail their completeness check is held as approved and raised as a gap, late deliveries are published as gaps close and the approved hold allows, and every published period is shown to hold each record placed in it exactly once, with periods already published across a gap handled as approved.
pitch: Unless released, stop reports publishing a missing or incomplete period, raise the gap, and catch up late files with proof nothing was skipped or doubled.
search_title: Recover missing or late files without double counting
job_category: fix
area: ingestion
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - bronze_table
  - delivery_status_report
  - reporting_period
  - dbt_model
  - reconciliation_report
  - fix_pull_request
works_with:
  platforms:
    - duckdb_local
    - motherduck
    - redshift
  tools:
    - dbt
    - dlt
qualifiers:
  - Needs the drop's existing load, its delivery statuses and a record of each file it landed.
  - Needs a Vibedata dlt file route for the drop, which only the listed platforms have today; cloud buckets have none.
  - Needs each delivery to state its own completeness, such as a control file with a record count.
  - Needs the relations built on the drop that consumers read, or the approved new ones to be held.
  - Stops at a fix pull request and a catch-up step a person runs; production is not rerun.
  - Holds what is built on the drop; changing what the load lands belongs to file-drop-to-bronze.
  - Readiness-gated scheduled builds and table age limits belong to readiness-gated-orchestration and source-freshness-sla.
  - Covers file drops; late data from an API or a database is outside this Recipe.
  - Complete outcome assessed for duckdb_local only; motherduck and redshift remain unassessed.
related:
  - file-drop-to-bronze
  - readiness-gated-orchestration
  - source-freshness-sla
  - bounded-partition-backfill
  - fix-volume-anomaly-after-successful-load
  - late-arriving-fact-keys-to-dbt
  - fix-dlt-load-after-source-change
evidence:
  features:
    - capturing-requirements
    - designing
    - planning
    - generating-dbt-model
    - verifying
    - shipping
  evals: []
---

## Prompt

Fix how <consumer_relations> are built from the file drop <drop_name> so an expected <period_grain> whose deliveries are missing, rejected or fail their completeness check is held as approved instead of published across the gap, and late deliveries are caught up as the approved hold allows, starting from <failure_evidence>, such as a report that published a missing day. Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. Judge each expected period against its current deliveries' own completeness evidence, not the load's run status. Hold the approved relations for the approved periods, raise each open gap as approved, and keep a coverage report of every expected period's state. Provide a catch-up step a person runs that lands what has arrived and publishes held periods as their gaps close. In an approved non-production run, prove every period it publishes holds each record placed in it once, none skipped or doubled, against values derived from the delivered files. Handle periods already published across a gap as approved. Open a pull request with the evidence; do not rerun or change production.

## Verified by

- Every expected period, at the approved hold grain, appears once in the coverage report with its delivery outcomes, reconciliation result and state: published, released, held (naming what holds it), pending (not yet due or in the approved grace) or a gap; none is missing.
- From the approved moment, a period is a gap while any delivery it needs under the approved rule has no current version that reconciles, such as one missing, rejected or short, with its reason shown, until it closes or an approved release covers it; a pending period is not a gap.
- A delivery reconciles only when its current version, or parts and supplements, has completeness evidence agreeing with what landed plus what the load set aside, within any approved set-aside limit, each record once under the approved identity rule, whatever the load's run status.
- While a gap is open, no held relation publishes new figures for a period the approved hold covers (the gap, and pending or later periods where approved); a figure drawing on one, such as a rolling total, publishes only as approved and labelled partial; unheld relations on the drop are named.
- Each published period's figures equal values derived independently from the records the approved rules place in it (the current version, or the published one while a correction awaits approval): each counted once, none from a held period or a gap; a released period shows only what its release names.
- Each open gap is raised as approved, naming the periods it holds, and stays raised until it closes or is released; a run with none raises none, and a raising route the non-production run cannot exercise is reported unproven.
- When late deliveries land, at once or out of order, a period publishes only when nothing the approved hold ties it to is open; a later period that arrives first stays held only where the hold covers it, and closing a gap publishes the reconciled periods nothing else holds.
- Rerunning the catch-up at the same as-of time, with the drop and approvals unchanged, changes no coverage, gap or published figure and duplicates no record; a run whose load or build fails ends failed, naming the step, and coverage shows no period published that a held relation lacks.
- A newer version of a published or released period, or a later record placed in it, changes its figures only if it passes and the approved correction rule allows; a failing one follows the approved current-version rule (gap, earlier figures labelled held, or earlier version kept), shown rejected.
- A period that never arrives or has no current version that reconciles is neither treated as empty or complete nor published unless an approved release covers it, recorded with who approved it and labelled released, never complete, in the coverage report.
- Every landed record is accounted for once, in a published, released, held, pending or gap period, a superseded, repeated or rejected version, outside the expected periods, or set aside by the load, shown or counted with its reason; none joins a published period unless an approved rule says so.
- Periods published across a gap before the fix are named with relations, or unproven if history cannot show them; the approved rebuild or restatement is shown off production or unproven and left to the catch-up; one listed only keeps its figures, marked in coverage as an exception to the lines above.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and sources. Read the load's status for each expected delivery and its record of each file landed, and profile them before deciding anything: a delivery can show complete while its current file was rejected, re-sent or removed. Judge completeness against each delivery's own evidence, such as its control count, and never against the load's run status. Build the hold where consumers read, leave the load landing what arrives, and list by lineage the relations built on the drop that the hold does not cover. Prove the outcome on a labelled synthetic drop staged apart from the real one, against expected results derived from its files, covering a missing period, a later period arriving first, several late periods at once, a rerun with nothing new, and a failing then a corrected re-send where those branches apply, and show that each check the scenario cannot fail, such as a doubled period, catches its defect. Find the periods already published across a gap from what consumers read, and open the pull request with the evidence.

### Compose

- diagnosing
- profiling-source-data
- generating-dbt-model
- dbt-unit-testing
- running-dbt-in-sandbox
- running-dlt-in-sandbox
- verifying
- shipping

### Ask first

- Which periods are expected (the load's status list, business days or a vendor calendar), which deliveries make up one (parts, feeds or entities), which date and time zone place a record in a period, and does an undelivered one become a gap when the load marks it or after an approved grace?
- What proves a delivery complete, and may it publish with records the load set aside, up to what limit? Which version, or repeated record, is current after a re-send, replacement, supplement or removal, and does a passing correction restate a published period with notice or await approval?
- Which relations are held, at what grain (whole period, or per feed or entity), does a gap or a period in its grace hold only itself or every later period, such as for running balances, and how is a figure spanning periods, such as a rolling total, held?
- Does a held period show as left out and listed in coverage, or keep its previous contents, labelled as held?
- How is an open gap raised (a gap relation, a failing step, or a message to a named owner in an approved channel), and does a run with an open gap fail once coverage and the periods outside the hold are built?
- May a period that never arrives or stays rejected be released, by whom, as what (empty, accepted as delivered, or a named substitute), where is the approval recorded, and what happens when its delivery arrives later?
- Which periods and relations already published across a gap are in scope, and are they rebuilt, restated with notice or listed only, and where may the non-production run keep a copy of the deliveries, and for how long?
- Which key makes a record a repeat within or across deliveries, such as rolling or cumulative files? Are records outside the expected periods, in another period than their delivery's, or set aside by the load reported apart or counted with their reason, and may an approved rule assign them?

### Guardrails

- Unless an approved release covers it, do not publish new figures for a held period or a gap, fill it with zeros, or put another period's figures or an estimate in it; a gap stays visible until it closes or is released.
- Do not take the load's run status or a file's arrival as completeness; a period is complete only when its current deliveries reconcile with their own evidence, and a released period is labelled released, never complete.
- Do not release a period, mark it empty or accept a substitute without the approved release, recorded and labelled.
- Where the approved hold covers later periods, do not publish one before the gap holding it closes or is released, even if its delivery is complete.
- Do not restate a published or released period silently; a passing correction follows the approved correction rule and the change is shown.
- Do not change what the load lands, delete or rewrite bronze records, or move its saved position to make a period reconcile; that belongs to file-drop-to-bronze.
- Do not add records placed outside the expected periods, or set aside by the load, to a published period unless an approved rule places them there.
- Do not copy delivered files or their records into the repository, a fixture or the pull request unless approved; the worked scenario is labelled synthetic.
- Do not change a held relation's published columns, types or grain, or where consumers read it, beyond the approved held label, unless that change is approved.
- Do not rerun, backfill or change production, or run the catch-up against it; the pull request and the catch-up step for a person to run are the stop-line.

---
id: catch-silent-source-meaning-change
title: Catch a source column whose unit or meaning changed while tests pass, fix its handling and restate the figures in scope
trigger:
  - A published figure moved sharply, or someone doubts it, and no run failed and every test on the source and the models still passes.
  - A source column kept its name and declared type, but its unit, code set or meaning may have changed at some load.
  - A source owner reports a change in what a column holds, and nobody knows which models and figures it reached.
  - Readers may have used figures for weeks that were wrong without any alert.
description: Show from the landed data that a source column's unit, code set or meaning changed while it still passed its tests, name the column and the load it began, trace each model and figure it reached, ship the approved handling, restate what was wrong for the approved scope, and give what the data cannot settle the approved treatment.
pitch: Catch a source column whose unit or meaning changed while it passed validation, fix its handling and restate the figures in scope.
search_title: Catch a change in a source column’s unit or meaning
job_category: fix
area: data-quality
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - source_column
  - change_point
  - source_profile
  - dbt_model
  - metric
  - restatement
  - source_check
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
    - dbt
qualifiers:
  - Needs the source landed in the target and read by a dbt project; landing it belongs to an ingestion Recipe.
  - Needs an earlier load, a stated expectation or an independent reference to compare with; else the change is unproven.
  - A failed dbt run belongs to fix-failed-dbt-run, and a changed source shape to ingestion; nothing fails here.
  - A gap between two reports with no source change belongs to explain-report-number-differences.
  - Rewriting stored history after the fix lands belongs to the bounded-partition-backfill Recipe.
  - A new version beside the old for named consumers belongs to versioned-data-contract-cutover.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - fix-failed-dbt-run
  - bounded-partition-backfill
  - explain-report-number-differences
  - assess-consumer-impact-before-relation-change
  - source-freshness-sla
  - versioned-data-contract-cutover
evidence:
  features:
    - diagnosing
    - generating-dbt-model
    - dbt-unit-testing
    - running-dbt-in-sandbox
    - verifying
    - shipping
  evals: []
---

## Prompt

Find whether <source_column> in <source_table>, or where that is not known the source columns behind <symptom>, changed its unit, code set or meaning at some load or date while every test on it still passed. <symptom> is a figure that moved, a source owner's report or a doubt about a number. Compare each load or period with the approved baseline, name each changed column, the segment it covers, the first and last load or date it differs and what the data shows, and class each change as established or suspected (unproven is a suspected change the data cannot settle). List every model and published figure the project's lineage shows reading the column, with its published value, as recorded or as the pre-fix build gives it, and its value under the approved handling. Ship the approved handling for each established change, give each unconfirmed figure the approved treatment, and name the evidence the source owner must supply. Restate what was wrong in the approved scope, for which periods and by how much, leave a check that fails on each established change, and open a pull request for a person to land. Do not land the fix or rerun production.

## Verified by

- The finding names each changed column, its segment, the first load or date it differs from the approved baseline and its last (or that it still differs at the latest), and the evidence for its class; a change the evidence cannot establish stays suspected, never fact; an undatable one is a range.
- Each change is classed established or suspected under the approved rule; an established one follows its approved handling, and a converted one follows its declared rule exactly; any shift from the baseline left after conversion is shown, never absorbed into it.
- Every model, test, metric and exposure the lineage shows reading a changed column is listed per period with its published value or status (recorded, else pre-fix build labelled so, or unknown) and its value under the approved handling; readers outside the lineage are not checked, never unaffected.
- Where the handling yields corrected values they equal, within the approved precision, values derived independently from the landed source, not the fixed models; figures that read nothing inside a changed segment and range keep their published values.
- Records on each side of a change, late and restated ones included, follow the approved basis, load or event date; where the data cannot show the basis, a load mixes both or the range is undatable, they are shown unproven.
- A suspected change's figures follow the approved treatment (withheld, labelled, or shown with a stated assumption beside them), never as settled; the evidence the source owner must supply to confirm it is recorded.
- The fix changes only the handling the change requires: landed columns stay as received, nothing is dropped or relaxed to hide the change unless that exact change is approved, and records set aside or flagged are counted by amount and reason, a flag reaching every figure that reads them.
- Each added check fails on the original change without the handling and, with it, passes or gives the approved disposition for it; declared tests pass or each remaining failure is named with whether it predates the change, and a skipped or unrun node never counts as passing.
- A later load or period the approved check finds outside the baseline and every approved handling, or cannot judge, follows the approved disposition (fail, hold or unproven) and never passes as normal; the outcome names the changes the check cannot see.
- The restatement gives, per affected figure and period in scope, the published value (recorded, else pre-fix build labelled so, or unknown), the value or treatment under the approved handling and the difference; figures outside scope are listed as not restated.
- The restatement is a statement, not a rewrite: stored history stays unchanged until a person lands the change, and rows an incremental or snapshot model keeps are named for a backfill; the pull request states the evidence and what remains unproven, and production is not rerun.
- Where no change is shown, the outcome states what was compared against which baseline and threshold and what was not compared, and names no cause; a moved figure with another cause goes to its owning Recipe.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and sources. From a moved figure, trace it to the candidate source columns before profiling. Profile each landed load or period of the suspect column and of the columns that travel with it before reading any model: type, range, scale, share of whole numbers, null and sentinel use, currency or time basis, and code frequencies and how a code co-occurs with the other fields. Compare each load with the approved baseline and test every candidate explanation against the data: a changed column should reproduce the baseline under one stated transformation (a factor, offset, mapping or time shift) and no other, and a code whose meaning changed shows in how it co-occurs with other fields, not in its frequency alone. Establish each change's segment, its first and last load, and whether a late or restated record belongs to it by its load or its event date. Where two explanations fit every figure, report both and settle neither; a change the data cannot show stays unproven. Trace the column through lineage, macros, tests and published figures, and class each change under the approved rule. Derive the corrected expectations independently from the landed source before trusting the fixed models, capture the published values first, apply the approved handling, rebuild in the sandbox what the column reaches, and add the approved checks, with unit tests where the adapter supports them, so the same change cannot pass again.

### Compose

- profiling-source-data
- diagnosing
- generating-dbt-model
- dbt-unit-testing
- running-dbt-in-sandbox
- verifying
- shipping

### Ask first

- If not given, what is the baseline that defines "changed", such as earlier loads, a declared expectation or an independent reference; how much history and how large a shift counts, so ordinary variation is not flagged; and to what precision must corrected values match it?
- What establishes a change: the data alone or the source owner's confirmation, and for which kinds of change; who owns that confirmation and in which channel; and may a handling ship before it arrives?
- Is a change a single point, per segment, temporary or open-ended, keyed to a record's load or event date; is an established one converted by an approved rule (for a currency or time zone, which rate or zone as of which date), flagged, set aside or stopped?
- For a suspected change, or a figure whose meaning or onset is unconfirmed, loads between the last matching and first differing one included, is it withheld, labelled or shown with a stated assumption beside it; what is shown for the held period; and who decides its release?
- Which outputs and periods does the restatement cover, only figures that read the column or history already consumed too, and who is it addressed to?
- Which check is added, such as a per-load declaration or a test, at what thresholds; and what happens to a load the check cannot judge or that matches no handling: fail, hold or report unproven?
- Which columns and models are in scope: the named column only, or every column that travels with it; and are other changes found on the way only reported, or handled?
- May record values appear in the pull request, case notes or fixtures; and where may copies of landed data stay, and for how long?

### Guardrails

- Do not make the symptom disappear by dropping, renaming or relaxing a published column, test or tolerance, or by excluding a model, unless that exact change is approved.
- Do not present a suspected change as settled; apply only the approved treatment, with the assumption and the evidence stated beside the figure.
- Do not edit or convert landed rows or the landed table; handling lives in the models and keeps the landed columns as received.
- Do not apply a correction outside the change's segment and approved range (open-ended only where approved), or to a column the evidence does not show changed.
- Do not call a change established from the data alone when another factor or explanation also fits; report both.
- Do not publish a restated figure under the old figure's name without saying it was restated.
- Do not commit or post record-level values unless approved. Never commit or post a credential or secret, including one quoted in a log. Keep aggregate published figures in the restatement.
- Do not land the fix, rewrite stored history or rerun production; the pull request and the restatement are the stop-line.

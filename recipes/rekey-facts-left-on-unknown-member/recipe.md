---
id: rekey-facts-left-on-unknown-member
title: Re-key fact rows left on the unknown member, reconcile totals by member and flag a repeat
trigger:
  - A dimension load was broken for a while and is now repaired, but fact rows loaded during the break still point to the unknown member.
  - An incremental fact only reads rows past its watermark, so a normal run will never go back to rows it already keyed to the unknown member.
  - A report shows an unknown or unassigned line that belongs to real members, and its owner needs proof that totals by member are right again.
description: Find the in-scope fact rows left on the unknown member after a dimension load was repaired, re-key those whose member now resolves under the fact's own matching and version rules, or adjust or keep them as approved where a period is closed, list the rest with a reason, prove totals by member before and after, and add a check that catches the next case.
pitch: Re-key fact rows stuck on the unknown member, or adjust or keep them as approved, prove the totals by member, and catch the next one.
search_title: Reassign fact rows left on the unknown member
job_category: fix
area: transformation
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - fact_table
  - dimension
  - dimension_member
  - unknown_member
  - reconciliation_report
  - dbt_test
  - fix_pull_request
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
  - Needs each affected row's natural key, on the fact or in its landed inputs; a row with none is reported unresolved.
  - Needs the dimension load and its history already repaired; fixing that load is outside this Recipe.
  - Repairs one dimension's keys per run; other dimensions' keys change only on rows the approved repair re-derives.
  - Re-keys facts with one natural key per row; a fact whose unknown rows sum several members is outside this Recipe.
  - Making normal runs re-key rows whose member arrives later changes the fact's load; it is outside this Recipe.
  - Finding why a total moved is fix-volume-anomaly-after-successful-load; rows it finds on unknown are repaired here.
  - Moving a legacy load's key resolution into dbt is late-arriving-fact-keys-to-dbt.
  - Changing match or version rules is bounded-partition-backfill; adding dimension history is dbt-snapshot-history.
  - A dbt run or test that still fails after the repair is fix-failed-dbt-run or triage-failing-dbt-test.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - fix-volume-anomaly-after-successful-load
  - late-arriving-fact-keys-to-dbt
  - bounded-partition-backfill
  - dbt-snapshot-history
  - fix-failed-dbt-run
  - triage-failing-dbt-test
evidence:
  features:
    - diagnosing
    - generating-dbt-model
    - verifying
    - shipping
  evals: []
---

## Prompt

Find every row of <fact_table> in the approved scope that still points to <unknown_member> of <dimension> after the dimension load was repaired, starting from <break_evidence> such as when the load broke and when it was fixed. Re-resolve each row's natural key against the repaired dimension under the fact's own matching and version rules; re-key each row that now resolves, or adjust or keep it as approved where its period is closed, and re-derive or keep its member-dependent values as approved, leave each row that does not on the unknown member with its reason, and change no other row unless the approved repair re-derives it and lists it. Show totals by member of <dimension> before and after the repair, at the approved grain, and reconcile them. Bring the outputs built from the fact into line as approved. Add a check that flags, as approved, a row that stays on the unknown member although its member now resolves, and ship the change with a one-off repair step as a pull request for a person to land and run; prove the repair in the Intent's working target, never production.

## Verified by

- Each in-scope row on the unknown member is re-keyed, adjusted or kept in a closed period as approved, or unresolved with its reason, listed by fact key with any traceable natural key; out-of-scope rows are shown or counted with their reason as approved; none vanishes.
- Each re-keyed row, and the member side of any approved adjustment, points to the member version the fact's own matching and version rules give on the repaired dimension, derived independently of the repair code; a row those rules match to no version or to several stays unresolved with that reason.
- Only re-keyable rows change, in this dimension's key, member-derived values and per-run load stamps; every other row and column is unchanged row by row, including break-time rows that already resolved, except an approved flag on unresolved rows and rows the approved repair re-derives, listed first.
- Each re-keyed row's values taken from its member, such as a discount, rate or currency, and values on other rows that depend on it, such as a per-member sequence, are re-derived or kept as first published, as approved; a kept value is named with its rows.
- Totals by member at the approved grain and precision, kept apart by currency and unit: each member's after total is its before total plus or minus the additive amounts re-keyed to or from it, derived from landed rows and approved rules, not the repair code, plus listed re-derived or adjusting rows.
- The fact keeps its grain and any unique key after the repair, with approved adjusting rows under their own key; a second run of the repair on the same inputs changes nothing but per-run load stamps, and the next normal run adds no duplicate, moves no repaired row and still loads new rows.
- The check flags non-exempt stuck rows before the repair and is clear after, acting as approved in the normal build; it tests the condition, not this repair's rows, so a later stuck row trips it; rows the approved scope, closed-period treatment or wait leave are exempt only by a recorded rule.
- The approved outputs built from the fact are rebuilt and reconcile to the repaired fact; any other output it reaches by lineage, and a closed or published period left as approved, is named with the figures it still carries and the step that refreshes it, or carries the approved adjusting rows.
- Production is unchanged; the pull request carries the repair step, names what it rewrites, what the merged check does to normal runs until it runs, whether the step is safe to repeat after a failed or partial run and how a later flagged row is repaired.
- What stays unrepaired or unproven is named, such as rows the break keyed to a member or version the repaired dimension no longer gives them, rows with no traceable natural key, member history that could not be read, outputs not rebuilt and a published state that could not be reproduced or matched.

## Agent guidance

### Instructions

Inherit the Intent's context. Start from the break evidence and the fact's own lineage: how a row picks its member, what it falls back to on a miss, how the incremental load decides which rows a run reads, and which values, on its rows or others, come from the member. List every row on the unknown member by its fact key, with its natural key traced to the landed rows where the fact does not carry it, and re-resolve each one against the repaired dimension under the fact's own matching and version rules, so each row is re-keyable or unresolved with a reason. Look for rows that separate the branches, such as a member that changed version during the break or closed since, one created after its first row, a row that arrived after the repair, a code that never matches and a placeholder beside the real member. Reproduce the fact's published state, stuck rows included, in the working target by an approved copy or a replay of its recorded runs, since a fresh build shows none, and match its stuck rows to the published fact; with neither, use a labelled stand-in and name the published repair unproven. Fix the expected keys and totals independently before changing code, keeping any copy of affected rows only where and for as long as approved, then add the repair and the check, prove the repair, a rerun and a normal run in the Intent's working target, never production, and compare row by row and by member. Name what stays unproven, then stop at the pull request.

### Compose

- diagnosing
- generating-dbt-model
- verifying
- shipping

### Ask first

- Which members of the dimension count as unknown, such as unknown, invalid or inferred placeholder members or a null key; which rows are in scope, such as all on them or only those loaded during the break; and which stay out on purpose, such as test members, and how are they shown?
- Which matching and version rules does the fact's own load apply, such as the version valid on which of the row's dates, current when it landed or current now, and exact or normalised codes, where its code and records do not settle them?
- Where does each row's natural key come from when the fact lacks it, and which fields link a fact row to its landed row?
- Does a row that still does not resolve, which stays on the unknown member, also get flagged or listed for an owner, and who is told, with the message prepared for a person to send?
- Which measures depend on the member, and are they re-derived or kept as first published; which outputs are rebuilt; and is a closed or published period of the fact or an output, or a snapshot, restated, adjusted in an open period or left and reported?
- How is the repair applied, such as rewriting only the stuck rows, restating a bounded window or rebuilding the fact, and may it change any other row it re-derives, each listed first?
- Does the check fail the build, warn, or alert where the Intent has an alert route, and does it allow a period during which a row may wait on the unknown member for a member that arrives late?
- At what grain and precision are totals reconciled, such as by member or by member and period, with currency and unit kept in the grain; where and how long may a copy of the published fact, the before rows and the row list be kept; may record values appear in the pull request?

### Guardrails

- Do not re-key a row by guessing: a natural key that does not match or link under the approved rules stays on the unknown member with its reason; no nearest or fuzzy match, code correction beyond the fact's own rules or default member is applied.
- Do not re-key under a matching or version rule other than the fact's own, such as the current version where the fact takes the version valid on a row's date; changing that rule is bounded-partition-backfill's outcome.
- Do not move a row that is not on the unknown member or that the approved scope leaves out unless the approved repair re-derives it and lists it, and do not delete, duplicate or re-date rows to make totals agree, other than approved adjusting rows for a closed or published period.
- Do not let the repair step rewrite, restate or check models outside the fact, its approved outputs and what a normal run of them already rebuilds, and do not change how a normal run behaves beyond the approved check.
- Do not reset the incremental watermark or rebuild the whole fact unless that is the approved repair.
- Do not relax or remove an existing test, or exempt rows from the new check beyond those the approved scope, closed-period treatment or wait leave.
- Do not change production, run the repair step against it, rebuild outputs there or send a message; the pull request with the repair step is the stop-line.
- Do not commit or post record values, or keep a copy of fact rows outside the approved place and period, unless approved.

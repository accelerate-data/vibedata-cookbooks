---
id: reconcile-source-and-landed-counts-to-issues
title: Compare source and landed counts and totals on a schedule and raise one GitHub Issue for each drift
trigger:
  - Loads finish green while rows are missing from a landed table, and nobody knows until a report is wrong.
  - Someone compares a source table's count with its landed copy by hand, and only after a complaint.
  - A count can match while an amount does not, because one row was lost and another was loaded twice.
description: Set up a skill and an Automation that compare each approved source table with its landed table for every closed period in scope, on row counts and the approved control totals, raise one GitHub Issue for each drift outside the approved tolerance as the approved repeat rule says, and report a table they could not read as not checked, never as a match.
pitch: Compare each source table with its landed copy on a schedule, and get one GitHub Issue for each count or total that drifts, with the figures.
search_title: Reconcile source and landed row counts on a schedule
job_category: maintain
area: data-quality
readiness: supported
surfaces:
  - intent
output: skill
function:
  - cross-functional
domain_objects:
  - source_table
  - bronze_table
  - control_total
  - reconciliation_difference
  - github_issue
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
    - github
qualifiers:
  - Needs read-only access to each source and its landed table from an unattended run, with secrets in the Domain's store.
  - Needs a date or other column on both sides that places rows in the same period.
  - Needs GitHub access, as the check's user, to list, read and create Issues, and to update them if the repeat rule does.
  - The skill must be on the default branch before the first scheduled check.
  - Stops at the Issue; finding the cause and fixing it belongs to fix-volume-anomaly-after-successful-load.
  - Failed, late or slow runs belong to scheduled-runtime-health-review-to-issues.
  - A one-off comparison of two live systems, by key and value, belongs to cross-platform-live-reconciliation.
  - Matching counts and totals do not prove that every row or value is right.
  - Complete outcome assessed for fabric_lakehouse only; the other listed platforms remain unassessed.
related:
  - fix-volume-anomaly-after-successful-load
  - scheduled-runtime-health-review-to-issues
  - database-tables-to-bronze
  - cross-platform-live-reconciliation
evidence:
  features:
    - capturing-requirements
    - designing
  evals: []
---

## Prompt

Set up a skill in the Domain's repository and an Automation that runs it on <check_schedule> as the approved user. Each check compares every table pair in <source_and_landed_table_pairs>, for each closed period in the approved scope, on row counts and the approved control totals, such as a summed quantity or amount or a count of distinct keys, allowing for the landing differences the approved rules permit. Give each drift outside the approved tolerance one Issue in <github_repository>, as the approved grouping and repeat rules say, with both sides' figures and the difference. A check that finds no drift raises no drift Issue and says what matched; a table not checked gets an Issue only if approved. A table or period that could not be read or judged on either side is reported as not checked with its reason, never as a match, and a drift whose Issue could not be raised is reported with its figures. Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. Deliver the skill, the Automation with its schedule, and for each check a result that gives every pair in scope its verdict.

## Verified by

- The Automation starts a check on the approved schedule as the approved user, with nobody starting it, and the check leaves its result.
- For the same pairs, periods and rules, the figures and drifts a check reports equal those derived independently from the source and the landed table, with no drift missing and none extra.
- A drift in any approved deciding figure is found even when the others agree, such as an equal row count with a different total; a figure approved for information only is shown and raises nothing.
- A landing difference the approved rules permit, such as repeats kept once, is no drift only as far as the figures read account for it or an approved limit allows, and is shown as approved with its size; in a deciding figure the rest is a drift if beyond tolerance, else shown with its size.
- Only periods closed under the approved rule are judged; rows in a period still open raise nothing, and a period with rows on one side only is a drift unless an approved rule says otherwise; a source change the last load could not have landed is treated as the approved rule says.
- Each drift gets one Issue under the approved grouping, so figures moved by the same missing rows do not each raise their own where the rule groups them, unless the repository refuses or cannot be reached.
- A later check handles a drift whose Issue is open or closed, whose figures changed or that has cleared as the approved repeat rule says, and opens a second Issue only where that rule does.
- A refused login, an unreachable host, a missing table or a failed conversion gives not checked with its reason on that pair, never a match or a drift, and the other pairs are still judged; any Issue the approved rule raises for it follows the repeat rule.
- Rows that no period can hold, such as those with no date, are counted on each side and handled as the approved rule says; a period or table empty on both sides is reported as empty, not as a plain match.
- Each drift Issue names the pair, its period if it has one, each drifted figure with its source value, landed value and difference, and what was read on each side; any other Issue or alert, such as for a table not checked, names its subject and the reason; all keep to the approved content rule.
- Every pair and period in scope appears in each result as matched, empty, drifted with its Issue or why it has none, or not checked; the result claims nothing the check did not establish, and an Issue is called raised only with its number.
- When the Issues cannot be listed in full, created or updated, the result says so and gives each drift not raised with its figures, and the next check tries again.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. First show that both sides can be read, and read the code that lands each table to learn what it changes on purpose, such as repeats removed, rows filtered or deliveries replaced; where the source cannot show what a rule acted on, choose with the user a figure that the rule leaves equal rather than imitating the rule. Read the current figures on both sides for every closed period before agreeing the rules, so existing differences are explained first. Aggregate on each side and compare exact decimals. Keep the pairs, periods, figures and tolerances where the team can read and change them. Give each Issue a stable identity for its drift, and look for it among all open and closed Issues before raising one. Show when each side was read and last loaded, so a change in between is not taken for a loss. Let a script write the result and the Issue text, so the run adds no claim of its own. Before declaring the work done, and with the user's approval for each difference planted in a test source and each test Issue, show a match, a missing-rows drift, a drift with equal row counts, an open period and an unreadable side, one Issue raised by a check the schedule started, and a repeat check that follows the repeat rule; report any case that could not be planted as not shown, and remove what was planted.

### Compose

- capturing-requirements
- designing
- writing-skills
- verifying
- shipping

### Ask first

- If unresolved, which source and landed tables form each pair, which are left out and why, and whether a table added later is reported as not covered?
- If unresolved, which column and time zone place a row in a period, how long after its end a period is closed, how far back each check looks, how a source change made after the last load counts, and how rows with no period and periods empty on one or both sides are treated?
- If unresolved, which figures decide a drift and which are shown for information, such as row counts, summed quantities or amounts, or distinct keys, and in which unit or currency?
- If unresolved, what tolerance each figure has, absolute or relative, and whether a value on the limit is a drift?
- If unresolved, which differences the landing makes on purpose, such as repeats, rejected, filtered or deleted rows, are they allowed for, shown or raised, and what accounts for or limits each allowed one?
- If unresolved, what counts as one drift, such as a table and period or each figure, and what does a later check do while its Issue is open, when the figures change, after it is closed, or when the drift clears?
- If unresolved, does a table that could not be checked stay in the result only, or raise an Issue or alert, and who is told when a check fails or cannot raise an Issue?
- If unresolved, when does the check run and as whom, which actions may it take unattended, what may an Issue show given who can read the repository, and where may test Issues be raised?

### Guardrails

- Do not report a table or period as matched when either side could not be read or was read only in part, or when that period was not closed.
- Do not reload, repair, rerun or change the source, the landed table or the pipeline; the outcome stops at the Issue.
- Do not choose the period, figures, tolerance, allowed differences or repeat rule without approval; recommend one and explain the alternatives.
- Do not widen a tolerance or add an allowed difference to make a known drift disappear.
- Do not raise an Issue before the existing ones have been read in full, or open a second one unless the approved repeat rule does.
- Never put a password, token or connection string in the skill, an Issue, a result or a log; put row values there only as the approved content rule allows.
- Do not plant a difference in a production source or landed table.
- Do not widen the user's unattended permissions yourself; name what the check needs and let the user decide.

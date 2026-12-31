---
id: extend-dated-objects-before-new-period
title: Extend date tables before a new period starts and raise an issue for each rule or target that runs out
trigger:
  - Reports go blank or tests fail on the first day of a year, quarter or month because a date table, target or rule ended the day before.
  - Someone extends the calendar by hand each year when they remember to, and finds the missing targets and rates only after the period has started.
  - Nobody can list which date tables, partitions, targets, rates and caps run out next, or who has to decide each one.
description: Set up a skill that lists, on the approved schedule, every in-scope dated object with the day it runs out, extends those an approved rule covers through one pull request, raises one GitHub Issue with an owner for each that needs a decision, and never invents a value.
pitch: Find what runs out before the new period starts, extend the date tables by an approved rule, and give every missing target or rate an owner.
search_title: Extend date tables before the new period starts
job_category: maintain
area: transformation
readiness: supported
surfaces:
  - intent
output: skill
function:
  - cross-functional
domain_objects:
  - calendar_date
  - fiscal_period
  - holiday_calendar
  - table_partition
  - business_rule
  - quota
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
    - dbt
    - github
qualifiers:
  - Needs read access, as the check's user, to every in-scope object, in the repository or the warehouse.
  - Needs GitHub access, as the check's user, to read and create branches, pull requests and Issues.
  - Runs unattended, so those reads and writes must be allowed without a person.
  - The skill must be on the default branch before the first scheduled check.
  - Stops at the open pull request and the raised Issues; a person merges, and an owner supplies each missing value.
  - Extends only what the repository defines; an object kept only in the warehouse gets an Issue.
  - Building the first calendar or changing its fiscal rules belongs to shared-calendar-fiscal-periods.
  - Building the model that applies dated rules belongs to effective-dated-business-rules.
  - Failed, late or slow runs belong to scheduled-runtime-health-review-to-issues.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - shared-calendar-fiscal-periods
  - effective-dated-business-rules
  - scheduled-runtime-health-review-to-issues
  - close-check-coverage-gaps-and-prune-stale-checks
evidence:
  features:
    - capturing-requirements
    - running-dbt-in-sandbox
    - writing-skills
    - verifying
  evals: []
---

## Prompt

Set up a skill in the Domain's repository, and a schedule that runs it every <check_interval> as the approved user, so that nothing the Domain depends on runs out unnoticed when a new <period> starts. Each check lists every in-scope dated object, such as a date table, a partition made ahead of time, a target, a rate, a cap or a holiday list, with the day its coverage ends, and finds those that have ended or end within <lead_time>. It extends the objects an approved rule covers, in one pull request to <github_repository>, and raises one Issue with an owner for each object and period that needs a decision or a review, following the approved repeat rule. It never supplies a rate, target, cap, holiday or fiscal rule that nobody approved, and never merges. Show in a non-production build that the first day of the new period loads and reports as the approved rules say. Inherit the Intent's repository, platform, Domain and approved requirements, and resolve only the semantics they leave open. Deliver the skill, the list of objects with their approved rules and owners, the schedule, and for each check a result that names what it covered, opened, held back and could not read.

## Verified by

- The schedule starts a check as the approved user with nobody starting it; the check acts, not only previews, asks no question, and leaves a result that names what it opened, what it held back and why.
- Each in-scope object appears with its end, the last day before its first gap, equal to one derived independently from the object; where its code and built copy end on different days, both show. Open-ended or unreadable ones say so with the reason; objects left out are listed or counted as approved.
- Each object that has ended, ends or falls due for review within the lead time gets one outcome: extended in the pull request, raised as an Issue, already open, or held back by the approved rule or a named failure; one that could not be read is never reported as covered.
- The pull request extends only the objects an approved rule covers, to the approved end, and changes nothing else; every row and value they already held stays, except the end itself and any value the approved rule lets move with it, each listed.
- On the new rows, an attribute the approved rule does not supply, such as whether a day is a holiday, shows the value the user approved for that case, and never a known answer nobody approved.
- Each Issue names the object, the first day not covered or the review date, where it is kept, its owner and what is known to happen without a value, within the approved content rule, and presents no unapproved value as decided.
- A later check with nothing changed opens no second pull request or Issue unless the approved repeat rule says so; a gap partly or fully filled, an Issue closed while the gap remains, a pull request closed unmerged and a branch left without one are each handled as the approved repeat rule says.
- Before a pull request is opened, what reached the repository changes the same objects and values as the extension the check computed, and nothing else; otherwise none is opened and the result names the difference.
- In a non-production build with the extensions applied, approved records dated the first day of each new period load and report the values worked out by hand; where a reader depends on an extended object, the same records without the extension show the gap.
- For each object still waiting for a decision when the skill is handed over, that build shows what its readers do without it, such as a blank, a zero or a failed test, and the object is not called ready.
- A check that finds nothing running out opens nothing and says so; when the pull request or an Issue is refused, the check still completes the others and reports the exact error.
- Nothing is merged and no production object is changed by a check.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain and approved requirements, and resolve only the semantics they leave open. Find the dated objects first: hard-coded bounds, date tables, partitions made ahead of time, tables keyed by year or period, valid-to dates and seeded targets, with the readers of each, and show the list so the user can correct it. Read each end from the object itself, not from its description; where it is both defined in code and built, read both, and look for one member that stops earlier than the rest. Agree the scope, rules, owners, lead time and repeat handling before building, and keep them as data the team can edit. Compute end dates and extensions by script, not by judgment. Take the check date as an input, so a future period can be tested. Check what the scheduler can say to the skill: if it can only name one, give the schedule its own small skill that acts, and let the main one preview by default. Give each Issue a visible key for its object and period that stays the same when the gap is partly filled, and match the whole key, never part of it. Read a pushed branch back and compare it before opening the pull request. Before declaring the work done, build the first day of the new period away from production, with and without the extensions, and, with the user's approval for real pull requests and Issues, show one check the schedule started and a second that opens nothing new.

### Compose

- capturing-requirements
- profiling-source-data
- running-dbt-in-sandbox
- writing-skills
- raising-triaged-issue
- verifying

### Ask first

- If unresolved, which objects are in scope, such as date tables, partitions, targets, rates, caps, holiday lists and contracts; whether each region, entity or other member is watched on its own; which are left out and why, listed or counted; and whether a new one is watched by default?
- If unresolved, what marks each end: its last row and the days it covers, a hard-coded bound, a valid-to date or a year key; which end counts when code and built copy differ; whether an open-ended rule counts as covered or needs a review, and when; and whether one member stopping earlier sets it?
- If unresolved, which periods are watched, such as calendar year, fiscal year, quarter or month; how long before the end a check acts, given how often it runs; in which time zone the day is read; and what happens to an object that has already ended?
- If unresolved, which objects may be extended without a new decision, by what rule and to what end, who approved it, which existing values may change with the end, and what new rows show for an attribute the rule does not supply, such as holidays?
- If unresolved, who owns each decision, and who does for a new object or when an owner has left; in which repository its Issue is raised; and what names, figures or data values an Issue or pull request may carry?
- If unresolved, what a later check does while a pull request or Issue is open, when its gap is partly or fully filled, when an Issue was closed with the gap still there, and when a pull request was closed unmerged or its branch was left without one?
- If unresolved, which records dated the first day prove the new period, what each report should show for them, and where that build may run?
- If unresolved, how often the check runs and as whom, what it may do with nobody watching, who changes that permission if it is refused, where results are kept, and who is told when a check fails?

### Guardrails

- Do not invent, copy forward or estimate a rate, target, cap, holiday or fiscal rule unless an approved rule says so; without one, the object gets an Issue and an owner.
- Do not report an object as covered when it could not be read, or leave one out because its end has already passed.
- Do not extend an object whose end is deliberate, such as a closed history or a contract that expires, unless the user approves it.
- Do not present a new day as a working day or not a holiday when the holiday list does not reach it, unless the user approves that value.
- Do not change a row, key or value an object already holds while extending it, except its end and what the approved rule lets move with it.
- Do not merge, turn on automatic merging, or build test records in production.
- Do not open a second pull request or Issue for the same object and period unless the approved repeat rule says so, or claim one was opened without its number.
- Do not widen the user's unattended permissions yourself; name what the check needs and let the user decide.
- Put names, figures or data values in an Issue, a pull request or a result only as the approved content rule allows, and never put a credential there.
- Do not choose the scope, lead time, end rule, owner or repeat rule without approval; recommend one and explain the alternatives.

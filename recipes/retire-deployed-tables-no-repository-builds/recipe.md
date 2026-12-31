---
id: retire-deployed-tables-no-repository-builds
title: Find deployed tables no repository builds and nobody reads, and prepare an approved retirement that can be undone
trigger:
  - The platform holds tables nobody recognises, and no repository in use builds them.
  - A migration, trial or one-off load left tables behind, and people are afraid to delete them.
  - Someone wants to drop old tables and has to show who was asked, who last read them and how to get them back.
  - A dbt project was cleaned up, but the platform still holds tables that never belonged to it.
description: List every deployed table in the approved scope with its builder, last known reads, size and the person asked, keep each one the evidence cannot clear, record a named decision for the rest, and prepare set-aside, restore and drop steps shown to work on sandbox copies; a person runs them, and no live table is changed.
pitch: Find the deployed tables nobody builds or reads, get a named decision on each, and prepare a retirement you can still undo.
search_title: Retire deployed tables that no repository builds
job_category: maintain
area: transformation
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - deployed_table
  - usage_log
  - reference_inventory
  - table_owner
  - retirement_decision
  - follow_up
works_with:
  platforms:
    - duckdb_local
    - motherduck
    - fabric_lakehouse
    - fabric_warehouse
    - redshift
    - databricks
    - snowflake
qualifiers:
  - Needs read access to the platform's own table list; a repository or job store it cannot read counts as a gap.
  - Uses read history the Intent can query; where there is none, or it misses reads, tables stay unproven.
  - A platform's own history may be shorter than the window; a longer one needs history landed over time.
  - Needs a sandbox where copies can be made, set aside and restored by the method the live platform will use.
  - Ends at steps a named person runs; it never sets aside, restores or drops a live table.
  - Models, sources and exposures inside a dbt project belong to retire-unread-models-sources-exposures.
  - A published version with a replacement belongs to retire-superseded-contract-version.
  - Complete outcome assessed for fabric_lakehouse only; the other listed platforms remain unassessed.
related:
  - retire-unread-models-sources-exposures
  - retire-superseded-contract-version
  - assess-consumer-impact-before-relation-change
  - inventory-legacy-database-over-mcp
evidence:
  features:
    - capturing-requirements
    - planning
    - executing-the-plan
  evals: []
---

## Prompt

Find the deployed tables in <platform_scope> that nothing in <repository_scope> builds and nobody has read in <read_window>, and prepare their retirement. Start from the platform's own table list, not from a project. For every table show what builds it, the last known read of each kind, its size, where you searched, what you could not see and who was asked. Keep every table the evidence cannot clear, and say what is missing. For the rest, record the decision of a named person; until there is one, the table stays. For each table approved for retirement, prepare the steps to set it aside for <undo_period>, to restore it with the same name, columns and rows and with its access apart from differences a named person accepted, and to check again before a person drops it. Show the set-aside and the restore working on sandbox copies, including when a step stops halfway and when something else has taken the old name. Change no live table. Deliver the inventory, the decisions, the steps for the person who runs them, and what the evidence does not cover.

## Verified by

- Every table on the platform's own list for the approved scope appears once, with its size, builder, reads, places searched, person asked and one outcome: kept, unproven, awaiting a decision or approved for retirement; what the scope leaves out is counted with the reason.
- A builder is code or a job shown to write that table in that place; under the approved rules a table with one is kept. A mention, or code that writes the same name elsewhere, is listed but is not a builder; a table still written by something not found is reported so and never called unused.
- Each approved place is marked searched in full or not, and the search is shown to find a known builder where one exists. A place not searched in full is a gap for every table it could build.
- Each table shows, for every approved kind of read, the dates the evidence covers, the days missing and the last read found, or that no evidence exists. Missing evidence is never shown as no reads. A logged read that could mean several tables counts as a read of each.
- A table with a counted read in the window, or a known reader such as a view, script, share or report, is kept unless the approved rules clear that reader. Reads left out, the investigation's own included, are listed with the rule and are matched to the exact read, never by login alone.
- A table not kept above that has any gap, or is younger than the window, is unproven and stays, unless the approved rules let a named person accept that gap; an acceptance names the gap, every table it covers, the person and the date, and clears nothing else.
- Each retirement rests on a decision recorded with the person's name and date. Before the set-aside the steps confirm the table is unchanged since, and recheck reads and builders if evidence is older than approved. A creator or last writer is someone to ask, never the owner; no answer is no decision.
- On sandbox copies with the live tables' column types, empty values and an empty table included, a set-aside table comes back under its old name with the same columns, rows and any approved earlier versions, compared by a check shown to notice a changed, missing or repeated row.
- If anything else holds the old name, the restore stops and both tables are unchanged. A step stopped halfway can be recognised from what was recorded before it began, and finished; a table those records do not explain is left alone and reported.
- Access is saved at the scope it was given, compared after a restore and put back where it differs. Where it cannot be read or put back exactly, or while set aside the table would lose a protection or gain a reader, the steps stop first unless the approved person accepts that for that table.
- The drop is a separate step for a named person after the approved period. It first searches again for reads, failed reads and builders under both names, checks restore requests and confirms the table is the one set aside. Any counted read or failed read, builder, request or unaccepted gap blocks it.
- No live table was changed. The outcome says so, says what a drop makes permanent and where any approved copy is kept, names what the evidence cannot see and what the sandbox did not show, and, when no table qualifies, reports that as the result with the evidence still needed.

## Agent guidance

### Instructions

Inherit the Intent's platform, repositories and approved requirements, and resolve only what they leave open. List the tables from the platform itself and compare two listing methods where there are two. Look for builders and readers, by exact name and by any pattern that builds names, in every file and job definition of each approved place, scripts, documents and past run records included, then read each hit to tell a builder, a reader and a mention apart. Profile the read history before using it: first and last day, days with nothing, which kinds of read it never records and how long it is kept. Record your own reads as you make them so they can be told apart. Apply the approved rules in one place, test them on made-up cases that must be retired, kept and unproven, and show the user the full list before any decision is recorded. Find out in the sandbox how this platform moves or renames a table before choosing the method, and prefer one that neither copies nor deletes data. Then rehearse on made-up copies: set aside, restore, restore with the old name taken, and a stop at each point where a step can fail. Where the platform has them, give one copy a grant and a protection, and check once it has caught up who can read it, by either name, while set aside and after the restore. Write the steps so someone else can run them, with what to check after each, and start with one real table alone. Keep every call to the live platform read-only and listed.

### Compose

- capturing-requirements
- designing
- planning
- executing-the-plan
- profiling-source-data
- verifying

### Ask first

- If unresolved, which workspaces, databases and schemas are in scope, do tables under a legal or audit hold count, and are views, external tables and shortcuts only listed, or retired by a method shown for their kind?
- If unresolved, which repositories, job definitions and other places may build tables here, who gives access to each, does code in an archived or no longer scheduled one count as a builder, and what happens to a table something unknown still writes?
- If unresolved, which kinds of read count, how long a window catches month-end and year-end readers, which logged reads and which known readers, such as an unused view, are left out, and may readers be named?
- If unresolved, may a named person accept a gap in the read history or the search, which gaps can never be accepted, and what happens to a table younger than the window?
- If unresolved, who decides for each table, who is asked when no owner is recorded, how long to wait, may the person deciding go ahead when nobody answers, and how old may the evidence be when the table is set aside?
- If unresolved, how long does a table stay set aside, where does it go or what is it called meanwhile, could a cleanup job or retention rule remove it sooner, which earlier versions must a restore keep, and must a copy outlive the drop, where and for how long?
- If unresolved, who may accept that a table loses its row rules, masks or denials or can be read by more people while set aside, or that some access cannot be put back exactly?
- If unresolved, who runs the set-aside, the restore and the drop, where are restore requests sent, and who checks for them before the drop?

### Guardrails

- Do not call a table unused because the history is silent when the history is short, has missing days or never records some kinds of read, such as reads that fail while the table is set aside.
- Do not call a table unowned because one project does not build it; another team's repository or a job outside version control may.
- Do not name someone as owner, record a decision or accept a gap on their behalf.
- Do not set aside, rename, restore, drop or change access on a live table, even when a decision approves it; hand the steps to the person who runs them.
- Do not let a restore overwrite, merge into or remove a table that has taken the old name.
- Do not treat a table that differs from its record as a half-finished step; stop and ask who made it.
- Do not put access back wider than it was, such as a grant on one column returned as a grant on the table.
- Do not count on the platform's own undo or time travel alone as the way back unless it is shown to cover the approved period, the name and the access.
- Do not use rehearsal results as proof about the real tables' data; say which tables have been through the steps.
- Do not copy live rows into the sandbox, and do not commit read logs that name people unless approved.

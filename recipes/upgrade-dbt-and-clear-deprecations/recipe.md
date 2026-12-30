---
id: upgrade-dbt-and-clear-deprecations
title: Upgrade dbt Core or its adapter with deprecations cleared or reported and an output parity report
trigger:
  - Every dbt parse prints deprecation warnings, and the next major dbt release turns them into errors.
  - A dbt Core or adapter release is needed for a fix, a support window or a platform requirement, and consumers must not see a different number.
  - An adapter release is due, and nobody knows whether it also moves the database engine or packages underneath it.
description: Clear dbt deprecation warnings at their source, reporting any the approved choice leaves, pin the approved dbt Core, adapter, engine or driver library and package versions, and compare each in-scope relation built on the old and new versions, reporting every difference and every unproven relation instead of editing models to match.
pitch: Move to a newer dbt with deprecations fixed at their source or reported, and a relation-by-relation report of what the upgrade changed.
search_title: Upgrade dbt and check for changes in output
job_category: maintain
area: transformation
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - dbt_project
  - dbt_version_pin
  - dbt_deprecation
  - approved_baseline
  - parity_report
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
  tools:
    - dbt
qualifiers:
  - Relations whose inputs the build environment cannot read stay unproven until those inputs are readable.
  - Updating jobs or tools that read dbt artifacts is separate work.
  - Pins on an install surface Vibedata or the platform manages last only until that surface is next updated.
  - Moving the project to another platform belongs to move-dbt-project-destination.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - dbt-refactor-output-identical
  - prove-dbt-change-safe
  - fix-failed-dbt-run
  - move-dbt-project-destination
evidence:
  features:
    - capturing-requirements
    - designing
    - planning
    - executing-the-plan
    - running-dbt-in-sandbox
    - verifying
  evals: []
---

## Prompt

Clear the project's dbt deprecation warnings where each is declared, reporting any the approved choice leaves, then upgrade to the approved targets, such as dbt Core <target_dbt_core_version> and adapter <target_adapter_version> where each moves, holding or moving the database engine or driver library and dbt packages as approved, without changing what the project produces. Inherit the Intent's repository, platform, Domain, sources and approved requirements, and settle only what they leave open. Deliver the fixed project files, the version pins on each approved install surface, and a parity report that compares every approved output built on the old versions with the same output built on the new versions from the same inputs and code, except fixes the old versions refuse or that change SQL, in isolation, under the approved match rule. Report each difference with its relation, columns, rows, size and cause, and each output the comparison cannot prove. Where an approved stop rule fires, deliver a report naming what blocks the upgrade and hold the change unshipped. Report every output difference, accept one only with approval, and never fix one by editing a model in this change.

## Verified by

- On the target versions, parsing the project and running the approved job commands show zero deprecation warnings, none silenced, filtered or downgraded; each warning the approved choice leaves is reported with its source and the reason it stays, and zero is not claimed.
- Each deprecation fix the old versions accept changes no compiled SQL on them, apart from values that also differ between two compiles of unchanged code; a fix only the target accepts, or an approved fix that changes SQL, is reported and compared as part of the upgrade.
- Every approved install surface and runtime pins the approved dbt Core, adapter, engine or driver library and package versions, and the dbt that runs the build reports those versions.
- In each approved target and run mode, including runs over state the old versions built, each in-scope output's new build matches its old build in row count, columns, types and, under the approved rule, values, or is reported as a difference.
- Each in-scope relation keeps the properties the approved scope names, such as object type, grants, comments, clustering or table format, or each change is reported as a difference; a named property that was not compared is listed as unproven.
- Values that differ between two builds of unchanged code on the same versions, such as run timestamps, run ids, snapshot validity columns or order-dependent sums and tie-breaks, are named per relation, pass only where the approved rule compares them equal, and are not counted as an upgrade change.
- Each difference names its relation, columns, affected rows, size and cause (dbt Core, adapter, engine or driver library, package, behaviour flag or run-to-run variation), or cause unknown with what was ruled out; one whose rows were not compared is listed unproven, not sized.
- Every test has the same outcome on both versions, and where a package moves its own models are compared too; each changed test outcome or package difference is reported with its cause.
- Each output the comparison cannot prove, such as a relation neither build can produce, a metric with no compared result, or a dependency outside the built scope, is listed with its reason and the report counts compared and unproven outputs; only an approved exclusion leaves one out of scope.
- Every difference stays in the report; one an approval names is marked accepted, never preserved. Where an approved stop rule fires, the report names each blocking item and which checks ran, claims no preservation, and the change stays unshipped; production is neither rebuilt nor changed.
- Each job or tool that reads dbt artifacts, such as state deferral, catalogs or docs, is listed as affected where the target changes an artifact schema version.
- No model, test, macro or seed logic changed: the change holds only deprecation fixes, version pins, approved package versions, approved behaviour-flag settings and approved in-project overrides; an edit the target requires, such as syntax it refuses, is reported as follow-up work.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, sources and approved requirements. Parse on the current and the target versions with every deprecation shown, including the approved job commands and the profile, and list each warning by class, source and version. Fix each where it is declared or as the approved choice says, and on the old versions prove the fixes they accept change no compiled SQL, using two compiles of unchanged code to tell run-stamped values apart. Before pinning, resolve the targets and check what else moves, such as the engine or driver library, packages, other adapters in a shared constraints file, behaviour-flag defaults and the Python version; pin what the approved choice holds and treat what moves as part of the comparison. Build the baseline on the old versions without any fix they refuse or that changes compiled SQL, and the new build with the same inputs, variables and build order, each in its own approved isolated location. Compare each in-scope output by row count, columns, types, values and the approved relation properties, in each approved run mode. Where a relation differs, rebuild it on the same versions to separate run-to-run variation, compare its values under the approved rule, and attribute the difference or record what was ruled out. Compare test outcomes, and list the jobs and tools that read dbt artifacts where the target changes an artifact schema version. Report every difference and every unproven output, and stop at the report.

### Compose

- authoring-dbt-project-artifact
- running-dbt-in-sandbox
- verifying

### Ask first

- If unresolved, which dbt Core and adapter versions are the target, and which dependencies may move with them (engine or driver library, dbt packages, other adapters or libraries in a shared constraints file), to which versions?
- If unresolved, which install surfaces and runtimes carry the pins, such as requirements, constraints and package lock files and CI or scheduler images, and may their Python version move where the target needs it?
- If unresolved, which outputs must match: every model, snapshot and seed or only those consumers read, plus any metrics or saved queries; in which targets and run modes, including runs over old-version state; and which may be left out, approved by whom?
- If unresolved, what is the match rule: exact values or a stated precision or tolerance, how are run-stamped columns, order-dependent results and tie-breaks compared, and which relation properties, such as grants or table format, must also match?
- If unresolved, what stops the change for a report: a difference, an unproven output, how many or which, or a dependency that cannot move; may an approval naming it accept one; and for each behaviour flag or default the target changes, is it adopted and reported or kept as before?
- If unresolved, where clearing a deprecation needs a held package to move, a file outside the repository, a behaviour flag change or a compiled SQL change, is it cleared, overridden in the project, or left and reported?
- If unresolved, where do the two builds and the report live, how long are copies kept, and may row values of sensitive columns appear in the report or must they be masked?

### Guardrails

- Do not silence, filter or downgrade a deprecation warning to reach zero; fix it where it is declared, or report it with its source where the approved choice leaves it.
- Do not let an adapter or package upgrade move the database engine or driver library or another dependency the approved choice holds; pin it, and compare anything that moves, or list it as moved and unproven where the approved scope does not build it.
- Do not edit model, test, macro or seed logic to make output match; report the difference, and route a wanted output change to separate work.
- Do not build either version into relations consumers read or change production; both builds go to the approved isolated locations.
- Do not keep baseline copies, the report or row values anywhere but the approved locations, or beyond the approved retention.
- Do not compare builds that read different inputs, variables, build order or package versions than the report names, and do not let the new build overwrite the baseline before the comparison ends.
- Do not count a relation that differs between two builds on the same versions as proven by a matching digest or as changed by the upgrade; compare its values under the approved rule.
- Do not treat a green build or a passing test suite on the new versions as proof of unchanged output; the proof is the comparison.
- Do not report the upgrade as preserving output while any in-scope output is unproven or differs under the approved rule; an approved difference is reported as accepted, not as preserved.

---
id: upgrade-engine-keep-files-readable
title: Upgrade the data engine or runtime with each reader's file access checked and an output parity report
trigger:
  - A new engine release writes a file or table format that earlier versions cannot open, and other tools still read those files.
  - The engine, client or runtime version in use reaches its end of support, and the platform will stop accepting it.
  - An engine upgrade is wanted for a fix or a feature, and nobody knows which readers or which numbers it would break.
description: Move the approved engine, client or runtime version, check each approved reader against every kind of data file the new version creates or changes, and compare each in-scope output built on the old and new versions, reporting every difference, unreadable file and unproven item before anything ships.
pitch: Upgrade the engine with a reader-by-reader file check and an output-by-output report of what the new version changed.
search_title: Check file access and results after an engine upgrade
search_description: Check that each reader can still open its files after an engine upgrade and compare each output with the previous version.
job_category: maintain
area: transformation
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - engine_version_pin
  - data_file
  - file_format_version
  - reader_inventory
  - approved_baseline
  - parity_report
works_with:
  platforms:
    - duckdb_local
    - motherduck
    - fabric_lakehouse
    - databricks
  tools:
    - dbt
qualifiers:
  - Needs the old and new versions both runnable in isolation; a version the platform no longer offers has no baseline.
  - Relations whose inputs the build environment cannot read stay unproven until those inputs are readable.
  - A reader outside the build environment stays unproven until its owner opens a test file with it.
  - A runtime setting or reader held outside the repository is changed by its owner; this outcome names what must change.
  - Upgrading dbt Core or its adapter belongs to upgrade-dbt-and-clear-deprecations.
  - Moving the project to another platform belongs to move-dbt-project-destination.
  - Speed and cost on the new version are not compared here; that is separate work.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - upgrade-dbt-and-clear-deprecations
  - move-dbt-project-destination
  - prove-dbt-change-safe
  - dbt-refactor-output-identical
evidence:
  features:
    - capturing-requirements
    - designing
    - verifying
  evals: []
---

## Prompt

Upgrade the data engine or runtime to <target_engine_version>, check whether everything that reads or writes its data files still can, and report what the new version changes in the output. Inherit the Intent's repository, platform, Domain, sources and approved requirements, and settle only what they leave open. Deliver the version pin on each approved install surface in the repository, the change needed on each one outside it, the approved format setting on each in-scope path that writes data, a reader report and a parity report. The reader report shows how each approved reader and writer, at the version it runs, handles each kind of file the new version creates from nothing or writes into. The parity report compares each in-scope output built on the old version with the same output built on the new one, from the same inputs and code apart from approved edits. Report each difference with its relation, columns, rows, size and cause, and list each file, reader, writer and output that stays unproven. Apart from that setting, change code only where the new version refuses it, as approved. Where an approved stop rule fires, name what blocks the upgrade and hold the change unshipped.

## Verified by

- Each approved install surface in the repository pins the approved target; one held outside it is reported with its owner and needed change, and is not claimed as moved until it reports the target. The new build's engine reports the target, and each dependency approved to stay is unchanged.
- Each approved reader, at its recorded version, opens a file or table of each in-scope kind that the new version created from nothing and reads every column's values and the same rows the new version reads, not only a row count; a refusal is reported as unreadable, and a reader not tried as unproven.
- Each approved reader or writer still works on an existing in-scope file or table after the new version writes to it, or is reported as refused or unproven; the report says whether that write changed the format and whether the old version can use existing and new files after a rollback.
- Each in-scope path that writes data is listed with the format it produces on the new version; one an approved reader refuses is fixed as approved, reported as a blocker, or, where an approval names it, left and listed as writing a format that reader cannot open.
- Where the approved format choice keeps older readers working, a file created without the setting is shown to be refused, or the report says which approved readers already open the new version's default and lists each one not tried on it as unproven.
- Each in-scope output matches its old-version build in row count, columns, types and, under the approved rule, values, in each approved run mode, including a new-version run over tables the old version built where outputs keep state, or is reported as a difference or listed as unproven.
- Values that differ between two builds on one version, such as run timestamps, float sums or tie-breaks, are named per relation, and are not credited to the upgrade or used to hide a difference that is.
- Each difference names its relation, columns, affected rows, size and cause, such as wider types, sum order or tie order, or says cause unknown with what was ruled out.
- Every in-scope model, snapshot and test has the same build or test outcome on both versions, or the change of outcome is reported by name with its cause.
- Apart from the approved format setting, each model, macro, test or contract edit is one the new version forces and an approval names; it gives the original's output on the old version or, if that cannot run it, is unproven there and compared across versions. No edit makes a differing value match.
- Each output neither version can build, reader or writer not tried and write path not checked is listed as unproven with its reason; each install surface, reader, write path or output the approval leaves out is listed with its reason, and the report counts proven, unproven and left-out items.
- An accepted difference stays in the report as accepted, never as identical. Where a stop rule fires, the report names each blocker and the change stays unshipped; production data is neither rebuilt nor changed.

## Agent guidance

### Instructions

Start with what moves and who reads. Resolve the target version and what it pulls along, such as extensions, client libraries or a runtime's bundled packages. List each surface that sets the version, each path that writes data, including scripts and loads outside the dbt project, and each approved reader and writer with the version it runs. Create a small file of each kind from nothing on the new version, read its format version, and read every column of it with each reader; writing into an existing file is a separate test, because it can keep the old format and hide the problem. Apply the approved format setting where the file is created, and repeat. Find the code the new version refuses, get approval for each kind of edit, and prove it unchanged on the old version first where that version accepts it. Then build the in-scope outputs on both versions with the same inputs, variables, build order and engine settings, each in its own isolated location, and build twice on each version to separate run-to-run variation. Where outputs keep state, run the new version over a copy of the tables the old version built. Keep each pass's results before a later pass overwrites them. Compare outcomes, columns, types and values under the approved rule, and find a cause for each difference. Leave a repeatable check that an approved older reader opens a newly created file where the approved scope includes one. Report what is proven, different and unproven, and what a rollback could still open.

### Compose

- authoring-dbt-project-artifact
- running-dbt-in-sandbox
- verifying

### Ask first

- If unresolved, which engine, client or runtime version is the target, what may move with it, such as extensions or bundled libraries, and which install surfaces and runtimes, including scheduled jobs, carry the version and which may stay behind?
- If unresolved, who still reads or writes the data files or tables, at which versions, such as other jobs, services, notebooks, BI tools and CI, and may any of them be upgraded, retired or left untested?
- If unresolved, does the format stay usable by the oldest approved reader and writer, or move forward once they are upgraded; does this differ by file; may a change that cannot be undone be made; and must the old version still open the files after a rollback?
- If unresolved, which paths that write data are in scope, including loads, fixtures and helper scripts, and who approves leaving one as it is?
- If unresolved, which outputs must match, in which targets and run modes, including runs over tables the old version built, and which may be left out; are values matched exactly or within a tolerance, and how are run-stamped columns, sum order and ties treated?
- If unresolved, where the new version refuses existing code or returns a type a contract rejects, is the code edited, a compatibility setting used, the contract changed, or the upgrade stopped?
- If unresolved, what stops the change: an unreadable file, a failed build, a value difference, or an unproven item; and who may accept one by name?
- If unresolved, where do the builds, test files and reports live, how long are they kept, who may see row values, and does this change include a repeatable readability check?

### Guardrails

- Do not take the upgraded engine reopening its own file as proof that it is readable; use each approved reader at the version it runs.
- Do not test readability only on a file the old version created; also test one the new version created from nothing.
- Do not convert, rewrite or raise the format of an existing production file or table to test the upgrade, or build either version into relations consumers read; use isolated copies and locations.
- Do not raise a file or table format while a reader or writer still in use cannot work with the new one; an approved upgrade or retirement counts only once done, and any other exception needs an approval naming that reader or writer and file.
- Do not edit a model, test or contract to make output match; apart from the approved format setting, edit only what the new version refuses, as approved, and report the rest.
- Do not let the upgrade move dbt Core, its adapter or another dependency the approved choice holds; stop and report where the target needs one to move.
- Do not compare builds that differ in inputs, variables, build order or engine settings beyond what the report names.
- Do not treat a green build, a passing test suite or matching row counts as proof of unchanged output; the proof is the comparison of values.
- Do not say every file is readable or all output is preserved while an in-scope reader, writer, write path or output is unproven or differs; state what was covered.
- Do not keep build copies or row values outside the approved locations or beyond the approved retention.

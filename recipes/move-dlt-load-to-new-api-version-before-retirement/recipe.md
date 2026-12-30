---
id: move-dlt-load-to-new-api-version-before-retirement
title: Move a dlt load to a new source API version before the old one retires, with each landed difference accounted for
trigger:
  - A source's owner announced a retirement date for the API version a dlt load reads, and the old version still serves.
  - A load must move to a successor API version that serves the same records in a new shape before a deadline.
description: Move a running dlt load to a new source API version while the old one still serves, land the same window through both into non-production, name every difference and explain it or report it unexplained, and hand over a pull request with the cutover for a person to run.
pitch: Move a dlt load to the new API version before the deadline, with every difference in what lands named and explained or flagged.
search_title: Move a dlt load to a new API version
job_category: maintain
area: ingestion
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - dlt_pipeline
  - dlt_resource
  - bronze_table
  - schema_change
  - source_api_version
  - cutover_plan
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
    - dlt
qualifiers:
  - Needs the existing dlt load, both API versions reachable with their credentials, and a non-production target.
  - Needs the retirement notice or the source's documentation of the new version.
  - Stops at a pull request and cutover steps for a person to run; production stays on the old version.
  - A load already broken by a change, or an old version already gone, belongs to fix-dlt-load-after-source-change.
  - A breaking change to a published relation belongs to versioned-data-contract-cutover.
  - Building a new load belongs to api-to-bronze-incremental-contract and its source-type siblings.
  - Covers a dlt load of an API; a file or database load, or a change of dlt release, is outside this Recipe.
  - A difference in records neither version returns in the compared window cannot be shown.
  - On Snowflake the API needs an external access integration, and its credential a SECRET the load names.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - fix-dlt-load-after-source-change
  - versioned-data-contract-cutover
  - api-to-bronze-incremental-contract
  - profile-api-source-from-docs
evidence:
  features:
    - generating-dlt-pipeline
    - verifying
    - shipping
  evals: []
---

## Prompt

Move the dlt load <load_name> of <source_name> from API version <old_version> to <new_version> before <retirement_date>, as <retirement_notice> announces, while the old one still serves. Land the same approved window through both into separate non-production targets and compare what lands. Name every difference by record and field, say whether it is the same data in a new shape or a real difference, and give each its cause with its evidence. Ask me how to treat each change the data does not settle, such as a moved field, a new unit or wording, a new field or records only one version returns. Change the load so it reads the new version as approved, keeping the published columns of <downstream_relations> unless a change is approved. Prove the moved load lands what the source and approved rules justify, and that history and the saved position cross the switch as approved. Open a pull request, where approved, with each difference, its cause or that it is unexplained, its treatment, the cutover for a person to run before the deadline and what is unproven. Report a difference that has no cause as unexplained and follow the approved rule for it. Do not switch production.

## Verified by

- Both versions read the same approved window into separate non-production targets, and the outcome states the window, each version and its row and key counts; a version that cannot be read is reported, never compared as empty.
- Every difference between the landed sets on the compared fields is named by record key and field, or counted by cause where approved, and classed as the same data in a new shape, a real difference with its cause, or unexplained; one catch-all cause or an unlabelled part does not pass.
- A difference with no cause is reported unexplained, and the run stops or follows the approved rule; it is never folded into an explained class or left out of the comparison.
- A converted value equals the old version's value on every shared key where both serve the same record state, exactly or within the approved tolerance, else a named real difference; one that cannot convert exactly is refused, held, rounded or fails the run as approved, and counted, never silently.
- Records only one version returns are each landed, held aside or excluded and counted as approved, with their cause or reported unexplained; none disappears silently, and the outcome says how many took each path.
- The values the moved load lands equal values derived independently from the source's own records under the approved rules, not from the moved load's code, on every landed field bar any the user approved leaving out, which are named unverified.
- Each window the moved load reads is read to the end with no duplicate or gap and lands every record the source lists bar those held aside, excluded or refused as approved and counted; a rerun with no source change in between changes no landed business value or row count under the write mode.
- The relations in scope keep published columns, types and grain bar an approved compatible change, which is listed, and their rows equal values derived from the source and approved rules, not the moved load; a breaking change goes to versioned-data-contract-cutover; others are named unverified.
- Rows landed before the switch follow the approved history rule; rows the new version no longer returns, and deletes only it reports, are kept, labelled or removed as approved and counted; the position crosses with no gap or duplicate; a repeated re-land changes no business value or row count.
- Until a person runs the cutover, production reads the old version; the outcome shows which version a run reads, how to switch, whether merging the change itself switches it, and how to switch back or why it cannot; a run against a retired version fails visibly, not as an empty success.
- Where approved, the pull request, otherwise the handover, states each difference, its cause or that it is unexplained, its treatment, the cutover steps and deadline, and what remains unproven; production is neither switched nor rerun.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, sources and secrets. Read the retirement notice or the new version's documentation first. Run the existing load as it is against the old version and a copy of it against the new one over the same approved window, each into its own non-production target, and compare the landed sets on the approved record identity, matching by values, not field names. Settle each difference the data cannot settle with the user before treating it. Then change the load to read the new version as approved, choosing the version by configuration where the repository allows; where the shipped load can read both, run it over the same window on each, else compare its output with the old load's; the comparison of record uses the shipped load. Check the new version's paging or position to the last page, every approved conversion and its refusals, a rerun of the same window, and the approved history rule across the switch, including cases the window does not carry such as several pages or a refused value. Derive expected values from the source's own records, not from the load. Unit-test the load for each version and rebuild the relations in scope. Write the cutover as steps a person runs before the deadline, naming any credential or scope production needs for the new version and, where merging switches production, making the merge its first step, with the queries that prove it. Open the pull request with the evidence.

### Compose

- discovering-source-schema
- generating-dlt-pipeline
- dlt-unit-testing
- running-dlt-in-sandbox
- running-dbt-in-sandbox
- ingestion-data-testing
- verifying
- shipping

### Ask first

- If not given, which resources, window and non-production environment are compared, within what source call or cost budget, and which field identifies the same record, and the same nested element, in both versions; and may any landed field stay outside the comparison?
- Which differences count as the same data in a new shape, such as timestamp precision or number form, after which conversion, and which values must match exactly or within what tolerance?
- For a moved, renamed or reworded field, or a new unit: is it mapped, kept as the new version sends it, or refused, on what evidence; and what does a value that cannot convert exactly do?
- For a field only one version carries: land a new one, land it unexposed or ignore it; for one the new version drops, null and flag, derive it on evidence or stop; and who may see personal or sensitive data in which consumer-facing relations?
- For records only one version returns, such as a status the old version cannot express, and any other records the user wants left out: land them, hold them aside or exclude them, and are they listed or counted?
- Are rows landed before the switch re-landed through the new version or kept and labelled; if the key or its values change, how is a pre-switch row matched and deduplicated; what happens to rows the new version no longer returns and deletes only it reports; how does the position cross?
- What happens to a difference with no cause: stop, or accept with sign-off; may a compatible published column change be made here; which readers must agree before a published column's values are reworded; and may the pull request open while a difference is unexplained?
- Are differences listed by record or counted by cause; may record values appear in the pull request or the comparison record; and where may the comparison targets and any captured copies live, and for how long?

### Guardrails

- Do not map one field to another because their names look alike; a mapping needs the approved evidence, such as values that agree on shared keys after any approved conversion or the source owner's documentation.
- Do not convert a value through a form that can lose it, such as a float for money, or round, default or drop a value to make the versions agree; an approved rounding or default is applied as approved and counted.
- Do not filter records the new version returns to match the old version's row set unless that exclusion is approved and counted.
- Do not drop or rename a published column, relax a published relation's contract or a test, or leave records out of a relation to hide a difference, unless that exact compatible change is approved; do not expose a new field to consumer-facing relations unless approved.
- Do not explain a difference by a cause its evidence does not show; report it unexplained.
- Do not move a production saved position or re-land history beyond the approved rule; both happen only in the approved non-production run or the cutover a person runs.
- Do not copy record values or captured source copies into the repository or the pull request unless approved, and keep any approved copy to its approved place and duration.
- Do not read the source in a way that moves a position or acknowledgement it keeps for the production load, or spends rate limit, quota or paid calls beyond the approved budget; stop and report where the source offers no safe read.
- Never commit or post a credential or secret, including one quoted in a log.
- Do not switch production to the new version, run the cutover, or claim the first production run on it passes; the pull request is the stop-line.

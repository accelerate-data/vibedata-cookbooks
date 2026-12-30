---
id: recertify-governed-metrics-after-change
title: Keep governed-metric sign-offs current; lapse one a counted signalled change reaches; re-check, re-sign, flag or hold it
trigger:
  - A governed metric was signed off once against the figures the business trusts, then its formula, population, grain or a mart under it changed and nobody re-checked it.
  - Nobody can say which governed metrics are still covered by a sign-off, or what each sign-off was checked against.
  - A mart column changed upstream and nobody can say which signed-off metrics it put out of date.
  - Readers cannot tell whether a governed metric they use is still signed off.
description: Record which governed metrics are signed off and what each rests on, and show readers each metric's status. On each run, lapse the sign-off of a metric a signalled change the approved rule counts reaches, re-check each metric due against the approved reference figures, and re-sign it, hold it for approval or record it matched, flag it with each difference sized as permitted, or leave it unproven.
pitch: Keep a record of which governed metrics are signed off, show readers their status, lapse a sign-off a signalled counted change reached, and re-check the metric.
search_title: Recertify governed metrics after a change
search_description: Record which governed metrics are signed off, lapse a sign-off when a counted change reaches it, and re-check the metric against its reference figures.
job_category: maintain
area: semantic-layer
readiness: planned
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - governed_metric
  - semantic_model
  - metric_signoff
  - data_lineage
  - reference_output
  - metric_reconciliation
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
    - ossie
qualifiers:
  - Needs governed metrics in a semantic model over built marts, and owner-named reference figures.
  - Needs the owner's sign-off practice; the first run records an existing or new sign-off only on a matching re-check.
  - Planned until the semantic model can show readers a metric's sign-off status; the evidence record sits beside it.
  - Defining a metric belongs to governed-metrics-in-semantic-model.
  - A one-time model audit belongs to audit-semantic-model-against-sql-and-warehouse.
  - Tracing one metric's lineage belongs to trace-governed-metric-to-sql-and-sources.
  - Explaining why a flagged metric differs belongs to explain-report-number-differences.
  - It records, re-checks and reports; fixing a metric or mart, and withholding readers' access, are outside it.
  - The record-beside path assessed on duckdb_local only; no listed platform runs the complete outcome yet.
related:
  - governed-metrics-in-semantic-model
  - audit-semantic-model-against-sql-and-warehouse
  - trace-governed-metric-to-sql-and-sources
  - explain-report-number-differences
  - prove-dbt-change-safe
  - bi-calculations-to-governed-metrics
evidence:
  features:
    - querying-semantic-model
    - running-dbt-in-sandbox
    - capturing-requirements
    - designing
    - planning
    - executing-the-plan
    - verifying
  evals: []
---

## Prompt

Keep a sign-off record for <governed_metrics> and show readers each metric's status; on each run, lapse the sign-off of any metric a signalled change the approved rule counts reaches, then re-check every metric due against <reference_figures> and re-sign, hold for approval, flag or leave it unproven as approved. Deliver a run report and one entry per in-scope governed metric stating its status, what it rests on (definition, population, grain, the columns it reads toward the sources, its reference figures and their scope, and once re-checked the revision, data state, reference version, result and date, as permitted) and the change that reached it. A re-check matching the reference within approved tolerance, basis and precision signs off a metric the approved scope lets be signed off, marks it matched and awaiting approval, or records it matched only, as approved; a difference beyond tolerance that is not accepted leaves it flagged, with sizes, and causes where evident, as permitted. Rewrite an entry only when its status or what it rests on changes, and add or drop one only as the approved scope and identity rules say. Change no metric definition, mart's logic or reference figure.

## Verified by

- The record has one entry per in-scope governed metric with status, scope and basis; an excluded metric is listed with its reason, one in only the model or only the record is reported, and a rename or retirement keeps, drops or marks the sign-off retired as the approved identity rule says.
- Each in-scope entry names its definition, population, grain, the relations and columns it reads to the approved reach or a stated gap, and once re-checked the revision, data state, reference figures and version, result and date, as permitted; each exists as built; reading nothing is unproven.
- Readers see each in-scope metric's current status in the semantic model, in step with the record; a metric without a current sign-off, such as lapsed, expired, flagged, awaiting approval or amendment, matched only, incomplete or unproven, stays readable, shown as such, never as signed off.
- A change the approved rule counts and a signal shows lapses the sign-off or status of the metric it reaches, also through a relation beneath it, found by lineage, and names the changed part; a change the rule does not count, or the run's own status write, lapses nothing.
- A metric built on another lapses naming the operand that lapsed it, as approved; a kind of counted change no approved signal shows is stated as not detected; a footprint stopping short of the approved reach is recorded with where and why and keeps or loses the sign-off as approved.
- A re-check compares what the semantic model returns for the metric, on relations built from the revision being checked, with the approved reference figures on the same approved basis and precision, never a stored or earlier answer of its own; a stale build or basis mismatch leaves it unproven.
- A match signs off a metric the approved scope lets be signed off, marks it matched and awaiting approval, or records it as matched only, as approved; an owner's approval shows the approver, date and result it covers, is recorded only from the approver, and ends at a later lapse or as approved.
- A difference beyond approved tolerance, not accepted, flags the metric, sizing each differing cell; an accepted difference names its cell, size, owner, approver and date, covers up to that size only and lasts as approved; a metric whose differences are all accepted matches; all shown as permitted.
- A cell the metric answers that the reference lacks is never signed off: it is listed as not covered or leaves the metric unproven, as approved, unless the approved empty-value rule says the pair matches; a reference figure the metric leaves blank is a difference unless that rule says so.
- A sign-off covers only the approved grains and slices its reference holds and states what it does not cover; the metric stays unproven where the approved rule requires full coverage, and an unreadable metric is unproven with its refusal recorded.
- Re-checks and sign-off expiry follow the approved cadence; an entry changes only with its status or what it rests on, a due re-check's data state and date included; a failed or stopped run keeps lapses it found, else leaves record and reader status as they were or marks touched entries incomplete.
- No metric definition, mart's logic or reference figure is altered; the report counts each standing difference and gap with its cause where evident, else as unexplained, and names each kind of counted change no approved signal shows as not detected, such as a counted but unsignalled data edit.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, semantic model, marts and approved requirements, and resolve only the semantics they leave open. Read the metric definitions and the relations beneath them from the compiled project at the revision built on the platform, and work out each metric's footprint from the columns it reads, following lineage to the approved reach; read a derived metric through its operands and treat an empty footprint as leaving the metric unproven. Compare each footprint and approved signal with the record, lapse each metric a signalled counted change reached and name the part, re-check every metric the approved cadence makes due over the approved grains and slices the reference covers, write only entries whose status or what they rest on changed, a due re-check's data state and date included, and write lapses to the record and the status readers see first, then show every other entry it will change as incomplete to readers, replace the record whole and bring that status in step, so a failed run keeps the lapses it found and leaves every other entry as it was or shown incomplete.

### Compose

- querying-semantic-model
- running-dbt-in-sandbox
- capturing-requirements
- designing
- planning
- executing-the-plan
- verifying

### Ask first

- If unresolved, which governed metrics are in scope (is a metric never signed off listed, signed off for the first time or left out), which are excluded and why, how is a rename recognised (stable id or name), does it inherit the sign-off, and is a retired metric kept as history or removed?
- If unresolved, which reference figures and window does each metric answer to, who owns them, to what precision and tolerance and on what basis (as-of date, calendar and time zone, unit, currency or rate, entity), and what does an empty, absent or zero-denominator value show on either side?
- If unresolved, may a difference be accepted so the metric can still be signed off, listed with its owner, who approves it, does it survive a later lapse or expire, and is a flagged metric whose difference stands also marked awaiting an owner's amended reference or metric?
- If unresolved, what counts as a change reaching a metric (its formula, population or grain, a column it reads, a relation's rows, filter, join or grain, an operand, an amended reference or approved rule) and by what signal; do a description or an edit to data a population reads count?
- If unresolved, where may the record and any copy of the reference figures live, who reads them, may figures, sizes, cell identities or restricted names appear, how long is each kept, retired history included, and which environment and data state may be built to re-check?
- If unresolved, does a matching re-check sign a metric off on its own or wait for an owner's approval, who may give it, does an approval carry over a matching due re-check with no lapse since, expiry or the first run, and how is a metric's status shown to readers in the semantic model?
- If unresolved, how often is a metric re-checked, signed off or not (every run, only when a counted change reaches it, or on a schedule), is every in-scope metric due on the first run, and does a sign-off expire?
- If unresolved, which grains and slices must a sign-off cover, with the rest not covered or the metric unproven, how far toward the sources must a footprint reach, and may a metric whose footprint stops short keep its sign-off with the gap stated?

### Guardrails

- Do not change a metric, mart, semantic definition or reference figure to make a number agree, and do not mark a metric signed off except on a matching re-check and, where the approved rule requires it, the approver's own recorded approval.
- Do not sign off a metric on a grain or slice the reference does not cover or on an earlier stored result; a figure the reference lacks or leaves blank, or the metric leaves blank, is never a match unless the approved empty-value rule says so.
- Do not compare a metric with its own earlier output, or let the re-check's own definition stand as the reference.
- Do not re-check a metric on relations not built from the revision being checked, or record a result for a revision that was not built and checked.
- Do not withhold, hide or remove a metric without a current sign-off from readers, or show it as signed off; report its status.
- Do not claim to detect a counted change no approved signal shows, such as a counted, unsignalled edit to data a population reads; state it as not detected.
- Do not write the record, a copy of the reference figures, a compared figure or a cell identity anywhere but the approved location, or keep one beyond the approved retention.

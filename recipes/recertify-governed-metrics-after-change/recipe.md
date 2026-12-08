---
id: recertify-governed-metrics-after-change
title: Keep a governed-metric sign-off record that lapses when a counted change reaches the metric
trigger:
  - A governed metric was signed off once against the figures the business trusts, then its formula, population, grain or a mart under it changed and nobody re-checked it.
  - Nobody can say which governed metrics are still covered by a sign-off, or what each sign-off was checked against.
  - A mart column changed upstream and it is unclear which governed metrics it reaches.
  - A metric's definition or inputs changed and its sign-off was not re-checked, so it still says the metric matches the figures it was signed off against.
description: Keep a record of which governed metrics are signed off and what each rests on. On each run, lapse the sign-off of a metric reached by a change the approved rule counts, re-check every metric not signed off against the approved reference figures, and re-sign it as the approved rule says, with its evidence, or flag it with the size of each difference.
pitch: Keep a record of which governed metrics are signed off, lapse a sign-off a counted change reached, and re-check it.
job_category: maintain
area: semantic-layer
readiness: planned
function:
  - cross-functional
domain_objects:
  - governed_metric
  - metric_signoff
  - metric_footprint
  - reference_figure
  - metric_reconciliation
works_with:
  platforms:
    - duckdb_local
    - motherduck
    - fabric_lakehouse
    - fabric_warehouse
    - redshift
    - databricks
  tools:
    - dbt
    - ossie
qualifiers:
  - Needs governed metrics in a semantic model over built marts, and owner-named reference figures.
  - Creates the record on the first run where none exists.
  - Planned until the semantic model holds metric certification readers see; here the sign-off is a record beside it.
  - Defining a metric belongs to governed-metrics-in-semantic-model.
  - A one-time model audit belongs to audit-semantic-model-against-sql-and-warehouse.
  - Tracing one metric's lineage belongs to trace-governed-metric-to-sql-and-sources.
  - It reports lapses only; fixing a metric or mart, and withholding readers' access, are outside it.
  - Intended on all six platforms; checked against duckdb_local only, the other five unassessed.
related:
  - governed-metrics-in-semantic-model
  - audit-semantic-model-against-sql-and-warehouse
  - trace-governed-metric-to-sql-and-sources
  - bi-calculations-to-governed-metrics
evidence:
  features:
    - querying-semantic-model
    - running-dbt-in-sandbox
    - capturing-requirements
    - designing
    - executing-the-plan
    - verifying
  evals: []
---

## Prompt

Keep a sign-off record for <governed_metrics> and, on each run, lapse the sign-off of any metric a change the approved rule counts has reached, then re-check every metric not signed off against <reference_figures> and re-sign, hold or flag it as approved. Inherit the Intent's context and approved requirements; resolve only what they leave open. Deliver one entry per in-scope governed metric stating its status, what it rests on (definition, population, grain, the relations and columns it reads down to the sources, its reference figures and their scope, the result and its date, as far as the approved rule lets them be recorded) and the change that reached it. A re-check matching the approved reference within approved tolerance, basis and precision re-signs the metric or marks it matched and awaiting approval, as approved; a difference beyond tolerance that is not an accepted one leaves it flagged or unproven, with sizes and causes found. A signed-off metric that no counted change, approved re-check or approved expiry reaches keeps its entry untouched, and a run with nothing changed writes nothing the approved rule does not require. Change no metric, mart or reference figure.

## Verified by

- The record has one entry per in-scope governed metric with status, scope and basis; an excluded metric is listed with its reason, one in only the model or only the record is reported, and a rename or retirement keeps or drops the sign-off as the approved identity rule says.
- Each entry names its definition, population, grain, the relations and columns it reads to the sources, its result and date, with figures, values, sizes and cell identities shown as approved; each named item exists in the built project; reading nothing is a fault.
- A change the approved rule counts and a signal shows lapses the metric it reaches, also through a relation beneath it, found by following what it reads, not its text, and names the changed part; a change the rule does not count lapses nothing.
- A metric built on another lapses naming the operand that lapsed it, as approved; a metric no counted change reached keeps its entry; a change the rule counts but no signal shows, or a footprint ending before the sources, is recorded with where and why and stated as not detected.
- A re-check compares recomputed values with the approved reference figures on the same approved basis and precision, never with a figure stored in the record; a basis mismatch is reported as one, and the verdict never depends on a stored result.
- A match re-signs the metric or marks it matched and awaiting approval, as approved; an approval shows approver, date and the result it covers, and ends at a later lapse.
- A difference beyond approved tolerance, not an accepted one, leaves the metric flagged with its size at each differing cell as permitted; an accepted difference names its cell, size, owner, approver and date and covers only that size; a metric with only accepted differences shows signed off, listed.
- A cell the metric answers that the reference lacks is never signed off: it is listed as not covered or leaves the metric unproven, as approved; an unreadable metric is unproven with its refusal recorded; a reference figure where the metric answers nothing is a difference unless approved as zero.
- A sign-off covers only the approved grains and slices its reference holds and states what it does not cover, and the metric stays unproven where the approved rule requires full coverage.
- A metric not signed off is re-checked every run unless approved otherwise; a sign-off the rule expires or re-checks on schedule changes as it says, and no other entry is rewritten unless its outcome changes, so an unchanged run writes nothing else.
- No metric, mart, semantic definition or reference figure is altered and the only artifact written is the record; where a copy is approved to show detection it is discarded and the platform's relations remain as built, and where none is approved detection is reported unproven.
- The report counts each standing difference and gap with its cause and states each kind of change it does not detect, such as an edit to data a population reads, or drift in a signed-off metric's data, unless the approved rule has them re-checked.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, semantic model, marts and approved requirements, and resolve only the semantics they leave open. Read the metric definitions and the relations beneath them from the compiled project, and work out each metric's footprint from the columns it reads, following lineage to the sources; read a ratio through its operands and treat an empty footprint as a fault. Compare each footprint with the record, lapse what changed and name the part, re-check every metric not signed off over the grains the reference covers, and write only entries whose outcome changed. Where a copy is approved, run detection in a discarded copy of the project, data and record, changing each kind of counted change the model can exercise, and confirm that the metrics the approved rule says it reaches lapse and no others, the live record is unchanged and a rerun on the repository's own build writes nothing; a kind it cannot exercise is stated as not demonstrated.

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
- If unresolved, which reference figures and window does each metric answer to, who owns them, to what precision and tolerance and on what basis (as-of date, unit, currency or rate, entity), and what does an empty or zero-denominator value show on either side?
- If unresolved, may an accepted difference stand beside a sign-off, listed with its owner, and who approves it?
- If unresolved, what counts as a change reaching a metric (its formula, population or grain, a column it reads to the sources, a relation's rows, filter, join or grain, an amended reference, an operand) and by what signal; does a rename, description or edit to data a population reads count?
- If unresolved, where is the record kept, who reads it, may figures, differing values, sizes or cell identities appear in it and for how long, how long is retired history kept, and which environment may be built to show detection and for how long, or is detection reported unproven?
- If unresolved, does a matching re-check re-sign a metric on its own or wait for an owner's approval, who may give it, and who is told of a lapse, flag or unproven metric: the record only, or named people?
- If unresolved, is a signed-off metric re-checked every run, only when a counted change reaches it, or on a schedule, does a sign-off expire, and what does the record show for a standing difference: reference amended, metric changed by its owner, or left flagged?
- If unresolved, which grains and slices must a sign-off cover, is a metric signed off over those its reference holds with the rest not covered, or does it stay unproven without full coverage?

### Guardrails

- Do not change a metric, mart, semantic definition or reference figure to make a number agree, and do not edit a record entry by hand to sign a metric off.
- Do not sign off a metric on a figure the reference does not hold, a grain or slice it does not cover, or an earlier stored result; a missing figure is never a match.
- Do not compare a metric with its own earlier output, or let the checker's own definition stand as the reference.
- Do not accept a green check without confirming what it examined; a check that cannot fail proves nothing.
- Do not withhold, hide or remove a lapsed metric from readers; report the lapse.
- Do not claim to detect a change it cannot see, such as an edit to master data a population reads that the approved rule leaves out; state the limit.
- Do not change the repository's own files or the platform to show detection; make a demonstration change only in an approved discarded copy, and leave the platform's relations as built.
- Do not write the record, a compared figure or a cell identity anywhere but the approved location, or keep one beyond the approved retention.

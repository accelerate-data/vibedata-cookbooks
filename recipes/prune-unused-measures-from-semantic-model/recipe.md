---
id: prune-unused-measures-from-semantic-model
title: Prune unread or replaced measures from a semantic model, with evidence for each removal and proof the rest is unchanged
trigger:
  - A semantic model has collected measures over several changes, nobody can say which ones anything still reads, and nobody dares delete them.
  - A newer governed metric was meant to replace an older measure, and the old one is still declared next to it.
  - Someone must remove a published measure and needs to show who reads it, what replaces it, and that the remaining metrics still return the same figures.
description: List every measure of a semantic model with the readers found, flag deprecated the ones the approved rules allow removing and, once the approved period has passed, re-check and remove them, keep and explain the rest, and prove each kept metric unchanged; code only, unseen readers are stated.
pitch: Remove semantic-model measures nothing in the searched scope reads or a governed metric replaces, after flagging them, and prove every kept metric unchanged.
search_title: Prune unused measures from a semantic model
search_description: Flag measures nothing reads or a governed metric replaces, remove them once the approved period ends, and prove every kept metric is unchanged.
job_category: build
area: semantic-layer
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - semantic_model
  - governed_metric
  - metric_consumer
  - metric_deprecation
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
  - Needs an existing semantic model, its marts and the places that may read its metrics.
  - Readers are sought only where the approved scope and any usage log reach; others are unseen.
  - Defining or fixing a metric belongs to governed-metrics-in-semantic-model and the audit Recipe.
  - Marts, contracts and seeds are never changed to make a removal pass; a reader moves only if approved.
  - Code only; withdrawing a metric from a deployed semantic-layer service or BI tool is outside this Recipe.
  - A removal that breaks a published contract belongs to versioned-data-contract-cutover.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - governed-metrics-in-semantic-model
  - audit-semantic-model-against-sql-and-warehouse
  - trace-governed-metric-to-sql-and-sources
  - bi-calculations-to-governed-metrics
  - versioned-data-contract-cutover
evidence:
  features:
    - capturing-requirements
    - designing
    - planning
    - semantic-model
    - validating-semantic-model
    - running-dbt-in-sandbox
    - verifying
  evals: []
---

## Prompt

Prune <semantic_model>: list every measure with the readers found in <reader_scope> and, where one exists, <usage_log>, decide for each whether it is removed, kept, left unproven or flagged deprecated with removal pending under the approved rules, flag each approved removal deprecated and, once the approved period has passed, re-check its readers and remove it, and prove every kept metric unchanged. Inherit the Intent's repository, platform, Domain, marts and approved requirements, and resolve only the semantics they leave open. Deliver the inventory with each measure's readers, the places searched and the evidence; each removed measure with its no-reader or replacement evidence, the deprecation flag a reader of the model meets before removal, and the re-check between the two; each kept, unproven or pending measure with its reason; and before and after figures for every kept metric. Deliver the changes as code and publish nothing.

## Verified by

- Every measure appears with its readers found, the places searched and one disposition: removed, kept with a reason, unproven, or flagged deprecated with its earliest removal point; measures outside the approved scope are shown or counted with their reason and unchanged.
- Each removed measure shows that nothing in the approved scope reads it, that its approved replacement matches on the approved comparison, or that the approved in-use rule allowed it, its readers named or counted as approved; a differing replacement counts only where approved, its difference named.
- The record shows, per removed measure, its deprecation flag, when readers of the model could first meet it, the measure declared and queryable from then to its approved removal point, and a reader re-check at or after that point, just before removal; any other sequence fails.
- Each kept metric returns the same figures after as before, on the same data state, at the approved grains and precision; an earlier difference from its independent value is sized and named, not fixed here, and a shape the model cannot query keeps its independent value and refusal.
- Each kept metric's figures are shown beside a value derived independently from the sources and approved definitions; no kept metric's definition, description or binding differs, except a reader the user approved moving, which still resolves and returns the same figures or its approved difference.
- No mart, contract or seed is edited to clear a removal, and no measure a published contract names is removed; a reader left broken by an approved removal, or a check that fails because of it, is named with its cause and reported failing, never muted.
- A measure a metric, test, saved query or contract reads by name has that reader named; it is kept where a published contract names it, else follows the approved in-use rule; a same-name hit not counted is listed with its reason, and one the evidence cannot separate counts unless approved otherwise.
- The reader search is shown able to find a known reader of a kept measure in the same scope; a search that found nothing over a scope it cannot read is reported unproven.
- Where no usage log exists, or its window or users are partial, the outcome says readers outside the approved scope are unseen, and no removal is described as safe for them.
- A removal the evidence or the approved rule does not allow is left in place and reported with its reason.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, marts and approved requirements, and resolve only the semantics they leave open. Treat each metric and measure the model declares as a measure here; prove a kept one unchanged through the metrics that return it. Read the model itself to list every measure, then find each one's readers across the approved scope, such as other metrics, tests, saved queries, report definitions, contracts, open branches and any usage log, telling a reader of the metric apart from a reader of a different object that shares its name, and treating any check that fails when the measure is dropped as a reader. Show the search can find a known reader before relying on an empty result. Settle with the user which measures may be removed and which are kept, unproven or pending. Flag each approved removal deprecated in the model so a reader of it meets the flag, and keep it declared and queryable; once the approved period has passed, counted from when readers could first meet the flag, re-run the reader search and remove it only if the approved rule still allows. Capture each kept metric's figures before the first change, re-run them on the same data state after, and compare them with an independent computation. Record every removed measure with its evidence, and state what the checks could not see.

### Compose

- capturing-requirements
- designing
- planning
- semantic-model
- validating-semantic-model
- running-dbt-in-sandbox
- verifying

### Ask first

- If unresolved, which semantic model is in scope, which of its measures may be considered, and which places may be searched for readers, such as other metrics, tests, saved queries, report definitions, contracts, open branches, other repositories or a usage log?
- If unresolved, is there a usage log, and what window and users does it cover, or is a measure with no reader in the searched scope kept, removed or left unproven, and may individual readers be named or only counted?
- If unresolved, how is a measure flagged deprecated where the model has no field for it, how long must it stay flagged and queryable after readers can first meet the flag, who must be told, and is the removed definition archived?
- If unresolved, where a newer metric replaces an older measure, must the replacement return the same figures on a stated comparison, or may a difference be accepted and listed, and is a replacement from a different population or numerator a replacement at all?
- If unresolved, what happens to a measure a reader other than a published contract still uses: is the reader moved, is the measure kept, or is it removed with the reader named?
- If unresolved, may a measure that other measures or time-based metrics are built from be removed together with them, or is it kept?
- If unresolved, at which grains, periods and precision must each kept metric's figures match before and after, and where may the captured figures be kept and for how long?

### Guardrails

- Do not treat the absence of a usage log as proof that nobody reads a measure; removal on searched-scope evidence alone follows the approved rule and states the limit.
- Do not remove a measure before its approved removal point, counted from when readers could first meet its flag, or without re-checking its readers at or after that point.
- Do not count a reader of a different object that shares the measure's name as a reader of the measure unless the reason is listed.
- Do not change a kept metric, a mart, a contract or a seed, or a reader unless the user approved moving it, to make a removal pass.
- Do not merge a removed measure into a differently defined successor so a number changes under a surviving name.
- Do not describe a removal as safe for readers the checks could not see.
- Do not leave a measure in place without saying why it is kept, unproven or pending.
- Do not commit captured figures or a usage-log extract, or name individual readers, unless approved.

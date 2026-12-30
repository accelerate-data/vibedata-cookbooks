---
id: entitlement-table-refresh
title: Refresh the entitlement table from HR, list every access change, hold oversized refreshes and fail closed when stale
trigger:
  - People change role or org unit, or leave, and the table that says who may see what is not updated, so access outlives the job.
  - Nobody can list who gained or lost access in a refresh, or why, before it takes effect.
  - The HR feed stopped or came back incomplete and the entitlement table was rebuilt on it anyway, or kept serving old grants as if current.
description: Rebuild the table that says which entitlement each person holds from the HR extract and the approved rules, list each person's gain or loss with its approved reason, set aside people the extract cannot place, hold a refresh that changes too much, and serve what the approved fail-closed rule says when the extract is stale.
pitch: Keep who-may-see-what in step with HR, show every access change, hold oversized refreshes and fail closed when the HR feed is stale.
search_title: Refresh the entitlement table from HR
search_description: Rebuild who may see what from the HR extract, list each access gain or loss, hold a refresh that changes too much, and fail closed when HR is stale.
job_category: maintain
area: governance-cost
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - entitlement_table
  - hr_extract
  - access_change
  - leaver
  - org_unit
  - manual_grant
  - freshness_gate
  - held_refresh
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
  - Needs an entitlement table already in use; designing a new access model is outside this Recipe.
  - Needs full HR snapshots of the people in scope; a change-only feed must first be landed as a full population.
  - Needs a person key, a measurable extract time and the attributes entitlements follow.
  - The attribute-to-entitlement map may be captured as editable data during the run.
  - Protects only work judged in the same build; scheduling the builds is outside this Recipe.
  - Freshness gates for other sources belong to source-freshness-sla; this judges only the extracts feeding the table.
  - Authoring or enforcing row security from the table is outside this Recipe.
  - Granting or revoking platform roles, and querying as other users, is outside this Recipe.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - source-freshness-sla
evidence:
  features:
    - capturing-requirements
    - designing
    - generating-dbt-model
    - dbt-unit-testing
    - running-dbt-in-sandbox
    - verifying
  evals: []
---

## Prompt

Refresh <entitlement_table>, which says which <entitlement> each person may use, from <hr_extract> and the approved map from HR attributes to entitlements, so it stays right after reorgs, role moves and leavers, and make a stale extract fail closed. Include manual grants from <manual_grants> where there are any and the approved rules allow them. Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. Deliver the refreshed table, a change list with one row per table key and change and its approved reason, a verdict on each extract's freshness naming the extract, its age and the limit it was judged against, the people set aside or out of scope, listed or counted with their reason as approved, and a record of each held refresh and any approval that released it, kept as approved.

## Verified by

- After an applied refresh the table equals what is derived independently from the extracts, approved map, accepted manual grants and approved rules, at the approved grain with no duplicate key; the result shows which of the map, an accepted manual grant or an approved keep rule gives each.
- Every difference between the last applied and the refreshed table is in the change list as one row per table key, such as person, entitlement and scope, and change, with one approved reason, picked as approved where several fit; applied gains and losses, regained rows aside, reconcile to the two.
- In an applied refresh a leaver as the approved rule defines it holds nothing once any approved grace period ends, apart from what the approved manual-grant, set-aside or scope rule keeps, each listed with its reason; a mover holds what the approved rule gives, each change listed.
- Each extract's age comes from the approved extract time and is judged against the approved fail limit and any warn limit; a missing, future or zoneless time and an age exactly on a limit follow the approved rules; a warning age has its own message; an age that cannot be measured is never fresh.
- An extract past its fail limit with no approved release fails closed: the table serves what the approved rule says, never the previous grants as if current, the work the approved rule names stops where a build judges it, and the verdict names the extract, its age, its limit and any release.
- A stale extract is reported stale, not as a size hold, and released only as approved. After a stale run a fresh extract, unless held or stopped as approved, restores the table; against the last applied table the change list shows each entitlement regained and each not regained, with its reason.
- A refresh past the approved size limit on the approved base is held: the table keeps what the approved hold rule keeps, never previous grants as current on an unreleased stale extract; the change list marks each held change not applied; only a recorded approval meeting the approved rule releases it.
- Each manual grant follows the approved rule on owner, expiry, effect and people the extract does not hold; one the rule rejects, such as an expired grant, is listed with its reason, and none is silently granted or dropped.
- People the approved rules cannot place, such as duplicates, a missing key or an unmapped value, and people the approved scope leaves out, are shown or counted as approved, with how many and why, never given a guessed entitlement; their existing grants follow the approved rule.
- An extract the approved completeness evidence shows incomplete is handled as approved and never applied as complete, and one with no such evidence is reported unproven complete; a run that fails partway is reported failed and leaves only what the approved fail-closed rule allows.
- Rerunning with the same extracts, map, rules, manual grants, approvals and refresh instant leaves the table unchanged and lists no new change; a later instant changes only what approved time rules move, such as age, expiry, grace or effective dates, each listed; one refresh instant judges the run.
- The result states which builds must run the refresh and the gate and how often, and what the gate would do on the current data before release; where the run definition is in scope those builds judge the extract, otherwise it is a cutover or unverified requirement.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, sources and approved requirements, and resolve only the semantics they leave open. Read the extracts and the map as landed and note what each carries: person keys, repeated keys, terminations with and without dates, rehires, attribute values the map lacks, and the extract time. Agree the rules the requirements leave open with the user before writing. Keep a copy of what the table held after each applied run, where and as long as approved, so the next refresh, including one after a stale run, is measured against it, and read one refresh instant for the whole run. Derive the expected table and change list independently of the models, build them, and reconcile the change list to the before and after tables. Exercise a stale extract, a warning-age extract where a warn limit is approved, a refresh past the approved size limit and its approved release, a rerun and a recovery after a stale run, and state what each branch left. Run the gate against the current data to report what it would do before release.

### Compose

- capturing-requirements
- profiling-source-data
- designing
- generating-dbt-model
- dbt-unit-testing
- running-dbt-in-sandbox
- verifying

### Ask first

- If unresolved, which people and entitlements are in scope, what is the entitlement's grain, which HR attributes map to it, does a grant reach an org unit's sub-units, are any entitlements never granted from HR, and which people are left out, such as contractors or service accounts?
- If unresolved, what is the person key, which identity does the table publish, such as a login, and how is each HR person linked to it? If several HR or contractor extracts feed it, which wins for one person? How do several positions combine, and is a duplicate the same key, login or both?
- If unresolved, which extract time defines age, what warn and fail limits apply, is an age exactly on a limit inside it, and what of a missing, future or zoneless time? What shows an extract is complete; is an incomplete one stopped as if stale or held, and an unproven one applied, held or stopped?
- If unresolved, what does the table serve when an extract is stale: nothing, a named minimum, or the last good rows marked and blocked, for all or only that extract's people, and which work stops? Which builds must run the refresh and gate, how often, and is that run definition part of this work?
- If unresolved, when is a refresh held for size: removals, gains or both, what share, on which base, also after a stale run, and does a hold keep all prior rows or still apply leavers? Who may release a held refresh or a stale extract, recording what, for how long, and what is served meanwhile?
- If unresolved, which date makes a hire, move or termination take effect and in which time zone, how are future-dated, backdated and rehired changes treated, who is a leaver, and what do leave, suspension, notice or pre-start status do? Is there a grace period, and what of a mover's old entitlements?
- If unresolved, what are the manual grants or exceptions: which record, what owner and expiry, do they add to or replace HR access, and what happens to one for a leaver or for someone the extract does not hold?
- If unresolved, what happens to people set aside or out of scope: are they listed or only counted, and do they keep or lose prior grants? Which change reasons apply, which wins if several fit, and where and how long are the change list, set-aside list, held-refresh records and prior-state copy kept?

### Guardrails

- Do not choose or apply a map, person link, limit, share, leaver rule, grace period, exception rule, fail-closed behaviour, completeness check or approver without approval; explain the alternatives if asked.
- Without an approved release in force, do not serve the previous grants as current once an extract passes its fail limit; never treat an extract whose age cannot be measured as fresh, or let anything but the approved release, if any, release a stale extract.
- Do not guess a person's entitlement from a missing or unmapped field, and do not grant an entitlement the approved rules mark as not grantable.
- Do not drop a change from the list, report a held, failed or partly applied refresh as applied, or report a run as protecting work its gate did not stop.
- Do not commit HR data, manual-grant or approval records, the change list, the set-aside list or the prior-state copy naming people to the repository unless approved.
- Do not extend into authoring row security policies, granting or revoking platform roles, or fixing the HR feed.

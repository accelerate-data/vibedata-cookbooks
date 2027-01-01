---
id: test-vendor-changes-before-switch-on
title: Test Snowflake's pending behaviour changes against your models and raise issues for what differs
trigger:
  - Snowflake switches a behaviour change on by its own schedule, and a model's types or values change without anyone editing the model.
  - A behaviour change bundle can still be switched off, and nobody knows which models it affects or what to fix first.
  - Someone reads Snowflake's release notes by hand and guesses which of the changes matter to the Domain.
description: Set up a skill that, on the approved schedule, builds the in-scope models away from production from fixed inputs, keeps the results for each Snowflake behaviour change bundle switched on and off, raises one GitHub Issue per approved group of differences, and names every pending change it could not test.
pitch: Find out which models a Snowflake behaviour change will alter while you can still switch it off, with the differences raised as issues.
search_title: Test Snowflake behavior changes against your models
job_category: maintain
area: transformation
readiness: supported
surfaces:
  - intent
output: skill
function:
  - cross-functional
domain_objects:
  - behaviour_change_bundle
  - vendor_change
  - dbt_model
  - fixed_test_input
  - comparison_record
  - github_issue
works_with:
  platforms:
    - snowflake
  tools:
    - dbt
    - github
qualifiers:
  - Needs input data that stays the same between builds, readable by the skill's user.
  - Needs a Snowflake account administrator to switch a bundle; the skill never does it.
  - A switch affects the whole account, production included, unless a separate test account is used.
  - Needs unattended GitHub access, as the skill's user, to list, create and, if the repeat rule does, update Issues.
  - The skill must be on the default branch before its first scheduled run.
  - Tests a bundle as a whole; a pending change outside a bundle is listed as not testable.
  - Stops at the raised Issues; changing an affected model is separate work.
  - An engine or runtime upgrade that the team chooses belongs to upgrade-engine-keep-files-readable.
  - Covers Snowflake only; Databricks release channels are outside it.
  - A bundle set by hand keeps that setting until it becomes permanent; putting it back does not restore the default.
related:
  - upgrade-engine-keep-files-readable
  - upgrade-dbt-and-clear-deprecations
  - scheduled-runtime-health-review-to-issues
  - prove-dbt-change-safe
evidence:
  features:
    - writing-skills
  evals: []
---

## Prompt

Set up a skill in the Domain's repository, and a schedule that runs it on <test_schedule> as the approved user, so that the team learns which models a pending Snowflake behaviour change alters while the change can still be switched off. Inherit the Intent's repository, Domain, account and approved requirements, and resolve only the semantics they leave open. Each run reads which behaviour change bundles are pending and whether each is on or off, builds the in-scope models away from production from the approved fixed inputs, and keeps the results for that setting. Once it holds comparable results with a bundle on and off, it compares them and raises Issues in <github_repository> as the approved grouping and repeat rules say, each with the affected models, the results the approved content rule allows and Snowflake's published plan for the bundle. When a setting is missing, it says which switch a person must make and never makes it. Deliver the skill, the schedule, the kept results, and for each run a report of what was compared, what waits for a switch, what could not be tested and why, and every Issue raised or already open.

## Verified by

- The skill runs on the approved schedule as the approved user without anyone starting it, and each completed run leaves a report that names the bundles, the setting of each, and the models it built.
- Every bundle the account lists as pending, and any that left it since the last report, appears in a completed run's report as compared, waiting for a setting, or not compared with its reason; each pending change outside a bundle appears as not testable, or the report says that list was unreadable.
- Each change in a bundle is shown as compared, waiting, not found in an in-scope model's code, not testable (such as a system view that frozen inputs hide), or not compared, such as for a refused pair or an excluded bundle, with the reason; it says when Snowflake's page for it could not be read.
- Each kept result carries the Snowflake release and the bundle settings read from the account before and after its builds; when a setting or an input moved during a run, that run's results are not used.
- On and off results are compared only within any approved age limit and with the same code, inputs, run mode, starting state, dbt and adapter versions, other bundles' effect and result-changing session settings (except any the bundle moves); if not, the model is listed for a new pair, and why.
- Under the approved comparison rule, the differences equal those derived independently from both sets of results; a type or value change that rule counts is found even when the row count and main totals do not move, and so is a model that builds under one setting only.
- A result that also varies with no setting changed, such as one using the current date or random values, is reported as unstable and handled as approved; that variation is never blamed on Snowflake, and any other difference the approved rule counts is still reported.
- Each difference raised is in one Issue, grouped as approved, that names the bundle, affected models, those downstream and, as the approved content rule allows, the columns and both results with dates; it quotes Snowflake's published plan and the day read, or says none is published or readable.
- An Issue names one change as the cause only where the evidence points to it; otherwise it names the bundle, and says when Snowflake's release also differed between the two results.
- A later run that finds a difference already reported, open or closed, follows the approved repeat rule and opens a second Issue only where that rule says so.
- A run that cannot read the bundle settings or run the builds claims no result; one that cannot reach the repository names each difference it could not raise; a model that fails to build is named, never shown as no difference; finding nothing means only no difference in these models and inputs.
- Each run leaves the bundle settings, the models and production as it found them, and a missing setting is reported with the switch needed, its reach and how to put it back.

## Agent guidance

### Instructions

Inherit the Intent's repository, Domain, account and approved requirements, and resolve only the semantics they leave open. Read the pending bundles and their settings from the account, not from the release notes, and read what each bundle holds from Snowflake's own pages. Agree the scope, inputs, comparison, switching, grouping and repeat rules before building, and keep them where the team can edit them. Let a script collect the facts, compare the results, choose the Issues and print the report; an unattended agent can skip a step or shorten a list, so make the script refuse to finish while a step is missing. Keep the results between runs somewhere a fresh run can read, with a check that shows whether they were altered, and read every Issue back after writing it. Build each model twice under one setting, and look in its code for the current date, random values and changing sources, as two builds minutes apart miss daily moves. Label a change by what is known, such as its page could not be read, and never claim a page was understood. Before declaring the work done, and with the user's approval for each switch and each real Issue, show a bundle that alters a model and raises its Issue, a second run that follows the approved repeat rule, a model the bundle leaves alone, and a run the schedule started; where no pending bundle or approved switch allows one of these, show it on made-up results and label it so; then have each bundle left as approved and read its setting again.

### Compose

- capturing-requirements
- writing-skills
- raising-triaged-issue
- verifying

### Ask first

- If unresolved, which models are in scope, which are left out and why, in which run modes, such as full refresh or incremental, whether a new model is tested by default, and which bundles count, such as those off by default, those on that can still be switched off, or both?
- If unresolved, which fixed inputs the builds use, such as a frozen copy or made-up rows; which cases they must hold; where a copy of real data may be kept and for how long; and when they are refreshed?
- If unresolved, what counts as a difference, such as a failed build, a column, its type, the row count or a value; which tolerance applies; and what happens to a model that uses the current time, random values or a changing source?
- If unresolved, who switches a bundle, in which account, when, for how long and who puts it back; whether the teams sharing that account accept it or a separate test account is used; and what happens if nobody switches it?
- If unresolved, how old a kept result may be before a new one is needed; where results are kept between runs, for how long, and who may read or change them; and whether they may hold row values, without which a value tolerance may not be checkable?
- If unresolved, whether an Issue covers one model, one bundle or one cause; in which repository it is raised and who owns it; and what results, column names or data values it may carry?
- If unresolved, what a later run does when the Issue is open, was closed with the difference still there, or its difference changed or went away, and when the bundle becomes permanent or is withdrawn?
- If unresolved, how often the skill runs, as whom, on which warehouse and within what cost, what it may write with nobody watching, whether that user may hold the role that switches bundles, and who is told when a run fails or Snowflake moves a bundle to its next phase?

### Guardrails

- Do not switch a bundle, even where the skill's user could; name the switch and leave it to the person approved to make it.
- Do not say that a change is safe; say which models showed no difference, with which inputs, and what was not tested.
- Do not compare results whose code, inputs, run mode, starting state, versions, other bundles' effect or result-changing session settings (except any the bundle moves) differ, or treat a missing setting as no difference.
- Do not give an end date that Snowflake has not published; quote its plan and say that it can change.
- Do not leave a pending change out of the report because it could not be tested or its page could not be read.
- Do not open a second Issue for the same difference unless the approved repeat rule says so, or claim an Issue was raised without its number.
- Do not change a model or a production object, or the fixed inputs outside an approved refresh; the skill ends at the Issue.
- Do not put row values in an Issue or in the kept results unless the user approves it, and never put a credential there.
- Do not choose the scope, inputs, tolerance, grouping or repeat rule without approval; recommend one and explain the alternatives.

---
# Copy to recipes/<recipe_id>/recipe.md and replace every value. CONTRIBUTING.md describes each key.
id: <recipe_id>
title: <literal_deliverable_title>
trigger:
  - <situation_that_calls_for_this_recipe>
description: <one_line_outcome_and_scope>
pitch: <one_sentence_for_the_hero_card>
# search_title: only when title is not 13 to 60 characters; aim for 30 or more
# search_description: only when pitch is not 120 to 155 characters
job_category: build  # get-running, re-engineer, build, prove, explain, cross-platform, fix or maintain
area: transformation  # kebab-case, for example ingestion, transformation, orchestration, cloud-resources, data-platform
readiness: supported  # proven, supported or planned; proven needs at least one evidence.evals entry
surfaces:  # where the Recipe is followed: one or more of intent, doctor, installer
  - intent
output: action  # action or skill; only a Recipe whose one surface is intent can produce a skill
function:  # who consumes the outcome; use cross-functional when no single domain does
  - cross-functional
domain_objects:
  - <domain_object>
works_with:  # leave out platforms or clouds only when the job does not depend on it; never leave either one empty
  platforms:  # one or more of duckdb_local, motherduck, fabric_lakehouse, fabric_warehouse, redshift, databricks, snowflake
    - duckdb_local
  clouds:  # one or more of azure, aws, gcp
    - azure
  tools:
    - dbt
evidence:
  features:
    - <skill_name>
  evals: []
---

## Prompt

Replace this line with the task as one paragraph on one line, and mark each value the engineer adapts as a placeholder such as <model_name>.

## Verified by

- Replace with one independently checkable acceptance condition.
- Add one bullet per further condition.

## Agent guidance

### Instructions

Replace with one paragraph on how the agent should approach the work and what evidence it must collect before declaring the Recipe complete.

### Compose

- <skill_name>

### Ask first

- Ask for <decision> only if it cannot be inferred from approved requirements or repository evidence.

### Guardrails

- Do not <unsafe_shortcut>.

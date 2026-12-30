---
id: hierarchy-security-bridge
title: Flatten a management hierarchy into a person-to-scope security bridge and prove each person sees their approved subtree
trigger:
  - Access to facts follows a reporting or territory tree, and who may see what is maintained by hand or breaks silently when the tree changes.
  - A manager should see what the approved rules give them from their branch and nothing else, and nobody can show that each level sees exactly that.
  - A tree with a loop, a node with two parents or mismatched ids has quietly given someone too much or too little access.
description: Flatten an approved parent-child hierarchy into a bridge from each person to the scoped units the approved rules give them from their subtree, serve the facts through it for a given person, account for every fact row no one is served, prove with an independent derivation that every level sees exactly its approved scope, and fail the build on a loop, a node with two parents or an id type mismatch.
pitch: Show every manager their whole subtree within the approved rules, proven level by level, with a loop, a double parent or mismatched ids stopping the build.
search_title: Build a hierarchy security bridge
search_description: Flatten a management hierarchy so each manager sees their approved subtree, proven level by level, with a loop or a double parent stopping the build.
job_category: build
area: governance-cost
readiness: supported
surfaces:
  - intent
output: action
function:
  - cross-functional
domain_objects:
  - hierarchy_node
  - security_bridge
  - person_scope
  - scoped_fact
  - hierarchy_exception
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
  - Needs the facts landed as tables; the tree and person list may be captured as editable data during the run.
  - Needs an approved parent-child tree and the node leads it has; the tree is an input, not decided here.
  - Proves which rows each person is served; platform-enforced access and grants are outside this Recipe.
  - Single-parent trees only; matrix or dotted-line reporting is out of scope.
  - Uses the current tree unless dated tree history exists and the user approves it.
  - Complete outcome assessed for duckdb_local only; the other listed platforms remain unassessed.
related:
  - master-b2b-account-hierarchy
  - pii-classification-and-masking
  - people-headcount-rollforward
evidence:
  features:
    - capturing-requirements
    - generating-dbt-model
    - verifying
  evals: []
---

## Prompt

Build <scope_bridge_model> that flattens the approved hierarchy in <hierarchy_source> into one row per person in <person_source> and scoped unit that person holds, with units taken from the approved tree and the scope key of <fact_source>, and per approved effective period where dated history is approved, <scoped_fact_model> that serves <fact_source> rows only through that bridge for the person supplied, <scope_coverage_model> that accounts for every source fact row by class, and <branch_check_model> that compares each person's scoped units and served fact rows, as sets and not only counts, with an independent derivation from the tree. Inherit the Intent's sources, platform and approved requirements, and resolve any hierarchy or access semantics they leave open. A person holds exactly the scoped units the approved rules give them from their node or nodes, including any approved delegated, acting or group access, a person the tree does not place is served only what an approved rule gives, and a loop or a node with two parents on any one date, or an id type mismatch, fails the build naming the offending nodes.

## Verified by

- Every node has one typed key and, on each date the approved tree covers, one parent or is a root as approved, and its approved lead or leads or is vacant; the bridge holds one row per person and scoped unit held, per approved effective period where dated history is approved, and nothing else.
- A person at each level holds exactly the scoped units the approved rules give them from their node or nodes, with approved delegated, acting or group access added and hidden subtrees withheld, none outside; several nodes give the union once. Own-node counting and vacancy follow the approved rules.
- Each person's units and served fact rows equal, as sets, those an independent walk of the approved tree reaches from the nodes approved rules give them, less what an approved hidden rule withholds, under the same multi-end rule; the walk shares no flattening with the bridge; a mismatch names them.
- A loop on one date, including a node that is its own parent unless the approved tree marks roots so, a node with two parents in force on one date, and a parent and child whose id types differ fail the build, naming the nodes. Ids are never cast to null and no link is dropped or repaired silently.
- Each other tree fault the approved rules class as failing fails the build the same way; one they class as non-failing is listed with its nodes and approved treatment. Each break is reported by a check that names its nodes.
- A person the approved rules make ineligible holds no bridge rows and is listed with the reason.
- A person unknown to the tree or leading no node is served only what an approved rule gives, and nothing where none applies; so is a missing person. A person whose bridge rows are removed is served none, never every row.
- Every source fact row is counted once as served, held only by nodes with no eligible lead, withheld by an approved hidden rule, not served under the approved multi-end rule, set aside by an approved fault treatment, or unplaced, each with its approved reason. The classes add up to the source total.
- A run on a tree with a failing fault fails and reports no pass from earlier outputs; while it blocks the build, each person is served only what the approved rule for a blocked tree gives, and proving a fault never changes the accepted outputs.
- Results are identical on every run and follow the current tree after a reorganisation, or the approved tree for each date where dated history is approved.

## Agent guidance

### Instructions

Inherit the Intent's repository, platform, Domain, sources and approved requirements. Ask only about hierarchy and access semantics they leave open; sample data and existing code are evidence, never policy. Profile the tree and the fact keys before modelling: which field names the parent, in which id space, how deep the tree runs, and which fact column links a row to a node. Flatten with recursion or depth-bounded joins sized from the profiled depth so a deeper tree is never truncated silently, whichever the platform runs, and detect an id type mismatch from the types the platform reports. Derive each person's expected branch in a way that shares no relation with the bridge, so the check can disagree with it. Prove each tree fault with a variant tree that holds that one fault, built apart from the accepted outputs. State plainly what the proof covers: which rows the bridge serves each person, not that the platform stops a reader querying the facts another way.

### Compose

- capturing-requirements
- profiling-source-data
- generating-dbt-model
- verifying

### Ask first

- If unresolved, where does the tree come from, which levels and nodes does it hold, how are roots marked, and may a level have several roots?
- If unresolved, where may a copy of a real tree, the person list or the bridge be kept, for how long, and who may read the bridge and the exception lists?
- If unresolved, what identifies a person, may a node have one lead or several, may a person lead several nodes, may a node be vacant, and does a manager's own node count?
- If unresolved, which people are eligible (leavers, inactive, not yet started), does delegated or acting access exist, does any group see more, and does any subtree, level or fact class stay hidden from managers above it?
- If unresolved, which entity do the facts scope on, which end or ends of a fact, is a row with several ends served when any or only when all fall in scope, and does the bridge grant at every node or only at the unit the facts link to?
- If unresolved, which tree faults fail the build beyond a loop, two parents and a type mismatch, how is a fault that does not fail treated (as a root, set aside with its facts, or excluded), and what do readers see while a broken tree blocks the build?
- If unresolved, what does a person unknown to the tree or leading no node see, and are fact rows no person is served listed or only counted?
- If unresolved, is only the current tree kept or is dated history, and which tree applies to which date after a reorganisation?

### Guardrails

- Do not invent hierarchy or access policy. Roots, leads, vacancy, eligibility, unknown people, unplaceable facts and tree faults come from approved requirements or the user; values from another Intent or the sample data are not defaults.
- Do not widen access. Serve only what an approved rule gives; without one, an unplaced key, an unknown or ineligible person or an empty bridge serves nothing, and no join may keep unmatched fact rows for a person.
- Do not repair a broken tree: no link dropped, id cast or parent picked, and no loop broken or two-parent node settled; a fault the approved rules class as non-failing is treated only as approved and listed with its nodes.
- Do not derive the branch check from the bridge or the flattening it checks, and do not let a check pass on a relation it never reads.
- Do not let a broken tree variant write into the relations that hold the accepted tree, and do not report a pass from stale accepted outputs.
- Do not claim platform-enforced access. A filtered view serves a person only when the reader supplies them; grants and row security are outside this Recipe.
- Do not commit real people or tree data to the repository unless approved; authored fixtures are synthetic and labelled.
- Stop at the bridge, the scoped facts, the coverage and the check. Do not decide which parent is true, sync identities or write access to source systems.

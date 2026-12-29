## Summary
<!-- Recipe IDs and what changed. For each new Recipe: its surfaces, its output, and why. -->

## Distinct outcome and overlap
<!-- Why is this a Recipe, not a Feature or a duplicate? Links to related Recipes or Linear candidates. -->

## Readiness and required capabilities
<!-- planned/supported/proven; current support or exactly what is missing. -->

## Platform compatibility
<!-- For every declared platform, give the supported execution path/rationale, whether assessed, and any limitations. No per-platform example required. If the Recipe lists no platforms or no clouds, say why the job does not depend on one. -->

## Implementation example and execution evidence
<!-- One platform only, preferably DuckDB where appropriate. For a doctor Recipe: one real cloud account or data platform, with settings before and after and identifiers removed. State the example's platform, core scenario, checks/results, and known untested cases. For planned: 'Not applicable: planned'. Do not link Google Drive content. -->

## Limitations and material risks
<!-- Key assumptions, open semantic choices, safety boundaries, and unverified behavior. -->

## Author checklist
- [ ] Contract describes a distinct bounded outcome and contains observable acceptance criteria.
- [ ] Material business decisions remain user-approved; context the agent already has is inherited; a doctor Recipe assumes no Domain or repository.
- [ ] `surfaces` and `output` match where the whole job is done and what it leaves behind.
- [ ] Defining risks and representative correctness cases are covered.
- [ ] Readiness and platform claims match current capabilities and available PR evidence.
- [ ] Public repo changes and this PR do not expose secrets or unauthorized sensitive data.
- [ ] Local deterministic tests and validation pass; `catalog.json` is not edited.

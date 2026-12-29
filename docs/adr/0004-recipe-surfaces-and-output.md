# 4. Recipe surfaces and output

- Status: Accepted
- Date: 2026-12-29
- Issue: VD-9396
- Amends: [ADR 0001](0001-cookbook-recipe-contract.md), decision 5

## Context

A Recipe could not say where it is followed or what it leaves behind. Every Recipe was offered in an Intent, so a Recipe for Vibedata doctor could not be published safely. A Recipe also had to list a data platform, so one about cloud resources alone could not be written correctly.

Studio ADR-0304 defines the contract from the reader's side.

## Decision

1. **`surfaces` and `output` are required.** `surfaces` is one or more of `intent`, `doctor` and `installer`. `output` is `action` or `skill`.
2. **Only an Intent produces a skill.** When `output` is `skill`, `surfaces` is exactly `intent`. The schema enforces it.
3. **`works_with` and its lists are optional, and `works_with.clouds` is new** (`azure`, `aws`, `gcp`). This amends ADR 0001 decision 5, which made `works_with.platforms` required. A missing platform or cloud list means "not limited". An empty one, or an empty `works_with`, is invalid. A Recipe with no platform list matches every `platforms_any` selector.
4. **The Recipe and catalog schemas are version 2.** The Collection schema does not change and stays at version 1.
5. **Two areas are added:** `cloud-resources` and `data-platform`. `area` stays an open value that the schema checks for form only.
6. **Existing Recipes are `intent` and `action`.** The one exception is `scheduled-runtime-health-review-to-issues`, which produces a skill. Their platform lists do not change.

## Publish rule

1. **`main` takes version 2 without waiting for a Studio release.** SS decided this on 2026-12-29. A Studio release without the version 2 reader, v0.1.96 and earlier, refuses the new cookbook. An existing install keeps its last good copy, and a new install gets no Recipes until it runs a release with the reader.
2. **A Doctor Recipe stays `planned` until two things are true:** a Studio release contains the agent image with the surface check, and the Recipe has passed a real test in Vibedata doctor. Studio does not offer a `planned` Recipe in an Intent. An older agent image does not check the surface, so it would offer a `supported` Doctor Recipe there.

## Consequences

- A reader that supports only version 1 stops at the new version instead of misreading it.
- An author who forgets `surfaces` or `output` fails validation, so a Doctor Recipe cannot reach an Intent by omission.
- A Recipe with no platform list joins every platform Collection, so a missing list must be a decision. `CONTRIBUTING.md` gives the rule, and `tests/expected/<id>.json` records the choice.

## Alternatives considered

- **Default `surfaces` to `intent`.** Rejected: a forgotten field would publish a Doctor Recipe into every Intent.
- **One list of places that includes automations.** Rejected: an automation runs what an Intent produced. It is not a place where somebody follows a Recipe.

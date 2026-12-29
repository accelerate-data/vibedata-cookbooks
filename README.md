# Vibedata, the platform that runs your data product factory.

This repository is here for you to inspect. It holds the source of every Recipe and Collection in the [Vibedata Cookbook](https://www.getvibedata.ai/cookbook). A Recipe describes one outcome, for a data product or the platform it runs on, and the checks it must pass.

## See what a Recipe asks for

A report looks current even though yesterday's orders never arrived. An agent reading it could take a missing day for a day with no sales.

Open the [source freshness Recipe](recipes/source-freshness-sla/recipe.md). **Prompt** states the outcome. **Verified by** lists the checks, including a report that names each late table and the work held back. **Agent guidance** tells the agent how to approach the change and what to ask you first.

## Use a Recipe

Each Recipe names where you follow it. Work on a data product happens in an Intent, where the agent has your repository, your sources and an isolated workspace for the change. Work on the cloud resources and data platform underneath belongs to Vibedata doctor. A Recipe marked `planned` still waits for a capability that its file names. Start in either place.

- **In Vibedata.** Describe the problem. The agent searches the Recipes published for your data platform, names a match and shows its outcome and checks. Vibedata can also suggest a Recipe as your next prompt. The agent asks before it adds a Recipe to your change. An Intent offers only the Recipes written for an Intent.
- **On the site.** [Search the Cookbook](https://www.getvibedata.ai/cookbook), or browse it by job, data platform or Collection. Copy the short instruction from a Recipe's page and paste it into Vibedata.

## Contribute

This repository is the source of truth for published Recipes and Collections. Vibedata and the website read the same generated [catalog.json](catalog.json), which holds metadata, paths and hashes. [Collection files](collections/) list Recipes by ID or select them by their properties.

Use [main](https://github.com/accelerate-data/vibedata-cookbooks/tree/main) for published definitions. To contribute, start with the [Recipe template](templates/recipe.md), review the [schemas](schema/) and follow the [contribution guide](CONTRIBUTING.md). Target `pre-prod` and leave `catalog.json` to the [catalog workflow](.github/workflows/catalog.yml).

Run these checks from the repository root.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pytest -q
.venv/bin/python scripts/build_catalog.py --validate
```

Report security issues privately to [security@acceleratedata.ai](mailto:security@acceleratedata.ai). Keep them out of public issues.

## License

Elastic License 2.0. See [LICENSE](LICENSE).

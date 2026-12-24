# Vibedata, the platform that runs your data product factory.

This repository holds the [Recipes](recipes/) and [Collections](collections/) in the [Vibedata Cookbook](https://www.getvibedata.ai/cookbook). A Recipe describes one change to a data product and the checks it must pass. A Collection groups Recipes so you can find one for the work you have in mind.

## Start with a problem

A report looks current even though yesterday's orders never arrived. A person might ask when the last load ran. An agent reading the report could take a missing day for a day with no sales.

Open the [source freshness Recipe](recipes/source-freshness-sla/recipe.md). Decide how to measure the age of each source, how late is too late and which builds must wait. The Recipe calls for a report that names each late table, its age, its limit and the work held back. The check applies only to builds that run it.

If the orders arrive on time but the nightly build takes too long, try [changing a full refresh to an incremental build](recipes/dbt-full-refresh-to-incremental/recipe.md). The checks cover both the time saved or lost and whether consumers see the same results.

## Use a Recipe in Vibedata

1. [Search the Cookbook](https://www.getvibedata.ai/cookbook) by problem. Check the readiness, and read the Recipe's qualifiers beside [platform support](https://docs.getvibedata.ai/reference/platform-support). Both examples above were assessed end to end on `duckdb_local` only.
2. Read **Prompt** for the outcome, **Verified by** for the checks and **Agent guidance** for the approach. Decide which details to supply for your data.
3. Copy the short instruction from the Cookbook that names the Recipe and its path. Paste it into an existing Intent in Vibedata and add your decisions. The agent reads the Recipe and uses the repository, sources and platform already in the Intent.
4. Compare the result with **Verified by**. For the orders example, check which builds waited and which continued when the source was late.

| Readiness | What you can do |
| --- | --- |
| `supported` | Use the Recipe. Current capabilities cover the whole change. Check which platforms were assessed. |
| `proven` | Use the Recipe and inspect the dedicated evaluation named in `evidence.evals`. |
| `planned` | Read the proposal. A required capability is missing, so you cannot run it yet. |

## Read the definitions or contribute

This repository is the source of truth for published Recipes and Collections. Vibedata and the website read the same generated [catalog.json](catalog.json), which holds metadata, paths and hashes. [Collection files](collections/) list Recipes by ID or select them by their properties. Fetch each [recipe.md](recipes/source-freshness-sla/recipe.md) at the same Git commit as the catalog, and use that commit to identify the version you read.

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

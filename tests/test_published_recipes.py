"""The catalog holds exactly the expected Recipes with their agreed platforms and readiness.

Each Recipe's agreed values live in their own file, tests/expected/<id>.json, so
pull requests that add different Recipes never edit the same lines. The catalog
is built in memory, because catalog.json is regenerated after each merge to
pre-prod and a pull request does not update it.
"""

from __future__ import annotations

import json
import re

import pytest

from build_catalog import build_catalog
from samples import REPO_ROOT

EXPECTED_DIR = REPO_ROOT / "tests/expected"
COMPONENT_NAME = re.compile(
    r"\bDomain MCP\b|(?<!Unified\s)(?<!Altimate\s)(?<!Semantic\s)(?<!Copilot\s)(?<!Data\s)\bStudio\b"
)
READER_FILES = sorted(REPO_ROOT.glob("recipes/*/recipe.md")) + [
    REPO_ROOT / "README.md",
    REPO_ROOT / "CONTRIBUTING.md",
]
EXPECTED = {
    path.stem: json.loads(path.read_text(encoding="utf-8"))
    for path in sorted(EXPECTED_DIR.glob("*.json"))
}


def catalog_entries() -> dict[str, dict]:
    catalog, _ = build_catalog(REPO_ROOT)
    return {entry["id"]: entry for entry in catalog["recipes"]}


@pytest.mark.parametrize("path", READER_FILES, ids=lambda p: str(p.relative_to(REPO_ROOT)))
def test_copy_names_vibedata_and_no_component(path):
    assert COMPONENT_NAME.findall(path.read_text(encoding="utf-8")) == []


def test_component_name_pattern_spares_other_products():
    assert not COMPONENT_NAME.search("Redshift within Amazon SageMaker Unified Studio")
    assert not COMPONENT_NAME.search("Amazon SageMaker Unified\nStudio")
    assert not COMPONENT_NAME.search("Microsoft Copilot Studio and Google Data Studio")
    assert not COMPONENT_NAME.search("Agents read it over MCP.")
    assert COMPONENT_NAME.search("Open it in Vibedata Studio.")
    assert COMPONENT_NAME.search("An admin grants a pack in Studio.")
    assert COMPONENT_NAME.search("Agents read it over the Domain MCP.")


def test_catalog_holds_exactly_the_expected_recipes():
    assert set(catalog_entries()) == set(EXPECTED)


@pytest.mark.parametrize("recipe_id", sorted(EXPECTED))
def test_recipe_has_its_agreed_platforms_and_readiness(recipe_id):
    entry = catalog_entries()[recipe_id]
    assert entry["readiness"] == EXPECTED[recipe_id]["readiness"]
    assert sorted(entry["works_with"]["platforms"]) == sorted(EXPECTED[recipe_id]["platforms"])
    assert entry["pitch"]
    if entry["readiness"] == "proven":
        assert entry["evidence"]["evals"], f"{recipe_id} is proven but names no eval"

"""build_catalog: metadata-only, sorted, byte-stable output; --check; each rejection rule."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

from build_catalog import build_catalog, check_search_text, main
from recipe_format import CookbookError
from samples import REPO_ROOT, VALID_META, VALID_RECIPE, load_schema, write_recipe

FITTING_DESCRIPTION = "Build one sample model in a small project, prove its output with tests, and leave a record that a reviewer can check later."
COLLECTION = {"id": "sample", "title": "Sample", "kind": "curated", "description": "A sample collection."}
RECIPE_REL = "recipes/sample-recipe/recipe.md"


def test_valid_cookbook_builds_a_metadata_only_catalog(cookbook):
    catalog, _ = build_catalog(cookbook)
    assert set(catalog) == {"source", "schema_versions", "recipes", "collections"}
    assert catalog["source"] == "https://github.com/accelerate-data/vibedata-cookbooks"
    assert catalog["schema_versions"] == {"recipe": 2, "catalog": 2, "collection": 1}
    (entry,) = catalog["recipes"]
    assert entry == {**VALID_META, "path": RECIPE_REL, "sha256": hashlib.sha256((cookbook / RECIPE_REL).read_bytes()).hexdigest()}


def test_catalog_is_sorted_and_byte_stable(cookbook):
    write_recipe(cookbook, "another-recipe", VALID_RECIPE.replace("id: sample-recipe", "id: another-recipe"))
    first = build_catalog(cookbook)[1]
    assert first == build_catalog(cookbook)[1]
    assert [entry["id"] for entry in json.loads(first)["recipes"]] == ["another-recipe", "sample-recipe"]
    assert first.endswith("}\n")


def test_selector_collection_resolves_by_platform(cookbook):
    selector = {**COLLECTION, "id": "local", "kind": "platform", "selector": {"platforms_any": ["duckdb_local"]}}
    (cookbook / "collections/local.json").write_text(json.dumps(selector), encoding="utf-8")
    catalog, _ = build_catalog(cookbook)
    (collection,) = catalog["collections"]
    assert collection["resolved_members"] == ["sample-recipe"]
    assert collection["supported_or_proven_count"] == 1
    assert collection["website_publication_threshold"] == 1
    assert collection["website_visible"] is True


def test_recipe_with_no_works_with_builds_and_joins_a_platform_collection(cookbook):
    text = VALID_RECIPE.replace("works_with:\n  platforms:\n    - duckdb_local\n", "")
    assert text != VALID_RECIPE
    write_recipe(cookbook, "sample-recipe", text)
    write_recipe(cookbook, "duckdb-only", VALID_RECIPE.replace("id: sample-recipe", "id: duckdb-only"))
    selector = {**COLLECTION, "kind": "platform", "selector": {"platforms_any": ["snowflake"]}}
    (cookbook / "collections/sample.json").write_text(json.dumps(selector), encoding="utf-8")
    catalog, _ = build_catalog(cookbook)
    assert ["works_with" in entry for entry in catalog["recipes"]] == [True, False]
    assert catalog["collections"][0]["resolved_members"] == ["sample-recipe"]


def make_findable(cookbook: Path) -> None:
    """Tag the sample Recipe cross-functional and add the function Collection that lists it."""
    path = cookbook / RECIPE_REL
    path.write_bytes(VALID_RECIPE.replace("readiness: supported\n", f"readiness: supported\nfunction:\n  - cross-functional\nsearch_description: {FITTING_DESCRIPTION}\n").encode("utf-8"))
    collection = {
        **COLLECTION,
        "id": "any",
        "title": "Sample Collection",
        "kind": "function",
        "description": FITTING_DESCRIPTION,
        "selector": {"function": ["cross-functional"]},
    }
    (cookbook / "collections/any.json").write_text(json.dumps(collection), encoding="utf-8")


def test_recipe_in_no_function_collection_is_rejected_by_main(cookbook, capsys):
    assert main(["--validate"], root=cookbook) == 1
    assert "no function Collection lists this Recipe" in capsys.readouterr().err
    make_findable(cookbook)
    assert main(["--validate"], root=cookbook) == 0


LONG_TITLE = "Build a sample model and prove its output against every approved control total"


@pytest.mark.parametrize(
    ("extra", "error"),
    [
        ({}, None),
        ({"title": "x" * 13}, None),
        ({"title": "x" * 12}, "title is 12 characters"),
        ({"title": LONG_TITLE}, "title is 78 characters, but search results need 13 to 60; keep title as it is and add search_title"),
        ({"title": LONG_TITLE, "search_title": "Build and prove a sample model"}, None),
        ({"description": "Too short."}, "add search_description"),
        ({"description": "Too short.", "search_description": FITTING_DESCRIPTION}, None),
        # The website prefers the pitch, so a fitting description does not rescue a short pitch.
        ({"pitch": "Too short."}, "pitch is 10 characters"),
        ({"description": "Too short.", "pitch": FITTING_DESCRIPTION}, None),
    ],
)
def test_search_text_must_fit_the_text_the_website_prints(extra, error):
    meta = {"title": "Build a sample model", "description": FITTING_DESCRIPTION, **extra}
    if error is None:
        check_search_text("x", meta, load_schema("recipe"))
    else:
        with pytest.raises(CookbookError, match=error):
            check_search_text("x", meta, load_schema("recipe"))


@pytest.mark.parametrize("target", ["recipe", "collection"])
def test_main_rejects_search_text_that_does_not_fit(cookbook, capsys, target):
    make_findable(cookbook)
    if target == "recipe":
        replace_in_recipe(f"search_description: {FITTING_DESCRIPTION}\n", "")(cookbook)
        rel = RECIPE_REL
    else:
        rel = "collections/any.json"
        path = cookbook / rel
        path.write_text(path.read_text(encoding="utf-8").replace("Sample Collection", "Sample"), encoding="utf-8")
    assert main(["--validate"], root=cookbook) == 1
    assert f"{rel}: " in capsys.readouterr().err


def test_build_catalog_does_not_require_a_function_collection(cookbook):
    assert build_catalog(cookbook)[0]["recipes"]


def test_check_mode_detects_a_stale_catalog(cookbook, capsys):
    make_findable(cookbook)
    assert main(["--check"], root=cookbook) == 1
    assert main([], root=cookbook) == 0
    assert main(["--check"], root=cookbook) == 0
    path = cookbook / RECIPE_REL
    path.write_bytes(VALID_RECIPE.replace("prove its output.", "prove its output twice.").encode("utf-8"))
    assert main(["--check"], root=cookbook) == 1
    assert "stale" in capsys.readouterr().err


def test_dotfiles_are_ignored(cookbook):
    (cookbook / "recipes/.DS_Store").write_bytes(b"x")
    (cookbook / "recipes/sample-recipe/.DS_Store").write_bytes(b"x")
    assert build_catalog(cookbook)[0]["recipes"]


def test_validate_mode_neither_writes_nor_compares(cookbook):
    make_findable(cookbook)
    path = cookbook / "catalog.json"
    assert not path.exists()
    assert main(["--validate"], root=cookbook) == 0
    assert not path.exists()
    path.write_text("stale", encoding="utf-8")
    assert main(["--validate"], root=cookbook) == 0
    assert path.read_text(encoding="utf-8") == "stale"


def test_validate_mode_rejects_an_invalid_recipe(cookbook, capsys):
    path = cookbook / RECIPE_REL
    path.write_bytes(path.read_bytes().replace(b"## Prompt", b"## Prompts"))
    assert main(["--validate"], root=cookbook) == 1
    assert "cookbook validation error" in capsys.readouterr().err


def test_check_and_validate_are_exclusive(cookbook):
    with pytest.raises(SystemExit):
        main(["--check", "--validate"], root=cookbook)


def test_repository_recipes_are_valid():
    # catalog.json itself is regenerated after merge, so a pull request is
    # checked for validity, not for a fresh committed catalog.
    assert main(["--validate"], root=REPO_ROOT) == 0


def replace_in_recipe(old: str, new: str):
    def mutate(root: Path) -> None:
        path = root / RECIPE_REL
        text = path.read_text(encoding="utf-8")
        assert old in text
        path.write_bytes(text.replace(old, new).encode("utf-8"))

    return mutate


def write_file(relpath: str, content: bytes | str):
    def mutate(root: Path) -> None:
        path = root / relpath
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content if isinstance(content, bytes) else content.encode("utf-8"))

    return mutate


def drop_schema_version(root: Path) -> None:
    path = root / "schema/recipe.schema.json"
    schema = json.loads(path.read_text(encoding="utf-8"))
    del schema["version"]
    path.write_text(json.dumps(schema), encoding="utf-8")


REJECTIONS = {
    "legacy_recipe_json": (write_file("recipes/sample-recipe/recipe.json", "{}"), "must contain only recipe.md"),
    "generated_readme": (write_file("recipes/sample-recipe/README.md", "# x\n"), "must contain only recipe.md"),
    "stray_file": (write_file("recipes/notes.txt", "x"), "only Recipe directories"),
    "id_mismatch": (replace_in_recipe("id: sample-recipe", "id: other-recipe"), "must match directory name"),
    "empty_works_with": (replace_in_recipe("works_with:\n  platforms:\n    - duckdb_local\n", "works_with: {}\n"), "{} should be non-empty"),
    "legacy_platform": (replace_in_recipe("- duckdb_local", "- duckdb"), "'duckdb' is not one of"),
    "proven_without_evals": (replace_in_recipe("readiness: supported", "readiness: proven"), "'evidence' is a required property"),
    "prompt_in_frontmatter": (replace_in_recipe("readiness: supported\n", "readiness: supported\nprompt: Do the thing.\n"), "'prompt' was unexpected"),
    "markup_in_frontmatter": (replace_in_recipe("area: transformation\n", "area: transformation\npitch: Build a <div> fast.\n"), "HTML or tool-call tag"),
    "trailing_newline_in_frontmatter": (replace_in_recipe("title: Build a sample model and prove its output", 'title: "Build a sample model\\n"'), "must be a single line"),
    "markup_in_body": (replace_in_recipe("Do not invent a key.", "Do not invent a </key>."), "forbidden markup"),
    "body_rule": (replace_in_recipe("## Verified by", "## Verified By"), "headings"),
    "no_trailing_newline": (write_file(RECIPE_REL, VALID_RECIPE.rstrip("\n")), "exactly one newline"),
    "double_trailing_newline": (write_file(RECIPE_REL, VALID_RECIPE + "\n"), "exactly one newline"),
    "not_utf8": (write_file(RECIPE_REL, b"---\nid: \xff\n---\n"), "not UTF-8"),
    "over_byte_cap": (write_file(RECIPE_REL, VALID_RECIPE.replace("Do not invent a key.", "Do not invent a key." + " x" * 9000)), "byte cap"),
    "unknown_related": (replace_in_recipe("readiness: supported\n", "readiness: supported\nrelated:\n  - missing-recipe\n"), "related names unknown Recipes"),
    "unknown_member": (write_file("collections/sample.json", json.dumps({**COLLECTION, "members": ["missing-recipe"]})), "members name unknown Recipes"),
    "legacy_platform_selector": (write_file("collections/sample.json", json.dumps({**COLLECTION, "selector": {"platforms_any": ["duckdb"]}})), "'duckdb' is not one of"),
    "collection_id_mismatch": (write_file("collections/sample.json", json.dumps({**COLLECTION, "id": "other", "members": ["sample-recipe"]})), "must match filename"),
    "collection_markup": (write_file("collections/sample.json", json.dumps({**COLLECTION, "description": "A <script> view.", "members": ["sample-recipe"]})), "HTML or tool-call tag"),
    "collection_not_json": (write_file("collections/sample.json", "{"), "not valid JSON"),
    "unversioned_schema": (drop_schema_version, "top-level 'version'"),
    "crlf_in_frontmatter": (replace_in_recipe("id: sample-recipe\n", "id: sample-recipe\r\n"), "must use LF line endings"),
    "lone_cr_in_frontmatter": (replace_in_recipe("area: transformation\n", "area: transformation\r"), "must use LF line endings"),
    "byte_order_mark": (write_file(RECIPE_REL, "\ufeff" + VALID_RECIPE), "byte-order mark"),
}


@pytest.mark.parametrize(("mutate", "fragment"), list(REJECTIONS.values()), ids=list(REJECTIONS))
def test_rejects_wrong_control(cookbook, mutate, fragment):
    mutate(cookbook)
    with pytest.raises(CookbookError, match=fragment):
        build_catalog(cookbook)


def test_main_reports_a_violation_and_exits_1(cookbook, capsys):
    write_file("recipes/sample-recipe/recipe.json", "{}")(cookbook)
    assert main([], root=cookbook) == 1
    assert "cookbook validation error" in capsys.readouterr().err


def test_collections_are_sorted_by_id(cookbook):
    (cookbook / "collections/zeta.json").write_text(
        json.dumps({**COLLECTION, "id": "zeta", "members": ["sample-recipe"]}), encoding="utf-8"
    )
    (cookbook / "collections/alpha.json").write_text(
        json.dumps({**COLLECTION, "id": "alpha", "members": ["sample-recipe"]}), encoding="utf-8"
    )
    catalog, _ = build_catalog(cookbook)
    assert [collection["id"] for collection in catalog["collections"]] == ["alpha", "zeta"]


def test_function_collection_needs_three_supported_recipes(cookbook):
    (cookbook / "collections/sample.json").write_text(
        json.dumps({**COLLECTION, "kind": "function", "members": ["sample-recipe"]}), encoding="utf-8"
    )
    catalog, _ = build_catalog(cookbook)
    (collection,) = catalog["collections"]
    assert collection["website_publication_threshold"] == 3
    assert collection["supported_or_proven_count"] == 1
    assert collection["website_visible"] is False

    write_recipe(cookbook, "another-recipe", VALID_RECIPE.replace("id: sample-recipe", "id: another-recipe"))
    write_recipe(cookbook, "third-recipe", VALID_RECIPE.replace("id: sample-recipe", "id: third-recipe"))
    (cookbook / "collections/sample.json").write_text(
        json.dumps(
            {**COLLECTION, "kind": "function", "members": ["sample-recipe", "another-recipe", "third-recipe"]}
        ),
        encoding="utf-8",
    )
    catalog, _ = build_catalog(cookbook)
    (collection,) = catalog["collections"]
    assert collection["website_visible"] is True


def test_planned_recipes_do_not_count(cookbook):
    write_recipe(cookbook, "sample-recipe", VALID_RECIPE.replace("readiness: supported", "readiness: planned"))
    (cookbook / "collections/sample.json").write_text(
        json.dumps({**COLLECTION, "members": ["sample-recipe"]}), encoding="utf-8"
    )
    catalog, _ = build_catalog(cookbook)
    (collection,) = catalog["collections"]
    assert collection["supported_or_proven_count"] == 0
    assert collection["website_visible"] is False


def test_function_tag_needs_a_function_collection(cookbook):
    path = cookbook / RECIPE_REL
    path.write_bytes(VALID_RECIPE.replace("readiness: supported\n", "readiness: supported\nfunction:\n  - hr\n").encode("utf-8"))
    with pytest.raises(CookbookError, match="function 'hr' has no function Collection"):
        build_catalog(cookbook)
    collection = {**COLLECTION, "id": "hr", "kind": "function", "selector": {"function": ["hr"]}}
    (cookbook / "collections/hr.json").write_text(json.dumps(collection), encoding="utf-8")
    assert build_catalog(cookbook)[0]["collections"][0]["resolved_members"] == ["sample-recipe"]


def test_domain_prefixed_id_needs_its_function_tag(cookbook):
    write_recipe(cookbook, "finance-sample", VALID_RECIPE.replace("id: sample-recipe", "id: finance-sample"))
    with pytest.raises(CookbookError, match="function must include finance"):
        build_catalog(cookbook)

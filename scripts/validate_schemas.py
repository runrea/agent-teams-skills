#!/usr/bin/env python3
"""Validate schema and graph files for agent-teams-skills."""

from __future__ import annotations

import json
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parents[1]


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def validate_generated_contract(root: Path) -> None:
    schema = load(root / "schemas" / "skill-contract.schema.json")
    generated = load(root / "schemas" / "skills.generated.json")
    jsonschema.validate(generated, schema)

    generated_ids = [skill["id"] for skill in generated["skills"]]
    duplicate_ids = {skill_id for skill_id in generated_ids if generated_ids.count(skill_id) > 1}
    if duplicate_ids:
        raise ValueError(f"Duplicate generated skill IDs: {sorted(duplicate_ids)}")

    expected_ids = {
        path.parent.name
        for path in (root / "skills").glob("*/SKILL.md")
        if path.parent.name != "_template"
    }
    if set(generated_ids) != expected_ids:
        mismatched_ids = set(generated_ids).symmetric_difference(expected_ids)
        raise ValueError(f"Generated skill ID mismatch: {sorted(mismatched_ids)}")


def main() -> int:
    schemas = {
        "skill-contract": ROOT / "schemas" / "skill-contract.schema.json",
        "skill-graph": ROOT / "schemas" / "skill-graph.schema.json",
    }
    for name, schema_path in schemas.items():
        schema = load(schema_path)
        jsonschema.Draft202012Validator.check_schema(schema)
        print(f"Valid schema: {name}")

    graph_schema = load(schemas["skill-graph"])
    graph = load(ROOT / "docs" / "skill-graph" / "skill-graph.json")
    jsonschema.validate(graph, graph_schema)

    try:
        validate_generated_contract(ROOT)
    except ValueError as error:
        print(error)
        return 1
    print(f"Validated generated skills: {len(load(ROOT / 'schemas' / 'skills.generated.json')['skills'])}")

    node_ids = [node["id"] for node in graph["nodes"]]
    expected_ids = {
        path.parent.name for path in (ROOT / "skills").glob("*/SKILL.md") if path.parent.name != "_template"
    }
    if set(node_ids) != expected_ids:
        print(f"Graph node mismatch: {sorted(expected_ids ^ set(node_ids))}")
        return 1

    for edge in graph["edges"]:
        if edge["from"] not in node_ids or edge["to"] not in node_ids:
            print(f"Invalid edge: {edge}")
            return 1

    for scenario in graph["scenarios"]:
        for skill in scenario["skills"]:
            if skill not in node_ids:
                print(f"Invalid scenario skill: {scenario['id']} -> {skill}")
                return 1

    print(f"Valid graph: {len(node_ids)} nodes, {len(graph['edges'])} edges, {len(graph['scenarios'])} scenarios")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

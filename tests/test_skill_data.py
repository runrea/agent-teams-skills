from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]


def load_script(name: str):
    path = ROOT / "scripts" / name
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def generated_contract_root(tmp_path: Path):
    skills_root = tmp_path / "skills" / "backend-api-engineer"
    skills_root.mkdir(parents=True)
    source_skill = ROOT / "skills" / "backend-api-engineer" / "SKILL.md"
    skills_root.joinpath("SKILL.md").write_text(source_skill.read_text(encoding="utf-8"), encoding="utf-8")

    (tmp_path / "schemas").mkdir()
    source_schema = ROOT / "schemas" / "skill-contract.schema.json"
    target_schema = tmp_path / "schemas" / "skill-contract.schema.json"
    target_schema.write_text(source_schema.read_text(encoding="utf-8"), encoding="utf-8")

    builder = load_script("build_skill_data.py")
    skill = builder.build_skill(source_skill.read_text(encoding="utf-8"))
    return tmp_path, skill


def test_validate_generated_contract_accepts_matching_ids(generated_contract_root):
    root, skill = generated_contract_root
    generated_path = root / "schemas" / "skills.generated.json"
    generated_path.write_text(json.dumps({"skills": [skill]}, ensure_ascii=False), encoding="utf-8")

    validator = load_script("validate_schemas.py")
    validator.validate_generated_contract(root)


def test_validate_generated_contract_rejects_id_mismatch(generated_contract_root):
    root, skill = generated_contract_root
    mismatched_skill = dict(skill, id="unknown-skill")
    generated_path = root / "schemas" / "skills.generated.json"
    generated_path.write_text(json.dumps({"skills": [mismatched_skill]}, ensure_ascii=False), encoding="utf-8")

    validator = load_script("validate_schemas.py")
    with pytest.raises(ValueError, match="Generated skill ID mismatch: \\['backend-api-engineer', 'unknown-skill'\\]"):
        validator.validate_generated_contract(root)


def test_build_check_does_not_rewrite_current_generated_file():
    builder = load_script("build_skill_data.py")
    generated_path = ROOT / "schemas" / "skills.generated.json"
    before = generated_path.read_bytes()

    assert builder.main(["--check"]) == 0

    assert generated_path.read_bytes() == before


def test_build_check_detects_stale_generated_file():
    builder = load_script("build_skill_data.py")
    original_build_skill = builder.build_skill

    def stale_build_skill(markdown: str) -> dict:
        skill = original_build_skill(markdown)
        if skill["id"] == "backend-api-engineer":
            skill["name"] += " (stale)"
        return skill

    builder.build_skill = stale_build_skill
    try:
        assert builder.main(["--check"]) == 1
    finally:
        builder.build_skill = original_build_skill


def test_build_check_is_default_and_write_updates_generated_file(generated_contract_root):
    root, skill = generated_contract_root
    generated_path = root / "schemas" / "skills.generated.json"
    generated_path.write_text(json.dumps({"skills": [dict(skill, name="旧名称")]}, ensure_ascii=False), encoding="utf-8")

    builder = load_script("build_skill_data.py")
    assert builder.main(["--root", str(root)]) == 1

    assert builder.main(["--root", str(root), "--write"]) == 0
    expected = json.dumps({"skills": [skill]}, ensure_ascii=False, indent=2) + "\n"
    assert generated_path.read_text(encoding="utf-8") == expected

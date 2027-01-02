#!/usr/bin/env python3
"""Validate agent-teams-skills package structure and contracts."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
REQUIRED_SECTIONS = [
    "## Name",
    "## Role",
    "## Professional Standards",
    "## Responsibility",
    "## Professional Method",
    "## Input",
    "## Output Template",
    "## Professional Checklist",
    "## Constraints",
    "## Quality Gate",
    "## Collaboration",
    "## References",
]
FRONTMATTER_RE = re.compile(
    r"^---\s*\n"
    r"name:\s*(?P<name>[a-z0-9][a-z0-9-]*)\s*\n"
    r"description:\s*(?:>-\s*)?(?P<description>.*?)[\r\n]+---",
    re.MULTILINE | re.DOTALL,
)

STALE_TOKENS = ["$id", "$skill", "backend-developer"]

REQUIRED_EXAMPLE_SECTIONS = [
    "## Scenario",
    "## Analysis",
    "## Deliverable",
    "## Validation",
    "## Risks",
    "## Conclusion",
    "## Follow-up Actions",
    "## Review Record",
    "## Quality Attributes",
    "## Acceptance Checklist",
    "## Ownership",
]
MINIMUM_EXAMPLE_LENGTH = 1500
MINIMUM_ACCEPTANCE_ITEMS = 5


def fail(message: str, errors: list[str]) -> None:
    errors.append(message)


def validate_skill_file(path: Path, errors: list[str]) -> str | None:
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        fail(f"{path}: invalid or missing YAML frontmatter", errors)
        return None

    name = match.group("name").strip()
    description = " ".join(line.strip() for line in match.group("description").splitlines() if line.strip())

    if name != path.parent.name:
        fail(f"{path}: frontmatter name '{name}' does not match directory '{path.parent.name}'", errors)
    if not description.lower().startswith("use when"):
        fail(f"{path}: description must start with 'Use when'", errors)
    if len(description) > 500:
        fail(f"{path}: description exceeds 500 characters", errors)

    for stale_token in STALE_TOKENS:
        if stale_token in text:
            fail(f"{path}: contains stale token '{stale_token}'", errors)

    for section in REQUIRED_SECTIONS:
        if section not in text:
            fail(f"{path}: missing required section '{section}'", errors)

    return name


def validate_template(template_path: Path, errors: list[str]) -> None:
    if not template_path.exists():
        fail(f"Missing template at {template_path}", errors)
        return
    text = template_path.read_text(encoding="utf-8")
    for stale_token in STALE_TOKENS:
        if stale_token in text:
            fail(f"{template_path}: contains stale token {stale_token!r}", errors)
    normalized_lines = [line.strip() for line in text.splitlines()[:5]]
    expected = [
        "---",
        "name: <skill-id>",
        "description: >-",
        "Use when <professional trigger condition>.",
        "---",
    ]
    if normalized_lines != expected:
        fail(f"{template_path}: invalid template frontmatter", errors)
    for section in REQUIRED_SECTIONS:
        if section not in text:
            fail(f"{template_path}: missing required section {section!r}", errors)


def load_expected_standards(root: Path) -> dict[str, set[str]]:
    standards_path = root / "schemas" / "industry-standards.json"
    data = json.loads(standards_path.read_text(encoding="utf-8"))
    expected: dict[str, set[str]] = {}
    for standard in data["standards"]:
        for skill_id in standard["skills"]:
            expected.setdefault(skill_id, set()).add(standard["source"])
    return expected


def validate_professional_standards(
    skill_dir: Path,
    expected_standards: dict[str, set[str]],
    errors: list[str],
) -> None:
    for skill_file in sorted(skill_dir.glob("*/SKILL.md")):
        skill_id = skill_file.parent.name
        if skill_id == "_template":
            continue
        expected = expected_standards.get(skill_id, set())
        text = skill_file.read_text(encoding="utf-8")
        match = re.search(r"## Professional Standards\s*\n(.*?)(?=\n## )", text, re.S)
        actual = (
            {line[2:].strip() for line in match.group(1).splitlines() if line.startswith("- ")}
            if match
            else set()
        )
        missing = sorted(expected - actual)
        extra = sorted(actual - expected)
        if missing:
            fail(f"{skill_file}: missing professional standards: {', '.join(missing)}", errors)
        if extra:
            fail(f"{skill_file}: unexpected professional standards: {', '.join(extra)}", errors)


def validate_skill_inventory(skill_dir: Path, errors: list[str]) -> list[str]:
    skill_files = sorted(skill_dir.glob("*/SKILL.md"))
    if not skill_files:
        fail(f"No SKILL.md files found under {skill_dir}", errors)
        return []

    names: list[str] = []
    seen: set[str] = set()

    for skill_file in skill_files:
        if skill_file.parent.name == "_template":
            continue
        name = validate_skill_file(skill_file, errors)
        if name is None:
            continue
        if name in seen:
            fail(f"{skill_file}: duplicate skill id '{name}'", errors)
        seen.add(name)
        names.append(name)

    return names


def validate_skill_assets(skill_dir: Path, errors: list[str]) -> None:
    required_assets = {
        "documentation-engineer/templates/project-document-templates.md",
    }
    for skill_dir_child in skill_dir.iterdir():
        if not skill_dir_child.is_dir() or skill_dir_child.name == "_template":
            continue
        example = skill_dir_child / "examples" / "worked-example.md"
        if not example.exists():
            fail(f"Missing required skill asset: skills/{skill_dir_child.name}/examples/worked-example.md", errors)
            continue
        example_text = example.read_text(encoding="utf-8")
        for section in REQUIRED_EXAMPLE_SECTIONS:
            if section not in example_text:
                fail(f"{example}: worked example must contain {section!r}", errors)
        if len(example_text) < MINIMUM_EXAMPLE_LENGTH:
            fail(
                f"{example}: worked example is too shallow ({len(example_text)} < {MINIMUM_EXAMPLE_LENGTH} characters)",
                errors,
            )
        validation_match = re.search(r"## Validation\s*\n(.*?)(?=\n## )", example_text, re.S)
        validation_steps = re.findall(r"^\d+\.\s+", validation_match.group(1), re.M) if validation_match else []
        if len(validation_steps) < 4:
            fail(f"{example}: worked example must contain at least 4 numbered validation steps", errors)
        deliverable_match = re.search(r"## Deliverable\s*\n(.*?)(?=\n## )", example_text, re.S)
        if not deliverable_match or "| ---" not in deliverable_match.group(1):
            fail(f"{example}: worked example deliverable must contain a structured table", errors)
        acceptance_match = re.search(r"## Acceptance Checklist\s*\n(.*?)(?=\n## )", example_text, re.S)
        acceptance_items = re.findall(r"^- \[ \]", acceptance_match.group(1), re.M) if acceptance_match else []
        if len(acceptance_items) < MINIMUM_ACCEPTANCE_ITEMS:
            fail(
                f"{example}: worked example must contain at least {MINIMUM_ACCEPTANCE_ITEMS} acceptance checklist items",
                errors,
            )
    for relative_path in required_assets:
        if not (skill_dir / relative_path).exists():
            fail(f"Missing required skill asset: skills/{relative_path}", errors)


def validate_readme(readme_path: Path, names: list[str], errors: list[str]) -> None:
    if not readme_path.exists():
        fail(f"Missing skills README at {readme_path}", errors)
        return
    readme_text = readme_path.read_text(encoding="utf-8")
    for name in names:
        if name not in readme_text:
            fail(f"{readme_path}: skill '{name}' is not listed", errors)


def validate_role_matrix(matrix_path: Path, names: list[str], errors: list[str]) -> None:
    if not matrix_path.exists():
        fail(f"Missing role matrix at {matrix_path}", errors)
        return
    matrix_text = matrix_path.read_text(encoding="utf-8")
    for name in names:
        if name not in matrix_text:
            fail(f"{matrix_path}: skill '{name}' is not referenced in the role matrix", errors)


def validate_document_links(root: Path, errors: list[str]) -> None:
    readme = root / "README.md"
    if not readme.exists():
        fail("README.md not found", errors)
        return
    readme_text = readme.read_text(encoding="utf-8")
    for match in re.finditer(r"\]\(([^)]+\.md)\)", readme_text):
        relative_path = match.group(1)
        if not (root / relative_path).exists():
            fail(f"README.md links to missing document: {relative_path}", errors)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate the agent team skills package")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="Project root (default: repository root)",
    )
    args = parser.parse_args()
    root = args.root
    skill_dir = root / "skills"
    errors: list[str] = []

    validate_template(skill_dir / "_template" / "SKILL.md", errors)
    names = validate_skill_inventory(skill_dir, errors)
    validate_professional_standards(skill_dir, load_expected_standards(root), errors)
    validate_skill_assets(skill_dir, errors)
    validate_readme(skill_dir / "README.md", names, errors)
    validate_role_matrix(root / "docs" / "03-团队技能包设计解决方案.md", names, errors)
    validate_document_links(root, errors)

    if errors:
        print("Skill package validation failed:", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1

    print(f"Skill package validation passed: {len(names)} skills")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())









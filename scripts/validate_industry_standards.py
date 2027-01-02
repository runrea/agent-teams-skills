#!/usr/bin/env python3
"""Validate external industry standard references."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    standard_path = ROOT / "schemas" / "industry-standards.json"
    data = json.loads(standard_path.read_text(encoding="utf-8"))

    skill_ids = {
        path.parent.name for path in (ROOT / "skills").glob("*/SKILL.md") if path.parent.name != "_template"
    }

    errors: list[str] = []
    if not data.get("standards"):
        errors.append("industry standards file is empty")

    referenced_skills: set[str] = set()
    for standard in data.get("standards", []):
        for field in ("domain", "source", "version", "url", "skills", "terms"):
            if not standard.get(field):
                errors.append(f"missing field '{field}' in standard: {standard.get('domain')}")
        if not standard.get("url", "").startswith(("https://", "http://")):
            errors.append(f"invalid URL in standard: {standard.get('domain')}")
        for skill_id in standard.get("skills", []):
            if skill_id not in skill_ids:
                errors.append(f"unknown skill id: {skill_id}")
            referenced_skills.add(skill_id)

    missing_skills = skill_ids - referenced_skills
    if missing_skills:
        errors.append(f"skills without industry standard mapping: {', '.join(sorted(missing_skills))}")

    if errors:
        for error in errors:
            print(error)
        return 1

    print(
        f"Valid industry standards: {len(data['standards'])} domains, "
        f"{len(referenced_skills)} skills, "
        f"{sum(len(item['terms']) for item in data['standards'])} terms"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

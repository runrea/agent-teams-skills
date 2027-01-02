#!/usr/bin/env python3
"""Build and validate machine-readable skill contract data."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import jsonschema

SECTION_TITLES = {
    "Name",
    "Role",
    "Professional Standards",
    "Responsibility",
    "Professional Method",
    "Input",
    "Output Template",
    "Professional Checklist",
    "Constraints",
    "Quality Gate",
    "Collaboration",
    "References",
}
NAME_TRANSLATIONS = {
    "chief-architect": "Chief Architect",
    "market-researcher": "Market Researcher",
    "solution-researcher": "Solution Researcher",
    "product-manager": "Product Manager",
    "requirements-analyst": "Requirements Analyst",
    "system-architect": "System Architect",
    "data-architect": "Data Architect",
    "security-architect": "Security Architect",
    "performance-engineer": "Performance Engineer",
    "reliability-engineer": "Reliability Engineer",
    "devops-engineer": "DevOps Engineer",
    "test-architect": "Test Architect",
    "code-reviewer": "Code Reviewer",
    "documentation-engineer": "Documentation Engineer",
    "backend-api-engineer": "Backend API Engineer",
    "backend-domain-engineer": "Backend Domain Engineer",
    "backend-data-access-engineer": "Backend Data Access Engineer",
    "backend-integration-engineer": "Backend Integration Engineer",
    "backend-concurrency-engineer": "Backend Concurrency Engineer",
    "frontend-user-designer": "Frontend User Designer",
    "frontend-user-developer": "Frontend User Developer",
    "frontend-admin-designer": "Frontend Admin Designer",
    "frontend-admin-developer": "Frontend Admin Developer",
}
BULLET_RE = re.compile(r"^\s*(?:-|\d+\.)\s+(.+?)\s*$", re.M)
FRONTMATTER_RE = re.compile(
    r"^---\s*\r?\nname:\s*(?P<name>[a-z0-9][a-z0-9-]*)\s*\r?\n"
    r"description:\s*(?:>-\s*)?(?P<description>.*?)[\r\n]+---",
    re.S,
)


DESCRIPTION_TRANSLATIONS = {
    "chief-architect": "Use when overall architecture decisions, cross-domain tradeoffs, risk balancing, or expert conflict resolution are required.",
    "market-researcher": "Use when market size, segments, competitors, users, pricing models, or product opportunities need evidence-based research.",
    "solution-researcher": "Use when existing online products, open-source projects, technical capabilities, maturity, licensing, or reusable components must be researched.",
    "product-manager": "Use when product strategy, positioning, commercial roadmap, monetization, priorities, or product tradeoffs need to be decided.",
    "requirements-analyst": "Use when project goals, scope, assumptions, boundaries, or acceptance criteria are unclear or need to be formalized.",
    "system-architect": "Use when designing system structure, module responsibilities, dependencies, interfaces, or technical stack boundaries.",
    "data-architect": "Use when designing data models, storage strategy, consistency rules, data lifecycle, access strategy, or migration plans.",
    "security-architect": "Use when threat modeling, trust boundaries, authorization, data protection, compliance risk, or security hardening decisions are required.",
    "performance-engineer": "Use when defining performance budgets, identifying bottlenecks, or creating measurable load-testing and optimization plans.",
    "reliability-engineer": "Use when defining SLOs, failure detection, degradation, recovery, or observability strategies.",
    "devops-engineer": "Use when designing builds, release pipelines, environment governance, automation, rollback, or deployment safety.",
    "test-architect": "Use when creating layered test strategies or verifying normal, exception, boundary, regression, and critical behavior.",
    "code-reviewer": "Use when reviewing correctness, maintainability, design quality, or prioritized actionable improvements in code.",
    "documentation-engineer": "Use when designing documentation systems, required project documents, ADRs, API references, runbooks, release notes, or knowledge governance.",
    "backend-api-engineer": "Use when designing or implementing contract-first backend APIs, input validation, error semantics, versioning, or idempotent interfaces.",
    "backend-domain-engineer": "Use when translating business requirements into domain models, business rules, invariants, use cases, or transaction boundaries.",
    "backend-data-access-engineer": "Use when implementing repositories, queries, transactions, consistency rules, migrations, or backend data access boundaries.",
    "backend-integration-engineer": "Use when integrating external services, messaging, events, or partner systems that need retry, timeout, degradation, or idempotent consumption.",
    "backend-concurrency-engineer": "Use when handling race conditions, locking, optimistic concurrency, async processing, batch work, or distributed coordination.",
    "frontend-user-designer": "Use when designing end-user product interfaces, user journeys, interaction flows, visual hierarchy, accessibility, or frontend experience specifications.",
    "frontend-user-developer": "Use when building end-user web or app interfaces that need interaction design, state management, routing, responsiveness, accessibility, or frontend performance.",
    "frontend-admin-designer": "Use when designing internal admin consoles, operator workflows, permission-aware interactions, dense data views, or batch operation experiences.",
    "frontend-admin-developer": "Use when building internal admin consoles that need complex workflows, permission-aware interactions, data views, batch operations, or maintainable frontend state.",
}

def section_text(content: str, title: str) -> str:
    match = re.search(rf"## {re.escape(title)}\s*\r?\n\s*\r?\n(.*?)(?=\r?\n## |\Z)", content, re.S)
    return match.group(1) if match else ""


def bullet_items(text: str) -> list[str]:
    return BULLET_RE.findall(text)


def build_skill(content: str) -> dict:
    frontmatter = FRONTMATTER_RE.match(content)
    if not frontmatter:
        raise ValueError("Invalid frontmatter")

    name = frontmatter.group("name")
    description = " ".join(line.strip() for line in frontmatter.group("description").splitlines() if line.strip())
    title_match = re.search(r"^#\s+Skill:\s*(.+?)\s*$", content, re.M)
    role_text = section_text(content, "Role")
    role_boundary = re.search(r"专业定位：(.+?)。", role_text)

    result = {
        "id": name,
        "name": title_match.group(1) if title_match else name,
        "name_en": NAME_TRANSLATIONS[name],
        "description": description,
        "description_en": DESCRIPTION_TRANSLATIONS[name],
        "professional_standards": bullet_items(section_text(content, "Professional Standards")),
        "role": role_boundary.group(1) if role_boundary else role_text.strip(),
        "responsibility": bullet_items(section_text(content, "Responsibility")),
        "professional_method": bullet_items(section_text(content, "Professional Method")),
        "input": bullet_items(section_text(content, "Input")),
        "output_template": {"sections": bullet_items(section_text(content, "Output Template"))},
        "professional_checklist": bullet_items(section_text(content, "Professional Checklist")),
        "constraints": bullet_items(section_text(content, "Constraints")),
        "quality_gate": bullet_items(section_text(content, "Quality Gate")),
        "collaboration": bullet_items(section_text(content, "Collaboration")),
        "references": bullet_items(section_text(content, "References")),
        "worked_example": "examples/worked-example.md",
    }
    if result["description"] != result["description_en"]:
        raise ValueError(f"Skill {name} has inconsistent multilingual descriptions")
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build and validate machine-readable skill data")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="validate generated data without writing (default)")
    mode.add_argument("--write", action="store_true", help="write generated data after validation")
    args = parser.parse_args(argv)

    skills_dir = args.root / "skills"
    skills = []
    for path in sorted(skills_dir.glob("*/SKILL.md")):
        if path.parent.name == "_template":
            continue
        skills.append(build_skill(path.read_text(encoding="utf-8")))

    schema_path = args.root / "schemas" / "skill-contract.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    jsonschema.validate({"skills": skills}, schema)

    output_path = args.root / "schemas" / "skills.generated.json"
    generated_data = json.dumps({"skills": skills}, ensure_ascii=False, indent=2) + "\n"
    if args.write:
        output_path.write_text(generated_data, encoding="utf-8")
        print(f"Validated and generated {len(skills)} machine-readable skills: {output_path}")
        return 0

    if not output_path.is_file():
        print(f"Generated skill data is missing: {output_path}")
        return 1
    if output_path.read_text(encoding="utf-8") != generated_data:
        print(f"Generated skill data is stale: {output_path}")
        return 1

    print(f"Validated {len(skills)} machine-readable skills: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

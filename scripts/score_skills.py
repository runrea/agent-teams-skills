#!/usr/bin/env python3
"""Score professional depth of every production skill."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

SECTION_WEIGHTS = {
    "Name": 3,
    "Role": 8,
    "Professional Standards": 2,
    "Responsibility": 12,
    "Professional Method": 20,
    "Input": 8,
    "Output Template": 15,
    "Professional Checklist": 15,
    "Constraints": 8,
    "Quality Gate": 8,
    "Collaboration": 3,
}

MIN_ITEMS = {
    "Responsibility": 3,
    "Professional Method": 3,
    "Input": 3,
    "Output Template": 3,
    "Professional Checklist": 4,
    "Constraints": 2,
    "Quality Gate": 2,
    "Collaboration": 2,
}

BULLET_RE = re.compile(r"^\s*(?:-|\d+\.)\s+", re.M)


def section_text(content: str, title: str) -> str:
    match = re.search(rf"## {re.escape(title)}\s*\r?\n\s*\r?\n(.*?)(?=\r?\n## |\Z)", content, re.S)
    return match.group(1) if match else ""


def score_skill(content: str) -> tuple[int, list[str]]:
    score = 0
    findings: list[str] = []

    if "$id" in content or "$skill" in content:
        return 0, ["unresolved placeholder"]

    for title, weight in SECTION_WEIGHTS.items():
        text = section_text(content, title)
        if not text:
            findings.append(f"missing {title}")
            continue

        score += weight
        items = len(BULLET_RE.findall(text))
        minimum = MIN_ITEMS.get(title, 1)

        if items < minimum:
            penalty = min(4, (minimum - items) * 2)
            score -= penalty
            findings.append(f"thin {title}: {items}/{minimum} items")

    if len(content) < 900:
        score -= 5
        findings.append("content too short")
    if len(content) > 2600:
        score -= 3
        findings.append("content may be oversized")

    measurable = len(re.findall(r"\b\d+(?:\.\d+)?%?\b|P(50|95|99)|SLO|SLI", content))
    if measurable < 5:
        score -= 4
        findings.append(f"limited measurable criteria: {measurable}/5")
    evidence = len(re.findall(r"验证|测试|证据|复现|监控|指标|trace", content, re.I))
    if evidence < 8:
        score -= 4
        findings.append(f"limited evidence language: {evidence}/8")
    if "References" not in content:
        score -= 2
        findings.append("missing references section")

    return max(0, min(100, score)), findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Score professional skill depth")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--json", action="store_true", help="output JSON")
    args = parser.parse_args()

    skills_dir = args.root / "skills"
    results = []
    for path in sorted(skills_dir.glob("*/SKILL.md")):
        if path.parent.name == "_template":
            continue
        content = path.read_text(encoding="utf-8")
        score, findings = score_skill(content)
        results.append({"id": path.parent.name, "score": score, "findings": findings})

    if args.json:
        print(json.dumps({"results": results}, ensure_ascii=False, indent=2))
    else:
        for result in results:
            status = "PASS" if result["score"] >= 90 else "WARN" if result["score"] >= 80 else "FAIL"
            print(f"{status} {result['score']:3d} {result['id']}")
            for finding in result["findings"]:
                print(f"     - {finding}")

    failing = [result for result in results if result["score"] < 80]
    return 1 if failing else 0


if __name__ == "__main__":
    raise SystemExit(main())


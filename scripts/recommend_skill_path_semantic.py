#!/usr/bin/env python3
"""Recommend skills using TF-IDF semantic similarity and the team graph."""

from __future__ import annotations

import argparse
import json
import math
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def tokenize(text: str) -> list[str]:
    words = re.findall(r"[a-z0-9][a-z0-9-]{2,}", text.lower())
    chinese = re.findall(r"[\u4e00-\u9fff]", text)
    return words + chinese


def ngrams(tokens: list[str], size: int = 2) -> list[str]:
    return [tokens[i : i + size] for i in range(max(0, len(tokens) - size + 1))]


def build_vector(text: str, idf: dict[str, float]) -> Counter:
    tokens = tokenize(text)
    grams = [token for token in tokens for token in [token]]
    grams += ["".join(gram) for gram in ngrams(tokens)]
    return Counter(gram for gram in grams if gram in idf)


def cosine(left: Counter, right: Counter) -> float:
    common = set(left) & set(right)
    numerator = sum(left[term] * right[term] for term in common)
    left_norm = math.sqrt(sum(value * value for value in left.values()))
    right_norm = math.sqrt(sum(value * value for value in right.values()))
    if left_norm == 0 or right_norm == 0:
        return 0.0
    return numerator / (left_norm * right_norm)


def build_corpus(skill_data: dict, graph: dict) -> tuple[dict[str, str], dict[str, float]]:
    graph_by_id = {node["id"]: node for node in graph["nodes"]}
    edge_text = {node["id"]: [] for node in graph["nodes"]}
    for edge in graph["edges"]:
        if edge["from"] in edge_text:
            edge_text[edge["from"]].append(edge["reason"])
        if edge["to"] in edge_text:
            edge_text[edge["to"]].append(edge["reason"])

    corpus: dict[str, str] = {}
    for skill in skill_data["skills"]:
        skill_id = skill["id"]
        graph_node = graph_by_id[skill_id]
        corpus[skill_id] = " ".join(
            [
                graph_node["trigger"],
                skill["description"],
                skill["role"],
                " ".join(skill["responsibility"]),
                " ".join(skill["professional_method"]),
                " ".join(skill["input"]),
                " ".join(skill["professional_checklist"]),
                " ".join(edge_text[skill_id]),
            ]
        )

    document_frequency: Counter[str] = Counter()
    for text in corpus.values():
        tokens = tokenize(text)
        grams = tokens + ["".join(gram) for gram in ngrams(tokens)]
        document_frequency.update(set(grams))

    total_documents = len(corpus)
    idf = {
        term: math.log((total_documents + 1) / (frequency + 1)) + 1
        for term, frequency in document_frequency.items()
    }
    return corpus, idf


def recommend(query: str, skill_data: dict, graph: dict, limit: int) -> dict:
    corpus, idf = build_corpus(skill_data, graph)

    # Include query terms in the vocabulary even if they are absent from skill text.
    for term in tokenize(query) + ["".join(gram) for gram in ngrams(tokenize(query))]:
        idf.setdefault(term, math.log((len(corpus) + 1) / 1) + 1)

    query_vector = build_vector(query, idf)
    scores = []
    for skill_id, text in corpus.items():
        vector = build_vector(text, idf)
        similarity = cosine(query_vector, vector)
        if similarity > 0:
            scores.append((similarity, skill_id))

    scores.sort(key=lambda item: (-item[0], item[1]))
    selected = [skill_id for _, skill_id in scores[:limit]]
    selected_set = set(selected)

    graph_edges = [edge for edge in graph["edges"] if edge["from"] in selected_set or edge["to"] in selected_set]
    recommended = set(selected_set)
    for edge in graph_edges:
        if edge["from"] in selected_set:
            recommended.add(edge["to"])

    node_order = {node["id"]: index for index, node in enumerate(graph["nodes"])}
    path = sorted(recommended, key=lambda skill_id: node_order.get(skill_id, 999))
    confidence = round(min(1.0, sum(score for score, _ in scores[: len(selected)]) / max(0.001, len(selected))), 3)

    return {
        "query": query,
        "matched_skills": selected,
        "graph_edges": graph_edges,
        "recommended_path": path,
        "excluded_skills": [node["id"] for node in graph["nodes"] if node["id"] not in recommended],
        "confidence": confidence,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Recommend a skill path using semantic similarity")
    parser.add_argument("query", nargs="?", help="Task description or question")
    parser.add_argument("--limit", type=int, default=5, help="Maximum directly matched skills")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    query = args.query or input("Describe the task: ").strip()
    skill_data = load_json(ROOT / "schemas" / "skills.generated.json")
    graph = load_json(ROOT / "docs" / "skill-graph" / "skill-graph.json")
    result = recommend(query, skill_data, graph, args.limit)

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Query: {result['query']}")
        print(f"Confidence: {result['confidence']}")
        print("Matched skills:")
        for skill in result["matched_skills"]:
            print(f"  - {skill}")
        print("Recommended path:")
        for index, skill in enumerate(result["recommended_path"], start=1):
            print(f"  {index}. {skill}")
        print("Graph edges:")
        for edge in result["graph_edges"]:
            print(f"  - {edge['from']} --{edge['relation']}--> {edge['to']}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())



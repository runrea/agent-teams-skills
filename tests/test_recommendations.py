from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def load_recommender():
    path = ROOT / "scripts" / "recommend_skill_path_semantic.py"
    spec = importlib.util.spec_from_file_location("recommend_skill_path_semantic", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def recommend(query: str, limit: int = 5) -> dict:
    recommender = load_recommender()
    skill_data = recommender.load_json(ROOT / "schemas" / "skills.generated.json")
    graph = recommender.load_json(ROOT / "docs" / "skill-graph" / "skill-graph.json")
    return recommender.recommend(query, skill_data, graph, limit)


def test_backend_high_concurrency_order_api():
    result = recommend("设计一个高并发订单接口，需要权限控制和压测")
    assert "backend-api-engineer" in result["matched_skills"]
    assert "backend-concurrency-engineer" in result["matched_skills"]
    assert "security-architect" in result["matched_skills"]
    assert "performance-engineer" in result["recommended_path"]
    assert "frontend-admin-developer" not in result["recommended_path"]


def test_admin_batch_approval_flow():
    result = recommend("实现后台管理系统的批量审批流程")
    assert "frontend-admin-designer" in result["matched_skills"]
    assert "frontend-admin-developer" in result["matched_skills"]
    assert "backend-api-engineer" in result["recommended_path"]
    assert "frontend-user-developer" not in result["recommended_path"]


def test_backend_and_admin_flow_can_coexist():
    result = recommend("设计后台管理系统的高并发订单接口，需要权限控制、压测和审批流程")
    assert "backend-api-engineer" in result["matched_skills"]
    assert "frontend-admin-developer" in result["matched_skills"]
    assert "frontend-user-developer" not in result["recommended_path"]


def test_product_discovery_flow():
    result = recommend("进行市场调研、竞品分析和用户访谈，并制定产品路线图")
    assert "market-researcher" in result["matched_skills"]
    assert "product-manager" in result["recommended_path"]
    assert "requirements-analyst" in result["recommended_path"]


def test_solution_research_flow():
    result = recommend("调研开源项目和线上产品能力、许可证与可复用组件")
    assert "solution-researcher" in result["matched_skills"]
    assert "product-manager" in result["recommended_path"]
    assert "chief-architect" in result["recommended_path"]


def test_no_matching_query_has_zero_confidence_and_no_skills():
    result = recommend("zzzqqxwww")
    assert result["matched_skills"] == []
    assert result["confidence"] == 0.0


def test_zero_limit_has_no_matched_skills():
    result = recommend("设计一个高并发订单接口，需要权限控制和压测", limit=0)
    assert result["matched_skills"] == []
    assert result["confidence"] == 0.0


def test_negative_limit_fails_explicitly():
    with pytest.raises(ValueError, match="limit must be non-negative"):
        recommend("设计一个高并发订单接口，需要权限控制和压测", limit=-1)

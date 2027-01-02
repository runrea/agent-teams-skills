#!/usr/bin/env python3
"""Recommend skill paths from task context using the skill graph."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

DOMAIN_TERMS = {
    "backend-api-engineer": ["api", "接口", "契约", "幂等", "版本", "validation", "校验", "错误码"],
    "backend-domain-engineer": ["业务规则", "领域", "invariant", "不变量", "use case", "用例", "事务边界", "ddd"],
    "backend-data-access-engineer": ["数据访问", "repository", "仓储", "事务", "migration", "迁移", "查询", "索引", "n+1"],
    "backend-integration-engineer": ["集成", "外部服务", "消息", "事件", "重试", "熔断", "死信", "kafka", "mq", "webhook"],
    "backend-concurrency-engineer": ["并发", "竞态", "锁", "乐观并发", "异步任务", "批处理", "背压", "分布式协调"],
    "frontend-user-designer": ["前台设计", "用户体验", "用户旅程", "交互", "信息架构", "视觉层级", "可访问性", "ux"],
    "frontend-admin-designer": ["后台设计", "管理后台", "权限交互", "批量操作", "审批流", "资源操作矩阵", "admin", "b端设计"],
    "frontend-user-developer": ["前台开发", "用户界面", "前端实现", "组件", "路由", "状态管理", "响应式", "a11y"],
    "frontend-admin-developer": ["后台开发", "admin", "工作流", "权限行为", "批量处理", "复杂状态", "管理控制台"],
    "chief-architect": ["架构决策", "取舍", "技术选型", "风险平衡", "冲突", "adr"],
    "market-researcher": ["市场调研", "市场规模", "竞品", "用户访谈", "定价", "行业分析"],
    "solution-researcher": ["线上产品", "开源", "许可证", "技术调研", "能力对照", "可复用组件", "成熟度"],
    "product-manager": ["产品战略", "产品路线图", "商业化", "定价策略", "优先级", "价值主张", "差异化"],
    "requirements-analyst": ["需求", "范围", "验收标准", "用户故事", "边界", "假设", "open question"],
    "system-architect": ["系统架构", "模块划分", "依赖", "组件", "技术栈", "边界", "架构设计"],
    "data-architect": ["数据模型", "存储", "一致性", "生命周期", "数据治理", "er", "数据库设计"],
    "security-architect": ["安全", "威胁建模", "权限", "授权", "认证", "数据保护", "合规", "stridе", "攻击"],
    "performance-engineer": ["性能", "压测", "瓶颈", "容量", "吞吐", "延迟", "p95", "p99", "优化"],
    "reliability-engineer": ["可靠性", "slo", "可用性", "故障恢复", "降级", "容灾", "告警", "可观测性"],
    "devops-engineer": ["发布", "部署", "流水线", "环境", "回滚", "ci", "cd", "devops", "制品"],
    "test-architect": ["测试", "用例", "回归", "覆盖率", "边界测试", "测试策略", "验收测试"],
    "code-reviewer": ["代码评审", "review", "可维护性", "缺陷", "重构建议", "评审意见"],
    "documentation-engineer": ["文档", "adr", "知识沉淀", "api文档", "架构文档", "使用说明"],
}


def load_graph() -> dict:
    return json.loads((ROOT / "docs" / "skill-graph" / "skill-graph.json").read_text(encoding="utf-8"))


def score_match(query: str, skill_id: str, trigger: str) -> int:
    terms = DOMAIN_TERMS.get(skill_id, [])
    score = sum(4 for term in terms if term.lower() in query.lower())
    for word in re.findall(r"[a-z0-9-]+", query.lower()):
        if len(word) > 3 and (word in skill_id or word in trigger.lower()):
            score += 2
    return score


def recommend(query: str, graph: dict, limit: int) -> dict:
    scored = []
    for node in graph["nodes"]:
        score = score_match(query, node["id"], node["trigger"])
        if score > 0:
            scored.append((score, node["id"]))

    scored.sort(key=lambda item: (-item[0], item[1]))
    selected = [skill_id for _, skill_id in scored[:limit]]
    selected_set = set(selected)

    graph_edges = [
        edge
        for edge in graph["edges"]
        if edge["from"] in selected_set or edge["to"] in selected_set
    ]

    recommended = set(selected_set)
    for edge in graph_edges:
        if edge["from"] in selected_set:
            recommended.add(edge["to"])

    node_order = {node["id"]: index for index, node in enumerate(graph["nodes"])}
    path = sorted(recommended, key=lambda skill_id: node_order.get(skill_id, 999))
    confidence = round(min(1.0, sum(score for score, _ in scored[:len(selected)]) / (20 * max(1, len(selected)))), 3)

    return {
        "query": query,
        "matched_skills": selected,
        "graph_edges": graph_edges,
        "recommended_path": path,
        "excluded_skills": [node["id"] for node in graph["nodes"] if node["id"] not in recommended],
        "confidence": confidence,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Recommend a skill path from task context")
    parser.add_argument("query", nargs="?", help="Task description or question")
    parser.add_argument("--limit", type=int, default=5, help="Maximum directly matched skills")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    query = args.query or input("Describe the task: ").strip()
    graph = load_graph()
    result = recommend(query, graph, args.limit)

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

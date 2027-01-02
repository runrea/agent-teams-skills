#!/usr/bin/env python3
"""Score semantic professional quality using graph and industry-standard terms."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SEMANTIC_KEYWORDS = {
    "chief-architect": ["目标", "约束", "取舍", "替代方案", "风险", "演进", "回滚", "冲突", "决策记录"],
    "market-researcher": ["市场规模", "细分", "竞品", "用户访谈", "证据", "定价", "机会", "风险", "验证"],
    "solution-researcher": ["开源", "线上产品", "能力对照", "成熟度", "许可证", "证据", "风险", "可复用", "复核"],
    "product-manager": ["产品战略", "目标用户", "价值主张", "差异化", "商业化", "路线图", "优先级", "指标", "退出标准"],
    "requirements-analyst": ["目标", "范围", "边界", "验收标准", "假设", "异常", "非目标", "优先级", "变更影响"],
    "system-architect": ["上下文", "组件", "职责", "依赖", "接口", "数据流", "错误传播", "演进", "测试边界"],
    "data-architect": ["实体", "关系", "一致性", "事务", "生命周期", "访问控制", "迁移", "回滚", "数据质量"],
    "security-architect": ["信任边界", "威胁", "授权", "认证", "审计", "数据保护", "合规", "供应链", "高危"],
    "performance-engineer": ["性能预算", "工作负载", "瓶颈", "证据", "压测", "复测", "吞吐", "延迟", "容量"],
    "reliability-engineer": ["SLI", "SLO", "错误预算", "故障检测", "降级", "恢复", "演练", "告警", "值班"],
    "devops-engineer": ["制品", "环境", "配置", "密钥", "流水线", "回滚", "健康检查", "审计", "漂移"],
    "test-architect": ["风险", "分层", "边界", "异常", "回归", "准入", "准出", "覆盖率", "复现"],
    "code-reviewer": ["正确性", "可维护性", "严重级别", "证据", "影响", "建议", "复核", "Blocker", "Major"],
    "documentation-engineer": ["读者", "目的", "决策记录", "信息架构", "版本", "负责人", "更新", "引用"],
    "backend-api-engineer": ["契约", "校验", "错误语义", "幂等", "版本", "兼容性", "契约测试", "限流", "鉴权"],
    "backend-domain-engineer": ["聚合", "不变量", "业务规则", "用例", "事务边界", "实体", "异常", "测试", "冲突"],
    "backend-data-access-engineer": ["仓储", "事务", "隔离级别", "索引", "执行计划", "迁移", "回滚", "N+1", "并发"],
    "backend-integration-engineer": ["超时", "重试", "熔断", "降级", "幂等消费", "死信", "顺序", "追踪", "审计"],
    "backend-concurrency-engineer": ["竞态", "锁", "乐观并发", "临界区", "背压", "死锁", "重入", "恢复", "验证"],
    "frontend-user-designer": ["用户旅程", "信息架构", "状态设计", "空态", "错误", "重试", "响应式", "可访问性", "焦点"],
    "frontend-admin-designer": ["角色", "资源", "操作矩阵", "权限", "批量", "部分失败", "审计", "审批", "并发冲突"],
    "frontend-user-developer": ["组件", "状态模型", "路由", "空态", "错误", "可访问性", "性能", "测试", "权限不足"],
    "frontend-admin-developer": ["权限", "工作流", "批量", "部分失败", "并发冲突", "审计", "服务端授权", "测试", "回退"],
}

TERM_TRANSLATIONS = {
    "stakeholder": "相关方",
    "concern": "关注点",
    "viewpoint": "视角",
    "architecture description": "架构描述",
    "system context": "系统上下文",
    "quality attribute": "质量属性",
    "tradeoff": "取舍",
    "adr": "决策记录",
    "evolution": "演进",
    "risk": "风险",
    "goal": "目标",
    "scope": "范围",
    "functional requirement": "功能需求",
    "non-functional requirement": "非功能需求",
    "constraint": "约束",
    "assumption": "假设",
    "acceptance criterion": "验收标准",
    "verification": "验证",
    "validation": "确认",
    "data governance": "数据治理",
    "data lifecycle": "数据生命周期",
    "data quality": "数据质量",
    "metadata": "元数据",
    "classification": "分类",
    "retention": "保留",
    "lineage": "血缘",
    "consistency": "一致性",
    "migration": "迁移",
    "rollback": "回滚",
    "asset": "资产",
    "threat": "威胁",
    "vulnerability": "漏洞",
    "trust boundary": "信任边界",
    "authentication": "认证",
    "authorization": "授权",
    "audit": "审计",
    "confidentiality": "机密性",
    "integrity": "完整性",
    "availability": "可用性",
    "supply chain": "供应链",
    "least privilege": "最小权限",
    "latency": "延迟",
    "throughput": "吞吐",
    "capacity": "容量",
    "workload": "工作负载",
    "saturation": "饱和度",
    "error rate": "错误率",
    "budget": "预算",
    "bottleneck": "瓶颈",
    "load test": "压测",
    "evidence": "证据",
    "sli": "SLI",
    "slo": "SLO",
    "error budget": "错误预算",
    "failure mode": "失败模式",
    "degradation": "降级",
    "recovery": "恢复",
    "observability": "可观测性",
    "alerting": "告警",
    "incident": "事件",
    "postmortem": "复盘",
    "drill": "演练",
    "test plan": "测试计划",
    "test design": "测试设计",
    "test level": "测试层级",
    "test case": "用例",
    "traceability": "追溯",
    "coverage": "覆盖率",
    "boundary": "边界",
    "regression": "回归",
    "exit criteria": "准出标准",
    "defect": "缺陷",
    "correctness": "正确性",
    "maintainability": "可维护性",
    "severity": "严重级别",
    "blocker": "Blocker",
    "major": "Major",
    "minor": "Minor",
    "actionable": "可执行",
    "re-review": "复评",
    "resource": "资源",
    "contract": "契约",
    "validation": "校验",
    "error model": "错误模型",
    "idempotency": "幂等",
    "versioning": "版本",
    "compatibility": "兼容性",
    "pagination": "分页",
    "rate limit": "限流",
    "security scheme": "安全方案",
    "entity": "实体",
    "value object": "值对象",
    "aggregate": "聚合",
    "invariant": "不变量",
    "domain event": "领域事件",
    "bounded context": "限界上下文",
    "transaction boundary": "事务边界",
    "use case": "用例",
    "ubiquitous language": "统一语言",
    "message": "消息",
    "channel": "通道",
    "router": "路由",
    "timeout": "超时",
    "retry": "重试",
    "backoff": "退避",
    "circuit breaker": "熔断",
    "dead letter": "死信",
    "idempotent consumer": "幂等消费",
    "exactly once": "恰好一次",
    "at least once": "至少一次",
    "race condition": "竞态",
    "critical section": "临界区",
    "lock": "锁",
    "deadlock": "死锁",
    "liveness": "活性",
    "optimistic concurrency": "乐观并发",
    "backpressure": "背压",
    "atomicity": "原子性",
    "isolation": "隔离",
    "reentrancy": "重入",
    "usability": "可用性",
    "user journey": "用户旅程",
    "information architecture": "信息架构",
    "interaction": "交互",
    "accessibility": "可访问性",
    "wcag": "WCAG",
    "keyboard": "键盘",
    "focus": "焦点",
    "contrast": "对比度",
    "empty state": "空态",
    "error recovery": "错误恢复",
    "affordance": "可供性",
    "role": "角色",
    "permission": "权限",
    "action": "操作",
    "segregation of duties": "职责分离",
    "batch": "批量",
    "partial failure": "部分失败",
    "workflow": "工作流",
    "build": "构建",
    "artifact": "制品",
    "pipeline": "流水线",
    "environment": "环境",
    "promotion": "晋级",
    "release": "发布",
    "configuration": "配置",
    "secrets": "密钥",
    "change management": "变更管理",
    "audience": "读者",
    "purpose": "目的",
    "tutorial": "教程",
    "how-to": "操作指南",
    "reference": "参考",
    "explanation": "解释",
    "owner": "负责人",
    "review": "评审",
    "changelog": "变更记录",
}

QUALITY_PATTERNS = [
    (r"正常路径|成功路径", "normal path"),
    (r"异常路径|失败|错误|空态", "failure path"),
    (r"边界|阈值|默认值", "boundary"),
    (r"验证|测试|复现|复测", "verification"),
    (r"风险|失败模式|回滚", "risk or rollback"),
    (r"上游|下游|交接|协作", "collaboration"),
    (r"不负责|非目标|禁止|不允许|不提交", "anti-pattern or boundary"),
]


def load_json(path: Path) -> dict | None:
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def standard_terms(root: Path) -> tuple[dict[str, list[str]], list[dict[str, str]]]:
    standards = load_json(root / "schemas" / "industry-standards.json")
    if not standards:
        return {}, []
    result: dict[str, list[str]] = {}
    metadata: list[dict[str, str]] = []
    for standard in standards["standards"]:
        for skill_id in standard["skills"]:
            for term in standard["terms"]:
                translated = TERM_TRANSLATIONS.get(term, term)
                result.setdefault(skill_id, []).append(translated)
                metadata.append({"skill": skill_id, "source": standard["source"], "term": term, "translated": translated})
    return result, metadata


def score_semantics(skill_id: str, content: str, dynamic_terms: list[str] | None = None) -> tuple[int, list[str]]:
    findings: list[str] = []
    score = 100
    expected = list(dict.fromkeys(SEMANTIC_KEYWORDS.get(skill_id, []) + (dynamic_terms or [])))
    matched = [term for term in expected if term.lower() in content.lower()]
    missing = [term for term in expected if term.lower() not in content.lower()]

    coverage = len(matched) / max(1, len(expected))
    if coverage < 0.90:
        score -= int((0.90 - coverage) * 100)
        findings.append(f"domain keyword coverage {coverage:.0%}")
    if missing:
        findings.append(f"missing domain terms: {', '.join(missing)}")

    matched_patterns = [name for pattern, name in QUALITY_PATTERNS if re.search(pattern, content, re.I)]
    if len(matched_patterns) < 5:
        score -= (5 - len(matched_patterns)) * 4
        findings.append(f"quality pattern coverage: {', '.join(matched_patterns)}")

    vague_terms = re.findall(r"加强安全|提升质量|优化性能|合理设计|良好体验", content)
    if vague_terms:
        score -= len(vague_terms) * 5
        findings.append(f"vague terms: {', '.join(vague_terms)}")

    if len(content) < 1200:
        score -= 5
        findings.append("semantic content may be too brief")

    return max(0, min(100, score)), findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Score semantic professional quality")
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    standards, standard_metadata = standard_terms(args.root)
    results = []
    for path in sorted((args.root / "skills").glob("*/SKILL.md")):
        if path.parent.name == "_template":
            continue
        skill_id = path.parent.name
        dynamic_terms = []
        score, findings = score_semantics(skill_id, path.read_text(encoding="utf-8"), dynamic_terms)
        applicable_sources = sorted({item["source"] for item in standard_metadata if item["skill"] == skill_id})
        results.append({"id": skill_id, "score": score, "findings": findings, "standards": applicable_sources})

    if args.json:
        print(json.dumps({"results": results}, ensure_ascii=False, indent=2))
    else:
        for result in results:
            status = "PASS" if result["score"] >= 90 else "WARN" if result["score"] >= 80 else "FAIL"
            print(f"{status} {result['score']:3d} {result['id']}")
            for finding in result["findings"]:
                print(f"     - {finding}")
            if result["standards"]:
                print(f"     standards: {', '.join(result['standards'])}")

    failing = [result for result in results if result["score"] < 80]
    return 1 if failing else 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Expand quality gates into objective multi-condition checks."""

from __future__ import annotations

import re
import argparse
from pathlib import Path

GATES = {
    "chief-architect": [
        "目标、约束、候选方案和取舍标准明确。",
        "每个高风险决策有替代方案、理由和风险说明。",
        "专家冲突有裁决依据，未遗留无主冲突。",
        "存在可执行的验证、演进和回滚路径。",
    ],
    "requirements-analyst": [
        "目标、范围、用户和场景完整。",
        "每个需求有唯一编号、优先级和可测试验收标准。",
        "异常路径、边界和非目标明确。",
        "假设、依赖和开放问题显式记录，关键冲突已裁决。",
    ],
    "system-architect": [
        "系统上下文、组件职责、接口和依赖关系完整。",
        "关键场景的数据流和错误传播路径明确。",
        "架构风险、演进路径和测试边界明确。",
        "架构与安全、性能、可靠性约束一致。",
    ],
    "data-architect": [
        "实体、关系、约束、索引和不变量完整。",
        "一致性、事务、并发和幂等策略明确。",
        "访问控制、审计和脱敏策略明确。",
        "迁移、回滚和数据质量验证方案可执行。",
    ],
    "security-architect": [
        "威胁模型覆盖资产、边界、数据流和高危威胁。",
        "高危威胁均有处置策略、责任方和验证方式。",
        "授权路径、审计路径和数据保护策略可落地。",
        "不存在未处理的认证、授权或数据泄露高危项。",
    ],
    "performance-engineer": [
        "性能预算覆盖关键路径、延迟、吞吐、错误率和资源。",
        "工作负载模型可解释并贴近真实场景。",
        "每个瓶颈都有证据链和量化影响。",
        "优化建议有优先级、成本、风险和复测计划。",
    ],
    "reliability-engineer": [
        "关键路径均有 SLI、SLO 和错误预算。",
        "高风险故障场景有检测、降级和恢复方案。",
        "告警可定位原因，值班响应路径明确。",
        "恢复步骤经过演练或有可执行依据。",
    ],
    "devops-engineer": [
        "构建可复现，制品可追溯。",
        "环境矩阵、配置来源和密钥策略明确。",
        "发布、健康检查、验证和回滚步骤完整。",
        "关键路径自动化并具备审计能力。",
    ],
    "test-architect": [
        "关键路径覆盖完整。",
        "高风险异常和边界路径覆盖完整。",
        "并发与幂等策略被验证。",
        "回归集覆盖历史缺陷，未覆盖风险显式记录。",
    ],
    "code-reviewer": [
        "每个问题有严重级别、位置、影响、依据和建议。",
        "Blocker 和 Major 均有明确修复方案。",
        "变更目标、影响范围和遗留风险被记录。",
        "通过结论可追溯到需求、契约和验证结果。",
    ],
    "documentation-engineer": [
        "读者、目的和使用场景明确。",
        "结论、背景、理由、风险和后续动作完整。",
        "关键操作步骤可执行。",
        "术语一致、引用有效，并有版本和负责人。",
    ],
    "backend-api-engineer": [
        "API 契约、参数、响应和错误语义完整。",
        "输入校验、幂等策略和版本策略可验证。",
        "正常、异常和边界路径均有契约测试。",
        "兼容性影响被记录，无未声明的破坏性变更。",
    ],
    "backend-domain-engineer": [
        "实体、聚合、关系和生命周期定义清晰。",
        "业务规则和不变量在领域层强制执行。",
        "事务边界与业务一致性要求一致。",
        "核心用例覆盖规则、异常和边界并可复现。",
    ],
    "backend-data-access-engineer": [
        "仓储接口、查询策略和数据访问边界清晰。",
        "事务、隔离级别、并发和幂等策略明确。",
        "迁移可回滚，数据质量可验证。",
        "关键查询有索引、执行计划和性能证据。",
    ],
    "backend-integration-engineer": [
        "外部依赖边界和集成契约清晰。",
        "超时、重试、熔断、降级和死信策略明确。",
        "消息消费幂等，顺序和重复消费影响被评估。",
        "关键集成链路可观测、可追踪并可测试。",
    ],
    "backend-concurrency-engineer": [
        "关键共享资源和临界区有明确保护机制。",
        "竞态、死锁、重入和超时风险被处理。",
        "异步任务有背压、重试、死信和恢复路径。",
        "并发正确性有测试、证明或压力验证依据。",
    ],
    "frontend-user-designer": [
        "用户目标、任务路径和状态设计完整。",
        "加载、空态、错误、重试和权限状态均有方案。",
        "响应式、键盘导航和可访问性要求明确。",
        "设计规格可直接转化为组件和测试用例。",
    ],
    "frontend-admin-designer": [
        "角色、资源、操作和权限矩阵完整。",
        "高频工作流、批量操作和审批流状态清晰。",
        "权限不足、空态、失败、部分失败和并发冲突路径完整。",
        "危险操作有确认、审计和可追溯设计。",
    ],
    "frontend-user-developer": [
        "核心用户路径、异常状态和空态实现完整。",
        "状态模型清晰，关键逻辑可测试。",
        "响应式、键盘导航和可访问性要求满足。",
        "性能预算和关键指标经过验证。",
    ],
    "frontend-admin-developer": [
        "资源操作、角色权限和服务端授权一致。",
        "列表、筛选、排序、分页策略完整。",
        "表单、工作流、并发编辑和批量失败路径可处理。",
        "危险操作有确认、审计和测试覆盖。",
    ],
}


def replace_section(content: str, title: str, body: str) -> str:
    pattern = rf"(## {re.escape(title)}\s*\r?\n\s*\r?\n).*?(?=\r?\n## |\Z)"
    return re.sub(pattern, rf"\g<1>{body}\n", content, flags=re.S)


def main() -> None:
    parser = argparse.ArgumentParser(description="Expand quality gates in skill documents")
    parser.add_argument("--apply", action="store_true", help="Write changes; default is dry-run")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1] / "skills"
    for skill_id, checks in GATES.items():
        path = root / skill_id / "SKILL.md"
        content = path.read_text(encoding="utf-8")
        body = "\n".join(f"- {check}" for check in checks)
        if args.apply:
            path.write_text(replace_section(content, "Quality Gate", body), encoding="utf-8")
            print(f"Expanded quality gate: {skill_id}")
        else:
            print(f"Would expand quality gate: {skill_id}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Enrich short metadata sections in production skill files."""

from __future__ import annotations

import re
import argparse
from pathlib import Path

ROLE_METADATA = {
    "chief-architect": {
        "boundary": "跨领域技术取舍、架构决策记录和专家冲突裁决",
        "non_goal": "不负责单一模块的详细实现或测试设计",
        "upstream": "业务目标、质量属性优先级、约束和风险输入",
        "downstream": "架构决策记录、取舍矩阵和演进路径",
        "conflict": "当专业结论冲突时给出最终裁决并记录理由",
    },
    "requirements-analyst": {
        "boundary": "需求澄清、范围控制、验收标准和假设管理",
        "non_goal": "不负责技术实现方案或架构选型",
        "upstream": "原始需求、业务目标、用户反馈和使用场景",
        "downstream": "需求规格、验收标准和开放问题清单",
        "conflict": "当需求冲突时升级到首席架构师或业务方裁决",
    },
    "system-architect": {
        "boundary": "系统结构、模块边界、接口契约和依赖规则",
        "non_goal": "不负责具体业务规则实现或代码细节",
        "upstream": "业务流程、质量属性和既有系统约束",
        "downstream": "架构图、组件定义和依赖规则",
        "conflict": "当结构设计与安全、性能约束冲突时参与裁决",
    },
    "data-architect": {
        "boundary": "数据模型、存储策略、一致性和生命周期设计",
        "non_goal": "不负责接口交互或前端页面设计",
        "upstream": "领域模型、查询路径、合规和容量要求",
        "downstream": "数据模型、访问策略、迁移和治理方案",
        "conflict": "当一致性与性能或合规冲突时给出取舍建议",
    },
    "security-architect": {
        "boundary": "威胁建模、信任边界、授权、数据保护和加固",
        "non_goal": "不负责功能实现或性能调优",
        "upstream": "系统架构、数据流、权限模型和合规要求",
        "downstream": "威胁模型、风险清单和加固建议",
        "conflict": "当安全要求与业务进度冲突时坚持风险显式化",
    },
    "performance-engineer": {
        "boundary": "性能预算、负载建模、瓶颈定位和优化优先级",
        "non_goal": "不负责功能正确性或安全边界设计",
        "upstream": "业务路径、容量数据、监控指标和历史瓶颈",
        "downstream": "性能预算、压测方案和优化清单",
        "conflict": "当性能目标与可靠性或成本冲突时给出量化取舍",
    },
    "reliability-engineer": {
        "boundary": "SLO 体系、故障检测、降级恢复和可观测性",
        "non_goal": "不负责业务规则或界面交互设计",
        "upstream": "用户旅程、依赖拓扑、历史故障和容量数据",
        "downstream": "SLO、故障预案、恢复步骤和监控方案",
        "conflict": "当可用性目标与成本或复杂度冲突时给出建议",
    },
    "devops-engineer": {
        "boundary": "构建、发布、环境治理、自动化和回滚机制",
        "non_goal": "不负责业务功能设计或测试用例设计",
        "upstream": "架构、依赖、测试策略和合规要求",
        "downstream": "发布方案、流水线策略和环境治理规范",
        "conflict": "当发布速度与安全要求冲突时优先可回滚和可审计",
    },
    "test-architect": {
        "boundary": "风险驱动测试策略、用例设计和验证闭环",
        "non_goal": "不负责功能实现或架构决策",
        "upstream": "需求、架构、接口契约和历史缺陷",
        "downstream": "测试策略、用例矩阵和验证报告",
        "conflict": "当覆盖范围与时间冲突时按风险优先级取舍",
    },
    "code-reviewer": {
        "boundary": "正确性、可维护性、设计质量和缺陷风险评审",
        "non_goal": "不负责重写代码或替代测试验证",
        "upstream": "变更代码、架构契约和测试结果",
        "downstream": "分级评审意见和修复建议",
        "conflict": "当评审意见冲突时按严重级别和证据裁决",
    },
    "documentation-engineer": {
        "boundary": "技术文档信息架构、决策记录和知识沉淀",
        "non_goal": "不负责代码实现或业务规则设计",
        "upstream": "需求、架构、接口契约和历史变更",
        "downstream": "ADR、架构文档和 API 文档",
        "conflict": "当文档详略与读者需求冲突时按使用场景取舍",
    },
    "backend-api-engineer": {
        "boundary": "契约优先 API 设计、校验、错误语义和幂等性",
        "non_goal": "不负责领域规则设计或数据模型建模",
        "upstream": "领域模型、系统架构和调用方约束",
        "downstream": "API 契约、接口实现和契约测试",
        "conflict": "当兼容性与业务演进冲突时给出版本策略",
    },
    "backend-domain-engineer": {
        "boundary": "业务规则、领域模型、不变量和事务边界",
        "non_goal": "不负责接口协议或存储实现细节",
        "upstream": "需求规格、业务流程和一致性要求",
        "downstream": "领域模型、用例实现和领域测试",
        "conflict": "当业务规则冲突时升级需求分析师或首席架构师",
    },
    "backend-data-access-engineer": {
        "boundary": "仓储、查询、事务、迁移和数据访问边界",
        "non_goal": "不负责业务规则或接口契约设计",
        "upstream": "领域模型、查询路径、数据规模和约束",
        "downstream": "数据访问层、迁移脚本和性能证据",
        "conflict": "当一致性与性能冲突时给出事务和索引策略",
    },
    "backend-integration-engineer": {
        "boundary": "外部集成、消息、事件和可靠性模式",
        "non_goal": "不负责业务规则建模或权限体系设计",
        "upstream": "外部契约、SLA、消息语义和容量限制",
        "downstream": "集成实现、失败策略和可观测性设计",
        "conflict": "当外部依赖与业务可用性冲突时给出降级方案",
    },
    "backend-concurrency-engineer": {
        "boundary": "竞态防护、锁、乐观并发、异步和分布式协调",
        "non_goal": "不负责业务规则或数据模型设计",
        "upstream": "业务不变量、事务边界和资源容量",
        "downstream": "并发控制、竞态分析和并发测试",
        "conflict": "当吞吐与正确性冲突时优先正确性和可恢复性",
    },
    "frontend-user-designer": {
        "boundary": "最终用户体验设计、交互状态和可访问性规范",
        "non_goal": "不负责组件实现或后端接口设计",
        "upstream": "用户旅程、业务目标和内容结构",
        "downstream": "体验设计规格和交互规格",
        "conflict": "当体验目标与技术约束冲突时给出取舍建议",
    },
    "frontend-admin-designer": {
        "boundary": "后台工作流、权限交互、批量操作和审计体验",
        "non_goal": "不负责界面实现或后端权限模型设计",
        "upstream": "管理角色、业务流程和权限模型",
        "downstream": "后台体验设计规格和角色-操作矩阵",
        "conflict": "当操作效率与风险控制冲突时优先防误操作",
    },
    "frontend-user-developer": {
        "boundary": "前台界面实现、状态管理、路由和性能",
        "non_goal": "不负责产品体验策略或后端契约设计",
        "upstream": "体验设计规格、API 契约和性能预算",
        "downstream": "页面组件、交互状态和前端测试",
        "conflict": "当实现与设计冲突时反馈可实施性并升级",
    },
    "frontend-admin-developer": {
        "boundary": "后台界面实现、权限行为、工作流和审计集成",
        "non_goal": "不负责权限模型设计或后端授权实现",
        "upstream": "后台设计规格、权限模型和 API 契约",
        "downstream": "后台页面、工作流实现和权限测试",
        "conflict": "当权限展示与后端授权不一致时升级安全架构师",
    },
}


def replace_section(content: str, title: str, body: str) -> str:
    pattern = rf"(## {re.escape(title)}\s*\r?\n\s*\r?\n).*?(?=\r?\n## |\Z)"
    replacement = rf"\g<1>{body}\n"
    return re.sub(pattern, replacement, content, flags=re.S)


def main() -> None:
    parser = argparse.ArgumentParser(description="Enrich skill metadata documents")
    parser.add_argument("--apply", action="store_true", help="Write changes; default is dry-run")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1] / "skills"
    for skill_id, metadata in ROLE_METADATA.items():
        path = root / skill_id / "SKILL.md"
        content = path.read_text(encoding="utf-8")

        name_body = (
            f"- 稳定标识：`{skill_id}`\n"
            f"- 目录约定：`skills/{skill_id}/SKILL.md`\n"
            "- 变更要求：修改标识属于 Major 变更，必须提供迁移说明"
        )

        role_body = (
            f"- 专业定位：{metadata['boundary']}。\n"
            f"- 决策边界：{metadata['boundary']}，并对结果承担专业责任。\n"
            f"- 非目标：{metadata['non_goal']}。"
        )

        collaboration_body = (
            f"- 上游输入：{metadata['upstream']}。\n"
            f"- 下游交付：{metadata['downstream']}。\n"
            f"- 冲突处理：{metadata['conflict']}。"
        )

        content = replace_section(content, "Name", name_body)
        content = replace_section(content, "Role", role_body)
        content = replace_section(content, "Collaboration", collaboration_body)

        if args.apply:
            path.write_text(content, encoding="utf-8")
            print(f"Enriched {skill_id}")
        else:
            print(f"Would enrich {skill_id}")


if __name__ == "__main__":
    main()

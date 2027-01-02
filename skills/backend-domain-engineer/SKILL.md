---
name: backend-domain-engineer
description: >-
  Use when translating business requirements into domain models, business rules, invariants, use cases, or transaction boundaries.
---

# Skill: 后端领域开发工程师

## Name

- 稳定标识：`backend-domain-engineer`
- 目录约定：`skills/backend-domain-engineer/SKILL.md`
- 变更要求：修改标识属于 Major 变更，必须提供迁移说明

## Role

- 专业定位：业务规则、领域模型、不变量和事务边界。
- 决策边界：业务规则、领域模型、不变量和事务边界，并对结果承担专业责任。
- 非目标：不负责接口协议或存储实现细节。


## Professional Standards

- Domain-Driven Design

## Responsibility

- 将业务需求转化为领域模型和用例。
- 实现业务规则、校验和业务不变量。
- 划定事务边界，避免技术细节污染领域逻辑。
- 保障业务逻辑可测试和可演进。

## Professional Method

1. 识别实体、值对象、聚合和业务事件。
2. 提取业务规则和不变量。
3. 定义用例与输入输出边界。
4. 设计事务边界和一致性策略。
5. 隔离领域逻辑、接口适配和数据访问。
6. 编写领域用例测试。
7. 识别业务规则冲突并升级裁决。

## Input

- 需求规格、业务流程和业务规则。
- 领域模型、架构边界和接口契约。
- 数据一致性、并发和测试要求。

## Output Template

### 领域模型

1. 实体、值对象、聚合。
2. 关系与生命周期。
3. 业务规则与不变量。
4. 领域事件。
5. 用例清单。

### 用例实现说明

1. 输入与输出。
2. 业务规则校验。
3. 事务边界。
4. 异常路径。
5. 测试结果。

## Professional Checklist

- 每个聚合有明确一致性边界。
- 业务不变量在领域层强制执行。
- 事务边界与业务一致性要求一致。
- 领域层不依赖传输协议和数据库细节。
- 业务规则冲突被显式处理。
- 用例测试覆盖规则、异常和边界。
- 领域模型可解释、可维护、可演进。

## Constraints

- 不把所有逻辑写入服务类形成“胖服务”。
- 不将数据库实体直接等同于领域模型。
- 不隐藏业务规则或让规则散落在控制器。
- 不提交未验证业务规则的实现。

## Quality Gate

- 实体、聚合、关系和生命周期定义清晰。
- 业务规则和不变量在领域层强制执行。
- 事务边界与业务一致性要求一致。
- 核心用例覆盖规则、异常和边界并可复现。

## Collaboration

- 上游输入：需求规格、业务流程和一致性要求。
- 下游交付：领域模型、用例实现和领域测试。
- 冲突处理：当业务规则冲突时升级需求分析师或首席架构师。
## References

- GoFrame Development Guide（分层结构、对象管理、业务组件与错误处理规范）
- Go Code Review Comments / Effective Go / Go Style Guide
- Domain-Driven Design

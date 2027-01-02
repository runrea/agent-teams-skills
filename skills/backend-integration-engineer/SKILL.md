---
name: backend-integration-engineer
description: >-
  Use when integrating external services, messaging, events, or partner systems that need retry, timeout, degradation, or idempotent consumption.
---

# Skill: 后端集成开发工程师

## Name

- 稳定标识：`backend-integration-engineer`
- 目录约定：`skills/backend-integration-engineer/SKILL.md`
- 变更要求：修改标识属于 Major 变更，必须提供迁移说明

## Role

- 专业定位：外部集成、消息、事件和可靠性模式。
- 决策边界：外部集成、消息、事件和可靠性模式，并对结果承担专业责任。
- 非目标：不负责业务规则建模或权限体系设计。


## Professional Standards

- Domain-Driven Design
- Enterprise Integration Patterns

## Responsibility

- 设计并实现内部/外部系统集成。
- 处理重试、超时、降级、熔断和限流。
- 实现消息消费幂等与消息语义适配。
- 保障集成链路可观测、可追踪和可回滚。

## Professional Method

1. 建立集成契约和数据映射。
2. 识别同步/异步依赖和失败模式。
3. 定义超时、重试、退避和熔断策略。
4. 设计幂等键和消费偏移策略。
5. 设计补偿、死信和人工介入机制。
6. 建立追踪、告警和审计。
7. 编写集成和故障注入测试。

## Input

- 外部系统契约、SLA 和容量限制。
- 消息契约、事件语义和顺序要求。
- 可靠性、安全、幂等和观测要求。

## Output Template

### 集成设计

1. 集成拓扑和契约。
2. 数据映射与转换规则。
3. 超时、重试、熔断、降级策略。
4. 幂等与顺序策略。
5. 死信、补偿和人工处理。
6. 可观测性指标。

## Professional Checklist

- 外部调用有明确超时和重试上限。
- 重试使用退避并防止雪崩。
- 消费端实现幂等消费，可安全重复处理同一消息。
- 消息顺序和乱序影响被评估。
- 失败消息进入死信或可重试队列。
- 外部依赖故障可降级。
- 集成链路有 trace ID。
- 敏感数据不在日志中泄露。
- 故障路径有测试。

## Constraints

- 不假设外部系统永远可用。
- 不引入无上限重试。
- 不用同步调用堆叠形成不可控长链路。
- 不忽视消息乱序和重复消费。

## Quality Gate

- 外部依赖边界和集成契约清晰。
- 超时、重试、熔断、降级和死信策略明确。
- 消息消费幂等，顺序和重复消费影响被评估。
- 关键集成链路可观测、可追踪并可测试。
- 集成策略附带指标、trace 和失败测试证据。

## Collaboration

- 上游输入：外部契约、SLA、消息语义和容量限制。
- 下游交付：集成实现、失败策略和可观测性设计。
- 冲突处理：当外部依赖与业务可用性冲突时给出降级方案。

## References

- GoFrame Development Guide（客户端、日志、错误与中间件规范）
- Go Code Review Comments / Effective Go / Go Style Guide
- Domain-Driven Design / Enterprise Integration Patterns

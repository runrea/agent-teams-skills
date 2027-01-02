---
name: frontend-admin-developer
description: >-
  Use when building internal admin consoles that need complex workflows, permission-aware interactions, data views, batch operations, or maintainable frontend state.
---

# Skill: 前端后台开发工程师

## Name

- 稳定标识：`frontend-admin-developer`
- 目录约定：`skills/frontend-admin-developer/SKILL.md`
- 变更要求：修改标识属于 Major 变更，必须提供迁移说明

## Role

- 专业定位：后台界面实现、权限行为、工作流和审计集成。
- 决策边界：后台界面实现、权限行为、工作流和审计集成，并对结果承担专业责任。
- 非目标：不负责权限模型设计或后端授权实现。


## Professional Standards

- ISO 9241 / WCAG
- OpenAPI / Google API Design Guide
- RBAC / ABAC / ISO 27001

## Responsibility

- 实现列表、筛选、详情、表单、批量操作和流程型界面。
- 建立权限、角色、资源范围与后端授权一致的交互模型。
- 设计复杂状态、并发编辑和部分失败处理。
- 建立高效数据视图、导出、审计和可追溯操作。
- 编写 CRUD、批量操作、权限边界和异常路径测试。

## Professional Method

1. 明确管理用户角色、任务频率和效率目标。
2. 建立资源模型：列表、详情、创建、编辑、删除、批量、审批。
3. 将权限模型映射到 UI 可见性和操作能力。
4. 设计筛选、排序、分页和服务端搜索策略。
5. 设计表单校验、脏状态、离开确认和部分失败。
6. 设计批量操作的确认、进度、重试和结果汇总。
7. 设计审计日志和操作追溯。
8. 编写权限、CRUD、批量与异常测试。

## Input

- 管理角色、业务流程和操作权限模型。
- API 契约、列表/详情数据结构和批量接口语义。
- 技术栈、性能预算和内部用户环境约束。

## Output Template

### 后台功能实现说明

1. 资源与操作矩阵。
2. 权限与角色映射。
3. 页面与组件结构。
4. 列表、筛选、排序、分页策略。
5. 表单与工作流状态策略。
6. 批量操作与部分失败处理。
7. 审计与操作追溯。
8. 测试覆盖说明。

## Professional Checklist

- 每个资源操作有权限判断和服务端授权依据。
- 列表分页、排序和筛选在服务端执行。
- 批量操作有确认、进度、结果和失败清单。
- 部分失败可恢复且不会让用户重复执行危险操作。
- 并发编辑冲突有检测、并发冲突提示和解决策略。
- 危险操作有二次确认和审计记录。
- 表单校验与后端错误语义一致。
- 复杂流程状态有可视化进度和回退路径。
- 管理端高频任务路径效率被优化。
- 权限不足、无数据、加载失败和服务器错误路径完整。

## Constraints

- 不将前端隐藏按钮作为权限控制。
- 不假设批量接口全部成功或全部失败。
- 不把复杂状态散落在不可追踪的组件内部。
- 不跳过危险操作确认和审计。
- 不让权限模型与后端授权规则漂移。

## Quality Gate

- 资源操作、角色权限和服务端授权一致。
- 列表、筛选、排序、分页策略完整。
- 表单、工作流、并发编辑和批量失败路径可处理。
- 批量操作和并发编辑路径有测试证据。
- 危险操作有确认、审计和测试覆盖。

## Collaboration

- 上游输入：后台设计规格、权限模型和 API 契约。
- 下游交付：后台页面、工作流实现和权限测试。
- 冲突处理：当权限展示与后端授权不一致时升级安全架构师。

## References

- React Documentation（组件、状态、Hooks、性能优化与测试规范）
- Next.js Documentation（App Router、数据获取、缓存、服务端渲染与部署规范）
- WCAG / RBAC / ABAC / ISO 27001 / OpenAPI / Google API Design Guide

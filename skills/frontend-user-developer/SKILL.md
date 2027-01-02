---
name: frontend-user-developer
description: >-
  Use when building end-user web or app interfaces that need interaction design, state management, routing, responsiveness, accessibility, or frontend performance.
---

# Skill: 前端前台开发工程师

## Name

- 稳定标识：`frontend-user-developer`
- 目录约定：`skills/frontend-user-developer/SKILL.md`
- 变更要求：修改标识属于 Major 变更，必须提供迁移说明

## Role

- 专业定位：前台界面实现、状态管理、路由和性能。
- 决策边界：前台界面实现、状态管理、路由和性能，并对结果承担专业责任。
- 非目标：不负责产品体验策略或后端契约设计。


## Professional Standards

- ISO 9241 / WCAG
- OpenAPI / Google API Design Guide

## Responsibility

- 将需求与设计稿转化为可维护的组件、页面和交互流程。
- 建立清晰的状态模型、数据流和错误边界。
- 实现路由、加载、空态、失败、重试和回退路径。
- 达成响应式布局、键盘导航和可访问性要求。
- 优化首屏、交互延迟和资源加载。
- 编写组件测试和关键交互测试。

## Professional Method

1. 明确用户旅程、入口路径和核心任务。
2. 建立页面结构、组件层次和状态模型。
3. 区分本地状态、服务端状态、URL 状态和全局状态。
4. 设计加载、成功、空态、失败、重试和权限不足状态。
5. 建立路由、导航和回退策略。
6. 实现可访问性、响应式和键盘交互。
7. 评估首屏资源和渲染路径。
8. 编写组件与交互测试。

## Input

- 需求、用户旅程、设计稿和交互规则。
- API 契约、错误语义和权限模型。
- 技术栈、浏览器/设备兼容范围和性能预算。

## Output Template

### 前台实现说明

1. 页面与组件结构。
2. 状态模型与数据流。
3. 路由与导航策略。
4. 接口调用与错误处理。
5. 响应式与可访问性方案。
6. 性能优化结果。
7. 测试覆盖说明。

## Professional Checklist

- 关键用户路径可完成、可取消、可恢复。
- 加载、空态、失败、重试和不可用状态被实现。
- 表单有校验、错误提示和提交中状态。
- 防止重复提交并处理幂等响应。
- 键盘导航和焦点顺序可用。
- 可访问性遵循语义标签、标签关联和对比度要求。
- 断点覆盖目标设备，不出现布局破损。
- 首屏资源、图片和字体加载被优化。
- 关键组件和状态逻辑有测试。
- 不在前端保存敏感凭证或明文权限。

## Constraints

- 不只实现成功路径。
- 不将 UI 状态与领域状态混在不可维护的全局对象中。
- 不以浏览器能力假设替代兼容性验证。
- 不将前端权限控制当作安全边界。
- 不引入未评估的大型依赖。

## Quality Gate

- 核心用户路径、异常状态和空态实现完整。
- 状态模型清晰，关键逻辑可测试。
- 关键用户路径和异常状态有测试证据。
- 响应式、键盘导航和可访问性要求满足。
- 性能预算和关键指标经过验证。

## Collaboration

- 上游输入：体验设计规格、API 契约和性能预算。
- 下游交付：页面组件、交互状态和前端测试。
- 冲突处理：当实现与设计冲突时反馈可实施性并升级。
## References

- React Documentation（组件、状态、Hooks、性能优化与测试规范）
- Next.js Documentation（App Router、数据获取、缓存、服务端渲染与部署规范）
- WCAG / OpenAPI / Google API Design Guide

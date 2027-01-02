# agent-teams-skills

当前版本：0.3.0

## 项目定位

面向全球顶级技术架构师与资深软件工程师的“专业角色技能包”。它不是固定流水线，而是一组可自由组合的专家级协作技能。

## 核心思想

- **专家技能而非固定流程**：每个 skill 承载一个成熟专业角色，具备独立职责、边界和输出规范。
- **模型自主编排**：AI 根据任务目标、上下文和风险，动态决定调用顺序、组合方式和迭代深度。
- **全程必须使用团队技能**：从需求理解到设计、开发、测试、评审、交付，任一时刻至少有一个团队 skill 发挥作用。
- **自由组合，不锁死路径**：技能通过“输入—输出契约”协作，而不是通过预设流程串联。
- **专业补充模型能力**：模型负责推理与创造性组合，skill 提供行业最佳实践、质量控制和专业判断。

## 快速开始

1. 克隆或下载本仓库。
2. 按目标 Agent 阅读 [INSTALL.md](INSTALL.md)，选择 Codex CLI、Claude Code 或 OpenCode 的安装方式。
3. 从仓库根目录运行：

```powershell
python scripts/validate_skills.py
```

4. 确认命令成功退出，并记录输出中的当前生产技能数量。
5. 按 [Agent 兼容冒烟测试](docs/13-Agent兼容冒烟测试.md) 验证技能可发现和可调用；Claude Code 未真实测试前不得标记通过。

## 文档索引

| 文档 | 说明 |
| --- | --- |
| [需求分析文档](docs/01-需求分析文档.md) | 原始诉求解析、目标、场景、约束与风险 |
| [需求规格说明书](docs/02-需求规格说明书.md) | 可验证的功能、非功能需求与验收标准 |
| [团队技能包设计解决方案](docs/03-团队技能包设计解决方案.md) | 角色矩阵、协作机制、质量门禁与落地路线 |
| [团队契约](docs/05-团队契约.md) | 技能接入标准、最低门禁、冲突裁决与版本策略 |
| [技能调用记录规范](docs/06-技能调用记录.md) | 技能参与可观测性与追溯记录格式 |
| [契约合规检查清单](docs/08-契约合规检查清单.md) | 技能契约、调用记录和交付有效性检查标准 |
| [编排示例](docs/09-编排示例.md) | 链式与并行自由组合的参考案例 |
| [Agent Skill 兼容指南](docs/10-Agent技能兼容指南.md) | Codex / Claude Code / OpenCode 的通用格式、部署路径与契约字段 |
| [后端团队拆分方案](docs/11-后端团队拆分方案.md) | 后端专业子团队职责边界与组合策略 |
| [Agent 兼容冒烟测试](docs/13-Agent兼容冒烟测试.md) | Codex / Claude Code / OpenCode 安装与调用验证清单 |
| [前端团队拆分方案](docs/17-前端团队拆分方案.md) | 前端设计/开发角色边界与协作契约 |
| [技能关系图谱](docs/20-技能关系图谱.md) | 技能协作关系、典型组合与自由编排规则 |
| [专业质量自动化评分报告](docs/21-专业质量自动化评分报告.md) | 自动评分模型、结果与维护规则 |
| [技能路径推荐与语义评分](docs/24-技能路径推荐与语义评分.md) | 自动推荐路径、语义质量模型与结果 |
| [技能语义推荐与动态语义评分](docs/26-技能语义推荐与动态语义评分.md) | TF-IDF 语义推荐与动态语义评分模型 |
| [项目权威文档模板](skills/documentation-engineer/templates/project-document-templates.md) | 必交文档清单、ADR、需求、架构、数据库设计、API、测试、运维和发布模板 |
| [行业标准库与专业语义评分](docs/29-行业标准库与专业语义评分.md) | 16 个行业标准领域、术语库与评分接入 |

## 使用原则

1. 先明确任务目标与上下文。
2. 由模型判断当前最合适的专家 skill。
3. 每个 skill 必须按自己的职责输出专业结论。
4. 允许多个 skill 并行或递归参与同一阶段。
5. 交付物必须能追溯到需求、设计决策和验证结果。













## 项目运营

- [Installation Guide](INSTALL.md): install the skill package for Codex CLI, Claude Code, or OpenCode.
- [Contributing Guide](CONTRIBUTING.md): add or modify professional roles safely.
- [Changelog](CHANGELOG.md): version history and change policy.
















# Agent Skill 兼容指南

## 支持的 Agent

本技能包采用通用的“目录 + `SKILL.md` + YAML frontmatter”结构：

```text
skills/
  skill-id/
    SKILL.md
```

每个 `SKILL.md` 以如下内容开头：

```yaml
---
name: skill-id
description: >-
  Use when <professional trigger condition>.
---
```

## 兼容性

| Agent | 兼容性 | 说明 |
| --- | --- | --- |
| Codex CLI | 兼容 | 将技能目录放入 Codex 技能根目录；使用 frontmatter 的 name 和 description |
| Claude Code | 兼容 | Claude 技能包通常采用相同的 `SKILL.md` 加 frontmatter 结构 |
| OpenCode | 兼容 | 保持目录结构和 frontmatter；使用工具的技能或插件安装路径 |

## 重要说明

不同 Agent 产品的技能配置根目录可能不同。技能包本身可移植，但安装路径取决于具体工具：

- 不要假设存在唯一固定运行路径。
- 保持技能 ID 稳定。
- 保持描述简洁且有触发意义。
- 保持正文契约字段标题稳定。

## 部署规则

1. 将 `skills/*` 复制或链接到 Agent 配置的技能目录。
2. 部署时排除 `_template`。
3. 验证 Agent 能识别技能名称。
4. 每个技能只承担一个专业职责。

## 正文契约

Frontmatter 负责 Agent 发现技能。正文继续保留团队契约：

- Role
- Professional Standards
- Responsibility
- Professional Method
- Input
- Output Template
- Professional Checklist
- Constraints
- Quality Gate
- Collaboration
- References


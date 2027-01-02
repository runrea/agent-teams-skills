# Agent 兼容冒烟测试

## 目标

本清单用于在公开发布前验证技能包在真实 Agent 环境中的可发现性。结构兼容不能替代安装验证。

## 通用准备

1. 所有测试使用同一项目版本。
2. 每个工具使用当前稳定版本。
3. 记录 Agent 版本、技能安装路径和识别到的技能名称。
4. 每次测试都使用全新会话。

## Codex CLI

### 安装

- 将每个技能目录复制或链接到 Codex 技能配置根目录。
- 排除 `skills/_template`。
- 确认 Agent 能识别技能 ID。

### 检查项

```text
1. 列出已安装技能。
2. 确认全部生产技能 ID 均出现，数量以 `python scripts/validate_skills.py` 的当前输出为准。
3. 提出一个需求问题，预期选择 requirements-analyst。
4. 提出一个 API 设计问题，预期选择 backend-api-engineer。
5. 提出一个安全问题，预期选择 security-architect。
```

## Claude Code

### 安装

按官方 Claude Code Skills 规范选择位置：

- 个人技能：`~/.claude/skills/<skill-id>/SKILL.md`
- 项目技能：项目根目录 `.claude/skills/<skill-id>/SKILL.md`
- 企业技能：企业托管设置目录中的 `.claude/skills/<skill-id>/SKILL.md`

将完整技能目录复制到所选位置的 `skills/` 下，排除 `skills/_template`。不要只复制 `SKILL.md`。

### 检查项

```text
1. 列出可用技能。
2. 输入 `/skills` 查看已安装技能。
3. 确认全部生产技能 ID 均出现，数量以 `python scripts/validate_skills.py` 的当前输出为准。
4. 提出一个 API 设计问题，预期选择 backend-api-engineer。
5. 提出一个前台界面问题，预期选择 frontend-user-developer。
6. 提出一个并发问题，预期选择 backend-concurrency-engineer。
```

## OpenCode

### 安装

- 将每个技能目录复制或链接到 OpenCode 技能或插件配置根目录。
- 排除 `skills/_template`。
- 按当前 OpenCode 技能安装说明操作。

### 检查项

```text
1. 列出已安装技能。
2. 确认全部生产技能 ID 均出现，数量以 `python scripts/validate_skills.py` 的当前输出为准。
3. 提出一个领域建模问题，预期选择 backend-domain-engineer。
4. 提出一个集成问题，预期选择 backend-integration-engineer。
5. 提出一个数据访问问题，预期选择 backend-data-access-engineer。
```

## 通过标准

- 全部生产技能 ID 可见。
- 每个技能可调用。
- 至少一个工具专属调用测试能选中预期专业角色。
- 发现阶段或调用阶段无运行时错误。
- 所有偏差都记录 Agent 版本和复现步骤。

## 结果记录

```yaml
- agent: codex-cli
  version: <agent-version>
  install_path: <path>
  skills_visible: <visible-count>/<production-skill-count>
  invocation_tests: pass
  notes: <none or deviation>
- agent: claude-code
  version: <agent-version>
  install_path: <path>
  skills_visible: <visible-count>/<production-skill-count>
  invocation_tests: pass
  notes: <none or deviation>
- agent: opencode
  version: <agent-version>
  install_path: <path>
  skills_visible: <visible-count>/<production-skill-count>
  invocation_tests: pass
  notes: <none or deviation>
```


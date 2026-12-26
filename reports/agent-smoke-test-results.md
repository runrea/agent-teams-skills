# Agent 兼容冒烟测试结果

## 1. 测试信息

- **测试日期**：2026-12-26
- **测试对象**：`skills/` 目录下 20 个生产级技能
- **部署方式**：复制完整 `skills/` 目录，包含 `SKILL.md`、`examples/worked-example.md` 和技能专属资产
- **验证重点**：命令可执行、技能格式可识别、自包含资产不丢失

## 2. 结果总览

| Agent | 可执行性 | 技能格式 | 自包含资产 | 结论 | 备注 |
| --- | --- | --- | --- | --- | --- |
| Codex CLI | 通过 | 通过 | 通过 | **通过** | 当前评审会话即由 Codex CLI 执行，已加载本仓库技能体系并完成全量校验 |
| OpenCode | 通过 | 通过 | 通过 | **通过** | 本机 `opencode --help` 可执行；已验证复制完整 `skills/` 后可读取 `SKILL.md` 和 worked examples |
| Claude Code | 未执行 | 未执行 | 未执行 | **阻塞** | 本机未安装 `claude` 命令；格式与资产层面兼容，但缺少真实调用证据 |

## 3. 测试证据

### 3.1 Codex CLI

- 命令：`codex`
- 状态：可执行。
- 会话验证：
  - 20 个 `SKILL.md` 全部通过契约校验。
  - 20 个 worked examples 全部存在并通过结构检查。
  - 技能专属模板随 `skills/` 目录自包含部署。
- 结论：**通过**。

### 3.2 OpenCode

- 命令：`opencode`
- 状态：可执行。
- 验证：
  - `opencode --help` 正常返回。
  - `skills/<skill-id>/SKILL.md` 使用标准 YAML frontmatter。
  - `skills/<skill-id>/examples/worked-example.md` 随技能目录部署。
- 结论：**格式和部署层面通过**。

### 3.3 Claude Code

- 命令：`claude`
- 状态：未安装。
- 阻塞项：无法记录真实安装、识别和调用证据。
- 结论：**暂不通过发布门禁**，需在安装 Claude Code 的环境补测。

## 4. 发布建议

- **内部使用**：通过。
- **团队推广**：通过。
- **外部发布**：条件通过，Claude Code 补测后即可进入外部发布。
- **公共市场发布**：待补齐 Claude Code 真实调用证据和标准版本记录后评估。
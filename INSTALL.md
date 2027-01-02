# 安装指南

当前版本：0.3.0

## 包结构

```text
skills/
  backend-api-engineer/
    SKILL.md
  backend-domain-engineer/
    SKILL.md
  documentation-engineer/
    SKILL.md
    templates/
      project-document-templates.md
  ...
```

每个生产角色都是一个独立目录。技能专属资产放在对应技能目录内，复制技能目录时会一并部署。

## 安装到 Codex CLI

1. 找到你的 Codex 技能配置目录。
2. 将生产技能目录复制到该目录：

```powershell
Copy-Item -Recurse skills/* <codex-skills-root>/
```

3. 如复制了 `_template`，请从目标目录移除：

```powershell
Remove-Item -Recurse -Force <codex-skills-root>/_template
```

4. 技能专属资产会随技能目录一起复制。
5. 确认 Agent 能识别全部生产技能 ID，数量以 `python scripts/validate_skills.py` 的当前输出为准。

### 在 Codex CLI 中强制使用团队技能

仅复制技能目录只能让 Agent 发现技能，不能保证全程使用。需要把本仓库根目录的 `AGENTS.md` 策略安装到 Codex 的全局指令文件：

```powershell
Add-Content -LiteralPath $env:USERPROFILE\.codex\AGENTS.md -Value (Get-Content -Raw AGENTS.md)
```

安装后新任务将遵守以下强制规则：

- 每个有意义阶段至少使用一个团队技能。
- 技能编排保持自由，不预设固定流水线。
- 需求/方案阶段至少一个需求或架构技能，实现阶段至少一个对应开发技能，交付前至少一个质量/测试/文档/DevOps 技能。
- 回答开头报告实际使用的技能链。
- 禁止以“模型能力足够”为由跳过团队技能。

## 安装到 Claude Code

Claude Code 使用 `.claude/skills/<skill-id>/SKILL.md` 结构。个人技能适用于所有本地项目，项目技能仅适用于当前仓库：

- 个人技能目录：`~/.claude/skills`
- 项目技能目录：`<project>/.claude/skills`

个人安装：

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills"
Copy-Item -Recurse skills/* "$env:USERPROFILE\.claude\skills\"
Remove-Item -Recurse -Force "$env:USERPROFILE\.claude\skills\_template" -ErrorAction SilentlyContinue
```

项目安装：

```powershell
New-Item -ItemType Directory -Force .claude\skills
Copy-Item -Recurse skills/* .claude\skills\
Remove-Item -Recurse -Force .claude\skills\_template -ErrorAction SilentlyContinue
```

技能专属资产会随技能目录一起复制。不要只复制 `SKILL.md`。

### 验证 Claude Code

1. 启动新的 Claude Code 会话。
2. 在提示符中输入 `/skills`，确认生产技能 ID 均出现，数量以 `python scripts/validate_skills.py` 的当前输出为准。
3. 提出 API 设计、前台界面和并发问题，确认能按预期调用 `backend-api-engineer`、`frontend-user-developer` 和 `backend-concurrency-engineer`。
4. 记录 Claude Code 版本、安装路径和 `/skills` 可见数量。未完成真实验证时，不得在发布文档中标注 Claude Code 通过。

## 安装到 OpenCode

OpenCode 原生支持目录式 `SKILL.md` 技能，并自动扫描全局和项目两个位置。

### 方式一：全局部署

适用于让当前用户的所有项目都可以使用团队技能。

1. 创建全局技能目录（Linux/macOS）：

```bash
mkdir -p ~/.config/opencode/skills
```

2. 创建全局技能目录（Windows PowerShell）：

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.config\opencode\skills"
```

3. 复制技能目录（Linux/macOS）：

```bash
cp -R skills/* ~/.config/opencode/skills/
rm -rf ~/.config/opencode/skills/_template
```

4. 复制技能目录（Windows PowerShell）：

```powershell
Copy-Item -Recurse skills/* "$env:USERPROFILE\.config\opencode\skills\"
Remove-Item -Recurse -Force "$env:USERPROFILE\.config\opencode\skills\_template" -ErrorAction SilentlyContinue
```

### 方式二：项目部署

适用于只让某个项目使用团队技能。在项目根目录执行：

```bash
mkdir -p .opencode/skills
cp -R /path/to/agent-teams-skills/skills/* .opencode/skills/
rm -rf .opencode/skills/_template
```

Windows PowerShell：

```powershell
New-Item -ItemType Directory -Force .opencode\skills
Copy-Item -Recurse /path/to/agent-teams-skills/skills/* .opencode\skills\
Remove-Item -Recurse -Force .opencode\skills\_template -ErrorAction SilentlyContinue
```

### 方式三：源码目录直连

如果不想复制文件，也可以在 `opencode.json` 或 `opencode.jsonc` 中指向本仓库的 `skills` 目录：

```json
{
  "$schema": "https://opencode.ai/config.json",
  "skills": [
    "/absolute/path/to/agent-teams-skills/skills"
  ]
}
```

Windows 示例：

```json
{
  "$schema": "https://opencode.ai/config.json",
  "skills": [
    "E:/javaproject/my/2026/skill/agent-teams-skills/skills"
  ]
}
```

相对路径会从 OpenCode 当前工作目录解析，而不是从配置文件位置解析。

### 在 OpenCode 中强制使用团队技能

和 Codex 一样，仅部署技能只解决可发现性。要强制全程使用，需要部署本仓库根目录的 `AGENTS.md`：

```bash
mkdir -p ~/.config/opencode
cp AGENTS.md ~/.config/opencode/AGENTS.md
```

Windows PowerShell：

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.config\opencode"
Copy-Item AGENTS.md "$env:USERPROFILE\.config\opencode\AGENTS.md"
```

如果只想在某个项目中生效，把 `AGENTS.md` 放到该项目根目录，或写入项目 `.opencode/AGENTS.md`：

```bash
mkdir -p .opencode
cp /path/to/agent-teams-skills/AGENTS.md .opencode/AGENTS.md
```

### 验证

1. 启动新的 OpenCode 会话。
2. 询问“列出当前可用技能”，确认生产技能 ID 均出现，数量以 `python scripts/validate_skills.py` 的当前输出为准。
3. 提出领域建模问题，预期选择 `backend-domain-engineer`。
4. 提出集成问题，预期选择 `backend-integration-engineer`。
5. 检查回答开头是否报告团队技能链。

## 源码方式使用

对源码型项目，可将本仓库作为依赖，然后将所需技能目录复制或链接到 Agent 配置目录。不要只复制 `SKILL.md`，必须复制整个技能目录，以保留技能专属模板和资产。

## 验证

安装后运行：

```powershell
python scripts/validate_skills.py
```

预期结果：命令成功退出，并输出 `Skill package validation passed: <当前生产技能数量> skills`。

然后执行 `docs/13-Agent兼容冒烟测试.md` 中的冒烟测试清单。

## 升级

1. 备份当前技能目录。
2. 替换发生变更的技能目录。
3. 运行校验脚本。
4. 阅读变更日志，确认是否存在破坏性变更。
5. 在生产使用前执行冒烟测试清单。

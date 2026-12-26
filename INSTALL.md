# 安装指南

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
5. 确认 Agent 能识别全部 20 个生产技能 ID。

## 安装到 Claude Code

1. 找到你的 Claude Code 技能或插件配置目录。
2. 将生产技能目录复制到该目录：

```powershell
Copy-Item -Recurse skills/* <claude-skills-root>/
```

3. 技能专属资产会随技能目录一起复制。
4. 从目标目录移除 `_template`。
5. 确认 Agent 能识别全部 20 个生产技能 ID。

## 安装到 OpenCode

1. 找到你的 OpenCode 技能或插件配置目录。
2. 将生产技能目录复制到该目录：

```powershell
Copy-Item -Recurse skills/* <opencode-skills-root>/
```

3. 技能专属资产会随技能目录一起复制。
4. 从目标目录移除 `_template`。
5. 确认 Agent 能识别全部 20 个生产技能 ID。

## 源码方式使用

对源码型项目，可将本仓库作为依赖，然后将所需技能目录复制或链接到 Agent 配置目录。不要只复制 `SKILL.md`，必须复制整个技能目录，以保留技能专属模板和资产。

## 验证

安装后运行：

```powershell
python scripts/validate_skills.py
```

预期结果：

```text
Skill package validation passed: 20 skills
```

然后执行 `docs/13-Agent兼容冒烟测试.md` 中的冒烟测试清单。

## 升级

1. 备份当前技能目录。
2. 替换发生变更的技能目录。
3. 运行校验脚本。
4. 阅读变更日志，确认是否存在破坏性变更。
5. 在生产使用前执行冒烟测试清单。

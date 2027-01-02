# 贡献指南

## 新增角色流程

新增专业角色前，必须完成以下步骤：

1. 证明该职责不与既有技能重叠。
2. 定义稳定的小写技能 ID。
3. 定义角色边界、专业方法、输入、输出模板、专业检查表、约束、质量门禁和协作接口。
4. 将角色加入 `skills/README.md`。
5. 在角色矩阵中引用稳定 ID。
6. 如适用，将角色加入至少一个编排示例。
7. 运行 `python scripts/validate_skills.py`。

## 契约要求

每个生产技能必须包含：

- YAML frontmatter，含 `name` 和 `description`。
- 以 `Use when` 开头的描述。
- `## Name`
- `## Role`
- `## Professional Standards`
- `## Responsibility`
- `## Professional Method`
- `## Input`
- `## Output Template`
- `## Professional Checklist`
- `## Constraints`
- `## Quality Gate`
- `## Collaboration`
- `## References`

`Professional Standards` 记录技能必须遵循的专业依据；`References` 记录引用来源。两者必须一致，不得把同一标准拆成不同定义。

## 变更规则

- 不得在无变更记录的情况下改变既有角色的职责含义。
- 不得在只更新一个技能的情况下，将职责从一个角色转移到另一个角色。
- 不得在未说明替代方案或迁移方式的情况下移除生产角色。
- Minor 和 Patch 版本必须保持技能 ID 稳定。

## 验证

按变更类型运行对应验证命令：

| 变更类型 | 验证命令 |
| --- | --- |
| 新增或修改生产技能、`AGENTS.md`、团队契约 | `python scripts/validate_skills.py` |
| 新增技能 | `python scripts/validate_skills.py`，再按 `docs/13-Agent兼容冒烟测试.md` 执行受影响 Agent 冒烟测试 |
| 修改发布或兼容性文档 | `python scripts/validate_skills.py`，并核对安装、验证和结论描述一致 |
| 修改 Claude Code 相关发布说明 | `python scripts/validate_skills.py`；真实安装、`/skills` 识别和调用测试完成后才能标注通过 |

基础校验命令：

```powershell
python scripts/validate_skills.py
```

所有变更必须通过校验后才能合并。

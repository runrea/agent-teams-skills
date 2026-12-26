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
- `## Responsibility`
- `## Professional Method`
- `## Input`
- `## Output Template`
- `## Professional Checklist`
- `## Constraints`
- `## Quality Gate`
- `## Collaboration`

## 变更规则

- 不得在无变更记录的情况下改变既有角色的职责含义。
- 不得在只更新一个技能的情况下，将职责从一个角色转移到另一个角色。
- 不得在未说明替代方案或迁移方式的情况下移除生产角色。
- Minor 和 Patch 版本必须保持技能 ID 稳定。

## 验证

提交前运行：

```powershell
python scripts/validate_skills.py
```

所有变更必须通过校验后才能合并。

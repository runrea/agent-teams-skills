# 变更日志

本项目所有重要变更均记录在本文件中。

## [未发布]

### 变更

- 修复 10 个技能的证据性质量门禁表述，使全部生产技能专业评分达到 100。
- 补全 `0.3.0` 正式版本记录，明确新增产品发现技能和技能数量扩展。

## [0.3.0] - 2027-01-02

### 新增

- 新增 `market-researcher`、`solution-researcher` 和 `product-manager` 三个产品发现技能。
- 团队技能数量从 20 个扩展到 23 个，并同步图谱、行业标准、推荐意图和机器可读数据。

### 最佳实践加固

- 需求规格升级到 v2.0，补齐 0.3.0 能力基线、可测验收标准和开放问题决策记录。
- 统一契约文档与校验器口径，补齐 `Professional Standards` 和 `References`。
- 生成器默认只读并新增 `--check`，`validate_schemas` 校验生成数据与技能目录一致。
- CI 最小权限、双平台矩阵、临时冒烟产物和核心脚本覆盖率门禁上线。
- 维护脚本默认只读，新增 `--apply` 显式写入模式。


## [0.2.0] - 2027-01-02

### 新增

- 技能契约新增 `References` 必填章节，技术栈技能补充 GoFrame、Go 和 OpenAPI 等权威参考。
- 新增 Python 验证依赖清单和回归测试，锁定 `jsonschema` 与 `pytest` 版本。
- 语义推荐器增加意图识别加权，图谱只按被选技能向协作下游单向扩展，减少无关角色混入。
- GitHub Actions 使用 commit SHA 固定 `actions/checkout` 和 `actions/setup-python`，并接入 Python 3.12 与推荐回归测试。
- 推荐器意图词表、技能映射、互斥规则和查询别名外置为 `schemas/recommendation-intents.json`，降低新增技能时的脚本改造成本。
- CI 冒烟断言改为解析 JSON 结果，不再依赖文本 `grep` 匹配；移除重复的 operations 意图词。
- README 与安装指南补充 0.2.0 版本标识，评分与图谱文档同步实际验证结果。

### 变更

- 语义推荐输出新增 `matched_intents`，置信度计算保留 TF-IDF 相似度口径并受意图覆盖度调节。
- 语义推荐互斥规则只应用于用户端与管理端冲突，允许后端接口与后台管理角色组合；置信度改为只基于过滤后实际选中技能计算。
- 开发依赖清单固定 pytest 及其传递依赖版本，保证 CI 环境可复现。
- 行业标准校验新增版本与权威链接检查，标准库补充版本和 URL 元数据。

## [0.1.0] - 2026-12-26

### 新增

- 初始专业团队技能包，包含 20 个生产技能。
- 统一 `SKILL.md` 契约，包含 YAML frontmatter 和触发式描述。
- 每个技能均包含专业方法、输入、输出模板、专业检查表、约束、质量门禁和协作接口。
- 后端专业团队：
  - `backend-api-engineer`
  - `backend-domain-engineer`
  - `backend-data-access-engineer`
  - `backend-integration-engineer`
  - `backend-concurrency-engineer`
- 前端设计团队：
  - `frontend-user-designer`
  - `frontend-admin-designer`
- 前端开发团队：
  - `frontend-user-developer`
  - `frontend-admin-developer`
- 架构、需求、质量、运维和文档角色。
- 团队契约、最低质量门禁、冲突裁决、失败处理和版本策略。
- 技能调用记录格式。
- 契约合规检查清单。
- 覆盖全部 20 个技能的编排示例。
- Codex CLI、Claude Code 和 OpenCode 的 Agent 兼容指南。
- Agent 兼容冒烟测试清单。
- 自动化技能校验脚本。
- GitHub Actions 校验流水线。
- 安装指南、贡献指南和变更日志。
- 技能契约 JSON Schema 和技能图谱 JSON Schema。
- 技能关系图谱数据与说明文档。
- 专业质量自动化评分脚本和基线报告。
- Schema、图谱和评分校验接入 CI。
- 补强 Name、Role、Quality Gate、Collaboration 等短章节。
- 新增机器可读技能数据生成脚本和 `schemas/skills.generated.json`。
- 机器可读技能数据生成与 Schema 校验接入 CI。
- 新增零外部依赖技能路径推荐脚本。
- 新增语义专业质量评分脚本。
- 推荐器冒烟测试和语义评分接入 CI。
- 新增 TF-IDF 语义路径推荐脚本。
- 语义评分支持从技能图谱动态吸收领域词汇。
- 升级 documentation-engineer 为文档体系架构、必交文档治理和权威模板体系。
- 新增项目权威文档模板：ADR、需求、架构、数据库设计、API、测试、运维和发布。
- 文档模板移入 documentation-engineer 技能目录，确保复制 skills 目录时不遗漏技能资产。
- 安装指南明确必须复制完整技能目录，而不能只复制 SKILL.md。
- 契约校验新增技能资产检查。
- 新增行业标准库，覆盖 16 个领域、20 个技能和 179 个术语。
- 新增行业标准校验脚本并接入 CI。
- 语义评分展示行业标准来源。
- 将数据库设计文档升级为必交文档，由数据架构师负责并纳入文档质量门禁。

### 变更

- `code-reviewer` 增加安全性、正确性、架构破坏性变更、测试覆盖、可维护性五层评审策略，并要求问题条目标注评审层。
- `system-architect` 增加质量属性驱动的架构决策方法、可度量目标和质量属性决策矩阵。
- `test-architect` 增加风险优先、缺陷根因、历史回归、分层测试选择和不稳定测试治理策略。

### 版本策略

- **Major**：契约或角色边界发生不兼容变更。
- **Minor**：向后兼容的新增技能或能力。
- **Patch**：措辞、示例或说明修正。









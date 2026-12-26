# Worked Example: 订单数据库设计

## Scenario

订单系统需要支持 5 年数据保留、5000 万订单量、高频用户订单列表查询和库存扣减审计。

## Constraints

- 金额必须精确计算。
- 订单号全局唯一。
- 用户手机号属于敏感数据。
- 库存扣减必须可追溯。
- 历史订单可归档但不可修改。

## Analysis

1. 核心实体：用户、订单、订单项、库存、库存流水。
2. 关系基数：用户 1:N 订单，订单 1:N 订单项，库存 1:N 库存流水。
3. 高频查询：用户按时间查订单、运营按状态查订单、订单号精确查询。
4. 并发写入：同一 SKU 扣减必须原子执行。
5. 敏感字段：手机号加密存储，查询需权限控制。

## Deliverable

### 数据库设计文档摘要

| 对象 | 关键字段 | 约束 | 索引 |
| --- | --- | --- | --- |
| users | id, mobile_encrypted | id 主键 | id |
| orders | id, order_no, user_id, status, total_amount, created_at | order_no 唯一；金额 > 0 | user_id, created_at; status, created_at; order_no |
| order_items | id, order_id, sku_id, qty, unit_price | qty > 0；价格 >= 0 | order_id; sku_id |
| stock | sku_id, available | available >= 0 | sku_id |
| stock_ledger | id, sku_id, delta, order_id, created_at | 流水不可修改 | sku_id, created_at |

### 关键 SQL

```sql
UPDATE stock
SET available = available - :qty
WHERE sku_id = :sku_id AND available >= :qty;
```

## Validation

1. 金额使用 `DECIMAL(18,4)`，禁止浮点。
2. `order_no` 唯一索引测试通过。
3. 用户订单列表查询执行计划命中 `user_id, created_at` 索引。
4. 1,000 并发扣减库存 1，成功订单不超过 1。
5. 手机号查询需授权并通过审计日志记录。

## Risks

- 大表索引膨胀：设置归档策略和索引容量监控。
- 枚举状态滥用字符串：使用受控状态表或应用层枚举校验。
- 流水被业务代码修改：数据库账号禁止 UPDATE/DELETE 库存流水表。

## Conclusion

数据模型满足业务不变量、查询路径、并发安全和隐私要求。迁移脚本必须提供回滚脚本和数据质量对账。


## Follow-up Actions

1. DBA 审核索引容量和归档策略。
2. 数据架构师补充历史数据归档流程。
3. 安全架构师审核手机号加密和访问策略。
4. 后端数据访问工程师完成迁移回滚演练。

## Review Record

| 日期 | 评审人 | 结论 | 备注 |
| --- | --- | --- | --- |
| 2026-12-26 | 数据架构师、DBA、安全架构师 | 通过 | 迁移需在预发演练 |


## Quality Attributes

- 完整性：核心实体、关系、约束和索引完整。
- 一致性：业务不变量与数据库约束一致。
- 隐私性：敏感字段有分类、授权和脱敏策略。
- 可运维性：迁移可回滚，数据质量可对账。

## Acceptance Checklist

- [ ] 实体、关系、基数和引用完整性规则完整。
- [ ] 高频查询均有索引和执行计划评估。
- [ ] 事务边界与业务不变量一致。
- [ ] 并发写入和幂等冲突策略明确。
- [ ] 敏感数据有分类、访问控制和脱敏。
- [ ] 迁移脚本和回滚脚本均演练通过。
- [ ] 数据质量验证和对账方案可执行。

## Ownership

- 方案负责人：数据架构师。
- 索引与迁移审核：DBA。
- 敏感数据审核：安全架构师。
- 查询性能验收：性能工程师。

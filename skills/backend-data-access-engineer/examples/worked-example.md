# Worked Example: 库存扣减数据访问实现

## Scenario

高并发下单需要扣减库存。当前实现先查询库存，再在应用层判断，最后更新，存在超卖风险。

## Constraints

- 库存不能小于 0。
- 扣减必须与订单创建在同一事务。
- 1,000 并发下不能出现超卖。
- 需要记录库存流水用于审计。

## Analysis

1. 查询后更新存在竞态。
2. 应使用数据库原子条件更新。
3. 扣减成功后写入库存流水。
4. 订单创建失败时事务回滚，库存同步回滚。
5. 超时和死锁需要有明确处理。

## Deliverable

### 数据访问设计

| 项目 | 设计 | 验证方式 |
| --- | --- | --- |
| 原子扣减 | 条件更新 available >= quantity | 1,000 并发无超卖 |
| 流水审计 | 每次扣减写入 stock_ledger | 流水与库存变化对账 |
| 事务边界 | 扣减、流水、订单创建同事务 | 回滚后状态一致 |
| 索引 | stock.sku_id 唯一索引 | 执行计划命中索引 |
| 迁移 | 先建表和索引，再启用写入 | 预发迁移和回滚演练 |

### 数据访问代码

```sql
UPDATE stock
SET available = available - :quantity
WHERE sku_id = :sku_id AND available >= :quantity;
```

```java
int rows = stockMapper.deduct(skuId, quantity);
if (rows == 0) {
    throw new InsufficientStockException(skuId);
}
stockLedgerRepository.append(skuId, -quantity, orderId);
```

### 迁移方案

1. 添加库存流水表。
2. 为 `stock.sku_id` 添加唯一索引。
3. 为 `stock_ledger(sku_id, created_at)` 添加索引。
4. 迁移脚本提供回滚脚本。

## Validation

1. 并发 1,000 请求扣减库存 1，成功订单 <= 1。
2. 库存不足时返回业务异常，不产生流水。
3. 事务回滚后库存和流水一致。
4. 慢 SQL 监控无预警。
5. 索引执行计划命中 `sku_id`。

## Risks

- 锁等待过长：控制事务范围和索引。
- 流水表膨胀：分区和归档。
- 迁移失败：预演回滚脚本。
- 数据库异常吞掉：必须记录并返回系统错误。

## Conclusion

原子条件更新解决超卖风险。数据访问实现必须配套流水审计、索引和并发测试。


## Follow-up Actions

1. 数据访问工程师完成迁移回滚演练。
2. DBA 审核索引和锁等待风险。
3. 性能工程师执行 1,000 并发压测。
4. 安全工程师审核数据库账号权限。

## Review Record

| 日期 | 评审人 | 结论 | 备注 |
| --- | --- | --- | --- |
| 2026-12-26 | 数据访问工程师、DBA | 通过 | 压测结果需归档 |


## Quality Attributes

- 事务性：订单创建、库存扣减和流水写入保持一致。
- 性能：核心查询必须命中索引，慢 SQL 为零。
- 审计：库存变化必须可追溯到订单。
- 可回滚：迁移脚本必须可执行回滚并验证数据。


## Acceptance Checklist

- [ ] 迁移脚本在预发执行成功。
- [ ] 回滚脚本在预发执行成功。
- [ ] 1,000 并发扣减无超卖。
- [ ] 订单失败后库存和流水回滚。
- [ ] 核心查询命中预期索引。
- [ ] 慢 SQL 清单为零或已有处理计划。
- [ ] 数据库账号禁止修改库存流水。


## Ownership

- 方案负责人：后端数据访问开发工程师。
- 迁移审核：DBA。
- 安全审核：安全架构师。
- 性能验收：性能工程师。

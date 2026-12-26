# Worked Example: 创建订单 API 契约

## Scenario

前台和后台都需要创建订单。调用方要求失败原因明确，重复提交不能产生重复订单。

## Constraints

- 请求必须幂等。
- 参数校验必须在服务端执行。
- 不暴露内部异常。
- 不兼容变更需要版本策略。
- 分页和排序规则必须明确。

## Analysis

1. 资源：orders。
2. 幂等：`Idempotency-Key` 由调用方生成，24 小时有效。
3. 错误分类：400 参数错误，409 业务规则失败，429 限流，500 系统错误。
4. 版本：当前 `/v1`，不兼容变更进入 `/v2`。
5. 安全：Bearer Token，服务端从认证上下文读取用户。

## Deliverable

### API 契约

```yaml
POST /v1/orders
headers:
  Authorization: Bearer <token>
  Idempotency-Key: <uuid>
request:
  sku_id: string
  quantity: integer
  address_id: string
responses:
  201:
    order_id: string
    status: created
  200:
    order_id: string
    status: duplicated
  400: invalid_parameter
  401: unauthorized
  403: forbidden
  409: insufficient_stock
  429: rate_limited
  500: internal_error
```

### 实现说明

| 项目 | 策略 |
| --- | --- |
| 用户身份 | 从 token 解析，禁止读取请求体 user_id |
| 数量校验 | 1 <= quantity <= 99 |
| 幂等 | 幂等键 + 用户维度唯一 |
| 分页 | page, page_size, sort, order |
| 变更记录 | 变更字段、影响面、调用方确认 |

## Validation

1. 正常创建返回 201。
2. 相同幂等键重复提交返回 200 和原订单。
3. quantity 为 0、100、非整数均返回 400。
4. 库存不足返回 409。
5. 未授权返回 401，越权返回 403。
6. 契约测试覆盖正常、异常、边界和重复提交。

## Risks

- 幂等键冲突：增加用户维度约束。
- 错误码漂移：契约测试进入 CI。
- 版本策略缺失：不兼容变更必须新版本。
- 内部异常泄漏：统一异常处理器。

## Conclusion

API 契约、错误语义、幂等和版本策略完整。发布前必须通过契约测试。


## Follow-up Actions

1. API 工程师将 OpenAPI 契约提交代码库。
2. 测试架构师将契约测试接入 CI。
3. 前端工程师确认错误码和分页语义。
4. 安全架构师复核认证和越权策略。

## Review Record

| 日期 | 评审人 | 结论 | 备注 |
| --- | --- | --- | --- |
| 2026-12-26 | API 工程师、前端代表、测试架构师 | 通过 | 契约漂移由 CI 阻断 |


## Quality Attributes

- 可观测：每次请求记录 trace_id、耗时、错误码。
- 可维护：错误码集中定义，禁止字符串散落。
- 可测试：契约测试覆盖全部对外接口。
- 可扩展：新增字段必须评估向后兼容性。


## Acceptance Checklist

- [ ] 请求字段、类型、范围和必填规则完整。
- [ ] 错误码覆盖客户端、服务端、权限、限流和业务失败。
- [ ] 相同幂等键重复提交返回原订单且不重复创建。
- [ ] 分页、排序和过滤规则有明确默认值。
- [ ] 不兼容变更进入新版本并记录影响面。
- [ ] 契约测试覆盖正常、异常、边界和重复提交。
- [ ] OpenAPI 契约与实现无漂移。

## Ownership

- 方案负责人：后端 API 开发工程师。
- 契约评审：系统架构师。
- 安全验收：安全架构师。
- 契约测试验收：测试架构师。

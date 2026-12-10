# 08 工具配置：AOCI / XERJ / MCP（科研工作区）

> 原则：**实测为准**。没有的工具写“不可用/待办”，不要伪造 PASS。

## 1 先盘点

- 当前会话可用 MCP servers / 工具列表（如 aoci、aoci-covenant、xerj、数据库等）；
- 工作区是否已有 `.mcp.json` / 用户级 MCP 配置；
- 是否已有 `.aoci/`、`aoci.txt` 等；
- 是否有代码检索（XERJ）服务可用。

把结果写进 `docs/workspace/TOOLING_STATUS.md`（没有就新建），格式：

```markdown
| 工具 | 状态 | 证据 | 待办 |
|---|---|---|---|
| AOCI | PASS/待办/不可用 | 根文件/sha/命令 | ... |
| XERJ | PASS/待办/不可用 | MCP 名称/测试查询 | ... |
| ... | ... | ... | ... |
```

## 2 AOCI

- 根资产：`aoci.txt`、`aoci.code.txt`、`aoci.meta.txt`、`.aoci/`；
- 新工作区按 `references/03_aoci_bootstrap.md` 走 Fresh Bootstrap；
- 旧库/旧索引**不直接当新库事实**；
- 维护由 `aoci-maintainer` 统一执行，其他角色不手写卷。

## 3 XERJ / 代码检索

- 如果存在 XERJ MCP：登记当前仓库、验证一次检索；
- 如果不存在：在 TOOLING_STATUS 标“不可用/待办”，并说明替代方案（grep/glob/代码索引脚本）；
- **不得**声称“已配置 XERJ”而没有实际调用证据。

## 4 其它 MCP / 数据库

- 数据库连接、代理服务等：只读验证连接；把凭据放在环境变量/.env，不写进文档；
- 没有的写待办，不阻塞团队初始化。

## 5 完成判据

- `TOOLING_STATUS.md` 存在且每项有状态/证据/待办；
- AOCI 有最小索引或明确的 bootstrap 计划；
- XERJ 有“可用+验证”或“不可用+替代方案”；
- 不出现无证据的“已配置/已通过”。

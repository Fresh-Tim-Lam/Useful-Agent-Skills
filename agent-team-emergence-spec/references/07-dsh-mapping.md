# 07 DSH Agent Teams 映射与可行性边界

> 本文件回答"这些机制在 DSH 里到底能不能跑"。只写工具**已有**能力与**明确缺口**；"需要约定"的项必须由项目自己补流程，不能假装是平台能力。
> 基座：通用团队运行规则见 `agent-team`；本文件只列涌现机制需要的工具能力与缺口。

## 1. 能力映射（按机制）

| 机制 | 需要的平台能力 | DSH 对应 | 支持度 | 备注 |
|---|---|---|---|---|
| M1 | 任务认领 CAS | `team_task_update action=claim` + `expected_revision` | 直接支持 | 认领冲突靠 CAS 报错；**需实测**：建任务时留 `unassigned_reason` 或先 release 才有可认领任务 |
| M1 | 写域隔离 | `team_task_create` 的 `write_scopes` | **仅告警** | 不是锁；重叠只给 warning |
| M1 | 跨域认领 | `domain` + `borrow` + `domain_fit` | 直接支持 | 跨域需三要素 justification |
| M1 | 心跳/TTL | 无 | **缺口** | 用事件日志 + Lead 扫描替代 |
| M2 | 任务与证据数据 | `team_task_list/get`、`team_snapshot` | 直接支持 | snapshot 输出可机器核对 |
| M2 | 轨迹（写文件/跑 gate/claim） | `team_trajectory` | 支持（需实测） | gate_run 的 claimed-vs-actual 是 G04 数据源 |
| M2 | 定时采集 | 无调度器 | **缺口** | 采集挂在 Lead 每轮工作后 |
| M3 | 共享介质 | 任务板描述/evidence、记忆卡、仓库文件 | 直接支持 | 痕迹用仓库内 JSONL 最稳 |
| M3 | 注入/检索 | 无自动注入 | **缺口** | 手工 top-K 注入 + 项目检索工具 |
| M4 | 评审任务 | 任意任务类型均可 | 直接支持 | 评审=普通任务 + verdict 证据 |
| M4 | 盲评 | 无内置 | **约定** | 构造 payload 时去署名 |
| M4 | 多评审员 quorum | 多个成员认领同一评审任务不便 | **约定** | 拆成多个评审任务，每个评审员一个 |
| M5 | 策略表/版本 | 仓库 YAML + git | 直接支持 | 回滚=git revert |
| M5 | 自动调参 | 无 | 明确不做 | 仅人工按预注册规则改表 |
| M6 | 分组与消息约束 | groups + `send_message` | 直接支持 | 同组 peer 直连，跨组经 Lead |
| M6 | 消息计量 | 轨迹的 tool_call 可能包含消息调用 | **需实测** | 不可用则 G11 = unsupported |

## 2. 常用工具速查

| 目的 | 工具 |
|---|---|
| 看/领/完成任务 | `team_task_list` / `team_task_get` / `team_task_update` |
| 建任务并声明写域/域/组 | `team_task_create` |
| 团队结构与状态 | `list_agents`、`wait_agent` |
| 审计快照（可机器核对） | `team_snapshot` |
| 轨迹与风险事件 | `team_trajectory`（tool_call / file_* / gate_run / claim / verify） |
| 记忆卡 | `team_memory_write`、spawn 时 `memory_cards` / `inherit` |
| 分组与配额 | `team_set_member_group`、`team_disband_group`、组内 `team_preflight` |
| 规则义务 | `team_preflight`、`team_protocol_list` |
| 模型/角色调整 | `team_set_model`（Pro 默认禁止，不要绕过） |
| 消息 | `send_message`（同组直连；跨组经 Lead；有 hop 与预算限制） |

## 3. 明确缺口（不要假设平台会替你做）

1. **无调度器**：没有 cron/定时触发。周期性动作（饿死扫描、注入刷新、指标计算）必须挂在 Lead 的每轮流程或等待超时后；需要定时语义时按 `agent-team` 的 manual-cadence 参考用"状态文件 + 手动节拍"补；
2. **无任务心跳与超时释放**：认领后没人做，平台不会自动回收；靠事件日志 + Lead stale 扫描；
3. **无自动指标采集**：轮数、token、消息数默认不落盘；必须自记事件日志（02 §6）；
4. **无自动上下文注入**：痕迹/记忆卡不会自动进上下文；注入是项目脚本或 Lead 的手工动作；
5. **无消息审计 API（待确认）**：轨迹可能只记录"调用了消息工具"而不含内容；能拿到计数就拿，拿不到则 G11 降 unsupported；
6. **无盲评机制**：去署名是流程约定，平台不保证；
7. **无并行墙钟保证**：多个 agent 是并发会话，不是并行线程；"同时做"可能排队，G08 比较时要考虑；
8. **无 git/CI 钩子集成**：门禁仍是项目自己的脚本；G04 依赖轨迹事件或项目日志；
9. **无长期个体记忆**：记忆卡是有界摘要，不是完整经验库；策略更新必须落文件，不靠"记住"；
10. **无自动淘汰**：`retire_teammate` 要求记忆卡与 Lead 裁决（fail-closed），不要指望"低分自动退役"。
11. **无 token/时长成本计量**：`list_agents` / `team_snapshot` / `team_trajectory` 都不返回 token 或逐任务时长；成本只能用"transcript 长度/工具调用数/周期时间"代理 ⇒ 成本类 fitness 只能 experimental；
12. **无重放、无强制随机化**：同一任务无法在相同初始条件下重跑，派发也不是随机变量 ⇒ **credit assignment 天然弱**；没有对照组时，"A 策略比 B 好"不可归因，所有策略更新结论只能 experimental；
13. **无语义质量真值、无独立性验证**：质量只能来自可执行门禁的真实退出码或人类验收；LLM 自评/互评只能是过程信号；不同组/不同会话不能证明评审判断独立（同模型自偏好、趋同无法排除）。

> **项目侧既有数据源**：若项目启用派发日志（如 `team/dispatch-log.jsonl`），可作为事件日志的补充。若项目启用团队插件，按其 `team/plugin-contract.json` 声明执行；缺失时按插件要求补齐即可，不影响本包机制运行。研究结论：**结构/过程/退出码/证据存在性**可 adopt；**语义质量/归因/成本**一律 experimental。

## 4. 可行性结论（按机制）

| 机制 | 结论 | 先决条件 |
|---|---|---|
| M1 自组织 | 可落地（约定 + Lead 扫描） | 任务板字段规范、事件日志 |
| M2 适应度 | 可落地（人工/脚本计算） | 事件日志、评审落盘、基线协议 |
| M3 痕迹 | 可落地（仓库内 JSONL + 手工注入） | schema、注入预算、检索工具 |
| M4 共识 | 可落地（评审任务 + 去署名） | quorum 表、检查单、审计抽样 |
| M5 策略更新 | 可落地（YAML + git + 实验日志） | 预注册纪律、单变量、回滚 |
| M6 拓扑 | 可落地（groups + 路由约定） | 组结构、跨组经 Lead、消息计量 |

**没有任何机制依赖"平台未来会加的功能"。** 若某机制的最小实现需要你写超出上述范围的自动化，说明它超出了本包范围，应按 `experimental` 处理并单独立项。

## 5. 最小落地伪代码（每轮 Lead 的固定动作）

```
1. list_agents → 谁在跑/停
2. team_task_list → 就绪、在飞、超时未认领（G07）、写域告警（G05）
3. 读 .chorus/metrics/events.jsonl 尾部 → 失联/心跳缺失
4. 处理例外：拆分/改域/指派/释放/升级
5. 若 active：按注入策略挑痕迹（M3）；构造评审 payload（M4）
6. 追加本轮事件；必要时 team_snapshot 留档
7. 每窗口（如 10 任务）计算 G 指标切片，写实验日志
```

不要求自动化，只要求**顺序固定、产物落盘**——这是把"涌现层"从口号变成可复核流程的最小条件。

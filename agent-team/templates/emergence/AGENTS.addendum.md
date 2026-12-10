# 团队契约追加段：涌现层（agent-team-emergence-spec）

> 用法：整段追加到项目 `AGENTS.md` 末尾。与既有团队契约（L0：三契约、验收阶梯、写域、证据、审计、记忆卡）冲突时**以 L0 为准**；本段只新增"涌现层"规则与对 L0 的引用点，不复制 L0 规则。
> 默认状态：M2 采集默认开、其余机制默认关（M6 关闭时行为=hub）；启用必须走实验日志预注册 + 指标基线。
> 配置键约定：状态一律 `mechanisms.<id>.state`（`off|measure|shadow|active|frozen`），kill switch = 置 `off`；M5 另有 `apply_mode`，M6 另有 `preset`/`per_class`。
> **编号消歧**：本段 L0/L1/L2 是分层名；引用既有契约编号时写「验收 Lx」/「不变量 Lx」。

## 1. 分层与状态

- L0 可靠性：沿用本项目既有团队契约，不改写。
- L1 涌现：六个机制，每个都有状态机与 kill switch。
- L2 本项目参数：生态位、任务类、阈值、权重写在本段与 `metrics.yaml`。

## 2. 机制状态与开关

| 机制 | 状态 | 负责人 | kill switch |
|---|---|---|---|
| M1 自组织认领 | `off` | Lead | `mechanisms.organisms.state: off` |
| M2 群体适应度 | `measure` | 指标官 | `mechanisms.fitness.state: off`（采集停；`enforce` 另置 false） |
| M3 痕迹 stigmergy | `off` | 痕迹管理员 | `mechanisms.stigmergy.state: off` |
| M4 共识与互评 | `off` | 评审协调员 | `mechanisms.consensus.state: off` |
| M5 策略更新 | `off`（`apply_mode: suggest`） | Lead | `mechanisms.policy_update.state: off` |
| M6 通信拓扑 | `off`（`preset: hub`） | 拓扑官 | `mechanisms.topology.state: off`（行为回落 hub） |

状态只允许：`off → measure → shadow → active → frozen`（及回退）。**没有基线不得进 active。**

## 3. 生态位与自组织（M1，默认 off）

生态位 = 角色 × 领域 × 写域（写域沿用 L0 定义）：

| 生态位 | 角色 | 领域 | 写域前缀 | 在飞上限 |
|---|---|---|---|---|
| `{niche-1}` | `{role}` | `{domain}` | `{path/prefix}` | `{n}` |
| `{niche-2}` | `{role}` | `{domain}` | `{path/prefix}` | `{n}` |

- 认领唯一路径：读就绪任务 → 域匹配 → 写域不重叠 → CAS `claim`（revision 冲突就重读）→ 记录事件；
- **前提**：任务建时留 `unassigned_reason`（不指派）或先由 owner release，成员才有可认领任务；对已指派任务 `claim` 的 CAS 行为**需实测确认**；
- 跨域必须声明 borrow（为何非你不可 / 对 home 域影响 / 回归计划），完成时写 return_notes；
- 已认领任务超过 `{stale_sla}` 无事件心跳 ⇒ Lead 释放并留 warning 痕迹；
- 就绪任务超过 `{stale_sla}` 无人认领 ⇒ Lead 拆分/改域/指派；
- 局部自治：A0/A1 允许；A2/A3 为 experimental，扩域需 Lead + 人类确认。

## 4. 适应度口径（M2，默认只测不奖）

- 指标唯一定义在 `metrics.yaml`；新增/改口径先改字典并 +1 `metrics_version`；
- 只有 `stable` 指标可做门禁；`experimental` 只能观测；`unsupported` 只能人工抽样；
- 每个指标必须有：定义、公式/采集、数据源、owner、基线、反 gaming；
- 复合分 F 永不入门禁、永不排名个人；
- 事件日志：`.chorus/metrics/events.jsonl`，一行一个 JSON，追加不改写。

## 5. 痕迹纪律（M3，默认 off）

- 介质：`.chorus/traces/YYYY-MM.jsonl`（schema 见 `trace-entry.schema.json`）；
- 一条一主题、必须署名与给 scope/evidence；无证据的高置信结论无效；
- 追加不改写；纠错用新条目 + `supersedes`；旧条目保留；
- 可见性 `public|team|lead`；`lead` 级需理由；
- 默认 TTL 30 天；`constraint` 不衰减，只能被新 constraint 取代；
- 注入按 score 排序，单任务 ≤ `{max_entries}` 条且 ≤ `{max_bytes}` 字节，并记录被注入条目 id；
- "检索不到"不得当"不存在"（L0 纪律）。

## 6. 评审与共识（M4，默认 off）

| 风险 | 最少独立评审 | 盲评 | 额外 |
|---|---|---|---|
| R0 | 0 | 否 | 自查记录 |
| R1 | 1 | 是 | 检查单全项 |
| R2 | 2（不同上下文） | 是 | 争议 Lead 裁决 + 人类确认 |
| R3 | — | — | 走 L0 单向门 |

- 独立 = 彼此不看结论；同一评审员/同一 agent 只计 1 票（DSH 无法验证模型多样性，不把"不同模型"当硬门槛；跨组 + 去署名 + 独立书写是主要隔离手段）；
- 评审 payload 去除作者身份；verdict 先写后揭；
- 检查单：验收标准是否满足 / evidence 是否真实相关 / 是否越界 / gate 是否真跑 / 回归风险；
- 禁止自评、同一对成员互评 ≥3 次、评审前私下对齐；
- verdict：`approve / request-changes / block`；分歧升级：作者回应 → 换人复审 → Lead 裁决 → R2+ 人类确认。
- **M4 只替代 Lead 初验**；不替代验收阶梯（**验收 L0–L6**，尤其 L6 人验）与 R1 门禁亲跑。评审通过 ≠ 验收通过。

## 7. 通信拓扑（M6，默认 off / 行为=hub）

- 默认全部协调经 Lead，跨组消息必须经 Lead；
- 组内 peer 直连仅在实验任务类上启用，且须留痕；
- 消息预算：R1 ≤ `{n}` 条/任务；同一决定转述 ≤ 1 次；
- 升级路径：owner → 领域 owner → Lead → 人类；R2+ 才允许直接升级人类。

## 8. 策略更新（M5，默认 off）

- 策略槽表：`dispatch.owner / dispatch.topology / review.level / memory.cards / prompt.template / route.escalation`；
- 任何影响"谁做/怎么做/谁验收"的规则必须进策略表；口头规则视为漂移；
- 一次一个变量、预注册、固定窗口；样本不足保持现状；每窗口最多 1 次变更；
- 变更 = 改文件 + git commit（message 带 `experiment: EXP-xxx`）；回滚 = revert。

## 9. 回滚与 kill switch

1. 优先改配置值回 `off`（kill switch 一律 `mechanisms.<id>.state: off`，改完确认生效），不改代码、不删数据；
2. 污染（错误痕迹/错误评审被采纳）⇒ `frozen` + 逐条 supersede，不批量删除；
3. 回滚后写复盘：触发条件、影响、根因、是否重试；
4. 全局熔断：全部机制 `off`，回到 L0 责任模型。

## 10. 审计与复盘节奏

- 每窗口（建议 10 个任务）核对：指标切片、机制状态、未答问题、漂移（实际做法 vs 本契约）；
- 每阶段做一次 30 分钟治理检查，结论写进实验日志；
- 审计抽样：评审 10% 人工复审、痕迹 20 条判重、策略漂移逐条核对；
- 报告用语：未证明写"未证明"，未启用写"未启用"，不得把提案写成现状。

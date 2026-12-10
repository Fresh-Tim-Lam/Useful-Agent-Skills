# 03 机制 M3：痕迹反馈（Stigmergy）

> 机制 ID：M3。默认 `off`。`shadow` = 只写痕迹、不注入；`active` = 痕迹参与注入与检索。
> 指标定义见 [02-fitness.md](02-fitness.md)；模板 schema 见 [../templates/trace-entry.schema.json](../../templates/emergence/trace-entry.schema.json)。
> 基座：写域/证据/成员工作区见 `agent-team`；本文件只写 M3 痕迹机制。

## 1. 目的

把协调信息从"点对点消息 / Lead 口头转述"转移到**环境介质**：谁都可以读、可以检索、可以按时间衰减、可以追溯署名。降低 Lead 转述带宽与上下文重复注入，同时让"旧结论过期"成为显式可处理的事件，而不是靠人记得。

**Δ 决策自由度**：决定"新任务开始时看哪些历史结论"的主体，从 Lead（或模型碰运气检索）变成**注入策略 + 痕迹可见性规则**。

## 2. 输入

- 痕迹条目（schema 字段：`id, ts, author, kind, scope[], visibility, priority, ttl_days, confidence, body, evidence[], supersedes[], tags[], task, experiment, meta`；与 `trace-entry.schema.json` 一一对应）；
- 痕迹介质：`.chorus/traces/YYYY-MM.jsonl`（主）、任务板描述与 evidence（辅）、记忆卡（辅）；
- 注入策略参数：`max_entries`、`max_bytes`、`half_life_days`、可见性过滤、scope 匹配规则；
- 检索能力：项目自己的索引/检索工具（L0 推荐 AOCI/XERJ 一类，但本 skill 不强制具体工具）。

## 3. 机制

### 3.1 痕迹类型（kind，枚举不得随意扩）

| kind | 用途 | 例子 |
|---|---|---|
| `observation` | 观察到的事实 | "构建脚本要求 Node 20" |
| `decision` | 已做出的决定 + 理由 | "选 A 方案，因为 X；否决 B 因为 Y" |
| `constraint` | 硬约束/不可违反 | "该目录只读" |
| `warning` | 已知坑/失败路径 | "先跑 codegen 再 typecheck，否则假红" |
| `question` | 待回答的问题 | "谁拥有模块 M 的写域？" |
| `result` | 产物/结论指向 | "基准结果在 evidence 路径" |

### 3.2 写入规则

1. **一条一主题**，正文 ≤ 2000 字符；禁止贴原始日志；
2. 必须署名 `author`、给 `scope`（repo 相对路径或模块 id）、给 `evidence`（可核产物）；无证据的 observation 必须 `confidence < 0.7`；
3. **追加不改写**；纠错用新条目 + `supersedes: <旧 id>`，旧条目保留；
4. `visibility`：`public`（全员）/`team`（同组）/`lead`（仅 Lead，用于风险与人员敏感信息）；
5. `ttl_days` 默认 30；硬约束（constraint）可无限期，但必须每年复核；
6. **直写回引用**：子代理/执行者把产物直接写进共享文件系统，只把"路径 + 摘要"回传协调者；禁止把大段内容塞进消息——这是"传话游戏"与上下文膨胀的主因；
7. **只写不读检测**：用 `team_trajectory` 的 file_read / file_write 对照，写完从未被读的痕迹计入负向，不因"条数多"得分。

### 3.3 注入与检索（active 才启用）

```
score = weight × 0.5^(age_days / half_life_days) × confidence
weight = priority + 1   （priority 0–3 → 1–4，避免 0 分永不注入）
过滤：未过期 && visibility 允许 && 未被 supersede && scope 与当前任务重叠
排序：score 降序，同分时 constraint/warning 优先
预算：最多 max_entries 条 且 最多 max_bytes 字节（默认 8 条 / 4 KB）
```

- 注入必须输出**条目 id 列表**，让后续引用/命中可度量（G14）；
- 检索接口：按 `scope`、`kind`、`priority`、时间窗过滤；"检索不到"不得当"不存在"（L0 已定纪律）；
- 任务开始时注入"约束 + 相关决定 + 相关警告"，任务结束时回写一条 `result`/`observation`。

### 3.4 衰减与过期

- 衰减只影响**排序与是否注入**，不删除条目；审计永远能读到原始记录；
- 过期条目仍可被显式检索到，但不在默认注入集；
- `constraint` 类不随时间衰减，只能被新 constraint supersede。

## 4. 可观测指标

| 指标 | 角色 | 说明 |
|---|---|---|
| [G13 痕迹条数](02-fitness.md#g13) | 主指标（stable） | 条数/任务；只算条数 |
| [G13b 痕迹重复率](02-fitness.md#g13b) | 观测（experimental） | 人工判重，不得单独触发冻结 |
| [G12 上下文注入量](02-fitness.md#g12) | 观测（experimental） | 预算是否被执行 |
| [G14 痕迹命中率](02-fitness.md#g14) | 实验 | 注入是否真有用 |
| [G11 协调开销比](02-fitness.md#g11) | 对照（experimental） | 痕迹应降低而非抬高消息量 |

> **诚实结论**：M3 的收益代理 G12/G14 均为 experimental，故 M3 默认停在 `shadow`；进入 `active` 需人工裁决，且不得声称"已证明更优"。

## 5. 失效条件（任一触发即 frozen）

1. G13 痕迹条数/任务超过预算 2 倍（stable，可自动触发冻结）；G13b 重复率 > 20%（experimental，仅提示人工复核，不单独冻结）；
2. 出现"过期痕迹被当现状"导致返工/事故 ≥ 1 次（污染）；
3. 注入量超过硬预算（`max_bytes`）未被拦截（预算失效）；
4. 无证据的高置信痕迹被大范围采纳（污染）；
5. 同一议题的 supersede 链出现矛盾且无人裁决（环境自相矛盾）。

## 6. 最小 DSH 实现

1. 建 `.chorus/traces/`，按 schema 追加 JSONL；不引入新服务；
2. `shadow` 期：成员照常工作，额外写痕迹；Lead 每轮人工挑 0–3 条**只记录**"如果注入会选哪些"，不真的注入；
3. `active` 期：任务认领后，由 Lead（或一个"痕迹管理员"角色）按 §3.3 规则手工挑条目，粘进任务描述/交接消息，并记录 id 列表；不写自动注入器也能跑；
4. 检索：优先用项目已有的索引/检索工具；没有就按文件名+scope 前缀 + 文本搜索；
5. 引用回写：任务 evidence 里引用痕迹 id，形成 G14 数据。

## 7. 开关与回滚

- 开关：`mechanisms.stigmergy.state`（`off|measure|shadow|active|frozen`）；`mechanisms.stigmergy.inject: bool`；`max_entries/max_bytes/half_life_days` 为 L2 参数；
- 回滚：`state: off` 停止写入与注入；已有痕迹保留（审计用），但不再注入；
- 污染应急：置 `frozen` + 对问题条目逐个 supersede；不得批量删除痕迹（会破坏追溯）。

## 8. 反作弊

| 作弊 | 反制 |
|---|---|
| 刷条数刷"勤奋" | G13 条数 + G13b 重复率（仅观测）+ 条数预算 |
| 写无证据高置信结论 | schema 强制 evidence/confidence；评审抽查 |
| 只读不写（关键决策无痕迹） | 审计"关键决策无痕迹率"；决策任务 complete 时要求引用或新建痕迹 |
| 用痕迹代替正式契约 | constraint 必须能被 AGENTS/任务板引用；痕迹不覆盖 L0 契约 |
| 可见性滥用（该公开的写 lead） | 抽查 visibility 分布；lead 级条目需理由 |
| 过期信息污染 | TTL + 衰减 + 过期条目默认不注入 |

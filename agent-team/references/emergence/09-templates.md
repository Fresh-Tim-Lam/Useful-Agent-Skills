# 09 模板索引与实例化

> 模板都在 [../templates/](../../templates/emergence/) 下，设计目标：**复制即可用**，不依赖本仓库路径、不引用本 skill 的文件名作为运行依赖（复制后可以独立存在）。
> 基座：基础团队契约/成员工作区/证据格式用 `agent-team`；本包只提供涌现层模板。

## 1. 模板清单

| 模板 | 复制到项目哪里 | 作用 | 初始化时必改 |
|---|---|---|---|
| [AGENTS.addendum.md](../../templates/emergence/AGENTS.addendum.md) | 追加到项目 `AGENTS.md` 末尾 | 团队契约的涌现层追加段：机制开关、认领、痕迹、评审、拓扑、回滚 | M2=`measure`、其余 `off`；生态位表；SLA 与阈值 |
| [metrics.yaml](../../templates/emergence/metrics.yaml) | 项目根目录（或 `.chorus/`） | 指标字典 + 基线 + 机制开关 + 策略表的唯一事实源 | `project`；`task_classes`；基线留空；owner |
| [review-protocol.md](../../templates/emergence/review-protocol.md) | 项目 `docs/` 或 `.chorus/` | 评审 payload、盲评、检查单、verdict、分歧与反共谋 | quorum 表；检查单条目；审计比例 |
| [trace-entry.schema.json](../../templates/emergence/trace-entry.schema.json) | `.chorus/traces/` 旁 | 痕迹条目 JSON Schema（可见性/TTL/优先级/supersede） | 一般不用改；扩展字段用 `meta` |
| [experiment-log.md](../../templates/emergence/experiment-log.md) | 项目 `docs/` 或 `.chorus/` | 机制灰度实验的预注册与结论记录 | 清空示例；每实验一块 |

## 2. 实例化步骤（30 分钟内可完成）

1. **建目录**：`.chorus/metrics/`（事件日志）、`.chorus/traces/`（痕迹）、`docs/experiments/`（实验日志）；
2. **追加契约**：把 `AGENTS.addendum.md` 整段粘到 `AGENTS.md` 末尾；与 L0 团队契约冲突时以 L0 为准；
3. **落指标**：`metrics.yaml` 放到项目根或 `.chorus/`；取模板默认值（M2=`measure`、其余 `off`，M6 off 时行为=hub）；
4. **定任务类**：先定义 3–5 个 `task_class`（文档/小改/大改/评审/调研），后续统计只用这些名字；
5. **开事件日志**：在团队契约里约定"每次任务状态变化追加一行事件"，并给一行示例；
6. **跑 P1**：完成 ≥10 个同类任务，把 **G02/G03/G05/G08** 基线回填 `metrics.yaml`（G01/G09/G20 依赖 M4，待 P3 后回填）；
7. **选一个机制**：按 [08-adoption.md](08-adoption.md) 的 P2 起，写实验日志预注册，再灰度。

## 3. 复制后的自检（防"模板抄了但没用"）

- [ ] 没有任何 `experimental` 指标被用作门禁/放行/冻结判据（判定口径见 02 §3.1、§3.3）；
- [ ] 机制状态取 `metrics.yaml` 当前值：M2=`measure`，其余 `off`（M6 off 时行为=hub）；
- [ ] 按 kill switch 行实际改一次 `mechanisms.<id>.state: off`，确认行为回到基线后再改回（回滚演练）；
- [ ] 基线字段是 `null` 或真实测量值，不是编的；
- [ ] `AGENTS.addendum.md` 的生态位表没有空行（空生态位=空规则）；
- [ ] 实验日志里至少有 1 个 `inconclusive` 的定义（防只记成功）；
- [ ] 回滚动作每条都能落到"改哪个文件/哪个值"。

## 4. 与 L0 模板的关系（不要重复造）

- 验收阶梯、写域、证据、审计、记忆卡：**继续用 L0 的团队契约**，不要在本追加段里重写一遍；
- 本追加段只写"涌现层新增的规则 + 对 L0 的引用点"；
- 如果发现某条规则在 L0 已有，删掉本文本里的副本，改成"见 L0 契约第 X 节"——**并行事实源是漂移的源头**。

## 5. 模板的更新方式

- 模板是项目资产：允许项目按需改；
- 但"机制 8 项结构、指标分级、状态机、kill switch"这四项是元规范的一部分，改它们等于改方法，应回到本 skill 讨论，而不是在项目里悄悄分叉；
- 改模板后跑一次项目自检（§3），并写进实验日志的"模板变更"行。

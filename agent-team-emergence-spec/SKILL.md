---
name: agent-team-emergence-spec
description: Use when an LLM-agent team must go beyond reliable delivery to measurably better collective decisions — six emergence mechanisms (policy update, self-organization, group fitness, consensus/review, stigmergy, communication topology) layered on a proven reliability base, each with metrics, enable conditions, kill switches and anti-gaming rules.
whenToUse: 为一个 AI-agent 优先的项目设计团队元规范；给现有 agent 团队加"涌现层"；评估某个"群体智能"提案是否真实可测；agent team 项目的实例化与灰度。
---

# Agent Team 涌现元规范（群体智能涌现层）

一句话：**可靠性底座保证"不出错"；涌现层只负责证明"团队比基线更好"。证明不了，就关掉。**

本 skill 是**方法包**，不是某个项目的验收标准。它规定"哪些涌现机制可以存在、如何度量、何时放权、如何回滚"；具体阈值、任务类、角色名由项目实例化时写入自己的团队契约与指标文件。

## 何时用 / 不用

- **用**：新项目要"AI-agent 优先 + 群体智能"；现有团队想加自组织/互评/适应度；有人提出"多开 agent 就会涌现"，需要可测口径；要给机制做灰度与回滚。
- **不用**：单 agent 或 <3 个 agent；任务一次成型、无返工可测；没有可靠性底座（先上 `index-first-project-kickoff`）；只想"角色扮演热闹"。**没有基线的团队不要开任何机制。**

## 与 agent-team 的边界（先读）

本 skill 是 **`agent-team` 的 L1 增量层，不是团队规范**。基础团队规则一律回 `agent-team`，本文只写增量：

| 基础规则 | 在 `agent-team` 的 |
|---|---|
| 角色、写域、派发、路由 | `roles-and-dispatch` |
| 成员工作区、生命周期、交接 | `member-workspace` |
| 证据、报告、登记册 | `evidence-discipline` |
| 风险分级、单向门 | `risk-management` |
| 验收、判等、防假通过 | `verification-patterns` |
| 测量密封、基线冻结 | `measurement-hermeticity` |
| 无 scheduler 手动节拍 | `manual-cadence` |
| 项目/验收契约 | `index-first-project-kickoff` |

**本 skill 只写**：M1–M6 机制、Δ 决策自由度账本、指标字典（G01–G27+G13b）、机制状态机、灰度/回滚、涌现层模板。**不重写**角色/写域/派发/证据/风险/验收/成员生命周期。

## 三层模型

| 层 | 内容 | 载体 | 本 skill 的关系 |
|---|---|---|---|
| L0 可靠性 | 三契约、验收阶梯、审计、写域隔离、测量密封、证据回溯 | skill `index-first-project-kickoff` + `agent-team` | **只按 name 引用，不复制规则** |
| L1 涌现 | 六个机制 + 指标字典 + 状态机 + 灰度/回滚 | 本 skill | 主体 |
| L2 项目实例 | 生态位、任务类、阈值、权重、开关、基线值 | 项目团队契约 + 指标文件 | 用 [templates/](references/09-templates.md) 直接复制 |

> 顺序硬约束：**L0 不通过，不装 L1；L1 进入 active，必须已有 L0 的验收与审计在跑。**

> **编号消歧**：本包 L0/L1/L2 是**分层名**；引用 L0 契约的编号时必须写「**验收 Lx**」（L0–L6 验收阶梯）或「**不变量 Lx**」（L1–L12 派发不变量），两套编号与分层名互不替代。

## 六个机制

每个机制在独立 reference 中写全 8 项：目的/输入/机制/可观测指标/失效条件/最小 DSH 实现/开关与回滚/反作弊。

| # | 机制 | 新增的决策自由度（Δ） | 主指标 | 默认 |
|---|---|---|---|---|
| M1 | [自组织与任务认领](references/01-organisms.md) | 谁做什么：个体按生态位认领，Lead 只处理例外 | G06/G07/G05 | off |
| M2 | [群体适应度](references/02-fitness.md) | 团队好坏的判定口径（只测不奖） | G01–G04 | measure |
| M3 | [痕迹反馈 stigmergy](references/03-stigmergy.md) | 协调信息落在环境里，不靠点对点转述 | G13（G14 仅观测） | off |
| M4 | [共识与互评](references/04-consensus.md) | 验收与晋升由谁裁决：同行 quorum | G09/G20 | off |
| M5 | [个体策略更新](references/05-policy-update.md) | 派发/记忆/角色/模板/路由如何随经验改变 | G01/G02 切片 + G24 | off |
| M6 | [通信拓扑](references/06-topology.md) | 消息怎么走：hub/mesh/分组/看板 | G22（G11 仅观测） | off（行为=hub） |

**Δ 必须写出来**：每个机制上线前在实验日志里填"新增了什么自由度、预期收益、新失效模式"。写不出，说明它只是换个姿势开更多会——不上。
**M2 是测量底座**：默认开启（采集）但不计入"已上线涌现机制"数量；汇报时把测量能力与机制上线分开说。

## 机制状态机

`off → measure → shadow → active →（frozen）`

| 状态 | 机制在做什么 | 允许影响决策？ | 进入下一状态的条件 |
|---|---|---|---|
| off | 不运行 | 否 | L0 已跑 + 事件日志就绪 → measure |
| measure | 旁路采集，建基线 | 否 | N 达标、指标可复现 → shadow |
| shadow | 产生建议并与 Lead/人类决策对比 | 否 | 一致率/收益率达标 → active |
| active | 结果进入派发或验收 | 是 | 失效条件触发 → frozen |
| frozen | 冻结待复盘 | 否 | 复盘后 → off 或降级 |

- **先测量后放权**：没有 `stable` 级指标基线，任何机制不得进 active。
- **默认关闭、逐项启用**：M2 采集默认开、其余机制默认关；一次只灰度一个任务类、一个机制、一个变量。
- **kill switch**：全包唯一键 `mechanisms.<id>.state`，置 `off` 即回滚；不得需要改代码、删数据。M5 另有 `apply_mode`，M6 另有 `preset`/`per_class`（见 [references/02-fitness.md](references/02-fitness.md) §7）。

## 指标分级与门禁

| 级别 | 含义 | 能做什么 |
|---|---|---|
| stable | 可从盘上数据确定性重算，口径已冻结 | 可做门禁、可做放权判据 |
| experimental | 有公式但噪声/LLM 依赖，需配对与多样本 | 只做观测与实验结论，**不得做门禁** |
| unsupported | DSH 当前无数据源 | 只能人工抽样，报告写"未核实" |

每个指标必须有：定义、公式或采集方式、数据源、owner、基线、反 gaming。**算不出来就标 experimental，不要写成检查项**——伪造可判定性比没有指标更糟。唯一定义处是 [references/02-fitness.md](references/02-fitness.md)，其它文件只引 ID。

## 不伪造涌现（发布门槛）

声称"引入了涌现层"之前，逐条回答：

1. 新增了哪个**决策**（不是哪个会议/角色名）？由谁做、以前由谁做？
2. 用哪个 `stable` 指标、什么基线、多久窗口证明更好？
3. 变差会怎样？kill switch 是改哪个值？
4. 新失效模式是什么，反作弊条款在哪？
5. 若答不出，是否已标 `experimental` 或 `rejected`？

任一答不出 ⇒ 只能标 `experimental`，不得写成"已具备"。

## 路由表

| 要做的事 | 读 |
|---|---|
| 为什么需要、边界、术语表、Δ 账本、adopt/experimental/rejected 判定表 | [references/00-positioning.md](references/00-positioning.md) |
| M1 生态位、认领、局部自治、淘汰 | [references/01-organisms.md](references/01-organisms.md) |
| M2 指标字典（唯一定义处）、基线、权重、反作弊 | [references/02-fitness.md](references/02-fitness.md) |
| M3 痕迹介质、可见性、TTL/衰减、注入预算 | [references/03-stigmergy.md](references/03-stigmergy.md) |
| M4 quorum、盲评、声誉、冲突裁决 | [references/04-consensus.md](references/04-consensus.md) |
| M5 经验→派发/记忆/角色/模板的更新规则 | [references/05-policy-update.md](references/05-policy-update.md) |
| M6 拓扑预设、hops、带宽、Lead 瓶颈 | [references/06-topology.md](references/06-topology.md) |
| DSH Agent Teams 工具映射与能力缺口 | [references/07-dsh-mapping.md](references/07-dsh-mapping.md) |
| 落地顺序、灰度、回滚、治理 | [references/08-adoption.md](references/08-adoption.md) |
| 模板索引与实例化步骤 | [references/09-templates.md](references/09-templates.md) |

## 最小启动路径

1. 按 name 加载 L0：`index-first-project-kickoff` + `agent-team`，项目契约先落地。
2. 复制 [AGENTS 追加段](templates/AGENTS.addendum.md) 到项目 `AGENTS.md`：M2 采集开、其余机制 `off`（M6 off 时行为=hub）。
3. 复制 [metrics.yaml](templates/metrics.yaml) 作唯一指标/开关事实源，基线留空。
4. 跑 measure 期：≥10 个同类任务的 G02/G03/G05/G08 基线，填进 metrics.yaml（G01 待 M4 上线后回填）。
5. 只挑一个机制进 shadow，按 [实验日志](templates/experiment-log.md) 预注册。
6. 达到 active 判据再放权；任何异常先冻结再复盘。

## 反模式

| 症状 | 多半是 |
|---|---|
| "多开几个 agent 就会涌现" | 只增加并发，没增加决策自由度 |
| 每周开会对齐、消息量暴涨 | 过度协调；用拓扑与痕迹替代会议 |
| 适应度分数人人 0.9 | 指标被 gaming 或口径不可比 |
| 机制一上线就"效果显著" | 无基线 / 无配对 / 事后挑指标 |
| 个人声誉排行榜 | Goodhart + 社交压力；禁止 |
| "已具备自组织"但任务仍全由 Lead 指派 | 把提案写成现状 |

## 与其它 skill 的分工

- **L0 可靠性**（三契约、验收阶梯、审计）→ `index-first-project-kickoff`；
- **团队建队与运行**（角色、写域、路由 + 测量密封、单向门、证据回溯）→ `agent-team`；
- **本 skill** = 涌现层元规范：机制目录 + 指标字典 + 状态机 + 放权/回滚。只写"如何新增与约束"，不替代三者。

## 剪枝

- 机制连续两个观测窗口无收益 ⇒ 回 off，实验日志记 rejection；
- 指标算不出或口径漂移 ⇒ 降 experimental，撤出门禁；
- 机制与 L0 规则重复或冲突 ⇒ 删机制，保留 L0；
- 项目实例化的事实（角色名/阈值）不回流到本 skill。

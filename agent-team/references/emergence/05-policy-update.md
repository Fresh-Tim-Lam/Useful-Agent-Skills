# 05 机制 M5：个体策略更新

> 机制 ID：M5。默认 `off`。`state: shadow/active` 下用 `apply_mode: suggest`；`apply_mode: auto` = 维护者按预注册规则直接改表（仍受回滚约束，且永不适用于 R2+）。
> 本文件**不定义新指标**：策略效果按策略槽切片复用 [02-fitness.md](02-fitness.md) 的 G01/G02/G08；过程/安全指标用 02 已定义的 **G24–G27**。
> 基座：派发/成员生命周期/记忆卡规则见 `agent-team`；本文件只写 M5 策略更新。

## 1. 目的

让团队"从经验中改变做法"成为显式、有记录、可回滚的动作，而不是每次靠人重新拍脑袋：派发偏好、记忆卡选择、角色分配、提示模板、任务路由都能随实验结论更新。

**Δ 决策自由度**：决定"下次同类任务按哪套规则处理"的主体，从"没人（沿用旧规则）"变成"策略表 + 预注册实验结论"。

## 2. 输入

- 策略表（policy table）：`slot_id | 任务类 | 选项集 | 当前值 | 依据实验 id`；
- 实验日志（[../templates/experiment-log.md](../../templates/emergence/experiment-log.md)）：假设、预注册指标、窗口、结果、决策；
- 指标切片：按策略槽分组的 G01/G02/G08 + 基线；
- 记忆卡与注入配置（记忆选择策略的载体）。

## 3. 机制

### 3.1 策略槽（可更新的决策点，枚举而非无限）

| slot | 决策 | 选项（示例，L2 定义） |
|---|---|---|
| `dispatch.owner` | 任务类交给谁/哪个生态位 | 按领域匹配 / 按负荷 / 固定 owner |
| `dispatch.topology` | 用哪种通信结构 | hub / group-mesh / board-only（见 M6） |
| `review.level` | 该任务类走几审 | quorum 表变体 |
| `memory.cards` | 注入哪些记忆卡 | 按 scope 重叠 / 按可靠性 / 不注入 |
| `prompt.template` | 用哪个提示模板版本 | v1/v2/…（必须版本化） |
| `route.escalation` | 异常升级给谁 | Lead / 领域 owner / 人类 |
| `dispatch.explore` | 探索配额（对照组来源） | 0% / 10%（先 10%，见 §3.6） |

**隐式策略禁令**：任何影响"谁做/怎么做/谁验收"的规则必须进策略表；只存在于口头或某个 agent 记忆里的规则，视为漂移并需补录。

### 3.2 更新循环（一次一个变量）

```
1. 观察：某策略槽切片指标低于基线或出现重复失效
2. 假设：改一个选项会改善哪个 stable 指标（写进实验日志的"预注册"区）
3. 预注册：指标、方向、阈值、窗口 N、灰度范围、判定人 —— 锁定后不得改
4. 灰度：只对一个任务类、一部分任务生效；其余走旧策略（A/B 或前后配对）
5. 判定：达到阈值 ⇒ accept；未达 ⇒ reject；样本不足 ⇒ inconclusive（保持现状）
6. 落表：accept 才改策略表，附实验 id 与生效日期
7. 监控：下一窗口盯 G02/G05/G08 是否回归；恶化即回滚
```

### 3.3 判定规则（保守优先）

- 比例指标：Wilson 下界改善 > 0 才可 accept；点估计改善不算；
- 计数指标：配对样本用符号检验，p < 0.1 且方向一致；
- **样本不足或结果 inconclusive 时保持现状**（默认不动的偏置是有意的）；
- 冷却期：同一 slot 两次变更间隔 ≥ 1 个观测窗口，防震荡；
- 变更预算：每窗口最多 1 个策略变更（小团队），超出需 Lead + 人类确认。

### 3.4 记忆选择策略（`memory.cards`）

- 选项：按 scope 重叠 top-K / 按历史可靠性 / 全量 / 不注入；
- 目标：在 G01/G02 不变差前提下降低 G12 注入量（G12 为 experimental，故本策略只能 `suggest`）；
- 记忆卡本身的信任等级：机器抽取 < 自述 < Lead 裁决 < 人类确认（与 L0 记忆卡规则一致，不重复）。

### 3.5 角色分配与晋升

角色分配/晋升/退役属团队编制，规则见 `agent-team` 的 `member-workspace` 与 `roles-and-dispatch`；M5 只决定策略槽，不提供自动淘汰。

### 3.6 与其它更新通道的采纳边界

| 通道 | 判定 | 本包约束 |
|---|---|---|
| 探索配额（E1） | adopt | 默认 0；实验期 10%，把任务分给非默认 owner 作对照；只记 `assigned_by=explore`，不改变验收 |
| 经验卡反思更新（E2） | adopt | 必须带 evidence 路径 + TTL + 置信度；到期复核；错误教训可被 supersede |
| 技能库晋升（E3） | adopt | 只有"validator 通过 + 人工/Lead 打勾"才晋升；自动生成技能仅 experimental |
| 提示/模板自动进化（E4） | rejected | 无稳定评分函数、污染全局、回滚粒度差；模板只能人工版本化 A/B |
| 派发权重自动调整 | experimental | 无重放/随机化 ⇒ credit assignment 弱；只能记录建议，不自动生效 |

**禁止**：把经验卡/技能晋升宣传成"自动学习"——它们都是"人工审批的更新通道"，只是把载体文件化、可 diff、可回滚。探索配额也不是"随机试错"：它必须有预注册指标与固定窗口，否则只是噪声。

## 4. 可观测指标

| 指标 | 角色 | 说明 |
|---|---|---|
| 策略槽切片 G01/G02/G08 | 主判据 | 按 slot 值分组比较，跨 slot 不可合并 |
| [G24 变更后回归率](02-fitness.md#g24) | 安全 | 变更后一窗口内 G02/G05 恶化的变更占比 |
| [G25 实验完成率](02-fitness.md#g25) | 过程 | 预注册实验中给出 accept/reject/inconclusive 结论的比例 |
| [G26 策略漂移数](02-fitness.md#g26) | 诊断（experimental） | 实际派发与策略表不一致的抽样实例数（需人工核对） |
| [G27 策略震荡次数](02-fitness.md#g27) | 诊断（experimental） | 同一 slot 90 天内反复改回 |

## 5. 失效条件

1. 同一窗口并行改多个 slot（无法归因）⇒ 结论作废；
2. 预注册后改指标/阈值/窗口 ⇒ 该实验作废并记录；
3. 审计确认的策略漂移 ≥3 次且经 Lead 人工复核 ⇒ 冻结更新，先对齐事实（G26 仅提示，不单独触发冻结）；
4. accept 后下一窗口 G02 或 G05 恶化 ⇒ 立即回滚；
5. `auto` 模式被用于 R2+ 或用于人员去留 ⇒ 立即关闭并复盘。

## 6. 最小 DSH 实现

1. 策略表放项目指标文件（`metrics.yaml` 的 `policy:` 段）或 AGENTS 追加段附录；
2. 实验日志用 [../templates/experiment-log.md](../../templates/emergence/experiment-log.md) 的块格式，预注册字段必填；
3. 变更 = 改 YAML + git commit，commit message 带 `experiment: EXP-xxx`；
4. 判定由指标官按 §3.3 手算（Wilson/符号检验可手算或用简单脚本）；
5. 不做在线学习、不做自动调参；"auto" 只是"维护者按规则改表"的授权级别。

## 7. 开关与回滚

- 开关：`mechanisms.policy_update.state`（`off|measure|shadow|active|frozen`）+ `mechanisms.policy_update.apply_mode`（`suggest|auto`）；`mechanisms.policy_update.max_changes_per_window`（默认 1）；
- 回滚：`git revert` 对应策略变更 commit；策略表历史即回滚历史；
- 冻结：`state: frozen` 停止一切策略变更，保留读；复盘后回 `off` 或降级到 `suggest`。

## 8. 反作弊

| 作弊 | 反制 |
|---|---|
| 事后挑指标/窗口 | 预注册冻结；实验日志带日期与承诺字段 |
| 小样本过拟合 | N_min + Wilson 下界 + inconclusive 保持现状 |
| 一次改多个变量 | 一次一变量 + 变更预算 |
| 策略表好看但没人执行 | 漂移审计（实际派发 vs 表） |
| 用策略更新绕开评审/人类确认 | 风险分级与单向门优先于策略表 |
| 只记录成功实验 | 失败实验同样入日志；实验完成率（G25）纳入过程指标 |

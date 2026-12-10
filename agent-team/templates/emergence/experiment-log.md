# 机制实验日志（experiment-log，agent-team-emergence-spec 模板）

> 复制到项目 `docs/experiments/experiment-log.md`。
> 铁律：**先预注册，后跑实验**；失败与 inconclusive 同样记录；一次只改一个变量；预注册后不得改指标/阈值/窗口。

## 1. 记录规则

1. 每个机制/参数变更一个 `EXP-` 编号块，按时间倒序（最新在上）或顺序追加，项目自选但不得混用；
2. 预注册字段（§2 前 8 项）必须在实验开始前写完；
3. 结论只有三种：`accept` / `reject` / `inconclusive`；inconclusive 时保持现状；
4. accept 才允许改 `metrics.yaml` 的策略表，并回填实验 id；
5. 回滚必须记录：改回哪个文件/哪个值、谁执行、何时；
6. 同一窗口不并行两个实验（除非实验是正交且预先声明）。

## 2. 实验块模板（复制使用）

```markdown
## EXP-{NNN} {机制}：{一句话假设}

- 状态：planned | running | decided
- 日期：{start} → {end}
- 负责人：{owner}
- 机制/策略槽：{M1..M6 / dispatch.owner 等}
- 变更：{旧值 → 新值}（一次只一个变量）
- 灰度范围：{task class / 成员 / 批次}
- 新决策自由度（Δ）：{以前谁做，现在谁做}
- 预期收益：{指标} 从 {baseline} 到 {target}，样本 {N}
- 预注册指标与阈值：{指标 ID / 方向 / 阈值 / 显著性方法}
- 安全指标（不得恶化）：{G05 / G03 / ...}
- 反作弊/配对设计：{对照组 / 审计抽样 / 排除窗口}
- kill switch：{改哪个值}

### 结果（实验结束后填）
- 数据：{指标值 / 样本 / 区间}
- 结论：accept | reject | inconclusive
- 回归检查：{下一窗口 G02/G05/G08}
- 决策：{改表 / 保持 / 回滚}，依据 {实验 id}
- 回滚动作：{文件/值}，执行人 {who}，时间 {when}
- 复盘：{根因、是否重试、重试条件}
```

## 3. 示例（示例，按你的项目替换）

```markdown
## EXP-001 M3 痕迹注入：注入相关约束能降低返工率

- 状态：decided
- 日期：2026-11-01 → 2026-11-12
- 负责人：trace-admin
- 机制/策略槽：M3 痕迹注入（`mechanisms.stigmergy.inject`，shadow → active，仅 doc 类）
- 变更：`mechanisms.stigmergy.inject`: false → true
- 灰度范围：task class = doc，成员 = 3 人
- 新决策自由度（Δ）：新任务开始时看哪些历史结论，由注入策略决定（以前靠 Lead 转述）
- 预期收益：G02 返工率 0.18 → ≤0.14，样本 N=20
- 预注册指标与阈值：G02 降 ≥0.03 且 Wilson 下界 >0；G12 仅观测（不设阈值）
- 安全指标：G05 = 0、G03 不降
- 反作弊：同窗口对照 doc-a（不注入）vs doc-b（注入）；20 条痕迹判重审计
- kill switch：`mechanisms.stigmergy.state: off`（或 `mechanisms.stigmergy.inject: false`）

### 结果
- 数据：G02 = 0.12（n=11）vs 对照 0.17（n=9）；G12 +8%；G05=0
- 结论：inconclusive（样本不足，方向为正）
- 回归检查：下一窗口 G02=0.15，无恶化
- 决策：保持 shadow，扩大样本到 N=20 后重跑（EXP-004）
- 回滚动作：无（未放权）
- 复盘：doc 类样本太少；拆分任务粒度应更细
```

## 4. 常见错误

| 错误 | 后果 | 修法 |
|---|---|---|
| 先跑后补预注册 | 结论不可信 | 该实验标记 invalid，重做 |
| 中途换指标 | 事后择优 | 预注册冻结；新指标另开实验 |
| 同时改两个变量 | 无法归因 | 拆成两个实验 |
| 只记 accept | 组织学习偏差 | 失败/inconclusive 必须记 |
| 用 F 或 experimental 指标做 accept 判据 | 假改进 | 只允许 stable 指标做判据 |
| accept 后不监控下一窗口 | 回归无人发现 | 回滚检查 + 每窗口治理检查 |

## 5. 与指标文件的关系

- 本日志记录**为什么改**；`metrics.yaml` 记录**当前是什么**；
- 两者通过 `EXP-` id 双向可查：策略表 `experiment:` 字段 → 本日志；本日志"决策" → 改表 commit；
- 口径变更（`metrics_version` +1）也要在本日志登记一行，说明旧结论不可与新口径混比。

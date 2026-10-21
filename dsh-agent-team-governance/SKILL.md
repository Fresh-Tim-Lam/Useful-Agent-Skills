---
name: dsh-agent-team-governance
description: Use when leading or working inside a multi-agent team (Lead + resident owners + throwaway subagents) on a DSH project — dispatch discipline, measurement hermeticity, one-way-door risk gating, verification that resists false pass/fail, and evidence-backed reporting.
---

# 多 Agent 团队治理

多 Agent 的价值不是"把活并行"，而是**把上下文切开**。代价是：跨 agent 的每条结论只能靠磁盘产物交接，任何一方自欺都会被下游当成事实。本 skill 把这类团队从"能跑"拉到"可信"。

## 何时用 / 不用

- **用**：任务要拆给多个 agent；要判断"改动是否退化"；要动不可逆操作；要验收别人的产出。
- **不用**：单 agent、单文件、一眼能看完的改动。派发的固定开销常常大于任务本身。

## 五个不变量

1. **先证明测量可信，再测产品** —— 工具故障的症状和产品缺陷一模一样。
2. **不可逆操作先停下** —— 单向门要人类确认 + pre-mortem + 回滚计划。
3. **测试必须走被测路径** —— 没走到的路径上"通过"等于没测。
4. **差异必须可归因** —— 测量不密封时，任何"改进/退化"结论作废。
5. **每个数字可追溯** —— 报告里的数字都能落回一个带 sha 的原始产物。

## 路由：按任务读对应 reference

| 你要做的事 | 读 |
|---|---|
| 分派任务、定角色、划写域、读代码前排除陷阱 | [references/roles-and-dispatch.md](references/roles-and-dispatch.md) |
| 做对比测量、性能/保真度基线、判"是否退化" | [references/measurement-hermeticity.md](references/measurement-hermeticity.md) |
| 动删除、迁移、基线、用户数据；定风险等级 | [references/risk-management.md](references/risk-management.md) |
| 写验收、写判等工具、测试通过但你不信 | [references/verification-patterns.md](references/verification-patterns.md) |
| 写报告、交接结论、维护活清单/登记册 | [references/evidence-discipline.md](references/evidence-discipline.md) |

## 硬规则（违反任一条，结论不可用）

- **Inputs 不干净就拒跑**：源树有未归属改动、基线未冻结、语料 sha 不符 ⇒ 不测，不"测完标注一下"。
- **null sequential build 自检**：同 commit + 同脚本 + 同参数连跑 2 次，产物除时间戳/路径外逐字节一致；不一致 ⇒ 该测量的任何结论都不可用。
- **口径不可混比**：无头 vs 真机、不同脚本版本、不同归一化规则都是不同口径；报告必须写明模式，禁止跨口径比较。
- **I4（数据损坏 / 用户数据丢失）一律 R0**：不看概率，停下上报人类。
- **"全部一致 / 全部为 0"先证伪**：先构造一个必须失败的用例；构造不出 ⇒ 你没有判别力。
- **字段缺失不得静默相等**：判等工具必须校验输入 schema，缺字段判失败，不得判 match。
- **未实现 ≠ 退化**：判等要给 `unsupported` 一个合法类别，但必须显式声明。
- **声称 ≠ 存在**：报告说"已交付 / 已修复"必须指向磁盘真实产物；没核实就写"未核实"。
- **不得有并行事实源**：能复用就复用；宁可开一个临时窗口暴露旧实现，也不复制一份实现长期并存。
- **写域到产物级**：共享报告目录不是独占写域；两个任务不会同时写同一文件，就不该有相同写域。

## 反模式速查

| 症状 | 多半是 |
|---|---|
| 全部通过、差异恒 0、读数完美 | 假通过：测试没走被测路径 / 断言被 catch 吞 / 字段缺失 |
| 全红且每条都等满超时 | 环境或工具故障，不是被测代码 |
| 一次 A/B 就断定"某改动有害" | A/B 环境未隔离，或端口/临时目录冲突 |
| 同一问题归因失败 ≥2 次 | 停手换方法，别继续试错 |
| grep 到第一处定义就下结论 | 同名函数可能被 IIFE 重绑，生效的是最后一处 |
| 把"当前红"当成"本次回归" | 没区分既有基线事实与本次引入 |

## 使用边界

这是**方法**，不是某个项目的验收标准。具体阈值、命令、基线路径由各仓库自己的契约决定；接入时把本 skill 的规则映射到该仓库的单一事实源，不要另造一套并行规范。

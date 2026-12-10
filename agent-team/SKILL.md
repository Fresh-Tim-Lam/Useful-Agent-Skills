---
name: agent-team
description: Use when starting, porting, or leading a resident agent team on a DSH project — phase A sets up org.json/roles/write scopes/routing/maintain validator; phase B runs dispatch, measurement hermeticity, one-way-door gating, verification, evidence, member workspaces, and manual cadence when the plugin lacks a scheduler.
---

# Agent 团队：建队 → 运行

一个入口，两个阶段：**阶段 A 让团队存在且可校验；阶段 B 让团队可信地跑。** 阶段 A 的产物（org.json、角色/工作区、路由表、校验器）是阶段 B 的输入。

## 何时用 / 不用

- **用**：新仓库从零建常驻团队；把某个仓库的团队规范移植到另一个仓库；团队出现漂移（owner 不存在、写域重叠、任务挂错人）；需要多 agent 派发、测量、验收、证据。
- **不用**：单 agent、单文件、一次性能看完的改动；一次性脚本；纯问答/只读检索。派发的固定开销常常大于任务本身。

## 两个阶段

| 阶段 | 目标 | 主要产物 | 细节 |
|---|---|---|---|
| **A 建队** | 把「谁写哪、谁验收、怎么交接」变成磁盘契约 | `agents/org.json`、`agents/roles/<id>/ROLE.md` + `WORKSPACE.md` + `notes/` + `scratch/`、`agents/maintain.mjs`、路由表 | [bootstrap-scaffold](references/bootstrap-scaffold.md)、[bootstrap-prompts](references/bootstrap-prompts.md) |
| **B 运行** | 让派发、测量、验收、证据、成员工作区可信 | 任务卡、交接、证据、报告、状态文件 | 下方 7 个运行参考 |

## 阶段 A：建队（bootstrap）

### 五条不变量

1. **每个改动有唯一 owner**：同一件事不派给两个角色。
2. **写域 glob 互斥**：两个角色的 scope 不得重叠，重叠即告警。
3. **派发只给上下文包**：目标、边界、验收、相关文件路径、交回格式；不转发整段对话。
4. **交接六字段**：状态 / 改动文件 / 复现命令或证据 / 风险 / 下一步 / 记忆写入。
5. **校验器 errors=0 才算完成**：结论必须指向命令输出或磁盘产物，缺证据写「未核实」。

### 落地五步

1. **定层与角色**：Owner（人类，唯一可改组织规则）→ Orchestrator（唯一调度）→ Lead（方向）→ Specialist（执行）。
2. **写 `agents/org.json`**：角色、层级、写域、协议；字段与校验规则见 [bootstrap-scaffold](references/bootstrap-scaffold.md)。
3. **每个角色目录 = 岗位规范 + 个人工作区**：`ROLE.md` 固定六节；同目录 `WORKSPACE.md`（当前焦点/交接/未决/notes 索引）+ `notes/` + `scratch/`；缺 `WORKSPACE.md` 即 error。
4. **写 `agents/maintain.mjs`**：把不变量变成可执行检查；先造坏样例证明会判红。
5. **写路由表并纳入 always-applied 规则**：`改动位置 → 唯一角色`；否则派发退化成「谁有空谁上」。

## 阶段 B：运行（governance）

### 六条不变量

1. **先证明测量可信，再测产品** —— 工具故障的症状和产品缺陷一模一样。
2. **不可逆操作先停下** —— 单向门要人类确认 + pre-mortem + 回滚计划。
3. **测试必须走被测路径** —— 没走到的路径上「通过」等于没测。
4. **差异必须可归因** —— 测量不密封时，任何「改进/退化」结论作废。
5. **每个数字可追溯** —— 报告里的数字都能落回一个带 sha 的原始产物。
6. **每个成员有个人工作区** —— 岗位规范、当前焦点、交接、笔记落在自己的目录，不靠会话记忆。

### 运行路由

| 你要做的事 | 读 |
|---|---|
| 分派任务、定角色、划写域、读代码前排除陷阱 | [roles-and-dispatch](references/roles-and-dispatch.md) |
| 做对比测量、性能/保真度基线、判「是否退化」 | [measurement-hermeticity](references/measurement-hermeticity.md) |
| 动删除、迁移、基线、用户数据；定风险等级 | [risk-management](references/risk-management.md) |
| 写验收、写判等工具、测试通过但你不信 | [verification-patterns](references/verification-patterns.md) |
| 写报告、交接结论、维护活清单/登记册 | [evidence-discipline](references/evidence-discipline.md) |
| 给成员建个人规范/工作区目录、定义交接与归档 | [member-workspace](references/member-workspace.md) |
| 插件无 scheduler/定时触发，需要人工节拍 | [manual-cadence](references/manual-cadence.md) |

## 跨阶段硬规则

- **主对话不直接改产品文件**：≥1 文件或 ≥10 行的改动一律派发；纯只读排查可例外；用户明确说「你直接改」时才可跳过并说明。
- **`org.json` 变更需人类批准**：主对话不得自行增删角色。
- **owner 必须在汇报链之下**，且同一 owner 同时 doing 的任务不超过 2 条。
- **交接不得用推测**：证据不足退回补证据；未核实必须标注「未核实」。
- **不得有并行事实源**：能复用就复用；宁可开临时窗口暴露旧实现，也不复制一份长期并存。
- **写域到产物级**：共享报告目录不是独占写域；两个任务不会同时写同一文件，就不该有相同写域。
- **成员工作区本人单写**：`org.json`/roster/索引由 Lead 单写；他人只读成员工作区。

## 反模式

| 症状 | 多半是 |
|---|---|
| 主对话边拆任务边改代码 | 上下文被实现细节占满，派发与验收失真 |
| 两个角色 scope 都写 `src/**` | 并发写同一文件，冲突无法归因 |
| 任务 owner 填人名而非角色 id | 校验器报错，或角色体系被架空 |
| 交接只有「已完成」 | 无法复现，等于没有交付 |
| 规则文档两份副本 | 漂移后没人知道哪份是真的 |
| 校验器常年 PASS 但没造过坏样例 | 可能没有判别力，是「假绿」 |
| 成员工作区变成第二份 org.json | 两套编制；组织事实以 org.json 为准 |

## 边界

- **同一方法族**：项目层 `index-first-project-kickoff` → 团队层本 skill → 可选 L1 `agent-team-emergence-spec`；总览见库级 `skills/.docs/AGENT-METHOD.md`。
- **项目 kickoff**（目录/索引/图示/验收阶梯）→ `index-first-project-kickoff`；
- **科研工作区**（AOCI/XERJ/PreRun→审计→A/A→追认）→ `research-team-bootstrap`；
- **群体智能涌现层**（六机制/指标/灰度）→ `agent-team-emergence-spec`；
- 本 skill 只管**团队本身**：建队文件 + 运行纪律，不替代上述三者。

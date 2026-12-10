# Agent Team 方法族

> 不是 skill；是给维护者/Lead 看的**同一方法的分层图**。防止把“项目层”和“团队层”误当成两个方法，或误合并成一个巨型 skill。

## 1. 一张图

```text
项目层  index-first-project-kickoff
          目录契约 / 索引契约 / 图示契约 / 初始化 Prompt / 工具链（Covenant/AOCI/XERJ）
          团队契约模板（项目层落地：验收阶梯 L0–L6、A1–A8 审计）
              │ 同一套团队契约；项目层负责“落地成文件”
              ▼
团队层  agent-team
          建队：org.json / 角色 / 写域 / 路由 / maintain 校验器 / 成员工作区
          运行：派发 / 测量密封 / 单向门 / 验收 / 证据 / 手动节拍
              │ 可选增量，不默认启用
              ▼
L1 层   agent-team-emergence-spec
          六机制 / 指标字典 / 状态机 / 灰度 / 回滚
```

## 2. 每层职责

| 层 | skill | 回答 | 不回答 |
|---|---|---|---|
| 项目层 | `index-first-project-kickoff` | 项目怎么组织：目录/索引/图示/初始化/工具链；团队契约怎么落地成 `AGENTS.md` | 团队日常怎么派发/验收/测量 |
| 团队层 | `agent-team` | 团队怎么建、怎么跑：角色/写域/派发/证据/风险/验收/成员工作区 | 项目目录/索引/图示/工具链 |
| L1 层 | `agent-team-emergence-spec` | 在可靠团队之上，哪些涌现机制可选、怎么测/灰度/回滚 | 基础团队规则（回 `agent-team`） |

## 3. 为什么保留两个 skill，而不是物理合并

- `index-first` 带 Covenant/AOCI/XERJ 项目工具链与目录/索引/图示契约（9 refs）；`agent-team` 带建队/运行（9 refs）。物理合并会变成 200+ 行、18 refs 的巨型 skill，且“项目初始化”和“团队日常运行”生命周期不同。
- 但两者共享**同一套团队契约**：`index-first/references/team-contract.md` 是这套契约的“项目层落地模板”；通用运行规则以 `agent-team` 为准。
- 所以：**一个方法，两个层；不是两个方法，也不是一个 skill 的两份副本。**

## 4. 共享契约的归属

| 内容 | 归属 | 其它位置 |
|---|---|---|
| L1–L12 派发不变量、L0–L6 验收阶梯、A1–A8 审计、记忆/工作区接口 | `index-first/team-contract.md`（项目层落地） | `agent-team` 的 roles/evidence/verification/member-workspace 提供运行规则；不重复定义 |
| org.json/角色/写域/路由/maintain 校验器 | `agent-team/bootstrap-*` | `index-first` 只引用，不复制 |
| 证据/风险/验收/测量纪律 | `agent-team` 的 evidence/risk/verification/measurement | `index-first` 的 team-contract 只保留项目验收阶梯与审计编号 |
| 六机制/指标/状态机/灰度 | `agent-team-emergence-spec` | 基础规则回 `agent-team` |

## 5. 使用顺序

1. 新项目：先 `index-first-project-kickoff` 做项目层（目录/索引/图示/团队契约/工具链）；
2. 团队落地：用 `agent-team` 的 `bootstrap-*` 建 org/角色/工作区/校验器；
3. 运行：`agent-team` 的 roles/evidence/risk/verification/measurement/member-workspace；
4. 可选：`agent-team-emergence-spec` 的六机制（默认 off）。

## 6. 边界规则

- 项目层规则 → `index-first`；团队运行规则 → `agent-team`；出现同一规则时，以更靠近“运行期”的那个为准，另一处只引用。
- 修改 `team-contract.md` 时，必须同时检查 `agent-team` 的运行规则是否已定义同一件事；有则改成引用。
- 新增 skill 前先看 [SKILL-MAP.md](SKILL-MAP.md) 与 [NAMING.md](NAMING.md)。

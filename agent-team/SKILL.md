---
name: agent-team
description: Use when a blank or half-built project must become a resident agent team with local specs — 多阶段多 agent 初始化：骨架/文档、组织/工作区、索引/工具、验收；不用于运行时派发/验收、单 agent 小任务。
whenToUse: 空白/半空项目初始化团队与规范；存量项目补齐文档与组织；给团队换一套可验收的规范。
---

# Agent 团队初始化（多阶段，多 agent）

这是一次性初始化，不是运行时手册。初始化完成后，团队读目标项目里的 `AGENTS.md` 与 `docs/team/*`，不再读本 skill。

## 第一屏

1. 先读 [references/10-campaign.md](references/10-campaign.md)：阶段、门禁、状态文件、多 agent 分工。
2. 按阶段读：[20-project](references/20-project.md) → [30-team](references/30-team.md) → [40-index-tools](references/40-index-tools.md) → [50-acceptance](references/50-acceptance.md)。
3. 科研/涌现可选：[90-research](references/90-research.md)、[91-emergence](references/91-emergence.md)（默认不启用）。
4. 一次只做一个阶段；前一段门禁不过，不启下一段。

## 何时用 / 不用

- 用：空白/半空项目初始化团队与规范；存量项目补齐文档与组织；给团队换一套可验收的规范。
- 不用：日常派发/验收/证据/风险/节拍（读目标项目 `docs/team/*`）；单 agent 小任务；只改一个文件；纯问答。

## 完成是什么（15 份文档）

初始化完成的判据：目标项目里存在并验收通过以下文档（规范见 [20-project](references/20-project.md)）：

1. 根 `README.md` · 2. `AGENTS.md` · 3. `docs/README.md` · 4. 每个一级目录 `README.md` · 5. `agents/org.json` · 6. `agents/roles/<id>/ROLE.md` · 7. `agents/members/<id>/WORKSPACE.md` + `README.md` · 8. `agents/routing.md` · 9. `docs/team/*` · 10. `docs/tools/*` · 11. `docs/decisions/*` · 12. `docs/team/acceptance.md` · 13. `scripts/check-*` 与 `agents/maintain.mjs` · 14. `agents/init-state.json` · 15. `agents/init-report.md`

## 五阶段

| 阶段 | 谁做 | 产物 | 完成判据 |
|---|---|---|---|
| 0 评估与计划 | Leader/Orchestrator | `init-plan.md`、`init-state.json` | 计划确认；state schema 合法 |
| 1 骨架与文档 | project-initializer | README/AGENTS/docs/每目录 README | check-docs 通过；0 占位符 |
| 2 组织与工作区 | team-initializer + 每个 Member | org.json/ROLE/routing/AGENTS/工作区 | maintain errors=0；成员回执 |
| 3 索引与工具 | docs-index-initializer | 索引基线/工具文档/检查脚本 | verify 通过；工具状态真实 |
| 4 验收与交接 | verifier（不写文档者） | init-report/验收记录 | 15 份文档全 PASS；用户签收 |

## 不能单 agent one-go

- 内容量超出单次上下文；写域不同；验收必须独立；成员工作区由成员本人写；中断后要能续跑。
- 保证方式：阶段门禁（[10-campaign](references/10-campaign.md)）、多写者分域（[30-team](references/30-team.md)）、独立 verifier（[50-acceptance](references/50-acceptance.md)）、状态文件（`agents/init-state.json`）。

## 成员不读本 skill

- 成员读目标项目生成的 `AGENTS.md`、`docs/team/*`、自己的 `ROLE.md` 与 `WORKSPACE.md`。
- 本 skill 只给初始化者用；初始化结束后可从库中停用。

## 输入（初始化前必须拿到）

- 项目路径与现状：空白/半空、已有文档、已有团队目录。
- 目标约束：技术栈、团队规模、是否有架构边界、工程或科研、语言习惯。
- 工具可用性：Covenant/AOCI/XERJ 能否安装与运行；不可用记缺口。
- 用户禁止项：不覆盖已有文件、最小改动、时间盒。
- 完成定义：默认用 15 份文档；用户另有定义则写入计划。

## 状态文件与暂停恢复

- `agents/init-state.json` 记录五阶段、owner、产物、gate、blockers。
- 中断后从第一个非 `done` 阶段续跑；`blocked` 写原因与解阻条件。
- 每段结束跑 [validate-init-state.py](scripts/validate-init-state.py)；跳阶段即失败。

## 反模式

- 一个 agent 从阶段 0 跑到阶段 4。
- 跳过阶段 3 直接写运行时手册。
- 复制空模板不填项目事实。
- 验收由写文档的人自己做。

## 路由

| 要做的事 | 读 |
|---|---|
| 阶段/门禁/状态/多 agent 分工 | [references/10-campaign.md](references/10-campaign.md) |
| 骨架与文档体系（含 15 份文档规范） | [references/20-project.md](references/20-project.md) |
| 组织/角色/写域/工作区/路由 | [references/30-team.md](references/30-team.md) |
| 索引基线/工具接入/检查脚本 | [references/40-index-tools.md](references/40-index-tools.md) |
| 验收/交接/冷启动/签收 | [references/50-acceptance.md](references/50-acceptance.md) |
| 科研 kit（可选） | [references/90-research.md](references/90-research.md) |
| 涌现层（可选） | [references/91-emergence.md](references/91-emergence.md) |

## 边界

- 本 skill 只做初始化；运行规则在目标项目 `docs/team/*`。
- 用户汇报格式按 name 加载 `plain-user-brief`；维护本库按 name 加载 `skill-library-maintenance`。

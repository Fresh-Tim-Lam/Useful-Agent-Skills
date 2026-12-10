# 10 战役：阶段、门禁、状态、分工

> 何时读：初始化开始前，或换会话续跑时。
> 读完回：[../SKILL.md](../SKILL.md)

**读者**：Leader/Orchestrator；需要判断「下一步做什么、谁做、算不算完成」的人。

## 做什么
1. 写 `agents/init-plan.md`：项目现状、目标约束、团队规模、工具可用性、风险、禁止项。
2. 建 `agents/init-state.json`：五阶段、owner、产物、门禁状态。
3. 按阶段派发：0→1→2→3→4；前一段门禁未过不启下一段。
4. 每段结束更新 state，并跑 [../scripts/validate-init-state.py](../scripts/validate-init-state.py)。

**状态文件 `agents/init-state.json`**：
- 必填：`campaign_version`、`project`、`stages`（5 个，id 0–4）、`blockers`、`updated_at`。
- 每段字段：`id`/`name`/`owner`/`status`/`artifacts`/`gate`；status ∈ `pending|in_progress|blocked|done|skipped`。
- 恢复：从第一个非 `done` 续跑；`skipped` 写理由进 `init-report.md`；三条硬规则：不跳阶段、状态与磁盘一致、verifier 不写文档。

## 多 agent 分工
| agent | 阶段 | 交回 |
|---|---|---|
| Leader/Orchestrator | 0 + 调度 | 计划、state、每段门禁记录 |
| project-initializer | 1 | 文件清单、check-docs 输出 |
| team-initializer | 2 | 角色表、写域矩阵、errors=0 |
| docs-index-initializer | 3 | verify 输出、工具状态 |
| verifier | 4 | PASS/FAIL 清单、init-report |
| 每个 Member | 2 内 | 自己的工作区回执 |

## 下一步
[20-project.md](20-project.md)（阶段 1）。

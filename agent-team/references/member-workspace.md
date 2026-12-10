# 成员工作区：每人一个规范/文档目录

> 目标：每个 agent 成员有稳定、可审计的个人工作区，**不靠会话记忆**；角色规范、当前焦点、交接、笔记都落在磁盘上。
> 返回 [SKILL.md](../SKILL.md)

## 1. 与记忆卡的分工

| 载体 | 性质 | 写什么 |
|---|---|---|
| `team/memory/<member>.md` | 运行时、有界、会被注入 | 已确认事实（带证据）、失败路径、留下的坑、被推翻的假设 |
| `agents/members/<member>/` | 项目内、durable、可读可 diff | 岗位规范索引、当前焦点、交接记录、笔记、未决问题、链接 |
| `agents/roles/<role>/ROLE.md` | 岗位契约（若项目采用） | 职责/边界/写域/验收/禁忌；角色层，不随成员退役消失 |

**不要复制同一事实两份**：工作区放索引/链接/上下文；记忆卡放有界结论。交接时先更新工作区，再把结论摘要写记忆卡。

## 2. 目录约定

默认路径（项目可在 `AGENTS.md`/`org.json` 声明等价路径）：

```text
agents/members/<member-id>/
  README.md          # 必填：身份/角色/领域/写域/当前焦点/交接/索引
  AGENTS.md          # 可选：个人作业规范/检查单
  notes/             # durable 笔记：YYYY-MM-DD-<slug>.md；追加不改写
  scratch/           # 临时产物：gitignored；任务结束清空，不作交付
```

若项目已采用 `agents/roles/<role-id>/` 作为岗位目录，可**复用同一目录**作为成员工作区，增加 `WORKSPACE.md` 作为索引；不要再建第二棵树。

## 3. README 必填字段

```text
成员：<member-id>（平台 target）
角色：<role-id> / <中文名>
领域：<domain>
写域：<路径前缀列表，与 org/任务板一致>
当前焦点：<task ids + 一句话目标>
最近交接：<日期 / 从谁 / 给谁 / 状态>
未决问题/风险：<链接或一句话>
索引：<ROLE.md / 任务板 / 记忆卡 / 关键笔记>
最后更新：<YYYY-MM-DD>
```

## 4. 所有权与写入

- **本人单写**：成员写自己的 `README.md`、`notes/`、`scratch/`；其他成员只读。
- **Lead 例外**：可追加交接/退役说明，但不替成员编造工作记录。
- **组织文件仍单写**：`agents/org.json`、roster、索引由 Lead/Orchestrator 单写；成员通过回报更新自己那一行。
- **交付物不放 scratch**：scratch 只放临时/可丢弃产物；交付物放项目约定位置（artifacts/、docs/、代码目录）。

## 5. 生命周期

| 阶段 | 动作 |
|---|---|
| spawn / 上岗 | 建目录 + README（或 WORKSPACE.md）；把路径写进 roster 与任务 briefing |
| 执行中 | 开始/结束时更新“当前焦点”；重要取舍写 `notes/`；scratch 定期清 |
| 交接 | 六字段（状态/改动/证据/风险/下一步/记忆写入）+ 更新 README“最近交接” |
| 退役 | 不删除：移入 `agents/archive/<member>-<date>/` 或标 `archived`；从活跃 roster 移除 |

## 6. 校验（可放进 maintain.mjs / 人工审计）

- [ ] 每个活跃成员有 `README.md`（或 `WORKSPACE.md`），含 §3 必填字段；
- [ ] `README.md` 的写域与 org/任务板一致；
- [ ] `scratch/` 已被 `.gitignore` 忽略，且没有交付物；
- [ ] 活跃成员的“当前焦点”指向真实 task id；
- [ ] 退役成员的工作区已归档，未从磁盘删除；
- [ ] 没有把 `team/memory` 当工作区、或把工作区当第二份 org.json。

## 7. 反模式

| 症状 | 问题 |
|---|---|
| 成员所有记录只在会话/记忆卡里 | 会话结束即丢，无法审计 |
| 工作区变成第二份 `org.json` | 两套编制，漂移后无人知道哪份为准 |
| 多人写同一个成员工作区 | 静默覆盖，责任不清 |
| 把 scratch 当交付目录 | 清理即丢证据 |
| README 长期不更新 | “当前焦点”失真，交接靠猜 |
| 退役即删目录 | 历史与审计链断裂 |

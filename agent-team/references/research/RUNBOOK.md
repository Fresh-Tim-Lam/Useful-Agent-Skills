# RUNBOOK：新工作区 0→1 启动清单（Lead 视角）

> 目标：在一个空/半空工作区，30–60 分钟内恢复“可跑实验、可审计、可交接”的团队范式。
> 前置：已安装 `~/.agents/skills/research-team-bootstrap`（或拿到同名文件夹）。

## 0 判断要不要用本包

适合：需要多角色协作、有实验/结论/审计/文档、需要长期维护的科研/工程工作区。
不适合：一次性脚本、纯个人临时笔记、没有验证需求的玩具仓库。

## 1 先看新工作区现状

1. 列出顶层目录与 git 状态；确认是否已有代码/数据/文档；
2. 确认 Python 解释器（写进 AGENTS.md 的 `{{PYTHON_PATH}}`）；
3. 确认旧库/归档路径（只读），写进 `{{ARCHIVE_REPO}}`。

## 2 建骨架

```powershell
pwsh -File bootstrap/bootstrap.ps1 -Workspace "D:\path\to\workspace" -InitGit
```

- 只建目录 + 模板；不覆盖已有内容（除非 `-Force`）。
- 已有工作区只想补目录：用 `bootstrap/scaffold.ps1`。

## 3 填三个最小事实

1. `AGENTS.md` 的 `{{...}}` 占位符；
2. `docs/workspace/PAPER_MAINLINE.md`：主线目标 + 保留/剔除清单；
3. `docs/workspace/TEAM_MIGRATION.md`：本次团队角色与写域（或按 `team/roster.json` 裁剪）。

## 4 spawn 团队（建议顺序）

1. **fairness-auditor**：先到位，定义门禁与审计件路径；
2. **docs-organizer**：建 `docs/README.md` 索引（100% 登记、断链 0）；
3. **aoci-maintainer**：AOCI Fresh Bootstrap（或明确“最小索引待补”计划）；
4. **math-modeler / log-writer / efficiency-assessor**：按项目需要；
5. **file-organizer**：目录职责与副产物规则（有需要时）。

角色提示词：在 `references/01–07` 每篇末尾，含 `<workspace>` 占位符；复制进 `spawn_teammate` 的 prompt，按角色逐一 spawn。

## 5 第一次“空实验”闭环（必做）

目的：验证门禁真的能跑，而不是等真实验才发现流程断了。

1. Lead 写一个最小 PreRun（1 个假设、1 个判据、1 次运行预算）；
2. fairness-auditor 审计 PreRun（PASS/条件 PASS/FAIL）；
3. 跑一次可复现的小实验（可用脚本 sleep/echo 模拟）；
4. 做一次 A/A 双跑（或说明为何不适用）；
5. 写未追认报告 → 审计 → 追认；
6. 记录到实验账本。

**通过判据**：审计件有 sha、报告有证据路径、账本有登记、A/A 有结论；缺一不算通过。

## 6 团队运行时

- 记忆卡：每个核心角色一张（模板 `templates/memory/lead.md`，其他角色可同构）；
- 任务板：用 `team_task_create` 建首批任务（owner/写域/依赖）；
- 每日日志：log-writer 按 `templates/DAILY_LOG.md.template` 写；
- 预算：efficiency-assessor 按 `templates/BENCHMARK.md.template` 记；
- 文档：docs-organizer 维护 `docs/README.md`；新增文件当天登记。

## 7 同步与归档策略（默认）

- **主工作区**：日常工作区，提交到工作分支；
- **归档/旧库**：只读；需要时由 Lead/用户明确指令后再同步；
- 不自动把新工作区覆盖旧库 main；若旧库是“main 本地库”，由用户下令再合入。

## 8 验收清单

- [ ] 目录骨架与 `AGENTS.md` 就位，占位符已填；
- [ ] `docs/README.md` 100% 登记、断链 0；
- [ ] 团队 roster 与实际 spawn 的成员一致；
- [ ] AOCI 有最小索引或明确的 bootstrap 计划；
- [ ] 空实验闭环 PASS；
- [ ] git 初次提交完成，工作树 clean；
- [ ] 用户沟通/日志/预算模板被实际使用过一次。

# 30 组织、角色与工作区

> 何时读：阶段 2，建 org.json/ROLE/routing/AGENTS 与成员工作区。
> 读完回：[../SKILL.md](../SKILL.md)

**读者**：team-initializer；每个 Member（初始化自己的工作区）。

## 做什么
1. 定层与角色：Owner（人类）→ Orchestrator → Lead → Specialist。
2. 写 `agents/org.json`：角色、层级、写域、协议；写域 glob 互斥。
3. 写 `agents/roles/<id>/ROLE.md`：六节（身份/职责边界/写域/交付标准/交接格式/禁忌）。
4. 写 `agents/routing.md`：改动位置 → 唯一角色。
5. 写根 `AGENTS.md`：L1–L12 / L0–L6 / A1–A8 与项目化命令。
6. 成员本人写 `WORKSPACE.md`、个人 `README.md`、`notes/`、`scratch/` 并交回回执。

## 产物
`org.json`、`ROLE.md`、`routing.md`、`AGENTS.md`、每成员工作区；`agents/maintain.mjs`。

## 完成判据
- `maintain.mjs` errors=0；先造坏样例证明会判红。
- 每个成员交回：字段齐、写域确认、文件清单。
- 写域无重叠；路由无未归属目录。

## 模板与提示词
- 模板：[maintain.mjs](../templates/agents/maintain.mjs.template)、[member-lifecycle](../templates/docs/team/member-lifecycle.md.template)。
- 提示词：[team-init](../prompts/team-init.prompt.md)、[member-init](../prompts/member-init.prompt.md)。

## 下一步
[40-index-tools.md](40-index-tools.md)（阶段 3）。

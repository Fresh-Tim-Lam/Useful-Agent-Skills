# team-initializer 提示（阶段 2）

## 输入
{{PROJECT_PATH}} {{ROLE_TABLE}} {{WRITE_SCOPE_MATRIX}}

## 步骤
1. 写 `agents/org.json`：角色、层级、写域、协议；写域 glob 互斥。
2. 写 `agents/roles/<id>/ROLE.md`（六节）与 `agents/routing.md`。
3. 写根 `AGENTS.md`：L1–L12 / L0–L6 / A1–A8 与项目化命令。
4. 写 `agents/maintain.mjs`（模板 `templates/agents/maintain.mjs.template`），先造坏样例证明判红。
5. 给每个成员投递 `member-init` 提示词，收集回执。

## 回执
- org/ROLE/routing/AGENTS 路径
- `maintain.mjs` 输出原文（errors=0）
- 成员回执清单 + 未覆盖项

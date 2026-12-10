# README_FIRST —— 收到这个文件夹的 Lead 从这里开始

> 你不是在读一个普通文档包。这是一套**科研团队启动器**（kit / 种子）。
> 目标：把当前工作区（**空的或已有的都行**）变成一个“可跑实验、可审计、可交接”的科研工作区。
> 原则：**先检查、再动手；不覆盖已有文件；不伪造 AOCI/XERJ 状态；不确定就登记待办并问用户。**

## 一句话触发

用户只需要说类似：

> “看这个文件夹，按 README_FIRST 执行：初始化/完善工作区并搭建团队。”

你就按下文执行，不需要用户再解释。

## 第 0 步：先自检（必须做）

1. 确认当前工作区路径、是否有代码/数据/文档、git 状态、未提交改动；
2. 判断类型：
   - **空/近空工作区** → 走“新建项目”；
   - **已有项目** → 走“完善现有项目”（不覆盖，只补缺）；
   - **已有团队/规范** → 只做 gap 检查，不重建。
3. 检查可用的 MCP/工具（AOCI、XERJ、数据库等）；没有的记入待办，**不要假装配置成功**。

## 第 1 步：建/补目录与入口

```powershell
powershell -File bootstrap/bootstrap.ps1 -Workspace "<当前工作区>" -Mode auto -InitGit
```

- `-Mode auto`（默认）：空工作区按 fresh；已有内容按 merge（只补缺、不覆盖）；
- `-Mode merge`：只创建缺失目录/文件；已存在的 AGENTS/README/docs/README 不覆盖；
- `-Mode fresh`：只允许空/近空工作区；非空会拒绝；
- 生成/更新后看 `docs/workspace/BOOTSTRAP_REPORT.md`（做了什么、跳过了什么、还缺什么）。

## 第 2 步：搭建团队（Lead 手动 spawn，脚本不替你 spawn）

1. 先读 `references/01_audit_and_gates.md` 的审计员提示词，spawn **fairness-auditor**；
2. 再按 `references/02_docs_structure.md` spawn **docs-organizer**（建 docs 索引）；
3. 按 `references/03_aoci_bootstrap.md` spawn **aoci-maintainer**（AOCI 配置）；
4. 按项目需要补 math-modeler / log-writer / efficiency-assessor / file-organizer；
5. 每个角色 prompt 在 references 对应文件末尾，把 `<WORKSPACE>` 替换成真实路径。

> 团队是 **spawn 出来的**，不是文件夹复制出来的；kit 提供的是角色提示词和写域。

## 第 3 步：配置 AOCI / XERJ（按 08）

读 [工具配置](references/08_tooling_setup.md)：

- AOCI：确认根 aoci*.txt / .aoci/；没有就按 `references/03_aoci_bootstrap.md` 走 Fresh Bootstrap；
- XERJ：确认代码检索 MCP 是否可用；可用则登记仓库，不可用则写 `docs/workspace/TOOLING_STATUS.md` 待办；
- 其它 MCP/数据库同理：**实测为准，不写假状态**。

## 第 4 步：验证（必做，否则不算完成）

按 `references/RUNBOOK.md` §5 跑一次“空实验闭环”：
PreRun → fairness-auditor 审计 PASS → 执行 → A/A → 未追认报告 → 审计 → 追认 + 账本登记。

## 交付给用户时，至少汇报

- 工作区类型（空/已有/已有团队）与选择模式；
- 生成了哪些目录/文件、跳过了哪些已有文件、备份在哪；
- 团队实际 spawn 了哪些角色、各自写域；
- AOCI / XERJ / MCP 的真实状态（PASS / 待办 / 不可用）；
- 空实验闭环结果（PASS/FAIL）与下一步。

## 红线

- 不覆盖用户已有文件；覆盖前必须备份并说明；
- 不伪造 AOCI/XERJ/审计 PASS；
- 不跳过审计直接宣布结论；
- 不确定时停下问用户，而不是猜。

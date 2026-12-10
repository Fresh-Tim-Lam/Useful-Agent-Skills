---
name: research-team-bootstrap
description: Use when a **research project** (new or existing) must be turned into an auditable, reproducible multi-agent workspace — 科研项目团队启动/迁移：初始化或完善目录与文档索引、搭建常驻团队（审计/文档/AOCI/建模/日志/效率）、配置 AOCI/XERJ/MCP、建立 PreRun→审计→A/A→追认门禁、记忆卡与预算口径。Research-oriented (not generic engineering scaffolding).
whenToUse: 用户给一个文件夹/一句话“看这个操作/按这个初始化/迁移团队”时；或新科研项目开工、旧项目要补团队与审计范式时。
---

# 科研团队启动器（research-team-bootstrap）

**用途**：把一个成熟的多 agent 科研团队工作范式，装进一个空/半空工作区，**即开即用**。
**不包含**：项目数据集、代码、实验产物（这些由新工作区自带或另行迁移）；本包只管**团队、协议、目录、门禁**。

## 包里有什么

- **[README_FIRST.md](README_FIRST.md)**：收到文件夹的 Lead 从这里开始（自检/空 vs 已有/步骤/交付）。
- **[PROMPT_TO_LEADER.md](PROMPT_TO_LEADER.md)**：可直接粘给新 Lead 的启动提示词。
- `bootstrap/bootstrap.ps1`：建目录骨架、复制模板、生成团队占位、可选 git init；`-Mode auto|fresh|merge`（默认 auto：空=fresh、非空=merge，不覆盖）。
- `bootstrap/scaffold.ps1`：只建目录骨架（无模板覆盖，适合已有工作区）。
- `references/01–07`：审计/文档/AOCI/建模/沟通日志/预算/目录 七个角色的职责、流程、角色提示词。
- [RUNBOOK](references/RUNBOOK.md)：新工作区 Lead 的 0→1 启动清单。
- [设计/分工记录](references/00_kit_design.md)：包结构与各角色分工（内部参考）。
- `templates/`：AGENTS、README、docs README、日志、预算、team roster、memory 模板（Markdown 模板扩展名为 `.md.template`，避免被当普通文档解析）。

## 快速启动（新工作区 Lead）

1. 复制整个 `research-team-bootstrap/` 到新工作区外的临时目录（或直接从这里读）。
2. 运行：
   ```powershell
   pwsh -File bootstrap/bootstrap.ps1 -Workspace "D:\path\to\new-workspace" -InitGit
   ```
3. 打开新工作区，按 `references/RUNBOOK.md`：
   - 先读 `AGENTS.md` 和 `references/01_audit_and_gates.md`（门禁）；
   - 按 `templates/team_roster.json` 用 **角色提示词** spawn 核心团队；
   - 让 docs-organizer 建 `docs/README.md` 索引、aoci-maintainer 建 AOCI 最小索引；
   - 跑一次“空实验冒烟”（PreRun→审计→执行→A/A→报告→追认）验证流程。
4. 团队就位后，再导入代码/数据/实验，按既有写域开工。

## 核心角色（按需精简，但建议至少 4 个）

| 角色 | 职责 | 参考 |
|---|---|---|
| Lead | 编排/派活/最终裁决/同步 GitHub | 本 SKILL + RUNBOOK |
| fairness-auditor | 独立审计门禁、追认 | [01](references/01_audit_and_gates.md) |
| docs-organizer | 文档索引/结构/断链 | [02](references/02_docs_structure.md) |
| aoci-maintainer | AOCI 治理索引 | [03](references/03_aoci_bootstrap.md) |
| math-modeler | 建模与主张审查 | [04](references/04_modeling_and_claims.md) |
| log-writer | 用户沟通/日志/总结 | [05](references/05_communication_and_logs.md) |
| efficiency-assessor | 预算/墙钟/基准 | [06](references/06_budget_and_benchmarks.md) |
| file-organizer | 目录结构/副产物清理 | [07](references/07_folder_scaffold.md) |

## 硬规则（新团队必须继承）

1. **用户沟通**：优先按 `plain-user-brief`（若可用）；事实直接答；过程/研究讲逻辑链；状态/决策才结论先行；术语首现翻译、数字带含义（kit 内兼容副本见 [05]）。
2. **实验门禁**：PreRun（机制先验/判据/预算）→ 审计 PASS → 执行 → A/A → 结果报告 → 追认；没审计不算结论（详见 [01]）。
3. **证据分级**：观察/推断/未知分开；负结果保留；禁止把“软罚 fitness”说成“可行解”（详见 [04]）。
4. **写域隔离**：每个 agent 只写自己片区；移动/删除需 Lead 批准并留记录。
5. **目录职责**：建模文档唯一 `modeling/`；审计规范 `docs/AUDIT/`；审计记录 `docs/audits/`；工作区元文档 `docs/workspace/`；输出只在 `experiments/<批次>/`（详见 [07]）。
6. **AOCI**：根 aoci*.txt + `.aoci/` 由 aoci-maintainer 统一维护；新库按 [03] Fresh Bootstrap（详见 [03]）。
7. **预算口径**：报告 FSE/evals、s/FSE、机器与并行方式；A/A 噪声要披露（详见 [06]）。

## 验证包是否装好

- 目录存在且 `docs/README.md` 能登记全部 docs 文件、断链 0；
- `team/roster.json`（或模板生成）列全角色；
- 跑一次最小 PreRun 审计闭环，fairness-auditor 能给出 PASS/条件 PASS；
- AOCI 有最小索引或明确 bootstrap 计划。

## 边界

- 本包**不保证**项目结果正确；它只保证**团队工作方式**可复制。
- 若项目内已有 `docs/specs/` 规范，以项目内规范为权威；本包是种子/模板。
- 不把旧仓库的臃肿历史/大文件带进新工作区；新工作区只放当前主线。
- 角色数量按项目规模裁剪；研讨/辩论等临时角色不要常驻。

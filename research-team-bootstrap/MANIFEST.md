# MANIFEST — research-team-bootstrap v1.0

> 来源：TN_PDN 工作区（2026-11-26）团队范式打包。
> 安装位置：`C:\Users\<user>\.agents\skills\research-team-bootstrap\`
> 性质：**团队工作方式种子**，不包含项目代码/数据/实验产物。

## 文件

| 路径 | 用途 |
|---|---|
| `SKILL.md` | skill 入口（触发条件 + 快速启动 + 硬规则） |
| `README_FIRST.md` | 收到文件夹的 Lead 从这里开始 |
| `PROMPT_TO_LEADER.md` | 可直接粘贴给新 Lead 的启动提示词 |
| `references/08_tooling_setup.md` | AOCI/XERJ/MCP 盘点与配置 |
| `MANIFEST.md` | 本清单 |
| [references/00_kit_design.md](references/00_kit_design.md) | 包设计/分工记录（内部参考） |
| `bootstrap/scaffold.ps1` | 只建目录骨架（幂等、支持 -WhatIf） |
| `templates/aoci_contract.md` | AGENTS 的 AOCI 区块模板 |
| `references/01_audit_and_gates.md` | 审计/门禁/追认/写域 + 审计员提示词 |
| `references/02_docs_structure.md` | 文档结构/索引/命名 + 文档员提示词 |
| `references/03_aoci_bootstrap.md` | AOCI 合同/bootstrap + AOCI 提示词 |
| `references/04_modeling_and_claims.md` | 建模/主张分级/硬可行 vs 软罚 + 建模提示词 |
| `references/05_communication_and_logs.md` | 用户沟通/日志/总结 + 日志提示词 |
| `references/06_budget_and_benchmarks.md` | FSE/预算/墙钟/A/A + 效率提示词 |
| `references/07_folder_scaffold.md` | 目录职责/副产物 + 文件组织提示词 |
| [references/RUNBOOK.md](references/RUNBOOK.md) | 新工作区 0→1 启动清单 |
| `templates/AGENTS.md.template` | 根 AGENTS 模板 |
| `templates/README.md.template` | 根 README 模板 |
| `templates/docs_README.md.template` | docs 总索引模板 |
| `templates/DAILY_LOG.md.template` | 日志模板 |
| `templates/BENCHMARK.md.template` | 预算模板 |
| `templates/team_roster.json` | 核心角色/写域/提示词索引 |
| `templates/memory/lead.md` | Lead 记忆卡模板 |
| `bootstrap/bootstrap.ps1` | 建骨架+模板+git init |

## 依赖

- Windows PowerShell 5.1+（已实测）或 PowerShell 7+ / pwsh（跨平台）；
- git（可选，`-InitGit` 时用）；
- 不依赖任何 Python 包/数据集。

## 版本/变更

- v1.0（2026-11-26）：从 TN_PDN 团队范式初版打包；7 角色参考 + 模板 + bootstrap。

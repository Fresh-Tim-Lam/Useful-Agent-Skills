# 科研团队启动器（research-team-bootstrap）设计稿 v1

> 目标：把成熟科研团队的团队工作范式打包成**可移植 skill / 文件夹**。用户把文件夹放到新工作区，新工作区的 Lead 按 SKILL/README 执行，就能“即开即用”地恢复：团队角色、协议门禁、文档结构、AOCI、记忆卡、任务板、审计与预算口径。
> 最终安装位置：`<user>\.agents\skills\research-team-bootstrap\`（用户级 skill，跨项目可用）。
> 本 staging 目录只用于协作编写，编写完成由 Lead 组装、校验、安装。

## 1 最终包结构（目标）

```
research-team-bootstrap/
  SKILL.md                         # 触发条件 + 新工作区启动步骤（≤150 行）
  MANIFEST.md                      # 文件清单/版本/依赖
  references/
    01_audit_and_gates.md          # 审计/门禁/追认/写域/证据规则 + 审计员角色提示词
    02_docs_structure.md           # 文档结构/索引/命名/落点 + 文档组织员角色提示词
    03_aoci_bootstrap.md           # AOCI 合同/bootstrap/最小索引/禁写规则 + AOCI 角色提示词
    04_modeling_and_claims.md      # 建模文档/主张分级/硬可行 vs 软罚 + 建模角色提示词
    05_communication_and_logs.md   # 用户沟通/日志/总结/迁移日志 + 日志角色提示词
    06_budget_and_benchmarks.md    # FSE/evals/墙钟/A/A/预算表 + 效率角色提示词
    07_folder_scaffold.md          # 目录职责/空目录/无用副产物 + 文件组织角色提示词
    RUNBOOK.md                     # 新工作区 0→1 启动清单（Lead 视角）
  templates/
    AGENTS.md.template
    README.md.template
    docs_README.md.template
    DAILY_LOG.md.template
    BENCHMARK.md.template
    team_roster.json
    memory/lead.md
  bootstrap/
    bootstrap.ps1                  # 建目录/复制模板/写 AGENTS/README/团队占位/git init
    scaffold.ps1                   # 只建目录骨架（由 file-organizer-2 提供）
```

## 2 分工（每人只写自己的文件，不改他人）

- fairness-auditor → `references/01_audit_and_gates.md`
- docs-organizer → `references/02_docs_structure.md` + `templates/README.md.template` + `templates/docs_README.md.template`
- aoci-maintainer-2 → `references/03_aoci_bootstrap.md` + `templates/aoci_contract.md`
- math-modeler → `references/04_modeling_and_claims.md`
- log-writer → `references/05_communication_and_logs.md` + `templates/DAILY_LOG.md.template`
- efficiency-assessor → `references/06_budget_and_benchmarks.md` + `templates/BENCHMARK.md.template`
- file-organizer-2 → `references/07_folder_scaffold.md` + `bootstrap/scaffold.ps1`（只建目录骨架，不写业务内容）
- Lead → `SKILL.md`、`MANIFEST.md`、`templates/AGENTS.md.template`、`templates/team_roster.json`、`templates/memory/lead.md`、`bootstrap/bootstrap.ps1`、汇总校验与安装。

## 3 每份参考文件必须包含

1. **本角色职责**（新工作区里该角色做什么/不做什么/写域边界）；
2. **可复用角色启动提示词**（一段可直接 spawn_teammate 的 prompt，含工作区路径占位符）；
3. **关键流程/判据**（门禁、检查清单、模板）；
4. **禁止事项**（防越权、防伪重复、防过度声称）。

## 4 共同约束

- 不写死当前实验数字（除示例可标注“示例”）；不复制旧库臃肿内容；不包含大文件；
- 中文为主，术语在第一次出现时解释；
- 只写自己的 staging 文件；不修改 `docs/README.md`/`组织规范`（组装后由 docs-organizer 统一登记）；
- 完成后回报 Lead：路径、行数、关键内容、是否可安装。

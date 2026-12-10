# 20 项目骨架与文档体系

> 何时读：阶段 1，建立目录与文档。
> 读完回：[../SKILL.md](../SKILL.md)

**读者**：project-initializer；之后维护文档的成员。
## 做什么
1. 建一级目录骨架；每个目录写 `README.md`；docs/team、docs/tools、docs/decisions 三份子目录 README 用对应模板生成。
2. 写根 `README.md`：项目是什么、如何与 agent 协作、入口链接。
3. 写 `docs/README.md`：全部文档的登记与职责。
4. 按 [../templates/](../templates/) 生成 15 份文档中的入口/目录/运行/工具/记录组；项目层附录见 [project/README.md](project/README.md)（原 `index-first-project-kickoff` 并入：目录/索引/图示/团队契约）。
5. 阶段 1 交付跑 [../scripts/check-placeholders.py](../scripts/check-placeholders.py)；最终态 [../scripts/check-docs.py](../scripts/check-docs.py) 留到阶段 4。

## 15 份文档规范（按组）
| 组 | 文档 | owner | 判据 |
|---|---|---|---|
| 入口 | 根 `README.md`、`docs/README.md` | project-initializer | 首屏能答「是什么/从哪开始」；索引 100% 登记、断链 0 |
| 目录 | 每个目录 `README.md`（含 docs/team、docs/tools、docs/decisions 的 README 模板） | project-initializer | 四要素（职责/文件清单/owner/何时更新）齐、首行即职责 |
| 团队 | `AGENTS.md`、`agents/org.json`、`agents/roles/<id>/ROLE.md`、`agents/members/<id>/WORKSPACE.md` + `README.md`、`agents/routing.md` | team-initializer；成员本人写工作区 | 见 [30-team](30-team.md) |
| 运行 | `docs/team/*`、`docs/team/acceptance.md` | project/team owner | 每份有 owner 与可执行判据 |
| 工具 | `docs/tools/*`、`scripts/check-*`、`agents/maintain.mjs` | docs-index-initializer | 命令可复现、状态真实 |
| 记录 | `docs/decisions/ADR-*.md`、`agents/init-plan.md`、`agents/init-state.json`、`agents/init-report.md` | Leader/verifier | 选项/结论/后果齐；state 合法 |
| 索引 | 索引基线（AOCI 或 `index` 输出） | docs-index-initializer | verify 通过 |

## 完成判据
- check-docs 通过；占位符 0 命中；每目录有 README；`docs/README` 全登记、断链 0。
- 不复制空模板：不适用段要删，项目事实要填。

## 下一步
[30-team.md](30-team.md)（阶段 2）。

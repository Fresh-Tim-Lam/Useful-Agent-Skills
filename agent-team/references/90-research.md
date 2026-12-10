# 90 科研 kit（可选）

> 何时读：项目是科研工作区，需要审计/门禁/追认/预算时；默认不启用。
> 读完回：[../SKILL.md](../SKILL.md)
**读者**：科研项目的 Leader 与科研角色成员。
## 附录入口（原 `research-team-bootstrap` 已并入）
- 总索引：[research/README.md](research/README.md)（kit 设计、审计与门禁、目录、AOCI、建模、日志、预算、scaffold、tooling、runbook）。
- 启动语：[README_FIRST.md](research/README_FIRST.md)、[PROMPT_TO_LEADER.md](research/PROMPT_TO_LEADER.md)。
- 资产：模板 [../templates/research/](../templates/research/)、脚本 [../scripts/research/](../scripts/research/)。
## 做什么
1. 用户确认启用后，在 `agents/init-plan.md` 记录「科研模式」与范围。
2. 按 [../templates/research/](../templates/research/) 建 `docs/research/` 与索引。
3. 读 [research/README.md](research/README.md) 按需进入子文件（审计/门禁、目录、AOCI、建模、日志、预算、runbook）。
4. 生成实验日志/预算/`docs/tools/aoci.md`/roster/验收科研段；工具不可用记缺口，不伪造。
5. 跑一次空实验闭环：PreRun→审计→执行→A/A→报告→追认；门禁写进 `docs/team/acceptance.md` 的 L0–L6。
## 产物
科研目录与文档索引、工具状态、空实验闭环记录。
## 完成判据
- 空实验闭环 PASS；`docs/README` 全登记、断链 0；工具状态真实。
## 下一步
回到 [50-acceptance.md](50-acceptance.md) 统一验收。

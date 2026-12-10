# 90 科研 kit（可选）

> 何时读：项目是科研工作区，需要审计/门禁/追认/预算时；默认不启用。
> 读完回：[../SKILL.md](../SKILL.md)
**读者**：科研项目的 Leader 与科研角色成员。
## 做什么
1. 复制科研模板：`docs/README`、实验日志、预算、AOCI 契约、roster。
2. 配 AOCI/XERJ；不可用就记缺口。
3. 跑一次空实验闭环：PreRun→审计→执行→A/A→报告→追认。
4. 把科研门禁写进 `docs/team/acceptance.md` 的 L0–L6。
5. 科研角色提示词按 name 参考 `research-team-bootstrap`，不复制正文。
## 可选生成步骤（默认不启用）
1. 用户确认启用后，在 `agents/init-plan.md` 记录「科研模式」与范围。
2. 按 [../templates/research-index.md.template](../templates/research-index.md.template) 建 `docs/research/` 与索引。
3. 生成：实验日志、预算、`docs/tools/aoci.md`、roster、验收科研段。
4. 需并入的 reference 组（按 name `research-team-bootstrap`）：审计与门禁、目录、预算、AOCI 引导、建模与日志；只落目标项目文档。
## 产物
科研目录与文档索引、工具状态、空实验闭环记录。
## 完成判据
- 空实验闭环 PASS；`docs/README` 全登记、断链 0；工具状态真实。
## 下一步
回到 [50-acceptance.md](50-acceptance.md) 统一验收。

# 50 验收与交接

> 何时读：阶段 4，验收 15 份文档并交接给团队。
> 读完回：[../SKILL.md](../SKILL.md)

## 读者

verifier（不在写文档链上）；Leader；用户。

## 做什么

1. 按 [20-project](20-project.md) 的清单逐项检查 15 份文档：存在、owner、判据、无占位符。
2. 跑机器检查：`check-docs.py`、`check-placeholders.py`、`maintain.mjs`、`validate-init-state.py`。
3. 做冷启动测试：只读目标项目文档，新 agent 能否接第一个任务。
4. 写 `agents/init-report.md`（模板 [../templates/init-report.md.template](../templates/init-report.md.template)）。
5. 用户签收 L6；签收后团队改读项目内 `docs/team/*`。

## 产物

验收记录、`agents/init-report.md`、缺口清单与处理结论。

## 完成判据

- 15 份文档全部 PASS；机器检查全绿；冷启动测试通过；用户签收。
- 任一缺口未关闭 → 回对应阶段，不签收。

## 下一步

交接完成：团队按 `docs/team/*` 运行；skill 停用。

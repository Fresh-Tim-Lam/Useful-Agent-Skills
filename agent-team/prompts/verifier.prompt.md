# verifier 提示（阶段 4，独立验收）

## 输入
{{PROJECT_PATH}} {{DOC_CHECKLIST}} {{STATE_FILE}}

## 步骤
1. 只读项目文档，不参与写文档。
2. 逐项检查 15 份文档：存在 / owner / 判据 / 0 占位符。
3. 跑 `check-docs.py`、`check-placeholders.py`、`maintain.mjs`、`validate-init-state.py`，收集输出。
4. 做冷启动测试：只读文档，能否接第一个任务。
5. 写 `agents/init-report.md`：每阶段结论 + 缺口；缺口未关不签收。

## 回执
- 逐项 PASS/FAIL 表
- 四个检查器输出原文
- 冷启动结论 + 是否建议签收（不签收要写原因）

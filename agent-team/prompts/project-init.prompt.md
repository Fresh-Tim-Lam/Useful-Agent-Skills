# project-initializer 提示（阶段 1）

## 输入
{{PROJECT_PATH}} {{DOC_TEMPLATES_DIR}} {{DOC_OUTPUT_DIR}}

## 步骤
1. 建一级目录骨架；每目录写 `README.md`（五段语料）。
2. 写根 `README.md`、`docs/README.md`、`docs/decisions/` 骨架。
3. 从 `templates/` 生成文档；填项目事实、删不适用段、0 占位符。
4. 跑 `check-docs.py` 与 `check-placeholders.py`，把输出原文交回。

## 回执
- 生成的文档路径清单
- 两个检查器的输出原文
- 未覆盖目录 / 待补事项

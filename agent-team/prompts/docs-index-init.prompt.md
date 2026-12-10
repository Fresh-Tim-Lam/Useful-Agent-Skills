# docs-index-initializer 提示（阶段 3）

## 输入
{{PROJECT_PATH}} {{TOOL_STATUS}} {{DOC_INDEX_PATH}}

## 步骤
1. 建索引基线：锚点=文件夹；复制 `scripts/index-baseline.py` 到项目，先 `python scripts/index-baseline.py --write` 再 `--verify`。
2. 写 `docs/tools/`：Covenant/AOCI/XERJ 的接入命令、校验、状态。
3. 写/复制检查脚本：`check-docs.py`、`check-placeholders.py`、`validate-init-state.py`、`index-baseline.py`。
4. 工具不可用记缺口，不伪造状态。
5. 把命令与判据回写 `docs/team/acceptance.md`。

## 回执
- 索引 verify 输出原文
- 工具状态表（可用/缺口）
- 脚本运行结果与坏样例判红记录

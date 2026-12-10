# 40 索引、工具与检查脚本

> 何时读：阶段 3，建立索引基线与工具接入。
> 读完回：[../SKILL.md](../SKILL.md)

## 读者

docs-index-initializer；之后维护索引与工具的成员。

## 做什么

1. 建索引基线：锚点=文件夹；把 [../scripts/index-baseline.py](../scripts/index-baseline.py) 复制到项目 `scripts/`，先 `python scripts/index-baseline.py --write`，提交前 `python scripts/index-baseline.py --verify`。
2. 按 [../templates/docs/tools/](../templates/docs/tools/) 写 `docs/tools/`：Covenant/AOCI/XERJ 的接入命令、校验方式、当前状态；提示词 [../prompts/docs-index-init.prompt.md](../prompts/docs-index-init.prompt.md)。
3. 写/复制检查脚本：`check-docs.py`、`check-placeholders.py`、`validate-init-state.py`、`index-baseline.py`。
4. 工具不可用就记缺口，不伪造状态。
5. 把命令与判据回写进 `docs/team/acceptance.md`。

## 产物

索引基线、`docs/tools/*`、检查脚本、工具状态记录。

## 完成判据

- 索引 `--verify` 通过（anchor=folder）；脚本可运行；工具状态有记录且可复现。
- 脚本对坏样例能判红。

## 下一步

[50-acceptance.md](50-acceptance.md)（阶段 4）。

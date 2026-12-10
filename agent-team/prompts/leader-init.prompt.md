# Leader 初始化提示（整段粘贴给 Leader）

## 变量
{{PROJECT_PATH}} {{PROJECT_NAME}} {{STACK}} {{MULTI_AGENT}} {{TOOLS}}

## 步骤
1. 读 `SKILL.md` 的 `references/10-campaign.md`，确认五阶段与门禁。
2. 扫描项目现状；写 `agents/init-plan.md` 与 `agents/init-state.json`（阶段 0）。
3. 按阶段派发 1→2→3→4，每段结束更新 state 并跑 `validate-init-state.py`。
4. 阶段 2 要求每个成员自己写工作区并交回回执。
5. 阶段 4 交给独立 verifier；用户签收后才算完成。

## 回执
- plan 路径 + state 路径
- 每阶段：owner / 产物 / 门禁结果
- 缺口与下一步；不得跳阶段。

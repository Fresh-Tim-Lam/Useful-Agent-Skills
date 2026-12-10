# 50 验收与交接

> 何时读：阶段 4，验收 15 份文档并交接给团队。
> 读完回：[../SKILL.md](../SKILL.md)

## 读者

verifier（不在写文档链上）；Leader；用户。

## 做什么

1. 基础检查：跑 `check-docs.py`（默认**不要求** `agents/init-report.md`）。报告未写也应 PASS。
2. 其余机器检查：`check-placeholders.py`、`maintain.mjs`、`validate-init-state.py`。
3. 核对 `agents/init-state.json` 的 `verification`：验证者会话/角色是否与写者不同；不同才可标 `independent`，否则标 `self-audit` 并写原因。
4. 做冷启动测试：只读目标项目文档，新 agent 能否接第一个任务。
5. 写 `agents/init-report.md`（模板 [../templates/init-report.md.template](../templates/init-report.md.template)），披露签收状态与独立验收字段。
6. 报告写完后跑 `check-docs.py --with-report`（别名 `--final`），再核对报告字段存在。
7. 签收：`agents/init-state.json` 的 `signoff.status` = `pending|human|delegated`；`human`/`delegated` 需 `by`+`at`。
8. 签收后团队改读项目内 `docs/team/*`。

## 独立验收规则

- `verification.mode=independent`：`verifier_session` 不能出现在 `writer_sessions` 中，`verifier_role` 不能出现在 `writer_roles` 中；做不到就改 `self-audit`。
- `verification.mode=self-audit`：必须写 `self_audit_reason`，报告必须披露「不是独立验收」。
- 单 agent 可以跑完阶段 0–4，但**不能把 self-audit 写成 independent**；这是流程约定 + 字段校验，机器不能证明真实会话身份。

## 签收规则

- 无人类在场：阶段 4 保持 `blocked`/`pending`，**不得伪造**签名；在 `blockers` 记原因。
- `delegated` 仅在用户明确授权（测试/无人值守）时合法，且 `init-report` 必须披露授权来源。
- 机器约束：`validate-init-state.py` 在阶段 4 为 `done` 而 signoff 非 `human/delegated` 时判红。
- 机器约束：阶段 4 为 `done` 时 `verification` 必须存在；`independent` 的验证者会话不得与写者会话重复，`self-audit` 必须有原因。

## 产物

验收记录、`agents/init-report.md`、签收记录、缺口清单与处理结论。

## 完成判据

- 15 份文档全部 PASS；机器检查全绿（含 `--with-report`）；冷启动测试通过；签收合法。
- 任一缺口未关闭 → 回对应阶段，不签收。

## 下一步

交接完成：团队按 `docs/team/*` 运行；skill 停用。

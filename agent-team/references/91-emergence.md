# 91 涌现层（可选）

> 何时读：团队已稳定交付，且要证明「比基线更好」时；默认 off。
> 读完回：[../SKILL.md](../SKILL.md)
**读者**：Leader + 指标 owner；默认不启用，启用前需用户确认。
## 做什么
1. 确认 L0 可靠性在跑：三契约、验收、审计。
2. 建 `metrics.yaml`：M1–M6 默认 off，仅 M2 measure；写指标字典与基线。
3. 只选一个机制进 shadow，按实验日志预注册。
4. active 前回答五问：新增决策、stable 指标/基线/窗口、kill switch、新失效、失败如何标注。
5. 机制细节按 name 参考 `agent-team-emergence-spec`，不复制正文。
## 可选生成步骤（默认不启用）
1. 用户确认「涌现层启用」后，在 `agents/init-plan.md` 记录范围与基线。
2. 按 [../templates/emergence-index.md.template](../templates/emergence-index.md.template) 建 `metrics.yaml` 与实验日志。
3. 生成：指标字典、灰度计划、回滚记录、验收涌现段。
4. 需并入的 reference 组（按 name `agent-team-emergence-spec`）：定位与 Δ 账本、适应度指标、痕迹、共识、策略更新、拓扑、落地与回滚。
## 产物
`metrics.yaml`、实验日志、灰度与回滚记录。
## 完成判据
- 不伪造涌现：答不出五问只标 `experimental`。
- 风险级 R0–R3 方向待裁决；引用前先确认，不自行统一。
## 下一步
回 [50-acceptance.md](50-acceptance.md) 记录为可选增量。

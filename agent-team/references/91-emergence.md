# 91 涌现层（可选）

> 何时读：团队已稳定交付，且要证明「比基线更好」时；默认 off。
> 读完回：[../SKILL.md](../SKILL.md)
**读者**：Leader + 指标 owner；默认不启用，启用前需用户确认。
## 附录入口（原 `agent-team-emergence-spec` 已并入）
- 总索引：[emergence/README.md](emergence/README.md)（定位、六机制、指标、灰度、落地与回滚）。
- 模板：[../templates/emergence/](../templates/emergence/)（metrics、实验日志、评审协议、trace schema、AGENTS 增补）。
## 做什么
1. 确认 L0 可靠性在跑：三契约、验收、审计。
2. 建 `metrics.yaml`：M1–M6 默认 off，仅 M2 measure；写指标字典与基线。
3. 读 [emergence/README.md](emergence/README.md) 选机制，只选一个进 shadow，按实验日志预注册。
4. active 前回答五问：新增决策、stable 指标/基线/窗口、kill switch、新失效、失败如何标注。
5. 机制细节见附录；答不出五问只标 `experimental`，不伪造涌现。
## 产物
`metrics.yaml`、实验日志、灰度与回滚记录。
## 完成判据
- 不伪造涌现：答不出五问只标 `experimental`。
- 风险级 R0–R3 方向待裁决；引用前先确认，不自行统一。
## 下一步
回 [50-acceptance.md](50-acceptance.md) 记录为可选增量。

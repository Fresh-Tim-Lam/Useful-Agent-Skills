# agent-team（初始化 skill 原型）

多阶段、多 agent 的项目初始化方法 + 目标项目文档生成器。

- 入口：`SKILL.md`（第一屏给出阶段路径）。
- 阶段协议：`references/10-campaign.md` … `50-acceptance.md`；可选附录 `90-research.md`、`91-emergence.md`。
- 资产：`templates/`（文档骨架）、`prompts/`（初始化角色提示词）、`scripts/`（检查器）。
- 检查器阶段：阶段 1–3 用 `check-placeholders.py`；`check-docs.py` 是最终态检查器，阶段 4 才跑。
- 不用于：团队日常运行（读目标项目 `docs/team/*`）。

维护：`python skills/.tools/validate_skills.py <本目录>` 必须 PASS；`python scripts/check_workspace.py` 必须 0 failure。

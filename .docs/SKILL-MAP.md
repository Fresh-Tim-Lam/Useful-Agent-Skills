# 技能地图：边界、依赖、合并记录

> 不是 skill；是给维护者 / Lead 的**选型与去重表**。新增或合并 skill 前先查这里。
> 维护规则见 [README.md](README.md)；命名规则见 [NAMING.md](NAMING.md)；写作规则见 [WRITING.md](WRITING.md)；方法族总览见 [AGENT-METHOD.md](AGENT-METHOD.md)。

## 1. 选型表（一个场景只选一个首选）

| 场景 | 首选 | 不要用 / 补充 |
|---|---|---|
| 初始化常驻工程团队（项目骨架/文档、org.json/角色/工作区、索引/工具、验收） | [agent-team](../agent-team/SKILL.md) | 多阶段、多 agent；初始化完成后团队读目标项目 `docs/team/*` 与 `AGENTS.md`，不再读 skill |
| 团队日常运行（派发/测量/单向门/验收/证据/成员工作区/手动节拍） | 目标项目 `docs/team/*`（由 `agent-team` 生成） | 不再由 skill 承担；缺少就回到初始化阶段补 |
| 新项目从零搭目录/索引/图示/团队契约 | `agent-team` 附录 [project/](../agent-team/references/project/README.md)（原 `index-first-project-kickoff`） | 已并入 agent-team；不要重复定义项目层契约 |
| 科研工作区（AOCI/XERJ/PreRun→审计→A/A→追认） | `agent-team` 附录 [research/](../agent-team/references/research/README.md)（原 `research-team-bootstrap`） | 已并入 agent-team；科研门禁/角色保留在附录 |
| 群体智能 / 涌现层（六机制、指标、灰度） | `agent-team` 附录 [emergence/](../agent-team/references/emergence/README.md)（原 `agent-team-emergence-spec`） | 已并入 agent-team；基础团队规则回 `agent-team` |
| 写给用户看的汇报（状态/过程/决定） | [plain-user-brief](../plain-user-brief/SKILL.md) | 不用于 agent-to-agent 消息 |
| 代码风格 / 重构 / 兼容层 | [engineering-code-style](../engineering-code-style/SKILL.md) | 不要当项目 kickoff 或团队协议 |
| 学习/自测（预测→对照→纠错） | [backprop-learning](../backprop-learning/SKILL.md) | 不是代读/代写/总结 |
| 讲课/知识点精讲 + 可检索知识库（HTML 讲义） | [kb-lecture](../kb-lecture/SKILL.md) | 不用于一次性问答、代读、摘要；规则见 IDENTITY/MAINTAIN |
| 前端平台最佳实践 | [modern-web-guidance](../modern-web-guidance/SKILL.md) | 不用于后端/基础设施/纯工具链 |
| 改 skill 库本身（新增/校验/退役；**元 skill**） | [skill-library-maintenance](../skill-library-maintenance/SKILL.md) | 不是项目运行期规范 |

## 2. 依赖（软引用，不是包依赖）

```text
agent-team（唯一入口）
  ├─ 项目层 → references/project/（原 index-first-project-kickoff）
  ├─ 科研 → references/research/（原 research-team-bootstrap）
  ├─ 涌现 L1 → references/emergence/（原 agent-team-emergence-spec）
  └─ 手动节拍 → 目标项目 docs/team/cadence.md

backprop-learning
  └─ 知识库 → knowledge/heuristics/（库外；不存在则跳过）

modern-web-guidance
  └─ 外部 CLI → npx modern-web-guidance（不依赖其它 skill）
```

DSH 加载层面各目录独立；上面只是“内容上按名字引用”，缺目标不会导致加载失败，但引用会悬空。

## 3. 重叠区与唯一事实源

| 重叠区 | 唯一事实源 | 其它位置怎么处理 |
|---|---|---|
| 用户可读汇报/沟通 | [plain-user-brief](../plain-user-brief/SKILL.md) | [research 05](../agent-team/references/research/05_communication_and_logs.md) 是科研附录内兼容副本，冲突时以 `plain-user-brief` 为准 |
| 工程团队：初始化 + 文档生成 | [agent-team](../agent-team/SKILL.md) | 多阶段、多 agent；日常运行规则生成到目标项目 `docs/team/*`；不再作为运行时手册 |
| 科研工作区 | `agent-team` 附录 [research/](../agent-team/references/research/README.md) | 已并入，不再单列 skill；科研门禁保留 |
| 项目 kickoff | `agent-team` 附录 [project/](../agent-team/references/project/README.md) | 已并入；团队初始化仍由 `agent-team` 主流程负责 |
| 涌现层 | `agent-team` 附录 [emergence/](../agent-team/references/emergence/README.md) | 已并入；L1 增量，基础规则不重写 |

## 4. 合并记录

| 日期 | 动作 | 去向 / 证据 |
|---|---|---|
| 2026-12-09 | `agent-team-protocol-fallback` 合并进治理 skill | `cadence.md.template`（[模板](../agent-team/templates/docs/team/cadence.md.template)）；原目录归档 `docs/archive/skills/` |
| 2026-12-09 | `agent-team-bootstrap` + `agent-team-governance` 合并 | [agent-team](../agent-team/SKILL.md)：阶段 A 建队 + 阶段 B 运行；原目录归档 `docs/archive/skills/` |
| 2026-12-10 | `agent-team` 重构为初始化战役 skill | 运行时手册改为目标项目 `docs/team/*` 模板；旧版备份 `docs/archive/skills/agent-team-pre-init/` |
| 2026-12-12 | `research-team-bootstrap` 并入 | `agent-team/references/research/` + `templates/research/` + `scripts/research/`；归档 `docs/archive/skills/research-team-bootstrap/` |
| 2026-12-12 | `agent-team-emergence-spec` 并入 | `agent-team/references/emergence/` + `templates/emergence/`；归档 `docs/archive/skills/agent-team-emergence-spec/` |
| 2026-12-12 | `index-first-project-kickoff` 并入 | `agent-team/references/project/`；归档 `docs/archive/skills/index-first-project-kickoff/` |
| 2026-12-09 | `chorus-meta-spec` 改名 | `agent-team-emergence-spec`（后并入 `agent-team` 附录） |

## 5. 新增 / 合并检查

- [ ] 同一触发场景是否已有首选？若同一场景两个 skill 都能触发，先改边界或合并。
- [ ] 新 skill 的 `description` 是否写了“不用于什么”？
- [ ] 内容是否复制了别的 skill 的规则？能引用就引用，不造第二事实源。
- [ ] 合并/删除前 `grep` 全库入链，更新按名字引用的地方。
- [ ] 旧目录归档到 `docs/archive/skills/`，不直接删除。
- [ ] 跑 `python skills/.tools/validate_skills.py` 与 `python scripts/check_workspace.py`。

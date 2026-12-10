# 技能地图：边界、依赖、合并记录

> 不是 skill；是给维护者 / Lead 的**选型与去重表**。新增或合并 skill 前先查这里。
> 维护规则见 [README.md](README.md)；命名规则见 [NAMING.md](NAMING.md)；写作规则见 [WRITING.md](WRITING.md)；方法族总览见 [AGENT-METHOD.md](AGENT-METHOD.md)。

## 1. 选型表（一个场景只选一个首选）

| 场景 | 首选 | 不要用 / 补充 |
|---|---|---|
| 建常驻工程团队（org.json/角色/写域/路由/校验器） | [agent-team](../agent-team/SKILL.md) | 项目层契约用 `index-first-project-kickoff`；科研用 `research-team-bootstrap` |
| 运行工程团队（派发/测量/单向门/验收/证据/成员工作区/手动节拍） | [agent-team](../agent-team/SKILL.md) | 建队与运行已合并为同一入口，按阶段读 reference |
| 新项目从零搭目录/索引/图示/团队契约 | [index-first-project-kickoff](../index-first-project-kickoff/SKILL.md) | 不要用 `agent-team` 代替项目层契约 |
| 科研工作区（AOCI/XERJ/PreRun→审计→A/A→追认） | [research-team-bootstrap](../research-team-bootstrap/SKILL.md) | 不要用工程团队包代替科研门禁/角色 |
| 群体智能 / 涌现层（六机制、指标、灰度） | [agent-team-emergence-spec](../agent-team-emergence-spec/SKILL.md) | 它是 `agent-team` 的 L1 增量层；基础团队规则回 `agent-team`，不是替代 |
| 写给用户看的汇报（状态/过程/决定） | [plain-user-brief](../plain-user-brief/SKILL.md) | 不用于 agent-to-agent 消息 |
| 代码风格 / 重构 / 兼容层 | [engineering-code-style](../engineering-code-style/SKILL.md) | 不要当项目 kickoff 或团队协议 |
| 学习/自测（预测→对照→纠错） | [backprop-learning](../backprop-learning/SKILL.md) | 不是代读/代写/总结 |
| 前端平台最佳实践 | [modern-web-guidance](../modern-web-guidance/SKILL.md) | 不用于后端/基础设施/纯工具链 |
| 改 skill 库本身（新增/校验/退役；**元 skill**） | [skill-library-maintenance](../skill-library-maintenance/SKILL.md) | 不是项目运行期规范 |

## 2. 依赖（软引用，不是包依赖）

```text
agent-team-emergence-spec
  ├─ L0 → index-first-project-kickoff
  ├─ 团队建队与运行 → agent-team
  └─ 手动节拍 → agent-team/references/manual-cadence

index-first-project-kickoff
  ├─ 团队建队与运行 → agent-team
  └─ fitness 指针 ↔ agent-team-emergence-spec/02

backprop-learning
  └─ 知识库 → knowledge/heuristics/（库外；不存在则跳过）

modern-web-guidance
  └─ 外部 CLI → npx modern-web-guidance（不依赖其它 skill）
```

DSH 加载层面各目录独立；上面只是“内容上按名字引用”，缺目标不会导致加载失败，但引用会悬空。

## 3. 重叠区与唯一事实源

| 重叠区 | 唯一事实源 | 其它位置怎么处理 |
|---|---|---|
| 用户可读汇报/沟通 | [plain-user-brief](../plain-user-brief/SKILL.md) | [research 05](../research-team-bootstrap/references/05_communication_and_logs.md) 是科研 kit 内兼容副本，冲突时以 `plain-user-brief` 为准 |
| 工程团队：建队 + 运行 | [agent-team](../agent-team/SKILL.md) | 阶段 A 读 `bootstrap-*`，阶段 B 读运行 references；不再拆成两个 skill |
| 科研团队 | [research-team-bootstrap](../research-team-bootstrap/SKILL.md) | 与 `agent-team` **并列**，不互相合并；科研包保留 AOCI/XERJ/门禁 |
| 项目 kickoff | [index-first-project-kickoff](../index-first-project-kickoff/SKILL.md) | `agent-team` 只管团队本身，不管项目目录/验收阶梯 |
| 涌现层 | [agent-team-emergence-spec](../agent-team-emergence-spec/SKILL.md) | L1 增量层：只写六机制/指标/灰度；基础团队规则回 `agent-team`，不重写 |

## 4. 合并记录

| 日期 | 动作 | 去向 / 证据 |
|---|---|---|
| 2026-12-09 | `agent-team-protocol-fallback` 合并进治理 skill | [manual-cadence.md](../agent-team/references/manual-cadence.md)；原目录归档 `docs/archive/skills/` |
| 2026-12-09 | `agent-team-bootstrap` + `agent-team-governance` 合并 | [agent-team](../agent-team/SKILL.md)：阶段 A 建队 + 阶段 B 运行；原目录归档 `docs/archive/skills/` |
| 2026-12-09 | `chorus-meta-spec` 改名 | `agent-team-emergence-spec`（项目代号限定过窄） |

## 5. 新增 / 合并检查

- [ ] 同一触发场景是否已有首选？若同一场景两个 skill 都能触发，先改边界或合并。
- [ ] 新 skill 的 `description` 是否写了“不用于什么”？
- [ ] 内容是否复制了别的 skill 的规则？能引用就引用，不造第二事实源。
- [ ] 合并/删除前 `grep` 全库入链，更新按名字引用的地方。
- [ ] 旧目录归档到 `docs/archive/skills/`，不直接删除。
- [ ] 跑 `python skills/.tools/validate_skills.py` 与 `python scripts/check_workspace.py`。

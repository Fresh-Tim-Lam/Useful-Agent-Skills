# Skill 命名规范

> 目标：名字说明**何时用/做什么**，而不是被平台、工具或某个项目过度限定。
> 本文件是 [README.md](README.md) 与 [SKILL-MAP.md](SKILL-MAP.md) 的补充；不是 skill。

## 1. 规则

1. **不加平台/工具前缀**：`dsh-`、`claude-`、`cursor-`、`vscode-` 等默认都是噪声——库本身就跑在 DSH 上，前缀只是缩小适用范围。只有“同一功能在多个平台有不同实现”时，才用平台名区分。
2. **结构**：`<domain>-<object/function>` 或 `<function>`；2–4 段；全小写 kebab-case。
3. **名字描述触发/产出**，不描述实现细节；能被 `description` 第一句自然复述。
4. **不用空泛词**：`helper`、`utils`、`tool`、`agent`（单独用）、`skill` 后缀不构成名字。
5. **项目代号不用于通用 skill**：通用能力不带项目名；确实只服务某个项目时，在 `SKILL-MAP` 标“项目绑定”，可泛化时改成领域名。
6. **后缀惯例**：`-bootstrap`（从零搭）、`-governance`（运行纪律）、`-maintenance`（维护/校验）、`-guidance`（外部指南适配）、`-spec`（规范/元规范）、`-style`（风格）、`-brief`（输出格式）、`-learning`（学习方法）。
7. **一个入口，多个阶段**：同一对象（如“agent 团队”）的建队与运行不要拆成两个 skill；用同一主文件分阶段，细节进 references。
8. **改名 = 目录名 + frontmatter `name` + 全库引用 + `SKILL-MAP` + validator**；旧名不留 alias（DSH 没有别名机制），在本文记录 old → new。

## 2. 当前命名

| name | 领域 | 职责 | 备注 |
|---|---|---|---|
| `agent-team` | 工程团队 | 初始化战役（五阶段）+ 项目层/科研/涌现嵌套附录 | 合并原 `agent-team-bootstrap` + `agent-team-governance`；2026-12-12 并入 `index-first-project-kickoff`、`research-team-bootstrap`、`agent-team-emergence-spec` |
| ~~`agent-team-emergence-spec`~~ | 群体智能 | 六机制/指标/灰度/回滚 | 原 `chorus-meta-spec`；已并入 `agent-team/references/emergence/`，归档 `docs/archive/skills/` |
| ~~`research-team-bootstrap`~~ | 科研团队 | 科研工作区 + 7 角色 + AOCI/XERJ/门禁 | 已并入 `agent-team/references/research/`，归档 `docs/archive/skills/` |
| ~~`index-first-project-kickoff`~~ | 项目 | 目录/索引/图示/团队契约/验收阶梯 | `index-first` 是方法名；已并入 `agent-team/references/project/`，归档 `docs/archive/skills/` |
| `backprop-learning` | 学习 | 预测→对照→纠错 | 通用 |
| `engineering-code-style` | 代码 | 工程化风格/兼容层/防漏 | 通用 |
| `modern-web-guidance` | 前端 | 现代 Web 平台最佳实践 CLI 适配 | 上游产品名 |
| `plain-user-brief` | 沟通 | 面向用户的简报 | 通用 |
| `skill-library-maintenance` | 元 | 本 skill 库的维护/校验/退役 | 原名 `dsh-skill-library-maintenance` |

## 3. 改名/合并记录

| 日期 | 旧名 | 新名 | 原因 |
|---|---|---|---|
| 2026-12-09 | `dsh-agent-team-governance` | `agent-team-governance`（后并入 `agent-team`） | `dsh-` 前缀不增加信息 |
| 2026-12-09 | `dsh-skill-library-maintenance` | `skill-library-maintenance` | 同上 |
| 2026-12-09 | `chorus-meta-spec` | `agent-team-emergence-spec` | 项目代号限定过窄；泛化为 agent team 涌现层 |
| 2026-12-09 | `agent-team-bootstrap` + `agent-team-governance` | `agent-team` | 同一对象的建队与运行，合并为一个入口、两个阶段 |
| 2026-12-12 | `index-first-project-kickoff` / `research-team-bootstrap` / `agent-team-emergence-spec` | `agent-team` 嵌套附录 | 合并为唯一入口：project/research/emergence 三个嵌套附录；旧目录归档 |

## 4. 待评估

- 无（原 `index-first-project-kickoff` 已并入 `agent-team`，名字问题消失）。

## 5. 新 skill 命名检查

- [ ] 没有平台/工具前缀；
- [ ] 2–4 段 kebab-case，能复述“何时用/做什么”；
- [ ] 与 `SKILL-MAP` 现有名字不撞语义；
- [ ] 同一对象的多个阶段没有拆成多个 skill；
- [ ] 若带项目代号，确认是项目绑定并在 `SKILL-MAP` 标注；
- [ ] 改名时同步了所有引用和 `SKILL-MAP`。

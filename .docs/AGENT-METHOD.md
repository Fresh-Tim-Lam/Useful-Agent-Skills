# Agent Team 方法族

> 不是 skill；是给维护者/Lead 看的**同一方法的分层图**。方法已收进单个 `agent-team` skill，层是它的嵌套附录，不是多个 skill。

## 1. 一张图

```text
agent-team（唯一入口：初始化战役）
  ├─ 主流程 references/10-campaign … 50-acceptance（五阶段初始化）
  ├─ 项目层附录 references/project/（原 index-first-project-kickoff）
  │     目录契约 / 索引契约 / 图示契约 / 初始化 Prompt / 工具链 / 团队契约模板
  ├─ 科研附录 references/research/（原 research-team-bootstrap）
  │      科研工作区 + 7 角色 + AOCI/XERJ + PreRun→审计→A/A→追认
  └─ 涌现附录 references/emergence/（原 agent-team-emergence-spec）
         六机制 / 指标字典 / 状态机 / 灰度 / 回滚（默认 off）
```

## 2. 每层职责

| 层 | 位置 | 回答 | 不回答 |
|---|---|---|---|
| 初始化主流程 | `agent-team/references/10-…50-` | 多阶段初始化：骨架/文档、组织/工作区、索引/工具、验收交接 | 团队日常运行（下沉目标项目 `docs/team/*`） |
| 项目层 | `agent-team/references/project/` | 项目怎么组织：目录/索引/图示/初始化/工具链；团队契约怎么落地成 `AGENTS.md` | 团队日常怎么派发/验收/测量 |
| 科研 | `agent-team/references/research/` | 科研工作区怎么搭：目录/角色/AOCI/XERJ/门禁/预算 | 工程团队通用派发规则 |
| 涌现 L1 | `agent-team/references/emergence/` | 在可靠团队之上，哪些涌现机制可选、怎么测/灰度/回滚 | 基础团队规则（回 `agent-team`） |

## 3. 为什么不再拆成多个 skill

- 旧版把项目层/科研/涌现拆成三个 skill，触发场景重叠，用户要记 4 个入口；合并后只有一个 `agent-team`，按需读嵌套附录。
- 附录不计入 top-level references（validator 只算 `references/*.md`），所以主入口保持 7 个阶段协议，不膨胀。
- 历史内容保留在 `docs/archive/skills/<原名>/`，需要追溯时查归档，不留在运行路径。

## 4. 共享契约的归属

| 内容 | 归属 | 其它位置 |
|---|---|---|
| L1–L12 派发不变量、L0–L6 验收阶梯、A1–A8 审计、记忆/工作区接口 | `agent-team` 的 `templates/agents-md.md.template` + 附录 `project/` | 只保留一处正文；其它引用 |
| org.json/角色/写域/路由/maintain 校验器 | `agent-team` 主流程 + `templates/` | 附录 `project/` 只引用 |
| 证据/风险/验收/测量纪律 | `agent-team` 的 `docs/team/*` 模板 | 附录 `project/` 的 team-contract 只保留项目验收阶梯 |
| 六机制/指标/状态机/灰度 | `agent-team/references/emergence/` | 基础规则回主流程 |

## 5. 使用顺序

1. 新项目：读 `agent-team` 的 `references/10-campaign.md` 开始五阶段；项目层细节读 `references/project/README.md`；
2. 团队落地：按阶段 2 写 org/角色/工作区，跑 `agents/maintain.mjs`；
3. 运行：初始化完成后团队读目标项目 `docs/team/*` 与 `AGENTS.md`；
4. 科研项目：阶段 0 启用科研模式，读 `references/research/README.md`；
5. 可选：团队稳定后读 `references/emergence/README.md`（默认 off）。

## 6. 边界规则

- 项目层规则 → `references/project/`；团队初始化 → 主流程；科研 → `references/research/`；涌现 → `references/emergence/`。
- 出现同一规则时，以更靠近“运行期/目标项目”的那个为准，另一处只引用。
- 新增 skill 前先看 [SKILL-MAP.md](SKILL-MAP.md) 与 [NAMING.md](NAMING.md)。

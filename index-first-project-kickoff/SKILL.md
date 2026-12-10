---
name: index-first-project-kickoff
description: Use when starting a new software project (or migrating an existing one) that must be AI-agent-ready from day one — index-first directory/docs/architecture contracts, a copy-paste init prompt, a strict team contract (dispatch invariants, acceptance ladder, drift audit), and battle-tested failure modes.
whenToUse: 新项目 0→1 初始化；存量项目只上索引；把该范式移植到另一个团队或仓库；用户要求"严格的规范和初始化"。
---

# 索引优先的新项目初始化（Index-First Kickoff）

一句话：**不是写完代码再建索引；是在设计目录、划分模块时，就把"可被索引、可被检索、可被校验"作为第一约束。**

把「知识库结构」与「代码组织结构」统一成同一份契约：人读目录与 README，Agent 读索引，不靠口头交接。

## 何时用 / 不用

- **用**：新项目从零建；存量项目先只上索引；把范式搬到别的团队；用户要"严格初始化/规范".
- **不用**：一次性脚本（< 2k 行、寿命 < 2 周）；无法运行 CLI/CI 的环境；设计信息不可落盘的场景；**无人愿维护契约**——这是最常见的失败原因，比技术问题更致命.

## 四层结构

| 契约 | 回答什么 | 载体 | 判定 |
|---|---|---|---|
| **目录契约** | 东西放在哪 | 目录结构 + 每目录 README | 结构检查（白名单/临时区/索引同步） |
| **索引契约** | 代码是什么 | FRAS 摘要（file/f/r/a/s + 源哈希） | 覆盖率与新鲜度门禁 |
| **图示契约** | 系统如何协作、约束是什么 | 语义图 + 批注 + 规则 | 校验器（可判定）+ fitness（机制定义见 agent-team-emergence-spec/02；L0 不设门禁） |
| **团队契约** | 谁写哪、谁验收、怎么交接 | AGENTS.md + 派发日志 + 记忆卡 | 漂移审计（A1–A8） |

> 目录是骨架，索引是血肉摘要，图示是神经与免疫系统，团队契约是执行层。**四份必须互链**——任何一份单独存在都会退化。

## 工具链（必需层）

三个工具是**范式核心依赖**（用户原话："必须要这几个工具"），不是可选增强：

| 工具 | 承载哪份契约 | 参考 |
|---|---|---|
| **Covenant** | 图示契约：`.cvn.yaml` 唯一事实源 + 确定性自包含 HTML/SVG 看板 + 批注 + 补丁门禁；**看板是架构一致性的校验基准** | [references/covenant.md](references/covenant.md) |
| **AOCI** | 索引契约：FRAS 认知层（MCP），Git 版本绑定，机器只维护哈希 | [references/aoci.md](references/aoci.md) |
| **XERJ** | 底层检索：混合检索（BM25+向量+Rerank）供 Indexer 使用 | [references/xerj.md](references/xerj.md) |

> 分层：Covenant（图示/看板）→ AOCI（模块级高层摘要）→ XERJ（底层检索）。

## 团队分层模型（v0 草稿）

**粒度前提**：单文件内容尽量小；**文件夹取代原来文件的含义**（文件夹 = 语义单元，不用文件内索引）；每文件夹配 README 辅助 Agent 索引。

```
架构团队（按架构图分层负责）
  架构组织者：衡量各架构负责人文件量 / 上下文收益（非严格要求，可裁量）
  架构负责人（每层/每块）：保证自己层次内容与 Covenant 看板一致
        ⇅ 交织层（最底层板块）
混合角色：最小粒度架构人员「兼职开发」，隶属【开发团队】——避免消息传递损失
开发团队（混合角色 + 其他成员）｜研讨小组（可能多个）｜辅助人员
```

> 规则全集与恢复依据见 [references/team-model-draft-v0.md](references/team-model-draft-v0.md)（**用户原话逐字保存，冲突时以原话为准**）。

## 六步落地

1. **事实清单对齐**（先问后做）：项目名/技术栈/包管理/是否打包/双语/项目性质/语言习惯/已有约束/**是否多 Agent 团队**/**是否有架构边界需求**。
2. **建骨架**：把 [kickoff-prompt.md](references/kickoff-prompt.md) 整段复制给新项目 Agent，按 9 步执行。
3. **装工具链（必需）**：Covenant（[covenant.md](references/covenant.md)）出架构看板作一致性基准；AOCI（[aoci.md](references/aoci.md)）建 FRAS 索引；XERJ（[xerj.md](references/xerj.md)）作 Indexer 底层检索。
4. **索引基线**：索引锚点 = **文件夹（模块）**，不是单个文件——文件夹 README 承载模块语料，文件级 FRAS 降为可选；改文件后**先 `index --write` 再 verify**。
5. **团队契约**：多 Agent 时把 [team-contract.md](references/team-contract.md) 复制为根 `AGENTS.md`（分层模型 + L1–L12 + L0–L6 阶梯 + A1–A8 审计 + 记忆机制）；组织模型以 [team-model-draft-v0.md](references/team-model-draft-v0.md) 用户原话为准。
6. **验收**：跑 [kickoff-prompt.md](references/kickoff-prompt.md) 末尾的自检清单；交互功能加真实浏览器剧本（L5）；**用户点检通过才算完成**。

## 路由表

| 要做的事 | 读哪个 |
|---|---|
| 可直接粘贴的 9 步初始化 Prompt | [references/kickoff-prompt.md](references/kickoff-prompt.md) |
| **团队分层模型（用户原话草稿，恢复依据）** | [references/team-model-draft-v0.md](references/team-model-draft-v0.md) |
| AGENTS.md 团队契约模板（可复制） | [references/team-contract.md](references/team-contract.md) |
| 范式宣言：为什么、代价、不适用场景 | [references/paradigm-declaration.md](references/paradigm-declaration.md) |
| 范式规范：三契约细则、判定编号、模板 | [references/paradigm-spec.md](references/paradigm-spec.md) |
| 工具链：Covenant 图示契约/看板 | [references/covenant.md](references/covenant.md) |
| 工具链：AOCI 索引（FRAS/MCP） | [references/aoci.md](references/aoci.md) |
| 工具链：XERJ 底层检索 | [references/xerj.md](references/xerj.md) |
| 实战教训 E1–E8 与反模式 | [references/lessons.md](references/lessons.md) |

## 三条最容易翻车的

1. **索引攒着不更新** → 门禁红、检索被误导；纪律：`index --write` 先于 `verify`，写进验收阶梯不靠记忆。
2. **图与代码漂移** → 图画了不校验比不画更糟（误导比缺失更贵）；纪律：CI 跑校验，漂移以代码为准先记录差异。
3. **用"检索没找到"当"不存在"** → 必须报告查询范围；报告缺证据写「未核实」。

## 与其它 skill 的分工

- **同一方法族**：本 skill = 项目层（目录/索引/图示/初始化/工具链 + 团队契约落地模板）；团队层 = `agent-team`（建队/运行）；可选 L1 = `agent-team-emergence-spec`。总览见库级 `skills/.docs/AGENT-METHOD.md`。
- **本 skill 只做项目层**：不替代团队运行纪律；`references/team-contract.md` 是项目层的团队契约落地模板，通用运行规则（派发/证据/风险/验收/成员生命周期）以 `agent-team` 为准。

## 已知缺口（v0，不属门禁）

以下概念只出现在表格、组织图或宣言里，**未定义、不可判定、不进 CI/Review 门禁**，不要当成检查项：

- **fitness**：图示契约的"收益"判定；机制与指标定义见 `agent-team-emergence-spec` 的 02（实验级），L0 仍不把 fitness 当门禁。
- **上下文收益**：组织分层用的裁量概念（用户原话），没有 token 成本 / 索引命中 / 返工等可判定指标。
- **痕迹的衰减与权重**：记忆卡与派发日志只定义"存与读"，没有可见范围、时效、优先级、淘汰。
- **集体决策**：验收是 Lead + 用户集中裁决，没有投票 / quorum / 同行评审 / 声誉。
- **局部自治**：cosmetic 自动过、material 人确认、breaking 强制人批，是审批分级，不是模块 Agent 自主决策。
- **审计覆盖**：A1–A8 对应部分派发不变量；不变量 L2/L6/L8/L11/L12 仍无自动审计，靠 Lead/Review 人工判定。

> 这些缺口要补，应按"先定义可判定指标、再进规范"的顺序（见 [paradigm-spec.md](references/paradigm-spec.md) 的铁规），不要靠改表格措辞假装已覆盖。

## 剪枝

- 引用的命令/路径已失效 → 更新或删；
- 与其它 skill 重复 → 合并；
- 规则只在特定项目成立 → 降级到项目级，用户级库不留仓库路径/基线名。

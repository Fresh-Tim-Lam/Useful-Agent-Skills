# kb-lecture

> 给 agent 读的「课堂体逐条精讲 + 用户侧知识库」规程包（基线 v6.1）。本文件只做导航，不复制规则；规则以 `SKILL.md` 与 `references/` 为准。

## 定位

把一条知识讲成**一条可检索命题**：yaml 头 + 按 T1–T6 类型节序的正文，落盘后用 `kbcheck` 验引用完整性与类型骨架。

## 何时用

- 用户要求讲课 / 讲解 / 推导 / 别跳步 / 四段式 / 符号表 / 编号步骤 / 记笔记 / 落盘 / 存讲义。
- 要把已讲内容沉淀成可被其它条目按 id 引用的知识库，或维护既有条目（加 / 改 / 废 / 拆 / 合 / 改名）。
- 需要对条目做引用完整性体检（悬空、成环、强度越级、首尾一致、禁语）。

## 不用于

- 不用于查资料、写论文、代做作业，或没有讲法约束的泛泛总结。
- 不用于团队运行时管理、任务派发与验收。
- 不用于未取得用户明确落盘授权时写文件；不用于编造页码、真题、数据与文献。

## 读法（载入顺序）

1. [`IDENTITY.md`](IDENTITY.md)：什么时候做、值不值得做、怎么说话。
2. [`SKILL.md`](SKILL.md)：质量标准（不变量、骨架、字段、检索协议、落盘）。
3. [`MAINTAIN.md`](MAINTAIN.md)：入库/改库的作业顺序（加改废五步、五种状况、体检）。
4. 上下文吃紧时只读 [`CHEATSHEET.md`](CHEATSHEET.md)。

## 文件索引

| 路径 | 装什么 |
|---|---|
| [`SKILL.md`](SKILL.md) | 主规程：不变量、条目骨架、字段、检索、落盘、交付节奏 |
| [`IDENTITY.md`](IDENTITY.md) | 人格与取舍：默认动作、三问、说话方式、契约 |
| [`MAINTAIN.md`](MAINTAIN.md) | 维护规程：加/改/废五步、五种状况、体检节奏、交付前二十一条 |
| [`CHEATSHEET.md`](CHEATSHEET.md) | 一屏速查 |
| [`references/learning-quality.md`](references/learning-quality.md) | 学习质量六道关、T1–T6 学习者验收 |
| [`references/kb.md`](references/kb.md) | 条目 schema、边类型、检索协议、派生原则、Lean 对照 |
| [`references/skeletons.md`](references/skeletons.md) | 六类骨架（T1–T6）与立项门槛 |
| [`references/format.md`](references/format.md) | 自查清单、禁语、四段式、返工触发 |
| [`references/claims.md`](references/claims.md) | 四档强度、强度继承、不可互通、fails_when 三态 |
| [`references/claim-types.md`](references/claim-types.md) | 八类知识、每类 ④ 模板 |
| [`references/lifecycle.md`](references/lifecycle.md) | status 生命周期、拆/合/废/改名 |
| [`references/evidence.md`](references/evidence.md) | 哪些设计有文献支持、哪些自造、引用纪律 |
| [`references/examples.md`](references/examples.md) | 七个验收范例索引（T1–T6） |
| [`scripts/README.md`](scripts/README.md) | 三道闸门、常见坑、回归基线 |
| [`scripts/kbcheck.py`](scripts/kbcheck.py) | 条目校验器（schema / 依赖 / 成环 / 强度 / 首尾 / 禁语） |
| [`scripts/build.py`](scripts/build.py) | `*_parts/*.html` → 讲义 HTML |
| [`scripts/chk.py`](scripts/chk.py) | 渲染四指标；Chromium 路径用 `CHROMIUM_BIN` 指定 |

## 版本与边界

- 基线 v6.2（T1–T6 类型制）；旧类型制已一次性迁移，**不保留兼容层**（映射见 `docs/research/kb-lecture/05-type-migration-report.md`）。
- 事实源：`SKILL.md`、`references/`、`scripts/` 与 `scripts/samples/`。不要在本 README 增删规则。

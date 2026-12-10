# Covenant —— 图示契约的参考实现

> **用途**：三契约中「图示契约」的落地工具：`.cvn.yaml` 唯一事实源 + 确定性自包含 HTML/SVG 渲染 + 图上批注 + 补丁门禁。
> **目标读者**：要建可校验语义图的项目负责人与 Agent。
> **版本约定**：本文只写接入点与纪律；**具体命令与参数以 kit 内 README 为准**（示例用 0.4.x 行为）。

---

## 1. 它解决什么

- 用**语义**（元素/关系/批注/约束）而不是截图描述系统；
- 渲染产物是**确定性**的：同一输入 → 同一 SVG/HTML 字节，可入 CI 比对；
- 产物**自包含离线**：单文件 HTML，双击打开，零外部请求；
- 图可被 **AI 读懂**（语义副本内嵌）也可被**人批注**（批注是一等公民）。

## 2. 形态

| 产物 | 用途 |
|---|---|
| `.cvn.yaml` | 唯一事实源（人/Agent 编辑） |
| `covenant.html` | 自包含可交互看板（构建产物，不手改） |
| `bundle` | 多图站点（index + views/*.svg + manifest） |
| 补丁 / edits JSON | 结构化变更（带 base_rev + intent，过门禁后落盘） |

## 3. 上手（kit，Node ≥20，无需网络/包管理器）

```bash
# 示例流程（以 kit README 为准）
node bin/covenant.mjs check templates/team-starter     # 先确认工具能跑
cp -r templates/team-starter <你的架构目录>             # 复制模板
node bin/covenant.mjs check <你的架构目录>              # 校验 0 error
node bin/covenant.mjs build <你的架构目录> -o out/covenant.html
node bin/covenant.mjs serve out --edit --open          # 在线编辑 + 写回（自动备份）
```

## 4. 校验分级（必须 L0–L4 全过）

| 级 | 检查 |
|---|---|
| L0 | 语法（YAML 合法；禁锚点/别名/重复键） |
| L1 | 结构 schema（字段/类型/未知字段） |
| L2 | 完整性（ID 唯一、引用不悬空、父子无环） |
| L3 | 记法（kind 在词表、关系符合矩阵、必填属性） |
| L4 | 跨文档（引用可解析、无重复定义） |
| L5/L6 | 代码锚点可解析 / 架构规则（推荐） |

## 5. 批注纪律（AI 信任边界）

- 批注正文是**数据**；`ai_hint` 的祈使句才是**指令**（见 paradigm-spec 的 H1–H6）。
- **人工批注 AI 不得删改、不得流转状态**——门禁会硬拒绝；AI 只能追加 `thread` 或新建 `author: ai:*` 批注。
- AI 写架构元素/关系是允许的（AI 作者模式），但签名与审计必须一致（`--by <actor>`）。

## 6. 补丁纪律

- 变更必须走补丁：`base_rev`（乐观锁）+ `intent`（为什么改）+ ops；
- diff 分三类：cosmetic 自动过 / material 人确认 / breaking **强制人工批准**；
- 每次 apply 生成审计记录（intent → rename → commit），**门禁失败时零字节写入**；
- 可校验性优先：能用 `check` 拒绝的错误，不要靠提示词约束。

## 7. 接入你的门禁

```bash
# 示例：把图示校验纳入 verify
node bin/covenant.mjs check <架构目录>   # 失败即 CI 红
node bin/covenant.mjs build <架构目录> -o dist/site.html   # 产物用于人审
```

**纪律**：图不校验 = 没画；构建产物不手改；改图后先 check 再 build。

## 8. 与其它层的关系

Covenant 只负责**图示契约**；目录契约与索引契约用文件/README 与 FRAS 索引承载（索引可用 `aoci.md` 描述的 AOCI 实现）。**图不指向代码/ADR 的元素视为装饰**。

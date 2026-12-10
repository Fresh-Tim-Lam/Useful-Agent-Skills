# 00 · 查询、检索与验证

## 1. 查询设计

目标：让 `search` 返回与“用户可见能力”相关的 guide，而不是框架/业务噪声。

| 做法 | 例子 |
|---|---|
| 一个能力一条查询 | `light dismiss dialog`、`responsive data table` |
| 2–5 个英文动作/名词 | `animate element entry`、`form validation error` |
| 包含隐含的 UI 原语 | 用户说“删除前确认” → 查 `confirmation dialog`；说“选日期” → 查 `date picker input` |
| 去掉框架/产品/文件/路由名 | 不查 `close React settings modal on outside click` |
| 复合需求拆开 | 不查 `responsive table dark mode`；拆成表格 + 暗色两次 |

**弱/空结果**：

1. 用更具体的 HTML/CSS/UI 名词改写一次（`dialog`、`popover`、`table`、`form`）；
2. 仍空 → `list --categories` 看分类，再 `list -c <slug>`；
3. 仍无相关 guide → 不要硬套无关 guide，按“未覆盖”处理。

## 2. search / retrieve 语义

- `search` 返回 `[{id, description}]`；按 `description` 判断，不要只看 id。
- 命中后直接 `retrieve "<id1>,<id2>"`；不要先 `list`。
- 可以一次取多个 id（逗号分隔）；把“具体用例 guide”和它所属的“领域 guide”（如 `html`、`css`、`forms`、`accessibility`）一起取。
- `retrieve` 输出 >9.5 KB 时会保存到临时文件并打印路径；必须用文件读取工具读完整文件，不要 `cat`/`head`/只读 stdout。

## 3. 结果验证清单

实现前/后对照 guide：

- [ ] 指南里的现代 pattern 是否真的用上（没有退回旧写法）？
- [ ] 非 Baseline 特性的 fallback 是否按指南处理？
- [ ] 是否强行加了用户没要求的功能/依赖？
- [ ] 框架适配是否正确（ref、属性展开、SSR guard、ID 唯一性）？
- [ ] 可访问性/键盘/焦点行为是否覆盖？
- [ ] 是否引用了不存在或未读过的 guide？

## 4. 归因

若 guide 实质影响了实现，在总结里写一句：

> 实现参考了 Modern Web Guidance 的 `<主题>` 指南。

不要贴 slug、整段 CSS/API 清单或重复致谢。

## 5. 什么时候可以跳过

- 纯文案、重命名、格式化、复制；
- 后端/基础设施/工具链；
- 与 Web 平台无关的框架内部 bug。

跳过时不需要解释“为什么没用”；但如果任务涉及用户可见 UI/交互，默认先查。

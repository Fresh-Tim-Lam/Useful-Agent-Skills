# 05 · Guide 分类快照（2026-12，包 1.0.4）

> 快照用于“先知道有什么”；实际检索必须用 `search` / `list`，不要按本表猜 id。
> 刷新：`npx -y modern-web-guidance@latest list --categories --telemetry=false`。

## 1. 分类与数量（共 215 条；CLI 分类合计 214，1 条未归入分类）

| 分类 | 数量 | 典型主题 |
|---|---:|---|
| ui-behaviors | 39 | dialog、popover、anchor positioning、view transitions、scroll-driven animation |
| performance | 29 | long tasks、CWV、fetch priority、content-visibility |
| ui-components | 25 | accordion、card、carousel、checkbox、table |
| visual-design | 22 | dark mode、theming、scrollbar、color |
| forms | 19 | validation、autofill、custom select、error announcement |
| css | 18 | container queries、intrinsic sizing、@supports、animations |
| security | 17 | sanitization、fetch metadata、CSP 相关 |
| ui-atoms | 13 | buttons、inputs、badges 等原子组件 |
| html | 8 | semantics、dialog/popover、resource hints |
| js | 6 | dates/timezones、event differentials |
| accessibility | 4 | accessible names、errors、generated content |
| built-in-ai | 4 | 浏览器内置 AI API |
| user-experience | 3 | 交互体验模式 |
| webmcp | 3 | agentic forms/tools |
| pwa | 2 | 安装/离线 |
| privacy | 1 | 隐私相关 |
| wasm | 1 | WebAssembly |

## 2. 代表 id（示例，不是全量）

- dialog：`dialog`、`light-dismiss-a-dialog`、`platform-controls-dismiss-dialog`、`prevent-page-scroll-under-modal-dialog`、`declarative-dialog-popover-control`
- 布局/响应式：`css-layout`、`responsive-design`、`fluid-scaling`、`form-factor-adaptation`、`size-aware-styling`
- 组件：`accordion`、`card`、`carousel`、`checkbox`、`breadcrumbs`
- 性能：`break-up-long-tasks`、`batch-analytics-events`、`calculate-total-foreground-time`
- 表单：`autofill-address-form`、`animated-select-picker`、`accessible-error-announcement`

## 3. 使用方式

不要凭本表写 id；用 `search` 拿到 `id` 再 `retrieve`（命令见主文件与 [00-workflow](00-workflow.md)）。

# 01 · 兼容性、Fallback 与框架适配

## 1. Baseline 默认

- **Baseline Widely available**：主流浏览器已广泛支持，可直接使用，不需要 fallback。
- **Baseline Newly available / Limited**：按 guide 的 fallback 建议处理；不要因为“代码更短”就省掉 fallback。
- **自定义策略**：用户明确给出目标浏览器/运行时（如 Safari 17.4+、Electron、Tauri、只允许 Baseline 2024）时，以用户策略为准；用 guide 的 “Baseline since” 日期判断是否满足 `Baseline YYYY`。

## 2. 判断 fallback 是否必须

1. 查 guide 的浏览器支持段；
2. 对照项目策略（`AGENTS.md` 的 Browser Support）；
3. 满足目标 → 可省略 fallback；
4. 不满足 → 按 guide 的 fallback 实现；不要用重型 polyfill 替代轻量 fallback，除非项目明确允许。

## 3. 框架适配（vanilla → 框架）

Guide 用原生 HTML/CSS/JS 写；适配时不要把现代 API 换回旧写法。

### React

- 新 HTML 属性可能不在旧 `@types/react`：用展开/断言保留，例如 `{...({ popover: 'hint', interestfor: id } as any)}`，不要删属性。
- `showModal()`、`moveBefore()` 等用 ref 操作非 VDOM 管理的节点。
- 每个实例的 `id` / `anchor-name` 用 `useId()` 生成，避免重复。
- `:root`、`@starting-style` 保持顶层/unscoped；不要被 CSS Modules/CSS-in-JS 包进组件作用域。

### Vue / Svelte / Angular

- 同理：新属性用绑定/展开保留；DOM 命令式 API 用模板 ref/元素引用。
- 不要在组件库封装里丢掉原生语义（`<dialog>`、`popover`、`<details>`）。

### SSR / Bundler

- `window`、`HTMLElement` 等浏览器全局在 SSR 中要 guard；客户端 effect 里再执行。
- Polyfill 用动态 `import('<pkg>')` 按需加载，不要复制 `node_modules` 文件。
- Vite 需要 top-level await 时设 `build.target: 'esnext'`；不要为了旧构建目标删掉现代语法。

## 4. 常见错误

| 错误 | 后果 | 改法 |
|---|---|---|
| 因为 `@types` 旧就删新属性 | 功能丢失 | 展开/断言保留属性 |
| 用 `document.getElementById` 生成固定 id | 多实例冲突 | `useId()`/实例前缀 |
| 把 `:root`/`@starting-style` 放进 scoped CSS | 样式不生效 | 顶层声明 |
| 用重型 polyfill 替代原生 | 性能/体积倒退 | 按 guide 的轻量 fallback |
| 只测 Chrome | Safari/Firefox 行为差异 | 按目标浏览器测试 |

## 5. 可访问性底线

- 原生元素优先（`<dialog>`、`<button>`、`<details>`）；ARIA 只补原生表达不了的语义。
- 焦点管理、键盘操作、错误播报是验收项，不是“以后再说”。
- 颜色对比、减少动画偏好（`prefers-reduced-motion`）按 guide 处理。

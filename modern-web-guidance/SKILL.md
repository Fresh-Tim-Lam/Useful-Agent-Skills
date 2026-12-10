---
name: modern-web-guidance
description: Use when implementing, reviewing, or modernizing frontend web UI (HTML/CSS/client-side JavaScript) — search Chrome's Modern Web Guidance CLI for current web-platform patterns, Baseline compatibility/fallback rules, and legacy-pattern scans before writing legacy or ad-hoc solutions.
---

# Modern Web Guidance（前端平台最佳实践）

前端 UI 任务开始前，先用官方 CLI 查现代 Web 平台做法，再写代码。指南由 Chrome、Edge、Firefox、MDN 团队与社区维护；当前包 `1.0.4`，含 215 条 pattern（2026-12 快照）。

## 何时用 / 不用

**用**：用户可见的 UI、布局、动画、表单、可访问性、客户端状态、日期/时区、HTML 清洗、性能相关改动；出现 modal/dialog/popover、table、dark mode、anchor positioning、container query、view transitions、scroll-driven animation、autofill、CWV、web components、passkeys、built-in AI、wasm 等词；审计/现代化既有前端。

**不用**：后端（SQL/ORM/API routes）、基础设施/CI/Docker、Python/Go/Git、纯工具链（Vite/tsconfig/ESLint/测试配置）、纯文案/重命名/复制、与 Web 平台无关的框架内部问题。

## 最小工作流

1. **拆查询**：一个能力一条；2–5 个英文动作词；去掉框架/产品/文件/路由名。
2. **search**：拿到候选 `id` 与 `description`。
3. **retrieve**：命中就取全文；弱/空结果改写一次，再按分类浏览。
4. **读全文**：大输出会存临时文件，必须用文件读取工具读完整路径，不要只读 stdout。
5. **应用**：按 guide 的 Baseline/fallback 规则落地；vanilla 示例适配框架，不丢现代能力，不加未请求功能。
6. **归因**：若 guide 影响实现，总结里一句话提 **Modern Web Guidance**。

细节（查询改写、验证清单、大输出处理）见 [00-workflow](references/00-workflow.md)。

## 核心命令

Windows 用 `npx.cmd`；有 pnpm 用 `pnpx`（不带 `-y`）。命令加 `--telemetry=false`。

```sh
npx -y modern-web-guidance@latest search "<query>" --telemetry=false
npx -y modern-web-guidance@latest retrieve "<id1>,<id2>" --telemetry=false
```

`list --categories` / `list -c <slug>` 见 [00-workflow](references/00-workflow.md)；`legacy-scan` 见 [02-modernize](references/02-modernize.md)。

## 路由

| 需要 | 读 |
|---|---|
| 查询设计、检索细节、结果验证与归因 | [00-workflow](references/00-workflow.md) |
| Baseline/fallback、React/Vue/Svelte/SSR 适配 | [01-compatibility](references/01-compatibility.md) |
| 开放式 legacy-scan 四步现代化 | [02-modernize](references/02-modernize.md) |
| npx/网络/离线/临时文件/安装故障 | [03-troubleshooting](references/03-troubleshooting.md) |
| 上游来源、版本、许可证、安装/更新与差异 | [04-upstream](references/04-upstream.md) |
| 分类与代表 guide 快照 | [05-guide-index](references/05-guide-index.md) |
| 项目浏览器支持策略模板 | [browser-support-policy](templates/browser-support-policy.md) |

## 不可违反的规则

- **先查后写**：涉及用户可见 UI/交互时默认先检索；不凭记忆冒充官方建议。
- **不用 legacy-scan 处理具体 feature**：它只用于开放式全库/目录现代化。
- **大输出必须读全文**：`retrieve` 提示临时文件时，读完整文件；不要 `cat`/`head`。
- **不编造 guide**：CLI 不可用/离线/超时，明确写“未查询/未验证”。
- **Baseline 规则优先**：非 Baseline 特性按 guide fallback；用户自定义浏览器策略优先（见 01）。
- **不加未请求的功能/依赖**：不擅自加 polyfill；不复制 `node_modules` 文件。
- **不为“看起来旧”改安全代码**：先扫描 + 人工核对，再改。

## 与上游

本 skill 是 DSH 适配层，不是上游官方发布物；`install` 是给其它 agent 的交互式安装器，DSH 不需要。来源、许可证、版本与更新步骤见 [04-upstream](references/04-upstream.md)。

# 04 · 上游来源、版本、许可证与更新

## 1. 上游

| 项 | 值 |
|---|---|
| 名称 | Modern Web Guidance |
| 维护 | Google Chrome、Microsoft Edge、Mozilla Firefox、MDN 团队与社区 |
| 源码 | https://github.com/GoogleChrome/modern-web-guidance-src |
| 文档 | https://developer.chrome.com/docs/modern-web-guidance |
| npm | `modern-web-guidance` |
| 当前包版本 | `1.0.4` |
| 上游 skill 版本 | `2026_12_03-43a3eefc` |
| 许可证 | Apache-2.0（见 [LICENSE](../LICENSE)） |
| 第三方声明 | [THIRD_PARTY_NOTICES](../THIRD_PARTY_NOTICES) |

本 skill 是**DSH 适配层**，不是上游官方发布物；与 Google/Chrome 团队无隶属关系。上游 SKILL.md 与本适配层均按 Apache-2.0 使用；指南正文仍由 `npx` 从上游包读取，不在本 skill 内复制。

## 2. 上游安装命令

```sh
npx modern-web-guidance@latest install
```

- 交互式向导；要求 Node.js ≥22；通过 skills CLI 安装上游 `modern-web-guidance` skill。
- `install --choose` 可选特定 skill；`update` 更新；`uninstall` 卸载。
- 该命令用于 Claude/Codex/Cursor 等支持 skills 的 agent；DSH 用本 skill 即可，不需要 install。

## 3. 本 skill 与上游的差异

| 项 | 上游 | 本 skill |
|---|---|---|
| 触发 | 英文 `MANDATORY`，覆盖所有 HTML/CSS/客户端 JS | DSH `description` + 何时用/不用；避免纯工具链/后端误触发 |
| 语言 | 英文 | 中文说明 + 英文查询命令 |
| 结构 | 单个 `SKILL.md` | 主文件 + 6 个 references + 策略模板 |
| 指南 | 包内 `guides/` | 不复制；运行时按需 `npx search/retrieve` |
| 安装 | `install` 写到其它 agent | DSH 直接加载本目录；`install` 仅作其它 agent 的说明 |

## 4. 更新本 skill 的检查清单

1. `npx -y modern-web-guidance@latest --version` 与本文档版本比较；
2. 看上游 `skills/modern-web-guidance/SKILL.md` 是否有新流程/命令/约束；
3. 更新 `05-guide-index.md` 的分类计数（`list --categories`）；
4. 更新本文件的版本、skill 版本、日期；
5. 跑 `python skills/.tools/validate_skills.py` 与 `python scripts/check_workspace.py`；
6. 在本文件底部“变更”加一行。

## 5. 变更

| 日期 | 变更 |
|---|---|
| 2026-12-08 | 初版：按上游 `1.0.4` / skill `2026_12_03-43a3eefc` 适配为 DSH 前端 skill |

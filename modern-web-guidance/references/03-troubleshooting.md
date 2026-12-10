# 03 · 运行、网络与故障排查

## 1. 环境要求

- Node.js **≥ 22**（当前包 `1.0.4` 的要求）；先 `node --version`。
- 首次运行 `npx -y modern-web-guidance@latest ...` 需要网络下载包；之后走 npm 缓存。
- Windows 用 `npx.cmd`；有 pnpm 时可用 `pnpx`（不带 `-y`）。

## 2. 网络与权限

- 在沙箱/审批环境里，先说明需要**外网访问**与 `npx` 执行权限；只 allowlist `npx -y modern-web-guidance@latest *`，不要放行裸 `npx *`。
- `~/.npm` 只读时设 `NPM_CONFIG_CACHE` 到可写临时目录。
- 离线/挂起：重试 `npx --offline modern-web-guidance@latest ...`；仍失败就明确告诉用户“未查询”，不要编造 guide。
- 代理/镜像问题：按团队 npm 配置处理，不要在 skill 里写死 registry。

## 3. Telemetry

- 所有命令加 `--telemetry=false`，避免把使用数据发出去。
- 这是命令级开关，不改变包本身的默认行为说明。

## 4. 大输出

- `retrieve` 输出 >9.5 KB 会写临时文件（Windows 可能是 `C:\Users\...\AppData\Local\Temp\mwg-guide-*.md`）。
- 必须用文件读取工具读**完整路径**；不要 `cat`/`head`，不要只看 stdout 的提示行。
- 多个 guide 一起 retrieve 时输出更大，按需分批。

## 5. 安装/更新问题

- 命令语义、版本、许可证、本 skill 与上游的差异：见 [04-upstream](04-upstream.md)。
- 本节只列故障：`install` 卡住/权限/非 TTY、`update` 失败、Node 版本不满足。
- DSH 不需要 `install`；其它 agent 的 `install` 是交互式向导，需在 TTY 中运行。

## 6. 版本与可复现

- 查版本：`npx -y modern-web-guidance@latest --version`；当前 `1.0.4`。
- 固定版本：`npx -y modern-web-guidance@1.0.4 ...`；默认 `@latest`。
- 不要手动改 `--skill-version` 参数来“假装”匹配；它由上游 skill 版本决定，普通使用不需要传。

## 7. 常见错误对照

| 现象 | 先查 | 处理 |
|---|---|---|
| `npx` 不存在/命令找不到 | Node/npm 是否安装 | 安装 Node ≥22 或用项目提供的 runner |
| 首次运行超时 | 网络/代理/沙箱 | 申请外网权限；设 cache；`--offline` 重试 |
| `EACCES`/只读 cache | `~/.npm` 权限 | `NPM_CONFIG_CACHE=<temp>` |
| 输出被截断 | 是否大输出 | 读 CLI 提示的临时文件全文 |
| 搜索为空 | 查询是否太泛/带框架名 | 改写一次；`list --categories` |
| `install` 卡住 | 是否交互式向导 | 在 TTY 里运行；或直接用 `search/retrieve` |
| 版本不符 | `--version` | 固定 `@1.0.4` 或更新本 skill |

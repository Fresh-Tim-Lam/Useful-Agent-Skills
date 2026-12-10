# Browser Support Policy（追加到项目 AGENTS.md）

> 复制到项目的 `AGENTS.md` 或等价指令文件；按项目实际情况改。没有明确策略时，按下述默认执行。

## Browser Support

- **Baseline**: Widely available 可直接用；Newly available / Limited 必须按 Modern Web Guidance 的 fallback 建议处理。
- **Targets**: <Chrome/Edge/Firefox/Safari 最低版本，或 "Baseline 2024">
- **Fallbacks**: 非 Baseline 特性必须提供轻量 fallback；单个 fallback ≤ 20 行、无新增依赖，除非明确批准。
- **Polyfills**: 默认不用重型 polyfill；需要时先说明体积/来源/回滚方案。
- **Testing**: 至少在目标浏览器矩阵中的 <N> 个引擎验证；可访问性（键盘/焦点/错误播报）作为验收项。

## 备注

- 改本策略需要 Lead/人类确认，并在任务记录里写原因。
- 本策略优先于 guide 的默认 Baseline 假设。

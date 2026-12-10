# 02 · 开放式现代化（legacy-scan）

## 1. 适用条件

只在用户要求**开放式、全库/整目录的现代化**时使用：

- “把这个项目现代化一下”
- “扫描整个目录里过时的 Web 写法”
- “找出旧 pattern 并给迁移计划”

**不适用**：用户要求“加/改/修某个具体功能、组件、页面”。此时直接按 [00-workflow](00-workflow.md) 搜索并实现，不要跑 `legacy-scan`。

## 2. 四步流程

### Step 1. Scan

```sh
npx -y modern-web-guidance@latest legacy-scan <path> --json --telemetry=false
```

`legacy-scan` 只覆盖有确定性规则的那部分 guide（约 20% 的指南语料），不是全量检查。

### Step 2. Verify

逐条看 finding 的 `keepWhen` / `dropWhen` 规则，删除误报：

- 这其实是必要的 fallback / 兼容代码；
- 跨文件 helper、构建产物、vendor 代码；
- 只是长得像旧写法，实际语义不同；
- 该文件不在本次范围内。

不要为了“清零”而改安全代码，也不要检查/修改 `legacy-scan.mjs` 来强行让结果归零。

### Step 3. Report

向用户报告**已核实**的 findings 与现代化计划；明确说明扫描只覆盖约 20% 的 guide。若用户只要审计，到此为止。

### Step 4. Modernize

用户要求实际修改时：

1. 对每个核实 finding 用 `retrieve "<guide-id>"` 取对应指南；
2. 按指南替换，保留 guide 要求保留的 fallback/库；
3. 改完对修改文件重跑 `legacy-scan` 确认已解决；
4. 跑项目测试/可访问性检查；
5. 报告“已解决/保留/未覆盖”，不要只报数量。

## 3. 报告模板

```text
扫描范围：<path>；覆盖：约 20% guide（有确定性规则的部分）
核实 findings：N（原始 M，误报 M-N）
已修改：...
保留 fallback：...（原因）
未覆盖：...
测试：<命令/结果>
```

## 4. 反模式

| 反模式 | 问题 |
|---|---|
| 对具体 feature 任务跑 legacy-scan | 扫描范围不匹配，浪费上下文 |
| 把所有 finding 都当 bug | 误报/必要 fallback 会被破坏 |
| 为了让扫描归零而改代码 | 破坏兼容/可访问性 |
| 只报“scan 完成”不核实 | 用户拿到未验证结果 |
| 改完不重跑 | 无法证明问题已解决 |

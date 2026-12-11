# scripts 使用说明

三个脚本，假定目录结构为：

```
<课程>_parts/
  00_head.html      # <head>+CSS+<nav>（nav = 命题索引）
  10_kb_XXX.html    # 每条/每组条目一个 <section>
  build.py  chk.py  kbcheck.py   ← 复制本目录的脚本进来
```

## 依赖

- `build.py`：仅标准库
- `chk.py`：`playwright` + Chromium（默认自动探测常见安装路径；可用环境变量 `CHROMIUM_BIN` 指定）
- `kbcheck.py`：`PyYAML`

## 三道闸门

```
python3 build.py  →  chk.py  →  kbcheck.py [--stale]
```

### 1. chk.py：渲染四指标必须全零

退出码：`0` 通过 / `1` 渲染指标不达标 / `2` 闸门无法执行（找不到 Chromium、未装 playwright、目标 HTML 不存在——**不算通过**）。Chromium 路径用 `CHROMIUM_BIN` 覆盖。

| 指标 | 含义 | 不达标怎么办 |
|---|---|---|
| `err` | KaTeX 解析失败数 | 多为 heredoc 双反斜杠；`replace("\\\\","\\")` |
| `ov` | body 横向溢出 px | 长公式用 `\[...\]` 或拆行 |
| `tblOv` | 表格溢出数 | 删列、缩短表头、`white-space:normal` |
| `NAV MISSING` | section 无 nav 项 | 补 `00_head.html` |

### 2. kbcheck.py：引用完整性与类型骨架

```
python3 kbcheck.py <目录>              # 人读
python3 kbcheck.py <目录> --json       # 机读
python3 kbcheck.py <目录> --stale      # 追加体检
```

认两种 yaml 头：`.md` 用 `--- ... ---` 或 ```yaml 块；`.html` 用 `<!--kb ... -->`。

**E（退出码 1，不可交付）**

| 项 | 判据 |
|---|---|
| schema | 九必填字段（含 `knowledge_type`） |
| knowledge_type | T1–T6；缺失或非法即 E；旧 `mode` / `frame` 出现即 E（已迁移，无兼容层） |
| 类型节序 | 每类必须出现 `TYPE_SECS` 里的全部小节（T1 6 / T2 6 / T3 8 / T4 7 / T5 6 / T6 6） |
| kind | 定义/引理/定理/例/反例/陷阱/观察/规范 |
| mastery | 1–4 整数 |
| strength | T/E/H/S；省略时按 kind 推断（观察→E、规范→S、陷阱→H） |
| id 重复 | 全库唯一 |
| **statement 完全重复** | 两条去标点后一字不差 → 应合并或建 alias |
| 首尾一致 | 标题与 ⑥ 同一句（忽略首尾空白、星号、句末标点） |
| 成环 | `depends_on` 无环（含 alias 解析后） |
| 强度越级 | 本条强度 > 其 `assumes`/`measures` 依赖 |
| 边类型 | proves / assumes / measures |
| **引用已废弃** | 依赖指向 `deprecated` / `superseded_by` 的条目 |
| **生命周期目标** | `alias_of` / `superseded_by` / `contradicts` 指向的 id 必须存在 |
| E 无证据 | `strength: E` 但正文缺证据列/数值（T5 另按“样本量 + 95% CI”判） |
| S 无出处 | `strength: S` 但无 `source` 且正文无版本/RFC |
| 依据声明 | 正文「依据 A7」的 A7 必须在 ② |
| 禁语 | 全局：易证/显然/直接得/即得/由对称性/可以证明/知道就行/略；另加类型专属（`TYPE_BANNED`） |
| **缺 lead** | 条目正文必须有 `> **这个知识点是什么：** …`（标题下、① 前；零基础入口） |
| **缺知识依赖** | lead 后、① 前必须有 `> **知识依赖（读之前先核对）：**` 块（KB 内 / KB 外 / 本条前提）→ E |
| **缺自测** | 条目末尾必须有 `**自测：**`（真能做的题/动作；不是“请复习”） |
| **自测缺答案** | 有 `**自测：**` 但没有 `**答案：**`（步骤/核对标准）→ E |

**W（只提示）**

| 项 | 判据 |
|---|---|
| 悬空依赖 | 依赖不在库——允许，但正文须有 ⚠️ |
| **statement 疑似重复** | 相似度 ≥ 0.85 |
| id 不规范 | — |

**--stale 体检**（每加 10 条跑一次）

| 命中 | 含义 |
|---|---|
| 无 verified | 从没验证过掌握度 |
| 超过 90 天未验证 | 该复习了 |
| statement > 120 字 | 该拆了 |
| mastery=1 却被引用 ≥2 次 | 地基裂缝：反复用但没掌握 |

### 3. 三个闸门的分工

| 闸门 | 管什么 | 不管什么 |
|---|---|---|
| chk.py | 能不能看（渲染） | 内容对不对 |
| kbcheck.py | 引用是否自洽 + 类型骨架 | 内容对不对 |
| 人工 5 项 | 动机/直觉/验算/依据/边界 | — |

**没有任何脚本能验"讲得对不对"。** 见 `references/format.md`。

## 常见坑

- Windows 重定向输出默认 cp1252，旧版 `kbcheck.py` 打印中文会 `UnicodeEncodeError`；本版已自动切 UTF-8，旧版本可设 `PYTHONIOENCODING=utf-8`
- `chk.py` 在无 Chromium 的机器上应显式失败（退出码 2），不要用「跳过」冒充渲染通过
- `heredoc <<'EOF'` 不展开转义 → 写数学只能单反斜杠
- 正文分隔符 `\(` `\)`，JS 配置要写 `'\\('` `'\\)'`
- 新小节追加进旧 `<section>` 会导致目录跳错，必须新建文件
- `/tmp` 下临时脚本会被清理，检查脚本放持久目录
- kbcheck 跳过 `README/SKILL/IDENTITY/CHEATSHEET/MAINTAIN/format/examples/kb/claims/claim-types/lifecycle/evidence/skeletons` 这些文档
- 旧条目没写 `strength` 不报错（默认 T）；没写 `status` 默认 active，方便渐进迁移
- alias 文件只检查"目标存在"，不检查正文，所以可以只写三行

## 回归基线

`scripts/samples/` 下三条，各属一个 T 类型，用来验分流与类型骨架：

| 文件 | knowledge_type | 演示 |
|---|---|---|
| `t1-parity.md` | T1 命题/推导 | 六节齐全；悬空依赖在 ②/⑤/⑥ 三处可见 |
| `t2-tcp-data-offset.md` | T2 定义/规范 | 规范原文 + 字段布局 + 边界例 |
| `t4-handshake.md` | T4 协议/机制 | 消息/状态表 + 正常时序 + 失败重传 |

```
python3 kbcheck.py scripts/samples
→ 实测：3 条条目 / 0 错误 / 1 提示
  - t1-parity：悬空依赖 7.1-L3 / 7.1-L5 / 7.4-T1（借用，正常）
  - 三条样本均有 lead + 末尾 `**自测：**` + `**答案：**`（缺任一即 E）
```

**T5 证据复跑（路径要真实）**：

```bash
# 在 skill 根目录：
python scripts/t5_16qam_mapping.py
# 在仓库根目录：
python skills/kb-lecture/scripts/t5_16qam_mapping.py
```

脚本实际位置：`skills/kb-lecture/scripts/t5_16qam_mapping.py`（与 `docs/research/kb-lecture/type-validation/t5_16qam_mapping.py` 同源）。**改脚本或示例命令后，先确认这个路径存在再写进文档。**

**改动 kbcheck.py 后必须跑它**：出现任何 E 说明新检查误伤了合规条目。

样本放 `scripts/samples/` 而不是 `/tmp` —— `/tmp` 会被清，基线会丢（已踩过一次）。

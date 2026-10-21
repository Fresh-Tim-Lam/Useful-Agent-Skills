# 校验规则（validator 的实际判据）

> 本文件是 `.tools/validate_skills.py` 的行为说明，不是 DSH provider 的规范。
> DSH 对 skill 的**硬要求只有**：`SKILL.md` 存在 + frontmatter 含 `name` 与 `description`。本库在其上加了结构与可移植性约束。

## 规则表

| ID | 级别 | 判据 | 失败后果 |
|---|---|---|---|
| `missing-skill-md` | FAIL | 每个非隐藏子目录必须含 `SKILL.md` | 该目录不被当作 skill |
| `flat-skill` | FAIL | 根目录除 `README.md` 外不得有 `*.md` | 扁平 skill 无 `references/`，与本库约定冲突 |
| `frontmatter-missing` | FAIL | `SKILL.md` 第一行必须是 `---` | 无法解析元数据 |
| `frontmatter-unclosed` | FAIL | frontmatter 必须有第二个 `---` | 无法界定正文 |
| `missing-name` / `bad-name` | FAIL | `name` 非空、字符串、kebab-case（`^[a-z0-9]+(-[a-z0-9]+)*$`） | provider 可能拒绝或无法检索 |
| `name-mismatch` | FAIL | `name` 与目录名逐字一致 | 同一 skill 两个身份 |
| `duplicate-name` | FAIL | 全库 `name` 唯一 | 解析结果取决于扫描顺序 |
| `missing-description` / `bad-description` | FAIL | `description` 非空字符串 | 无法判断何时该用 |
| `description-prefix` | WARN | 建议以 `Use when` 开头（不区分大小写） | 可被发现率下降，不阻断 |
| `empty-body` | FAIL | frontmatter 之后正文去空白后非空 | 注入空指令，占位无意义 |
| `main-too-long` | WARN | `SKILL.md` 行数 ≤150 | 主文件注入上下文，挤占工作记忆 |
| `link-unreadable` | FAIL | Markdown 文件可按 UTF-8 读取 | 无法校验 |
| `link-broken` | FAIL | 内部相对链接目标存在 | 引用断链，模型读不到细节 |
| `link-absolute` | WARN | 内部链接不得是绝对路径 / 盘符路径 | 不可移植 |
| `orphan-reference` | WARN | `references/*.md` 至少被本 skill 内某个 Markdown 链接引用一次 | 文件存在但无人指路，等于不存在 |

`references/` 目录本身可选：只有一个文件的 skill 不必强行拆分。

## Frontmatter 解析能力与边界

校验器不依赖 PyYAML，只解析**顶层标量**：

- 支持：`key: value`、单/双引号值、块标量 `|` / `>`（含 `|-` / `>-` 等）。
- 忽略：嵌套映射、列表、锚点、多文档。这些字段本库不用。
- 因此**不要**在 frontmatter 里写多行嵌套结构；需要结构化元数据时用 `metadata` 的简单标量，或写进正文。

## 链接解析规则

1. 只检查 Markdown 链接与图片：`[text](target)` / `![alt](target)`。
2. 跳过：`http://`、`https://`、`mailto:`、`tel:`、`data:`、纯锚点 `#...`、空目标。
3. 去掉 `#fragment` 与可选的 `"title"`，再做 URL 解码（`%20`）。
4. 相对目标按**所在文件的父目录**解析；允许 `../`，只要目标存在。
5. 以 `/` 或盘符开头的目标记 WARN，不判 FAIL（不阻断，但不可移植）。
6. 目录目标必须存在；不检查目录内是否有 `index.md`。

## 输出与退出码

```text
DSH skill library: <root>
[PASS] <skill>  (N references)
       - [WARN] description-prefix: ...
[FAIL] <skill>
       - name-mismatch: ...
Summary: N skill(s), P pass, F fail, W with warnings
```

- 只有 WARN 的 skill 头仍是 `[PASS]`；WARN 行带 `[WARN]` 前缀，不影响退出码。
- `0`：无 FAIL（可含 WARN）。
- `2`：至少一个 FAIL。
- 不产生 `1`：`1` 留给"脚本自身崩溃"，便于 CI 区分"校验失败"与"校验器坏了"。
- 控制台编码无法表示的字符（例如非 ASCII 路径在旧代码页下）会显示为 `?`：校验器选择"降级显示"而不是"在报告问题时崩溃"。

## 修改规则时的纪律

- 新增 FAIL 规则前先问：这是 provider 要求、本库约定，还是个人偏好？只有前两者值得 FAIL。
- 规则变更要同步改本文件、`README.md` 和 validator，三处不一致本身就是并行事实源。
- 规则要有**自证**：至少构造一个坏 fixture 证明它会红；否则无法区分"规则通过"与"规则没跑"。

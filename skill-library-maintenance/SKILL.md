---
name: skill-library-maintenance
description: Use when adding, validating, promoting, or pruning skills in the user-level DSH skill library (`~/.agents/skills`) - covers the SKILL.md contract, the validator, and the portability test.
---

# 维护用户级 skill 库

> **元 skill**：约束本 skill 库本身（新增/校验/晋升/退役），不在项目运行期使用。

库位置：**`~/.agents/skills`**（用户级，对所有项目生效）。
库自身的说明在 [`.docs/README.md`](../.docs/README.md)；校验器在 `.tools/validate_skills.py`。

## 何时用

- 要把一套可复用的方法/纪律固化下来，供以后所有项目用；
- 项目级 skill 里出现了"其实跟本项目无关"的规则，要提升到用户级；
- 校验器报 FAIL，或怀疑某个 skill 没被 DSH 加载；
- 定期复核：skill 引用的路径/命令是否已失效。

## 三个动作

### 1. 新增

```
~/.agents/skills/<kebab-name>/
  SKILL.md                 # frontmatter + 短正文（≤150 行）+ 路由表
  references/<topic>.md    # 一文件一主题，主文件用相对链接指路
```

frontmatter 只允许这些键：

| 键 | 必填 | 说明 |
| --- | --- | --- |
| `name` | 是 | `^[a-z0-9]+(?:-[a-z0-9]+)*$`，与目录名逐字一致 |
| `description` | 是 | 一句话说清**何时**用；惯例 `Use when ...` |
| `whenToUse` | 否 | 补充时机说明 |
| `metadata` | 否 | 任意对象 |
| `user-invocable` | 否 | 默认 `true` |
| `disable-model-invocation` | 否 | 默认 `false` |

**禁止**旧式 camelCase 键 `userInvocable` / `modelInvocable` / `disableModelInvocation`：
DSH 会抛错并**静默忽略整个 skill**（只留一行 warning）。这是本库最贵的坑——校验器会判 FAIL。

### 2. 校验

```powershell
python .tools/validate_skills.py          # 整库；0=PASS 2=有FAIL
python .tools/validate_skills.py <dir>    # 指定目录（可指向临时目录做夹具）
```

**别只信退出码**：新增或改动校验规则后，先造一个**必须失败**的坏样例证明它判红，
再删掉样例。校验器说 PASS 但 DSH 不加载，是本库要防的"假绿"。
可用的坏样例：缺 `description`、`name` 用下划线、出现 `userInvocable`、正文为空、链接断链、根目录放扁平 `.md`。

### 3. 提升（项目级 → 用户级）

逐条问：**把这条规则复制到一个完全无关的项目，它还成立吗？**

- 成立 ⇒ 提升到用户级，并把项目名/路径/基线名去掉；
- 不成立 ⇒ 留在项目级 skill 或仓库文档。

举例数字可以保留，但必须标注"示例"。**判据不是"有没有项目名"，而是"换个项目还对不对"。**

## 剪枝（何时删）

满足任一条即复查，通常删或降级：

- skill 里引用的命令/路径/工具已经不存在；
- 规则已被更上层的 skill 或仓库契约取代；
- 两个 skill 在做同一件事（合并；模型选不准就会都读或都不读）；
- 正文里出现"当前项目"的事实（说明它本该是项目级）。

删除前先搜全库：`grep -r "<name>" ~/.agents/skills`，确认没有交叉引用。

## 反模式

| 症状 | 问题 |
| --- | --- |
| `description` 写成"关于 X 的说明" | 模型无法判断何时该用，skill 等于不存在 |
| 主文件塞满细节（>150 行） | 主文件会注入上下文，挤占工作记忆；细节该进 `references/` |
| 用户级库里出现仓库路径/基线名 | 换项目就错，且会误导别的仓库 |
| 根目录放 `README.md` | DSH 把根目录 `*.md` 当扁平 skill，每次扫描记 warning；放 `.docs/` |
| 改了 reference 文件名没改链接 | 校验器会报断链；模型读到死链 |
| 校验器 PASS 就当没问题 | 先证明它有判别力（造坏样例） |

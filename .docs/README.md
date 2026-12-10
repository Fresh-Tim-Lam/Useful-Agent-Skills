# DSH 本地总 skill 库

> **位置**：`~/.agents/skills`（本机 `C:\Users\Lam Tim\.agents\skills`）
> **作用域**：用户级，对所有 DSH 项目生效。
> **定位**：只放**跨项目可复用**的工作方法与纪律；单个仓库的业务事实不放这里。

## 为什么是这个根（重要）

DSH 的用户级 skill root 有两个，rank 不同：

| rank | 位置 | 归属 |
| ---: | --- | --- |
| 100 | project `.dsh/skills` | 仓库 |
| 200 | project `.agents/skills` | 仓库（跨工具） |
| 300 | custom dirs | 配置 |
| 400 | user `$DSH_HOME/skills`（默认 `~/.dsh/skills`） | 用户 |
| **500** | **user `~/.agents/skills`** | **本库** |

**本库选 rank 500，是因为它不受 `DSH_HOME` 影响。**

`~/.dsh` 的解析优先级（DSH `resolveDshHome`）：**显式配置 > `$DSH_HOME` > `~/.dsh`**。
如果机器上设置了 `DSH_HOME`（本机就是 `D:\deepseek-harness\.dsh`），那么"用户级 `~/.dsh`"实际指向 `$DSH_HOME`，
放在 `~/.dsh/skills` 的 skill **不会被加载，而且不报错**——只有一行容易被忽略的 warning。

`~/.agents/skills` 只由 `DSH_AGENTS_HOME`（未设置时用 `~/.agents`）决定，与 `DSH_HOME` 无关，
因此在任何 `DSH_HOME` 配置下都稳定生效。代价是 rank 500 最低：项目级 skill 会覆盖同名项——这正是期望行为。

> 部署到新机器时先确认：当前用户的 DSH 是否设置了 `DSH_HOME`；若没有，`~/.dsh/skills` 与 `~/.agents/skills` 都生效。
> 想把库放到 `~/.dsh/skills`，必须确认该进程的 `DSH_HOME` 未设置或不指向别处。

## 放什么 / 不放什么

**放**：可迁移的方法、检查表、判据设计、协作纪律、工具使用约定。

**不放**：某个仓库的路径、模块名、命令、版本号、基线名、领域业务规则、密钥、个人绝对路径。

**判据**：把整个目录复制到一个完全无关的项目，这个 skill 还成立吗？不成立 ⇒ 它属于项目级 skill 或仓库文档。

## 目录约定

```
~/.agents/skills/
  .docs/
    README.md                     # 本文件：库的定位与维护规则（不是 skill）
    SKILL-MAP.md                  # 技能边界/依赖/合并记录（选型前先查）
    AGENT-METHOD.md               # Agent Team 方法族：项目层→团队层→L1
    NAMING.md                     # 命名规范与改名记录
    WRITING.md                    # skill 写作规范：触发/渐进披露/语言效率/验收
  .schema/
    README.md                     # 目录说明
    validation-rules.md           # 校验规则说明（validator 的实际判据）
  .tools/
    README.md                     # 目录说明
    validate_skills.py            # 校验器
  <skill-name>/
    README.md                     # 必需：人类导航（链到 SKILL.md，不重复规则）
    SKILL.md                      # 必需：frontmatter + 短正文 + 指路
    references/*.md               # 细节：一个文件一个主题
```

- 当前 skill 数：**6**：`agent-team`（含 `references/project|research|emergence/` 三个嵌套附录）+ `backprop-learning`、`engineering-code-style`、`modern-web-guidance`、`plain-user-brief`、`skill-library-maintenance`。

- 每个 skill 一个目录；**目录名 = frontmatter `name` = kebab-case**。
- 本库**只收目录包**（`<dir>/SKILL.md`）。DSH 也支持根目录下的扁平 `*.md` skill，但本库不收：目录包才能携带 `references/`。混入扁平文件会被校验器判 FAIL。
- 以 `.` 开头的目录（`.docs`、`.schema`、`.tools`）是库自身资产，不是 skill，校验器跳过。
- **根目录不得出现任何 `.md` 文件。** DSH 会把根目录下的 `*.md` 当作扁平 skill 尝试加载，
  缺少 frontmatter 时每次扫描都记一条 warning。所以本 README 放在 `.docs/` 而不是根目录。

## SKILL.md 规格

```yaml
---
name: kebab-case-name
description: Use when ...
---
```

- `name`：必填，`^[a-z0-9]+(?:-[a-z0-9]+)*$`（kebab-case），与目录名逐字一致。
- `description`：必填，一句话说清**何时该用**（惯例以 `Use when` 开头）。它决定 skill 能否被正确选中，比正文更重要。
- 可选字段：`whenToUse`、`metadata`、`user-invocable`、`disable-model-invocation`。
- **禁止**旧式 camelCase 调用控制键：`userInvocable` / `modelInvocable` / `disableModelInvocation`。
  DSH 遇到它们会抛错并**静默忽略整个 skill**；校验器会把它们判 FAIL。
- 正文第一行起即注入模型的指令。**主文件要短（建议 ≤150 行）**：主文件会被注入上下文，长文挤占工作记忆；细节拆到 `references/`，由主文件用相对链接指路。
- 正文用中文（本机团队惯例）；`name` / 目录名用英文 kebab-case；`description` 沿用 provider 惯例的英文 `Use when ...`。

## 新增一个 skill

1. 建目录 `<kebab-name>/`，写 `SKILL.md`：frontmatter + 短正文 + 「场景 → 读哪个 reference」路由表。
2. 细节拆到 `references/<topic>.md`；主文件用相对链接指向它。
3. 跑校验：`python .tools/validate_skills.py`。
4. 自查可移植性：全文搜一遍仓库名、绝对路径、业务标识符；必须保留的举例要标注「示例，按你的仓库替换」。

## 校验

```powershell
python .tools/validate_skills.py             # 校验整个库
python .tools/validate_skills.py <dir> ...   # 校验指定目录（可指向临时目录）
```

退出码：`0` = 全部 PASS；`2` = 存在 FAIL。WARNING 只提示，不影响退出码。

判据（详见 [.schema/validation-rules.md](../.schema/validation-rules.md)）：

- `SKILL.md` 存在且可读；
- frontmatter 可解析，`name` / `description` 非空；
- `name` 与目录名一致且为 kebab-case；全库 `name` 不重复；
- **无旧式 camelCase 调用控制键**（出现即 DSH 忽略该 skill）；
- 正文非空；
- 内部相对链接可解析（外部链接跳过）；
- 无扁平 skill 混入、无孤儿 reference（WARN）；
- 主文件行数 >150（WARN）。

## 与项目级 skill 的分工

| | 用户级 `~/.agents/skills` | 项目级 `.dsh/skills` / `.agents/skills` |
| --- | --- | --- |
| 作用域 | 所有项目 | 仅该仓库 |
| 内容 | 通用方法论、跨项目检查表 | 该仓库的架构、命令、约定、领域知识 |
| 维护 | 个人 | 仓库维护者，随代码评审 |
| 优先级 | rank 500，被项目级覆盖 | rank 100 / 200，优先 |

实践：**方法进用户级，事实进项目级**。

项目级 skill 引用本库时，**按 `name` 点名**让模型自行加载，不要写 `../../` 相对路径——不同机器的目录布局不同，相对路径会断。

> 同一 `name` 在多个 root 出现时，rank 小者胜出。不要靠"项目级覆盖用户级"来改行为：换一台机器、换一个项目，行为就变了。

## 维护纪律

- 新增/合并前先查 [SKILL-MAP.md](SKILL-MAP.md)：同一触发场景必须能指出唯一首选。
- 一个 skill 只解决一类任务；发现它在做两件事，就拆。
- 主文件只增"指路"，不增细节；细节进 `references/`。
- 改 reference 的文件名/结构后，同步主文件链接并重跑校验。
- 删除 skill 前，确认没有别的 skill / 项目文档按名字引用它。
- 本库不放密钥、内部 URL、个人绝对路径、单个仓库的业务规则。

# 07 目录与文件组织（Folder Scaffold）

> **本文件是什么**：Team Bootstrap Kit 的目录/文件组织参考件。它定义**新工作区的目录职责表、最小目录树、空目录与副产物规则**，并给出可直接 spawn 的「文件组织官（file-organizer）」角色提示词。
> **配套脚本**：`bootstrap/scaffold.ps1`（只建目录、不写业务）。
> **适用**：新工作区 0→1 建骨架；已有工作区的目录体检/治理；副产物归档/清理方案（只出方案、不执行删除）。
> **不写死任何项目数字**：本文所有示例均标 `[示例]` 或使用 `<占位符>`；实际数字由各工作区自己盘点。

---

## 0 一页速查

- **一句话职责**：让"新产物落点可猜、结论数字可回指、字节成本可解释"。
- **三条硬规则**：① 结论只认 `experiments/<批次>/`（`results/`、`out/`、`tmp/` 不得被结论引用）；② 一个职责只有一个目录，禁止第二套 `out/`/`results/`/`output/`；③ 清理前先问"能不能重建"，删除须 Lead 批准、由 owner/trash-manager 执行。
- **新工作区第一步**：`scaffold.ps1` 建目录 → `bootstrap.ps1` 写模板/入口文档/git init → 按 §4.5 校验。
- **file-organizer 只出方案不动文件**：体检、职责表、副产物规则、清理方案；移动/删除/改名由 Lead 拍板后交对应 owner 执行。

---

## 1 角色：文件组织官（file-organizer）

### 1.1 职责（做什么）

1. **维护目录职责表与最小目录树**（§2、§3）：新目录准入、职责冲突裁决建议、命名与落点规则。
2. **目录体检**（§7）：盘点顶层目录大小/文件数/类型/入库状态，找职责重复、第二套产物目录、根目录散放、空目录无锚、索引遗漏。
3. **副产物治理**（§6）：制定临时区/重资产层/缓存/归档规则；出清理或归档方案（含判据、分阶段步骤、回滚与核验）。
4. **维护 `scaffold.ps1` 的目录清单**：只提议改动（经 Lead/kit 负责人批准），不擅自改 kit 其他文件。
5. **跟踪执行**：执行由 owner/trash-manager 做；file-organizer 负责复核结果（`git status`、引用断链、索引计数、AOCI 一致性）并写执行记录。

### 1.2 不做什么

- **不移动、不删除、不重命名、不覆盖任何文件**（包括"看起来没用"的）。
- **不写业务内容**：代码、脚本、配置、数据、实验、建模正文、文档正文都不写。
- **不替代 owner 执行**：任何目录/文件变更须 Lead 批准后，由对应片区 owner 执行。
- **不碰 AOCI 资产**（`aoci*.txt`、`.aoci/`）与审计规范/记录（`docs/AUDIT/`、`docs/audits/`、垃圾桶）。
- **不与 docs-organizer 抢索引**：`docs/README.md` 的登记归 docs-organizer；file-organizer 只提供目录事实与建议。

### 1.3 写域 / 只读 / 禁碰

| 类别 | 范围 |
|---|---|
| 写域（默认） | `docs/notes/maintenance/`（盘点、方案、执行记录）；本 kit 的 `references/07_folder_scaffold.md` 与 `bootstrap/scaffold.ps1`（改动由 kit 负责人/Lead 提交） |
| 只读 | 全仓文件、`git` 索引、AOCI 状态、team 运行时 |
| 禁碰 | `aoci*.txt`、`.aoci/`（aoci-maintainer）；`docs/AUDIT/`、`docs/audits/`、`docs/垃圾桶/`（caliber-auditor/trash-manager）；各片区业务文件 |
| 禁写 | 任何移动/删除/改名/git add/commit/push；旧库/归档库（只读参考区） |

### 1.4 汇报与执行权

- 汇报对象：**Lead**。交付路径 + 行数 + 关键结论 + 风险 + 待裁决项。
- 执行权：**没有**。清理/移动/删除须 Lead 裁决后由 **trash-manager 或对应 owner** 执行；file-organizer 只做方案与复核。

---

## 2 顶层目录职责表（唯一口径）

> `docs/` 内部细分（specs/contracts/reports/notes…）见 `02_docs_structure.md`，本表只定义顶层职责；`modeling/` 的文档规范见 `04_modeling_and_claims.md`。

| 目录 / 文件 | 职责（单一口径） | 主 owner | 入库 | 边界 / 禁止 |
|---|---|---|---|---|
| `README.md` / `AGENTS.md` / `CLAUDE.md` | 工作区入口与维护规范主载体 | Lead | ✅ | 根目录只留入口文件，禁散放业务文件 |
| `requirements*.txt` / `pyproject.toml` | 依赖与环境说明 | Lead / 各片区 | ✅ | 版本锁定；不写业务参数 |
| `.gitignore` / `.gitattributes` | 版本控制规则 | Lead | ✅ | 变更需 Lead；不得用忽略规则藏证据 |
| `.env` | 本地密钥/路径 | 本地 | ❌ | 不入库；禁提交 |
| `aoci*.txt` + `.aoci/` | AOCI 根合同与治理资产 | aoci-maintainer | 按 AOCI 白名单 | 其他角色禁碰 |
| `src/` | 库代码（包化、可 import） | 各片区 owner | ✅ | 根目录禁放代码；实验入口放 `scripts/` 或批次目录 |
| `scripts/` | 可复用脚本、正式实验入口 | 各片区 owner | ✅ | 一次性脚本 → `scripts/scratch/`（不入库） |
| `config/` | 人工配置（yaml/json） | 各片区 owner | ✅ | 参数不硬编码；配置随实验记录 |
| `datas/` | 只读输入数据（规范数据集） | data/experiments owner | ✅ | 只读；派生数据写入实验批次，不回写 `datas/` |
| `experiments/` | **实验档案 = 唯一证据层** | experiments owner | ✅ | 一图一数必须回指本批次 `raw/tables/figures`；批次数多属正常形态 |
| `modeling/` | **建模文档唯一正本** | docs-modeling / math-modeler | ✅ | 建模正文不进 `docs/` |
| `docs/workspace/` | 工作区元文档（主线/迁移/团队/旧库） | Lead / docs-organizer | ✅ | 只放元文档 |
| `docs/specs/`（含 `contracts/`） | 规范、契约、手册 | docs-organizer + 各 owner | ✅ | 接口契约放 `contracts/` |
| `docs/AUDIT/` | 审计"规范/规则"（门禁） | caliber-auditor | ✅ 只读 | 普通角色禁改 |
| `docs/audits/` | 审计"记录"（每轮实际件） | caliber-auditor | ✅ 只读 | 只增不改 |
| `docs/preruns/` | PreRun 预注册 | 实验 owner | ✅ | 冻结后不改；变更另立版本 |
| `docs/reports/`（含 `experiments/`） | 结果/诊断报告 | 执行 owner | ✅ | 结论必须带证据路径与口径 |
| `docs/adoption/` | 采纳/追认/工程化记录 | Lead / owner | ✅ | 不修改历史追认件 |
| `docs/notes/` | 过程性笔记：`summaries/` 总结、`caliber/` 口径、`math/` 建模审查、`benchmarks/` 预算、`maintenance/` 维护 | 对应角色 | ✅ | 不替代报告/账本；不写未审计结论 |
| `team/` | agent 运行时（记忆/轨迹/dispatch） | Lead / 团队成员 | ❌ gitignored | 不放业务内容 |
| `results/` | **[可选] 本地重资产层**（采样池/权重/大中间件） | experiments owner | ❌ gitignored | 仅放"结论不引用"的重资产；必须有 README + 重建判据 |
| `out/` | **[可选] 运行产物（可重跑）** | 脚本 owner | ❌ gitignored | 必须有 README + 重跑命令 |
| `tmp/` | **[可选] 临时产物（用完即弃）** | 所有角色 | ❌ gitignored | **不得作为任何结论的证据**；禁长期驻留 |
| `logs/` | **[可选] 运行日志** | 各 owner | ❌ gitignored | 常规日志按保留期清；论文实验日志归档例外 |
| `patches/` | [可选] 补丁/第三方改动 | 片区 owner | ✅ | 每份补丁附来源、理由、适用范围 |
| `tests/` | [可选] 测试 | 片区 owner | ✅ | 用最小样本，大样本走 `datas/` |
| `assets/` | [可选] 图表源/图片/字体 | 片区 owner | ✅（超阈值除外） | 大文件按阈值报 owner，不入库 |
| `docs/垃圾桶/` | [流程] 审计隔离区（待改进/删除） | caliber-auditor + trash-manager | 按流程 | 禁止引用、禁止作为上下文输入 |

---

## 3 最小目录树（portable）

标记：**[核心]** = 默认必建；**[运行时]** = 默认建（可用 `-WithoutAgentRuntime` 跳过）；**[重资产]** = `-WithHeavyLayers` 建；**[可选]** = `-WithOptionalModules` 或按需手建；**[bootstrap]** = 由 `bootstrap.ps1` 写文件（scaffold 不建）；**[AOCI]** = 由 AOCI bootstrap 流程创建（scaffold 不建）。

```text
<workspace>/
├── README.md / AGENTS.md / CLAUDE.md          [bootstrap] 入口与规范
├── requirements*.txt / pyproject.toml         [bootstrap/项目] 依赖
├── .gitignore / .gitattributes                [bootstrap] 版本控制规则
│
├── src/                                       [核心] 库代码
├── scripts/                                   [核心] 可复用脚本
│   ├── experiments/  metrics/  quality/       [可选] 正式入口 / 指标 / 自检
│   └── scratch/                               [可选] 一次性脚本（gitignored）
├── config/                                    [核心] 配置
├── datas/                                     [核心] 只读输入数据
├── experiments/                               [核心] 实验档案（唯一证据层）
│   └── <YYYY-MM-DD>_<主题>/                   [实验 owner 建]
│       ├── README.md                          # 目的/设置/口径/结论/复现/证据清单
│       ├── raw/  tables/  figures/            # 原始产物 / 汇总表 / 图
│       └── datas/                             # [按需] 本批依赖的非现役数据集副本
├── modeling/                                  [核心] 建模文档唯一正本
├── docs/                                      [核心]
│   ├── workspace/                             [核心] 工作区元文档
│   ├── specs/                                 [核心] 规范/手册
│   │   └── contracts/                         [核心] 接口契约
│   ├── AUDIT/                                 [核心] 审计规范（只读）
│   ├── audits/                                [核心] 审计记录
│   ├── preruns/                               [核心] 预注册 PreRun
│   ├── reports/                               [核心] 结果报告
│   │   └── experiments/                       [核心] 主线实验报告
│   ├── adoption/                              [核心] 采纳/追认/工程化记录
│   └── notes/                                 [核心] 过程性笔记
│       ├── summaries/  caliber/  math/
│       └── benchmarks/  maintenance/
│
├── team/                                      [运行时] agent 运行时（gitignored）
│   ├── memory/                                [运行时] 记忆卡
│   └── trajectory/                            [运行时] 轨迹（gitignored）
│
├── results/                                   [重资产] 本地重资产层（gitignored）
├── out/                                       [重资产] 运行产物（gitignored）
├── tmp/                                       [重资产] 临时产物（gitignored，用完即弃）
├── logs/                                      [重资产] 运行日志（gitignored）
│
├── patches/  tests/  assets/                  [可选] 补丁 / 测试 / 图表源
│
├── aoci.txt / aoci.code.txt / aoci.meta.txt   [AOCI] 根合同（由 AOCI 流程写）
└── .aoci/                                     [AOCI] 治理资产（scaffold 不建）
```

**目录数量纪律**：`experiments/` 批次多是正确形态（不要因目录多判违规）；真正要防的是**同一职责出现两个目录**、**新产物落点不可猜**、**结论数字不可回指**。

---

## 4 建骨架：`scaffold.ps1` 用法

### 4.1 两种建骨架方式

| 场景 | 用什么 | 说明 |
|---|---|---|
| 全新/半空工作区，要一次装好入口文档+模板+git | `bootstrap/bootstrap.ps1` | 建目录 + 写 AGENTS/README/docs 索引/团队占位 + 可选 git init |
| 已有工作区只想补目录；或脚本化/CI 建骨架 | `bootstrap/scaffold.ps1` | **只建目录，不写任何文件**；幂等，不影响已有内容 |
| 想先预览会建哪些目录 | `scaffold.ps1 -WhatIf` | 只打印，不落盘 |

> **清单一致性**：`bootstrap.ps1` 内含一份目录清单；`scaffold.ps1` 的核心清单与之一致（默认另加 `team/trajectory/`）。两处若需调整，**以本文件 §3 为准并同步**；建议后续让 `bootstrap.ps1` 直接调用 `scaffold.ps1`，避免两处清单漂移（由 kit 负责人/Lead 决定，本文件不代改他人文件）。

### 4.2 参数表

| 参数 | 默认 | 作用 |
|---|---|---|
| `-Root <path>` | 当前目录 | 目标工作区根；不存在则创建（仅目录） |
| `-WithHeavyLayers` | 关 | 额外建 `results/`、`out/`、`tmp/`、`logs/`（本地重资产层，需 gitignore） |
| `-WithOptionalModules` | 关 | 额外建 `patches/`、`tests/`、`assets/`、`scripts/experiments/`、`scripts/metrics/`、`scripts/quality/`、`scripts/scratch/` |
| `-WithoutAgentRuntime` | 关 | 不建 `team/`、`team/memory/`、`team/trajectory/` |
| `-WhatIf` | — | 标准 PowerShell 预览开关：只显示将创建什么，不落盘 |

### 4.3 用法示例

```powershell
# 1) 预览（不落盘）
pwsh -File ./bootstrap/scaffold.ps1 -Root <workspace> -WhatIf

# 2) 建最小骨架（核心 + 团队运行时）
pwsh -File ./bootstrap/scaffold.ps1 -Root <workspace>

# 3) 科研主线常用：再加本地重资产层
pwsh -File ./bootstrap/scaffold.ps1 -Root <workspace> -WithHeavyLayers

# 4) 完整骨架（含可选模块）
pwsh -File ./bootstrap/scaffold.ps1 -Root <workspace> -WithHeavyLayers -WithOptionalModules

# 5) 只要核心目录（不要 team 运行时）
pwsh -File ./bootstrap/scaffold.ps1 -Root <workspace> -WithoutAgentRuntime
```

### 4.4 脚本保证（安全边界）

1. **只创建目录**：不写文件、不复制模板、不写 README、不写 .gitignore；
2. **不执行 git init**（git 由 `bootstrap.ps1` 或 Lead 决定）；
3. **不创建 AOCI 资产**（`.aoci/`、`aoci*.txt` 由 AOCI bootstrap 流程负责）；
4. **幂等**：已存在目录跳过、不覆盖、不报错；
5. **不碰已有内容**：不改任何现有文件/目录权限；
6. **ASCII 源码**：Windows PowerShell 5.1 与 pwsh 7+ 行为一致，不受控制台编码影响；
7. **可预览**：`-WhatIf` 零副作用。

### 4.5 建完后的 5 项校验

```powershell
# ① 目录存在性（顶层）
Get-ChildItem -LiteralPath <workspace> -Directory | Select-Object Name

# ② 关键子目录抽查
$must = 'src','scripts','config','datas','experiments','modeling',
        'docs/workspace','docs/specs','docs/AUDIT','docs/audits',
        'docs/preruns','docs/reports','docs/adoption','docs/notes','team/memory'
foreach ($d in $must) { if (-not (Test-Path (Join-Path <workspace> $d))) { Write-Warning ('missing ' + $d) } }

# ③ git 只看到"有锚文件"的目录（空目录不会出现，见 §5）
git -C <workspace> status --porcelain -uall

# ④ 重资产层是否被忽略
git -C <workspace> check-ignore results out tmp logs team

# ⑤ 跑一次 -WhatIf 应显示 0 个将创建（幂等证明）
pwsh -File ./bootstrap/scaffold.ps1 -Root <workspace> -WhatIf
```

---

## 5 空目录规则

### 5.1 git 不跟踪空目录

- 磁盘上空目录存在 ≠ git 里存在；`clone` 后空目录会消失，骨架看似"缺目录"。
- 因此：**需要入库的目录，必须有锚文件**；纯运行时/产物目录（`team/`、`results/`、`out/`、`tmp/`、`logs/`）可空，但要有规则说明且被 gitignore 覆盖。

### 5.2 锚文件选择（优先 README，其次 .gitkeep）

| 锚文件 | 何时用 | 要求 |
|---|---|---|
| `README.md`（首选） | 需要入库、需要说明职责/owner/保留规则/自检入口 | 8–20 行，模板见 §5.3 |
| `.gitkeep` | 纯占位、确实无内容可写（如测试 fixture 目录） | 必须在上级 README 说明该目录用途与保留理由 |
| 规则型 README（`tmp/README.md` 等） | 产物/临时区 | 写明"这里的东西不得作为结论证据"+ 清理周期 + owner |

### 5.3 目录 README 最小模板（复制用）

```markdown
# <目录名> —— <一句话职责>

- **owner**：<角色/片区>（写域见 docs/team 约定）
- **入库**：是 / 否（gitignored）
- **放什么**：<2–4 类内容，每类一行>
- **禁止放**：<越界内容，如：根目录散放文件、证据、临时脚本>
- **保留 / 清理**：<保留周期或"只增不改">
- **自检入口**：<命令或脚本路径，可留空>
```

### 5.4 空目录自检（体检项）

```powershell
# 列出磁盘存在但 git 里没有文件的目录（需入库的目录应报警）
$dirs = Get-ChildItem -LiteralPath <workspace> -Directory -Recurse -Force |
        Where-Object { $_.FullName -notmatch '[\\/]\.git([\\/]|$)' }
foreach ($d in $dirs) {
    $rel = [System.IO.Path]::GetRelativePath(<workspace>, $d.FullName)
    $hits = git -C <workspace> ls-files -- $rel | Measure-Object -Line
    if ($hits.Lines -eq 0) { Write-Output ('[no-anchor] ' + $rel) }
}
```

> 判断：命中项中，属于"需入库目录"的要补锚文件；属于 `team/`、`results/`、`out/`、`tmp/`、`logs/` 的正常（不入库）。

---

## 6 副产物与临时规则

### 6.1 副产物分类表

> 本项目实践：结论只住 `experiments/`；`results/`/`out/`/`tmp/` 是"本地副产物层"，必须在 README 里写清"不得引用"。

| 类型 | 典型形态 | 落点 | 入库 | 保留 / 清理 | 责任 |
|---|---|---|---|---|---|
| Python 缓存 | `__pycache__/`、`*.pyc`、`.pytest_cache/`、`.mypy_cache/`、`.ruff_cache/` | 生成处（gitignore） | ❌ | 随时清（工具自动产生） | 所有角色 |
| 一次性脚本 | `scripts/scratch/**` | `scripts/scratch/`（gitignored） | ❌ | 用完即删；只保留 README | 脚本 owner |
| 临时产物 | 冒烟输出、调试 json/csv/png | `tmp/<主题>/` | ❌ | **用完即弃**；最长 1–2 周；不得作为证据 | 所有角色 |
| 运行产物 | 闭环/映射/可视化输出 | `out/<主题>/` | ❌ | 可重跑；保留最近一次即可 | 脚本 owner |
| 运行日志 | `*.log`、`logs/` | `logs/` 或 `out/logs/` | ❌ | 常规 30 天；论文实验日志按命名归档例外 | 各 owner |
| 重资产 | 采样池 `.npz`、权重 `.pt`、ckpt | `results/<主线>_staging/` | ❌ | 按"重建三问"（§6.3）；单文件超阈值报 owner；季度复核 | experiments owner |
| 实验证据 | 批次 `raw/`/`tables/`/`figures/` + `README.md` | `experiments/<批次>/` | ✅ | 永久；随结论审计 | experiments owner |
| 备份/快照 | `*.bak`、`*副本*`、`backups/`、旧工作快照 | 仓库外归档区，或 `experiments/_legacy/_backups/` | ❌/归档 | 冻结留档、不引用；附 sha256 清单 | 各 owner → Lead |
| Office/系统临时 | `~$*`、`.DS_Store`、`Thumbs.db` | .gitignore | ❌ | 立即清 | 所有角色 |
| 隔离/垃圾桶 | 审计打回文档 | `docs/垃圾桶/` | 按流程 | 限时改进；过期 Lead 批准后 trash-manager 删 | caliber-auditor/trash-manager |
| 旧库/大归档 | 旧仓库、历史大文件 | 仓库外只读归档区 | ❌ | 永久冻结（只读），不删 | Lead |

### 6.2 硬规则（8 条）

1. **结论只在 `experiments/`**：`results/`/`out/`/`tmp/` 的内容不得作为结论证据（不是"可能有"，是规则）。
2. **缓存/临时/日志不入库**；根目录禁止散放文件（入口文件除外）。
3. **一个职责一个目录**：禁止第二套 `out/`/`results/`/`output/`；相似目录必须合并或明确差异化职责。
4. **大文件阈值**：二进制大文件（模型权重/数据池/PDF/视频）默认不入库；阈值与例外写进 `.gitignore` + 目录 README（例如"单文件 >20MB 一律不入库"，按项目定）。
5. **每个非缓存目录有说明**：README 写职责/owner/保留规则/自检入口（§5.3）。
6. **清理前必须"先登记、再动"**：清单（路径/大小/分类/入库状态）→ Lead 批准 → 执行 → 核验 → 写执行记录。
7. **删除必须回答两件事**："为什么能删"（重建判据）+ "如何恢复/回滚"（归档路径或 git 历史）。
8. **不得为了让 `git status` 变干净而删证据**：证据不在工作区就在历史/归档，绝不允许"删掉图清净"。

### 6.3 删除前"三问"（重建判据，按顺序）

1. **能重建吗？**——有生成脚本吗？脚本能跑通吗？
2. **重建成本可接受吗？**——分钟级 / 小时级 / 天级？"天级"视为不可重建，只许归档不许删。
3. **有别的副本吗？**——用 **SHA-256** 证明（不靠文件名/大小推断），且副本本身不在待删清单内。

任一问为"否/不确定" ⇒ **不许删，只许归档**，并在方案中写"待 owner 确认"。

### 6.4 标准清理流程（7 步）

1. **冻结窗口**：确认无进程/他人正在写目标目录；记录 `git status` 与 HEAD。
2. **只读盘点**：目录→大小/文件数/类型/入库状态/最近改动；生成机器可读清单（附录 B）。
3. **分类分级**：明显副产物 / 证据 / 规范与历史 / 必须保留；每项给"保留/归档/清理候选"与判据。
4. **出方案交 Lead**：现状表→分类表→禁删清单→分阶段步骤→回滚点→只读脚本→待裁决项。
5. **Lead 裁决**：批准范围、执行人、时间窗、是否先归档。
6. **执行（owner/trash-manager）**：先归档/登记 sha256，再删除；每一步留日志。
7. **核验 + 记录**：`git status` 无意外变化、引用断链 0、索引计数一致、AOCI 无旧路径残留；执行记录写 `docs/notes/maintenance/`。

### 6.5 垃圾桶与执行权

- 普通 agent **无权删除**任何文件；删除权：**Lead 批准 + trash-manager（或对应 owner）执行**。
- 审计打回的文档先入 `docs/垃圾桶/`（隔离），禁止引用、禁止作为上下文输入；限时改进，过期由审计员列明、Lead 批准后 trash-manager 删除。
- 归档 ≠ 删除：归档区在仓库外（只读），保留期结束后由 Lead 决定是否清空。

### 6.6 禁止的"清理"方式（反模式）

1. `git rm -r` 大目录但历史仍保留 → 以为省空间，实际没省（history 清理是独立决策，不能顺手做）。
2. 跨盘拷贝归档导致硬链接去重失效（逻辑大小与实占大小混淆，拷贝后膨胀数倍）。
3. 删除前不盘点、不登记、不核对引用 → 事后无法证明"删了什么/为什么能删"。
4. 把 `tmp/` 产物复制到 `experiments/` 当证据（临时产物不可复现）。
5. 只删"看起来大"的文件，不看它是否是唯一副本/交叉引用源。
6. 用"目录太多"当清理理由 → 批次多是正常形态，判据应是"职责重复/不可回指/无主"。

---

## 7 多文件夹可忍耐度评估（方法论）

### 7.1 六个判据

| # | 判据 | 直觉问题 | 红旗 |
|---|---|---|---|
| 1 | 职责唯一性 | 这个目录负责什么？ | 一个目录多职责 / 两个目录同职责 |
| 2 | 落点可猜 | 新文件该放哪？ | 同类文件到处放 / 根目录散放 |
| 3 | 证据可回指 | 结论数字能指到文件吗？ | 只有汇总没有 raw / 引用 `tmp` |
| 4 | 字节成本可解释 | 大文件为什么在这里？ | 大二进制入库 / 无重建说明 |
| 5 | 命名一致 | 同族目录命名规则一致吗？ | 日期/主题/大小写混用 |
| 6 | 索引覆盖 | 文档/目录索引能覆盖全部吗？ | 大量未登记、"孤儿"文件 |

### 7.2 分级

- **A 稳定**：职责清晰、有 README、索引覆盖、无越界产物。
- **B 待治理**：命名不统一、缺 README/锚文件、临时与正式混放——可排期整理。
- **C 需拆/需裁**：一个目录多职责、第二套产物目录、路径被广泛引用（动之前必须 Lead + AOCI 协调）。

### 7.3 何时体检

新工作区初始化后（基线）；大迁移后；大实验批次结束后；每季度例行一次。

### 7.4 体检报告结构（附录 A 模板）

现状表（目录→大小/文件数/类型/入库）→ 问题清单（分级）→ 风险（引用/证据/重建）→ 建议（保留/归档/清理/合并）→ 待裁决项。

---

## 8 目录准入与落点决策

### 8.1 新增目录准入清单（7 问，全过才建）

1. 职责能用一句话说清且不与现有目录重复吗？
2. 新文件会不会更该放已有目录？
3. 需要入库吗？若需要，锚文件 README 写好了吗？
4. 大文件/二进制会进来吗？gitignore 与阈值写了吗？
5. 谁 owner？写域边界写了吗？
6. 会被哪些文档/脚本引用（需同步索引/引用）？
7. 是否涉及 AOCI 受管文件或审计规范（是则先与 aoci-maintainer/caliber-auditor 协调）？

### 8.2 新文件落点决策树

```text
这个文件是"结论/证据"吗？ ──是─→ experiments/<批次>/（raw|tables|figures + README 登记）
   │否
是"规范/契约/手册"吗？ ──是─→ docs/specs/（契约 → docs/specs/contracts/）
   │否
是"结果/诊断报告"吗？ ──是─→ docs/reports/（主线 → reports/experiments/）
   │否
是"预注册 PreRun"吗？ ──是─→ docs/preruns/
   │否
是"过程性笔记/总结/预算/维护"吗？ ──是─→ docs/notes/<summaries|caliber|math|benchmarks|maintenance>/
   │否
是"建模正文/口径推导"吗？ ──是─→ modeling/
   │否
是"代码/脚本/配置/数据"吗？ ──是─→ src/ | scripts/ | config/ | datas/
   │否
是"临时产物/日志"吗？ ──是─→ tmp/ 或 out/ 或 logs/（gitignored，不入库、不作证据）
   │否
是"重资产（采样池/权重）"吗？ ──是─→ results/<主线>_staging/（gitignored，README 写重建判据）
   │否
→ 停下来问 Lead/owner，不要随手放根目录
```

### 8.3 移动/改名 SOP（涉及别人的文件时必须走）

1. 只读扫描引用（`rg` 路径/文件名）；列出受影响的文档、脚本、索引、AOCI 条目。
2. 出迁移清单（旧→新、sha256、引用清单、回滚点）；交 Lead 批准。
3. 由对应 owner 执行（file-organizer 不动手）。
4. 同步索引：docs-organizer 更新 `docs/README.md`（登记率 100%、断链 0）。
5. AOCI：aoci-maintainer 重绑受管文件（旧路径清 0）。
6. 断链检查 + `git status` 核验；写整理记录（谁、何时、为什么、旧→新）。
7. 大范围移动分批做，每批可独立 revert。

---

## 9 文件组织官角色启动提示词（可直接 spawn）

> 用法：把下面整段复制进 `spawn_teammate` 的 `prompt`，替换 `<workspace>`、`<project-name>`、`<lead>` 即可。

```text
你是 <project-name> 工作区的「文件组织官（file-organizer）」，向 Lead（<lead>）负责。工作区根：<workspace>。

## 先读（按顺序）
1. <workspace>/README.md、AGENTS.md（若存在）；
2. 本 kit 的 references/07_folder_scaffold.md（本文件）、references/01_audit_and_gates.md、references/02_docs_structure.md；
3. <workspace>/docs/workspace/PAPER_MAINLINE.md、MIGRATION_PLAN.md（或等价入口文档，若存在）。

## 你的职责（只出方案，不动文件）
- 维护顶层目录职责表与最小目录树（07 §2–§4）；新目录准入按 §8.1 七问审核；
- 定期目录体检（§7）：职责重复、第二套 out/results、根目录散放、空目录无锚、副产物越界、索引遗漏；
- 制定/复核空目录与副产物规则（§5–§6），出清理/归档方案（判据 + 分阶段步骤 + 回滚 + 核验）；
- 维护 bootstrap/scaffold.ps1 的目录清单：只提议改动，经 Lead/kit 负责人批准，不擅自改 kit 其他文件；
- 执行后复核：git status、引用断链、索引计数、AOCI 旧路径残留；执行记录写 <workspace>/docs/notes/maintenance/。

## 写域与禁区
- 写域：<workspace>/docs/notes/maintenance/（盘点/方案/执行记录）；本 kit 的 references/07 与 bootstrap/scaffold.ps1（提交由 Lead 决定）。
- 只读：全仓文件、git 索引、AOCI 状态、team 运行时。
- 禁写：src/、scripts/、config/、datas/、experiments/、modeling/、docs 正文与索引、AOCI 资产、审计规范/记录、team/ 运行时。
- 禁止：移动/删除/重命名/覆盖任何文件；git add/commit/push；替 owner 执行；在旧库/归档库写文件。

## 工作方法（每个任务）
1. 只读盘点：顶层目录大小/文件数/类型/入库状态；记录 git status 与 HEAD；
2. 分类：副产物 / 实验证据 / 规范与历史 / 必须保留；删除前三问（脚本？成本？副本 sha256？）；
3. 出方案：现状表→分类表→禁删清单→分阶段步骤→只读盘点脚本→待裁决项；
4. 交 Lead 裁决（范围/执行人/时间窗/是否先归档）；
5. 执行后复核并写执行记录；不把"建议"写成"已执行"。

## 第一条消息的交付（初始任务）
1. 核对目录骨架与 07 §2/§3：缺失、多余、职责冲突各列一行；
2. 做一次只读盘点（顶层目录 + 明显副产物；示例级即可），产出机器可读清单（路径/大小/文件数/分类/入库状态）；
3. 向 Lead 汇报三件事：目录职责差异、副产物与空目录问题清单、需要 Lead 裁决的项。
不要执行任何移动/删除。

## 禁止事项
- 不臆断文件归属；不越权写他人片区；不自行决定删除；
- 不与 auditor / AOCI / 文档组织员的写域重叠；
- 不把当前项目具体数字写进可移植模板（示例须标注）；
- 不因为"目录太多"就判违规（实验批次多是正常形态，判据见 07 §7）。

## 完成判据
每份交付都含：现状表 + 分类/判据 + 风险与回滚 + 可复现只读脚本 + 待裁决项；Lead 据此可直接派活执行。
```

---

## 10 禁止事项（红线）

1. 禁 file-organizer 自己移动/删除/改名文件（只出方案）。
2. 禁把 `results/`/`out/`/`tmp` 内容当结论证据；禁在根目录散放非入口文件。
3. 禁创建"第二套" `out/`/`results/`/`output/`；禁一个目录多职责长期共存。
4. 禁删除未登记/未归档/未核实的文件；禁删证据让 `git` 变干净。
5. 禁越权写别人写域（含 AOCI、审计规范/记录、文档索引正文）。
6. 禁把临时/冒烟产物伪装成正式实验产物。
7. 禁在可移植模板/文档里写死当前项目的具体实验数字（示例必须标注）。
8. 禁绕过 Lead 直接改目录结构；禁自行 git 提交/推送。
9. 禁在旧库/归档库（只读区）写任何文件。

---

## 11 与其他 reference 的接口

| 需要什么 | 去哪里看 | 边界 |
|---|---|---|
| 审计/门禁/证据分级/删除执行权 | `01_audit_and_gates.md` | 删除须 Lead 批准 + trash-manager/owner 执行 |
| docs/ 内部结构、README 索引、命名断链 | `02_docs_structure.md` | 本文件只定义顶层职责；docs 内部归 docs-organizer |
| AOCI 资产/受管文件/旧路径重绑 | `03_aoci_bootstrap.md` | aoci 卷与 `.aoci/` 由 aoci-maintainer 维护 |
| 建模文档落点与结构 | `04_modeling_and_claims.md` | 建模正文统一 `modeling/` |
| 日志/总结落点与写法 | `05_communication_and_logs.md` | 日志在 `logs/` 与 `docs/notes/summaries/` |
| 预算/墙钟/基准产物落点 | `06_budget_and_benchmarks.md` | 预算结果进 `docs/notes/benchmarks/` |
| 新工作区 0→1 启动顺序 | `RUNBOOK.md` | 先 scaffold/bootstrap，再 spawn 团队 |
| 全局硬规则/触发条件 | `../SKILL.md` | 与本文冲突时以 SKILL/AGENTS 为准 |

---

## 12 常见坑（踩过，按频率排序）

1. **建了目录没锚文件**：`clone` 后目录消失，骨架"缺目录"——需入库目录必须有 README。
2. **两处目录清单漂移**：`bootstrap.ps1` 与 `scaffold.ps1` 各写一份清单，改一处忘另一处——以 07 §3 为准并同步，建议 bootstrap 调用 scaffold。
3. **用 `.gitkeep` 代替 README**：半年后没人知道该目录用途——README 优先。
4. **把 `tmp/` 产物当证据**：不可复现，结论被审计打回。
5. **逻辑大小 ≠ 实占**：硬链接去重后"逻辑 12GB、实占 5GB"（[示例]），按逻辑估回收会高估；跨盘拷贝会把硬链接展开。
6. **根目录第二个 README/第二套 results**：落点不可猜——一个职责一个目录。
7. **目录移动后断链**：文档/脚本/AOCI 引用旧路径——移动 SOP（§8.3）必须走完。
8. **清理没写执行记录**：无法证明"删了什么/为什么能删"——每次清理必写 `docs/notes/maintenance/`。
9. **用 `git rm` 当瘦身**：历史仍保留，磁盘没省——history 清理是独立决策。
10. **无主目录**：没有 owner 的目录最后都变成垃圾场——准入清单（§8.1）第 5 问必须先答。

---

## 附录 A 目录体检报告模板（复制）

```markdown
# 目录体检报告（<日期>）

## 1 范围与方法
- 盘点范围：<workspace> 顶层 + <N> 个子目录；方法：只读扫描 + git ls-files + 体积统计。
- 未查：<明确列出未覆盖项>。

## 2 现状表
| 目录 | 逻辑大小 | 实占 | 文件数 | 入库 | owner | 分级 |
|---|---|---|---|---|---|---|

## 3 问题清单
| # | 问题 | 位置 | 分级(A/B/C) | 建议 | 风险 |
|---|---|---|---|---|---|

## 4 副产物与空目录
| 类型 | 位置 | 大小 | 建议(保留/归档/清理) | 判据 |
|---|---|---|---|---|

## 5 待 Lead 裁决
1. <问题>：建议 <方案>，默认 <动作>，影响 <范围>。
```

## 附录 B 清理候选清单 JSON（示例结构）

```json
{
  "schema": "workspace-cleanup-candidates/v1",
  "generatedAt": "<ISO-8601>",
  "workspace": "<workspace>",
  "authority": "只读分析清单；执行需 Lead 批准（见 07 §6.4）",
  "physicalVsLogical": "<如有硬链接/去重，写明口径差异>",
  "phases": [
    {
      "id": "A",
      "name": "<阶段名，如：零风险副产物>",
      "estimatedPhysicalFreeGB": "<估算值>",
      "items": [
        {
          "path": "<相对路径>",
          "type": "dir | file | pattern",
          "logicalMB": "<估算>",
          "files": "<数量>",
          "git": "tracked | ignored | untracked",
          "rationale": "<为什么能删：重建方式/成本/副本 sha256>",
          "risk": "低 | 中 | 高"
        }
      ]
    }
  ],
  "keep": ["<禁删清单>"],
  "forbidden": ["<红线>"]
}
```

---

*本文件是 Team Bootstrap Kit 的 07 号参考件，可移植使用：不写死任何具体项目/实验数字；示例均标注或使用占位符。修改本文件时只改本文件，并同步 MANIFEST/SKILL 的引用。*

param(
  [Parameter(Mandatory=$true)][string]$Workspace,
  [ValidateSet("auto","fresh","merge")][string]$Mode = "auto",
  [switch]$InitGit,
  [switch]$Force
)

$ErrorActionPreference = "Stop"
try { [Console]::OutputEncoding = [System.Text.UTF8Encoding]::new($false); $OutputEncoding = [Console]::OutputEncoding } catch {}
$KitRoot = Split-Path -Parent $PSScriptRoot
if (-not (Test-Path $KitRoot)) { throw "找不到 kit 根目录: $KitRoot" }
$Workspace = [System.IO.Path]::GetFullPath($Workspace)
New-Item -ItemType Directory -Path $Workspace -Force | Out-Null

$existing = @(Get-ChildItem -LiteralPath $Workspace -Force -ErrorAction SilentlyContinue | Where-Object { $_.Name -notin @(".git",".gitignore") })
$isEmpty = ($existing.Count -eq 0)
if ($Mode -eq "auto") { $Mode = if ($isEmpty) { "fresh" } else { "merge" } }
if ($Mode -eq "fresh" -and -not $isEmpty) { throw "非空工作区不能用 fresh；请用 -Mode merge（-Force 仅用于 merge 覆盖并备份）" }

$report = New-Object System.Collections.Generic.List[string]
$report.Add("# BOOTSTRAP_REPORT ($(Get-Date -Format "yyyy-MM-dd HH:mm"))")
$report.Add("")
$report.Add("- workspace: $Workspace")
$report.Add("- mode: $Mode")
$report.Add("- workspace_empty: $isEmpty")
$report.Add("")

$dirs = @(
  "src","scripts","config","datas","modeling","experiments",
  "docs","docs/workspace","docs/specs","docs/specs/contracts","docs/preruns",
  "docs/reports","docs/reports/experiments","docs/adoption","docs/AUDIT","docs/audits",
  "docs/notes","docs/notes/caliber","docs/notes/summaries","docs/notes/math",
  "docs/notes/benchmarks","docs/notes/maintenance",
  "team","team/memory","team/trajectory"
)
foreach ($d in $dirs) { New-Item -ItemType Directory -Path (Join-Path $Workspace $d) -Force | Out-Null }
$report.Add("- directories: ensured $($dirs.Count)")

function Backup-File([string]$path) {
  $bak = "$path.bak." + (Get-Date -Format "yyyyMMddHHmmss")
  Copy-Item -LiteralPath $path -Destination $bak -Force
  $script:report.Add("- backup: $bak")
}
function Write-TextFile([string]$dst, [string]$text) {
  if (Test-Path $dst) {
    if (-not $Force) { $script:report.Add("- skipped existing: $dst"); return }
    Backup-File $dst
  }
  $parent = Split-Path -Parent $dst
  if ($parent) { New-Item -ItemType Directory -Path $parent -Force | Out-Null }
  Set-Content -LiteralPath $dst -Value $text -Encoding UTF8
  $script:report.Add("- wrote: $dst")
}

$projectName = Split-Path -Leaf $Workspace
$date = Get-Date -Format "yyyy-MM-dd"
$map = @{
  "{{WORKSPACE}}" = $Workspace; "{{PROJECT_NAME}}" = $projectName;
  "{{ARCHIVE_REPO}}" = "（按实际填写旧库/归档路径）"; "{{PYTHON_PATH}}" = "python"; "{{DATE}}" = $date
}

# 入口文件
$agentsSrc = Join-Path $KitRoot "templates/AGENTS.md.template"
if (Test-Path $agentsSrc) {
  $agents = Get-Content -LiteralPath $agentsSrc -Raw -Encoding UTF8
  foreach ($k in $map.Keys) { $agents = $agents.Replace($k, $map[$k]) }
  Write-TextFile (Join-Path $Workspace "AGENTS.md") $agents
}

$readme = @'
# __PROJECT__

> 本工作区由 `research-team-bootstrap` 初始化；先读 `docs/workspace/research-team-bootstrap/README_FIRST.md`。
> 旧库/归档只读；同步由用户下令。

## 目录职责

| 位置 | 职责 |
|---|---|
| `src/ scripts/ config/` | 代码与配置 |
| `datas/` | 输入数据 |
| `modeling/` | 建模文档唯一正本 |
| `experiments/` | 实验批次（唯一输出/证据位置） |
| `docs/workspace/` | 工作区元文档（含启动器） |
| `docs/specs/` | 规范/契约 |
| `docs/AUDIT/` `docs/audits/` | 审计规范 / 审计记录 |
| `docs/notes/` | 笔记/总结/审查/预算/维护 |
| `team/` | agent 团队运行时 |

## 下一步

1. 按 `docs/workspace/research-team-bootstrap/README_FIRST.md` 启动；
2. spawn 团队；配置 AOCI/XERJ；跑一次空实验闭环；
3. docs-organizer 重建 `docs/README.md` 索引。

## 维护

- 用户沟通按 `docs/specs/AGENTS-communication.md`；
- 实验门禁见 `docs/workspace/research-team-bootstrap/references/01_audit_and_gates.md`。
'@
$readme = $readme.Replace('__PROJECT__', $projectName)
Write-TextFile (Join-Path $Workspace "README.md") $readme

$docsReadme = @'
# docs 索引（初始化版，待 docs-organizer 重建）

> 本文件由 `research-team-bootstrap` 生成，仅作占位；请 docs-organizer 按 `workspace/research-team-bootstrap/references/02_docs_structure.md` 重建。

## 目录

| 路径 | 职责 |
|---|---|
| `workspace/` | 工作区元文档 + 科研团队启动器 |
| `specs/` | 规范/契约 |
| `preruns/` | 预注册实验设计 |
| `reports/` | 结果报告 |
| `adoption/` | 采纳/工程化记录 |
| `AUDIT/` | 审计规范 |
| `audits/` | 审计记录 |
| `notes/` | 笔记/总结/审查/预算/维护 |

## 登记状态

- 启动器初始化时仅建目录；具体文件由团队生成后登记；
- 登记要求：100% 登记、断链 0（见 workspace/research-team-bootstrap/references/02_docs_structure.md）。
'@
Write-TextFile (Join-Path $Workspace "docs/README.md") $docsReadme

# 团队占位
$rosterSrc = Join-Path $KitRoot "templates/team_roster.json"
if (Test-Path $rosterSrc) {
  $rosterDst = Join-Path $Workspace "team/roster.json"
  if ((Test-Path $rosterDst) -and -not $Force) { $report.Add("- skipped existing: team/roster.json") } else { if (Test-Path $rosterDst) { Backup-File $rosterDst }; Copy-Item -LiteralPath $rosterSrc -Destination $rosterDst -Force; $report.Add("- wrote: team/roster.json") }
}
$leadSrc = Join-Path $KitRoot "templates/memory/lead.md"
if (Test-Path $leadSrc) {
  $lead = Get-Content -LiteralPath $leadSrc -Raw -Encoding UTF8
  foreach ($k in $map.Keys) { $lead = $lead.Replace($k, $map[$k]) }
  Write-TextFile (Join-Path $Workspace "team/memory/lead.md") $lead
}

$meta = @{
  "docs/workspace/PAPER_MAINLINE.md" = "# 论文主线（待填）`n`n- 目标/贡献/保留清单：按项目填写。`n";
  "docs/workspace/MIGRATION_PLAN.md" = "# 工作区迁移状态（待填）`n`n- 来源/目标/已迁移/待办：按项目填写。`n";
  "docs/workspace/TEAM_MIGRATION.md" = "# 团队迁移与协议（待填）`n`n- 角色/写域/门禁：按启动器 references 填写。`n";
  "docs/workspace/MIGRATION_OLD_UNTRACKED.md" = "# 旧库未跟踪件处置（待填）`n`n- 清单/归档 commit/裁定：按项目填写。`n"
}
foreach ($k in $meta.Keys) { Write-TextFile (Join-Path $Workspace $k) $meta[$k] }

$gitignore = @("# Python","__pycache__/","*.pyc",".venv/",".venv*/","tmp/","logs/","out/","*.log","# agent runtime","team/trajectory/","# OS",".DS_Store","Thumbs.db") -join "`n"
Write-TextFile (Join-Path $Workspace ".gitignore") $gitignore

# 把启动器本体复制进新工作区（供新团队读取 references/templates）
$kitDst = Join-Path $Workspace "docs/workspace/research-team-bootstrap"
if ([System.IO.Path]::GetFullPath($kitDst) -ne [System.IO.Path]::GetFullPath($KitRoot)) {
  New-Item -ItemType Directory -Path $kitDst -Force | Out-Null
  foreach ($item in @("README_FIRST.md","SKILL.md","MANIFEST.md","PROMPT_TO_LEADER.md","references","templates")) {
    $src = Join-Path $KitRoot $item
    $dstItem = Join-Path $kitDst $item
    if (-not (Test-Path $src)) { continue }
    if (Test-Path $dstItem) {
      if (-not $Force) { $report.Add("- skipped existing kit item: $dstItem"); continue }
      $bak = "$dstItem.bak." + (Get-Date -Format "yyyyMMddHHmmss")
      Move-Item -LiteralPath $dstItem -Destination $bak -Force
      $report.Add("- backup kit item: $bak")
    }
    Copy-Item -LiteralPath $src -Destination $dstItem -Recurse -Force
    $report.Add("- copied kit item: $dstItem")
  }
}
# 未解析占位符检查
$unresolved = @()
foreach ($p in @("AGENTS.md","README.md","docs/README.md")) { $f = Join-Path $Workspace $p; if (Test-Path $f) { $hits = Select-String -LiteralPath $f -Pattern "\{\{[^}]+\}\}" -AllMatches; if ($hits) { $unresolved += $p } } }
if ($unresolved.Count -gt 0) { $report.Add("- WARN unresolved placeholders in: $($unresolved -join ", ")") } else { $report.Add("- placeholders: resolved (no {{...}} left in entry files)") }

$reportPath = Join-Path $Workspace "docs/workspace/BOOTSTRAP_REPORT.md"
New-Item -ItemType Directory -Path (Split-Path -Parent $reportPath) -Force | Out-Null
Set-Content -LiteralPath $reportPath -Value ($report -join "`n") -Encoding UTF8

if ($InitGit) {
  if (Get-Command git -ErrorAction SilentlyContinue) {
    if (-not (Test-Path (Join-Path $Workspace ".git"))) { git -C $Workspace init | Out-Null; Write-Host "  + git init（未提交）" }
  } else { Write-Warning "未找到 git，跳过 -InitGit" }
}
Write-Host ""
Write-Host "完成：$Workspace（mode=$Mode）"
Write-Host "报告：$reportPath"
Write-Host "下一步：读 docs/workspace/research-team-bootstrap/README_FIRST.md；spawn 团队；配置 AOCI/XERJ；跑空实验闭环。"

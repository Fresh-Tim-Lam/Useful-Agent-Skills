#Requires -Version 5.1
<#
.SYNOPSIS
    Create a portable research + agent-team workspace directory skeleton.

.DESCRIPTION
    Part of the TN_PDN research-team-bootstrap kit (see references/07_folder_scaffold.md).

    This script ONLY creates directories. It does NOT write files, does NOT run
    git init, does NOT copy templates and does NOT create AOCI assets.
    Existing directories are never modified. The script is idempotent.

    Default skeleton = core layout + agent runtime (team/memory, team/trajectory).
    Optional switches add local-only heavy layers and optional modules.

    Design notes:
    - ASCII-only source so it behaves identically under Windows PowerShell 5.1
      and PowerShell 7+ regardless of the console code page.
    - Use -WhatIf to preview every creation without touching the disk.
    - Core directory list is kept in sync with bootstrap/bootstrap.ps1.

.PARAMETER Root
    Target workspace root. Defaults to the current directory. Created when missing.

.PARAMETER WithHeavyLayers
    Also create local-only artifact layers: results/, out/, tmp/, logs/.
    These directories are normally gitignored and hold rebuildable artifacts.

.PARAMETER WithOptionalModules
    Also create optional modules: patches/, tests/, assets/, scripts/experiments/,
    scripts/metrics/, scripts/quality/, scripts/scratch/.

.PARAMETER WithoutAgentRuntime
    Skip team/, team/memory/, team/trajectory/ (runtime only, usually gitignored).

.EXAMPLE
    PS> ./scaffold.ps1 -Root D:/research/my-paper

.EXAMPLE
    PS> ./scaffold.ps1 -Root . -WithHeavyLayers -WithOptionalModules

.EXAMPLE
    PS> ./scaffold.ps1 -Root D:/research/my-paper -WhatIf

.NOTES
    Kit : research-team-bootstrap
    File: bootstrap/scaffold.ps1
    Ver : v1.0 (2026-11-26)
#>
[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [Parameter(Position = 0)]
    [string]$Root = (Get-Location).Path,

    [switch]$WithHeavyLayers,
    [switch]$WithOptionalModules,
    [switch]$WithoutAgentRuntime
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Resolve-WorkspaceRoot {
    param([string]$Path)
    if (-not [System.IO.Path]::IsPathRooted($Path)) {
        $Path = [System.IO.Path]::Combine((Get-Location).Path, $Path)
    }
    return [System.IO.Path]::GetFullPath($Path)
}

function Get-FullChildPath {
    param([string]$Base, [string]$Relative)
    $sep = [string]([System.IO.Path]::DirectorySeparatorChar)
    $normalized = $Relative -replace '/', $sep
    return [System.IO.Path]::Combine($Base, $normalized)
}

# Core layout: keep in sync with bootstrap/bootstrap.ps1.
$coreDirs = @(
    'src'
    'scripts'
    'config'
    'datas'
    'modeling'
    'experiments'
    'docs'
    'docs/workspace'
    'docs/specs'
    'docs/specs/contracts'
    'docs/preruns'
    'docs/reports'
    'docs/reports/experiments'
    'docs/adoption'
    'docs/AUDIT'
    'docs/audits'
    'docs/notes'
    'docs/notes/caliber'
    'docs/notes/summaries'
    'docs/notes/math'
    'docs/notes/benchmarks'
    'docs/notes/maintenance'
)

# Agent runtime (gitignored by default in the kit).
$runtimeDirs = @(
    'team'
    'team/memory'
    'team/trajectory'
)

# Local-only heavy artifact layers (-WithHeavyLayers).
$heavyDirs = @(
    'results'
    'out'
    'tmp'
    'logs'
)

# Optional modules (-WithOptionalModules).
$optionalDirs = @(
    'patches'
    'tests'
    'assets'
    'scripts/experiments'
    'scripts/metrics'
    'scripts/quality'
    'scripts/scratch'
)

$selected = New-Object 'System.Collections.Generic.List[string]'
foreach ($d in $coreDirs) { $selected.Add($d) }
if (-not $WithoutAgentRuntime.IsPresent) {
    foreach ($d in $runtimeDirs) { $selected.Add($d) }
}
if ($WithHeavyLayers.IsPresent) {
    foreach ($d in $heavyDirs) { $selected.Add($d) }
}
if ($WithOptionalModules.IsPresent) {
    foreach ($d in $optionalDirs) { $selected.Add($d) }
}

$rootFull = Resolve-WorkspaceRoot -Path $Root
if (Test-Path -LiteralPath $rootFull -PathType Leaf) {
    throw "Root points to a file, not a directory: $rootFull"
}

Write-Host ('[scaffold] workspace root : ' + $rootFull)
Write-Host ('[scaffold] directories    : ' + $selected.Count)
Write-Host ('[scaffold] agent runtime  : ' + (-not $WithoutAgentRuntime.IsPresent))
Write-Host ('[scaffold] heavy layers   : ' + $WithHeavyLayers.IsPresent)
Write-Host ('[scaffold] optional mods  : ' + $WithOptionalModules.IsPresent)
Write-Host ''

$created = 0
$existing = 0
$planned = 0

if (-not (Test-Path -LiteralPath $rootFull -PathType Container)) {
    if ($PSCmdlet.ShouldProcess($rootFull, 'Create workspace root directory')) {
        New-Item -ItemType Directory -Path $rootFull -Force | Out-Null
        $created++
        Write-Host ('[create] ' + $rootFull)
    }
    else {
        $planned++
        Write-Host ('[preview] ' + $rootFull)
    }
}

foreach ($rel in $selected) {
    $full = Get-FullChildPath -Base $rootFull -Relative $rel
    if (Test-Path -LiteralPath $full -PathType Container) {
        $existing++
        continue
    }
    if ($PSCmdlet.ShouldProcess($full, 'Create directory')) {
        New-Item -ItemType Directory -Path $full -Force | Out-Null
        $created++
        Write-Host ('[create] ' + $rel)
    }
    else {
        $planned++
        Write-Host ('[preview] ' + $rel)
    }
}

Write-Host ''
Write-Host ('[scaffold] done: created={0}, already-existed={1}, preview-only={2}' -f $created, $existing, $planned)
Write-Host '[scaffold] note: no files are written; empty directories are not tracked by git.'
Write-Host '[scaffold] next: run bootstrap/bootstrap.ps1 to copy templates and write entry documents.'
if ($WithHeavyLayers.IsPresent) {
    Write-Host '[scaffold] reminder: results/ out/ tmp/ logs/ must be gitignored and keep their README rules.'
}

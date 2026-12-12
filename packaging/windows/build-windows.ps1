<#
.SYNOPSIS
    Build Godot Docs Khmer Windows executable, Inno Setup installer (.exe), and WiX MSI (.msi).
.DESCRIPTION
    Designed for GitHub Actions windows-latest (and local Windows builds):
      1. Packages packaging/windows/launcher.py into GodotDocsKhmer.exe via PyInstaller.
      2. Builds godot-docs-khmer-setup.exe via Inno Setup 6 (iscc).
      3. Builds godot-docs-khmer.msi via WiX Toolset v4 (wix build).
      4. Verifies both installer artifacts exist and are non-empty.
#>

[CmdletBinding()]
param(
    [string]$DocsHtmlDir = "",
    [string]$OutputDir = "",
    [string]$Version = "1.0.0"
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

function Write-Step {
    param([string]$Message)
    Write-Host ""
    Write-Host "==> $Message" -ForegroundColor Cyan
}

function Write-Info {
    param([string]$Message)
    Write-Host "    $Message"
}

function Assert-LastExitCode {
    param([string]$CommandName)
    if ($LASTEXITCODE -ne 0) {
        throw "$CommandName failed with exit code $LASTEXITCODE."
    }
}

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$RepoRoot = (Resolve-Path (Join-Path $ScriptDir "..\..")).Path

if ([string]::IsNullOrWhiteSpace($DocsHtmlDir)) {
    $Candidates = @(
        (Join-Path $RepoRoot "_build\html"),
        (Join-Path $RepoRoot "html")
    )
    foreach ($Candidate in $Candidates) {
        if (Test-Path (Join-Path $Candidate "index.html")) {
            $DocsHtmlDir = (Resolve-Path $Candidate).Path
            break
        }
    }
}

if ([string]::IsNullOrWhiteSpace($DocsHtmlDir) -or -not (Test-Path (Join-Path $DocsHtmlDir "index.html"))) {
    throw "Could not find Sphinx HTML output (index.html). Pass -DocsHtmlDir <path> or build docs into _build\html first."
}
$DocsHtmlDir = (Resolve-Path $DocsHtmlDir).Path

if ([string]::IsNullOrWhiteSpace($OutputDir)) {
    $OutputDir = Join-Path $RepoRoot "dist\windows"
}
New-Item -ItemType Directory -Force -Path $OutputDir | Out-Null
$OutputDir = (Resolve-Path $OutputDir).Path

$StagingDir = Join-Path $OutputDir "staging"
$BuildTmpDir = Join-Path $OutputDir "build-tmp"
New-Item -ItemType Directory -Force -Path $StagingDir, $BuildTmpDir | Out-Null

# Normalize version to numeric X.Y.Z for Inno Setup / WiX MSI
if ($Version -notmatch '^\d+\.\d+\.\d+(\.\d+)?$') {
    Write-Info "Non-numeric version '$Version' detected; defaulting installer version to 1.0.0."
    $Version = "1.0.0"
}

Write-Step "Configuration"
Write-Info "RepoRoot   : $RepoRoot"
Write-Info "DocsHtmlDir: $DocsHtmlDir"
Write-Info "OutputDir  : $OutputDir"
Write-Info "Version    : $Version"

# 1. Build GodotDocsKhmer.exe via PyInstaller
Write-Step "Building GodotDocsKhmer.exe with PyInstaller"
$PythonCmd = Get-Command python -ErrorAction SilentlyContinue
if (-not $PythonCmd) {
    throw "Python was not found in PATH."
}

$HasPyInstaller = $true
try {
    & python -m PyInstaller --version | Out-Null
    if ($LASTEXITCODE -ne 0) { $HasPyInstaller = $false }
} catch {
    $HasPyInstaller = $false
}

if (-not $HasPyInstaller) {
    Write-Info "Installing PyInstaller via pip..."
    & python -m pip install --upgrade pyinstaller
    Assert-LastExitCode "pip install pyinstaller"
}

$LauncherPy = Join-Path $ScriptDir "launcher.py"
& python -m PyInstaller `
    --noconfirm `
    --clean `
    --onefile `
    --windowed `
    --icon (Join-Path $ScriptDir "app_icon.ico") `
    --name GodotDocsKhmer `
    --distpath $StagingDir `
    --workpath $BuildTmpDir `
    --specpath $BuildTmpDir `
    $LauncherPy
Assert-LastExitCode "PyInstaller"

$LauncherExe = Join-Path $StagingDir "GodotDocsKhmer.exe"
if (-not (Test-Path $LauncherExe) -or (Get-Item $LauncherExe).Length -le 0) {
    throw "PyInstaller output missing or empty: $LauncherExe"
}
Write-Info "Built: $LauncherExe ($([math]::Round((Get-Item $LauncherExe).Length / 1MB, 2)) MB)"

# 2. Build godot-docs-khmer-setup.exe via Inno Setup 6
Write-Step "Building godot-docs-khmer-setup.exe with Inno Setup 6"
$IsccCmd = Get-Command iscc -ErrorAction SilentlyContinue
if ($IsccCmd) {
    $IsccExe = $IsccCmd.Source
} else {
    $IsccCandidates = @(
        "${env:ProgramFiles(x86)}\Inno Setup 6\ISCC.exe",
        "${env:ProgramFiles}\Inno Setup 6\ISCC.exe"
    )
    $IsccExe = $IsccCandidates | Where-Object { Test-Path $_ } | Select-Object -First 1
}

if (-not $IsccExe) {
    Write-Info "Inno Setup 6 not found; installing via Chocolatey..."
    & choco install innosetup -y --no-progress
    Assert-LastExitCode "choco install innosetup"
    $IsccExe = "${env:ProgramFiles(x86)}\Inno Setup 6\ISCC.exe"
    if (-not (Test-Path $IsccExe)) {
        throw "ISCC.exe not found after installation."
    }
}

$IssScript = Join-Path $ScriptDir "installer.iss"
& $IsccExe `
    "/DMyAppVersion=$Version" `
    "/DExePath=$LauncherExe" `
    "/DHtmlDir=$DocsHtmlDir" `
    "/DOutDir=$OutputDir" `
    $IssScript
Assert-LastExitCode "Inno Setup (iscc)"

# 3. Build godot-docs-khmer.msi via WiX Toolset v4
Write-Step "Building godot-docs-khmer.msi with WiX Toolset v4"
$WixCmd = Get-Command wix -ErrorAction SilentlyContinue
if ($WixCmd) {
    $WixExe = $WixCmd.Source
} else {
    $DotnetWix = Join-Path $env:USERPROFILE ".dotnet\tools\wix.exe"
    if (Test-Path $DotnetWix) {
        $WixExe = $DotnetWix
    } else {
        Write-Info "WiX v4 CLI not found; installing via dotnet tool..."
        & dotnet tool install --global wix --version 4.*
        Assert-LastExitCode "dotnet tool install wix"
        $WixExe = $DotnetWix
        if (-not (Test-Path $WixExe)) {
            $WixExe = "wix"
        }
    }
}

$GenHtmlWxsPy = Join-Path $ScriptDir "gen_html_wxs.py"
$HtmlFilesWxs = Join-Path $BuildTmpDir "html_files.wxs"
& python $GenHtmlWxsPy --html-dir $DocsHtmlDir --out $HtmlFilesWxs
Assert-LastExitCode "gen_html_wxs.py"

$WxsScript = Join-Path $ScriptDir "installer.wxs"
$MsiPath = Join-Path $OutputDir "godot-docs-khmer.msi"
& $WixExe build $WxsScript $HtmlFilesWxs `
    -arch x64 `
    -d "AppVersion=$Version" `
    -d "ExePath=$LauncherExe" `
    -o $MsiPath
Assert-LastExitCode "WiX (wix build)"

# 4. Verify both installer outputs exist and are non-empty
Write-Step "Verifying installer artifacts"
$SetupExePath = Join-Path $OutputDir "godot-docs-khmer-setup.exe"
$Artifacts = @(
    @{ Name = "EXE Installer"; Path = $SetupExePath },
    @{ Name = "MSI Installer"; Path = $MsiPath }
)

foreach ($Artifact in $Artifacts) {
    if (-not (Test-Path $Artifact.Path)) {
        throw "Missing expected output: $($Artifact.Path)"
    }
    $Item = Get-Item $Artifact.Path
    if ($Item.Length -le 0) {
        throw "Output file is empty (0 bytes): $($Artifact.Path)"
    }
    $SizeMB = [math]::Round($Item.Length / 1MB, 2)
    Write-Info "$($Artifact.Name): $($Item.FullName) ($($Item.Length) bytes / $SizeMB MB)"
}

Write-Step "Windows packaging completed successfully."

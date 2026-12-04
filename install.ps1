#requires -Version 5.1

[CmdletBinding()]
param(
    [switch]$Force,
    [ValidateSet('antigravity', 'codex')]
    [string]$Target = 'antigravity',
    [string]$InstallRoot,
    [string]$Branch = 'main'
)

$ErrorActionPreference = 'Stop'

if ([string]::IsNullOrWhiteSpace($InstallRoot)) {
    if ($Target -eq 'codex') {
        $InstallRoot = Join-Path $env:USERPROFILE '.codex\skills'
    }
    else {
        $InstallRoot = Join-Path $env:USERPROFILE '.agents\skills'
    }
}

$archiveUrl = "https://github.com/Gucase/svs-download/archive/refs/heads/$Branch.zip"
$temporaryRoot = Join-Path ([IO.Path]::GetTempPath()) ("svs-install-" + [guid]::NewGuid().ToString('N'))
$archivePath = Join-Path $temporaryRoot 'svs-download.zip'
$extractPath = Join-Path $temporaryRoot 'extracted'
$targetPath = Join-Path $InstallRoot 'scientific-vector-studio'

function Resolve-SvsPython {
    $launcher = Get-Command py -ErrorAction SilentlyContinue
    if ($launcher) { return @{ Executable = $launcher.Source; Prefix = @('-3') } }
    $python = Get-Command python -ErrorAction SilentlyContinue
    if ($python) { return @{ Executable = $python.Source; Prefix = @() } }
    throw 'Python 3.8 or newer was not found. Install Python with pip, then run this installer again.'
}

try {
    New-Item -ItemType Directory -Path $temporaryRoot | Out-Null
    Write-Host "Downloading Scientific Vector Studio ($Target / $Branch)..."
    Invoke-WebRequest -Uri $archiveUrl -OutFile $archivePath -UseBasicParsing

    Expand-Archive -LiteralPath $archivePath -DestinationPath $extractPath
    $repoRoot = Get-ChildItem -LiteralPath $extractPath -Directory | Select-Object -First 1
    if ($null -eq $repoRoot) { throw 'Downloaded archive did not contain an extracted repository folder.' }
    $stagedSkill = Join-Path $repoRoot.FullName 'scientific-vector-studio'
    if (-not (Test-Path -LiteralPath (Join-Path $stagedSkill 'SKILL.md'))) {
        throw 'The archive does not contain a valid scientific-vector-studio skill folder.'
    }

    New-Item -ItemType Directory -Path $InstallRoot -Force | Out-Null
    if (Test-Path -LiteralPath $targetPath) {
        if (-not $Force) { throw "The skill is already installed at $targetPath. Re-run with -Force to update it." }
        $backupPath = "$targetPath.backup-$(Get-Date -Format 'yyyyMMdd-HHmmss')"
        Move-Item -LiteralPath $targetPath -Destination $backupPath
        Write-Host "Previous version backed up to $backupPath"
    }

    Move-Item -LiteralPath $stagedSkill -Destination $targetPath
    Write-Host "Scientific Vector Studio installed at $targetPath" -ForegroundColor Green

    $python = Resolve-SvsPython
    $versionText = & $python.Executable @($python.Prefix) -c "import sys; print('.'.join(map(str,sys.version_info[:3])))"
    if ([version]$versionText -lt [version]'3.8') { throw "Python 3.8 or newer is required; found $versionText." }
    & $python.Executable @($python.Prefix) -m pip install -r (Join-Path $targetPath 'requirements.txt') --disable-pip-version-check
    if ($LASTEXITCODE -ne 0) { throw 'Python dependency installation failed.' }

    $runtimeResult = & (Join-Path $targetPath 'scripts\check_runtime.ps1')
    Write-Host 'Environment report:'
    Write-Host $runtimeResult
    Write-Host 'Installation and Python dependency setup completed.' -ForegroundColor Green
}
finally {
    if (Test-Path -LiteralPath $temporaryRoot) {
        Remove-Item -LiteralPath $temporaryRoot -Recurse -Force
    }
}

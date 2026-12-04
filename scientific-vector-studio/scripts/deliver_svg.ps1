#requires -Version 5.1
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$InputSvg,
    [Parameter(Mandatory)][string]$OutputSvg,
    [string]$UsageId,
    [ValidateSet('reference_reconstruction', 'scientific_asset_drawing')]
    [string]$FeatureMode = 'reference_reconstruction',
    [ValidateSet('illustrator-native', 'portable')]
    [string]$Profile = 'illustrator-native',
    [switch]$RequireText,
    [switch]$Overwrite,
    [switch]$DryRun,
    [string]$PythonExecutable,
    [string]$LicenseStatePath,
    [string]$LicenseConfigPath
)

$ErrorActionPreference = 'Stop'
if (-not [string]::IsNullOrWhiteSpace($LicenseConfigPath)) {
    throw 'ONLINE_LICENSING_RETIRED|Use import_license.ps1 for the buyout file; omit LicenseConfigPath.'
}
if (-not $DryRun -and [string]::IsNullOrWhiteSpace($UsageId)) {
    throw 'Provide a stable UsageId for this figure, including corrections and Illustrator/PowerPoint/SVG deliveries.'
}

. (Join-Path $PSScriptRoot 'license_gate.ps1')
$interpreter = Resolve-SvsPython -PythonExecutable $PythonExecutable
$deliverTool = Join-Path $PSScriptRoot 'deliver_svg.py'

$cliArgs = @(
    '-X', 'utf8', $deliverTool,
    '--input', (Get-Item -LiteralPath $InputSvg).FullName,
    '--output', [IO.Path]::GetFullPath($OutputSvg),
    '--mode', $FeatureMode,
    '--profile', $Profile
)
if (-not [string]::IsNullOrWhiteSpace($UsageId)) { $cliArgs += @('--usage-id', $UsageId) }
if ($RequireText) { $cliArgs += '--require-text' }
if ($Overwrite) { $cliArgs += '--overwrite' }
if ($DryRun) { $cliArgs += '--dry-run' }
if (-not [string]::IsNullOrWhiteSpace($LicenseStatePath)) {
    $cliArgs += @('--state', [IO.Path]::GetFullPath($LicenseStatePath))
}

$raw = & $interpreter.Executable @($interpreter.Prefix) @cliArgs 2>&1
$exitCode = $LASTEXITCODE
$text = ($raw | Out-String).Trim()

if ($exitCode -eq 4 -or $text -match '"purchase_required"\s*:\s*true') {
    $purchaseMessage = $script:SvsPurchaseMessage
    try {
        $parsed = $text | ConvertFrom-Json
        if (-not [string]::IsNullOrWhiteSpace([string]$parsed.message)) { $purchaseMessage = [string]$parsed.message }
    }
    catch { }
    Show-SvsPurchasePrompt -Message $purchaseMessage
    throw "LICENSE_PURCHASE_REQUIRED|$purchaseMessage"
}
if ($exitCode -ne 0) {
    throw "SVG_DELIVERY_FAILED|$text"
}

Write-Output $text

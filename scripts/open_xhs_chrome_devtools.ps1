param(
    [Parameter(Mandatory = $true)]
    [string]$AccountUrl,

    [int]$Port = 9222,

    [string]$ProfileDir = "",

    [switch]$UseDefaultProfile
)

$ErrorActionPreference = "Stop"

if (-not $ProfileDir -and -not $UseDefaultProfile) {
    $ProfileDir = Join-Path $env:TEMP "codex-xhs-chrome-profile"
}

$chromeCandidates = @(
    "$env:ProgramFiles\Google\Chrome\Application\chrome.exe",
    "$env:ProgramFiles(x86)\Google\Chrome\Application\chrome.exe",
    "$env:LOCALAPPDATA\Google\Chrome\Application\chrome.exe"
)

$chrome = $chromeCandidates | Where-Object { Test-Path -LiteralPath $_ } | Select-Object -First 1
if (-not $chrome) {
    $command = Get-Command chrome.exe -ErrorAction SilentlyContinue
    if ($command) {
        $chrome = $command.Source
    }
}

if (-not $chrome) {
    throw "Chrome executable not found. Install Chrome or pass the account URL to a browser that supports local DevTools."
}

$args = @(
    "--remote-debugging-port=$Port",
    "--new-window",
    "--no-first-run",
    "--no-default-browser-check",
    $AccountUrl
)

if (-not $UseDefaultProfile) {
    New-Item -ItemType Directory -Force -Path $ProfileDir | Out-Null
    $args = @("--user-data-dir=$ProfileDir") + $args
}

Start-Process -FilePath $chrome -ArgumentList $args -WindowStyle Normal

Write-Output "Opened Chrome DevTools window on port $Port."
Write-Output "Account URL: $AccountUrl"
if ($UseDefaultProfile) {
    Write-Output "Profile: default Chrome profile requested. Close other Chrome windows first if the port does not appear."
} else {
    Write-Output "Profile: $ProfileDir"
    Write-Output "Log in or scan QR code inside this dedicated window, then tell Codex when the account page is visible."
}
Write-Output "DevTools check URL: http://127.0.0.1:$Port/json/version"

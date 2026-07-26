param(
    [string]$Destination = "xhs-downloader-tool",
    [string]$Repository = "https://github.com/JoeanAmier/XHS-Downloader.git",
    [string]$Python = "python"
)

$ErrorActionPreference = "Stop"

if (Test-Path -LiteralPath $Destination) {
    throw "Destination already exists: $Destination. Move it, remove it manually, or pass a different -Destination."
}

$git = Get-Command git -ErrorAction SilentlyContinue
if (-not $git) {
    throw "git was not found on PATH. Install Git or download the repository ZIP manually from $Repository."
}

$pythonCommand = Get-Command $Python -ErrorAction SilentlyContinue
if (-not $pythonCommand) {
    throw "Python command not found: $Python"
}

git clone $Repository $Destination

$venvPython = Join-Path $Destination ".venv\Scripts\python.exe"
& $Python -m venv (Join-Path $Destination ".venv")
& $venvPython -m pip install --upgrade pip
& $venvPython -m pip install -r (Join-Path $Destination "requirements.txt")

Write-Output "Installed XHS-Downloader at $Destination"
Write-Output "Use scripts\xhs_downloader_extract.py with --tool-dir $Destination, or place this folder at ./xhs-downloader-tool for auto-detection."

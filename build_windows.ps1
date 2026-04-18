$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

if (-not (Test-Path ".venv")) {
    py -3 -m venv .venv
}

& ".\.venv\Scripts\Activate.ps1"
python -m pip install --upgrade pip
python -m pip install -r requirements-build.txt
pyinstaller --clean --noconfirm comment_tool.spec

Write-Host ""
Write-Host "Build finished. Launcher:" -ForegroundColor Green
Write-Host (Join-Path $PWD "dist\CommentTool.exe")

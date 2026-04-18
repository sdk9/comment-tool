@echo off
setlocal

cd /d %~dp0

if not exist .venv (
    py -3 -m venv .venv
)

call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements-build.txt
pyinstaller --clean --noconfirm comment_tool.spec

echo.
echo Build finished. Launcher:
echo %CD%\dist\CommentTool.exe

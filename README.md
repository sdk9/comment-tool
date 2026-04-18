# Comment Tool

Comment Tool is a desktop app for generating standardized compliance comments from a guided form. It runs as a PySide6 GUI and falls back to a console mode if GUI libraries are unavailable.

## How it was built

- Language: Python 3
- GUI framework: PySide6
- Packaging target: PyInstaller one-file Windows executable
- Entry point: `main.py`
- App icon: bundled from `assets/comment_tool.ico`

The app logic lives in `main.py`. The GUI collects form state, maps it into `CommentState`, and uses `CommentGenerator` to build the final comment text. Packaging files were added so the same source can be run directly in Python or packaged into a Windows executable.

## Download the project

### Option 1: Git

```bash
git clone https://github.com/sdk9/comment-tool.git
cd comment-tool
```

### Option 2: GitHub ZIP

1. Open `https://github.com/sdk9/comment-tool`
2. Click `Code`
3. Click `Download ZIP`
4. Extract the archive

## Install and run from source

### Windows

```powershell
py -3 -m venv .venv
.\.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python main.py
```

### Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python main.py
```

## Run tests

```bash
python main.py --test
```

## Build the Windows `.exe`

The repository includes a PyInstaller spec and build scripts for Windows.

### Command Prompt

```bat
build_windows.bat
```

### PowerShell

```powershell
.\build_windows.ps1
```

The packaged executable will be created at:

```text
dist\CommentTool.exe
```

This repository was also verified from Linux with a local packaged build at `dist/CommentTool`. A real Windows `.exe` should be built on Windows because PyInstaller targets the current operating system.

## Prebuilt launcher in this repository

A prebuilt Windows launcher is included at `dist/CommentTool.exe` so you can download and run it directly on Windows without packaging it yourself.

## How to use

1. Open the app.
2. Fill in the sections that apply to the case.
3. Click `Generate Comment`.
4. Review the generated text in `General comment`.
5. Click `Copy` to place the text in the clipboard.
6. Use `Restore From History` to bring back an item from the current session history.
7. Use `Clear` to reset the form.

## Notes about Windows compatibility

- The app uses only Python standard library modules plus PySide6.
- Resource loading is packaging-safe for PyInstaller builds.
- The bundled icon is applied to the application window and Windows executable build.
- The included Windows scripts create an isolated virtual environment before packaging.

## Project files added for distribution

- `requirements.txt` - runtime dependency list
- `requirements-build.txt` - build-time dependency list
- `comment_tool.spec` - PyInstaller configuration
- `build_windows.bat` - Windows Command Prompt build script
- `build_windows.ps1` - Windows PowerShell build script
- `assets/comment_tool.ico` - application icon

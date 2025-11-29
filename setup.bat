@echo off

python --version | findstr "3.10.9" >nul
if errorlevel 1 (
    echo Python 3.10.9 not found in PATH, please install and add to PATH.
    pause
    exit /b
)

if not exist ".venv" (
    python -m venv .venv
    echo Virtual environment created.
)

call .venv\Scripts\activate.bat

python -m pip install --upgrade pip setuptools wheel

python -m pip install -r requirements.txt

python -m pip uninstall -y numpy

python -m pip install numpy==1.24.3

python install_from_file.py

python -m PyInstaller main.spec

echo.
echo ===============================
echo Build completed successfully!
echo ===============================

pause

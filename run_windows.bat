@echo off
setlocal
cd /d "%~dp0"
where python >nul 2>nul
if errorlevel 1 (
  echo Python nao foi encontrado. Instale o Python 3.10 ou superior.
  echo Durante a instalacao, marque a opcao Add Python to PATH.
  pause
  exit /b 1
)
python -m venv .venv
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -e .
if errorlevel 1 (
  echo Falha ao preparar o ambiente. Confira a instalacao do Python.
  pause
  exit /b 1
)
python -m avaliador.app
if errorlevel 1 pause
endlocal

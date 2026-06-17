@echo off
setlocal enabledelayedexpansion
title School Journal System - Starter

echo ==========================================
echo   School Journal System: Auto Starter
echo ==========================================
echo.

:: Check for Python
set "PY_CMD="
for %%i in (python, py, python3) do (
    where %%i >nul 2>nul
    if !errorlevel! == 0 (
        set "PY_CMD=%%i"
        goto :found
    )
)

:found
if "%PY_CMD%" == "" (
    echo [ERROR] Python not found! 
    echo Please install Python from https://www.python.org/downloads/
    echo During installation, MAKE SURE TO CHECK: "Add Python to PATH"
    echo.
    pause
    exit /b
)

echo [OK] Using command: %PY_CMD%
echo.

echo [1/3] Checking dependencies...
%PY_CMD% -m pip install flask sqlalchemy requests

echo.
echo [2/3] Starting Central Server...
:: Use cmd /k to keep the window open if server crashes
start "SERVER_CONSOLE" cmd /c "%PY_CMD% server.py || pause"

echo.
echo Waiting for server to initialize (5s)...
timeout /t 5 /nobreak > nul

echo.
echo [3/3] Launching Window Client...
start "CLIENT_GUI" %PY_CMD% client_window.py

echo.
echo ------------------------------------------
echo Хотите запустить тесты? (1 - Модульные, 2 - Сквозные, Enter - Пропустить)
set /p test_choice="> "
if "%test_choice%"=="1" %PY_CMD% tests.py
if "%test_choice%"=="2" %PY_CMD% e2e_tests.py

echo.
echo System components are running. Close the windows to exit.
pause

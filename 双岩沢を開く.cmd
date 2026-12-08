@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0" || exit /b 1
if not exist ".work\venv\Scripts\python.exe" (
    echo 専用の Python が見つかりません。起動を中止しました。
    pause
    exit /b 1
)
".work\venv\Scripts\python.exe" -X utf8 tools\futaiwa\open_trial.py
set "trial_result=%ERRORLEVEL%"
if not "%trial_result%"=="0" pause
exit /b %trial_result%

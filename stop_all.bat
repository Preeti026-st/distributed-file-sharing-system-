@echo off
echo ============================================================
echo  Stopping Distributed File Sharing System Services...
echo ============================================================

for %%p in (5000 5001 5002 5003) do (
    for /f "tokens=5" %%a in ('netstat -aon ^| findstr ":%%p" ^| findstr "LISTENING"') do (
        echo Stopping PID %%a on port %%p...
        taskkill /F /PID %%a >nul 2>&1
    )
)

echo All cluster services stopped.
pause

@echo off
set PYTHON_CMD=.venv\Scripts\python.exe
if not exist %PYTHON_CMD% (
    set PYTHON_CMD=python
)

%PYTHON_CMD% run_cluster.py
pause

# PowerShell script to start the Distributed File Sharing System Cluster
Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host " Starting Distributed File Sharing System Cluster" -ForegroundColor Cyan
Write-Host "==========================================================" -ForegroundColor Cyan

$baseDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
if (-not $baseDir) { $baseDir = Get-Location }

$pythonExe = Join-Path $baseDir ".venv\Scripts\python.exe"
if (-not (Test-Path $pythonExe)) { $pythonExe = "python" }

& $pythonExe (Join-Path $baseDir "run_cluster.py")

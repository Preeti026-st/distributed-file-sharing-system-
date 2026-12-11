# PowerShell script to stop all services running on ports 5000, 5001, 5002, 5003
Write-Host "Stopping Distributed File Sharing System services..." -ForegroundColor Yellow

$ports = @(5000, 5001, 5002, 5003)

foreach ($port in $ports) {
    try {
        $connections = Get-NetTCPConnection -LocalPort $port -ErrorAction SilentlyContinue
        if ($connections) {
            foreach ($conn in $connections) {
                $pidToKill = $conn.OwningProcess
                if ($pidToKill -and $pidToKill -ne 0) {
                    Write-Host "Killing process $pidToKill on port $port..." -ForegroundColor Red
                    Stop-Process -Id $pidToKill -Force -ErrorAction SilentlyContinue
                }
            }
        } else {
            Write-Host "Port $port is already clear." -ForegroundColor Gray
        }
    } catch {
        # Ignore errors
    }
}

Write-Host "All cluster services stopped." -ForegroundColor Green

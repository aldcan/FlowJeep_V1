# FlowJeep Unified System Launcher (PowerShell)
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
if (-not $ScriptDir) { $ScriptDir = (Get-Location).Path }
Set-Location $ScriptDir

Write-Host "=====================================================================" -ForegroundColor Cyan
Write-Host "                    FLOWJEEP UNIFIED SYSTEM LAUNCHER                 " -ForegroundColor Green
Write-Host "=====================================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Launching FlowJeep modular stack:" -ForegroundColor White
Write-Host "  [1] Web Frontend (React 19 + Vite)        -> http://localhost:3000" -ForegroundColor Yellow
Write-Host "  [2] Central ML & Random Forest API         -> http://localhost:5000" -ForegroundColor Yellow
Write-Host "  [3] 4G Edge Receiver (YOLOv8 + HiveMQ)    -> JEEP-NCR-0482" -ForegroundColor Yellow
Write-Host ""

# 1. Start Web Frontend
Write-Host "[1/3] Launching Web Frontend..." -ForegroundColor Gray
Start-Process cmd.exe -WorkingDirectory $ScriptDir -ArgumentList '/k "title FlowJeep [1] - Web Frontend && npm.cmd run dev"'

Start-Sleep -Seconds 2

# 2. Start Flask Server
Write-Host "[2/3] Launching Flask ML Engine..." -ForegroundColor Gray
Start-Process cmd.exe -WorkingDirectory $ScriptDir -ArgumentList '/k "title FlowJeep [2] - Flask ML Server && python backend\flask_api\app.py"'

Start-Sleep -Seconds 2

# 3. Start Unified 4G Edge Receiver
Write-Host "[3/3] Launching 4G Edge Receiver & Vision Relayer..." -ForegroundColor Gray
Start-Process cmd.exe -WorkingDirectory $ScriptDir -ArgumentList '/k "title FlowJeep [3] - 4G Edge Receiver && python flowjeep_live_receiver.py"'

Write-Host ""
Write-Host "=====================================================================" -ForegroundColor Cyan
Write-Host "                ALL FLOWJEEP SERVICES ARE NOW ACTIVE                 " -ForegroundColor Green
Write-Host "=====================================================================" -ForegroundColor Cyan
Write-Host "  * Web Application: http://localhost:3000" -ForegroundColor White
Write-Host "  * Flask ML Health: http://localhost:5000/api/health" -ForegroundColor White
Write-Host "  * MQTT HiveMQ:     broker.hivemq.com:1883" -ForegroundColor White
Write-Host "  * Vehicle Topic:   flowjeep/a1236azs/JEEP-NCR-0482" -ForegroundColor White
Write-Host ""
Write-Host "All processes have been spawned in separate terminal windows." -ForegroundColor Gray

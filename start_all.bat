@echo off
title FlowJeep Unified System Launcher
color 0A

echo =====================================================================
echo                     FLOWJEEP UNIFIED SYSTEM LAUNCHER
echo =====================================================================
echo.
echo Starting all FlowJeep services:
echo   [1] Commuter & Operator Web Frontend (Port 3000)
echo   [2] Central ML & Random Forest REST API (Port 5000)
echo   [3] Unified 4G LTE Edge Receiver & Vision Relayer (HiveMQ + YOLOv8)
echo.
echo =====================================================================
echo.

:: 1. Launch Vite Web Frontend
echo [1/3] Launching Web Frontend on http://localhost:3000 ...
start "FlowJeep [1] - Web Frontend (Port 3000)" cmd /k "npm.cmd run dev"

:: Wait 2 seconds
timeout /t 2 /nobreak >nul

:: 2. Launch Flask ML & Routing Server
echo [2/3] Launching Flask ML Engine & Random Forest API on http://localhost:5000 ...
start "FlowJeep [2] - Flask ML & Routing API (Port 5000)" cmd /k "python backend\flask_api\app.py"

:: Wait 2 seconds
timeout /t 2 /nobreak >nul

:: 3. Launch Unified Edge Receiver & Vision Gatekeeper
echo [3/3] Launching 4G Edge Receiver (YOLOv8 + HiveMQ -> Firebase) ...
start "FlowJeep [3] - 4G Edge Receiver (JEEP-NCR-0482)" cmd /k "python flowjeep_live_receiver.py"

echo.
echo =====================================================================
echo                 ALL FLOWJEEP SERVICES ARE NOW RUNNING
echo =====================================================================
echo.
echo  * Web UI:        http://localhost:3000
echo  * ML & API:      http://localhost:5000/api/health
echo  * MQTT Broker:   broker.hivemq.com:1883
echo  * Vehicle Topic: flowjeep/a1236azs/JEEP-NCR-0482
echo.
echo Keep the launched terminal windows open while testing.
echo Press any key to exit this launcher window (services keep running)...
pause >nul

@echo off
title FlowJeep - Private Camera Vision Monitor
color 0B

echo =====================================================================
echo          FLOWJEEP PRIVATE CAMERA VISION MONITOR (CONFIDENTIAL)
echo =====================================================================
echo.
echo Starting private camera monitoring server on http://127.0.0.1:8088 ...
echo.
echo NOTE:
echo   - This feed is STRICTLY LOCAL and confidential.
echo   - It is NOT integrated into the FlowJeep public website.
echo   - You can toggle between RAW video and AI YOLOv8 person detection.
echo   - You can switch between ESP32-CAM Wi-Fi, Laptop Webcam, or 4G LTE Photos.
echo.
echo =====================================================================
echo.

:: Open browser automatically after 2 seconds
start "" cmd /c "timeout /t 2 /nobreak >nul && start http://127.0.0.1:8088"

:: Launch the private camera server
python private_camera_viewer.py --port 8088

pause

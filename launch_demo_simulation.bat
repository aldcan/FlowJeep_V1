@echo off
title FlowJeep Live Route Demo Simulator (NDL-8421)
color 0B

echo =====================================================================
echo           FLOWJEEP LIVE DEMO SIMULATOR - ROUTE NV (NDL-8421)
echo =====================================================================
echo.
echo Simulating active Jeepney NDL-8421 along Route NV at normal speed (~22 km/h).
echo Commuter is positioned near the starting point (Jollibee Maysan, ~1.4 km away).
echo.
echo View live map at: http://localhost:3000/?demo=1
echo.
echo Press Ctrl+C anytime to stop the simulation.
echo =====================================================================
echo.

python demo_route_simulator.py
pause

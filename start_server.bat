@echo off
echo Phone Control Server
echo ===================
echo.
echo Make sure your phone and laptop are on the same WiFi network!
echo.
echo Installing dependencies...
pip install -r requirements.txt
echo.
echo Starting server...
python laptop_server.py
pause




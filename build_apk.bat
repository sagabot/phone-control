@echo off
echo Building Phone Control APK...
echo ============================
echo.

echo Cleaning previous build...
call gradlew.bat clean

echo.
echo Building debug APK...
call gradlew.bat assembleDebug

echo.
echo Build complete! APK location:
echo app\build\outputs\apk\debug\app-debug.apk
echo.
echo You can install this APK on your Android device.
pause




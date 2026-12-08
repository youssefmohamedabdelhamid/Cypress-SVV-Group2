@echo off
rem ---------------------------------------------------------------
rem  Open the Cypress interactive Test Runner (E2E, Chrome)
rem  The application must already be running (start-app.bat).
rem ---------------------------------------------------------------
cd /d "%~dp0"
call :checkapp || exit /b 1
if not exist node_modules\cypress call npm ci
call npx cypress open --e2e --browser chrome
exit /b %errorlevel%

:checkapp
curl -s -o nul -w "%%{http_code}" http://localhost:8080/ | findstr /b "200" >nul
if errorlevel 1 (
  echo [ERROR] MiniShop is not reachable on http://localhost:8080 - run start-app.bat first.
  exit /b 1
)
exit /b 0

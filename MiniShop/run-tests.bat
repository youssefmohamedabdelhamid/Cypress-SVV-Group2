@echo off
rem ---------------------------------------------------------------
rem  Run the whole Cypress suite headless in Chrome, then print the
rem  statistics. Optional argument: a spec file, e.g.
rem     run-tests.bat cypress\e2e\04-cart-bva.cy.js
rem  The application must already be running (start-app.bat).
rem ---------------------------------------------------------------
cd /d "%~dp0"
curl -s -o nul -w "%%{http_code}" http://localhost:8080/ | findstr /b "200" >nul
if errorlevel 1 (
  echo [ERROR] MiniShop is not reachable on http://localhost:8080 - run start-app.bat first.
  exit /b 1
)
if not exist node_modules\cypress call npm ci
if "%~1"=="" (
  call npx cypress run --browser chrome
) else (
  call npx cypress run --browser chrome --spec "%~1"
)
set RESULT=%errorlevel%
call node scripts\summarize-results.js
echo.
echo HTML report: %~dp0cypress\reports\html\index.html   (generate-report.bat opens it)
echo Cypress exit code (= number of failed tests): %RESULT%
exit /b %RESULT%

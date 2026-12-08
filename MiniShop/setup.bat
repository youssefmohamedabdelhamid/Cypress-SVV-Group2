@echo off
rem ---------------------------------------------------------------
rem  MiniShop - one-time setup: Java build + Cypress dependencies
rem ---------------------------------------------------------------
cd /d "%~dp0"
where java >nul 2>nul || (echo [ERROR] Java 21 not found on PATH. Install JDK 21 and retry. & exit /b 1)
where npm  >nul 2>nul || (echo [ERROR] Node.js/npm not found on PATH. Install Node.js LTS and retry. & exit /b 1)
echo [1/3] Building MiniShop and running the JUnit tests (Maven Wrapper)...
call "%~dp0mvnw.cmd" -q clean package || (echo [ERROR] Maven build failed. & exit /b 1)
echo [2/3] Installing Cypress and the reporter (npm ci)...
call npm ci || (echo [ERROR] npm ci failed. & exit /b 1)
echo [3/3] Verifying the Cypress binary...
call npx cypress verify || (echo [ERROR] Cypress verify failed. & exit /b 1)
echo.
echo Setup complete. Next: start-app.bat, then open-cypress.bat or run-tests.bat

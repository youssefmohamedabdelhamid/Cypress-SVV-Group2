@echo off
rem ---------------------------------------------------------------
rem  Start the MiniShop web application on http://localhost:8080
rem  (Spring Boot via the Maven Wrapper - no global Maven needed)
rem  Stop it with Ctrl+C in this window.
rem ---------------------------------------------------------------
cd /d "%~dp0"
title MiniShop - Spring Boot (port 8080)
where java >nul 2>nul || (echo [ERROR] Java 21 not found on PATH. & exit /b 1)
for /f "tokens=*" %%b in ('git rev-parse --abbrev-ref HEAD 2^>nul') do echo Git branch: %%b
echo Starting MiniShop on http://localhost:8080 ...
call "%~dp0mvnw.cmd" spring-boot:run

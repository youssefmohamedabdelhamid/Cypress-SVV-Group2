@echo off
rem ---------------------------------------------------------------
rem  Rebuild the statistics (summary.md / summary.json) from the last
rem  Cypress run and open the mochawesome HTML report in the browser.
rem ---------------------------------------------------------------
cd /d "%~dp0"
if not exist cypress\reports\html\index.json (
  echo [ERROR] No report found. Run run-tests.bat first.
  exit /b 1
)
call node scripts\summarize-results.js
type cypress\reports\summary.md
start "" "%~dp0cypress\reports\html\index.html"

# PROJECT_PROGRESS.md - SVV Cypress Project (Group 2)

Checkpoint log so work can resume after an interruption. Newest status at the top.

## Current task
- Final QA of the Word/PDF report, final commit, FINAL_PROJECT_SUMMARY.md.

## Completed (verified)
1. Assignment PDF read (12th Project: Learn & Demo a Testing Tool) - mapped in FINAL_PROJECT_SUMMARY.md.
2. Environment: Java 21.0.9, IntelliJ IDEA 2025.3.3, Node 24.18.0 / npm 11.16.0, Git 2.55, Chrome/Edge/Firefox,
   MS Office, draw.io desktop, Python 3.14. Maven via the Maven Wrapper (3.9.11).
3. MiniShop (Spring Boot 4.1.3, Java 21, Thymeleaf, H2, JPA, BCrypt) - 6 modules, 34 requirements, REST API.
4. Cypress 16.5.0 suite: 89 tests in 9 specs, fixtures, custom commands, cy.request, cy.intercept, mochawesome report.
5. 17 JUnit tests (QuantityPolicy, DiscountService).
6. Runs (all real, Chrome headless): run1 82/89 -> DEF-002, DEF-003, TEST-ISSUE-01 fixed; run2 89/89;
   run3 defect branch 87/89 (DEF-001); run4 regression 89/89; run5 repeat 89/89; run6 reverse spec order 89/89;
   run7 via run-tests.bat 89/89.
7. Branch `demo/defect-quantity-boundary` (single commit on top of main, rebased so the launch scripts exist there too) holds the injected defect; main is correct.
8. Workbook (Testing/Test_Cases), test plan, execution/coverage summaries, defect report, screenshots, videos.
9. 8 draw.io diagrams + PNG, 3 charts from real data (Diagrams/, Diagrams/charts/).
10. Launch scripts (setup, start-app, open-cypress, run-tests, generate-report) + IntelliJ run configs (.run/).
11. README (root + MiniShop), references, D2 demo script with a live-written test (verified passing), recording guide.
12. D1 PowerPoint (32 slides, speaker notes, 4 speakers) - rendered and reviewed.
13. D4 Word report + PDF via Word (TOC, page numbers, numbered figures/tables, Quick-Start Guide at the end).
14. Discussion preparation document.

## Pending
- Push to GitHub (needs the user's account) - steps in Deliverables/D3_Repository/GitHub_Publishing_Steps.md.
- Narrated backup video (needs a person at the PC) - steps in Deliverables/D2_Live_Demo/Backup_Video_Recording_Guide.md.

## Problems encountered and solutions
| # | Problem | Solution |
|---|---------|----------|
| P1 | No global Maven | Maven Wrapper (`mvnw.cmd`). |
| P2 | npm 11 blocks dependency install scripts | `allowScripts` entry for cypress in package.json. |
| P3 | DEF-003 browser native validation blocked invalid quantities | `novalidate` on the quantity form. |
| P4 | DEF-002 empty cart showed the table | CSS `[hidden]{display:none !important}`. |
| P5 | TEST-ISSUE-01 Chrome drops a space in type=email | EP representative `user@@example.com`. |
| P6 | `;jsessionid=` in URLs | `server.servlet.session.tracking-modes=cookie`. |
| P7 | Cypress failure screenshot names exceed the Windows path limit for git | Renamed to `<TC-ID>_failed.png`, mapping in FILES.md. |
| P8 | `.bat` files not found when `NoDefaultCurrentDirectoryInExePath` is set | Scripts call `"%~dp0mvnw.cmd"` with an explicit path. |
| P9 | Repo size | per-spec videos of runs 1-3 kept on disk only (.gitignore). |

## Important locations
- Project root: `C:\Users\asus\Cypress_SVV_Project` (outside OneDrive on purpose).
- Generators: `tools\*.py` (venv `C:\Users\asus\.svv-venv`): build_workbook, build_markdown_reports, build_diagrams,
  build_charts, build_presentation, build_report, export_report_pdf.

## Remaining blockers
- GitHub push and the narrated video need the user (see Pending).

# PROJECT_PROGRESS.md - SVV Cypress Project (Group 2)

Checkpoint log so work can resume after an interruption. Newest status at the top.

## Current status (10 Dec 2026)
- Final review and revision done: repository URL filled in everywhere, student verification runs added,
  technical explanations corrected against docs.cypress.io, Quick-Start Guide revised, workbook sheet added,
  housekeeping. Repository: https://github.com/youssefmohamedabdelhamid/Cypress-SVV-Group2

## Completed (verified)
1. Assignment PDF read (12th Project: Learn & Demo a Testing Tool) - mapped in FINAL_PROJECT_SUMMARY.md.
2. Environment: Java 21.0.9, IntelliJ IDEA 2025.3.3, Node 24.18.0 / npm 11.16.0, Git 2.55, Chrome/Edge/Firefox,
   MS Office, draw.io desktop, Python 3.14. Maven via the Maven Wrapper (3.9.11).
3. MiniShop (Spring Boot 4.1.3, Java 21, Thymeleaf, H2, JPA, BCrypt) - 6 modules, 34 requirements, REST API.
4. Cypress 16.5.0 suite: 89 tests in 9 specs, fixtures, custom commands, cy.request, cy.intercept, mochawesome report.
5. 17 JUnit unit tests (QuantityPolicy, DiscountService).
6. Historical runs (8 Dec 2026, Chrome headless): run1 82/89 -> DEF-002, DEF-003, TEST-ISSUE-01 fixed; run2 89/89;
   run3 defect branch 87/89 (DEF-001); run4 regression 89/89; run5 repeat 89/89; run6 reverse spec order 89/89;
   run7 via run-tests.bat 89/89.
7. Branch `demo/defect-quantity-boundary` holds the injected defect; main is correct. Never merge it into main.
8. Workbook (Testing/Test_Cases) incl. "Student Verification" sheet, test plan, execution/coverage summaries,
   defect report, screenshots, videos.
9. 8 draw.io diagrams + PNG, 3 charts from real data.
10. Launch scripts + IntelliJ run configs (.run/ - not individually confirmed in IntelliJ).
11. README, references, D2 demo script, D1 PowerPoint (33 slides), D4 Word/PDF report (35 pages, Quick-Start pp. 33-35),
    discussion preparation.
12. **GitHub publishing (done by the team):** both branches pushed to the repository above.
13. **Student practical verification (10 Dec 2026):** project opened in IntelliJ IDEA, application run, registration
    18/18 (interactive), full suite 89/89, defect-branch BVA 14/15, retest 15/15, final regression 89/89.
    Evidence and gaps: Testing/Student_Verification_2026-12-10.md.

## Not verified (do not claim)
- The individual IntelliJ run configurations in `.run/`.
- A clean installation on a second computer.

## Pending (manual)
- Narrated backup video - not recorded yet (Deliverables/D2_Live_Demo/Backup_Video_Recording_Guide.md).
- Team rehearsal of the presentation and live demo.

## Problems encountered and solutions
| # | Problem | Solution |
|---|---------|----------|
| P1 | No global Maven | Maven Wrapper (`mvnw.cmd`). |
| P2 | npm 11 blocks dependency install scripts | `allowScripts` entry for cypress in package.json; `npx cypress install`. |
| P3 | DEF-003 browser native validation blocked invalid quantities | `novalidate` on the quantity form. |
| P4 | DEF-002 empty cart showed the table | CSS `[hidden]{display:none !important}`. |
| P5 | TEST-ISSUE-01 Chrome drops a space in type=email | EP representative `user@@example.com`. |
| P6 | `;jsessionid=` in URLs | `server.servlet.session.tracking-modes=cookie`. |
| P7 | Cypress failure screenshot names exceed the Windows path limit for git | Renamed to `<TC-ID>_failed.png`. |
| P8 | `.bat` files not found when `NoDefaultCurrentDirectoryInExePath` is set | Scripts call `"%~dp0mvnw.cmd"`. |
| P9 | Repo size | per-spec videos of runs 1-3 kept on disk only (.gitignore). |
| P10 | Cypress opened in the project root scaffolded a config + example folders | Moved to `_backup_misplaced_cypress_scaffold/` (git-ignored); always run Cypress inside `MiniShop`. |

## Important locations
- Project root: `C:\Users\asus\Cypress_SVV_Project` (outside OneDrive on purpose).
- Generators: `tools\*.py` (venv `C:\Users\asus\.svv-venv`): build_workbook, build_markdown_reports, build_diagrams,
  build_charts, build_presentation, build_report, export_report_pdf.

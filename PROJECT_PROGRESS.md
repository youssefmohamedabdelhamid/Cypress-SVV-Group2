# PROJECT_PROGRESS.md — SVV Cypress Project (Group 2)

Checkpoint log so work can resume after an interruption. Newest status at the top.

## Current task
- Failure demonstration (defect branch) and regression run.

## Completed (verified)
1. Read the assignment PDF (12th Project: Learn & Demo a Testing Tool) — requirements captured in the final audit.
2. Environment inspected: Java 21.0.9 (Oracle JDK, `C:\Program Files\Java\jdk-21`), IntelliJ IDEA 2025.3.3,
   Node 24.18.0 / npm 11.16.0, Git 2.55, Chrome + Edge + Firefox, MS Office (Word/PowerPoint/Excel),
   draw.io desktop, Python 3.14. Maven is not installed globally -> Maven Wrapper (Maven 3.9.11) is used.
3. MiniShop (Spring Boot 4.1.3, Java 21, Thymeleaf, H2, JPA) built and running on http://localhost:8080.
4. Cypress 16.5.0 + cypress-mochawesome-reporter 5.0.0 installed and configured (video, screenshots, HTML report).
5. 89 Cypress tests in 9 specs written. Run 1: 82/89 passed — 7 genuine failures analysed (DEF-002, DEF-003,
   TEST-ISSUE-01). Fixed; Run 2: 89/89 passed (60 s, Chrome headless).
6. 17 JUnit 5 white-box unit tests (QuantityPolicy, DiscountService) pass.

## Pending
- Defect branch `demo/defect-quantity-boundary` (DEF-001, `quantity < 10`), failing run, fix, regression run.
- Flakiness check (3 consecutive runs), statistics script, Excel workbook, test plan, RTM, defect report.
- Diagrams (draw.io + PNG), PowerPoint, Word/PDF report + Quick-Start Guide, README, launch scripts,
  demo script, discussion preparation, final audit, FINAL_PROJECT_SUMMARY.md.

## Problems encountered and solutions
| # | Problem | Solution |
|---|---------|----------|
| P1 | No global Maven | Generated Maven Wrapper with IntelliJ's bundled Maven (`mvnw.cmd`). |
| P2 | npm 11 blocks dependency install scripts (Cypress postinstall) | `npm approve-scripts cypress` -> `allowScripts` entry in package.json. |
| P3 | Run 1: out-of-range quantities blocked by browser native validation, no app message (DEF-003) | `novalidate` on the cart quantity form; backend decides. |
| P4 | Run 1: empty cart still showed the cart table/summary (DEF-002) | CSS `[hidden]{display:none !important}`. |
| P5 | Run 1: Chrome drops a typed space in `type=email`, so "user name@example.com" never reached the server (TEST-ISSUE-01, test-design issue) | EP representative replaced by `user@@example.com`; lesson documented. |
| P6 | URLs contained `;jsessionid=` | `server.servlet.session.tracking-modes=cookie`. |

## Important locations
- Project root: `C:\Users\asus\Cypress_SVV_Project` (outside OneDrive on purpose: node_modules + OneDrive sync is slow/locks files).
- App + tests: `MiniShop\` (pom.xml, package.json, cypress.config.js, cypress\e2e\*.cy.js).
- Run 1 evidence: `Testing\Screenshots\run1_initial_failures\`, `Testing\Test_Reports\run1_initial\`.
- Python venv for document generation: `C:\Users\asus\.svv-venv` (python-docx, python-pptx, openpyxl, matplotlib).

## Remaining blockers
- GitHub push needs the user's GitHub account (gh CLI not installed). Everything is prepared locally.
- Backup demo video: will try a genuine screen recording; otherwise a recording script is provided.

## Exact next steps
1. Commit current state on `main`; create `demo/defect-quantity-boundary` branch with `quantity < 10`.
2. Run BVA spec + full suite on the defect build, save screenshots/report/video; switch back to main; regression run.

# MiniShop + Cypress - SVV Project (Group 2)

**Course:** Software Verification and Validation - *12th Project: Learn & Demo a Testing Tool*
**Tool:** [Cypress](https://www.cypress.io/) 16.5.0 | **System under test:** MiniShop, a small Spring Boot web shop built for this project
**Repository:** <https://github.com/youssefmohamedabdelhamid/Cypress-SVV-Group2> (branches `main` and `demo/defect-quantity-boundary`; the defect branch is never merged into `main`)

## 1. Overview
MiniShop is a deterministic e-commerce web application (registration, login, catalog with search and filter,
shopping cart, SAVE10 discount code and a simulated checkout). All business rules are implemented in the Java
backend. A Cypress suite of **89 automated tests** verifies the 34 requirements using the four specification-based (black-box) techniques
taught in the course: **Equivalence Partitioning, Boundary Value Analysis, Decision Table and State Transition**.

The project also demonstrates the full defect workflow with a **real failing test**: an off-by-one defect
(`quantity < 10` instead of `quantity <= 10`) is injected on branch `demo/defect-quantity-boundary`, Cypress
catches it, the root cause is fixed on `main` and the regression run passes again.

| Result (Chrome, headless) | Total | Passed | Failed |
|---|---|---|---|
| Run 1 - first execution | 89 | 82 | 7 (3 genuine issues found and fixed) |
| Run 3 - defect branch (failure demo) | 89 | 87 | 2 |
| Run 4 - regression on `main` | 89 | 89 | 0 |

Details: [Testing/Test_Reports/Test_Execution_Summary.md](Testing/Test_Reports/Test_Execution_Summary.md).

**Student verification (10 December 2026).** Separately from the historical runs above, the team re-ran the key steps
on 10 December 2026: interactive registration 18/18 passed; full suite 89/89 (60 s); BVA suite on the defect branch
14/15 (1 failed, TC-CART-BVA-Q5, 13 s); retest on corrected `main` 15/15 (7 s); final regression 89/89 (57 s).
Evidence and what was and was not saved: [Testing/Student_Verification_2026-12-10.md](Testing/Student_Verification_2026-12-10.md).

No flaky test was *observed* in the repeated executions; this does not prove that flakiness is impossible.
Requirements coverage (34/34 requirements traced and passing) is **not** source-code coverage, which was not measured.

**About the testing approach.** Our Cypress suite is used mainly for black-box system-level E2E testing, but Cypress
itself is not restricted to black-box testing (it can spy/stub application code and collect code coverage). JUnit is a
testing *framework*, not a technique: the 17 JUnit tests are unit tests; a test is white-box only when its cases are
derived from the code structure. Our E2E journeys are acceptance-*style* system tests written by the team - real
acceptance testing is decided by users/customers.

## 2. Team (Group 2)
| Name | Student ID |
|---|---|
| Baraa Ayman | 231014972 |
| Fatma Khalil | 231014342 |
| Mostafa Waleed | 231014241 |
| Youssef Mohamed | 231006856 |

## 3. Prerequisites
| Software | Version used | Check |
|---|---|---|
| JDK | 21 (21.0.9 used) | `java -version` |
| Node.js + npm | Node 18+ (24.18.0 / npm 11.16.0 used) | `node -v` / `npm -v` |
| Google Chrome | any current version | - |
| Git | any (2.55 used) | `git --version` |
| IntelliJ IDEA | Community or Ultimate (2025.3.3 used) - optional | - |

Maven does **not** need to be installed: the project contains the Maven Wrapper (`mvnw.cmd`).

## 4. Installation
```powershell
git clone https://github.com/youssefmohamedabdelhamid/Cypress-SVV-Group2.git Cypress_SVV_Project
cd Cypress_SVV_Project\MiniShop
.\setup.bat
```
All Cypress and npm commands must be run **inside the `MiniShop` folder** (not the project root).
`setup.bat` builds the application (including the 17 JUnit tests), runs `npm ci` and verifies Cypress.
Manual equivalent: `mvnw.cmd clean package`, `npm ci`, `npx cypress verify`.

## 5. Opening the project in IntelliJ IDEA
1. *File > Open* and select `Cypress_SVV_Project\MiniShop\pom.xml` - choose *Open as Project*.
2. *File > Project Structure > Project SDK*: select JDK 21.
3. Wait for Maven to import. Run `MiniShopApplication` (green arrow in `src/main/java/edu/svv/minishop/MiniShopApplication.java`).
4. For the tests, open the IntelliJ terminal (*Alt+F12*) in the `MiniShop` folder and use the npm commands below,
   or right-click `package.json` > *Show npm Scripts* and double-click a script.

## 6. Running the application
```powershell
cd MiniShop
.\start-app.bat
```
Open <http://localhost:8080>. Stop with *Ctrl+C*. (Alternative: `mvnw.cmd spring-boot:run`, or
`java -jar target\minishop-1.0.0.jar` after a build.) The H2 console is at <http://localhost:8080/h2-console>
(JDBC URL `jdbc:h2:mem:minishop`, user `sa`, empty password - local in-memory test data only).

## 7. Installing Cypress
Cypress and the reporter are dev dependencies in `MiniShop/package.json`, so `npm ci` installs them.
npm 11 blocks dependency install scripts by default; `package.json` therefore allows Cypress's own
post-install step (`"allowScripts": {"cypress@16.5.0": true}`). If Cypress reports that no version is installed or
the 16.5.0 executable is missing, run inside `MiniShop`: `npx cypress install`, then `npx cypress verify`.

## 8. Running the tests
The application must be running first (`start-app.bat` in a separate window) and must stay running on
`localhost:8080` for the whole run. Run these commands in a second window **inside `MiniShop`**.

| Goal | Command |
|---|---|
| Interactive Test Runner (watch each step, time-travel) | `.\open-cypress.bat` or `npm run cy:open` |
| Whole suite, headless Chrome | `.\run-tests.bat` or `npm run cy:run` |
| One spec, e.g. the BVA cart spec | `.\run-tests.bat cypress\e2e\04-cart-bva.cy.js` or `npm run test:bva` |
| Start app + run suite + stop app in one command | `npm run test:ci` |
| JUnit unit tests | `.\mvnw.cmd test` |

`cypress run` exit code: by default 0 when all tests pass, otherwise the number of failed tests (1 for other errors);
with `--posix-exit-codes` Cypress exits with 1 on test failures. Cypress Cloud (recording, parallelisation) is optional,
has a free Starter tier and paid tiers, and was not used.

## 9. Reports
After a run:
- HTML report: `MiniShop/cypress/reports/html/index.html` - open it with `.\generate-report.bat`
- Statistics per module and per technique: `MiniShop/cypress/reports/summary.md` (`npm run report:stats`)
- Failure screenshots: `MiniShop/cypress/screenshots/`, videos: `MiniShop/cypress/videos/`

The saved evidence of the six project runs is in [`Testing/`](Testing):
[test plan](Testing/Test_Plan.md), [workbook with test cases and RTM](Testing/Test_Cases/MiniShop_Test_Case_Workbook.xlsx),
[execution summary](Testing/Test_Reports/Test_Execution_Summary.md),
[coverage summary](Testing/Test_Reports/Test_Coverage_Summary.md),
[defect report](Testing/Defect_Reports/Defect_Report.md), screenshots and videos.

## 10. Demo credentials
| Account | E-mail | Password |
|---|---|---|
| Demo customer (seeded) | `demo@minishop.test` | `Demo@1234` |

Discount code: `SAVE10`. These are fake accounts of a local in-memory test database, not real credentials.

## 11. Business rules
| Module | Rule |
|---|---|
| Registration | name 2-50 characters; valid, unique e-mail (case-insensitive); password 8-20 characters; confirmation must match |
| Login | valid credentials start a session; wrong e-mail or password -> one generic message; empty fields are validated; logout ends the session |
| Catalog | 14 seeded products; case-insensitive partial search by name; category filter; "No products found" message |
| Cart | quantity must be a whole number from **1 to 10**; invalid values are rejected with a message; line and cart totals; empty cart cannot be checked out |
| Discount | `SAVE10` = 10 % off when the subtotal is **at least $100.00**; invalid codes rejected; cannot be applied twice; amounts rounded half-up to cents; removed automatically if the subtotal drops below $100 |
| Checkout | name, e-mail, address, city, postal code (5 digits) and phone validated; summary shown; simulated purchase; order number `MS-000001`; cart cleared |

## 12. Folder structure
```
Cypress_SVV_Project/
|-- MiniShop/                     Spring Boot app + Cypress suite (open this in IntelliJ)
|   |-- src/main/java/...         controllers, services (business rules), REST API
|   |-- src/main/resources/       Thymeleaf templates, CSS, JS, application.properties
|   |-- src/test/java/...         JUnit 5 unit tests
|   |-- cypress/e2e/              9 spec files (89 tests)
|   |-- cypress/fixtures/         test data (EP/BVA/decision-table tables, users, products)
|   |-- cypress/support/          custom commands + global hooks
|   |-- cypress.config.js         Cypress configuration (reporter, video, baseUrl)
|   |-- scripts/                  summarize-results.js (statistics)
|   `-- *.bat                     setup, start-app, open-cypress, run-tests, generate-report
|-- Testing/                      test plan, workbook, reports of runs 1-7, defects, screenshots, videos,
|                                 Student_Verification_2026-12-10.md
|-- Verified_*_Reports/          saved reports of the students' 10 Dec 2026 verification runs
|-- Verified_Failing_Screenshots/ failure screenshot of the 10 Dec defect-branch run
|-- Diagrams/                     8 draw.io diagrams (.drawio editable + .png)
|-- Deliverables/                 D1 presentation, D2 live demo, D3 repository, D4 report
|-- Discussion_Preparation/       Q&A and speaking scripts
|-- References/                   sources
`-- tools/                        Python generators for the workbook, reports and diagrams
```

## 13. Testing techniques
| Technique | Where | Spec |
|---|---|---|
| Equivalence Partitioning | e-mail format, password length classes, quantity type, discount code, checkout fields, category | `01-registration`, `04-cart-bva`, `05-discount...`, `06-checkout`, `03-catalog` |
| Boundary Value Analysis | quantity 0/1/2/9/10/11; password 7/8/9/19/20/21; subtotal 99.99/100.00/100.01 | `04-cart-bva`, `01-registration`, `05-discount...` |
| Decision Table | SAVE10 (code valid x subtotal >= 100) -> 4 rules | `05-discount-decision-table` |
| State Transition | Empty -> Active -> Discounted -> Checkout -> Ordered | `07-state-transition` |

Test data for each technique is in `cypress/fixtures/*.json` and the tests are generated from those tables (data-driven).

## 14. Failure demonstration
```powershell
git checkout demo/defect-quantity-boundary   # QuantityPolicy uses  quantity < MAX_QUANTITY
.\start-app.bat                              # (restart the app on this branch)
npm run test:bva                             # TC-CART-BVA-Q5 "quantity 10 is accepted" FAILS
git checkout main                            # correct code:  quantity <= MAX_QUANTITY
.\start-app.bat                              # restart
npm run test:regression                      # 89 / 89 pass
```
Root cause and evidence: [Defect_Report.md](Testing/Defect_Reports/Defect_Report.md) (DEF-001),
screenshots in `Testing/Screenshots/failure_demo_DEF-001/`, video in `Testing/Videos/`.

## 15. Troubleshooting
| Problem | Fix |
|---|---|
| `run-tests.bat` says the app is not reachable | Start `start-app.bat` first and wait for "Started MiniShopApplication". |
| Port 8080 already in use | Close the other program, or change `server.port` in `application.properties` **and** `baseUrl` in `cypress.config.js`. |
| `'java' is not recognized` / wrong Java version | Install JDK 21 and set `JAVA_HOME`; restart the terminal. |
| `Cypress binary is missing` / install script blocked | `npx cypress install` (npm 11 needs the `allowScripts` entry, already in `package.json`). |
| Chrome not found by Cypress | Use Electron: `npm run cy:run:electron`. |
| Tests fail after switching branches | The app still runs the old build: stop it and run `start-app.bat` again. |
| Cypress verify times out on first run | Run `npx cypress verify` again (first start unpacks the binary). |
| Cypress opens an empty project / offers to create `cypress.config.js`, `cypress/fixtures`, `cypress/support` | It was started in the wrong (parent) folder. Close it, `cd MiniShop`, run `npx cypress open` again. |
| A full run shows 90 tests instead of 89 | You added the quick-start `first.cy.js` to `cypress/e2e`; delete it or keep it outside that folder. |
| `.bat` scripts on macOS/Linux | They are Windows-only. Use `./mvnw spring-boot:run`, `npm ci`, `npx cypress open` / `npx cypress run` directly. |

## 16. References
- Cypress documentation: <https://docs.cypress.io/>
- Cypress best practices: <https://docs.cypress.io/app/core-concepts/best-practices>
- Retry-ability: <https://docs.cypress.io/app/core-concepts/retry-ability>
- Test isolation: <https://docs.cypress.io/app/core-concepts/test-isolation>
- `cy.intercept`: <https://docs.cypress.io/api/commands/intercept>, `cy.request`: <https://docs.cypress.io/api/commands/request>
- cypress-mochawesome-reporter: <https://github.com/LironEr/cypress-mochawesome-reporter>
- Spring Boot reference: <https://docs.spring.io/spring-boot/>
- ISTQB Certified Tester Foundation Level Syllabus v4.0 (2023) - test techniques chapter
- ISO/IEC/IEEE 29119-3:2021 - Test documentation

Full list: [References/References.md](References/References.md).

## 17. Demonstration-only limitations
`POST /api/test/reset` and `GET /api/test/orders/count` exist only for test isolation. They are enabled by
`minishop.test-support.enabled=true` in `application.properties` (`@ConditionalOnProperty`), together with the H2
console. MiniShop is a local demonstration app with an in-memory database: run it only on `localhost`, and set the
property to `false` (and disable the H2 console) for any non-test deployment.

## 18. AI disclosure
This project was produced with the help of an AI assistant (Claude, by Anthropic), which generated the MiniShop
source code, the Cypress tests, the documentation generators and first drafts of the documents, and executed the
builds and test runs on the team's Windows PC. All results, screenshots, reports and videos come from real
executions on that machine; nothing was fabricated. The team is responsible for reviewing, understanding and
presenting the work and must be able to explain every part during the discussion.

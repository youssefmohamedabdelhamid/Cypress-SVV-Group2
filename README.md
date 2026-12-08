# MiniShop + Cypress - SVV Project (Group 2)

**Course:** Software Verification and Validation - *12th Project: Learn & Demo a Testing Tool*
**Tool:** [Cypress](https://www.cypress.io/) 16.5.0 | **System under test:** MiniShop, a small Spring Boot web shop built for this project

## 1. Overview
MiniShop is a deterministic e-commerce web application (registration, login, catalog with search and filter,
shopping cart, SAVE10 discount code and a simulated checkout). All business rules are implemented in the Java
backend. A Cypress suite of **89 automated tests** verifies the 34 requirements using the four black-box techniques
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
git clone <your-repository-url> Cypress_SVV_Project
cd Cypress_SVV_Project\MiniShop
.\setup.bat
```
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
post-install step (`"allowScripts": {"cypress@16.5.0": true}`). If the binary is missing run `npx cypress install`.

## 8. Running the tests
The application must be running first (`start-app.bat` in a separate window).

| Goal | Command |
|---|---|
| Interactive Test Runner (watch each step, time-travel) | `.\open-cypress.bat` or `npm run cy:open` |
| Whole suite, headless Chrome | `.\run-tests.bat` or `npm run cy:run` |
| One spec, e.g. the BVA cart spec | `.\run-tests.bat cypress\e2e\04-cart-bva.cy.js` or `npm run test:bva` |
| Start app + run suite + stop app in one command | `npm run test:ci` |
| JUnit unit tests | `mvnw.cmd test` |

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
|-- Testing/                      test plan, workbook, reports of runs 1-6, defects, screenshots, videos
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

## 17. AI disclosure
This project was produced with the help of an AI assistant (Claude, by Anthropic), which generated the MiniShop
source code, the Cypress tests, the documentation generators and first drafts of the documents, and executed the
builds and test runs on the team's Windows PC. All results, screenshots, reports and videos come from real
executions on that machine; nothing was fabricated. The team is responsible for reviewing, understanding and
presenting the work and must be able to explain every part during the discussion.

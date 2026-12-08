# Test Plan - MiniShop (Cypress)

**Course:** Software Verification and Validation (SVV) - 12th Project: Learn & Demo a Testing Tool
**Group 2:** Baraa Ayman (231014972), Fatma Khalil (231014342), Mostafa Waleed (231014241), Youssef Mohamed (231006856)
**Tool under study:** Cypress 16.5.0 | **System under test:** MiniShop 1.0.0 (Spring Boot 4.1.3, Java 21)
**Structure:** based on the IEEE 829 / ISO/IEC/IEEE 29119-3 test plan outline, shortened for a course project.

---

## 1. Purpose
This plan defines what is tested in MiniShop, how Cypress is used to test it, which black-box design techniques
produce the test cases, and when testing is considered finished. It is the reference for the test cases in
`Testing/Test_Cases/MiniShop_Test_Case_Workbook.xlsx` and the results in `Testing/Test_Reports/`.

## 2. Test items
| Item | Version / location |
|---|---|
| MiniShop web application (UI, Thymeleaf pages) | `MiniShop/src/main/resources/templates` |
| MiniShop business rules (Java services) | `MiniShop/src/main/java/edu/svv/minishop/service` |
| MiniShop REST API (`/api/products`, `/api/cart`, `/api/auth`) | `MiniShop/src/main/java/edu/svv/minishop/api` |
| Cypress test suite (9 specs, 89 tests) | `MiniShop/cypress/e2e` |
| JUnit 5 unit tests (17, white-box support) | `MiniShop/src/test/java` |

## 3. Features to be tested
34 requirements in six modules (full list: RTM sheet of the workbook, and `Testing/Test_Reports/Test_Coverage_Summary.md`).

| Module | Requirements | Main rules |
|---|---|---|
| A. Registration | REG-01..06 | name 2-50 chars, valid e-mail, unique e-mail, password 8-20 chars, confirmation matches |
| B. Login & session | LOG-01..04 | valid login, generic error for wrong credentials, empty fields, session + logout |
| C. Catalog | CAT-01..04 | list with image/description/price, search by name, filter by category, "no products" message |
| D. Cart | CART-01..07 | add/remove/update, correct totals, quantity integer 1-10, invalid quantity rejected, no empty checkout |
| E. Discount | DISC-01..07 | SAVE10 = 10 % off, subtotal >= $100.00, invalid code rejected, not twice, half-up rounding, auto-removal |
| F. Checkout | CHK-01..06 | field validation, non-empty cart, summary, simulated purchase, order number, cart cleared |

## 4. Features not tested
- Real payment processing (the purchase is simulated by design - no card data is collected).
- Performance / load, security penetration testing, accessibility audit, cross-browser beyond Chrome
  (Electron can be used with `npm run cy:run:electron`; Firefox/Edge were not part of the measured runs).
- Persistence across application restarts (H2 is in-memory and re-seeded on purpose).

## 5. Approach
**Level and type.** System-level, black-box functional testing through the browser (Cypress E2E) and through the
HTTP API (`cy.request`), plus a small set of white-box unit tests (JUnit) on the two most critical rules.

**Design techniques** (each test title carries its tag, e.g. `[BVA]`):
| Technique | Applied to | Tests |
|---|---|---|
| Equivalence Partitioning (EP) | password length, e-mail format, quantity type, discount code, checkout fields, category filter | 16 |
| Boundary Value Analysis (BVA) | quantity 0/1/2/9/10/11, password 7/8/9/19/20/21, subtotal 99.99/100.00/100.01 | 16 (+1 API, +1 E2E) |
| Decision Table (DT) | SAVE10: code valid? x subtotal >= 100? -> rules R1-R4 | 4 (+8 related discount tests) |
| State Transition (ST) | cart/checkout: Empty -> Active -> Discounted -> Checkout -> Ordered | 7 |
| Positive / negative functional, API, network stubbing, E2E journeys | all modules | remaining tests |

**Cypress practices.** `data-cy` selectors only; no fixed `cy.wait(ms)` (only aliased `cy.wait('@route')`);
retry-able assertions with `should`; test isolation (fresh browser session per test + `POST /api/test/reset`
in a global `beforeEach`); fixtures for all test data; custom commands for repeated steps; `cy.request` for
fast setup and API tests; `cy.intercept` for spying and stubbing; screenshots on failure, video per spec,
mochawesome HTML report.

**Test data.** Seeded and deterministic: 14 products with fixed ids and prices chosen to sit on the discount
boundary (Speaker 99.99, Keyboard 100.00, Yoga Mat 50.00 + Desk Organizer 50.01), demo account
`demo@minishop.test` / `Demo@1234` (a test account of the local app only).

## 6. Item pass/fail criteria
A test passes when every assertion passes within the default 6 s retry window. A requirement is *covered*
when at least one traced test exists, and *verified* when all its traced tests pass.

## 7. Entry, suspension and exit criteria
| | Criteria |
|---|---|
| Entry | App builds with `mvnw.cmd package` and its JUnit tests pass; app answers on `http://localhost:8080`; `npx cypress verify` succeeds; seed data loaded. |
| Suspension | App does not start, or more than 30 % of tests fail for an environmental reason (resume after fixing the environment). |
| Exit | 100 % of the 34 requirements covered; all planned EP partitions, BVA values, 4/4 DT rules and all identified transitions executed; 0 open High-severity defects; two consecutive full runs with identical results (no flaky tests). |

Exit result: met - run 4 (regression) and run 5 (repeat) both 89/89, run 6 (reverse spec order) 89/89,
all 34 requirements verified, DEF-001/002/003 closed. See `Test_Reports/Test_Execution_Summary.md`.

## 8. Test deliverables
Test plan (this file), test case workbook with RTM (`Test_Cases/`), Cypress specs and fixtures (`MiniShop/cypress`),
HTML reports and console logs per run (`Test_Reports/`), execution summary, coverage summary,
defect report (`Defect_Reports/`), screenshots (`Screenshots/`), videos (`Videos/`).

## 9. Environment
| Component | Version |
|---|---|
| OS | Windows 11 Home |
| Java / build | Oracle JDK 21.0.9, Maven 3.9.11 through the Maven Wrapper |
| Application | Spring Boot 4.1.3, Thymeleaf, Spring Data JPA, H2 (in-memory), BCrypt |
| Test tool | Cypress 16.5.0, cypress-mochawesome-reporter 5.0.0, start-server-and-test 3.0.13 |
| Runtime | Node.js 24.18.0, npm 11.16.0 |
| Browser | Google Chrome (headless for `cypress run`, headed for `cypress open`) |
| IDE | IntelliJ IDEA 2025.3.3 |

## 10. Schedule (as executed)
| Step | Output |
|---|---|
| 1. Requirements analysis and SUT build | 34 requirements, MiniShop app |
| 2. Test design (EP, BVA, DT, ST) | design tables in the workbook and diagrams |
| 3. Automation in Cypress | 9 specs, 89 tests, fixtures, custom commands |
| 4. Run 1 and defect analysis | 82/89, DEF-002, DEF-003, TEST-ISSUE-01 |
| 5. Fix and re-run (run 2) | 89/89 |
| 6. Failure demonstration (run 3, defect branch) | 87/89, DEF-001 |
| 7. Regression and stability (runs 4-6) | 89/89 three times |
| 8. Reporting | this plan, reports, workbook, D1-D4 |

## 11. Roles (proposed distribution for the presentation)
This is a *proposed* split of topics for presenting and defending the work; it does not record who wrote which part.

| Member | Proposed focus |
|---|---|
| Baraa Ayman | Cypress installation and configuration, Cypress architecture, shopping cart testing, BVA, failure demonstration |
| Fatma Khalil | Registration and login, Equivalence Partitioning, what Cypress is, testing levels and types |
| Mostafa Waleed | Product catalog, discount system, Decision Table testing, Cypress commands and assertions, strengths/limitations |
| Youssef Mohamed | Checkout, State Transition testing, reporting and results, comparison with Selenium and Playwright |

## 12. Risks and mitigations
| Risk | Mitigation |
|---|---|
| Flaky tests (timing) | No fixed waits; retry-able assertions; network waits on aliases; verified by runs 4-6. |
| Test order dependency | Database reset before every test, fresh session per test; verified by run 6 (reverse order). |
| Browser behaviour differs from the test idea (TEST-ISSUE-01) | Choose EP representatives that the UI can actually deliver; also test the rule through the API. |
| Live demo fails on presentation day | Pre-installed `node_modules`, launch scripts, saved reports and videos as backup. |
| Port 8080 already in use | Stop the other process or set `server.port` in `application.properties` and `baseUrl` in `cypress.config.js`. |

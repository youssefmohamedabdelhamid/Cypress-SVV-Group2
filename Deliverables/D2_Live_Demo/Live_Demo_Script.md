# D2 - Live Demo Script (about 12 minutes)

Covers the D2 requirement: setup, writing tests, running them, reading results, showing a failure.

Run everything from **IntelliJ IDEA** with the project `Cypress_SVV_Project\MiniShop` open.
The run configurations below are in `MiniShop/.run/` and appear in the run-configuration drop-down at the top right.
If a configuration does not appear, use the IntelliJ terminal (*Alt+F12*) and the command in the same row.

| IntelliJ run configuration | Terminal equivalent (in `MiniShop`) |
|---|---|
| 1. MiniShop app (Spring Boot) | `.\start-app.bat` |
| 2. Cypress - interactive runner | `.\open-cypress.bat` |
| 3. Cypress - run all tests (headless) | `.\run-tests.bat` |
| 4. Cypress - run cart BVA spec | `.\run-tests.bat cypress\e2e\04-cart-bva.cy.js` |
| 5. Cypress - open HTML report | `.\generate-report.bat` |

*Run configurations 1-5 were written for IntelliJ IDEA 2025.3; if IntelliJ shows them as unknown type, use the terminal column.*

## Before the session (10 minutes earlier)
1. Laptop on power, notifications off (Windows *Focus*), screen resolution 1920x1080, browser zoom 100 %.
2. `git checkout main` and `git status` is clean.
3. Start configuration **1** once and stop it again, so Maven has compiled everything (first start is slow).
4. Open these tabs in IntelliJ: `QuantityPolicy.java`, `cypress/e2e/04-cart-bva.cy.js`,
   `cypress/fixtures/quantity-bva.json`, `cypress/support/commands.js`, `cypress.config.js`.
5. Backup ready: `Testing/Test_Reports/run4_regression_after_fix/html-report/index.html`,
   `Testing/Videos/*.mp4` and the backup recording (see `Backup_Video_Recording_Guide.md`).

## Steps
Speakers follow the proposed distribution (Baraa: setup, architecture, cart/BVA, failure demo; Fatma: registration/login, EP;
Mostafa: catalog, discount, commands and assertions; Youssef: checkout, state transition, reporting).

| # | Time | Who (proposed) | Action | What to say |
|---|---|---|---|---|
| 1 | 0:00 | Baraa | Show the folder structure in the Project view: `src/`, `cypress/`, `package.json`, `cypress.config.js`. | "MiniShop is our system under test: Spring Boot backend with the business rules; the Cypress suite lives in the same IntelliJ project under `cypress/`." |
| 2 | 0:40 | Baraa | Run configuration **1**. Wait for `Started MiniShopApplication`. Open <http://localhost:8080>. | "The app starts with seeded, deterministic data - 14 products and a demo account." |
| 3 | 1:10 | Mostafa | In the browser: search "mouse", filter a category, add Headphones, open the cart, apply `SAVE10`; then log in as `demo@minishop.test` / `Demo@1234` (Fatma). | "These are the features we test: catalog, cart, discount, login and checkout." |
| 4 | 2:10 | Baraa | Show `package.json` (cypress 16.5.0) and `cypress.config.js`. | "Cypress is one npm dev dependency. The config sets baseUrl, video, screenshots, the HTML reporter and test isolation." |
| 5 | 2:50 | Mostafa | Explain an existing test: `cypress/e2e/05-discount-decision-table.cy.js` with `fixtures/discount-decision-table.json`, and `support/commands.js` (`getByCy`, `addToCartByApi`). | "Each decision-table rule is one fixture row; the loop creates one `it` per rule. `getByCy` selects by data-cy, `should` asserts and retries." |
| 6 | 4:00 | Mostafa | **Write a new test live**: create `cypress/e2e/10-live-demo.cy.js` and type the test from `Deliverables/D2_Live_Demo/10-live-demo.cy.js` (search "keyboard", assert one card, price $100.00, add to cart, badge = 1). | "visit, get, type, click, contains, should - the core commands. No waits: every assertion is retried until it passes." |
| 7 | 5:00 | Baraa | Run configuration **2** (interactive runner). *E2E Testing* > Chrome > click `10-live-demo.cy.js`; then `04-cart-bva.cy.js`. | "This is the Test Runner: command log on the left, the real app on the right; it re-runs when we save the file." |
| 8 | 5:45 | Baraa | Click a command in the log (the `type` of quantity 10) to time-travel; show `quantity-bva.json`. | "Time travel shows the page at each step. BVA values 0, 1, 2, 9, 10, 11 come from this table." |
| 9 | 6:30 | Fatma | In the runner open `01-registration.cy.js` (EP / BVA of the password); Youssef opens `07-state-transition.cy.js`. | "EP: one representative per class - shorter than 8, 8 to 20, longer than 20. State transition: Empty, Active, Checkout, Validation error, Ordered." |
| 10 | 7:30 | Baraa | Close the runner and delete `10-live-demo.cy.js` (keeps the suite at 89 tests). Stop configuration **1**. Terminal: `git checkout demo/defect-quantity-boundary`. Show `QuantityPolicy.java`: `quantity < MAX_QUANTITY`. | "Failure demo: we inject an off-by-one defect - 10 is valid by the requirement, but `<` rejects it." |
| 11 | 8:10 | Baraa | Run configuration **1** again (defective build), then configuration **4** (BVA spec). | "The test for the upper boundary fails: expected success, but the app shows the error. 9 and 11 still behave correctly." |
| 12 | 9:00 | Baraa | Open the failure screenshot in `cypress/screenshots/04-cart-bva.cy.js/` and read the assertion in the console. | "Cypress saved a screenshot automatically. The failing value points straight at the comparison: `<` must be `<=`." |
| 13 | 9:40 | Baraa | Stop **1**. `git checkout main` (correct `<=`). Start **1**, then configuration **3** (full regression). | "We fix the defect - on main the operator is `<=` - and re-run the whole suite as regression testing." |
| 14 | 10:50 | Youssef | When it finishes (about 1 minute): configuration **5** - HTML report and the statistics in the console. | "89 of 89 pass. The report shows each spec and test with durations; for failures it embeds the error and screenshot. That closes the defect workflow." |

Note: Git carries untracked files across `git checkout`, so delete `10-live-demo.cy.js` in step 10; otherwise it simply
runs with the suite and the totals become 90 instead of 89.

## If something goes wrong
| Problem | Recovery |
|---|---|
| App does not start (port 8080 busy) | `netstat -ano \| findstr :8080`, close that program, or show the saved HTML report instead. |
| Cypress runner does not open | Use configuration **3** (headless) and then **5**; or play `Testing/Videos/04-cart-bva_DEFECT-branch_quantity10-fails.mp4`. |
| Test passes on the defect branch | The app was not restarted after `git checkout` - stop and start configuration **1** again. |
| No time left | Skip step 8; show the saved report of run 3 (failures) and run 4 (regression). |
| Total failure of the laptop | Play the backup recording from a USB stick / phone. |

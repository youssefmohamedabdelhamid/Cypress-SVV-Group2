# D2 - Live Demo Script (about 12 minutes)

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

## Before the session (10 minutes earlier)
1. Laptop on power, notifications off (Windows *Focus*), screen resolution 1920x1080, browser zoom 100 %.
2. `git checkout main` and `git status` is clean.
3. Start configuration **1** once and stop it again, so Maven has compiled everything (first start is slow).
4. Open these tabs in IntelliJ: `QuantityPolicy.java`, `cypress/e2e/04-cart-bva.cy.js`,
   `cypress/fixtures/quantity-bva.json`, `cypress/support/commands.js`, `cypress.config.js`.
5. Backup ready: `Testing/Test_Reports/run4_regression_after_fix/html-report/index.html`,
   `Testing/Videos/*.mp4` and the backup recording (see `Backup_Video_Recording_Guide.md`).

## Steps
| # | Time | Who (proposed) | Action | What to say |
|---|---|---|---|---|
| 1 | 0:00 | Baraa | Show the folder structure in the Project view. | "MiniShop is our system under test: Spring Boot backend with the business rules, and the Cypress suite lives in the same project under `cypress/`." |
| 2 | 0:45 | Baraa | Run configuration **1**. Wait for `Started MiniShopApplication`. Open <http://localhost:8080>. | "The app starts with seeded, deterministic data - 14 products, a demo account." |
| 3 | 1:30 | Baraa | In the browser: search "mouse", filter a category, add Wireless Mouse to the cart, open the cart. | "These are the features we test: catalog, cart, discount and checkout." |
| 4 | 2:30 | Fatma | Show `cypress.config.js` and `cypress/support/commands.js` (`getByCy`, `resetDatabase`, `loginByApi`). | "baseUrl, video, screenshots and the HTML reporter are configured here. Custom commands keep the tests short; every test starts from a reset database." |
| 5 | 3:30 | Fatma | Run configuration **2** (interactive runner). Pick *E2E Testing* > Chrome > click `04-cart-bva.cy.js`. | "This is the Cypress Test Runner: the command log on the left, the real app on the right." |
| 6 | 4:30 | Fatma | Click a command in the log (e.g. the `type` of quantity 10) to time-travel; hover the DOM snapshot. | "Cypress keeps a snapshot for each command - we can travel back in time to debug." |
| 7 | 5:15 | Fatma | Show `quantity-bva.json` next to the spec. | "BVA: 0, 1, 2, 9, 10, 11 around the valid range 1-10; the tests are generated from this table." |
| 8 | 6:00 | Mostafa | In the runner, open `05-discount-decision-table.cy.js` and `07-state-transition.cy.js`; let them run. | "Decision table for SAVE10 - four rules; state transition for the cart from Empty to Ordered." |
| 9 | 7:00 | Youssef | Close the runner. Stop configuration **1**. In the terminal: `git checkout demo/defect-quantity-boundary`. Show the diff in `QuantityPolicy.java`: `quantity < MAX_QUANTITY`. | "Now the failure demo: we inject an off-by-one defect - 10 should be valid, but `<` rejects it." |
| 10 | 7:45 | Youssef | Run configuration **1** again (defective build), then configuration **4**. | "The BVA test for the upper boundary fails: expected success, but the app shows the error." |
| 11 | 8:45 | Youssef | Open the failure screenshot from `cypress/screenshots/04-cart-bva.cy.js/` and the error in the console. | "Cypress saves a screenshot and video automatically. The test points directly at the boundary 10 - root cause: `<` instead of `<=`." |
| 12 | 9:30 | Youssef | Stop configuration **1**. `git checkout main`. Start configuration **1**, then configuration **3** (full regression). | "Fix on main is `<=`. We re-run the whole suite as regression testing." |
| 13 | 10:45 | Youssef | When it finishes (about 1 minute): configuration **5** - the HTML report and the summary in the console. | "89 out of 89 pass. The report shows each spec, duration and the statistics per technique. Thank you - questions?" |

## If something goes wrong
| Problem | Recovery |
|---|---|
| App does not start (port 8080 busy) | `netstat -ano \| findstr :8080`, close that program, or show the saved HTML report instead. |
| Cypress runner does not open | Use configuration **3** (headless) and then **5**; or play `Testing/Videos/04-cart-bva_DEFECT-branch_quantity10-fails.mp4`. |
| Test passes on the defect branch | The app was not restarted after `git checkout` - stop and start configuration **1** again. |
| No time left | Skip step 8; show the saved report of run 3 (failures) and run 4 (regression). |
| Total failure of the laptop | Play the backup recording from a USB stick / phone. |

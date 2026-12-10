# Discussion Preparation - Group 2 (Cypress)

Use this to prepare for the presentation and the Q&A. The split below is a **proposed** presentation and
responsibility plan; it does not record who wrote which part. The project description says AI-generated test
code is allowed only if every member **can explain every line**, so everyone should read all of section 3.

Key numbers (all from real runs): **89** Cypress tests in **9** specs, **34** requirements, **17** JUnit tests.
Run 1: 82/89 (7 genuine failures -> DEF-002, DEF-003, TEST-ISSUE-01). Run 3 (defect branch): 87/89.
Run 4 (regression): 89/89. Runs 5, 6 and 7: 89/89. About 1 minute per full run. Code coverage: **not measured**.
Our own verification on 10 Dec 2026: registration 18/18 (interactive), full suite 89/89 (60 s), defect branch BVA
14/15 (13 s), retest on main 15/15 (7 s), final regression 89/89 (57 s). Repository:
https://github.com/youssefmohamedabdelhamid/Cypress-SVV-Group2

---

## 1. Who explains what

| Member | Slides (D1) | Demo steps (D2) | Must know in depth |
|---|---|---|---|
| **Baraa Ayman** | 1-2 title/agenda, 6-8 architecture + installation, 16 demo plan, 19 BVA, 22-24 failure demo | 1, 2, 4, 7, 8, 10-13 | `cypress.config.js`, `package.json`, `support/e2e.js`, `04-cart-bva.cy.js`, `quantity-bva.json`, `QuantityPolicy.java`, the git branch |
| **Fatma Khalil** | 3-5 what is Cypress / where it fits, 13-14 MiniShop, 18 EP | 3 (login), 9 (EP) | `01-registration.cy.js`, `02-login.cy.js`, `password-ep.json`, `email-ep.json`, `UserService.java`, TEST-ISSUE-01 |
| **Mostafa Waleed** | 9-11 core concepts, commands and assertions, writing a test; 15 test suite; 20 decision table; 27-28 strengths/limitations | 3 (catalog/cart), 5, 6 (live test) | `support/commands.js`, `03-catalog.cy.js`, `05-discount-decision-table.cy.js`, `discount-decision-table.json`, `DiscountService.java` |
| **Youssef Mohamed** | 12 running/reports, 21 state transition, 25-26 report + results, 29-32 alternatives, when to use, conclusion, references | 9 (ST), 14 | `06-checkout.cy.js`, `07-state-transition.cy.js`, `09-e2e-journeys.cy.js` (cy.intercept), `CheckoutService.java`, `scripts/summarize-results.js`, the HTML report |

Everyone: be ready to open any spec and explain `describe`, `it`, `beforeEach`, `cy.getByCy`, `should`.

## 2. Speaking scripts (about 1.5-2 minutes each)

**Baraa (setup, architecture, BVA, failure demo).**
"Cypress is installed as one npm package; `npx cypress open` creates the folders, and `cypress.config.js` holds the
base URL, video, screenshots and our HTML reporter. Cypress has two parts: a Node.js process that starts the browser,
proxies all HTTP traffic and writes screenshots and videos, and the test code that runs inside the browser next to our
application. That is why it can wait automatically and show a snapshot of every step. For BVA we test the cart
quantity at 0, 1, 2, 9, 10 and 11 - the values on and next to the boundaries of 1 to 10. The values are a JSON fixture
and one loop creates one test per value. To show a failure we created the branch `demo/defect-quantity-boundary` where
`<=` is replaced by `<`. Only the test for 10 fails, which points exactly to the upper boundary. We fixed it on main
and ran all 89 tests again as regression - all pass."

**Fatma (what Cypress is, where it fits, EP, registration/login).**
"Cypress is a free, MIT-licensed tool for testing web applications in a real browser. Tests are written in JavaScript
or TypeScript, it runs on Windows, macOS and Linux, and supports Chrome, Edge, Electron and Firefox. We use it at
system level (E2E), and with `cy.request` also at API level; it can automate acceptance criteria, but acceptance is
decided by users. We use it black-box, although the tool is not limited to black-box. It is not
for load or security testing. For EP we split the password length into three classes: shorter than 8, 8 to 20, longer
than 20, and test one representative of each. E-mail format is partitioned the same way. One interesting result: our
first invalid e-mail contained a space, but Chrome removed it before sending, so the test failed for a test-design
reason - we learned that a representative must be a value the interface can really deliver."

**Mostafa (commands, assertions, decision table, evaluation).**
"A test is a chain of commands: `cy.visit`, `cy.get`, `type`, `click`, and `should` for the assertion. Cypress
retries the query and the assertion until they pass, so we never use fixed waits. Custom commands like
`getByCy` and `addToCartByApi` keep the tests short. The discount depends on two conditions: is the code valid, and is
the subtotal at least 100 dollars - four combinations, four rules, and only R1 gives 10 percent. Each rule is one row
in the fixture and one Cypress test. Strengths we saw: fast setup, stable tests, great debugging. Limitations: only
JavaScript, one tab, no Safari, and not for load testing."

**Youssef (state transition, reporting, comparison, conclusion).**
"The cart and checkout behave like a state machine: Empty, Cart with products, Checkout, Validation error and Order
confirmed. Our seven ST tests walk all valid transitions and also try invalid ones, for example opening checkout with
an empty cart, which must redirect back. Results are read in the console, the interactive runner and the HTML report;
our script computes statistics per module and technique. Across the repeated runs we always got 89 of 89 on the correct code,
so no flaky test was observed. Compared with Selenium and Playwright, Cypress is the easiest for a JavaScript web team, while
Selenium supports more languages and Safari, and Playwright supports several tabs and WebKit. Conclusion: Cypress
fitted our project very well."

## 3. Important code sections

| What | File (line) | What to say |
|---|---|---|
| Quantity rule | `MiniShop/src/main/java/edu/svv/minishop/service/QuantityPolicy.java` (19) | `quantity >= MIN_QUANTITY && quantity <= MAX_QUANTITY`; `parseAndValidate` (28) gives the three messages |
| Discount rule | `service/DiscountService.java` (25-26, 53, 71-75) | RATE 0.10, MINIMUM 100.00, `validateApplication` decides the messages, `setScale(2, HALF_UP)` |
| Registration rules | `service/UserService.java` (30) | ordered field errors: name 2-50, e-mail format, duplicate, password 8-20, confirmation |
| Checkout | `service/CheckoutService.java` (32, 79) | `validate` field rules; `placeOrder` refuses an empty cart, stores the order, clears the cart |
| Test reset endpoint | `api/TestSupportController.java` (30) | `POST /api/test/reset` restores the seed data; only enabled by `minishop.test-support.enabled=true` |
| Global hook | `MiniShop/cypress/support/e2e.js` | reporter registration + `beforeEach(() => cy.resetDatabase())` |
| Custom commands | `cypress/support/commands.js` | `getByCy`, `resetDatabase`, `loginByApi`, `addToCartByApi`, `setCartQuantity` |
| BVA data-driven | `cypress/e2e/04-cart-bva.cy.js` + `fixtures/quantity-bva.json` | `forEach` over the fixture creates TC-CART-BVA-Q1..Q6 |
| Decision table | `cypress/e2e/05-discount-decision-table.cy.js` + `fixtures/discount-decision-table.json` | one row = one rule = one test |
| State transition | `cypress/e2e/07-state-transition.cy.js` (15 ff.) | TC-ST-01 walks S0-S1-S2-S3-S4-S0 |
| Network stub | `cypress/e2e/09-e2e-journeys.cy.js` (66-84) | `cy.intercept` with a fixture and with a simulated 500 |
| Config | `MiniShop/cypress.config.js` | baseUrl, video, screenshots, reporter, timeouts, testIsolation |
| Statistics | `MiniShop/scripts/summarize-results.js` | reads the mochawesome JSON, groups by spec and by `[TAG]` |

## 4. Expected questions with model answers

### Questions about Cypress
1. **What is Cypress and why did you choose it?** - An open-source (MIT) JavaScript tool for testing web apps in a
   real browser. It is easy to install, waits automatically and has the best interactive debugging of the tools we looked at.
2. **Is Cypress free?** - The test runner (Cypress App) is free and open source. Cypress Cloud - recording,
   parallelisation, analytics - is optional, with a free Starter tier and paid tiers; we did not use it.
3. **Which languages and browsers?** - Tests in JavaScript or TypeScript. Chrome, Edge, Electron, Firefox; WebKit is
   experimental; no real Safari.
4. **How is Cypress different from Selenium?** - Selenium controls the browser from outside through the WebDriver
   protocol; Cypress runs inside the browser next to the app, so it can wait automatically, read the DOM directly and
   control the network. Selenium supports more languages and browsers.
5. **What is retry-ability?** - Queries like `cy.get` and their assertions are retried until the assertion passes or the
   timeout (we use 6 s) runs out. Actions like `click` are not retried (they wait until the element is actionable, then run once), and assertions
   chained to `cy.request` run once on the response without re-sending it. That is why we need no fixed waits.
6. **Why no `cy.wait(5000)`?** - Fixed waits make tests slow when the app is fast and flaky when it is slow. We assert on
   the expected state, or wait for an aliased network request: `cy.wait('@updateQty')`.
7. **What does test isolation mean in your project?** - Cypress clears cookies, local storage and session storage before
   each test (`testIsolation: true`), so every test has a new session and an empty cart. Our global `beforeEach` also
   resets the database through `POST /api/test/reset`. Run 6 executed the specs in reverse order and all passed.
8. **Why `data-cy` attributes?** - They exist only for tests and do not change when CSS classes or texts change, which
   is the selector strategy recommended by the Cypress documentation.
9. **Difference between `cy.request` and `cy.intercept`?** - `cy.request` sends an HTTP request itself, outside the page
   (API tests, fast set-up). `cy.intercept` watches or changes the requests the page makes (spy, stub, simulate errors).
10. **Why are Cypress commands not returning values?** - They are added to a queue and run asynchronously later. To use
    a value you chain `.then()` or use aliases.
11. **What are fixtures and custom commands?** - Fixtures are JSON test data files (`cy.fixture` or `import`). Custom
    commands (`Cypress.Commands.add`) are reusable steps like `loginByApi`.
12. **How do you get reports?** - `cypress-mochawesome-reporter` creates an HTML report with embedded screenshots and
    videos; our script computes per-module and per-technique statistics.
13. **Interactive vs headless?** - `cypress open` shows the runner for writing and debugging with time travel;
    `cypress run` runs headless for regression or CI, and by default its exit code is the number of failed tests
    (0 = all passed); with `--posix-exit-codes` it exits with 1 on failures.

### Questions about Java and Spring Boot
14. **Why did you write your own SUT?** - The project needs real logic worth testing; writing it let us define 34
    clear requirements and deterministic seed data (prices chosen to hit the $100 boundary exactly).
15. **Where is the business logic?** - In the Spring services (`QuantityPolicy`, `DiscountService`, `CartService`,
    `UserService`, `CheckoutService`). The browser only displays results, so the tests verify the real rules.
16. **How do you keep the data deterministic?** - H2 in-memory database, `DataSeeder` inserts 14 products with fixed
    ids and the demo user; `/api/test/reset` restores them before each test.
17. **Isn't a reset endpoint a security risk?** - It is only active when `minishop.test-support.enabled=true` (our local
    test configuration) and would be disabled in production.
18. **How are passwords stored?** - Hashed with BCrypt (spring-security-crypto); never in plain text.
19. **How is money calculated?** - With `BigDecimal` and `RoundingMode.HALF_UP` to two decimals, never with `double`.
20. **How does the cart work across pages?** - A session-scoped `ShoppingCart` bean; each browser session has its own cart.

### Questions about testing techniques
21. **What is the difference between EP and BVA?** - EP picks one value per class of equivalent inputs; BVA tests the
    values on and next to the class edges, where off-by-one defects occur. We use both on the same rules.
22. **Why 0, 1, 2, 9, 10, 11?** - min-1, min, min+1, max-1, max, max+1 for the range 1-10. 0 and 11 must be rejected,
    1 and 10 are the boundaries themselves, 2 and 9 are just inside.
23. **Why 99.99, 100.00, 100.01 for the discount?** - The smallest step for money is one cent; 100.00 is the boundary
    (`>=` must accept it), the others are one cent below and above.
24. **How many rules has your decision table and why?** - Two binary conditions give 2^2 = 4 rules; all four are tested.
25. **Which states and transitions do you test?** - S0 Empty, S1 Cart with products, S2 Checkout, S3 Validation error,
    S4 Order confirmed; 9 valid transitions and 3 invalid ones (checkout with empty cart, posting an order with an empty
    cart, re-submitting after confirmation).
26. **Is Cypress black-box or white-box?** - We used it black-box, but the tool is not restricted to that (it can stub
    app code and collect coverage). JUnit is a framework, not a technique: our 17 JUnit tests are unit tests, and a test
    is white-box only when its cases are derived from the code structure.
27. **What is your code coverage?** - We did not measure code coverage, so we do not claim any. We measured
    requirements coverage (34/34) and technique coverage (all partitions, 15/15 boundary values, 4/4 rules, all transitions).

### Questions about the results and the failing test
28. **How many tests and what is the pass rate?** - 89 tests; 100 % on the final code (runs 4-7). Run 1 was 92.1 %,
    the defect branch 97.8 %.
29. **Why did only two tests fail on the defect branch?** - Only tests that use exactly quantity 10 can see the
    defect: TC-CART-BVA-Q5 and the journey that buys 10 items (TC-E2E-02). 9 and 11 behave the same with `<` and `<=`.
    That is exactly why BVA tests the boundary itself.
30. **Explain the assertion error.** - "expected `<div.alert.alert-error>` to have attribute data-type with the value
    success, but the value was error": the server answered HTTP 400 and the page showed "Quantity must be between 1 and 10."
31. **How did you find the root cause?** - 9 passes and 10 fails -> the problem is at the upper boundary -> the
    server rejected it (400 in the command log) -> the range check is in `QuantityPolicy.isValid()` -> `<` instead of `<=`.
    The JUnit boundary test failed on the same branch.
32. **Was the failure real or staged?** - The defect was injected on purpose on a separate branch (the assignment asks
    for a demonstrable failure), but the failure, screenshot and video are genuine outputs of Cypress. `main` has the fix.
33. **Did you find real defects?** - Yes, in run 1: DEF-003 - the browser's own min/max validation blocked invalid
    quantities, so our server message never appeared (fixed with `novalidate`); DEF-002 - the empty cart still showed
    the table because CSS overrode the `hidden` attribute.
34. **Are your tests flaky?** - We ran the suite seven times on the final code, including once spec by spec in reverse
    order - 89/89 every time, and again on 10 Dec 2026. No flaky test was observed; that does not prove none can occur.
35. **Did AI write your tests?** - Yes, with AI assistance, which is disclosed in the README as the project allows.
    We reviewed the code and can explain every line (practise with section 3).

### Questions about the evaluation
36. **When would you not use Cypress?** - Native mobile or desktop apps, load testing, Safari or multi-tab scenarios,
    or a team that only writes Java.
37. **Selenium or Playwright instead?** - Selenium for many languages and real Safari; Playwright for multi-tab,
    WebKit and free built-in parallel runs.

## 5. Checklist for the day
- [ ] Laptop charged, app started once (Maven compiled), `git status` clean on `main`.
- [ ] Rehearse the demo with `Deliverables/D2_Live_Demo/Live_Demo_Script.md` at least twice.
- [ ] Backup video + saved HTML reports on a USB stick.
- [ ] Each member has spoken at least once (required by the project description).

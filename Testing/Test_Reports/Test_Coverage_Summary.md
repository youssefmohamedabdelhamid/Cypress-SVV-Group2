# Test Coverage Summary

## Requirements coverage (measured)
All **34 business requirements** (REG, LOG, CAT, CART, DISC, CHK) are traced to at least one automated
Cypress test, and all of those tests pass on `main` (run 4). The full Requirements Traceability Matrix is the `RTM`
sheet of `Testing/Test_Cases/MiniShop_Test_Case_Workbook.xlsx`.

| Requirement | Description | # tests | Examples |
|---|---|---|---|
| REG-01 | Name is required, 2-50 characters | 4 | TC-E2E-01, TC-REG-01, TC-REG-04, TC-REG-06 |
| REG-02 | E-mail must have a valid format | 6 | TC-E2E-01, TC-REG-01, TC-REG-04, TC-REG-EMAIL-EP-E1, TC-REG-EMAIL-EP-E2, TC-REG-EMAIL-EP-E3 |
| REG-03 | Duplicate e-mail addresses are rejected (case-insensitive) | 5 | TC-API-04, TC-E2E-01, TC-REG-01, TC-REG-02, TC-REG-03 |
| REG-04 | Password length must be 8-20 characters | 13 | TC-API-05, TC-E2E-01, TC-REG-01, TC-REG-04, TC-REG-PWD-BVA-P1, TC-REG-PWD-BVA-P2 ... |
| REG-05 | Password confirmation must match | 4 | TC-E2E-01, TC-REG-01, TC-REG-04, TC-REG-05 |
| REG-06 | Clear success / validation messages; redirect to login on success | 3 | TC-API-04, TC-E2E-01, TC-REG-01 |
| LOG-01 | Login with valid credentials | 2 | TC-E2E-01, TC-LOG-01 |
| LOG-02 | Incorrect credentials are rejected with a generic message | 4 | TC-API-06, TC-E2E-01, TC-LOG-02, TC-LOG-03 |
| LOG-03 | Empty e-mail / password fields are validated | 2 | TC-E2E-01, TC-LOG-04 |
| LOG-04 | Session is maintained across pages; logout ends the session | 3 | TC-E2E-01, TC-LOG-05, TC-LOG-06 |
| CAT-01 | Products are displayed with image, description and price | 5 | TC-API-01, TC-API-03, TC-CAT-01, TC-CAT-07, TC-E2E-01 |
| CAT-02 | Search by product name (case-insensitive, partial) | 5 | TC-API-02, TC-CAT-02, TC-CAT-03, TC-CAT-05, TC-E2E-01 |
| CAT-03 | Filter by category | 4 | TC-API-02, TC-CAT-04, TC-CAT-05, TC-E2E-01 |
| CAT-04 | Message when no products match | 2 | TC-CAT-06, TC-E2E-01 |
| CART-01 | Add products (repeat add increases quantity) | 5 | TC-CART-11, TC-CART-12, TC-CAT-08, TC-E2E-01, TC-ST-01 |
| CART-02 | Remove products | 3 | TC-CART-14, TC-E2E-01, TC-ST-02 |
| CART-03 | Update quantities | 8 | TC-CART-BVA-Q1, TC-CART-BVA-Q2, TC-CART-BVA-Q3, TC-CART-BVA-Q4, TC-CART-BVA-Q5, TC-CART-BVA-Q6 ... |
| CART-04 | Line subtotals and totals are calculated correctly | 5 | TC-API-08, TC-CART-11, TC-CART-15, TC-E2E-01, TC-E2E-03 |
| CART-05 | Quantity must be an integer 1-10 inclusive | 9 | TC-CART-13, TC-CART-BVA-Q1, TC-CART-BVA-Q2, TC-CART-BVA-Q3, TC-CART-BVA-Q4, TC-CART-BVA-Q5 ... |
| CART-06 | Invalid quantities are rejected with a message | 12 | TC-API-07, TC-CART-08, TC-CART-09, TC-CART-10, TC-CART-BVA-Q1, TC-CART-BVA-Q2 ... |
| CART-07 | Checkout is prevented when the cart is empty | 3 | TC-CART-16, TC-E2E-01, TC-ST-05 |
| DISC-01 | SAVE10 gives 10% off | 8 | TC-CHK-07, TC-DISC-09, TC-DISC-R1, TC-DISC-R2, TC-DISC-R3, TC-DISC-R4 ... |
| DISC-02 | Subtotal must be at least $100.00 before discount | 8 | TC-DISC-BVA-D1, TC-DISC-BVA-D2, TC-DISC-BVA-D3, TC-DISC-R1, TC-DISC-R2, TC-DISC-R3 ... |
| DISC-03 | Invalid codes are rejected | 6 | TC-DISC-10, TC-DISC-R1, TC-DISC-R2, TC-DISC-R3, TC-DISC-R4, TC-E2E-01 |
| DISC-04 | Orders below $100 do not receive the discount | 8 | TC-DISC-BVA-D1, TC-DISC-BVA-D2, TC-DISC-BVA-D3, TC-DISC-R1, TC-DISC-R2, TC-DISC-R3 ... |
| DISC-05 | The same code cannot be applied twice | 2 | TC-DISC-08, TC-E2E-01 |
| DISC-06 | Monetary values are rounded half-up to cents | 3 | TC-API-08, TC-DISC-11, TC-E2E-01 |
| DISC-07 | Discount is removed if the subtotal later drops below $100 | 2 | TC-DISC-12, TC-E2E-01 |
| CHK-01 | Name, e-mail, address, city, postal code and phone are validated | 8 | TC-CHK-02, TC-CHK-03-CHK-INV-1, TC-CHK-03-CHK-INV-2, TC-CHK-03-CHK-INV-3, TC-CHK-03-CHK-INV-4, TC-CHK-06 ... |
| CHK-02 | The cart must contain products | 4 | TC-E2E-01, TC-ST-01, TC-ST-05, TC-ST-06 |
| CHK-03 | Order summary is displayed | 4 | TC-CHK-01, TC-E2E-01, TC-ST-01, TC-ST-03 |
| CHK-04 | Simulated purchase completes (no real payment) | 6 | TC-CHK-04, TC-CHK-07, TC-E2E-01, TC-E2E-02, TC-ST-01, TC-ST-04 |
| CHK-05 | Order confirmation with order number is generated | 3 | TC-CHK-04, TC-E2E-01, TC-ST-01 |
| CHK-06 | Cart is cleared after successful checkout | 4 | TC-CHK-05, TC-E2E-01, TC-ST-01, TC-ST-07 |

## Technique coverage
- **Equivalence Partitioning**: every partition of password length, e-mail format, quantity type, discount code input,
  checkout field formats and category filter has at least one representative test.
- **Boundary Value Analysis**: min-1, min, min+1, max-1, max, max+1 for quantity (0,1,2,9,10,11) and password
  length (7,8,9,19,20,21); 99.99 / 100.00 / 100.01 for the discount threshold - 100% of the identified boundary values.
- **Decision table**: 4 / 4 rules (R1-R4) executed.
- **State transition**: 9 / 9 valid transitions (T1-T9) and 3 / 3 identified invalid transitions are exercised.

## Source code coverage (NOT measured for Cypress)
Statement/branch coverage of the Java code was **not instrumented** during the Cypress runs (it would need e.g. the
JaCoCo agent attached to the running Spring Boot app), so **no code-coverage percentage is claimed**. Our Cypress
suite is used black-box (the tool itself is not limited to black-box): the figures above are requirements, partition,
boundary, rule and transition coverage - not source-code coverage. The 17 JUnit unit tests (JUnit is a framework, not
a technique) target `QuantityPolicy` and `DiscountService` branches by design, but their coverage
percentage was not measured either.

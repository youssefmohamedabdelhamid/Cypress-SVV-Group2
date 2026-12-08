# Cypress execution summary

Source: `C:\Users\asus\Cypress_SVV_Project\Testing\Test_Reports\run3_defect_branch\html-report\index.json`
Run: 2026-12-08T00:43:48.028Z -> 2026-12-08T00:45:15.632Z (87.6 s of test time)

**Total 89 | Passed 87 | Failed 2 | Skipped 0 | Pass rate 97.8%**

## Results per module
| Group | Total | Passed | Failed | Skipped | Pass rate |
|---|---:|---:|---:|---:|---:|
| A. Registration | 18 | 18 | 0 | 0 | 100.0% |
| B. Login & session | 6 | 6 | 0 | 0 | 100.0% |
| C. Product catalog | 8 | 8 | 0 | 0 | 100.0% |
| D. Shopping cart | 15 | 14 | 1 | 0 | 93.3% |
| E. Discount | 12 | 12 | 0 | 0 | 100.0% |
| F. Checkout | 10 | 10 | 0 | 0 | 100.0% |
| Cart/checkout states | 7 | 7 | 0 | 0 | 100.0% |
| REST API | 8 | 8 | 0 | 0 | 100.0% |
| End-to-end journeys | 5 | 4 | 1 | 0 | 80.0% |

## Results per testing technique (a test can carry more than one tag)
| Group | Total | Passed | Failed | Skipped | Pass rate |
|---|---:|---:|---:|---:|---:|
| Functional - positive | 19 | 19 | 0 | 0 | 100.0% |
| Functional - negative | 12 | 12 | 0 | 0 | 100.0% |
| Equivalence Partitioning | 17 | 17 | 0 | 0 | 100.0% |
| Boundary Value Analysis | 18 | 16 | 2 | 0 | 88.9% |
| Network (cy.intercept) | 4 | 4 | 0 | 0 | 100.0% |
| Decision Table | 4 | 4 | 0 | 0 | 100.0% |
| Regression | 1 | 1 | 0 | 0 | 100.0% |
| State Transition | 7 | 7 | 0 | 0 | 100.0% |
| API testing (cy.request) | 8 | 8 | 0 | 0 | 100.0% |
| End-to-end journey | 2 | 1 | 1 | 0 | 50.0% |

## Failed tests
- **04-cart-bva** - TC-CART-BVA-Q5 [BVA] quantity 10 is accepted - max: the upper boundary itself (detects '< 10' off-by-one defects)
  - AssertionError: Timed out retrying after 6000ms: expected '<div.alert.alert-error>' to have attribute 'data-type' with the value 'success', but the value was 'error'
- **09-e2e-journeys** - TC-E2E-02 [E2E][BVA] returning customer buys the maximum quantity (10) of one product
  - AssertionError: Timed out retrying after 6000ms: expected '<span.badge>' to have text '10', but the text was '0'

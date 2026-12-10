# Student-performed verification runs - 10 December 2026

These runs were performed by the team on 10 December 2026 (local time, UTC+2) on the project PC, after the
repository was published at <https://github.com/youssefmohamedabdelhamid/Cypress-SVV-Group2>.
They are **separate** from the historical runs 1-7 of 8 December 2026, which are unchanged
(see [Test_Execution_Summary.md](Test_Reports/Test_Execution_Summary.md)).

Results and Cypress CLI durations are as reported by the students. Where a mochawesome report was saved, its counts
were re-checked against `index.json` and match. The report's own duration is wall-clock time and is longer than the
CLI figure.

| Run | What | Branch | Result | Duration (CLI) | Saved evidence | Check of saved evidence |
|---|---|---|---|---|---|---|
| V1 | Interactive registration testing (`cypress open`, `01-registration.cy.js`) | main | 18/18 passed | - | none (interactive mode writes no report) | student-reported only |
| V2 | Initial full suite (`cypress run`, 9 specs) | main | 89/89 passed | 60 s | `Verified_Passing_Reports/html/index.html` + 9 videos | 89 tests, 89 passed, 0 failed; 13:38-13:39 |
| V3 | BVA suite on the defective build (`04-cart-bva.cy.js`) | demo/defect-quantity-boundary | 14/15 passed, 1 failed | 13 s | `Verified_Failing_Reports/html/index.html` + video; `Verified_Failing_Screenshots/TC-CART-BVA-Q5_failed_2026-12-10.png` | 15 tests, 14 passed, 1 failed (TC-CART-BVA-Q5, quantity 10); 13:55-13:56 |
| V4 | Retest of the BVA suite on corrected main | main | 15/15 passed | 7 s | none (overwritten by the next run, `trashAssetsBeforeRuns: true`) | student-reported only |
| V5 | Final full regression (`cypress run`, 9 specs) | main | 89/89 passed | 57 s | `Verified_Regression_Reports/html/index.html` and `Verified_Regression_Reports/reports/html/index.html` | two saved reports, both 89 passed, 0 failed (13:59-14:00 and 14:02-14:03) |

Notes on the evidence folders (inspected 10 Dec 2026):
- `Verified_Failing_Screenshots/` did not exist. The PNG in it was decoded unchanged from the failure screenshot that
  Cypress embedded in `Verified_Failing_Reports/html/index.html`; no image was created or edited.
- `Verified_Regression_Reports` contains two full 89/89 reports (`html/` and `reports/html/`); which of them produced
  the 57 s CLI figure cannot be determined from the files.
- The `summary.json` / `summary.md` files in every `Verified_*` folder are identical copies dated 8 Dec 2026 (historical
  run statistics), **not** results of the 10 Dec runs. They are kept unchanged but should not be cited as 10 Dec evidence.

No flaky test was observed in these repeated executions.

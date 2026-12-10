# Final Project Summary - Group 2, Cypress (SVV 12th Project)

**Folder:** `C:\Users\asus\Cypress_SVV_Project` (Git repository, branches `main` and `demo/defect-quantity-boundary`)
**GitHub:** <https://github.com/youssefmohamedabdelhamid/Cypress-SVV-Group2> - both branches pushed; the defect branch is never merged into `main`.

## 1. How to run it
| Step | Command (in `MiniShop`) |
|---|---|
| Open in IntelliJ | *File > Open* > `MiniShop\pom.xml` > *Open as Project*; SDK = JDK 21; run configurations appear from `.run/` |
| One-time setup | `.\setup.bat` (build + JUnit + `npm ci` + `cypress verify`) |
| Start the app | `.\start-app.bat` -> <http://localhost:8080> |
| Interactive runner | `.\open-cypress.bat` (`npm run cy:open`) |
| All tests headless | `.\run-tests.bat` (`npm run cy:run`) |
| One spec | `.\run-tests.bat cypress\e2e\04-cart-bva.cy.js` (`npm run test:bva`) |
| Report | `.\generate-report.bat` |
| Demo login | `demo@minishop.test` / `Demo@1234` (local in-memory test data); discount code `SAVE10` |

## 2. Final statistics (historical real runs of 8 Dec 2026, Chrome headless)
| Run | Result |
|---|---|
| Run 1 - first execution | 82 / 89 passed, 7 failed (genuine; analysed) |
| Run 2 - after fixing DEF-002, DEF-003, TEST-ISSUE-01 | 89 / 89 |
| Run 3 - defect branch (failure demo) | 87 / 89 (TC-CART-BVA-Q5, TC-E2E-02 failed) |
| Run 4 - regression after the fix | 89 / 89 |
| Run 5 - repeat / Run 6 - reverse spec order / Run 7 - via run-tests.bat | 89 / 89 each |
| JUnit (main / defect branch) | 17 / 17 passed; 16 / 17 on the defect branch |

### Student-performed verification runs (10 Dec 2026, separate from runs 1-7)
| Run | Result | Evidence |
|---|---|---|
| Interactive registration testing | 18/18 passed | student-reported (no report saved) |
| Initial full suite | 89/89 passed, 60 s | `Verified_Passing_Reports/` |
| Defect branch BVA suite | 14/15 passed, 1 failed (TC-CART-BVA-Q5), 13 s | `Verified_Failing_Reports/`, `Verified_Failing_Screenshots/` |
| Retest on corrected main | 15/15 passed, 7 s | student-reported (report overwritten) |
| Final full regression | 89/89 passed, 57 s | `Verified_Regression_Reports/` |

Details: `Testing/Student_Verification_2026-12-10.md`. No flaky test was observed in the repeated executions.

Requirements coverage 34/34 (not source-code coverage); 15/15 boundary values; 4/4 decision rules; 9/9 valid + 3/3 invalid transitions.
**Code coverage was not measured** and is not claimed.

## 3. Defects
| ID | What | Status |
|---|---|---|
| DEF-001 | Quantity 10 rejected (`<` instead of `<=`) - injected on purpose for the failure demo | fixed on `main`, kept on the demo branch |
| DEF-002 | Empty cart still showed the cart table (CSS overrode `hidden`) - found by run 1 | fixed, retested |
| DEF-003 | Browser native validation blocked invalid quantities, server message never shown - found by run 1 | fixed (`novalidate`), retested |
| TEST-ISSUE-01 | Chrome removes a space typed into `type=email`, invalid EP value never reached the server | test data corrected |

## 4. Where everything is
| Item | Location |
|---|---|
| D1 presentation (33 slides incl. the 10 Dec verification slide, speaker notes, 4 speakers) | `Deliverables/D1_Presentation/Cypress_Group2_Presentation.pptx` |
| D2 live demo script, live-test file, recording guide | `Deliverables/D2_Live_Demo/` |
| D3 repository | <https://github.com/youssefmohamedabdelhamid/Cypress-SVV-Group2>; README `README.md` |
| D4 report (Word + PDF, 35 pages, ends with a 3-page Quick-Start Guide, pages 33-35) | `Deliverables/D4_Report/Cypress_Group2_Report.docx` / `.pdf` |
| Test case workbook (89 cases, RTM, defects, technique design, Student Verification sheet) | `Testing/Test_Cases/MiniShop_Test_Case_Workbook.xlsx` |
| Test plan / execution summary / coverage / defect report | `Testing/Test_Plan.md`, `Testing/Test_Reports/*.md`, `Testing/Defect_Reports/Defect_Report.md` |
| HTML reports and logs of runs 1-7 | `Testing/Test_Reports/run*/` |
| Screenshots / videos | `Testing/Screenshots/`, `Testing/Videos/` |
| Diagrams (draw.io + PNG) and charts | `Diagrams/`, `Diagrams/charts/` |
| Discussion preparation | `Discussion_Preparation/Discussion_Preparation.md` |
| References | `References/References.md` |
| Generators (rebuild every document from the data) | `tools/*.py` |

## 5. Requirement-completion matrix (Project Description PDF)
| PDF requirement | Status | Evidence |
|---|---|---|
| Q1 What is it? purpose, license, languages/platforms, users | Done | slides 3-4, report ch. 3 |
| Q2 Where does it fit? level, type, black/white box | Done | slide 5, report ch. 4-5 |
| Q3 How does it work? install, setup, concepts, write/run/report | Done | slides 6-12, report ch. 6-7, 15 |
| Q4 Show it working on a realistic SUT (not toy examples) | Done | MiniShop (34 requirements), slides 13-16 and 22-27, D2 script, report ch. 8-9, 16-19 |
| Q5 Link to the course (EP, BVA, decision tables, state diagrams) | Done - all four | slides 17-21, report ch. 11-14, data-driven fixtures |
| Q6 How good is it? strengths, limits, alternatives, when to use | Done | slides 28-31, report ch. 20-22 |
| D1 slides covering the six questions | Done | `.pptx` |
| D2 live demo: setup, writing tests, running, reading results, failure | Done (script, launch scripts, live-test file verified) | `Live_Demo_Script.md` |
| D3 repository: SUT code, tests, config, README reproducible in < 15 min | Done - published on GitHub (both branches) | `README.md`, GitHub URL above |
| D4 full report on the six points + 2-3 page quick-start guide | Done | `.docx` + `.pdf` (QSG pages 33-35) |
| SUT with real logic | Done | Spring Boot services with validation rules |
| At least one failing test + explanation of the defect | Done (genuine) | run 3, DEF-001, screenshots, video |
| Results/reports read and acted on | Done | defect reports, fixes, regression runs 4-7 |
| Recorded backup video of the demo | **Manual step** - Cypress run videos exist; narrated recording needs a person | `Backup_Video_Recording_Guide.md` |
| Every member speaks | Planned | speaker per slide, demo step owners, speaking scripts |
| Cite tutorials/sources; disclose AI-generated code | Done | README sections 16 and 18, report p. 2 and ch. 23 |
| Tests/demo/guide are the group's own work, explainable | Prepared | `Discussion_Preparation.md` (code walkthrough + 37 Q&A) |

## 6. Remaining manual steps
1. ~~GitHub publishing~~ - done (both branches pushed by the team).
2. **Backup video:** record the narrated demo with Clipchamp/Xbox Game Bar following `Backup_Video_Recording_Guide.md`.
3. Review and personalise the slides, report and speaking scripts; rehearse the demo twice.

## 7. Limitations (honest notes)
- Screenshots of the Cypress runner come from run mode (same runner UI); the interactive runner is shown live in the demo.
- Practical verification on 10 Dec 2026: the team opened the project in IntelliJ IDEA (an `.idea` folder was created),
  ran MiniShop and executed the Cypress runs listed above. The individual IntelliJ run configurations (`.run/*.xml`)
  have **not** been confirmed one by one; treat them as untested.
- The clean-machine install was not tested on a second computer; `setup.bat` and `run-tests.bat` were verified on this PC.
- Only Chrome was used for the measured runs.

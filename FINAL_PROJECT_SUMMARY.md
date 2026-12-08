# Final Project Summary - Group 2, Cypress (SVV 12th Project)

**Folder:** `C:\Users\asus\Cypress_SVV_Project` (Git repository, branches `main` and `demo/defect-quantity-boundary`)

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

## 2. Final statistics (real runs, Chrome headless)
| Run | Result |
|---|---|
| Run 1 - first execution | 82 / 89 passed, 7 failed (genuine; analysed) |
| Run 2 - after fixing DEF-002, DEF-003, TEST-ISSUE-01 | 89 / 89 |
| Run 3 - defect branch (failure demo) | 87 / 89 (TC-CART-BVA-Q5, TC-E2E-02 failed) |
| Run 4 - regression after the fix | 89 / 89 |
| Run 5 - repeat / Run 6 - reverse spec order / Run 7 - via run-tests.bat | 89 / 89 each |
| JUnit (main / defect branch) | 17 / 17 passed; 16 / 17 on the defect branch |

Requirements coverage 34/34; 15/15 boundary values; 4/4 decision rules; 9/9 valid + 3/3 invalid transitions.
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
| D1 presentation (32 slides, speaker notes, 4 speakers) | `Deliverables/D1_Presentation/Cypress_Group2_Presentation.pptx` |
| D2 live demo script, live-test file, recording guide | `Deliverables/D2_Live_Demo/` |
| D3 repository | the whole folder; README `README.md`; push steps `Deliverables/D3_Repository/GitHub_Publishing_Steps.md` |
| D4 report (Word + PDF, 34 pages, ends with a 2.4-page Quick-Start Guide) | `Deliverables/D4_Report/Cypress_Group2_Report.docx` / `.pdf` |
| Test case workbook (89 cases, RTM, defects, technique design) | `Testing/Test_Cases/MiniShop_Test_Case_Workbook.xlsx` |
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
| Q4 Show it working on a realistic SUT (not toy examples) | Done | MiniShop (34 requirements), slides 13-16 and 22-26, D2 script, report ch. 8-9, 16-18 |
| Q5 Link to the course (EP, BVA, decision tables, state diagrams) | Done - all four | slides 17-21, report ch. 11-14, data-driven fixtures |
| Q6 How good is it? strengths, limits, alternatives, when to use | Done | slides 27-30, report ch. 19-20 |
| D1 slides covering the six questions | Done | `.pptx` |
| D2 live demo: setup, writing tests, running, reading results, failure | Done (script, launch scripts, live-test file verified) | `Live_Demo_Script.md` |
| D3 repository: SUT code, tests, config, README reproducible in < 15 min | Done locally; **push needs your GitHub login** | `README.md`, `GitHub_Publishing_Steps.md` |
| D4 full report on the six points + 2-3 page quick-start guide | Done | `.docx` + `.pdf` (QSG pages 32-34) |
| SUT with real logic | Done | Spring Boot services with validation rules |
| At least one failing test + explanation of the defect | Done (genuine) | run 3, DEF-001, screenshots, video |
| Results/reports read and acted on | Done | defect reports, fixes, regression runs 4-7 |
| Recorded backup video of the demo | **Manual step** - Cypress run videos exist; narrated recording needs a person | `Backup_Video_Recording_Guide.md` |
| Every member speaks | Planned | speaker per slide, demo step owners, speaking scripts |
| Cite tutorials/sources; disclose AI-generated code | Done | README sections 16-17, report p. 2 and ch. 22 |
| Tests/demo/guide are the group's own work, explainable | Prepared | `Discussion_Preparation.md` (code walkthrough + 37 Q&A) |

## 6. Remaining manual steps
1. **GitHub:** create an empty repository and run the three commands in `Deliverables/D3_Repository/GitHub_Publishing_Steps.md`.
2. **Backup video:** record the narrated demo with Clipchamp/Xbox Game Bar following `Backup_Video_Recording_Guide.md`.
3. Review and personalise the slides, report and speaking scripts; rehearse the demo twice.

## 7. Limitations (honest notes)
- Screenshots of the Cypress runner come from run mode (same runner UI); the interactive runner is shown live in the demo.
- IntelliJ run configurations (`.run/*.xml`) were written by hand and not opened in IntelliJ during this session;
  the terminal commands next to them in the demo script were all verified.
- The clean-machine install was not tested on a second computer; `setup.bat` and `run-tests.bat` were verified on this PC.
- Only Chrome was used for the measured runs.

"""D4 written report (Word) - all six questions of the project description, ending with the Quick-Start Guide.

All statistics come from the saved Cypress JSON reports and surefire files. Run export_report_pdf.py afterwards
to refresh the table of contents / page numbers in Word and export the PDF.
Output: Deliverables/D4_Report/Cypress_Group2_Report.docx
"""
import json

from docx import Document
from docx.enum.section import WD_ORIENT  # noqa: F401
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

from project_data import DEFECTS, REPO_URL, TEAM, VERIFICATION, junit_stats, run_stats
from testcase_catalog import CASES, MODULE, REQUIREMENTS, ROOT, collect_results, prefix, requirement_map

OUT = ROOT / "Deliverables" / "D4_Report"
OUT.mkdir(parents=True, exist_ok=True)
D, S, FIX = ROOT / "Diagrams", ROOT / "Testing" / "Screenshots", ROOT / "MiniShop" / "cypress" / "fixtures"
REP = ROOT / "Testing" / "Test_Reports"

NAVY = RGBColor(0x14, 0x24, 0x3B)
TEAL = RGBColor(0x00, 0x7A, 0x7A)

RUNS = run_stats()
RUN = {r["run"]: r for r in RUNS}
R1, R3, R4 = RUN["run1_initial"], RUN["run3_defect_branch"], RUN["run4_regression_after_fix"]
defect_res, _ = collect_results(REP / "run3_defect_branch" / "html-report" / "index.json")
fixed_res, _ = collect_results(REP / "run4_regression_after_fix" / "html-report" / "index.json")
J_MAIN = junit_stats(ROOT / "MiniShop" / "target" / "surefire-reports")
J_DEF = junit_stats(REP / "run3_defect_branch" / "junit")
N = len(CASES)
NREQ = len(REQUIREMENTS)
fx = lambda name: json.loads((FIX / name).read_text(encoding="utf-8"))  # noqa: E731

doc = Document()
sec = doc.sections[0]
sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
sec.left_margin = sec.right_margin = Cm(2.3)
sec.top_margin, sec.bottom_margin = Cm(2.2), Cm(2.0)

st = doc.styles["Normal"]
st.font.name, st.font.size = "Calibri", Pt(11)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
st.paragraph_format.space_after = Pt(6)
st.paragraph_format.line_spacing = 1.12
for lvl, size, color in [(1, 18, NAVY), (2, 14, TEAL), (3, 12, NAVY)]:
    h = doc.styles[f"Heading {lvl}"]
    h.font.name, h.font.size, h.font.color.rgb, h.font.bold = "Calibri", Pt(size), color, True
    h.element.rPr.rFonts.set(qn("w:asciiTheme"), "") if False else None
    h.paragraph_format.space_before = Pt(14 if lvl == 1 else 10)
    h.paragraph_format.space_after = Pt(6)
    h.paragraph_format.keep_with_next = True
cap = doc.styles["Caption"]
cap.font.size, cap.font.italic, cap.font.color.rgb, cap.font.bold = Pt(9.5), True, RGBColor(0x44, 0x4F, 0x5A), False

fig_no = tab_no = 0
chapter = 0


# ------------------------------------------------------------------ helpers
def field(par, instr):
    r = par.add_run()
    b = OxmlElement("w:fldChar"); b.set(qn("w:fldCharType"), "begin"); r._r.append(b)
    r2 = par.add_run()
    t = OxmlElement("w:instrText"); t.set(qn("xml:space"), "preserve"); t.text = instr; r2._r.append(t)
    r3 = par.add_run()
    s_ = OxmlElement("w:fldChar"); s_.set(qn("w:fldCharType"), "separate"); r3._r.append(s_)
    r4 = par.add_run("1")
    r5 = par.add_run()
    e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), "end"); r5._r.append(e)
    return r4


def p(txt="", bold=False, italic=False, size=None, color=None, align=None, after=None, style=None):
    par = doc.add_paragraph(style=style)
    if txt:
        add_rich(par, txt, bold, italic, size, color)
    if align is not None:
        par.alignment = align
    if after is not None:
        par.paragraph_format.space_after = Pt(after)
    return par


def add_rich(par, txt, bold=False, italic=False, size=None, color=None):
    """**bold** and `code` inline markup."""
    import re
    for part in re.split(r"(\*\*[^*]+\*\*|`[^`]+`)", txt):
        if not part:
            continue
        if part.startswith("**"):
            r = par.add_run(part[2:-2]); r.bold = True
        elif part.startswith("`"):
            r = par.add_run(part[1:-1]); r.font.name = "Consolas"; r.font.size = Pt(9.5)
            r.font.color.rgb = RGBColor(0x8A, 0x1C, 0x4F)
        else:
            r = par.add_run(part); r.bold = bold
        r.italic = italic or r.italic
        if size:
            r.font.size = Pt(size)
        if color is not None:
            r.font.color.rgb = color


def bullets(items, style="List Bullet"):
    for it in items:
        par = doc.add_paragraph(style=style)
        add_rich(par, it)
        par.paragraph_format.space_after = Pt(3)


def numbered(items):
    bullets(items, "List Number")


def h1(title, page_break=True):
    global chapter
    chapter += 1
    if page_break:
        doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    return doc.add_heading(f"{chapter}. {title}", 1)


def h2(title):
    return doc.add_heading(title, 2)


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), hexcolor)
    tcPr.append(sh)


def table(rows, widths=None, caption=None, size=9.5, header=True):
    global tab_no
    if caption:
        tab_no += 1
        c = doc.add_paragraph(style="Caption")
        c.add_run(f"Table {tab_no}: {caption}")
        c.paragraph_format.keep_with_next = True
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            cell = t.cell(i, j)
            cell.text = ""
            par = cell.paragraphs[0]
            par.paragraph_format.space_after = Pt(0)
            par.paragraph_format.line_spacing = 1.0
            add_rich(par, str(val), bold=(header and i == 0), size=size,
                     color=RGBColor(0xFF, 0xFF, 0xFF) if header and i == 0 else None)
            if header and i == 0:
                shade(cell, "14243B")
            elif i % 2 == 0:
                shade(cell, "F1F5F9")
            if widths:
                cell.width = Cm(widths[j])
    if header:  # repeat header row on page breaks
        trPr = t.rows[0]._tr.get_or_add_trPr()
        th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trPr.append(th)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def figure(path, caption, width_cm=16.0):
    global fig_no
    fig_no += 1
    par = doc.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.paragraph_format.keep_with_next = True
    par.add_run().add_picture(str(path), width=Cm(width_cm))
    c = doc.add_paragraph(style="Caption")
    c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    c.add_run(f"Figure {fig_no}: {caption}")
    return fig_no


def code(src, size=8.5):
    for i, line in enumerate(src.strip("\n").split("\n")):
        par = doc.add_paragraph()
        par.paragraph_format.space_after = Pt(0)
        par.paragraph_format.line_spacing = 1.0
        par.paragraph_format.left_indent = Cm(0.3)
        pPr = par._p.get_or_add_pPr()
        sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), "F4F4F6")
        pPr.append(sh)
        r = par.add_run(line if line else " ")
        r.font.name, r.font.size = "Consolas", Pt(size)
        r._r.get_or_add_rPr().append(OxmlElement("w:noProof"))
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def state(res, tid):
    return {"passed": "Pass", "failed": "Fail"}.get(res[tid]["state"], res[tid]["state"])


def spec_excerpt(name, start, end):
    lines = (ROOT / "MiniShop" / name).read_text(encoding="utf-8").split("\n")
    return "\n".join(lines[start - 1:end])


# ------------------------------------------------------------------ footer page numbers
fp = sec.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
add_rich(fp, "Group 2 - Cypress - SVV 12th Project        Page ", size=9, color=RGBColor(0x66, 0x66, 0x66))
field(fp, "PAGE").font.size = Pt(9)
add_rich(fp, " of ", size=9, color=RGBColor(0x66, 0x66, 0x66))
field(fp, "NUMPAGES").font.size = Pt(9)
sec.different_first_page_header_footer = True

# ------------------------------------------------------------------ cover
for _ in range(3):
    p()
p("Software Verification and Validation (SVV)", size=14, color=TEAL, align=WD_ALIGN_PARAGRAPH.CENTER)
p("12th Project: Learn & Demo a Testing Tool", size=14, color=TEAL, align=WD_ALIGN_PARAGRAPH.CENTER, after=30)
p("Cypress", bold=True, size=44, color=NAVY, align=WD_ALIGN_PARAGRAPH.CENTER, after=4)
p("Learning, applying and evaluating Cypress on a real web application", size=16, color=NAVY,
  align=WD_ALIGN_PARAGRAPH.CENTER)
p("D4 - Written Report and Quick-Start Guide", italic=True, size=13, align=WD_ALIGN_PARAGRAPH.CENTER, after=40)
p("System under test: MiniShop (Spring Boot 4.1.3, Java 21)  |  Tool version: Cypress 16.5.0", size=11,
  align=WD_ALIGN_PARAGRAPH.CENTER, after=40)
p("Group 2", bold=True, size=14, color=NAVY, align=WD_ALIGN_PARAGRAPH.CENTER)
cover_t = table([["Name", "Student ID"]] + [[n, i] for n, i in TEAM], [6, 4], size=11)
p()
p("December 2026", size=11, align=WD_ALIGN_PARAGRAPH.CENTER)

# ------------------------------------------------------------------ team + TOC
doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
doc.add_heading("Team Members", 1)
table([["#", "Name", "Student ID", "Proposed presentation focus"],
       ["1", TEAM[0][0], TEAM[0][1], "Installation and configuration, architecture, cart testing, BVA, failure demonstration"],
       ["2", TEAM[1][0], TEAM[1][1], "What Cypress is, testing levels and types, registration and login, EP"],
       ["3", TEAM[2][0], TEAM[2][1], "Catalog, discount system, decision table, commands and assertions, strengths/limitations"],
       ["4", TEAM[3][0], TEAM[3][1], "Checkout, state transition, reporting and results, comparison with Selenium/Playwright"]],
      [0.8, 3.6, 2.6, 9.4], "Group 2 members and proposed presentation focus")
p("The focus column is the group's proposed plan for presenting and defending the work; it does not record who "
  "wrote which part. Every member must be able to explain the whole project.", italic=True, size=9.5)
p("AI assistance disclosure: the MiniShop source code, the Cypress tests, the document generators and first drafts "
  "of this report were produced with the help of an AI assistant (Claude, by Anthropic), as allowed by the project "
  "description. All screenshots, statistics and videos come from real executions on the group's Windows 11 PC.",
  size=9.5, italic=True)

p("Table of Contents", bold=True, size=18, color=NAVY)
toc = doc.add_paragraph()
field(toc, 'TOC \\o "1-2" \\h \\z \\u')

# ================================================================== 1 Introduction
h1("Introduction")
p("Our group acted as the class \"tool experts\" for **Cypress**, an open-source tool for automated testing of "
  "web applications. The project description asks every group to learn one tool, use it on a real piece of software "
  "and teach it, answering six questions: what the tool is, where it fits, how it works, a demo on a realistic system "
  "under test, how it supports the course techniques, and how good it is.")
p("Instead of a toy example we built **MiniShop**, a small but realistic web shop with registration, login, "
  "catalog search and filter, shopping cart, a discount code and checkout. All business rules are implemented in a "
  f"Java (Spring Boot) backend. We wrote {NREQ} requirements for it and verified them with **{N} automated Cypress "
  "tests** designed with Equivalence Partitioning, Boundary Value Analysis, Decision Table and State Transition "
  "testing, plus 17 JUnit unit tests.")
p("The report follows the six questions: chapters 3-7 explain the tool (questions 1-3), chapters 8-10 and 15-19 "
  "show it working (question 4), chapters 11-14 link it to the course (question 5) and chapters 20-22 evaluate it "
  "(question 6). It ends with a Quick-Start Guide for classmates.")

h1("Project Objectives", page_break=False)
bullets([
    "Learn Cypress well enough to teach it: installation, concepts, writing, running and reporting tests.",
    "Build a system under test with real logic worth testing (MiniShop) and keep its data deterministic.",
    "Design test cases with the four course techniques and automate them as data-driven Cypress tests.",
    "Show at least one genuinely failing test, explain the defect it reveals, fix it and prove the fix by regression testing.",
    "Read and act on Cypress results: screenshots, videos, HTML report and statistics.",
    "Evaluate Cypress against Selenium WebDriver and Playwright.",
    "Deliver slides (D1), a live demo (D2), a reproducible repository (D3) and this report with a quick-start guide (D4).",
])

# ================================================================== 3 Cypress overview
h1("Cypress Overview")
p("**What it is.** Cypress is a front-end test automation tool for anything that runs in a web browser. Its "
  "distinguishing idea is that the test code runs **inside the browser**, in the same run loop as the application "
  "under test. Cypress therefore has direct access to the DOM, the window object and the network layer, waits "
  "automatically for elements and assertions, and records a snapshot of the page for every command.")
table([["Aspect", "Cypress"],
       ["Purpose", "Automated end-to-end, component and API testing of web applications in a real browser"],
       ["License", "Cypress App (test runner): open source, MIT license, free. Cypress Cloud (recording, "
                   "parallelisation, analytics) is an optional hosted service with a free Starter tier and paid "
                   "tiers (Team, Business, Enterprise) - not used in this project"],
       ["Test language", "JavaScript or TypeScript; Mocha syntax (describe / it / hooks) and Chai assertions"],
       ["Runs on", "Node.js on Windows, macOS and Linux"],
       ["Browsers", "Chrome-family browsers (Chrome, Edge, Electron), Firefox; WebKit experimental"],
       ["Application under test", "Any web application or HTTP API, independent of its server language "
                                  "(ours: Java / Spring Boot)"],
       ["Typical users", "Front-end developers and QA engineers of web teams, usually in CI pipelines"],
       ["Version used", "Cypress 16.5.0 with Node.js 24.18.0 and Google Chrome on Windows 11"]],
      [4, 12.4], "Cypress at a glance")
p("**Real-world use cases.** Regression suites for web shops and SaaS dashboards, smoke tests after each deployment, "
  "checking forms and validation messages, testing single-page applications whose content is loaded by JavaScript, "
  "and API checks with `cy.request`. Cypress is not a load-testing or security-scanning tool and does not test native "
  "mobile or desktop applications.")

# ================================================================== 4 Testing levels and types
h1("Testing Levels and Types", page_break=False)
table([["Level", "Does Cypress support it?", "In this project"],
       ["Unit", "Only indirectly (JavaScript functions); not for Java code", "17 JUnit 5 tests (QuantityPolicy, DiscountService)"],
       ["Integration", "Yes - API tests with cy.request; component tests mount single front-end components",
        "8 API tests (TC-API-01..08)"],
       ["System", "Yes - main purpose: the whole integrated application through the browser", "81 UI tests on the running MiniShop"],
       ["Acceptance", "Can automate acceptance criteria; acceptance itself is decided by users/customers",
        "5 end-to-end journeys (TC-E2E-01..05) that automate acceptance-style scenarios"]],
      [2.6, 7.2, 6.6], "Test levels")
p("**System vs acceptance testing.** *System testing* checks the complete, integrated system against its specified "
  "requirements and is done by the development/test team - this is what our Cypress suite does. *Acceptance testing* "
  "asks whether the system satisfies the users' or customer's needs and is ready to be accepted; it is defined by who "
  "decides and against what (user needs, contract), not by the tool. Cypress can automate acceptance criteria, but our "
  "E2E journeys were written by the team, not agreed with a real customer, so we call them acceptance-style system tests.")
p("**Test types.** Cypress is a **functional** testing tool: it checks what the system does - correct pages, "
  "messages, totals and HTTP responses - for positive and negative inputs. It is well suited to regression testing "
  "because suites are fast to re-run. It also supports **network testing**: `cy.intercept` can spy on requests or "
  "replace responses with stubs, for example to simulate a server error. It is **not designed** for performance/load "
  "testing, security testing, native mobile apps or multi-tab scenarios.")
p("**End-to-end vs component testing.** End-to-end (E2E) tests drive the real deployed application; component tests "
  "render one front-end component (React, Vue, Angular, Svelte) in isolation. MiniShop renders its pages on the server "
  "with Thymeleaf, so we use E2E testing only.")

h1("Black-box and White-box Testing", page_break=False)
p("In this project Cypress is used **primarily for black-box E2E testing**: the tests are derived from the "
  "requirements and interact with the system only through its user interface and HTTP API. They do not know how "
  "`QuantityPolicy` or `DiscountService` are coded. This is why the four course techniques - all specification-based "
  "- fit our Cypress suite naturally.")
p("Cypress itself is **not restricted to black-box testing**. Black-box or white-box is a property of how a test is "
  "designed, not of the tool: Cypress tests can access the application's `window`, spy on or stub functions and "
  "network calls, and collect code coverage from instrumented JavaScript; component tests are written with knowledge "
  "of the component's internals. We simply did not need those options for a server-rendered Java application.")
p("The same distinction applies to **JUnit**. JUnit 5 is a unit-testing *framework* (it runs test methods and "
  "reports results); it is not automatically a white-box technique. A JUnit test is white-box only when its cases are "
  "derived from the code structure (statements, branches, paths). Our 17 JUnit tests target two code units "
  "(`QuantityPolicy`, `DiscountService`); their values were chosen from the same boundaries and rules as the Cypress "
  "tests, so they are best described as unit-level tests designed with specification-based techniques and with "
  "knowledge of the units' branches. We did not instrument the Java code, so **no code-coverage percentage is "
  "claimed** in this report (see chapter 16.4).")

# ================================================================== 6 Architecture
h1("Cypress Architecture")
p("Cypress consists of two cooperating parts (Figure 1):")
bullets([
    "A **Node.js process** (the Cypress server) reads `cypress.config.js`, bundles the spec files, launches the "
    "browser, acts as an **HTTP proxy** for all traffic (which makes `cy.intercept` possible), executes "
    "`cy.request`, and writes screenshots, videos and reports.",
    "Inside the **browser**, the spec code runs in one iframe and the application under test in another, in the same "
    "event loop. Cypress commands are queued and executed one after the other. **Queries** (`cy.get`, `cy.contains`, "
    "`.find`) and the assertions linked to them are retried together until they pass or the timeout expires "
    "(**retry-ability**). **Actions** (`.click`, `.type`) are not retried; they wait for the element to be actionable "
    "and run once. Assertions chained to `cy.request()` run once on the response and do not re-send the request.",
    "The **command log** shows each command; a DOM snapshot is stored for each one, so the tester can \"time travel\".",
])
figure(D / "02_cypress_architecture.png", "Cypress architecture and execution model (draw.io)", 15.5)
p("Figure 2 shows how the pieces are used in our automated test workflow, from the test design to the report.")
figure(D / "03_automated_testing_workflow.png", "Automated testing workflow used in this project", 16)

# ================================================================== 7 Installation
h1("Installation and Configuration")
p("Prerequisites are Node.js (with npm) and a browser. For MiniShop we also need JDK 21; Maven is provided by the "
  "Maven Wrapper. Cypress is installed per project as a development dependency:")
code("""npm install --save-dev cypress            # downloads the Cypress binary (~ 1 time)
npx cypress open                           # first start: creates cypress/ and cypress.config.js
npx cypress run --browser chrome           # headless run, e.g. in CI""")
p("npm 11 blocks dependency install scripts by default. Cypress needs its post-install script to download the "
  "binary, so our `package.json` allows it explicitly (`\"allowScripts\": {\"cypress@16.5.0\": true}`). Our "
  "configuration (excerpt):")
code(spec_excerpt("cypress.config.js", 1, 40), 8)
table([["File / folder", "Purpose"],
       ["cypress.config.js", "baseUrl, viewport, timeouts, video, screenshots, reporter, test isolation"],
       ["cypress/e2e/*.cy.js", "9 spec files with the 89 tests"],
       ["cypress/fixtures/*.json", "test data: users, products, EP/BVA/decision-table tables"],
       ["cypress/support/commands.js", "custom commands (getByCy, resetDatabase, loginByApi, addToCartByApi, ...)"],
       ["cypress/support/e2e.js", "loaded before every spec: reporter + global beforeEach (database reset)"],
       ["scripts/summarize-results.js", "our script: statistics per module and per technique from the JSON report"],
       ["*.bat (MiniShop root)", "setup, start-app, open-cypress, run-tests, generate-report"]],
      [5.2, 11.2], "Cypress project structure in MiniShop")

# ================================================================== 8 SUT
h1("MiniShop - System Under Test")
p("The project description requires a system under test with real logic worth testing. We wrote **MiniShop** "
  "ourselves so that every business rule is known, documented and deterministic. Figures 3-6 are real screenshots "
  "of the running application, captured by a Cypress script (`cypress/docs/app-tour.cy.js`).")
figure(S / "app" / "01-catalog.png", "MiniShop catalog with search and category filter", 14.5)
figure(S / "app" / "06-cart-discount-applied.png", "Cart with the SAVE10 discount applied", 14.5)
figure(S / "app" / "08-checkout-validation-errors.png", "Checkout with server-side validation errors", 14.5)
figure(S / "app" / "09-order-confirmation.png", "Order confirmation after the simulated purchase", 14.5)

# ================================================================== 9 Architecture + rules
h1("Application Architecture and Business Rules")
p("MiniShop is a Spring Boot 4.1.3 application on Java 21. Thymeleaf renders the pages; a small JavaScript file "
  "calls the JSON API for cart updates. Controllers delegate to **services**, which contain all business rules; "
  "Spring Data JPA stores users, products and orders in an in-memory H2 database seeded with the same 14 products on "
  "every start. The cart is session-scoped, so each Cypress test (fresh browser session) starts with an empty cart, "
  "and `POST /api/test/reset` restores the seed data before every test.")
figure(D / "01_application_architecture.png", "MiniShop application architecture", 15.5)
rows = [["ID", "Module", "Requirement"]] + [[rq, MODULE[rq.split("-")[0]] if rq.split("-")[0] in MODULE else mod, text]
                                             for rq, mod, text in REQUIREMENTS]
table(rows, [1.8, 3.2, 11.4], f"The {NREQ} business requirements of MiniShop", 9)
p("The demo account `demo@minishop.test` / `Demo@1234` belongs to the local in-memory test database only.",
  italic=True, size=9.5)

# ================================================================== 10 Test plan
h1("Test Plan")
p("The complete test plan is `Testing/Test_Plan.md` (structure based on IEEE 829 / ISO/IEC/IEEE 29119-3). Its key "
  "decisions are summarised here.")
table([["Item", "Decision"],
       ["Scope", f"All {NREQ} requirements of the six modules; REST API; complete user journeys"],
       ["Out of scope", "Real payments, performance/load, security, cross-browser beyond Chrome, persistence across restarts"],
       ["Approach", "Black-box system testing with Cypress (UI + API) + JUnit for two critical rules"],
       ["Techniques", "EP, BVA, decision table, state transition; positive/negative, validation, API, network, E2E"],
       ["Practices", "data-cy selectors, no fixed waits, fixtures, custom commands, reset before each test"],
       ["Entry criteria", "app builds and its JUnit tests pass; app answers on :8080; cypress verify succeeds"],
       ["Exit criteria", "100 % requirements covered, all designed values executed, 0 open high defects, "
                         "two consecutive identical full runs"],
       ["Environment", "Windows 11, JDK 21.0.9, Node 24.18.0, Cypress 16.5.0, Chrome, IntelliJ IDEA 2025.3.3"],
       ["Deliverables", "workbook with test cases and RTM, HTML reports, screenshots, videos, defect report, summaries"]],
      [3.6, 12.8], "Test plan summary")
p("The test case workbook `Testing/Test_Cases/MiniShop_Test_Case_Workbook.xlsx` lists all 89 test cases with "
  "ID, module, requirement, technique, preconditions, inputs, steps, expected and actual result, status, priority, "
  "defect ID and Cypress file, plus the RTM, the defect list and the technique design tables.")

# ================================================================== 11 EP
h1("Equivalence Partitioning")
p("**Theory.** Equivalence Partitioning divides the input domain into classes (partitions) whose values the system "
  "should treat in the same way. Testing one representative per partition is assumed to find the same defects as "
  "testing every value of it, which reduces the number of tests while covering every class, valid and invalid.")
p("**Requirement.** REG-04: the password must be 8 to 20 characters long. Three partitions follow: fewer than 8 "
  "(invalid), 8-20 (valid), more than 20 (invalid). REG-02 (e-mail format) is partitioned in the same way.")
figure(D / "05_equivalence_partitioning.png", "Equivalence partitions for the password length and other fields", 15.5)
pe, ee = fx("password-ep.json"), fx("email-ep.json")
rows = [["Test case", "Partition", "Representative", "Expected", "Actual (run 4)"]]
for v in pe["partitions"]:
    tid = f"TC-REG-PWD-{v['id']}"
    rows.append([tid, v["partition"], f"{v['length']} chars", "accepted" if v["valid"] else "error: 8-20 characters",
                 state(fixed_res, tid)])
for v in ee["invalid"]:
    tid = f"TC-REG-EMAIL-{v['id']}"
    rows.append([tid, f"Invalid e-mail: {v['partition']}", v["email"], "error: valid e-mail", state(fixed_res, tid)])
rows.append(["TC-REG-01", "Valid e-mail", "sara.ahmed@example.com", "registered", state(fixed_res, "TC-REG-01")])
table(rows, [3.6, 4.6, 3.4, 3.2, 1.6], "EP test design and results (registration)", 9)
p("**Cypress script.** The partitions live in `fixtures/password-ep.json`; one loop in `01-registration.cy.js` "
  "generates one test per partition:")
reg_lines = (ROOT / "MiniShop/cypress/e2e/01-registration.cy.js").read_text(encoding="utf-8").split("\n")
start = next(i for i, l in enumerate(reg_lines) if "forEach" in l and ("Ep" in l or "ep" in l))
code("\n".join(reg_lines[start:start + 16]), 8)
p("**Other EP applications.** Quantity type (integer / decimal / negative / empty), discount code (valid / other "
  "text / empty), checkout fields (valid / empty / wrong format) and category filter (all / each category) - "
  "16 EP-tagged tests in total.")
p("**Coverage.** Every identified partition has at least one representative test: 3/3 password partitions, "
  "4/4 e-mail partitions. **Lesson learned (TEST-ISSUE-01):** the first invalid representative "
  "`user name@example.com` never reached the server, because Chrome removes the space in an `type=email` field. "
  "The test failed in run 1 for a test-design reason; we replaced the representative with `user@@example.com`. A "
  "representative must be a value the interface can actually deliver.")

# ================================================================== 12 BVA
h1("Boundary Value Analysis")
p("**Theory.** Defects cluster at the edges of partitions (for example `<` instead of `<=`). BVA therefore tests "
  "the values on and next to every boundary: min-1, min, min+1, max-1, max, max+1 (three-value BVA). Because the "
  "values come from tables, they are ideal for **data-driven** Cypress tests.")
p("**Requirements.** CART-05: quantity is an integer from 1 to 10. REG-04: password 8-20 characters. DISC-02: SAVE10 "
  "needs a subtotal of at least $100.00 (smallest step one cent).")
figure(D / "06_boundary_value_analysis.png", "Boundary values for quantity, password length and discount threshold", 15.5)
qb, pb, db = fx("quantity-bva.json"), fx("password-bva.json"), fx("discount-bva.json")
rows = [["Test case", "Value", "Why this value", "Expected", "Run 3 (defect)", "Run 4 (fixed)"]]
for v in qb["values"]:
    tid = f"TC-CART-{v['id']}"
    rows.append([tid, f"qty {v['quantity']}", v["reason"], "accepted" if v["valid"] else "rejected",
                 state(defect_res, tid), state(fixed_res, tid)])
for v in pb["values"]:
    tid = f"TC-REG-PWD-{v['id']}"
    rows.append([tid, f"{v['length']} chars", v["reason"], "accepted" if v["valid"] else "rejected",
                 state(defect_res, tid), state(fixed_res, tid)])
for v in db["values"]:
    tid = f"TC-DISC-{v['id']}"
    rows.append([tid, f"${v['subtotal']:.2f}", v["reason"], "applied" if v["expectApplied"] else "not applied",
                 state(defect_res, tid), state(fixed_res, tid)])
table(rows, [3.3, 1.7, 6.0, 1.9, 1.7, 1.7], "BVA test design and results", 8.5)
p("Seed prices were chosen so that the discount boundary can be reached exactly: Speaker $99.99, Keyboard $100.00, "
  "Yoga Mat $50.00 + Desk Organizer $50.01. The quantity tests are generated from `fixtures/quantity-bva.json`:")
cart_lines = (ROOT / "MiniShop/cypress/e2e/04-cart-bva.cy.js").read_text(encoding="utf-8").split("\n")
code("\n".join(cart_lines[8:35]), 8)
p("**Coverage.** 100 % of the 15 identified boundary values were executed (6 quantity, 6 password, 3 discount), "
  "plus a boundary check in the API (TC-API-07) and an E2E journey buying exactly 10 items (TC-E2E-02). Quantity 10 is "
  "the value that detected the injected defect DEF-001 (chapter 17).")

# ================================================================== 13 DT
h1("Decision Table Testing")
p("**Theory.** When the outcome depends on a combination of conditions, a decision table lists every combination "
  "(rule) with its expected action. With n binary conditions there are 2^n rules; testing each rule once gives full "
  "rule coverage.")
p("**Requirement.** SAVE10 (DISC-01..04): 10 % discount only if the code is valid **and** the subtotal is at least "
  "$100.00; invalid codes are rejected with a message; orders below $100 do not receive the discount.")
figure(D / "07_decision_table.png", "Decision table for the SAVE10 discount", 15)
dt = fx("discount-decision-table.json")
rows = [["Rule", "C1 code valid", "C2 subtotal >= $100", "Input", "Expected action / message", "Test", "Actual"]]
for r in dt["rules"]:
    tid = f"TC-DISC-{r['rule']}"
    rows.append([r["rule"], "T" if r["c1ValidCode"] else "F", "T" if r["c2MinSubtotal"] else "F",
                 f"{r['code']}, ${r['subtotal']:.2f}",
                 (f"-${r['discount']:.2f}, total ${r['total']:.2f}" if r["expectApplied"] else "no discount") + f" - \"{r['message']}\"",
                 tid, state(fixed_res, tid)])
table(rows, [1.0, 1.5, 2.0, 2.4, 5.8, 2.2, 1.4], "Decision table rules, Cypress tests and results", 8.5)
p("The spec `05-discount-decision-table.cy.js` loops over the fixture rows, so the table in the document and the "
  "tests cannot drift apart. Eight more discount tests check the related rules: boundary values (D1-D3), repeated "
  "application (DISC-05), case-insensitive code, half-up rounding (DISC-06) and automatic removal when the subtotal "
  "drops below $100 (DISC-07). **Coverage: 4/4 rules executed and passed.**")

# ================================================================== 14 ST
h1("State Transition Testing")
p("**Theory.** A state transition model describes the states of an object, the events that move it between "
  "states and the resulting actions. Tests cover every valid transition (0-switch coverage) and attempt invalid "
  "transitions, which must be rejected.")
p("**Requirement.** CART-07 and CHK-01..06: the cart moves from Empty (S0) to Cart with products (S1), to Checkout "
  "(S2); invalid customer data leads to Validation error (S3); a valid order leads to Order confirmed (S4), after "
  "which the cart is empty again.")
figure(D / "04_state_transition_diagram.png", "State transition diagram of the cart and checkout", 16)
rows = [["Test case", "Path / event", "Input", "Expected", "Actual"]]
for k in [f"TC-ST-0{i}" for i in range(1, 8)]:
    rows.append([k, CASES[k]["steps"], CASES[k]["inputs"], CASES[k]["expected"], state(fixed_res, k)])
table(rows, [2.2, 4.0, 3.6, 5.2, 1.4], "State transition tests and results", 8.5)
p("**Coverage.** All 9 valid transitions T1-T9 of the diagram are exercised (TC-ST-01 walks S0-S1-S2-S3-S4-S0 "
  "including the validation error), and all 3 identified invalid transitions are attempted and blocked: opening "
  "checkout with an empty cart (TC-ST-05), posting an order with an empty cart directly through HTTP (TC-ST-06) and "
  "re-submitting after the confirmation (TC-ST-07).")

# ================================================================== 15 implementation
h1("Cypress Implementation")
p(f"The suite contains **{N} tests in 9 spec files**. Every test title starts with a test-case ID and a technique "
  "tag such as `[BVA]`, which links it to the workbook and lets our script compute statistics per technique.")
rows = [["Spec file", "Module", "Tests", "Main techniques / features"],
        ["01-registration.cy.js", "A. Registration", 18, "positive/negative, EP, BVA (password), validation"],
        ["02-login.cy.js", "B. Login", 6, "positive/negative, session, logout"],
        ["03-catalog.cy.js", "C. Catalog", 8, "search, filter, EP, cy.contains"],
        ["04-cart-bva.cy.js", "D. Cart", 15, "BVA (quantity), EP, totals"],
        ["05-discount-decision-table.cy.js", "E. Discount", 12, "decision table, BVA, rounding"],
        ["06-checkout.cy.js", "F. Checkout", 10, "EP of fields, summary, order, cart cleared"],
        ["07-state-transition.cy.js", "Cart/checkout states", 7, "state transition (valid + invalid)"],
        ["08-api.cy.js", "REST API", 8, "cy.request: status codes, JSON, validation"],
        ["09-e2e-journeys.cy.js", "E2E journeys", 5, "complete journeys, cy.intercept stub/spy"]]
table(rows, [5.2, 3.4, 1.3, 6.5], "Spec files", 9)
h2("15.1 Cypress features demonstrated")
table([["Feature", "Where it is used"],
       ["describe / it / context / beforeEach", "all specs; global beforeEach in support/e2e.js"],
       ["cy.visit, cy.get, cy.contains, .click, .type, .should", "all UI specs (cy.contains in catalog, cart, E2E)"],
       ["Assertions (Chai/jQuery)", "have.text, have.value, have.attr, have.length, be.visible, not.exist, contain, eq"],
       ["Fixtures", "10 JSON files; data-driven EP/BVA/decision-table tests"],
       ["Custom commands", "getByCy, resetDatabase, loginViaUi, loginByApi, addToCartByApi, fillRegistration, fillCheckout, setCartQuantity, moneyOf"],
       ["Test isolation", "testIsolation: true (fresh session per test) + database reset before each test"],
       ["Retry-ability", "no fixed waits; only cy.wait('@alias') on intercepted requests"],
       ["cy.request", "8 API tests and fast set-up (login, add to cart, reset)"],
       ["cy.intercept", "stubbed cart response, simulated HTTP 500, spy on the quantity update"],
       ["Screenshots / video", "screenshotOnRunFailure, video: true (MP4 per spec)"],
       ["Interactive runner / headless", "cypress open (open-cypress.bat) / cypress run (run-tests.bat)"],
       ["HTML report", "cypress-mochawesome-reporter + scripts/summarize-results.js"]],
      [5.6, 10.8], "Cypress features and where they appear")
h2("15.2 Custom commands and test isolation")
code(spec_excerpt("cypress/support/commands.js", 7, 29), 8)
code(spec_excerpt("cypress/support/e2e.js", 1, 9), 8)
h2("15.3 Network stubbing with cy.intercept")
e2e_lines = (ROOT / "MiniShop/cypress/e2e/09-e2e-journeys.cy.js").read_text(encoding="utf-8").split("\n")
s0 = next(i for i, l in enumerate(e2e_lines) if "TC-E2E-03" in l)
code("\n".join(e2e_lines[s0:s0 + 9]), 8)

# ================================================================== 16 results
h1("Test Execution Results")
p("All runs were executed headless in Chrome with `cypress run`. The figures below are read from the saved "
  "mochawesome JSON reports in `Testing/Test_Reports/` by `tools/build_markdown_reports.py`; nothing was typed by hand.")
rows = [["Run", "Description", "Total", "Passed", "Failed", "Skipped", "Pass rate", "Test time (s)"]]
for r in RUNS:
    rows.append([r["run"].split("_")[0], r["label"].split(" - ", 1)[1], r["total"], r["passed"], r["failed"],
                 r["skipped"], f"{100 * r['passed'] / r['total']:.1f} %", r["seconds"]])
table(rows, [1.2, 6.6, 1.2, 1.3, 1.3, 1.4, 1.6, 1.8], "Results of all runs", 8.5)
p("Test time is the sum of the test durations reported by Cypress (run 6: sum of per-spec wall times). A complete "
  "`cypress run` including browser start-up took about one minute. A seventh run on the final code through the "
  "`run-tests.bat` launch script also passed 89/89 (`Testing/Test_Reports/run7_launch_script_check`).")
figure(D / "charts" / "chart_runs.png", "Passed and failed tests per run", 14)
h2("16.1 Results per module")
mods = []
for t in CASES:
    m = MODULE[prefix(t)]
    if m not in mods:
        mods.append(m)
rows = [["Module", "Tests", "Passed", "Failed", "Pass rate"]]
for m in mods:
    ids = [t for t in CASES if MODULE[prefix(t)] == m]
    ok = sum(fixed_res[t]["state"] == "passed" for t in ids)
    rows.append([m, len(ids), ok, len(ids) - ok, f"{100 * ok / len(ids):.0f} %"])
table(rows, [6, 2, 2, 2, 2.4], "Results per module (run 4, final)", 9)
h2("16.2 Results per technique")
fam = {}
for t, meta in CASES.items():
    fam.setdefault(meta["technique"], []).append(t)
rows = [["Technique (tag)", "Tests", "Passed", "Failed"]]
for k, ids in sorted(fam.items(), key=lambda kv: -len(kv[1])):
    ok = sum(fixed_res[t]["state"] == "passed" for t in ids)
    rows.append([k, len(ids), ok, len(ids) - ok])
table(rows, [8, 2, 2, 2], "Results per technique (run 4, final)", 9)
figure(D / "charts" / "chart_techniques.png", "Number of tests per design technique", 13)
h2("16.3 Reading the HTML report")
p("The mochawesome report (`cypress/reports/html/index.html`, opened by `generate-report.bat`) lists every spec, "
  "test and duration; for a failed test it shows the assertion error, the code line, the screenshot and the video. "
  f"Figure {fig_no + 1} shows the report of the regression run.")
figure(S / "reports" / "html-report-regression-89-passed.png", "HTML report of the regression run (run 4)", 14)
h2("16.4 Coverage")
rmap = requirement_map()
p(f"**Requirements coverage (measured):** {NREQ}/{NREQ} requirements are traced to at least one test "
  f"(min {min(len(v) for v in rmap.values())}, max {max(len(v) for v in rmap.values())} tests per requirement) and "
  "all traced tests pass on the final code. **Technique coverage:** all identified partitions, 15/15 boundary "
  "values, 4/4 decision rules, 9/9 valid and 3/3 invalid transitions.")
p("**Source-code coverage was not measured.** Statement and branch coverage of the Java code would require "
  "instrumenting the running application (for example with the JaCoCo agent), which we did not do; therefore no "
  "code-coverage percentage is claimed. Requirements coverage (which requirements are tested) and source-code coverage "
  "(which statements/branches are executed) are different measures; the figures above are specification-based only. "
  f"The JUnit suite on main: {J_MAIN[0]} tests, {J_MAIN[1]} failures.")

# ================================================================== 17 failure demo
h1("Failure Demonstration and Defect Analysis")
p("The project description requires at least one failing test and an explanation of the defect it reveals. We "
  "injected a controlled, documented off-by-one defect on a separate Git branch, "
  "`demo/defect-quantity-boundary`, so that `main` always contains the correct code.")
code("""// QuantityPolicy.java                     main (correct)
public boolean isValid(int quantity) {
    return quantity >= MIN_QUANTITY && quantity <= MAX_QUANTITY;
}
// branch demo/defect-quantity-boundary  (defective - DEMO ONLY)
    return quantity >= MIN_QUANTITY && quantity <  MAX_QUANTITY;""")
h2("17.1 Execution on the defective build (run 3)")
p(f"The full suite on the defect branch: **{R3['passed']} passed, {R3['failed']} failed** of {R3['total']}. "
  "Exactly the tests that use the boundary value 10 failed; 9 and 11 still behaved correctly. The JUnit boundary "
  f"test failed too ({J_DEF[0]} run, {J_DEF[1]} failed).")
fails = [t for t in CASES if defect_res[t]["state"] == "failed"]
rows = [["Failed test", "Assertion error reported by Cypress"]] + [[t, defect_res[t]["error"][:230]] for t in fails]
table(rows, [3.4, 13], "Failed tests in run 3", 8.5)
figure(S / "failure_demo_DEF-001" / "TC-CART-BVA-Q5_failed.png",
       "Genuine Cypress failure screenshot: quantity 10 rejected (TC-CART-BVA-Q5, run 3)", 14)
p("**Reading the error.** The command log shows `PUT 400 /api/cart/items/1`: the server rejected the update. The "
  "assertion expected the message element to have `data-type=\"success\"` but it was `error`, and the page shows "
  "\"Quantity must be between 1 and 10.\" - a message that contradicts the requirement for the value 10.")
figure(S / "failure_demo_DEF-001" / "TC-E2E-02_failed.png",
       "Second failure: the E2E journey buying 10 items (TC-E2E-02, run 3)", 11.5)
h2("17.2 Root cause and defect report")
d = DEFECTS[0]
table([["Field", "DEF-001"], ["Title", d["title"]], ["Module / requirement", f"{d['module']} / {d['req']}"],
       ["Severity / priority", f"{d['severity']} / {d['priority']}"], ["Detected by", d["found_by"]],
       ["Steps to reproduce", d["steps"]], ["Expected", d["expected"]], ["Actual", d["actual"]],
       ["Root cause", d["root_cause"]], ["Fix and retest", d["fix"]], ["Status", d["status"]]],
      [3.6, 12.8], "Defect report DEF-001", 9)
p("Analysis path: only the upper boundary fails (9 passes, 11 is rejected as expected) -> the error comes from the "
  "server (HTTP 400) -> the rule that decides the range is `QuantityPolicy.isValid()` -> the comparison uses `<`. "
  "The fix is a single character: `<=`.")
h2("17.3 Genuine defects found by the first run")
p(f"The very first execution of the new suite (run 1) produced {R1['failed']} unplanned failures. We analysed each "
  "one; two were real defects in MiniShop and one was a test-design issue:")
rows = [["ID", "Title", "Root cause", "Fix"]] + [[x["id"], x["title"], x["root_cause"], x["fix"]] for x in DEFECTS[1:]]
table(rows, [2.4, 4.4, 5.0, 4.6], "Defects and issues found in run 1", 8.5)
figure(D / "08_defect_correction_workflow.png", "Failure demonstration and defect correction workflow", 16)

# ================================================================== 18 regression
h1("Regression Testing")
p("After restoring `<=` on `main`, the complete suite was executed again as a regression test - not only the "
  "failing test - to make sure the fix did not break anything else.")
rows = [["Module", "Tests", "Failed (defect, run 3)", "Passed (fixed, run 4)"]]
for m in mods:
    ids = [t for t in CASES if MODULE[prefix(t)] == m]
    rows.append([m, len(ids), sum(defect_res[t]["state"] == "failed" for t in ids),
                 sum(fixed_res[t]["state"] == "passed" for t in ids)])
rows.append(["Total", N, R3["failed"], R4["passed"]])
table(rows, [6, 2, 3.6, 3.6], "Before and after the defect correction", 9)
figure(D / "charts" / "chart_before_after.png", "Results per module before and after the fix", 15)
p(f"Run 4 passed **{R4['passed']}/{R4['total']}** and the JUnit suite {J_MAIN[0] - J_MAIN[1]}/{J_MAIN[0]}. To check "
  "stability and isolation, run 5 repeated the full suite (89/89) and run 6 executed every spec on its own in reverse "
  "order (89/89): no flaky or order-dependent test was observed in these repeated executions. This does not prove "
  "that the suite can never be flaky - only that no flakiness showed up.")

# ================================================================== 18b student verification
h1("Student Verification Runs (10 December 2026)")
p("The historical runs 1-7 above were executed on 8 December 2026 and are kept unchanged. On **10 December 2026** "
  "the team repeated the key steps independently on the same machine, after publishing the repository to GitHub "
  f"({REPO_URL}). These are separate, student-performed verification runs. Counts and durations are those reported by "
  "the students from the Cypress output; where a mochawesome report was saved, its counts were re-checked and match. "
  "Durations are the Cypress CLI figures; the saved reports measure wall-clock time and are therefore somewhat longer.")
table([["Run", "What was executed", "Branch", "Result", "Duration", "Evidence saved"]] +
      [[v["id"], v["what"], v["branch"], v["result"], v["duration"], v["evidence"]] for v in VERIFICATION],
      [1, 4.3, 2.6, 2.6, 1.6, 4.3], "Student-performed verification runs, 10 December 2026", 8)
p("**Missing evidence is not reconstructed.** V1 ran in interactive mode, which writes no report, and the report of V4 "
  "was overwritten by the following run (`trashAssetsBeforeRuns: true`), so both rely on the students' own observation. "
  "The failure screenshot of V3 was recovered from the screenshot embedded in the saved V3 HTML report.")
figure(ROOT / "Verified_Failing_Screenshots" / "TC-CART-BVA-Q5_failed_2026-12-10.png",
       "Verification run V3 on the defective branch: TC-CART-BVA-Q5 fails at quantity 10 (10 Dec 2026)", 15)
p("The verification confirms the historical result: the defect branch fails exactly at the upper boundary 10, the "
  "corrected `main` passes the boundary suite, and the full regression is green (89/89).")

# ================================================================== 19 strengths
h1("Strengths and Limitations")
table([["Strengths (observed in this project)", "Limitations"],
       ["Setup in minutes: one npm package with the runner included", "Tests only in JavaScript / TypeScript"],
       ["Automatic waiting and retry-ability: no flaky test observed in repeated runs", "One browser and one tab at a time; a second origin needs cy.origin"],
       ["Interactive runner with time-travel snapshots", "No Safari; WebKit support is experimental"],
       ["Screenshots, videos and reports built in", "Browser behaviour can mask server rules (DEF-003, TEST-ISSUE-01)"],
       ["cy.intercept and cy.request for network and API testing", "Not for load, security, native mobile or desktop testing"],
       ["Fixtures make EP/BVA/decision tables data-driven", "Parallel runs need Cypress Cloud (free Starter tier, paid tiers for scale) or a manual CI split"],
       ["Free and open source (MIT), large community and documentation", "Asynchronous command queue is unusual for beginners (no return values)"]],
      [8.2, 8.2], "Strengths and limitations of Cypress")
p("**When we would use Cypress:** web applications tested end-to-end by a team comfortable with JavaScript, when "
  "fast feedback and good debugging matter, and when API and network behaviour should be checked in the same suite. "
  "**When we would not:** native mobile or desktop applications, load testing (JMeter, k6), when Safari or "
  "multiple tabs are mandatory, or for unit testing Java code (JUnit).")

# ================================================================== 20 comparison
h1("Comparison with Selenium and Playwright", page_break=False)
table([["Criterion", "Cypress", "Selenium WebDriver", "Playwright"],
       ["Languages", "JavaScript, TypeScript", "Java, C#, Python, JavaScript, Ruby", "JS/TS, Python, Java, .NET"],
       ["Browsers", "Chrome family, Firefox; WebKit experimental", "all major browsers incl. Safari", "Chromium, Firefox, WebKit"],
       ["Architecture", "runs inside the browser + Node proxy", "W3C WebDriver protocol, remote control", "out-of-process control of browser engines"],
       ["Waiting", "automatic retry of queries and assertions", "explicit / implicit waits written by the tester", "auto-waiting on actions"],
       ["Tabs / origins", "one tab; cy.origin for other origins", "multiple windows and tabs", "multiple pages, contexts and origins"],
       ["Network control", "cy.intercept (spy / stub)", "limited (BiDi / proxy needed)", "route() (spy / stub)"],
       ["Parallel runs", "Cypress Cloud or manual CI split", "Selenium Grid", "built in (workers)"],
       ["Debugging", "interactive runner, time travel", "IDE debugger, logs", "trace viewer, inspector"],
       ["License", "MIT", "Apache 2.0", "Apache 2.0"],
       ["Best fit", "JS web teams, fast feedback", "large cross-browser / multi-language suites", "modern cross-browser E2E incl. WebKit"]],
      [2.8, 4.5, 4.6, 4.5], "Cypress compared with Selenium WebDriver and Playwright", 8.5)
p("For MiniShop, Cypress was a good choice: a single browser was enough, the interactive runner made test "
  "development fast, and `cy.request` plus `cy.intercept` covered the API and network cases. A Java-only team or a "
  "project that must test Safari would rather choose Selenium WebDriver or Playwright.")

# ================================================================== 21 conclusion
h1("Conclusion")
p(f"Cypress allowed us to test a realistic web application end to end with {N} automated tests that run in about "
  "one minute. The four course techniques mapped directly onto data-driven Cypress tests: the fixtures are the design "
  "tables. The boundary test for quantity 10 caught the injected off-by-one defect, the screenshot and assertion "
  "message pointed to the cause, and the regression run proved the fix. The first execution even revealed two real "
  "defects in our own application, showing the value of automated black-box testing.")
p("Answers to the six questions in one line each: (1) a free, open-source JavaScript tool for browser-based testing; "
  "(2) mainly system-level functional E2E testing (black-box in our project, but not limited to it), plus API tests; "
  "(3) it runs inside the browser with queued commands whose queries and assertions retry automatically, and built-in screenshots, videos and reports; (4) demonstrated on MiniShop "
  "including a failing test; (5) supports EP, BVA, decision tables and state transitions through data-driven tests; "
  "(6) excellent for JavaScript web teams, limited for non-browser, multi-tab and Safari scenarios.")

# ================================================================== 22 references
h1("References")
refs = [l.split(". ", 1)[1] for l in (ROOT / "References" / "References.md").read_text(encoding="utf-8").split("\n")
        if l[:1].isdigit() and ". " in l]
for i, r in enumerate(refs, 1):
    par = doc.add_paragraph()
    par.paragraph_format.left_indent = Cm(0.8)
    par.paragraph_format.first_line_indent = Cm(-0.8)
    par.paragraph_format.space_after = Pt(3)
    add_rich(par, f"[{i}] " + r.replace("*", ""), size=10)
p("Tools: Spring Boot, Thymeleaf, H2, JUnit 5, Maven Wrapper, Node.js, Cypress, cypress-mochawesome-reporter, "
  "start-server-and-test, draw.io, IntelliJ IDEA. AI assistance: Claude (Anthropic) - see the disclosure on page 2 "
  "and in the README.", size=10, italic=True)

# ================================================================== 23 Quick-Start Guide
h1("Quick-Start Guide: Your First Cypress Test")
p("This guide gets a classmate from zero to a first passing Cypress test and the full MiniShop demo in about 15 "
  "minutes on **Windows (PowerShell)**. The `.bat` launch scripts are Windows-only; on macOS/Linux run the "
  "underlying commands yourself (`./mvnw spring-boot:run`, `npx cypress open`).", italic=True)
doc.add_heading("Step 1 - Install the required software", 3)
table([["Software", "Get it from", "Check"],
       ["Node.js LTS (includes npm)", "https://nodejs.org", "node -v ; npm -v"],
       ["JDK 21 (for MiniShop)", "https://adoptium.net", "java -version"],
       ["Google Chrome and Git", "google.com/chrome, git-scm.com", "git --version"]], [5, 6.2, 5.2], None, 9)
doc.add_heading("Step 2 - Get the project and install Cypress", 3)
code(f"""git clone {REPO_URL}.git Cypress_SVV_Project
cd Cypress_SVV_Project\\MiniShop       # ALL Cypress commands run in this folder
npm ci                                 # exact versions from package-lock.json (Cypress 16.5.0)
npx cypress install                    # downloads the Cypress 16.5.0 binary if it is missing
npx cypress verify                     # checks that the binary starts""")
p("`.\\setup.bat` does the same and also builds the Java app (`mvnw.cmd clean package`). For a brand-new project of "
  "your own the only command needed is `npm install --save-dev cypress`.")
doc.add_heading("Step 3 - Start the application and keep it running", 3)
code(""".\\start-app.bat      # wait for "Started MiniShopApplication", then open http://localhost:8080""")
p("Leave this window open: the Spring Boot server must keep running on **localhost:8080** while Cypress runs. "
  "Use a **second** PowerShell window, again inside `MiniShop`, for the Cypress commands below.")
doc.add_heading("Step 4 - Write your first test", 3)
p("Create the file `MiniShop\\cypress\\e2e\\first.cy.js` with this content:")
code("""describe('My first Cypress test', () => {
  it('searches the catalog and adds a product to the cart', () => {
    cy.visit('/');                                       // baseUrl comes from cypress.config.js
    cy.get('[data-cy="search-input"]').type('keyboard'); // find the box, type into it
    cy.get('[data-cy="search-button"]').click();
    cy.get('[data-cy="product-card"]').should('have.length', 1);   // retried until true
    cy.contains('[data-cy="product-name"]', 'Mechanical Keyboard').should('be.visible');
    cy.get('[data-cy="add-to-cart"]').click();
    cy.get('[data-cy="cart-count"]').should('have.text', '1');
  });
});""")
p("Read it as a user story: open the page, type, click, then **assert** with `should`. There is no `wait`: each "
  "query (`cy.get`) and its `should` are retried together for up to 6 seconds until the page matches; the `click` "
  "actions are not retried. (The same test with our `getByCy` shortcut is `Deliverables/D2_Live_Demo/10-live-demo.cy.js`.) "
  "**Note:** `first.cy.js` matches the spec pattern, so a full run now has 90 tests instead of the original 89. Delete "
  "it (or keep it outside `cypress\\e2e`) before reproducing the 89-test results.")
doc.add_heading("Step 5 - Run it", 3)
table([["Mode", "Command (inside MiniShop)", "Use it for"],
       ["Interactive", "npx cypress open --e2e --browser chrome", "writing and debugging; pick first.cy.js"],
       ["Headless, one spec", "npx cypress run --browser chrome --spec cypress\\e2e\\first.cy.js", "quick check"],
       ["Headless, whole suite", "npx cypress run --browser chrome", "regression - the 89 original tests"],
       ["Scripts", ".\\open-cypress.bat, .\\run-tests.bat, .\\generate-report.bat", "same, plus statistics/report"]],
      [3.2, 8, 5.2], None, 8.5)
doc.add_heading("Step 6 - Understand the results", 3)
bullets([
    "**Green tick / red cross** per test. Exit code of `cypress run`: by default 0 if all pass, otherwise the number "
    "of failed tests (1 for errors such as no specs found); with `--posix-exit-codes` it is always 1 on failures.",
    "**Click a command** in the runner's command log to see the page at that moment (time travel).",
    "**Failure message** = what was expected vs what was found, e.g. *expected 'success' but the value was 'error'*.",
    "**Artifacts:** `cypress\\screenshots` (on failure), `cypress\\videos` (one MP4 per spec), `cypress\\reports\\html\\index.html`.",
    "**Act on it:** decide whether the application or the test is wrong, write a defect report, fix, and re-run everything.",
])
doc.add_heading("Step 6b - Make it fail once on purpose", 3)
p("The fastest way to learn to read Cypress results is to break your own test: change the last line to "
  "`should('have.text', '2')`, save, and watch the runner. After 6 seconds of retrying the test turns red with "
  "*expected <span.badge> to have text '2', but the text was '1'*. Click the red line: Cypress highlights the element "
  "and shows the page as it was. Change it back to `'1'` - the runner re-runs automatically and the test is green. "
  "Chapter 17 shows a real failure from our project in the same runner view.")
doc.add_heading("Step 6c - Make it data-driven (EP / BVA)", 3)
p("Put the test values in a fixture and loop over them - one `it` per value. This is how all our EP, BVA and "
  "decision-table tests are written:")
code("""// cypress/fixtures/search.json
[ { "term": "keyboard", "count": 1 }, { "term": "desk", "count": 2 }, { "term": "xyz", "count": 0 } ]

// cypress/e2e/search.cy.js
import cases from '../fixtures/search.json';
describe('Search (EP)', () => {
  cases.forEach(({ term, count }) => {
    it(`"${term}" returns ${count} product(s)`, () => {
      cy.visit(`/?q=${term}`);
      cy.get('[data-cy="product-card"]').should('have.length', count);
    });
  });
});""")
p("Tips: select elements by `data-cy` attributes, never by CSS classes; never use `cy.wait(5000)`; keep tests "
  "independent (each one sets up its own data, for example with `cy.request`). Both examples in this guide were executed "
  "against MiniShop and passed.", italic=True)
doc.add_heading("Step 7 - Common errors and solutions", 3)
table([["Error / symptom", "Solution"],
       ["cy.visit() failed trying to load http://localhost:8080", "Start the app first (start-app.bat) and wait until it is ready."],
       ["Timed out retrying after 6000ms: expected to find element", "Wrong selector or the page is different - check data-cy in the HTML; use the runner to inspect."],
       ["'mvnw.cmd' / 'java' is not recognized", "Install JDK 21, set JAVA_HOME, open a new terminal; run from the MiniShop folder."],
       ["No version of Cypress is installed / Cypress executable not found at ...\\Cypress\\Cache\\16.5.0", "Inside MiniShop: npx cypress install, then npx cypress verify (npm 11 may block the install script; keep the allowScripts entry in package.json)."],
       ["Cypress opens a new, empty project / asks to create cypress.config.js", "You started it in the parent folder. Close it, cd into MiniShop and run npx cypress open again; do not let it scaffold files in the parent."],
       ["Port 8080 already in use", "Close the other program, or change server.port and baseUrl together."],
       ["Test still passes/fails after git checkout", "The old build is still running - restart start-app.bat."],
       ["Unstable test / cy.wait(5000) in your code", "Remove fixed waits; assert on the result or wait for an intercepted alias."],
       ["Browser blocks invalid input before the server sees it", "Use novalidate on forms under test, or test the rule through cy.request."]],
      [7, 9.4], None, 8.5)
doc.add_heading("Step 8 - Useful links", 3)
bullets([
    "Cypress documentation: https://docs.cypress.io",
    "Writing your first E2E test: https://docs.cypress.io/app/end-to-end-testing/writing-your-first-end-to-end-test",
    "Best practices: https://docs.cypress.io/app/core-concepts/best-practices",
    "Retry-ability: https://docs.cypress.io/app/core-concepts/retry-ability",
    "cy.intercept: https://docs.cypress.io/api/commands/intercept  -  cy.request: https://docs.cypress.io/api/commands/request",
    f"Our repository: {REPO_URL} (README with full setup, demo and troubleshooting)",
])

path = OUT / "Cypress_Group2_Report.docx"
doc.save(path)
print("saved", path, "figures:", fig_no, "tables:", tab_no)

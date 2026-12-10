"""D1 presentation (PowerPoint) - covers the six questions of the project description.

Every number comes from the saved run reports (project_data.run_stats) or the test catalogue.
Output: Deliverables/D1_Presentation/Cypress_Group2_Presentation.pptx
"""
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

from project_data import REPO_URL, TEAM, VERIFICATION, run_stats
from testcase_catalog import CASES, REQUIREMENTS, ROOT

OUT = ROOT / "Deliverables" / "D1_Presentation"
OUT.mkdir(parents=True, exist_ok=True)
D = ROOT / "Diagrams"
S = ROOT / "Testing" / "Screenshots"

NAVY = RGBColor(0x14, 0x24, 0x3B)
TEAL = RGBColor(0x00, 0x8C, 0x8C)
LIGHT = RGBColor(0xF3, 0xF6, 0xF9)
GREY = RGBColor(0x5F, 0x6B, 0x7A)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
RED = RGBColor(0xC6, 0x28, 0x28)
GREEN = RGBColor(0x2E, 0x7D, 0x32)
CODEBG = RGBColor(0x1E, 0x1E, 0x2E)
CODEFG = RGBColor(0xE6, 0xE6, 0xE6)

RUNS = {r["run"]: r for r in run_stats()}
R1, R3, R4 = RUNS["run1_initial"], RUNS["run3_defect_branch"], RUNS["run4_regression_after_fix"]
N = len(CASES)
assert N == R4["total"], "catalogue and run report disagree"

MEMBERS = [m[0] if isinstance(m, (tuple, list)) else m["name"] for m in TEAM]
BARAA, FATMA, MOSTAFA, YOUSSEF = MEMBERS

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]
W, H = prs.slide_width, prs.slide_height
slide_no = 0


def text(slide, x, y, w, h, content, size=18, bold=False, color=NAVY, align=PP_ALIGN.LEFT, font="Segoe UI",
         anchor=MSO_ANCHOR.TOP):
    box = slide.shapes.add_textbox(x, y, w, h)
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    lines = content if isinstance(content, list) else [content]
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run()
        r.text = line
        r.font.size, r.font.bold, r.font.color.rgb, r.font.name = Pt(size), bold, color, font
    return box


def bullets(slide, x, y, w, h, items, size=18):
    box = slide.shapes.add_textbox(x, y, w, h)
    tf = box.text_frame
    tf.word_wrap = True
    first = True
    for item in items:
        level = 1 if item.startswith("  ") else 0
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(6)
        label = item.strip()
        bold_part, _, rest = label.partition("**")[2].partition("**") if label.startswith("**") else ("", "", label)
        r0 = p.add_run()
        r0.text = ("    - " if level else "▪ ")
        r0.font.size, r0.font.color.rgb = Pt(size - 2 * level), TEAL
        if bold_part:
            r1 = p.add_run()
            r1.text = bold_part
            r1.font.bold, r1.font.size, r1.font.color.rgb, r1.font.name = True, Pt(size - 2 * level), NAVY, "Segoe UI"
        r2 = p.add_run()
        r2.text = rest
        r2.font.size, r2.font.color.rgb, r2.font.name = Pt(size - 2 * level), NAVY, "Segoe UI"
    return box


def picture(slide, path, x, y, w, h, border=True):
    iw, ih = Image.open(path).size
    scale = min(w / iw, h / ih)
    pw, ph = int(iw * scale), int(ih * scale)
    px, py = x + (w - pw) // 2, y + (h - ph) // 2
    pic = slide.shapes.add_picture(str(path), px, py, pw, ph)
    if border:
        pic.line.color.rgb = RGBColor(0xC8, 0xD0, 0xDA)
        pic.line.width = Pt(0.75)
    return pic


def code(slide, x, y, w, h, src, size=12):
    shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    shp.adjustments[0] = 0.03
    shp.fill.solid()
    shp.fill.fore_color.rgb = CODEBG
    shp.line.fill.background()
    tf = shp.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = tf.margin_right = Inches(0.2)
    tf.margin_top = Inches(0.12)
    for i, line in enumerate(src.strip("\n").split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        r = p.add_run()
        r.text = line if line else " "
        r.font.name, r.font.size = "Consolas", Pt(size)
        r.font.color.rgb = RGBColor(0x8B, 0xC3, 0x4A) if line.strip().startswith(("//", "#")) else CODEFG


def table(slide, x, y, w, rows, col_w=None, size=13, row_h=0.38, header_fill=NAVY):
    nr, nc = len(rows), len(rows[0])
    shp = slide.shapes.add_table(nr, nc, x, y, w, Inches(row_h * nr))
    tbl = shp.table
    if col_w:
        for i, cw in enumerate(col_w):
            tbl.columns[i].width = Inches(cw)
    for r, row in enumerate(rows):
        for c, val in enumerate(row):
            cell = tbl.cell(r, c)
            cell.text = str(val)
            cell.margin_left = cell.margin_right = Inches(0.06)
            cell.margin_top = cell.margin_bottom = Inches(0.03)
            para = cell.text_frame.paragraphs[0]
            para.runs[0].font.size = Pt(size)
            para.runs[0].font.name = "Segoe UI"
            if r == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = header_fill
                para.runs[0].font.bold = True
                para.runs[0].font.color.rgb = WHITE
            else:
                cell.fill.solid()
                cell.fill.fore_color.rgb = LIGHT if r % 2 else WHITE
                para.runs[0].font.color.rgb = NAVY
    return tbl


def new_slide(title, question=None, speaker=None, notes=""):
    global slide_no
    slide_no += 1
    s = prs.slides.add_slide(BLANK)
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, W, Inches(1.05))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()
    acc = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(1.05), W, Inches(0.06))
    acc.fill.solid()
    acc.fill.fore_color.rgb = TEAL
    acc.line.fill.background()
    text(s, Inches(0.5), Inches(0.12), Inches(10.3), Inches(0.85), title, 28, True, WHITE, anchor=MSO_ANCHOR.MIDDLE)
    if question:
        text(s, Inches(10.4), Inches(0.12), Inches(2.6), Inches(0.45), question, 13, True, RGBColor(0x7F, 0xD8, 0xD8),
             PP_ALIGN.RIGHT)
    if speaker:
        text(s, Inches(10.4), Inches(0.52), Inches(2.6), Inches(0.4), f"Speaker: {speaker}", 12, False, WHITE,
             PP_ALIGN.RIGHT)
    text(s, Inches(0.5), Inches(7.05), Inches(9), Inches(0.35), "Group 2 - Cypress - SVV 12th Project", 10, False, GREY)
    text(s, Inches(12.2), Inches(7.05), Inches(0.7), Inches(0.35), str(slide_no), 10, False, GREY, PP_ALIGN.RIGHT)
    s.notes_slide.notes_text_frame.text = (f"[{speaker}] " if speaker else "") + notes.strip()
    return s


def section(title, subtitle, speaker, notes):
    global slide_no
    slide_no += 1
    s = prs.slides.add_slide(BLANK)
    bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, W, H)
    bg.fill.solid()
    bg.fill.fore_color.rgb = NAVY
    bg.line.fill.background()
    band = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(3.55), Inches(1.2), Inches(0.08))
    band.fill.solid()
    band.fill.fore_color.rgb = TEAL
    band.line.fill.background()
    text(s, Inches(0.8), Inches(2.1), Inches(11.5), Inches(1.3), title, 44, True, WHITE)
    text(s, Inches(0.8), Inches(3.8), Inches(11.5), Inches(1.0), subtitle, 22, False, RGBColor(0xC9, 0xD6, 0xE3))
    text(s, Inches(0.8), Inches(5.6), Inches(11.5), Inches(0.5), f"Presented by {speaker}", 16, False,
         RGBColor(0x7F, 0xD8, 0xD8))
    s.notes_slide.notes_text_frame.text = f"[{speaker}] " + notes.strip()


# ---------------------------------------------------------------- 1. Title
slide_no += 1
s = prs.slides.add_slide(BLANK)
bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, W, H)
bg.fill.solid()
bg.fill.fore_color.rgb = NAVY
bg.line.fill.background()
text(s, Inches(0.8), Inches(0.9), Inches(11), Inches(0.5), "Software Verification and Validation - 12th Project: Learn & Demo a Testing Tool",
     16, False, RGBColor(0x7F, 0xD8, 0xD8))
text(s, Inches(0.8), Inches(1.5), Inches(11.5), Inches(1.4), "Cypress", 66, True, WHITE)
text(s, Inches(0.8), Inches(2.8), Inches(11.5), Inches(1.0),
     "End-to-end testing of a real web shop (MiniShop) with EP, BVA, decision tables and state transitions", 22, False,
     RGBColor(0xC9, 0xD6, 0xE3))
rows = [["Group 2", "Student ID"]] + [[m[0], m[1]] if isinstance(m, (tuple, list)) else [m["name"], m["id"]] for m in TEAM]
table(s, Inches(0.8), Inches(4.3), Inches(5.5), rows, [3.5, 2.0], 15, 0.42, TEAL)
s.notes_slide.notes_text_frame.text = (
    f"[{BARAA}] Good morning. We are Group 2 and our tool is Cypress. We learned it, built our own small web shop "
    "called MiniShop as the system under test, and tested it with 89 automated Cypress tests. "
    "We will answer the six questions of the project: what Cypress is, where it fits, how it works, a live demo "
    "with a real failing test, the link to the course techniques, and how good the tool is. Every member presents one part.")

# ---------------------------------------------------------------- 2. Agenda
s = new_slide("Agenda - the six questions", None, BARAA, "Walk through the agenda and who presents which part. "
              "Mention that all numbers on the slides come from real runs on our laptop.")
rows = [["#", "Question", "Slides", "Speaker"],
        ["1", "What is it? Purpose, license, platforms, users", "3-4", FATMA],
        ["2", "Where does it fit? Level, type, black/white box", "5", FATMA],
        ["3", "How does it work? Architecture, install, commands, reports", "6-12", f"{BARAA} / {MOSTAFA} / {YOUSSEF}"],
        ["4", "Show it working: MiniShop, live demo, failing test, results", "13-16, 22-27", f"{FATMA} / {MOSTAFA} / {BARAA} / {YOUSSEF}"],
        ["5", "Link to the course: EP, BVA, decision table, state transition", "17-21", "EP Fatma, BVA Baraa, DT Mostafa, ST Youssef"],
        ["6", "How good is it? Strengths, limits, alternatives", "28-31", f"{MOSTAFA} / {YOUSSEF}"]]
table(s, Inches(0.6), Inches(1.5), Inches(12.1), rows, [0.5, 5.9, 1.6, 4.1], 15, 0.6)
text(s, Inches(0.6), Inches(6.1), Inches(12), Inches(0.6),
     "The split of topics is our proposed presentation plan; everyone answers questions on any part.", 13, False, GREY)

# ---------------------------------------------------------------- Q1
section("1. What is Cypress?", "Purpose, license, supported languages and platforms, who uses it", FATMA,
        "Question one: what is the tool.")
s = new_slide("What is Cypress?", "Question 1", FATMA, """
Cypress is a front-end test automation tool for anything that runs in a browser. Its key idea: it runs inside the
browser, in the same run loop as the application, so it sees the DOM and the network directly and can wait for
elements automatically. The Cypress App - the test runner we use - is open source under the MIT license and free.
Cypress Cloud (recording, parallelisation, analytics) is a separate hosted service with a free Starter tier and paid
tiers; we did not need it.
Tests are written in JavaScript or TypeScript with Mocha's describe/it and Chai assertions. It runs on Windows, macOS
and Linux and drives Chrome-family browsers (Chrome, Edge, Electron), Firefox, and experimentally WebKit.
Users are front-end developers and QA engineers in web teams; it is one of the most downloaded test tools on npm.
""")
bullets(s, Inches(0.6), Inches(1.45), Inches(7.4), Inches(5.4), [
    "**Purpose: **automated testing of web applications in a real browser - end-to-end, component and API tests",
    "**License: **Cypress App is open source (MIT) and free; Cypress Cloud is optional, with free and paid tiers",
    "**Language: **tests in JavaScript / TypeScript (Mocha describe / it, Chai assertions), runs on Node.js",
    "**Platforms: **Windows, macOS, Linux",
    "**Browsers: **Chrome, Edge, Electron, Firefox; WebKit experimental",
    "**SUT can be written in anything **that serves a web page or an HTTP API - ours is Java / Spring Boot",
    "**Who uses it: **front-end developers and QA engineers in web teams, often in CI pipelines",
    "**We used: **Cypress 16.5.0, Node 24, Chrome, Windows 11",
], 17)
picture(s, S / "app" / "01-catalog.png", Inches(8.3), Inches(1.6), Inches(4.6), Inches(3.2))
text(s, Inches(8.3), Inches(4.9), Inches(4.6), Inches(0.6), "Our SUT MiniShop - the application Cypress drives", 12,
     False, GREY, PP_ALIGN.CENTER)

# ---------------------------------------------------------------- Q2
s = new_slide("Where does Cypress fit?", "Question 2", FATMA, """
Cypress is mainly a system-level E2E tool: it drives the complete application through the browser, like a user. It can
also automate acceptance criteria, but acceptance testing means users or the customer decide whether the system meets
their needs - our journeys are acceptance-style system tests written by the team. With cy.request it also tests the HTTP API (integration / system level), and Cypress component testing
mounts single React/Vue/Angular components, which is closer to unit or integration testing - we did not use that because
our UI is server-rendered Thymeleaf. The test type is functional; it is not a performance or security tool.
In our project Cypress is used black-box: our tests only know the requirements, the pages and the API. But the tool is
not restricted to black-box - it can spy on the app window, stub functions and collect code coverage. Likewise JUnit is a
framework, not a technique: a JUnit test is white-box only if its cases come from the code structure. Our 17 JUnit tests
are unit tests on QuantityPolicy and DiscountService.
""")
rows = [["Dimension", "Cypress", "In our project"],
        ["Test level", "System (E2E); API/integration; component; can automate acceptance criteria", "System tests through UI and REST API"],
        ["Test type", "Functional, regression, UI, API, network behaviour", "Functional + regression (89 tests)"],
        ["Not suited for", "Load / performance, security scanning, native mobile apps", "-"],
        ["Box", "Mostly black-box; not restricted to it (spies, stubs, coverage)", "Black-box E2E; 17 JUnit unit tests"],
        ["Who writes tests", "Developers and testers (JavaScript)", "Our group"]]
table(s, Inches(0.6), Inches(1.5), Inches(12.1), rows, [2.3, 5.4, 4.4], 15, 0.62)
text(s, Inches(0.6), Inches(5.8), Inches(12), Inches(0.9),
     "Test pyramid: Cypress covers the top (E2E / system). Unit tests (JUnit) cover the base.", 17, True, TEAL)

# ---------------------------------------------------------------- Q3
section("3. How does Cypress work?", "Architecture, installation, core concepts, writing - running - reporting", BARAA,
        "Question three: how the tool works.")
s = new_slide("Architecture", "Question 3", BARAA, """
Cypress has two parts. A Node.js process (the server) starts the browser, serves the test files, proxies every HTTP
request - this is how cy.intercept can spy on or stub the network - and writes screenshots, videos and reports.
Inside the browser, the test code runs in one iframe and the application in another, in the same run loop. So Cypress
can read the DOM directly, wait automatically and take a snapshot for every command (time travel).
Our MiniShop is a separate Spring Boot process on port 8080; Cypress only talks to it over HTTP like a real browser.
""")
picture(s, D / "02_cypress_architecture.png", Inches(0.5), Inches(1.35), Inches(12.3), Inches(5.6))

s = new_slide("Installation and setup", "Question 3", BARAA, """
Cypress is an npm package. One npm install downloads the test runner binary. With npm 11 install scripts are blocked,
so we allowed Cypress's own post-install script in package.json. npx cypress open creates the folder structure on the first
start. The configuration lives in cypress.config.js: baseUrl, viewport, video, screenshots, reporter.
In our repository setup.bat does all of this: build the Java app, npm ci, cypress verify.
""")
code(s, Inches(0.6), Inches(1.45), Inches(5.8), Inches(2.9), """# 1. Prerequisite: Node.js (LTS)
node -v

# 2. Install Cypress as a dev dependency
npm install --save-dev cypress

# 3. First start: creates cypress/ + config
npx cypress open

# 4. Headless run (CI)
npx cypress run --browser chrome""", 14)
code(s, Inches(6.7), Inches(1.45), Inches(6.0), Inches(4.0), """// cypress.config.js (excerpt of ours)
module.exports = defineConfig({
  reporter: 'cypress-mochawesome-reporter',
  video: true,
  screenshotOnRunFailure: true,
  e2e: {
    baseUrl: 'http://localhost:8080',
    viewportWidth: 1280, viewportHeight: 800,
    defaultCommandTimeout: 6000,
    testIsolation: true,
  },
});""", 13)
bullets(s, Inches(0.6), Inches(4.6), Inches(5.8), Inches(2.3), [
    "cypress/e2e - specs (*.cy.js)",
    "cypress/fixtures - test data (JSON)",
    "cypress/support - custom commands, hooks",
    "Our shortcut: setup.bat, start-app.bat, open-cypress.bat, run-tests.bat",
], 15)

s = new_slide("Core concepts", "Question 3", MOSTAFA, """
Five ideas explain how Cypress behaves. Commands are queued and run asynchronously, so we chain them instead of using
return values. Queries like cy.get and the assertions linked to them retry together until they pass or time
out (default 4 seconds, we use 6) - this is why we never write fixed waits. Actions like click run once after waiting until
the element is actionable, and assertions on cy.request run once on the response - the request is not repeated. Test isolation: before each test Cypress clears cookies and storage, and our global
beforeEach resets the database. Selectors: we use data-cy attributes only, which do not change when CSS changes.
And the network layer: cy.request sends HTTP calls directly, cy.intercept spies on or stubs browser requests.
""")
rows = [["Concept", "Meaning", "How we use it"],
        ["Command chain", "cy.get().type().should() are queued and run in order", "every test"],
        ["Retry-ability", "queries + linked assertions retry (6 s); actions and cy.request assertions do not", "no cy.wait(ms) anywhere"],
        ["Test isolation", "clean browser state per test", "+ POST /api/test/reset in beforeEach"],
        ["Selectors", "stable data-cy attributes", "cy.getByCy('cart-total')"],
        ["Fixtures", "external JSON test data", "EP / BVA / decision-table tables"],
        ["Custom commands", "reusable steps", "loginByApi, addToCartByApi, setCartQuantity"],
        ["cy.request", "HTTP call without the UI", "fast set-up + 8 API tests"],
        ["cy.intercept", "spy on / stub network traffic", "stubbed cart, simulated 500 error"]]
table(s, Inches(0.6), Inches(1.45), Inches(12.1), rows, [2.3, 5.2, 4.6], 15, 0.58)

s = new_slide("Commands and assertions", "Question 3", MOSTAFA, """
These are the commands we actually use in the suite. Queries like get and contains find elements, actions like click and
type interact, and should is the assertion - Chai and jQuery matchers such as have.text, have.value, be.visible, have.length.
Cypress retries the query and the assertion together until they pass, up to the timeout. cy.wait is only used with an alias
of an intercepted request, never with a number of milliseconds.
""")
rows = [["Command", "What it does", "Example from our suite"],
        ["cy.visit(url)", "open a page (baseUrl + path)", "cy.visit('/cart')"],
        ["cy.get(sel) / cy.getByCy", "query elements (retried)", "cy.getByCy('cart-total')"],
        ["cy.contains(sel, text)", "find an element by its text", "cy.contains('[data-cy=\"product-card\"]', name)"],
        [".type() / .click()", "user actions", "cy.getByCy('discount-input').type('SAVE10')"],
        [".should(chainer, value)", "assertion, retried until true", ".should('have.text', '$134.10')"],
        ["cy.fixture / import json", "load test data", "quantity-bva.json, users.json"],
        ["cy.request(method, url)", "HTTP call to the API", "cy.request('POST', '/api/test/reset')"],
        ["cy.intercept + cy.wait('@a')", "spy on / stub a request, wait for it", "cy.intercept('GET', '/api/cart', {fixture})"],
        ["Cypress.Commands.add", "custom command", "loginByApi, setCartQuantity"]]
table(s, Inches(0.5), Inches(1.45), Inches(12.3), rows, [3.2, 3.9, 5.2], 14, 0.5)
text(s, Inches(0.5), Inches(6.5), Inches(12.3), Inches(0.5),
     "Assertions used: have.text, have.value, have.attr, have.length, be.visible, not.exist, contain, eq - all retried automatically.",
     14, True, TEAL)

s = new_slide("Writing a test - data-driven BVA", "Question 3", MOSTAFA, """
This is real code from our suite. The fixture holds the six boundary values; forEach generates one it() per value.
Each test sets the quantity with a custom command and then asserts the message, the input value and the line total.
Notice there is no wait: should() retries until the page shows the result.
""")
code(s, Inches(0.5), Inches(1.4), Inches(7.7), Inches(5.5), """import quantityBva from '../fixtures/quantity-bva.json';

describe('Shopping cart', () => {
  beforeEach(() => {
    cy.addToCartByApi(mouse.id, 1);   // precondition via API
    cy.visit('/cart');
  });

  quantityBva.values.forEach(({ id, quantity, valid }) => {
    it(`TC-CART-${id} [BVA] quantity ${quantity}`, () => {
      cy.setCartQuantity(mouse.id, quantity);
      if (valid) {
        cy.getByCy('cart-message')
          .should('have.attr', 'data-type', 'success');
        cy.getByCy('cart-qty')
          .should('have.value', String(quantity));
      } else {
        cy.getByCy('cart-message')
          .should('have.text', 'Quantity must be between 1 and 10.');
      }
    });
  });
});""", 12)
code(s, Inches(8.4), Inches(1.4), Inches(4.4), Inches(3.3), """// fixtures/quantity-bva.json
{ "values": [
  {"id":"BVA-Q1","quantity":0, "valid":false},
  {"id":"BVA-Q2","quantity":1, "valid":true},
  {"id":"BVA-Q3","quantity":2, "valid":true},
  {"id":"BVA-Q4","quantity":9, "valid":true},
  {"id":"BVA-Q5","quantity":10,"valid":true},
  {"id":"BVA-Q6","quantity":11,"valid":false}
]}""", 11)
text(s, Inches(8.4), Inches(4.9), Inches(4.4), Inches(1.8),
     ["describe / it / beforeEach - Mocha", "should(...) - Chai assertion, retried", "cy.getByCy - our custom command",
      "Shortened excerpt of cypress/e2e/04-cart-bva.cy.js"], 13, False, GREY)

s = new_slide("Running and reading the results", "Question 3", YOUSSEF, """
Two ways to run. cypress open starts the interactive Test Runner: the command log on the left, the application on the
right, and we can click any command to see the page as it was at that moment. cypress run runs headless, for example
in CI, and produces the console summary, screenshots on failure, a video per spec and our HTML report.
This screenshot was taken automatically by Cypress during our failure demo: the red assertion tells us expected
'success' but got 'error' - for quantity 10.
""")
picture(s, S / "failure_demo_DEF-001" / "TC-CART-BVA-Q5_failed.png", Inches(0.5), Inches(1.4), Inches(7.6), Inches(4.6))
text(s, Inches(0.5), Inches(6.1), Inches(7.6), Inches(0.5), "Runner screenshot saved automatically by Cypress on failure (run 3)",
     12, False, GREY, PP_ALIGN.CENTER)
bullets(s, Inches(8.4), Inches(1.5), Inches(4.5), Inches(5.3), [
    "**cypress open: **interactive runner, time-travel snapshots, live reload",
    "**cypress run: **headless, CI; default exit code = number of failed tests, --posix-exit-codes gives 1",
    "**Artifacts: **screenshot on failure, MP4 video per spec",
    "**Report: **mochawesome HTML + our statistics script (per module, per technique)",
], 16)

# ---------------------------------------------------------------- Q4 part 1
section("4. Show it working", "MiniShop - a small but realistic system under test", FATMA,
        "Question four: the system under test and the live demo.")
s = new_slide("System under test: MiniShop", "Question 4", FATMA, f"""
We wrote MiniShop ourselves so that it has real business rules worth testing. It is a Spring Boot 4 application on
Java 21 with Thymeleaf pages, a REST API and an in-memory H2 database that is seeded with the same 14 products every time.
All rules are in Java services: registration validation, login and session, catalog search and filter, cart with quantity
1 to 10, the SAVE10 discount (10 percent from 100 dollars) and checkout with field validation. We wrote
{len(REQUIREMENTS)} requirements. A test-support endpoint resets the database before every test.
""")
picture(s, D / "01_application_architecture.png", Inches(0.4), Inches(1.35), Inches(7.6), Inches(5.6))
bullets(s, Inches(8.2), Inches(1.5), Inches(4.8), Inches(5.4), [
    f"**{len(REQUIREMENTS)} requirements **in 6 modules",
    "Registration, login / session, catalog (search + filter)",
    "Cart: quantity must be 1-10",
    "SAVE10: 10 % off if subtotal >= $100.00",
    "Checkout: validation, summary, order number, cart cleared",
    "Rules in Java services, not in the browser",
    "Deterministic seed data; reset endpoint for tests",
], 16)

s = new_slide("Our Cypress test suite", "Question 4", MOSTAFA, f"""
The suite has {N} tests in nine spec files, one per module plus state transitions, API tests and end-to-end journeys.
The chart shows the tests per design technique. Every test title has an ID and a technique tag, which lets our script
compute statistics per technique. The full list with expected and actual results is in the Excel workbook.
""")
rows = [["Spec", "Tests"], ["01 registration", 18], ["02 login", 6], ["03 catalog", 8], ["04 cart (BVA)", 15],
        ["05 discount (decision table)", 12], ["06 checkout", 10], ["07 state transition", 7], ["08 API (cy.request)", 8],
        ["09 E2E journeys + cy.intercept", 5], ["Total", N]]
table(s, Inches(0.5), Inches(1.4), Inches(4.6), rows, [3.4, 1.2], 14, 0.45)
picture(s, D / "charts" / "chart_techniques.png", Inches(5.3), Inches(1.4), Inches(7.6), Inches(5.4), False)

s = new_slide("Live demo plan", "Question 4", BARAA, """
Switch to IntelliJ now. Follow Deliverables/D2_Live_Demo/Live_Demo_Script.md. If the live demo fails, use the backup
video and the saved HTML reports. Keep the demo to about ten minutes.
""")
rows = [["Step", "What we show", "Tool / command"],
        ["1", "Start MiniShop from IntelliJ", "run config 1 / start-app.bat"],
        ["2", "Tour of the app: search, cart, SAVE10", "browser"],
        ["3", "Config + custom commands", "cypress.config.js, commands.js"],
        ["4", "Interactive runner, time travel, BVA spec", "open-cypress.bat"],
        ["5", "Inject defect: git checkout demo branch", "QuantityPolicy.java  '<'"],
        ["6", "Failing test + screenshot", "run-tests.bat 04-cart-bva"],
        ["7", "Fix on main + full regression", "run-tests.bat"],
        ["8", "Read the HTML report", "generate-report.bat"]]
table(s, Inches(0.6), Inches(1.45), Inches(12.1), rows, [0.8, 6.0, 5.3], 16, 0.55)

# ---------------------------------------------------------------- Q5
section("5. Link to the course", "Equivalence partitioning, boundary values, decision table, state transition", "Fatma, Baraa, Mostafa and Youssef",
        "Question five: how Cypress supports the techniques we studied.")
s = new_slide("Equivalence Partitioning", "Question 5", FATMA, """
EP divides the input domain into classes that the system should treat the same way, and we test one representative per class.
Example: password length - valid 8 to 20, invalid below 8 and above 20; e-mail - valid format, missing at-sign,
double at-sign, missing domain. In Cypress the classes are rows in a fixture, so one loop creates one test per class.
One lesson: our first representative 'user name@example.com' never reached the server because Chrome removes the space in an
email field - the test failed for a test-design reason, which we documented as TEST-ISSUE-01 and replaced the value.
""")
picture(s, D / "05_equivalence_partitioning.png", Inches(0.4), Inches(1.35), Inches(12.5), Inches(5.6))

s = new_slide("Boundary Value Analysis", "Question 5", BARAA, """
BVA tests at the edges, because off-by-one mistakes hide there. For the quantity rule 1 to 10 we test 0, 1, 2, 9, 10 and 11.
For the password 7, 8, 9, 19, 20, 21 characters. For the discount threshold 99.99, 100.00 and 100.01 dollars - our seed
prices were chosen so these subtotals can be reached exactly. Quantity 10 is exactly the value that catches the defect we
show in the demo.
""")
picture(s, D / "06_boundary_value_analysis.png", Inches(0.4), Inches(1.35), Inches(8.0), Inches(5.6))
rows = [["Rule", "Boundary values tested"], ["Quantity 1-10", "0, 1, 2, 9, 10, 11"], ["Password 8-20", "7, 8, 9, 19, 20, 21"],
        ["SAVE10 >= $100", "99.99, 100.00, 100.01"]]
table(s, Inches(8.6), Inches(1.6), Inches(4.3), rows, [1.8, 2.5], 14, 0.55)
text(s, Inches(8.6), Inches(4.2), Inches(4.3), Inches(2), "All identified boundary values executed (18 tests incl. one API and one E2E test).",
     14, False, GREY)

s = new_slide("Decision Table - SAVE10 discount", "Question 5", MOSTAFA, """
Two conditions decide the discount: is the code valid, and is the subtotal at least 100 dollars. Two conditions give four
rules. Only R1 - valid code and enough subtotal - applies 10 percent. The fixture has one row per rule with the expected
message and totals, and the spec loops over it: four rules, four tests, all passing.
""")
picture(s, D / "07_decision_table.png", Inches(0.4), Inches(1.35), Inches(7.4), Inches(5.6))
rows = [["Rule", "Code", "Subtotal", "Expected"], ["R1", "SAVE10", "$149.00", "-$14.90, total $134.10"],
        ["R2", "SAVE10", "$50.00", "'requires ... $100.00'"], ["R3", "SAVE20", "$149.00", "'Invalid discount code.'"],
        ["R4", "SAVE20", "$50.00", "'Invalid discount code.'"]]
table(s, Inches(8.0), Inches(1.6), Inches(4.9), rows, [0.6, 1.0, 1.0, 2.3], 12, 0.55)

s = new_slide("State Transition - cart and checkout", "Question 5", YOUSSEF, """
The cart has states: empty, active, discounted, checkout and ordered. Valid transitions are adding, removing, applying
the code, starting checkout and placing the order. The seven ST tests walk all valid transitions, and also try invalid
ones - for example opening checkout with an empty cart must redirect back to the cart. After an order the cart is empty again.
""")
picture(s, D / "04_state_transition_diagram.png", Inches(0.4), Inches(1.35), Inches(12.5), Inches(5.6))

# ---------------------------------------------------------------- Q4 part 2 - failure
section("Showing a failure", "An off-by-one defect, caught by a boundary test", BARAA,
        "Back to question four: the failing test, what it reveals and how we act on it.")
s = new_slide("The injected defect (DEF-001)", "Question 4", BARAA, f"""
On a separate branch, demo/defect-quantity-boundary, we changed one character: less-than-or-equal became less-than.
Now 10 is rejected although the requirement says 1 to 10. The full suite on that branch: {R3['passed']} passed and
{R3['failed']} failed - the BVA test for quantity 10 and the end-to-end journey that buys 10 items. All other tests,
including 9 and 11, still pass - only the exact boundary reveals the defect. Our JUnit boundary test failed too.
""")
code(s, Inches(0.5), Inches(1.5), Inches(6.7), Inches(1.55), """// QuantityPolicy.java
public boolean isValid(int quantity) {
-  return quantity >= MIN_QUANTITY && quantity <= MAX_QUANTITY;
+  return quantity >= MIN_QUANTITY && quantity <  MAX_QUANTITY;
}   // branch demo/defect-quantity-boundary""", 11)
rows = [["Run 3 - defect branch", "Result"], ["Total", R3["total"]], ["Passed", R3["passed"]], ["Failed", R3["failed"]],
        ["Failed tests", "TC-CART-BVA-Q5, TC-E2E-02"]]
table(s, Inches(0.5), Inches(3.5), Inches(6.7), rows, [2.9, 3.8], 15, 0.5)
picture(s, S / "failure_demo_DEF-001" / "TC-E2E-02_failed.png", Inches(7.4), Inches(1.5), Inches(5.5), Inches(4.5))
text(s, Inches(7.4), Inches(6.1), Inches(5.5), Inches(0.5), "TC-E2E-02: expected 10 items in the cart badge, got 0", 12,
     False, GREY, PP_ALIGN.CENTER)

s = new_slide("Reading the report and acting on it", "Question 4", BARAA, """
How we read the result: the report says which test, which assertion, expected versus actual. Quantity 10 is rejected
while 9 is accepted, so the fault is at the upper boundary of the rule - that points to the comparison in QuantityPolicy.
We wrote the defect report DEF-001 with steps, expected and actual result and root cause, fixed the operator on main and ran
the complete suite again as regression: all tests pass. The chart compares every module before and after the fix.
""")
picture(s, D / "charts" / "chart_before_after.png", Inches(0.4), Inches(1.3), Inches(7.8), Inches(4.0), False)
bullets(s, Inches(8.4), Inches(1.4), Inches(4.6), Inches(4.0), [
    "**Which test? **TC-CART-BVA-Q5 (quantity 10) and TC-E2E-02",
    "**Expected vs actual: **'success' but 'error'",
    "**Neighbours: **9 passes, 11 is rejected correctly -> fault exactly at the upper boundary",
    "**Root cause: **'<' instead of '<=' in QuantityPolicy.isValid()",
    "**Action: **defect report DEF-001, fix on main, full regression run 4",
], 15)
picture(s, D / "08_defect_correction_workflow.png", Inches(0.4), Inches(5.4), Inches(12.5), Inches(1.6), False)

s = new_slide("HTML report", "Question 4", YOUSSEF, """
This is the mochawesome HTML report of the regression run, generated by Cypress: every spec, every test, durations,
and for failures the error, screenshot and video. We open it with generate-report.bat.
""")
picture(s, S / "reports" / "html-report-regression-89-passed.png", Inches(0.4), Inches(1.35), Inches(6.2), Inches(5.4))
picture(s, S / "reports" / "html-report-defect-87-passed-2-failed.png", Inches(6.8), Inches(1.35), Inches(6.2), Inches(5.4))
text(s, Inches(0.4), Inches(6.75), Inches(6.2), Inches(0.3), "Regression run 4 - all passed", 12, False, GREY, PP_ALIGN.CENTER)
text(s, Inches(6.8), Inches(6.75), Inches(6.2), Inches(0.3), "Defect run 3 - 2 failed", 12, False, GREY, PP_ALIGN.CENTER)

s = new_slide("Results of all runs", "Question 4", YOUSSEF, f"""
These are all six real runs. Run 1 was the first execution of the new suite: {R1['failed']} failures. They were not
planned - two were real defects in our own app: the browser's built-in validation blocked invalid quantities before the
server could answer (DEF-003), and the empty cart still showed the cart table (DEF-002); one was a test-design issue.
After fixing them run 2 passed. Run 3 is the planned failure demo, run 4 the regression, run 5 a repeat and run 6 ran
every spec alone in reverse order - always {R4['total']} of {R4['total']}; no flaky or order-dependent test was observed.
""")
picture(s, D / "charts" / "chart_runs.png", Inches(0.4), Inches(1.35), Inches(7.6), Inches(4.4), False)
rows = [["Defect", "Found by", "Status"], ["DEF-001 boundary '<'", "BVA-Q5, E2E-02", "fixed (demo)"],
        ["DEF-002 empty cart shown", "CART-16", "fixed"], ["DEF-003 browser blocks qty", "5 tests", "fixed"],
        ["TEST-ISSUE-01 e-mail space", "EP-E3", "test data fixed"]]
table(s, Inches(8.2), Inches(1.5), Inches(4.8), rows, [2.2, 1.4, 1.2], 12, 0.5)
text(s, Inches(8.2), Inches(4.3), Inches(4.8), Inches(2.4),
     [f"Final: {R4['passed']}/{R4['total']} passed", f"{len(REQUIREMENTS)}/{len(REQUIREMENTS)} requirements verified",
      "17/17 JUnit tests pass", "Code coverage was not measured"], 15, True, NAVY)

s = new_slide("Our own verification - 10 December 2026", "Question 4", FATMA, f"""
The runs so far are from 8 December. On 10 December we repeated the key steps ourselves after publishing the repository on
GitHub. Interactive registration testing passed 18 of 18. The full suite passed 89 of 89 in about a minute. On the defect
branch the boundary suite failed exactly one test, quantity 10, 14 of 15. On the corrected main branch the retest passed
15 of 15, and the final regression 89 of 89. Where reports were saved we keep them in the Verified folders; the
interactive run and the retest left no saved report, so for those two we only have our own observation.
""")
rows = [["Run", "Branch", "Result", "Time", "Evidence"]] + [
    [v["what"].split(" (")[0], v["branch"].replace("demo/defect-quantity-boundary", "defect branch"), v["result"],
     v["duration"].replace(" (CLI)", ""), "saved report" if "Verified" in v["evidence"] else "not saved"]
    for v in VERIFICATION]
table(s, Inches(0.5), Inches(1.45), Inches(12.3), rows, [4.6, 1.9, 3.0, 1.0, 1.8], 13, 0.55)
text(s, Inches(0.5), Inches(5.3), Inches(12.3), Inches(1.4),
     ["Historical runs 1-7 are unchanged; these are separate student-performed runs.",
      f"Evidence: Verified_*_Reports, Verified_Failing_Screenshots  -  {REPO_URL}"], 14, False, GREY)

# ---------------------------------------------------------------- Q6
section("6. How good is Cypress?", "Strengths, limitations, alternatives, when to use it", MOSTAFA,
        "Question six: our evaluation.")
s = new_slide("Strengths and limitations", "Question 6", MOSTAFA, """
From our own experience. Strengths: setup took minutes, the automatic waiting made the tests stable - three full runs and a
reverse-order run with no flaky failure observed - and the runner, screenshots and videos made the failures easy to understand.
Limitations we met or read about: only JavaScript/TypeScript; only one browser and one tab at a time; visiting a second
origin needs cy.origin; no Safari, only experimental WebKit; the browser itself can interfere, as we saw with the e-mail
field and native validation; and it is not a load testing tool. Parallel runs need Cypress Cloud - free Starter tier, paid tiers for scale - or a CI split.
""")
text(s, Inches(0.6), Inches(1.4), Inches(6), Inches(0.5), "Strengths", 22, True, GREEN)
bullets(s, Inches(0.6), Inches(1.95), Inches(6), Inches(5), [
    "Fast setup: one npm package, runner included",
    "Automatic waiting + retry-ability: no flaky test observed in repeated runs",
    "Interactive runner with time travel; great debugging",
    "Screenshots, videos and reports built in",
    "Network control: cy.intercept stubs / spies, cy.request for API",
    "Data-driven tests with fixtures fit EP / BVA / DT naturally",
    "Free, open source (MIT), large community",
], 16)
text(s, Inches(6.9), Inches(1.4), Inches(6), Inches(0.5), "Limitations", 22, True, RED)
bullets(s, Inches(6.9), Inches(1.95), Inches(6), Inches(5), [
    "Tests only in JavaScript / TypeScript",
    "One browser, one tab at a time; second origin needs cy.origin",
    "No Safari; WebKit only experimental",
    "Real browser behaviour can hide server rules (we hit it twice)",
    "No load / performance or security testing",
    "Parallel runs: Cypress Cloud (free + paid tiers) or CI split",
], 16)

s = new_slide("Alternatives", "Question 6", YOUSSEF, """
Two common alternatives. Selenium WebDriver is the long-standing W3C standard: many languages including Java, every major
browser including Safari, grid for parallel runs - but more setup and explicit waits. Playwright from Microsoft is the closest
competitor: several languages, Chromium, Firefox and WebKit, multiple tabs and origins, built-in parallelism - but a
less visual debugging experience than Cypress's runner in our opinion. For a Java team testing Safari we would pick Selenium or
Playwright; for a JavaScript web team that wants fast feedback, Cypress.
""")
rows = [["Criterion", "Cypress", "Selenium WebDriver", "Playwright"],
        ["Languages", "JavaScript / TypeScript", "Java, C#, Python, JS, Ruby", "JS/TS, Python, Java, .NET"],
        ["Browsers", "Chrome family, Firefox, WebKit (exp.)", "All major incl. Safari", "Chromium, Firefox, WebKit"],
        ["Architecture", "runs inside the browser", "WebDriver protocol (remote)", "DevTools-style protocols"],
        ["Waiting", "automatic retry", "explicit / implicit waits", "auto-waiting"],
        ["Tabs / origins", "one tab; cy.origin", "multiple", "multiple"],
        ["Parallel runs", "Cypress Cloud (free/paid tiers) or CI split", "Selenium Grid", "built in, free"],
        ["Debugging", "interactive runner, time travel", "IDE debugger, logs", "trace viewer, inspector"],
        ["License", "MIT", "Apache 2.0", "Apache 2.0"]]
table(s, Inches(0.5), Inches(1.45), Inches(12.3), rows, [2.1, 3.4, 3.4, 3.4], 14, 0.55)

s = new_slide("When would we use Cypress - and when not?", "Question 6", YOUSSEF, """
Summary of our recommendation. Use Cypress for web applications when the team knows JavaScript and wants fast, reliable
end-to-end and API tests with good debugging - like our MiniShop. Do not use it for native mobile apps, desktop apps, load
testing, when Safari is mandatory, or when the tests must be written in Java by a Java-only team.
""")
text(s, Inches(0.6), Inches(1.4), Inches(6), Inches(0.5), "Use Cypress when ...", 22, True, GREEN)
bullets(s, Inches(0.6), Inches(1.95), Inches(6), Inches(5), [
    "testing a web application end to end through the UI",
    "the team works in JavaScript / TypeScript",
    "fast feedback and easy debugging matter (CI + local)",
    "API and network behaviour must be checked too",
    "black-box techniques (EP, BVA, DT) should be data-driven",
], 17)
text(s, Inches(6.9), Inches(1.4), Inches(6), Inches(0.5), "Choose something else when ...", 22, True, RED)
bullets(s, Inches(6.9), Inches(1.95), Inches(6), Inches(5), [
    "native mobile or desktop apps (Appium, WinAppDriver)",
    "load / performance testing (JMeter, k6)",
    "Safari is required, or many tabs / windows (Playwright, Selenium)",
    "unit testing of Java code (JUnit)",
    "tests must be written in Java / Python only",
], 17)

# ---------------------------------------------------------------- Conclusion
s = new_slide("Conclusion", None, YOUSSEF, f"""
To conclude: Cypress let us test a real application end to end with {N} tests in about one minute per run. The course
techniques map directly onto data-driven Cypress tests. The boundary test found the injected off-by-one defect, the report
showed exactly where, and the regression run proved the fix. The first run even found two real defects in our own app.
Everything you saw - code, tests, reports, videos - is in our repository with a README and a quick-start guide, so you can
reproduce it in under fifteen minutes. Thank you. We are happy to take questions.
""")
rows = [["What", "Result"], ["Tests", f"{N} Cypress + 17 JUnit"], ["Requirements verified", f"{len(REQUIREMENTS)} / {len(REQUIREMENTS)}"],
        ["Techniques", "EP, BVA, decision table, state transition"], ["Failure demo", f"run 3: {R3['passed']} passed / {R3['failed']} failed"],
        ["Regression", f"run 4: {R4['passed']} / {R4['total']} passed"], ["Real defects found", "DEF-002, DEF-003 (run 1)"],
        ["Re-verified 10 Dec", "89/89, defect 14/15, retest 15/15, 89/89"],
        ["Repository", "github.com/youssefmohamedabdelhamid/Cypress-SVV-Group2"]]
table(s, Inches(0.6), Inches(1.45), Inches(7.6), rows, [3.0, 4.6], 16, 0.58)
text(s, Inches(8.6), Inches(2.4), Inches(4.3), Inches(2.5), ["Thank you!", "Questions?"], 40, True, TEAL, PP_ALIGN.CENTER)

s = new_slide("References", None, YOUSSEF, "Sources used. The AI assistance is disclosed in the README.")
bullets(s, Inches(0.6), Inches(1.4), Inches(12.2), Inches(5.6), [
    "Cypress documentation - https://docs.cypress.io (core concepts, best practices, retry-ability, test isolation, intercept, request, trade-offs)",
    "Cypress launching browsers - https://docs.cypress.io/app/references/launching-browsers",
    "cypress-mochawesome-reporter - https://github.com/LironEr/cypress-mochawesome-reporter",
    "ISTQB Certified Tester Foundation Level Syllabus v4.0 (2023), chapter 4 - test techniques",
    "ISO/IEC/IEEE 29119-3:2021 - test documentation",
    "Selenium documentation - https://www.selenium.dev/documentation/",
    "Playwright documentation - https://playwright.dev/docs/intro",
    "Spring Boot reference - https://docs.spring.io/spring-boot/",
    "AI disclosure: code and documents were produced with the help of an AI assistant (Claude); all results come from real runs.",
], 15)

path = OUT / "Cypress_Group2_Presentation.pptx"
prs.save(path)
print("saved", path, "slides:", len(prs.slides))

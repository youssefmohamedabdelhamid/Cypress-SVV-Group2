"""Generates the editable draw.io diagrams in Diagrams/ (exported to PNG with the draw.io desktop CLI)."""
import html
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "Diagrams"
DRAWIO = r"C:\Program Files\draw.io\draw.io.exe"

BLUE, BLUE_L = "#2F5BEA", "#E8EEFF"
GREEN, GREEN_L = "#067647", "#D1FADF"
RED, RED_L = "#B42318", "#FEE4E2"
AMBER, AMBER_L = "#B54708", "#FEF0C7"
GRAY, GRAY_L = "#475467", "#F2F4F7"
PURPLE, PURPLE_L = "#6941C6", "#F4EBFF"
FONT = "fontFamily=Segoe UI;fontSize=14;"


class Diagram:
    def __init__(self, name, width, height):
        self.name, self.w, self.h, self.cells, self.n = name, width, height, [], 2

    def _id(self):
        self.n += 1
        return f"c{self.n}"

    def box(self, label, x, y, w, h, fill=BLUE_L, stroke=BLUE, rounded=True, bold=False, size=14, shape="",
            align="center", font_color="#1C2333", dashed=False):
        i = self._id()
        style = (f"{shape}whiteSpace=wrap;html=1;rounded={1 if rounded else 0};arcSize=12;fillColor={fill};"
                 f"strokeColor={stroke};strokeWidth=2;{FONT}fontSize={size};fontColor={font_color};"
                 f"fontStyle={1 if bold else 0};align={align};verticalAlign=middle;spacing=6;"
                 f"{'dashed=1;' if dashed else ''}")
        self.cells.append(f'<mxCell id="{i}" value="{html.escape(label).replace(chr(10), '&lt;br&gt;')}" style="{style}" vertex="1" parent="1">'
                          f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
        return i

    def text(self, label, x, y, w, h, size=14, bold=False, color="#1C2333", align="center"):
        i = self._id()
        style = (f"text;html=1;whiteSpace=wrap;{FONT}fontSize={size};fontStyle={1 if bold else 0};"
                 f"fontColor={color};align={align};verticalAlign=middle;")
        self.cells.append(f'<mxCell id="{i}" value="{html.escape(label).replace(chr(10), '&lt;br&gt;')}" style="{style}" vertex="1" parent="1">'
                          f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
        return i

    def edge(self, a, b, label="", color=GRAY, dashed=False, curved=False, exit_=None, entry=None, width=2,
             points=None):
        i = self._id()
        style = (f"edgeStyle={'none' if curved else 'orthogonalEdgeStyle'};rounded=1;html=1;endArrow=block;"
                 f"endFill=1;strokeColor={color};strokeWidth={width};{FONT}fontSize=12;fontColor=#1C2333;"
                 f"labelBackgroundColor=#FFFFFF;{'dashed=1;' if dashed else ''}")
        if exit_:
            style += f"exitX={exit_[0]};exitY={exit_[1]};exitDx=0;exitDy=0;"
        if entry:
            style += f"entryX={entry[0]};entryY={entry[1]};entryDx=0;entryDy=0;"
        pts = ""
        if points:
            pts = "<Array as=\"points\">" + "".join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in points) + "</Array>"
        self.cells.append(f'<mxCell id="{i}" value="{html.escape(label).replace(chr(10), '&lt;br&gt;')}" style="{style}" edge="1" parent="1" '
                          f'source="{a}" target="{b}"><mxGeometry relative="1" as="geometry">{pts}</mxGeometry></mxCell>')
        return i

    def save(self):
        OUT.mkdir(exist_ok=True)
        xml = (f'<mxfile host="drawio"><diagram name="{self.name}"><mxGraphModel dx="1200" dy="800" grid="0" '
               f'page="1" pageWidth="{self.w}" pageHeight="{self.h}" background="#FFFFFF"><root>'
               f'<mxCell id="0"/><mxCell id="1" parent="0"/>{"".join(self.cells)}</root></mxGraphModel>'
               f'</diagram></mxfile>')
        src = OUT / f"{self.name}.drawio"
        src.write_text(xml, encoding="utf-8")
        png = OUT / f"{self.name}.png"
        subprocess.run([DRAWIO, "-x", "-f", "png", "-s", "2", "-b", "20", "-o", str(png), str(src)],
                       check=True, capture_output=True)
        print("exported", png.name)


# 1. Application architecture ------------------------------------------------------------
d = Diagram("01_application_architecture", 1100, 700)
d.text("MiniShop - application architecture (Spring Boot 4.1, Java 21)", 0, 0, 1100, 40, 20, True)
br = d.box("Browser\nThymeleaf HTML + CSS\napp.js / cart.js (fetch)", 40, 260, 200, 110, GRAY_L, GRAY, bold=True)
mvc = d.box("Web controllers (@Controller)\nCatalogController · AuthController\nCheckoutController", 320, 140, 260, 100)
api = d.box("REST API (@RestController)\n/api/products · /api/cart\n/api/auth · /api/test/reset", 320, 380, 260, 100)
svc = d.box("Services - business rules\nUserService · ProductService\nCartService · QuantityPolicy\nDiscountService · CheckoutService",
            660, 230, 260, 140, GREEN_L, GREEN, bold=True)
cart = d.box("ShoppingCart\n(@SessionScope, per HTTP session)", 660, 80, 260, 80, AMBER_L, AMBER)
repo = d.box("Spring Data JPA repositories\nUserRepository · ProductRepository\nOrderRepository", 660, 440, 260, 90, PURPLE_L, PURPLE)
db = d.box("H2 in-memory DB\n(seeded by DataSeeder)", 690, 590, 200, 70, PURPLE_L, PURPLE, shape="shape=cylinder3;boundedLbl=1;size=12;")
d.edge(br, mvc, "HTML pages / forms", BLUE, exit_=(0.5, 0), entry=(0, 0.5), points=[(140, 190)])
d.edge(br, api, "JSON (fetch)", BLUE, exit_=(0.5, 1), entry=(0, 0.5), points=[(140, 430)])
d.edge(mvc, svc, "", GREEN, exit_=(1, 0.5), entry=(0, 0.25))
d.edge(api, svc, "", GREEN, exit_=(1, 0.5), entry=(0, 0.75))
d.edge(svc, cart, "session state", AMBER)
d.edge(svc, repo, "", PURPLE)
d.edge(repo, db, "JPA / Hibernate", PURPLE)
d.box("Cypress (cy.visit / cy.request / cy.intercept) drives the same browser UI and REST API",
      40, 600, 560, 60, BLUE_L, BLUE, dashed=True, size=13)
d.save()

# 2. Cypress testing architecture --------------------------------------------------------
d = Diagram("02_cypress_architecture", 1100, 650)
d.text("How Cypress executes tests", 0, 0, 1100, 40, 20, True)
node = d.box("Node.js process (Cypress server)\n• reads cypress.config.js\n• bundles spec files\n• setupNodeEvents (plugins, reporter)\n• screenshots, videos, cy.task", 40, 80, 330, 170, GRAY_L, GRAY, align="left")
proxy = d.box("HTTP proxy\n(network layer)\ncy.intercept() spies / stubs\ncy.request() sends real HTTP", 40, 320, 330, 130, AMBER_L, AMBER, align="left")
browser = d.box("", 470, 80, 600, 380, "#FFFFFF", BLUE)
d.text("Browser (Chrome / Edge / Firefox / Electron)", 480, 88, 580, 30, 15, True, BLUE)
runner = d.box("Test runner iframe\nspec code runs HERE, in the same\nevent loop as the app\n(describe / it / cy.* commands,\ncommand queue + automatic retry)", 490, 130, 290, 200, BLUE_L, BLUE, align="left")
aut = d.box("Application Under Test iframe\nMiniShop pages\n(DOM directly accessible)", 770, 130, 270, 200, GREEN_L, GREEN)
log = d.box("Command log, time-travel snapshots, error messages", 490, 360, 560, 60, GRAY_L, GRAY, size=13)
app = d.box("MiniShop server\nlocalhost:8080", 770, 520, 270, 80, GREEN_L, GREEN, bold=True)
d.edge(node, browser, "WebSocket", GRAY, exit_=(1, 0.5), entry=(0, 0.21))
d.edge(runner, aut, "DOM", BLUE)
d.edge(browser, proxy, "all traffic", AMBER, exit_=(0, 0.85), entry=(1, 0.5))
d.edge(proxy, app, "HTTP", AMBER, exit_=(0.5, 1), entry=(0, 0.5), points=[(205, 560)])
d.save()

# 3. Automated testing workflow ----------------------------------------------------------
d = Diagram("03_automated_testing_workflow", 1300, 420)
d.text("Automated testing workflow used in this project", 0, 0, 1300, 40, 20, True)
steps = [("Requirements\nREG / LOG / CAT /\nCART / DISC / CHK", GRAY_L, GRAY),
         ("Test design\nEP · BVA · Decision\ntable · State transition", PURPLE_L, PURPLE),
         ("Fixtures (JSON)\n+ data-driven\nCypress specs", BLUE_L, BLUE),
         ("Run\ncypress open (interactive)\ncypress run (headless)", BLUE_L, BLUE),
         ("Results\nHTML report · screenshots\n· videos · summary.md", AMBER_L, AMBER),
         ("Analyse & act\ndefect report → fix →\nregression run", GREEN_L, GREEN)]
ids = [d.box(t, 20 + i * 215, 120, 185, 130, f, s, bold=False) for i, (t, f, s) in enumerate(steps)]
for a, b in zip(ids, ids[1:]):
    d.edge(a, b, "", GRAY)
d.edge(ids[-1], ids[3], "re-run after every fix", RED, dashed=True, exit_=(0.5, 1), entry=(0.5, 1),
       points=[(1182, 330), (757, 330)])
d.text("Every test: cy.resetDatabase() in beforeEach + Cypress test isolation (new cookies/session) → independent, repeatable, order-free",
       20, 360, 1260, 40, 13, False, GRAY)
d.save()

# 4. State transition diagram ------------------------------------------------------------
d = Diagram("04_state_transition_diagram", 1200, 640)
d.text("State transition diagram - cart and checkout", 0, 0, 1200, 40, 20, True)
s0 = d.box("S0\nEmpty Cart", 60, 250, 170, 90, GRAY_L, GRAY, bold=True, shape="ellipse;")
s1 = d.box("S1\nCart with Products", 330, 250, 190, 90, BLUE_L, BLUE, bold=True, shape="ellipse;")
s2 = d.box("S2\nCheckout", 640, 250, 170, 90, AMBER_L, AMBER, bold=True, shape="ellipse;")
s3 = d.box("S3\nValidation Error", 640, 470, 170, 90, RED_L, RED, bold=True, shape="ellipse;")
s4 = d.box("S4\nOrder Confirmed", 960, 250, 190, 90, GREEN_L, GREEN, bold=True, shape="ellipse;")
d.edge(s0, s1, "T1 add product", BLUE, exit_=(1, 0.35), entry=(0, 0.35))
d.edge(s1, s0, "T2 remove\nlast item", GRAY, exit_=(0, 0.7), entry=(1, 0.7))
d.edge(s1, s1, "add / update qty (1-10)\n/ remove (items left)", BLUE, exit_=(0.3, 0), entry=(0.7, 0),
       points=[(437, 180), (513, 180)])
d.edge(s1, s2, "T3 checkout", AMBER, exit_=(1, 0.35), entry=(0, 0.35))
d.edge(s2, s1, "T8 edit cart", GRAY, exit_=(0, 0.7), entry=(1, 0.7))
d.edge(s2, s3, "T4 invalid\ndata", RED, exit_=(0.2, 1), entry=(0.2, 0))
d.edge(s3, s2, "T5 fix\nfields", AMBER, exit_=(0.8, 0), entry=(0.8, 1))
d.edge(s3, s4, "T6 submit valid data", GREEN, exit_=(1, 0.5), entry=(0.5, 1), points=[(1055, 515)])
d.edge(s2, s4, "T7 submit valid data", GREEN, exit_=(1, 0.35), entry=(0, 0.35))
d.edge(s4, s0, "T9 cart cleared automatically", GRAY, dashed=True, exit_=(0.5, 0), entry=(0.5, 0),
       points=[(1055, 110), (145, 110)])
d.box("Invalid transitions (blocked & tested):\n✗ S0 → S2 open checkout with empty cart (TC-ST-05)\n"
      "✗ S0 → S4 POST order with empty cart (TC-ST-06)\n✗ S4 → S2 re-submit after confirmation (TC-ST-07)",
      40, 460, 520, 110, RED_L, RED, align="left", size=13)
d.save()

# 5. Equivalence partitioning --------------------------------------------------------------
d = Diagram("05_equivalence_partitioning", 1200, 520)
d.text("Equivalence Partitioning - registration password length (REG-04)", 0, 0, 1200, 40, 20, True)
d.box("P1  INVALID\nlength 0 - 7\nrepresentative: 6 chars\n→ TC-REG-PWD-EP-P1", 40, 90, 330, 140, RED_L, RED, bold=True)
d.box("P2  VALID\nlength 8 - 20\nrepresentative: 12 chars\n→ TC-REG-PWD-EP-P2", 400, 90, 400, 140, GREEN_L, GREEN, bold=True)
d.box("P3  INVALID\nlength 21 +\nrepresentative: 22 chars\n→ TC-REG-PWD-EP-P3", 830, 90, 330, 140, RED_L, RED, bold=True)
d.text("7 | 8                                                               20 | 21", 330, 235, 560, 30, 13, False, GRAY)
d.text("Other fields partitioned the same way", 0, 290, 1200, 30, 16, True)
other = [("E-mail (REG-02)", "valid format | no @ | no TLD | two @"), ("Cart quantity (CART-06)", "1-10 | ≤0 | ≥11 | decimal | empty | non-numeric"),
         ("Discount code (DISC)", "SAVE10 (any case/spaces) | other text | empty"), ("Checkout fields (CHK-01)", "valid | empty | wrong format (e-mail, postal, phone, address)"),
         ("Category filter (CAT-03)", "All | Books | Clothing | Electronics | Home | Sports")]
for i, (k, v) in enumerate(other):
    d.box(k, 40, 330 + i * 34, 300, 30, BLUE_L, BLUE, size=13, bold=True)
    d.box(v, 350, 330 + i * 34, 810, 30, "#FFFFFF", GRAY, size=13, align="left")
d.save()

# 6. Boundary value analysis ---------------------------------------------------------------
d = Diagram("06_boundary_value_analysis", 1200, 640)
d.text("Boundary Value Analysis - values selected around each boundary", 0, 0, 1200, 40, 20, True)


def bva_row(y, title, values):
    d.text(title, 40, y, 1120, 30, 15, True, BLUE, "left")
    x = 40
    for val, ok, note in values:
        d.box(f"{val}\n{note}", x, y + 38, 175, 80, GREEN_L if ok else RED_L, GREEN if ok else RED, bold=True, size=13)
        x += 187


bva_row(60, "Cart quantity (CART-05: 1 ≤ q ≤ 10) - TC-CART-BVA-Q1..Q6",
        [("0", False, "min-1 invalid"), ("1", True, "min valid"), ("2", True, "min+1 valid"), ("9", True, "max-1 valid"),
         ("10", True, "max valid ← DEF-001"), ("11", False, "max+1 invalid")])
bva_row(250, "Password length (REG-04: 8 ≤ n ≤ 20) - TC-REG-PWD-BVA-P1..P6",
        [("7", False, "min-1 invalid"), ("8", True, "min valid"), ("9", True, "min+1 valid"), ("19", True, "max-1 valid"),
         ("20", True, "max valid"), ("21", False, "max+1 invalid")])
bva_row(440, "Discount threshold (DISC-02: subtotal ≥ $100.00, step $0.01) - TC-DISC-BVA-D1..D3",
        [("$99.99", False, "min-0.01 no discount"), ("$100.00", True, "min → $90.00"), ("$100.01", True, "min+0.01 → $90.01")])
d.text("Why: off-by-one mistakes (< instead of ≤) only show up exactly on or next to a boundary - a mid-range value such as 5 would pass even with the defect.",
       40, 580, 1120, 50, 13, False, GRAY, "left")
d.save()

# 7. Decision table ------------------------------------------------------------------------
d = Diagram("07_decision_table", 1100, 520)
d.text("Decision table - SAVE10 discount", 0, 0, 1100, 40, 20, True)
rows = [("", "R1", "R2", "R3", "R4"),
        ("C1  Code is SAVE10", "T", "T", "F", "F"),
        ("C2  Subtotal ≥ $100.00", "T", "F", "T", "F"),
        ("A1  Apply 10% discount", "✓", "", "", ""),
        ("A2  'requires at least $100.00'", "", "✓", "", ""),
        ("A3  'Invalid discount code.'", "", "", "✓", "✓"),
        ("Cypress test", "TC-DISC-R1", "TC-DISC-R2", "TC-DISC-R3", "TC-DISC-R4"),
        ("Example", "SAVE10 / $149 → $134.10", "SAVE10 / $50", "SAVE20 / $149", "SAVE20 / $50")]
for r, row in enumerate(rows):
    for c, val in enumerate(row):
        w = 300 if c == 0 else 190
        x = 40 if c == 0 else 340 + (c - 1) * 190
        fill = BLUE if r == 0 else (GRAY_L if c == 0 else ("#FFFFFF" if r not in (1, 2) else BLUE_L))
        if r in (3, 4, 5) and val == "✓":
            fill = GREEN_L
        d.box(val, x, 60 + r * 52, w, 52, fill, "#98A2B3", rounded=False, bold=(r == 0 or c == 0), size=13,
              font_color="#FFFFFF" if r == 0 else "#1C2333", align="left" if c == 0 else "center")
d.save()

# 8. Defect correction workflow ------------------------------------------------------------
d = Diagram("08_defect_correction_workflow", 1300, 520)
d.text("Failure demonstration and regression workflow (DEF-001)", 0, 0, 1300, 40, 20, True)
flow = [("1. Inject defect\nbranch demo/defect-quantity-boundary\nquantity < 10", RED_L, RED),
        ("2. Run BVA + full suite\nrun 3: 87 passed, 2 failed\n(TC-CART-BVA-Q5, TC-E2E-02)", RED_L, RED),
        ("3. Read the result\nscreenshot + assertion:\nexpected 'success' but was 'error'", AMBER_L, AMBER),
        ("4. Root cause\nQuantityPolicy.isValid()\n'<' should be '<='", AMBER_L, AMBER),
        ("5. Fix on main\nquantity <= MAX_QUANTITY\n(+ JUnit 17/17 pass)", GREEN_L, GREEN),
        ("6. Regression\nrun 4: 89 / 89 passed\nruns 5-6: 89 / 89 again", GREEN_L, GREEN)]
ids = [d.box(t, 20 + i * 212, 120, 190, 150, f, s, bold=False, size=13) for i, (t, f, s) in enumerate(flow)]
for a, b in zip(ids, ids[1:]):
    d.edge(a, b, "", GRAY)
d.box("Evidence: Testing/Screenshots/failure_demo_DEF-001 · Testing/Test_Reports/run3_defect_branch · run4_regression_after_fix · "
      "Testing/Videos · Testing/Defect_Reports/Defect_Report.md", 20, 330, 1260, 60, GRAY_L, GRAY, size=13)
d.save()

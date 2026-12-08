"""Single source of truth for test-case documentation (used by the Excel workbook, RTM and report).

Every automated test title starts with its Test Case ID. This module adds the documentation fields
(module, requirement, technique, priority, preconditions, inputs, steps, expected result) and the
requirement list. Actual results are NEVER written here: they are read from the Cypress JSON reports.
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
FIX = ROOT / "MiniShop" / "cypress" / "fixtures"

REQUIREMENTS = [
    ("REG-01", "A. Registration", "Name is required, 2-50 characters"),
    ("REG-02", "A. Registration", "E-mail must have a valid format"),
    ("REG-03", "A. Registration", "Duplicate e-mail addresses are rejected (case-insensitive)"),
    ("REG-04", "A. Registration", "Password length must be 8-20 characters"),
    ("REG-05", "A. Registration", "Password confirmation must match"),
    ("REG-06", "A. Registration", "Clear success / validation messages; redirect to login on success"),
    ("LOG-01", "B. Login", "Login with valid credentials"),
    ("LOG-02", "B. Login", "Incorrect credentials are rejected with a generic message"),
    ("LOG-03", "B. Login", "Empty e-mail / password fields are validated"),
    ("LOG-04", "B. Login", "Session is maintained across pages; logout ends the session"),
    ("CAT-01", "C. Catalog", "Products are displayed with image, description and price"),
    ("CAT-02", "C. Catalog", "Search by product name (case-insensitive, partial)"),
    ("CAT-03", "C. Catalog", "Filter by category"),
    ("CAT-04", "C. Catalog", "Message when no products match"),
    ("CART-01", "D. Cart", "Add products (repeat add increases quantity)"),
    ("CART-02", "D. Cart", "Remove products"),
    ("CART-03", "D. Cart", "Update quantities"),
    ("CART-04", "D. Cart", "Line subtotals and totals are calculated correctly"),
    ("CART-05", "D. Cart", "Quantity must be an integer 1-10 inclusive"),
    ("CART-06", "D. Cart", "Invalid quantities are rejected with a message"),
    ("CART-07", "D. Cart", "Checkout is prevented when the cart is empty"),
    ("DISC-01", "E. Discount", "SAVE10 gives 10% off"),
    ("DISC-02", "E. Discount", "Subtotal must be at least $100.00 before discount"),
    ("DISC-03", "E. Discount", "Invalid codes are rejected"),
    ("DISC-04", "E. Discount", "Orders below $100 do not receive the discount"),
    ("DISC-05", "E. Discount", "The same code cannot be applied twice"),
    ("DISC-06", "E. Discount", "Monetary values are rounded half-up to cents"),
    ("DISC-07", "E. Discount", "Discount is removed if the subtotal later drops below $100"),
    ("CHK-01", "F. Checkout", "Name, e-mail, address, city, postal code and phone are validated"),
    ("CHK-02", "F. Checkout", "The cart must contain products"),
    ("CHK-03", "F. Checkout", "Order summary is displayed"),
    ("CHK-04", "F. Checkout", "Simulated purchase completes (no real payment)"),
    ("CHK-05", "F. Checkout", "Order confirmation with order number is generated"),
    ("CHK-06", "F. Checkout", "Cart is cleared after successful checkout"),
]

SPECS = {
    "REG": "01-registration.cy.js", "LOG": "02-login.cy.js", "CAT": "03-catalog.cy.js",
    "CART": "04-cart-bva.cy.js", "DISC": "05-discount-decision-table.cy.js", "CHK": "06-checkout.cy.js",
    "ST": "07-state-transition.cy.js", "API": "08-api.cy.js", "E2E": "09-e2e-journeys.cy.js",
}
MODULE = {"REG": "A. Registration", "LOG": "B. Login", "CAT": "C. Catalog", "CART": "D. Cart",
          "DISC": "E. Discount", "CHK": "F. Checkout", "ST": "D/F. Cart & checkout states",
          "API": "REST API", "E2E": "End-to-end journeys"}


def _load(name):
    return json.loads((FIX / name).read_text(encoding="utf-8"))


def _cases():
    c = {}

    def add(tc_id, req, tech, prio, pre, inputs, steps, expected, defect=""):
        c[tc_id] = dict(req=req, technique=tech, priority=prio, pre=pre, inputs=inputs, steps=steps,
                        expected=expected, defect=defect)

    reg_pre = "Seed data loaded (demo@minishop.test exists); /register open"
    add("TC-REG-01", "REG-06, REG-01..05", "Functional - positive", "High", reg_pre,
        "Sara Ahmed / sara.ahmed@example.com / Sara@2025 (x2)", "Fill form; submit",
        "Redirect to /login, success message with name, e-mail pre-filled")
    add("TC-REG-02", "REG-03", "Functional - negative", "High", reg_pre, "e-mail demo@minishop.test",
        "Fill form with existing e-mail; submit", "Error 'An account with this email already exists.'")
    add("TC-REG-03", "REG-03", "Functional - negative", "Medium", reg_pre, "e-mail DEMO@MiniShop.TEST",
        "Fill form; submit", "Duplicate error (case-insensitive)")
    add("TC-REG-04", "REG-01, REG-02, REG-04, REG-05", "Input validation", "High", reg_pre, "all fields empty",
        "Submit empty form", "Four 'required' messages")
    add("TC-REG-05", "REG-05", "Functional - negative", "High", reg_pre, "Match@1234 / Match@12345",
        "Fill form; submit", "'Passwords do not match.'")
    add("TC-REG-06", "REG-01", "Equivalence Partitioning", "Low", reg_pre, "name 'A'", "Fill form; submit",
        "'Name must be between 2 and 50 characters.'")
    for e in _load("email-ep.json")["invalid"]:
        add(f"TC-REG-EMAIL-{e['id']}", "REG-02", "Equivalence Partitioning", "Medium", reg_pre,
            f"e-mail '{e['email']}' ({e['partition']})", "Fill form; submit", "'Please enter a valid email address.'")
    for p in _load("password-ep.json")["partitions"]:
        add(f"TC-REG-PWD-{p['id']}", "REG-04", "Equivalence Partitioning", "High", reg_pre,
            f"password length {p['length']} ({p['partition']})", "Fill form; submit",
            "Account created, redirect to /login" if p["valid"] else "'Password must be between 8 and 20 characters.'")
    for b in _load("password-bva.json")["values"]:
        add(f"TC-REG-PWD-{b['id']}", "REG-04", "Boundary Value Analysis", "High", reg_pre,
            f"password length {b['length']} ({b['reason']})", "Fill form; submit",
            "Accepted, redirect to /login" if b["valid"] else "'Password must be between 8 and 20 characters.'")

    log_pre = "Seed data loaded; demo account exists"
    add("TC-LOG-01", "LOG-01", "Functional - positive", "High", log_pre, "demo@minishop.test / Demo@1234",
        "Open /login; type credentials; submit", "Redirect to catalog, 'Welcome back, Demo Customer!', name in header")
    add("TC-LOG-02", "LOG-02", "Functional - negative", "High", log_pre, "correct e-mail, wrong password",
        "Submit", "'Invalid email or password.'; password field cleared")
    add("TC-LOG-03", "LOG-02", "Functional - negative", "Medium", log_pre, "unknown e-mail", "Submit",
        "'Invalid email or password.'")
    add("TC-LOG-04", "LOG-03", "Input validation", "Medium", log_pre, "both fields empty", "Submit",
        "'Email is required.' and 'Password is required.'")
    add("TC-LOG-05", "LOG-04", "Functional - positive", "High", "Logged in via API", "-",
        "Visit /cart; reload; GET /api/auth/me", "User name still shown; API returns the user")
    add("TC-LOG-06", "LOG-04", "Functional - positive", "High", "Logged in via API", "-",
        "Click Log out; GET /api/auth/me", "Redirect to /login with logout message; API returns 401")

    cat_pre = "Seed data loaded (14 products); catalog open"
    add("TC-CAT-01", "CAT-01", "Functional - positive", "High", cat_pre, "-", "Open catalog",
        "14 cards, each with image, name, description and $x.xx price")
    add("TC-CAT-02", "CAT-02", "Functional - positive", "High", cat_pre, "'MOUSE'", "Search",
        "Only 'Wireless Mouse' ($25.00)")
    add("TC-CAT-03", "CAT-02", "Functional - positive", "Medium", cat_pre, "'desk'", "Search",
        "LED Desk Lamp and Desk Organizer")
    add("TC-CAT-04", "CAT-03", "Equivalence Partitioning", "High", cat_pre, "each category",
        "Select category; search", "Books 3, Clothing 1, Electronics 5, Home 3, Sports 2 - only that category")
    add("TC-CAT-05", "CAT-02, CAT-03", "Functional - positive", "Medium", cat_pre, "'desk' + Home / Electronics",
        "Search with filter", "2 results in Home; no-results message in Electronics")
    add("TC-CAT-06", "CAT-04", "Functional - negative", "Medium", cat_pre, "'spaceship'", "Search; Clear",
        "'No products found', '0 products'; Clear restores 14")
    add("TC-CAT-07", "CAT-01", "Functional - positive", "Low", cat_pre, "Bluetooth Speaker", "Click product",
        "Detail page /products/3 with $99.99")
    add("TC-CAT-08", "CART-01", "Network (cy.intercept)", "Medium", cat_pre, "Ceramic Coffee Mug",
        "Spy POST /api/cart/items; click Add to cart", "Request body {productId:'9',quantity:'1'}, 200, badge 1, toast")

    cart_pre = "Cart contains 1 x Wireless Mouse ($25.00); /cart open"
    for q in _load("quantity-bva.json")["values"]:
        add(f"TC-CART-{q['id']}", "CART-05, CART-06, CART-03", "Boundary Value Analysis", "High", cart_pre,
            f"quantity {q['quantity']} ({q['reason']})", "Type quantity; click Update",
            f"Accepted; line total ${q['quantity'] * 25:.2f}" if q["valid"]
            else "'Quantity must be between 1 and 10.'; quantity stays 1",
            "DEF-001 (detected on defect branch)" if q["quantity"] == 10 else "")
    add("TC-CART-08", "CART-06", "Equivalence Partitioning", "Medium", cart_pre, "-1", "Update",
        "'Quantity must be between 1 and 10.'", "DEF-003 (run 1)")
    add("TC-CART-09", "CART-06", "Equivalence Partitioning", "Medium", cart_pre, "2.5", "Update",
        "'Quantity must be a whole number.'", "DEF-003 (run 1)")
    add("TC-CART-10", "CART-06", "Equivalence Partitioning", "Low", cart_pre, "empty", "Update",
        "'Please enter a quantity.'")
    add("TC-CART-11", "CART-01, CART-04", "Functional - positive", "High", "Empty cart", "LED Desk Lamp x3",
        "Product page: set 3; Add to cart; open cart", "Badge 3; line total $99.99")
    add("TC-CART-12", "CART-01", "Functional - positive", "Medium", "Empty cart", "Wireless Mouse twice",
        "Click Add to cart twice", "Badge 1 then 2; 'quantity updated to 2'")
    add("TC-CART-13", "CART-05", "Boundary Value Analysis", "High", "Cart has 8 x Wireless Mouse", "add 3 more",
        "Product page: set 3; Add", "'You can have at most 10 units ... (currently 8).'; badge 8")
    add("TC-CART-14", "CART-02", "Functional - positive", "High", "Cart: 2 x Mouse, 1 x Mug", "-",
        "Remove Mouse", "Removed message; 1 row left; badge 1")
    add("TC-CART-15", "CART-04", "Functional - positive", "High", "Cart: 2 x Mouse, 3 x Mug", "-",
        "Open cart", "Line totals $50.00 and $37.50; subtotal/total $87.50; badge 5")
    add("TC-CART-16", "CART-07", "Functional - negative", "Medium", "Empty cart", "-", "Open /cart",
        "Empty-cart message; cart table/summary hidden", "DEF-002 (run 1)")

    dt = _load("discount-decision-table.json")["rules"]
    for r in dt:
        add(f"TC-DISC-{r['rule']}", "DISC-01..04", "Decision Table", "High",
            f"Cart subtotal ${r['subtotal']:.2f}", f"code '{r['code']}' (C1={'T' if r['c1ValidCode'] else 'F'}, "
            f"C2={'T' if r['c2MinSubtotal'] else 'F'})", "Type code; Apply",
            f"{r['message']} Total ${r['total']:.2f}")
    for b in _load("discount-bva.json")["values"]:
        add(f"TC-DISC-{b['id']}", "DISC-02, DISC-04", "Boundary Value Analysis", "High",
            f"Cart subtotal ${b['subtotal']:.2f}", f"SAVE10 ({b['reason']})", "Apply SAVE10",
            f"{'Discount' if b['expectApplied'] else 'Rejected'}; total ${b['total']:.2f}")
    add("TC-DISC-08", "DISC-05", "Functional - negative", "High", "Cart $149.00", "SAVE10 twice", "Apply twice",
        "'...has already been applied.'; discount stays $14.90")
    add("TC-DISC-09", "DISC-01", "Equivalence Partitioning", "Medium", "Cart $149.00", "'  save10 '", "Apply",
        "Accepted as SAVE10; total $134.10")
    add("TC-DISC-10", "DISC-03", "Input validation", "Low", "Cart $149.00", "empty code", "Apply",
        "'Please enter a discount code.'")
    add("TC-DISC-11", "DISC-06", "Functional - positive", "High", "Cart 4 x $33.33", "SAVE10", "Apply",
        "Subtotal $133.32, discount $13.33, total $119.99")
    add("TC-DISC-12", "DISC-07", "Regression", "Medium", "Cart 4 x $25.00 with SAVE10", "quantity 3",
        "Update quantity", "Discount removed automatically; total $75.00")

    chk_pre = "Cart: 2 x Wireless Mouse + 1 x Ceramic Coffee Mug ($62.50)"
    add("TC-CHK-01", "CHK-03", "Functional - positive", "High", chk_pre, "-", "Cart -> Proceed to checkout",
        "2 summary lines; subtotal and total $62.50")
    add("TC-CHK-02", "CHK-01", "Input validation", "High", chk_pre, "all empty", "Place order",
        "Six required-field messages; nothing purchased")
    for i in _load("checkout.json")["invalidCases"]:
        add(f"TC-CHK-03-{i['id']}", "CHK-01", "Equivalence Partitioning", "Medium", chk_pre,
            f"{i['field']} = '{i['value']}' (other fields valid)", "Fill form; Place order",
            f"'{i['error']}' only; values preserved")
    add("TC-CHK-04", "CHK-04, CHK-05", "Functional - positive", "High", chk_pre, "valid customer",
        "Fill form; Place order", "Confirmation page, order number MS-nnnnnn, totals $62.50")
    add("TC-CHK-05", "CHK-06", "Functional - positive", "High", chk_pre, "valid customer", "Place order; open cart",
        "Badge 0; API cart empty; empty-cart page")
    add("TC-CHK-06", "CHK-01", "Functional - positive", "Low", chk_pre + "; logged in", "-", "Open checkout",
        "Name and e-mail pre-filled")
    add("TC-CHK-07", "CHK-04, DISC-01", "Functional - positive", "High", chk_pre + " + headphones, SAVE10",
        "valid customer", "Checkout", "Discount -$21.15, total $190.35 on summary and confirmation")

    add("TC-ST-01", "CART-01, CHK-01..06", "State Transition", "High", "S0 Empty cart", "Yoga Mat; phone '123' then valid",
        "S0->S1->S2->S3->S4->S0", "Each state reached; 1 order stored; cart empty")
    add("TC-ST-02", "CART-02", "State Transition", "Medium", "S1 (1 item)", "-", "Remove last item", "S0 Empty cart")
    add("TC-ST-03", "CART-03, CHK-03", "State Transition", "Medium", "S2 Checkout", "mug quantity 4",
        "Edit cart; back to checkout", "Summary updated to $50.00")
    add("TC-ST-04", "CHK-04", "State Transition", "Medium", "S1", "valid customer", "S2 -> S4", "Order confirmed")
    add("TC-ST-05", "CART-07, CHK-02", "State Transition", "High", "S0", "GET /checkout", "Open checkout",
        "Blocked: redirect to /cart with empty-cart error")
    add("TC-ST-06", "CHK-02", "State Transition", "High", "S0", "POST /checkout (valid form)", "cy.request",
        "302 to /cart; 0 orders")
    add("TC-ST-07", "CHK-06", "State Transition", "High", "S4", "-", "Back / open checkout again",
        "Redirect to /cart; still 1 order")

    api_pre = "Seed data loaded; no UI"
    for tid, req, prio, inp, exp in [
        ("TC-API-01", "CAT-01", "High", "GET /api/products", "200, JSON, 14 products with 6 fields, ids 1..14"),
        ("TC-API-02", "CAT-02, CAT-03", "Medium", "?category=Books, ?q=yoga", "3 books; 1 yoga mat (50)"),
        ("TC-API-03", "CAT-01", "Low", "GET /api/products/999", "404 'Product 999 does not exist.'"),
        ("TC-API-04", "REG-03, REG-06", "High", "POST /api/auth/register twice", "201 then 409 duplicate"),
        ("TC-API-05", "REG-04", "High", "passwords of 7 and 21 chars", "400 password length error"),
        ("TC-API-06", "LOG-02", "Medium", "wrong password", "401 'Invalid email or password.'"),
        ("TC-API-07", "CART-06", "Medium", "quantity 'abc'; productId 999", "400 whole-number error; 404; cart empty"),
        ("TC-API-08", "CART-04, DISC-06", "High", "99.99 + 2x12.50, SAVE10", "subtotal 124.99, discount 12.50, total 112.49"),
    ]:
        add(tid, req, "API testing (cy.request)" + (" + BVA" if tid == "TC-API-05" else ""), prio, api_pre, inp,
            "cy.request()", exp)

    add("TC-E2E-01", "REG, LOG, CAT, CART, DISC, CHK", "End-to-end journey", "High", "Seed data", "new customer",
        "Register, log in, search, add 2 products, SAVE10, checkout, log out", "Total $145.35 (discount $16.15)")
    add("TC-E2E-02", "CART-05, CHK-04", "End-to-end + BVA", "High", "Demo account", "Mug x10",
        "Log in; buy maximum quantity 10", "Order total $125.00", "DEF-001 (detected on defect branch)")
    add("TC-E2E-03", "CART-04", "Network stubbing (cy.intercept)", "Medium", "GET /api/cart stubbed", "stubbed-cart.json",
        "Open /cart", "UI renders the stubbed data (total $113.40)")
    add("TC-E2E-04", "DISC-01", "Network stubbing (cy.intercept)", "Medium", "POST discount stubbed 500", "SAVE10",
        "Apply", "Friendly server error shown; total unchanged")
    add("TC-E2E-05", "CART-06", "Network monitoring (cy.intercept)", "Medium", "Cart 1 x Mouse", "quantity 11",
        "Spy PUT /api/cart/items/*", "Request {quantity:'11'}; response 400 with range error")
    return c


CASES = _cases()


def test_id_from_title(title: str) -> str:
    """'TC-REG-PWD BVA-P1 [BVA] ...' -> 'TC-REG-PWD-BVA-P1'; 'TC-CHK-03 CHK-INV-1 [EP]' -> 'TC-CHK-03-CHK-INV-1'."""
    m = re.match(r"^(TC-[A-Z0-9-]+(?:\s[A-Z]+-[A-Z0-9-]+)?)", title)
    return "-".join(m.group(1).split())


def prefix(tc_id: str) -> str:
    return tc_id.split("-")[1]


def collect_results(index_json: pathlib.Path):
    """Returns {test_id: {state, duration_ms, title, error}} from a mochawesome JSON report."""
    data = json.loads(index_json.read_text(encoding="utf-8"))
    out = {}

    def walk(suite):
        for t in suite.get("tests", []):
            tid = test_id_from_title(t["title"])
            err = (t.get("err") or {}).get("message", "") or ""
            out[tid] = dict(state=t["state"], duration_ms=t.get("duration") or 0, title=t["title"],
                            error=err.split("\n")[0])
        for s in suite.get("suites", []):
            walk(s)

    for r in data["results"]:
        walk(r)
    return out, data["stats"]


def requirement_map():
    """{requirement_id: [test ids]} - expands 'DISC-01..04' ranges and module-wide references like 'REG'."""
    from collections import defaultdict
    out = defaultdict(list)
    for tid, meta in CASES.items():
        reqs = set()
        for part in meta["req"].replace(" ", "").split(","):
            if ".." in part:
                base, end = part.split("..")
                stem, start = base.rsplit("-", 1)
                for n in range(int(start), int(end.split("-")[-1]) + 1):
                    reqs.add(f"{stem}-{n:02d}")
            elif part in ("REG", "LOG", "CAT", "CART", "DISC", "CHK"):
                reqs.update(rq for rq, _, _ in REQUIREMENTS if rq.startswith(part + "-"))
            else:
                reqs.add(part)
        for rq in reqs:
            out[rq].append(tid)
    return out

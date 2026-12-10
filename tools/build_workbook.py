"""Builds Testing/Test_Cases/MiniShop_Test_Case_Workbook.xlsx from the catalog + the REAL Cypress results."""
from collections import defaultdict

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

from project_data import DEFECTS, GROUP, PROJECT, REPO_URL, REPORTS, TEAM, VERIFICATION, run_stats
from testcase_catalog import CASES, MODULE, REQUIREMENTS, ROOT, SPECS, collect_results, prefix

OUT = ROOT / "Testing" / "Test_Cases" / "MiniShop_Test_Case_Workbook.xlsx"
final, final_stats = collect_results(REPORTS / "run4_regression_after_fix" / "html-report" / "index.json")
defect_run, _ = collect_results(REPORTS / "run3_defect_branch" / "html-report" / "index.json")

NAVY = "1F3A68"
HEAD = Font(bold=True, color="FFFFFF")
FILL = PatternFill("solid", fgColor=NAVY)
PASS = PatternFill("solid", fgColor="D1FADF")
FAIL = PatternFill("solid", fgColor="FEE4E2")
thin = Side(style="thin", color="D0D5DD")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical="top")


def header(ws, row, values, widths=None):
    for i, v in enumerate(values, 1):
        c = ws.cell(row=row, column=i, value=v)
        c.font, c.fill, c.alignment, c.border = HEAD, FILL, Alignment(wrap_text=True, vertical="center"), BORDER
    if widths:
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(i)].width = w


def body(ws, row, values):
    for i, v in enumerate(values, 1):
        c = ws.cell(row=row, column=i, value=v)
        c.alignment, c.border = WRAP, BORDER
        if v in ("Pass", "PASS"):
            c.fill = PASS
        elif v in ("Fail", "FAIL"):
            c.fill = FAIL


def as_table(ws, name, ref):
    t = Table(displayName=name, ref=ref)
    t.tableStyleInfo = TableStyleInfo(name="TableStyleLight9", showRowStripes=True)
    ws.add_table(t)


wb = Workbook()

# ---------------- Summary ----------------
ws = wb.active
ws.title = "Summary"
ws["A1"] = "MiniShop - Cypress Test Case Workbook"
ws["A1"].font = Font(bold=True, size=16, color=NAVY)
ws["A2"] = f"{PROJECT} | {GROUP}"
ws["A3"] = "Team: " + ", ".join(f"{n} ({i})" for n, i in TEAM)
ws["A4"] = "All actual results below are imported from the saved Cypress JSON reports in Testing/Test_Reports (nothing typed by hand)."
ws["A4"].font = Font(italic=True, color="667085")
header(ws, 6, ["Run", "Description", "Total", "Passed", "Failed", "Skipped", "Pass rate", "Test time (s)"],
       [30, 70, 9, 9, 9, 9, 11, 13])
r = 7
for s in run_stats():
    body(ws, r, [s["run"], s["label"], s["total"], s["passed"], s["failed"], s["skipped"],
                 f"{s['passed'] / s['total'] * 100:.1f}%", s["seconds"]])
    r += 1
ws.cell(row=r + 1, column=1, value="Test time = sum of test durations reported by Cypress (excludes browser start-up).").font = Font(italic=True, color="667085")

# ---------------- Test cases ----------------
ws = wb.create_sheet("Test Cases")
cols = ["Test Case ID", "Module", "Requirement ID", "Testing technique", "Test description", "Preconditions",
        "Test inputs", "Execution steps", "Expected result", "Actual result (run 4, main)", "Pass/Fail",
        "Duration (ms)", "Result on defect branch (run 3)", "Priority", "Defect ID", "Cypress test file"]
header(ws, 1, cols, [24, 16, 18, 22, 48, 30, 32, 30, 40, 40, 9, 10, 16, 9, 22, 28])
row = 2
for tid, meta in CASES.items():
    res = final[tid]
    d = defect_run.get(tid, {})
    title = res["title"].split("] ", 1)[-1] if "] " in res["title"] else res["title"]
    actual = "As expected - all assertions passed" if res["state"] == "passed" else res["error"]
    body(ws, row, [tid, MODULE[prefix(tid)], meta["req"], meta["technique"], title, meta["pre"], meta["inputs"],
                   meta["steps"], meta["expected"], actual, "Pass" if res["state"] == "passed" else "Fail",
                   res["duration_ms"], "Pass" if d.get("state") == "passed" else ("Fail" if d else "-"),
                   meta["priority"], meta["defect"], "cypress/e2e/" + SPECS[prefix(tid)]])
    row += 1
as_table(ws, "TestCases", f"A1:P{row - 1}")
ws.freeze_panes = "B2"

# ---------------- RTM ----------------
ws = wb.create_sheet("RTM")
header(ws, 1, ["Requirement ID", "Module", "Requirement", "Covering test cases", "# tests", "Techniques",
               "Status (run 4)"], [14, 16, 50, 70, 9, 40, 14])
req_tests = defaultdict(list)
for tid, meta in CASES.items():
    reqs = set()
    for part in meta["req"].replace(" ", "").split(","):
        if ".." in part:                                   # e.g. DISC-01..04 or CHK-01..06
            base, end = part.split("..")
            stem, start = base.rsplit("-", 1)
            for n in range(int(start), int(end.split("-")[-1]) + 1):
                reqs.add(f"{stem}-{n:02d}")
        elif part in ("REG", "LOG", "CAT", "CART", "DISC", "CHK"):
            reqs.update(rq for rq, _, _ in REQUIREMENTS if rq.startswith(part + "-"))
        else:
            reqs.add(part)
    for rq in reqs:
        req_tests[rq].append(tid)
row = 2
for rq, mod, text in REQUIREMENTS:
    tids = sorted(req_tests.get(rq, []))
    status = "Covered - all pass" if tids and all(final[t]["state"] == "passed" for t in tids) else (
        "NOT COVERED" if not tids else "Covered - failures")
    techs = sorted({CASES[t]["technique"] for t in tids})
    body(ws, row, [rq, mod, text, ", ".join(tids), len(tids), ", ".join(techs), status])
    row += 1
as_table(ws, "RTM", f"A1:G{row - 1}")
ws.freeze_panes = "A2"

# ---------------- Execution summary ----------------
ws = wb.create_sheet("Execution Summary")
header(ws, 1, ["Group", "Total", "Passed (run 3, defect)", "Failed (run 3, defect)", "Passed (run 4, fixed)",
               "Failed (run 4, fixed)", "Pass rate run 4"], [34, 9, 18, 18, 18, 18, 14])
row = 2
for title, key in (("By module", lambda t: MODULE[prefix(t)]), ("By technique", lambda t: CASES[t]["technique"])):
    ws.cell(row=row, column=1, value=title).font = Font(bold=True, color=NAVY)
    row += 1
    groups = defaultdict(list)
    for t in CASES:
        groups[key(t)].append(t)
    for g, tids in groups.items():
        p3 = sum(defect_run[t]["state"] == "passed" for t in tids)
        p4 = sum(final[t]["state"] == "passed" for t in tids)
        body(ws, row, [g, len(tids), p3, len(tids) - p3, p4, len(tids) - p4, f"{p4 / len(tids) * 100:.1f}%"])
        row += 1
    row += 1

# ---------------- Defects ----------------
ws = wb.create_sheet("Defects")
keys = ["id", "title", "module", "req", "severity", "priority", "found_by", "steps", "expected", "actual",
        "root_cause", "fix", "status"]
header(ws, 1, ["Defect ID", "Title", "Module", "Requirement", "Severity", "Priority", "Detected by", "Steps",
               "Expected", "Actual", "Root cause", "Fix / retest", "Status"],
       [14, 34, 14, 12, 10, 10, 30, 36, 34, 40, 40, 40, 24])
for i, d in enumerate(DEFECTS, 2):
    body(ws, i, [d[k] for k in keys])

# ---------------- Technique design tables ----------------
ws = wb.create_sheet("Technique Design")
ws.column_dimensions["A"].width = 20
for c in "BCDEFG":
    ws.column_dimensions[c].width = 26
row = 1


def block(title, head, rows):
    global row
    ws.cell(row=row, column=1, value=title).font = Font(bold=True, size=12, color=NAVY)
    row += 1
    header(ws, row, head)
    row += 1
    for rr in rows:
        body(ws, row, rr)
        row += 1
    row += 1


block("EP - password length (REG-04)", ["Partition", "Range", "Representative", "Expected", "Test case", "Run 4"],
      [["P1 invalid", "< 8", "6 chars", "Rejected", "TC-REG-PWD-EP-P1", final["TC-REG-PWD-EP-P1"]["state"]],
       ["P2 valid", "8 - 20", "12 chars", "Accepted", "TC-REG-PWD-EP-P2", final["TC-REG-PWD-EP-P2"]["state"]],
       ["P3 invalid", "> 20", "22 chars", "Rejected", "TC-REG-PWD-EP-P3", final["TC-REG-PWD-EP-P3"]["state"]]])
block("BVA - cart quantity (CART-05)", ["Value", "Position", "Expected", "Test case", "Run 3 (defect)", "Run 4 (fixed)"],
      [[q, pos, exp, f"TC-CART-BVA-Q{i}", defect_run[f"TC-CART-BVA-Q{i}"]["state"], final[f"TC-CART-BVA-Q{i}"]["state"]]
       for i, (q, pos, exp) in enumerate([(0, "min-1", "Invalid"), (1, "min", "Valid"), (2, "min+1", "Valid"),
                                           (9, "max-1", "Valid"), (10, "max", "Valid"), (11, "max+1", "Invalid")], 1)])
block("BVA - password length (REG-04)", ["Length", "Position", "Expected", "Test case", "Run 4"],
      [[n, pos, exp, f"TC-REG-PWD-BVA-P{i}", final[f"TC-REG-PWD-BVA-P{i}"]["state"]]
       for i, (n, pos, exp) in enumerate([(7, "min-1", "Invalid"), (8, "min", "Valid"), (9, "min+1", "Valid"),
                                           (19, "max-1", "Valid"), (20, "max", "Valid"), (21, "max+1", "Invalid")], 1)])
block("BVA - discount threshold (DISC-02)", ["Subtotal", "Position", "Expected", "Test case", "Run 4"],
      [["$99.99", "min-0.01", "Rejected", "TC-DISC-BVA-D1", final["TC-DISC-BVA-D1"]["state"]],
       ["$100.00", "min", "10% off -> $90.00", "TC-DISC-BVA-D2", final["TC-DISC-BVA-D2"]["state"]],
       ["$100.01", "min+0.01", "10% off -> $90.01", "TC-DISC-BVA-D3", final["TC-DISC-BVA-D3"]["state"]]])
block("Decision table - SAVE10", ["", "R1", "R2", "R3", "R4"],
      [["C1 code = SAVE10", "T", "T", "F", "F"], ["C2 subtotal >= $100", "T", "F", "T", "F"],
       ["A1 apply 10%", "X", "", "", ""], ["A2 'minimum $100' message", "", "X", "", ""],
       ["A3 'invalid code' message", "", "", "X", "X"],
       ["Test case", "TC-DISC-R1", "TC-DISC-R2", "TC-DISC-R3", "TC-DISC-R4"],
       ["Run 4", *(final[f"TC-DISC-R{i}"]["state"] for i in range(1, 5))]])
block("State transitions - cart & checkout", ["From", "Event", "To", "Valid?", "Test case", "Run 4"],
      [["S0 Empty cart", "add product", "S1 Cart with products", "Valid", "TC-ST-01", final["TC-ST-01"]["state"]],
       ["S1", "remove last product", "S0", "Valid", "TC-ST-02", final["TC-ST-02"]["state"]],
       ["S1", "proceed to checkout", "S2 Checkout", "Valid", "TC-ST-01/03", final["TC-ST-03"]["state"]],
       ["S2", "submit invalid data", "S3 Validation error", "Valid", "TC-ST-01", final["TC-ST-01"]["state"]],
       ["S3", "submit corrected data", "S4 Order confirmed", "Valid", "TC-ST-01", final["TC-ST-01"]["state"]],
       ["S2", "submit valid data", "S4", "Valid", "TC-ST-04", final["TC-ST-04"]["state"]],
       ["S2", "edit cart", "S1", "Valid", "TC-ST-03", final["TC-ST-03"]["state"]],
       ["S4", "(cart cleared)", "S0", "Valid", "TC-ST-01", final["TC-ST-01"]["state"]],
       ["S0", "open checkout", "S2", "Invalid - blocked", "TC-ST-05", final["TC-ST-05"]["state"]],
       ["S0", "POST order", "S4", "Invalid - blocked", "TC-ST-06", final["TC-ST-06"]["state"]],
       ["S4", "re-open checkout", "S2", "Invalid - blocked", "TC-ST-07", final["TC-ST-07"]["state"]]])

# ---------------------------------------------------------------- student verification (10 Dec 2026)
ws = wb.create_sheet("Student Verification")
ws["A1"] = "Student-performed verification runs - 10 December 2026 (separate from historical runs 1-7)"
ws["A1"].font = Font(bold=True, size=13)
ws["A2"] = ("Results and CLI durations as reported by the students. Where a saved mochawesome report exists, its counts "
            "were re-checked and match. Runs without saved evidence are marked as such; nothing was reconstructed.")
ws["A3"] = f"Repository: {REPO_URL} (branches main and demo/defect-quantity-boundary)"
header(ws, 5, ["Run", "What was executed", "Branch", "Result", "Duration", "Evidence location", "Check of saved evidence"],
       [6, 52, 30, 30, 14, 70, 50])
for i, v in enumerate(VERIFICATION):
    body(ws, 6 + i, [v["id"], v["what"], v["branch"], v["result"], v["duration"], v["evidence"], v["checked"]])
as_table(ws, "StudentVerification", f"A5:G{5 + len(VERIFICATION)}")

OUT.parent.mkdir(parents=True, exist_ok=True)
wb.save(OUT)
print("saved", OUT, "tests:", len(CASES))

"""Charts for the presentation and the report, drawn only from the saved Cypress JSON reports.

Writes PNGs to Diagrams/charts/.
"""
from collections import Counter

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from project_data import run_stats
from testcase_catalog import CASES, MODULE, ROOT, collect_results, prefix

OUT = ROOT / "Diagrams" / "charts"
OUT.mkdir(parents=True, exist_ok=True)
REPORTS = ROOT / "Testing" / "Test_Reports"

GREEN, RED, BLUE, GREY = "#2e7d32", "#c62828", "#1565c0", "#9e9e9e"
plt.rcParams.update({"font.family": "Segoe UI", "font.size": 11, "axes.spines.top": False,
                     "axes.spines.right": False})


def family(tech: str) -> str:
    for key, name in [("Equivalence", "EP"), ("Boundary", "BVA"), ("BVA", "BVA"), ("Decision", "Decision table"),
                      ("State", "State transition"), ("API", "API (cy.request)"), ("Network", "Network (cy.intercept)"),
                      ("End-to-end", "E2E journey"), ("Regression", "Regression")]:
        if key in tech:
            return name
    return "Functional (pos./neg./validation)"


def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=200)
    plt.close(fig)
    print("wrote", name)


# 1. Results of all runs
rows = run_stats()
labels = ["Run 1\ninitial", "Run 2\nafter fixes", "Run 3\ndefect branch", "Run 4\nregression", "Run 5\nrepeat",
          "Run 6\nreverse order"]
fig, ax = plt.subplots(figsize=(9, 4.6))
p = [r["passed"] for r in rows]
f = [r["failed"] for r in rows]
ax.bar(labels, p, color=GREEN, label="Passed")
ax.bar(labels, f, bottom=p, color=RED, label="Failed")
for i, r in enumerate(rows):
    ax.text(i, r["total"] + 1.5, f"{r['passed']}/{r['total']}", ha="center", fontweight="bold")
ax.set_ylim(0, 100)
ax.set_ylabel("Tests")
ax.set_title("Cypress results per run (Chrome, headless)")
ax.legend(loc="lower right", frameon=False)
save(fig, "chart_runs.png")

# 2. Tests per technique family
fam = Counter(family(m["technique"]) for m in CASES.values())
order = sorted(fam, key=lambda k: -fam[k])
fig, ax = plt.subplots(figsize=(9, 4.6))
bars = ax.barh(order[::-1], [fam[k] for k in order[::-1]], color=BLUE)
ax.bar_label(bars, padding=3)
ax.set_xlabel("Number of tests")
ax.set_title(f"{len(CASES)} Cypress tests by design technique")
save(fig, "chart_techniques.png")

# 3. Module results: defect branch vs. after the fix
defect, _ = collect_results(REPORTS / "run3_defect_branch" / "html-report" / "index.json")
fixed, _ = collect_results(REPORTS / "run4_regression_after_fix" / "html-report" / "index.json")
mods = []
for tid in CASES:
    m = MODULE[prefix(tid)]
    if m not in mods:
        mods.append(m)
fail_d = [sum(1 for t in CASES if MODULE[prefix(t)] == m and defect[t]["state"] == "failed") for m in mods]
pass_d = [sum(1 for t in CASES if MODULE[prefix(t)] == m and defect[t]["state"] == "passed") for m in mods]
pass_f = [sum(1 for t in CASES if MODULE[prefix(t)] == m and fixed[t]["state"] == "passed") for m in mods]
fig, ax = plt.subplots(figsize=(10, 4.8))
x = range(len(mods))
w = 0.38
ax.bar([i - w / 2 for i in x], pass_d, w, color=GREY, label="Passed - defect branch (run 3)")
ax.bar([i - w / 2 for i in x], fail_d, w, bottom=pass_d, color=RED, label="Failed - defect branch (run 3)")
ax.bar([i + w / 2 for i in x], pass_f, w, color=GREEN, label="Passed - after fix (run 4)")
for i, fd in enumerate(fail_d):
    if fd:
        ax.text(i - w / 2, pass_d[i] + fd + 0.3, f"{fd} failed", ha="center", color=RED, fontsize=9, fontweight="bold")
ax.set_xticks(list(x))
ax.set_xticklabels([m.replace(" & ", " &\n").replace("journeys", "\njourneys").replace("states", "\nstates") for m in mods],
                   fontsize=9)
ax.set_ylabel("Tests")
ax.set_title("Failure demo DEF-001: results per module before and after the fix")
ax.legend(frameon=False, fontsize=9)
save(fig, "chart_before_after.png")

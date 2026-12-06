"""make_handcalc.py - build stackup-handcalc.FCStd (M3 Day 2 answer key) from stacks/*.csv.

One Spreadsheet per stack with live formulas and aliases, plus a Summary sheet that pulls
the totals from each stack sheet. Then it checks every total against stackup.py to 3 decimals.

Run in the FreeCAD Python console:
    M3_DIR = r"C:\\path\\to\\engineer-track\\M3-tolerance-stack-up"
    exec(open(M3_DIR + r"\\tools\\make_handcalc.py").read())
or headless: freecadcmd tools/make_handcalc.py
Optional: STACKS = [("S1", 0.0), ...] before exec. Saves M3_DIR/stackup-handcalc.FCStd.
"""
import csv, os, sys
import FreeCAD as App

M3_DIR = globals().get("M3_DIR") or os.path.dirname(os.path.dirname(os.path.abspath(globals().get("__file__", "tools/x.py"))))
STACKS = globals().get("STACKS") or [("S1", 0.0), ("S2", 3.0), ("S3", 0.0), ("S3-bonus", 0.0)]
if M3_DIR not in sys.path:
    sys.path.insert(0, M3_DIR)
import importlib, stackup
importlib.reload(stackup)

COLS = ["name", "sign", "nominal", "tol_plus", "tol_minus", "mean", "tol",
        "sign*nominal", "sign*mean", "tol^2", "distribution", "cpk", "sigma", "sigma^2", "contrib %"]

def read_rows(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(l for l in f if l.strip() and not l.lstrip().startswith("#")))

out = os.path.join(M3_DIR, "stackup-handcalc.FCStd")
for d in list(App.listDocuments().values()):
    if d.FileName and os.path.abspath(d.FileName) == os.path.abspath(out):
        App.closeDocument(d.Name)
doc = App.newDocument("stackup_handcalc")
summary = doc.addObject("Spreadsheet::Sheet", "Summary")
TOTALS = ["gap_nominal", "gap_mean", "wc_tol", "wc_min", "wc_max", "rss_tol", "rss_min",
          "mrss_tol", "mrss_min", "sigma_stat", "lsl", "z_lsl"]
for j, h in enumerate(["stack"] + TOTALS):
    summary.set(f"{chr(65 + j)}1", h)

failures = []
for k, (stack, lsl) in enumerate(STACKS):
    obj_name = stack.replace("-", "_")
    sh = doc.addObject("Spreadsheet::Sheet", obj_name)
    sh.Label = stack
    rows = read_rows(os.path.join(M3_DIR, "stacks", stack + ".csv"))
    n = len(rows); last = n + 1
    for j, h in enumerate(COLS):
        sh.set(f"{chr(65 + j)}1", h)
    for i, r in enumerate(rows, start=2):
        dist = (r.get("distribution") or "normal").strip().lower()
        sh.set(f"A{i}", "'" + r["name"].strip())
        sh.set(f"B{i}", str(int(r["sign"])))
        sh.set(f"C{i}", r["nominal"].strip())
        sh.set(f"D{i}", r["tol_plus"].strip())
        sh.set(f"E{i}", r["tol_minus"].strip())
        sh.set(f"F{i}", f"=C{i} + (D{i} - E{i}) / 2")          # mean (mid-limit)
        sh.set(f"G{i}", f"=(D{i} + E{i}) / 2")                  # equal bilateral tol
        sh.set(f"H{i}", f"=B{i} * C{i}")
        sh.set(f"I{i}", f"=B{i} * F{i}")
        sh.set(f"J{i}", f"=G{i} ^ 2")
        sh.set(f"K{i}", "'" + dist)
        sh.set(f"L{i}", (r.get("cpk") or "1.0").strip())
        sh.set(f"M{i}", f"=G{i} / sqrt(3)" if dist == "uniform" else f"=G{i} / (3 * L{i})")
        sh.set(f"N{i}", f"=M{i} ^ 2")
        sh.set(f"O{i}", f"=100 * N{i} / sum(N2:N{last})")
    t = last + 2                                                  # totals block
    formulas = {
        "gap_nominal": f"=sum(H2:H{last})",
        "gap_mean": f"=sum(I2:I{last})",
        "wc_tol": f"=sum(G2:G{last})",
        "wc_min": "=gap_mean - wc_tol",
        "wc_max": "=gap_mean + wc_tol",
        "rss_tol": f"=sqrt(sum(J2:J{last}))",
        "rss_min": "=gap_mean - rss_tol",
        "mrss_tol": "=1.5 * rss_tol",
        "mrss_min": "=gap_mean - mrss_tol",
        "sigma_stat": f"=sqrt(sum(N2:N{last}))",
        "lsl": str(lsl),
        "z_lsl": "=(gap_mean - lsl) / sigma_stat",
    }
    for m, (alias, fml) in enumerate(formulas.items()):
        row = t + m
        sh.set(f"A{row}", alias)
        sh.set(f"B{row}", fml)
        sh.setAlias(f"B{row}", alias)
    # summary row: cross-sheet references by label  <<S3-bonus>>.wc_min
    srow = k + 2
    summary.set(f"A{srow}", "'" + stack)
    for j, alias in enumerate(TOTALS, start=1):
        summary.set(f"{chr(65 + j)}{srow}", f"=<<{stack}>>.{alias}")
    doc.recompute()

    # ---- check against stackup.py ----
    s = stackup.Stack.from_csv(os.path.join(M3_DIR, "stacks", stack + ".csv"), name=stack, lsl=lsl)
    wc, rs, mr = s.worst_case(), s.rss(), s.rss(1.5)
    ref = {"gap_nominal": s.nominal, "gap_mean": s.mean, "wc_tol": wc["tol"], "wc_min": wc["min"],
           "wc_max": wc["max"], "rss_tol": rs["tol"], "rss_min": rs["min"], "mrss_tol": mr["tol"],
           "mrss_min": mr["min"]}
    print(f"{stack}:")
    for alias, v in ref.items():
        cell = float(getattr(sh, alias))
        ok = round(cell, 3) == round(v, 3)
        print(f"   {alias:12s} sheet {cell:9.4f}   stackup.py {v:9.4f}   {'OK' if ok else 'MISMATCH'}")
        if not ok:
            failures.append((stack, alias, cell, v))
    contrib_sheet = [float(sh.get(f"O{i}")) for i in range(2, last + 1)]
    contrib_py = list(s.contributions().values())
    print("   contributions match:", all(abs(a - b) < 0.05 for a, b in zip(contrib_sheet, contrib_py)))

doc.recompute()
doc.saveAs(out)
print("Saved", out)
print("ALL MATCH to 3 decimals" if not failures else f"MISMATCHES: {failures}")

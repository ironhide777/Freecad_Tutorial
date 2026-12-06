"""
M4 Day 4 headless check of stress linearisation along a stress classification line (SCL).

  freecadcmd -c "M4_DIR=r'<repo>/engineer-track/M4-fea'; exec(open(M4_DIR+'/tools/nozzle_linearize.py').read())"

Needs nozzle-solved.FCStd (run make_nozzle.py with SOLVE=True first).
It samples the CalculiX nodal stresses along each SCL with the tet10 shape functions
and splits every stress component into membrane and bending parts:
    membrane  sm = (1/t) * integral(s dx)
    bending   sb = (6/t^2) * integral(s * (t/2 - x) dx)      (+ at the start point, - at the end)
    peak      F  = total - (sm +/- sb) at each surface
These are the same formulas the GUI "Stress Linearization Plot" uses for one component,
so you can check the GUI numbers against this script. Writes results/nozzle-linearization.csv.
"""
import csv
import math
import os

import FreeCAD as App

M4_DIR = globals().get("M4_DIR") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = {r["name"]: float(r["value"]) for r in csv.DictReader(open(os.path.join(M4_DIR, "nozzle-params.csv")))}
ri, ro = P["shell_id"] / 2, P["shell_id"] / 2 + P["shell_t"]
rni, rno = P["nozzle_id"] / 2, P["nozzle_id"] / 2 + P["nozzle_t"]

# SCLs on the y = 0 plane (the plane through both axes, where the junction stress is highest)
SCL = {
    "far-field check (x = 0.55 Ls, opposite the nozzle)": (App.Vector(0.55 * P["shell_half_len"], 0, -ri),
                                                          App.Vector(0.55 * P["shell_half_len"], 0, -ro)),
    "shell wall beside nozzle (x = rno + 15)": (App.Vector(rno + 15, 0, ri), App.Vector(rno + 15, 0, ro)),
    "nozzle wall above junction (z = ro + 20)": (App.Vector(rni, 0, ro + 20), App.Vector(rno, 0, ro + 20)),
}
N_PTS = 41
COMP = ["xx", "yy", "zz", "xy", "xz", "yz"]

doc = App.openDocument(os.path.join(M4_DIR, "nozzle-solved.FCStd"))
res = doc.getObject("CCX_Results")
fm = res.Mesh.FemMesh
nodes = fm.Nodes
idx = {n: i for i, n in enumerate(res.NodeNumbers)}
S = {c: getattr(res, "NodeStress" + c.upper()) for c in COMP}


def tet10_value(pt, nd, comp):
    """Value of comp at pt inside the tet10 with nodes nd, or None if pt is outside."""
    c = [nodes[n] for n in nd[:4]]
    a, b, d = c[1] - c[0], c[2] - c[0], c[3] - c[0]
    det = a.dot(b.cross(d))
    q = pt - c[0]
    l1 = q.dot(b.cross(d)) / det
    l2 = a.dot(q.cross(d)) / det
    l3 = a.dot(b.cross(q)) / det
    L = [1 - l1 - l2 - l3, l1, l2, l3]
    if min(L) < -1e-4:
        return None
    val = sum(L[i] * (2 * L[i] - 1) * S[comp][idx[nd[i]]] for i in range(4))
    for m in nd[4:10]:                         # identify each mid-side node by geometry
        i, j = min(((i, j) for i in range(4) for j in range(i + 1, 4)),
                   key=lambda ij: ((c[ij[0]] + c[ij[1]]) * 0.5 - nodes[m]).Length)
        val += 4 * L[i] * L[j] * S[comp][idx[m]]
    return val


def candidates(p1, p2):
    lo = App.Vector(min(p1.x, p2.x) - 20, min(p1.y, p2.y) - 20, min(p1.z, p2.z) - 20)
    hi = App.Vector(max(p1.x, p2.x) + 20, max(p1.y, p2.y) + 20, max(p1.z, p2.z) + 20)
    out = []
    for e in fm.Volumes:
        nd = fm.getElementNodes(e)
        v = nodes[nd[0]]
        if lo.x <= v.x <= hi.x and lo.y <= v.y <= hi.y and lo.z <= v.z <= hi.z:
            out.append(nd)
    return out


def vm(s):
    xx, yy, zz, xy, xz, yz = s
    return math.sqrt(0.5 * ((xx - yy) ** 2 + (yy - zz) ** 2 + (zz - xx) ** 2) + 3 * (xy ** 2 + xz ** 2 + yz ** 2))


rows = []
for name, (p1, p2) in SCL.items():
    t = (p2 - p1).Length
    els = candidates(p1, p2)
    xs, vals = [], {c: [] for c in COMP}
    for k in range(N_PTS):
        x = t * k / (N_PTS - 1)
        pt = p1 + (p2 - p1) * (k / (N_PTS - 1))
        pt_in = p1 + (p2 - p1) * min(max(k / (N_PTS - 1), 1e-4), 1 - 1e-4)   # nudge off the surface
        for nd in els:
            if tet10_value(pt_in, nd, "xx") is not None:
                break
        else:
            raise RuntimeError(f"{name}: no element at {pt}")
        xs.append(x)
        for c in COMP:
            vals[c].append(tet10_value(pt_in, nd, c))
    lin = {}
    for c in COMP:
        v = vals[c]
        trap = lambda f: sum((f(i) + f(i + 1)) / 2 * (xs[i + 1] - xs[i]) for i in range(len(xs) - 1))
        sm = trap(lambda i: v[i]) / t
        sb = 6 / t ** 2 * trap(lambda i: v[i] * (t / 2 - xs[i]))
        lin[c] = (sm, sb, v[0], v[-1])
        rows.append([name, c, round(t, 2), round(sm, 2), round(sb, 2), round(sm + sb, 2), round(sm - sb, 2),
                     round(v[0], 2), round(v[-1], 2)])
    m_vm = vm([lin[c][0] for c in COMP])
    mb_in = vm([lin[c][0] + lin[c][1] for c in COMP])
    mb_out = vm([lin[c][0] - lin[c][1] for c in COMP])
    rows.append([name, "von Mises of linearised tensor", round(t, 2), round(m_vm, 2), "", round(mb_in, 2),
                 round(mb_out, 2), round(vm([lin[c][2] for c in COMP]), 2), round(vm([lin[c][3] for c in COMP]), 2)])
    print(f"{name}: t = {t:.1f} mm, {len(els)} candidate elements")
    for r in rows[-7:]:
        print("   ", r[1:])

out = os.path.join(M4_DIR, "results", "nozzle-linearization.csv")
with open(out, "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["SCL", "component", "t_mm", "membrane_MPa", "bending_MPa", "memb+bend_start_MPa",
                "memb-bend_end_MPa", "total_start_MPa", "total_end_MPa"])
    w.writerows(rows)
print("wrote", out)

"""
M4 Day 5 answer key: SCARA arm link, linear static (payload + self weight) and modal.

  freecadcmd -c "M4_DIR=r'<repo>/engineer-track/M4-fea'; SOLVE=True; exec(open(M4_DIR+'/tools/make_scara_link.py').read())"

Reads ../scara-params.csv (placeholders). Saves
  scara-link.FCStd         static set-up (link, fixed shoulder bore, payload force, gravity)
  scara-link-modal.FCStd   modal set-up (link + payload "slug" filling the elbow bore)
With SOLVE=True it also solves both, prints FEA vs hand calcs and writes results/scara-link.csv.
Solved files (*-solved.FCStd) are git-ignored.

Geometry: link along +X from the shoulder bore (origin) to the elbow bore (x = link_L),
width along Y, thickness along Z (gravity is -Z). Units: mm, N, MPa, t (FreeCAD internal).
"""
import csv
import math
import os
import tempfile

import FreeCAD as App
import Part
import ObjectsFem

M4_DIR = globals().get("M4_DIR") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = {r["name"]: float(r["value"]) for r in csv.DictReader(open(os.path.join(M4_DIR, "scara-params.csv")))}
SOLVE = globals().get("SOLVE", False)
if globals().get("MESH"):
    P["mesh"] = float(MESH)                 # optional override for a quick coarse run

L, W, T = P["link_L"], P["link_w"], P["link_t"]
r1, r2 = P["bore1_d"] / 2, P["bore2_d"] / 2
E, NU, RHO = P["E"], P["nu"], P["rho"]
G = 9810.0                                   # mm/s^2
F = P["payload_kg"] * 9.81 * P["dyn_factor"]  # N, vertical payload load


# ---------------------------------------------------------------- geometry
def window(x0):
    b = Part.makeBox(P["win_len"], P["win_w"], T + 2, App.Vector(x0, -P["win_w"] / 2, -1))
    vert = [e for e in b.Edges if abs(e.Vertexes[0].Z - e.Vertexes[1].Z) > 1]
    return b.makeFillet(P["win_r"], vert)


def link_shape():
    Z = App.Vector(0, 0, 1)
    s = Part.makeBox(L, W, T, App.Vector(0, -W / 2, 0))
    s = s.fuse([Part.makeCylinder(W / 2, T, App.Vector(0, 0, 0), Z),
                Part.makeCylinder(W / 2, T, App.Vector(L, 0, 0), Z)])
    s = s.cut(Part.makeCylinder(r1, T + 2, App.Vector(0, 0, -1), Z))
    s = s.cut(Part.makeCylinder(r2, T + 2, App.Vector(L, 0, -1), Z))
    s = s.cut(window(P["win1_x"])).cut(window(P["win2_x"]))
    return s.removeSplitter()


def is_cyl(f, r, x):
    return (hasattr(f.Surface, "Radius") and abs(f.Surface.Radius - r) < 1e-6
            and abs(f.Surface.Center.x - x) < 1e-6)


def fnames(obj, pred):
    return [f"Face{i + 1}" for i, f in enumerate(obj.Shape.Faces) if pred(f)]


def material(doc, an, name, rho=RHO, refs=None):
    m = ObjectsFem.makeMaterialSolid(doc, name)
    mat = m.Material
    mat.update({"Name": name, "YoungsModulus": f"{E} MPa", "PoissonRatio": str(NU),
                "Density": f"{rho} kg/m^3"})
    m.Material = mat
    if refs:
        m.References = refs
    an.addObject(m)
    return m


def base_analysis(doc, geo, kind):
    an = ObjectsFem.makeAnalysis(doc, "Analysis")
    s = ObjectsFem.makeSolverCalculiXCcxTools(doc, "CalculiX")
    s.AnalysisType = kind
    s.WorkingDir = tempfile.mkdtemp(prefix="m4_scara_")
    an.addObject(s)
    me = ObjectsFem.makeMeshGmsh(doc, "Mesh")
    me.Shape = geo
    me.ElementOrder = "2nd"
    me.HighOrderOptimize = "Optimization"
    me.CharacteristicLengthMax = f"{P['mesh']} mm"
    an.addObject(me)
    fx = ObjectsFem.makeConstraintFixed(doc, "FixedShoulderBore")
    fx.References = [(geo, f) for f in fnames(geo, lambda f: is_cyl(f, r1, 0.0))]
    an.addObject(fx)
    return an, s, me


def solve(an, s, me):
    from femmesh.gmshtools import GmshTools
    from femtools import ccxtools
    me.Document.recompute()
    GmshTools(me).create_mesh()
    fea = ccxtools.FemToolsCcx(an, s)
    fea.update_objects()
    fea.setup_working_dir(s.WorkingDir)
    fea.setup_ccx()
    msg = fea.check_prerequisites()
    if msg:
        raise RuntimeError(msg)
    fea.purge_results(); fea.write_inp_file(); fea.ccx_run(); fea.load_results()
    return [o for o in an.Group if o.isDerivedFrom("Fem::FemResultObject")]


def nearest_idx(r, me, pt):
    N = me.FemMesh.Nodes
    return r.NodeNumbers.index(min(N, key=lambda n: (N[n] - pt).Length))


# ---------------------------------------------------------------- hand calcs (beam theory)
def section(x):
    """Area and second moments (vertical bending Iy, in-plane Iz) of the link at x."""
    in_win = any(x0 <= x <= x0 + P["win_len"] for x0 in (P["win1_x"], P["win2_x"]))
    w_net = W - P["win_w"] if in_win else W
    A = w_net * T
    Iy = w_net * T ** 3 / 12                                   # bending about Y (gravity, vertical)
    Iz = T * (W ** 3 - (P["win_w"] ** 3 if in_win else 0)) / 12  # bending in the plane of motion
    return A, Iy, Iz


def hand(I_key):
    """Tip deflection per unit tip load of a stepped cantilever, unit-load method.
    Built in at the shoulder bore edge (x = r1), load at the elbow bore centre (x = L)."""
    n, x0 = 4000, r1
    dx = (L - x0) / n
    flex = 0.0
    for i in range(n):
        x = x0 + (i + 0.5) * dx
        I = section(x)[1 if I_key == "y" else 2]
        flex += (L - x) ** 2 / (E * I) * dx
    return flex                                                 # mm/N


# ---------------------------------------------------------------- build static model
doc = App.newDocument("scara_link")
geo = doc.addObject("Part::Feature", "Link")
geo.Shape = link_shape()
doc.recompute()
an, s, me = base_analysis(doc, geo, "static")
material(doc, an, "Al6061T6")
fo = ObjectsFem.makeConstraintForce(doc, "PayloadForce")
fo.References = [(geo, f) for f in fnames(geo, lambda f: is_cyl(f, r2, L))]
fo.Force = f"{F:.2f} N"
fo.Direction = (geo, fnames(geo, lambda f: f.Surface.__class__.__name__ == "Plane"
                            and abs(f.CenterOfMass.z - T) < 1e-6)[:1])
fo.Reversed = True                      # top face normal is +Z -> reversed = -Z (down)
an.addObject(fo)
gw = ObjectsFem.makeConstraintSelfWeight(doc, "Gravity")   # menu: Gravity Load
gw.GravityDirection = App.Vector(0, 0, -1)   # default 9806.65 mm/s^2
an.addObject(gw)
doc.recompute()
doc.saveAs(os.path.join(M4_DIR, "scara-link.FCStd"))
print("saved", doc.FileName)

# ---------------------------------------------------------------- build modal model
dm = App.newDocument("scara_link_modal")
link = link_shape()
slug = Part.makeCylinder(r2, T, App.Vector(L, 0, 0), App.Vector(0, 0, 1))
pieces, _ = link.generalFuse([slug])
cs = Part.CompSolid(pieces.Solids)
gm = dm.addObject("Part::Feature", "LinkWithPayload")
gm.Shape = cs
dm.recompute()
sol = sorted(range(len(cs.Solids)), key=lambda i: cs.Solids[i].Volume)   # small one = slug
i_slug, i_link = sol[0] + 1, sol[1] + 1
v_slug = cs.Solids[i_slug - 1].Volume                       # mm^3
rho_slug = P["payload_kg"] / (v_slug * 1e-9)                 # kg/m^3 so that slug mass = payload
anm, sm, mem = base_analysis(dm, gm, "frequency")
sm.EigenmodesCount = 6
sm.EigenmodeLowLimit = 0.0
sm.EigenmodeHighLimit = 1e6
material(dm, anm, "Al6061T6", refs=[(gm, f"Solid{i_link}")])
material(dm, anm, "PayloadSlug", rho=round(rho_slug, 1), refs=[(gm, f"Solid{i_slug}")])
dm.recompute()
dm.saveAs(os.path.join(M4_DIR, "scara-link-modal.FCStd"))
print("saved", dm.FileName, f"(payload slug density {rho_slug:.0f} kg/m^3 = {P['payload_kg']} kg)")

if SOLVE:
    rows = []
    m_link = geo.Shape.Volume * 1e-9 * RHO
    flex_y, flex_z = hand("y"), hand("z")
    # --- static, payload only (hand check), then payload + gravity (report)
    gw_saved = gw
    an.removeObject(gw)
    (r,) = solve(an, s, me)
    N = me.FemMesh.Nodes
    # tip deflection = mean vertical displacement of the elbow bore surface (where the load acts).
    # Do not read the far edge of the elbow eye: the tip slope x 30 mm would add ~15 %.
    bore2 = geo.Shape.getElement(fnames(geo, lambda f: is_cyl(f, r2, L))[0])
    i_bore = [r.NodeNumbers.index(n) for n in me.FemMesh.getNodesByFace(bore2)]
    tip = -sum(r.DisplacementVectors[i].z for i in i_bore) / len(i_bore)
    x_p = P["win1_x"] + P["win_len"] / 2                       # mid window 1, flange top fibre
    y_p = (W / 2 + P["win_w"] / 2) / 2
    i_p = nearest_idx(r, me, App.Vector(x_p, y_p, T))
    sx = r.NodeStressXX[i_p]
    sx_hand = F * (L - x_p) * (T / 2) / section(x_p)[1]
    vm_peak = max(r.vonMises); pk = N[r.NodeNumbers[list(r.vonMises).index(vm_peak)]]
    rows += [["static payload", "elbow bore deflection (down) [mm]", tip, F * flex_y],
             ["static payload", f"sigma_x top fibre x={x_p:.0f} [MPa]", sx, sx_hand],
             ["static payload", "peak von Mises [MPa]", vm_peak, ""]]
    print(f"nodes {me.FemMesh.NodeCount}, link mass {m_link:.3f} kg, F = {F:.2f} N")
    print(f"peak von Mises {vm_peak:.2f} MPa at ({pk.x:.1f}, {pk.y:.1f}, {pk.z:.1f})")
    an.addObject(gw_saved)
    (r2_,) = solve(an, s, me)
    tip_g = -sum(r2_.DisplacementVectors[i].z for i in i_bore) / len(i_bore)
    vm_g = max(r2_.vonMises)
    rows += [["static payload+gravity", "elbow bore deflection (down) [mm]", tip_g, ""],
             ["static payload+gravity", "peak von Mises [MPa]", vm_g, ""],
             ["static payload+gravity", "safety factor on yield", P["yield"] / vm_g, ""]]
    doc.saveAs(os.path.join(M4_DIR, "scara-link-solved.FCStd"))
    # --- modal
    res = sorted(solve(anm, sm, mem), key=lambda o: o.EigenmodeFrequency)
    Nm = mem.FemMesh.Nodes
    # hand: Rayleigh with the static tip-load shape: m_eff = M_tip + 0.2357 m_beam (beyond the fixed bore)
    m_beam = m_link
    for k, (flex, lab) in enumerate([(flex_y, "vertical (out-of-plane) bending"),
                                     (flex_z, "in-plane bending")]):
        kst = 1 / flex                                           # N/mm = 1000 N/m
        f_hand = math.sqrt(kst * 1000 / (P["payload_kg"] + 0.2357 * m_beam)) / (2 * math.pi)
        rows.append(["modal (with payload)", f"hand f, {lab} [Hz]", "", f_hand])
    i_c = nearest_idx(res[0], mem, App.Vector(L, 0, T / 2))             # centre of the payload slug
    ia = nearest_idx(res[0], mem, App.Vector(L, W / 2, T / 2))          # the two side edges of the elbow eye
    ib = nearest_idx(res[0], mem, App.Vector(L, -W / 2, T / 2))
    for k, r_ in enumerate(res[:6]):
        d = r_.DisplacementVectors[i_c]
        twist = abs(r_.DisplacementVectors[ia].z - r_.DisplacementVectors[ib].z) / 2
        dom = max("xyz", key=lambda a: abs(getattr(d, a)))
        shape = {"z": "vertical bending", "y": "in-plane bending", "x": "axial"}[dom]
        if twist > 2 * max(abs(d.x), abs(d.y), abs(d.z)):               # edges move, centre barely does
            shape = "torsion"
        rows.append(["modal (with payload)", f"mode {k + 1} [Hz] {shape}", r_.EigenmodeFrequency, ""])
    dm.saveAs(os.path.join(M4_DIR, "scara-link-modal-solved.FCStd"))
    print(f"modal nodes {mem.FemMesh.NodeCount}")
    os.makedirs(os.path.join(M4_DIR, "results"), exist_ok=True)
    with open(os.path.join(M4_DIR, "results", "scara-link.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["case", "quantity", "fea", "hand", "error_pct"])
        for c, q, a, b in rows:
            err = f"{100 * (a - b) / b:+.1f}" if a != "" and b != "" else ""
            w.writerow([c, q, f"{a:.4g}" if a != "" else "", f"{b:.4g}" if b != "" else "", err])
            print(f"{c:24s} {q:42s} FEA {a if a == '' else round(a, 4)!s:>10}  hand {b if b == '' else round(b, 4)!s:>10}  {err}")

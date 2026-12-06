"""
M4 Day 7 answer key: pin-fin heatsink, steady-state heat transfer in FreeCAD FEM + CalculiX.

  freecadcmd -c "M4_DIR=r'<repo>/engineer-track/M4-fea'; SOLVE=True; exec(open(M4_DIR+'/tools/make_heatsink.py').read())"

Reads ../heatsink-params.csv (placeholders). Saves heatsink.FCStd (baseline set-up).
With SOLVE=True it solves the baseline and the study (pin height 15/25/35 mm, h -30 % / +30 %),
writes results/heatsink.csv and saves heatsink-solved.FCStd (git-ignored).
Set CASES = ["base"] (or any of base, H15, H35, h-30, h+30) before exec to run a subset.

Quarter model: x = 0 and y = 0 are symmetry planes. In pure heat transfer a symmetry plane
is a face with NO boundary condition (adiabatic). The base underside is adiabatic too
(the component sits there); heat enters only through the patch.
Units: mm, W, K. FreeCAD heat flux unit is W/m^2, film coefficient W/m^2/K.
"""
import csv
import math
import os
import tempfile

import FreeCAD as App
import Part
import ObjectsFem

M4_DIR = globals().get("M4_DIR") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = {r["name"]: float(r["value"]) for r in csv.DictReader(open(os.path.join(M4_DIR, "heatsink-params.csv")))}
SOLVE = globals().get("SOLVE", False)
CASES = globals().get("CASES") or ["base", "H15", "H35", "h-30", "h+30"]

A2, T, D, PITCH = P["base_a"] / 2, P["base_t"], P["pin_d"], P["pitch"]
NQ = int(P["n_pins"]) // 2                      # pins per row in the quarter
TINF = P["T_amb"] + 273.15
Q_QUARTER = P["power"] / 4
PATCH = P["patch_a"] / 2
FLUX = Q_QUARTER / (PATCH * PATCH) * 1e6        # W/m^2 on the quarter patch
CENTRES = [((i + 0.5) * PITCH, (j + 0.5) * PITCH) for i in range(NQ) for j in range(NQ)]


def shape(H):
    s = Part.makeBox(A2, A2, T)
    pins = [Part.makeCylinder(D / 2, H, App.Vector(x, y, T), App.Vector(0, 0, 1)) for x, y in CENTRES]
    s = s.fuse(pins).removeSplitter()
    patch = Part.makeBox(PATCH, PATCH, 1, App.Vector(0, 0, -1)).Faces
    patch = [f for f in patch if abs(f.CenterOfMass.z) < 1e-9][0]   # 5 x 5 face at z = 0
    pieces, _ = s.generalFuse([patch])                               # imprint the patch on the underside
    return pieces.Solids[0]


def build(H, h, name):
    doc = App.newDocument(name)
    geo = doc.addObject("Part::Feature", "Heatsink")
    geo.Shape = shape(H)
    doc.recompute()
    F = geo.Shape.Faces

    def names(pred):
        return [f"Face{i + 1}" for i, f in enumerate(F) if pred(f)]

    plane = lambda f: f.Surface.__class__.__name__ == "Plane"
    c = lambda f: f.CenterOfMass
    patch = names(lambda f: plane(f) and abs(c(f).z) < 1e-6 and f.Area < PATCH ** 2 + 1e-6)
    sym = names(lambda f: plane(f) and (abs(c(f).x) < 1e-6 or abs(c(f).y) < 1e-6))
    under = names(lambda f: plane(f) and abs(c(f).z) < 1e-6)
    conv = [n for n in names(lambda f: True) if n not in sym + under]

    an = ObjectsFem.makeAnalysis(doc, "Analysis")
    s = ObjectsFem.makeSolverCalculiXCcxTools(doc, "CalculiX")
    s.AnalysisType = "thermomech"
    s.ThermoMechType = "pure heat transfer"
    s.ThermoMechSteadyState = True
    s.WorkingDir = tempfile.mkdtemp(prefix="m4_hs_")
    an.addObject(s)
    m = ObjectsFem.makeMaterialSolid(doc, "Al6061T6")
    mat = m.Material
    mat.update({"Name": "Al 6061-T6", "YoungsModulus": "68900 MPa", "PoissonRatio": "0.33",
                "Density": f"{P['rho']} kg/m^3", "ThermalConductivity": f"{P['k']} W/m/K",
                "SpecificHeat": f"{P['cp']} J/kg/K", "ThermalExpansionCoefficient": "23.6 um/m/K"})
    m.Material = mat
    an.addObject(m)
    it = ObjectsFem.makeConstraintInitialTemperature(doc, "InitialTemperature")
    it.initialTemperature = f"{TINF} K"
    an.addObject(it)
    hq = ObjectsFem.makeConstraintHeatflux(doc, "HeatInput")
    hq.References = [(geo, n) for n in patch]
    hq.ConstraintType = "DFlux"
    hq.DFlux = f"{FLUX} W/m^2"
    an.addObject(hq)
    hc = ObjectsFem.makeConstraintHeatflux(doc, "Convection")
    hc.References = [(geo, n) for n in conv]
    hc.ConstraintType = "Convection"
    hc.FilmCoef = f"{h} W/m^2/K"
    hc.AmbientTemp = f"{TINF} K"
    an.addObject(hc)
    me = ObjectsFem.makeMeshGmsh(doc, "Mesh")
    me.Shape = geo
    me.ElementOrder = "2nd"
    me.HighOrderOptimize = "Optimization"
    me.CharacteristicLengthMax = f"{P['mesh']} mm"
    an.addObject(me)
    doc.recompute()
    return doc, geo, an, s, me, conv


def hand(H, h):
    """Fin equation with corrected length Lc = H + D/4 (convecting tip) and a lumped base."""
    m_ = math.sqrt(4 * h / (P["k"] * D * 1e-3))                   # 1/m
    Lc = H + D / 4
    eta = math.tanh(m_ * Lc * 1e-3) / (m_ * Lc * 1e-3)
    A_fin = math.pi * D * Lc * 1e-6                               # m^2 per fin
    n = P["n_pins"] ** 2
    A_base = (P["base_a"] ** 2 - n * math.pi * D ** 2 / 4 + 4 * P["base_a"] * T) * 1e-6
    theta_b = P["power"] / (h * (A_base + n * eta * A_fin))
    return eta, theta_b


def face_integral(me, r, face, temp_of):
    """Area and integral of (T - Tinf) over a geometric face, exact for tri6 on flat facets:
    the corner shape functions of a 6-node triangle integrate to 0, the mid-side ones to A/3."""
    fm, area, integ = me.FemMesh, 0.0, 0.0
    for eid in fm.getFacesByFace(face):
        nd = fm.getElementNodes(eid)
        p = [NODES[i] for i in nd[:3]]
        a = (p[1] - p[0]).cross(p[2] - p[0]).Length / 2
        area += a
        integ += a / 3 * sum(temp_of[i] - TINF for i in nd[3:6])
    return area * 1e-6, integ * 1e-6                               # m^2, K.m^2


def run_case(key):
    H = P["pin_h"] + {"H15": -10, "H35": 10}.get(key, 0)
    h = P["h"] * {"h-30": 0.7, "h+30": 1.3}.get(key, 1.0)
    doc, geo, an, s, me, conv = build(H, h, f"heatsink_{key.replace('+', 'p').replace('-', 'm')}")
    if key == "base":
        doc.saveAs(os.path.join(M4_DIR, "heatsink.FCStd"))
        print("saved", doc.FileName)
    if not SOLVE:
        return None
    from femmesh.gmshtools import GmshTools
    from femtools import ccxtools
    GmshTools(me).create_mesh()
    fea = ccxtools.FemToolsCcx(an, s)
    fea.update_objects(); fea.setup_working_dir(s.WorkingDir); fea.setup_ccx()
    msg = fea.check_prerequisites()
    if msg:
        raise RuntimeError(msg)
    fea.purge_results(); fea.write_inp_file(); fea.ccx_run(); fea.load_results()
    (r,) = [o for o in an.Group if o.isDerivedFrom("Fem::FemResultObject")]
    temp = dict(zip(r.NodeNumbers, r.Temperature))
    global NODES
    NODES = me.FemMesh.Nodes                                     # build the node dict once (slow property)
    t_max = max(r.Temperature) - 273.15
    # energy balance: heat convected = h * integral(T - Tinf) dA over every convecting face
    q_out, fins, a_mesh, a_geo = 0.0, {}, 0.0, 0.0
    for n in conv:
        f = geo.Shape.getElement(n)
        a, integ = face_integral(me, r, f, temp)
        q_out += h * integ
        a_mesh += a; a_geo += f.Area * 1e-6
        bb = f.BoundBox
        if bb.ZMax > T + 1e-6:                                   # pin side or pin tip
            key_c = (round((bb.XMin + bb.XMax) / 2, 3), round((bb.YMin + bb.YMax) / 2, 3))
            fa = fins.setdefault(key_c, [0.0, 0.0, []])
            fa[0] += a; fa[1] += h * integ
            if not (f.Surface.__class__.__name__ == "Plane"):   # side face: collect root-circle nodes
                fa[2] += [temp[i] for i in me.FemMesh.getNodesByFace(f)
                          if abs(NODES[i].z - T) < 1e-6]
    # fin nearest the heat source (centre at pitch/2, pitch/2)
    c0 = min(fins, key=lambda k_: k_[0] + k_[1])
    a0, q0, root = fins[c0]
    theta_root = sum(root) / len(root) - TINF
    eta_fea = q0 / (h * a0 * theta_root)
    eta_h, theta_b_hand = hand(H, h)
    # base temperature: mean over the patch nodes (where the component sits)
    pf = [geo.Shape.getElement(n) for n in ["Face%d" % (i + 1) for i, f in enumerate(geo.Shape.Faces)
          if f.Surface.__class__.__name__ == "Plane" and abs(f.CenterOfMass.z) < 1e-6 and f.Area < PATCH ** 2 + 1e-6]]
    pn = me.FemMesh.getNodesByFace(pf[0])
    t_patch = sum(temp[i] for i in pn) / len(pn) - 273.15
    mass = geo.Shape.Volume * 4 * 1e-9 * P["rho"]
    row = dict(case=key, pin_h_mm=H, h_W_m2K=round(h, 1), nodes=me.FemMesh.NodeCount,
               T_max_C=round(t_max, 2), T_patch_mean_C=round(t_patch, 2),
               T_base_hand_C=round(P["T_amb"] + theta_b_hand, 2),
               Q_in_quarter_W=Q_QUARTER, Q_conv_quarter_W=round(q_out, 4),
               balance_err_pct=round(100 * (q_out - Q_QUARTER) / Q_QUARTER, 2),
               facet_area_err_pct=round(100 * (a_mesh - a_geo) / a_geo, 2),
               eta_fin_fea=round(eta_fea, 4), eta_fin_hand=round(eta_h, 4),
               mass_full_g=round(mass * 1000, 1))
    print("ROW", row)
    if key == "base":
        doc.saveAs(os.path.join(M4_DIR, "heatsink-solved.FCStd"))
    App.closeDocument(doc.Name)
    return row


rows = [x for x in (run_case(k) for k in CASES) if x]
if rows:
    out = os.path.join(M4_DIR, "results", "heatsink.csv")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    old = []
    if os.path.exists(out):
        old = [o for o in csv.DictReader(open(out)) if o["case"] not in CASES]
    order = ["base", "H15", "H35", "h-30", "h+30"]
    allrows = sorted(old + rows, key=lambda o: order.index(o["case"]) if o["case"] in order else 99)
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(allrows)
    print("wrote", out)

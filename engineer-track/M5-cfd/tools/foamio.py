"""Tiny pure-Python reader for ASCII OpenFOAM meshes and fields (no numpy, no function objects).
Used by foam_valve.py and foam_coldplate.py. Why: the Debian/Ubuntu apt build of OpenFOAM v1912 used
for the sandbox check crashes in every function object ("error in IOstream sha1"), so the scripts
post-process the written fields themselves. Newer OpenFOAM (the one CfdOF installs) does not need this.
"""
import os, re

def _body(path):
    txt = open(path).read()
    txt = re.sub(r"/\*.*?\*/", "", txt, flags=re.S)
    txt = re.sub(r"//[^\n]*", "", txt)
    i = txt.find("FoamFile"); j = txt.find("}", i)
    return txt[j + 1:] if i >= 0 else txt

def _list_start(s):
    m = re.search(r"(\d+)\s*\(", s)
    return int(m.group(1)), m.end()

def read_points(case):
    s = _body(os.path.join(case, "constant/polyMesh/points"))
    n, k = _list_start(s)
    v = re.findall(r"\(([^()]*)\)", s[k:])[:n]
    return [tuple(map(float, t.split())) for t in v]

def read_faces(case):
    s = _body(os.path.join(case, "constant/polyMesh/faces"))
    n, k = _list_start(s)
    v = re.findall(r"\d+\(([^()]*)\)", s[k:])[:n]
    return [tuple(map(int, t.split())) for t in v]

def read_labels(case, name):
    s = _body(os.path.join(case, "constant/polyMesh", name))
    n, k = _list_start(s)
    return list(map(int, s[k:].split(")")[0].split()))[:n]

def read_boundary(case):
    s = _body(os.path.join(case, "constant/polyMesh/boundary"))
    out = {}
    for m in re.finditer(r"(\w+)\s*\{([^}]*)\}", s):
        d = dict(re.findall(r"(\w+)\s+([^;]+);", m.group(2)))
        if "nFaces" in d:
            out[m.group(1)] = (int(d["startFace"]), int(d["nFaces"]), d.get("type"))
    return out

def _values(s, n_default):
    """parse 'uniform X' or 'nonuniform List<..> N ( ... )' at the start of s"""
    s = s.lstrip()
    if s.startswith("uniform"):
        v = s[7:].split(";")[0].strip()
        val = tuple(map(float, v.strip("()").split())) if v.startswith("(") else float(v)
        return [val] * n_default
    n, k = _list_start(s)
    rest = s[k:]
    if rest.lstrip().startswith("("):
        v = re.findall(r"\(([^()]*)\)", rest)[:n]
        return [tuple(map(float, t.split())) for t in v]
    return list(map(float, rest.split(")")[0].split()))[:n]

def read_field(case, time, name, n_cells, boundary):
    s = _body(os.path.join(case, str(time), name))
    i = s.find("internalField")
    internal = _values(s[i + len("internalField"):], n_cells)
    bf = {}
    b = s[s.find("boundaryField"):]
    for patch, (start, nf, typ) in boundary.items():
        m = re.search(r"\b" + patch + r"\s*\{", b)
        if not m:
            continue
        blk = b[m.end(): b.find("}", m.end())]
        vm = re.search(r"(?<![A-Za-z])value\s+", blk)
        if vm:
            bf[patch] = _values(blk[vm.end():], nf)
    return internal, bf

def latest_time(case):
    ts = [d for d in os.listdir(case) if re.fullmatch(r"[0-9.e+-]+", d) and float(d) > 0]
    return max(ts, key=float)

def face_geom(pts, face):
    """area vector and centre of a polygon (fan triangulation about the vertex mean)"""
    n = len(face); c = [sum(pts[i][k] for i in face) / n for k in range(3)]
    ax = ay = az = 0.0
    for a, b in zip(face, face[1:] + face[:1]):
        u = [pts[a][k] - c[k] for k in range(3)]; v = [pts[b][k] - c[k] for k in range(3)]
        ax += 0.5 * (u[1] * v[2] - u[2] * v[1]); ay += 0.5 * (u[2] * v[0] - u[0] * v[2]); az += 0.5 * (u[0] * v[1] - u[1] * v[0])
    return (ax, ay, az), c

class Mesh:
    def __init__(self, case):
        self.case = case
        self.pts = read_points(case); self.faces = read_faces(case)
        self.owner = read_labels(case, "owner"); self.nei = read_labels(case, "neighbour")
        self.nCells = max(self.owner) + 1; self.nInt = len(self.nei)
        self.boundary = read_boundary(case)

    def field(self, name, time=None):
        return read_field(self.case, time or latest_time(self.case), name, self.nCells, self.boundary)

    def plane_faces(self, axis, x0, tol=1e-7):
        """internal faces lying in the plane coordinate[axis] = x0"""
        out = []
        for f in range(self.nInt):
            fc = self.faces[f]
            if all(abs(self.pts[i][axis] - x0) < tol for i in fc):
                out.append(f)
        return out

    def plane_average(self, faces, cellvals, axis, weights=None):
        """area-weighted mean of a cell field on internal faces (linear owner/neighbour interpolation)"""
        s = sa = 0.0
        for f in faces:
            a, _ = face_geom(self.pts, self.faces[f]); A = abs(a[axis])
            v = 0.5 * (cellvals[self.owner[f]] + cellvals[self.nei[f]])
            wgt = A if weights is None else weights(f, A)
            s += v * wgt; sa += wgt
        return s / sa, sa

    def patch_faces(self, patch):
        st, n, _ = self.boundary[patch]; return range(st, st + n)

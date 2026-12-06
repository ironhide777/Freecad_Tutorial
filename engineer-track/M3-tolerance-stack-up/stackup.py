"""stackup.py - 1D tolerance stack-up engine (worst case, RSS, modified RSS, Monte Carlo).

Part of the FreeCAD Engineer Track, M3. Later reused as the core of the M8 workbench.
Works in the FreeCAD Python console or plain Python 3 (needs numpy; matplotlib only for plots).

Usage:
    from stackup import Stack
    s = Stack.from_csv("stacks/S1.csv", lsl=0.0)
    print(s.report())
    s.plot("results/S1")

CSV columns: name,sign,nominal,tol_plus,tol_minus,distribution,cpk,shift
Lines starting with '#' are comments.
"""
import csv
import math
from dataclasses import dataclass, field

import numpy as np


@dataclass
class Dim:
    name: str
    sign: int
    nominal: float
    tol_plus: float
    tol_minus: float
    distribution: str = "normal"
    cpk: float = 1.0
    shift: float = 0.0

    @property
    def mean(self):
        """Mid-limit value (unequal limits converted to mean +/- equal bilateral)."""
        return self.nominal + (self.tol_plus - self.tol_minus) / 2.0

    @property
    def tol(self):
        """Equal bilateral tolerance about the mean."""
        return (self.tol_plus + self.tol_minus) / 2.0

    @property
    def sigma(self):
        """Std. dev.: normal -> tol / (3*Cpk); uniform -> tol / sqrt(3)."""
        if self.distribution == "uniform":
            return self.tol / math.sqrt(3.0)
        return self.tol / (3.0 * self.cpk)

    def sample(self, n, rng):
        mu = self.mean + self.shift
        if self.distribution == "uniform":
            return rng.uniform(mu - self.tol, mu + self.tol, n)
        return rng.normal(mu, self.sigma, n)


@dataclass
class Stack:
    name: str
    dims: list = field(default_factory=list)
    lsl: float = None  # lower spec limit on the gap
    usl: float = None  # upper spec limit on the gap

    # ---------- input ----------
    @classmethod
    def from_csv(cls, path, name=None, lsl=None, usl=None):
        with open(path, newline="") as f:
            rows = [r for r in f if r.strip() and not r.lstrip().startswith("#")]
        dims = []
        for r in csv.DictReader(rows):
            dims.append(Dim(
                name=r["name"].strip(),
                sign=int(r["sign"]),
                nominal=float(r["nominal"]),
                tol_plus=float(r["tol_plus"]),
                tol_minus=float(r["tol_minus"]),
                distribution=(r.get("distribution") or "normal").strip().lower(),
                cpk=float(r.get("cpk") or 1.0),
                shift=float(r.get("shift") or 0.0),
            ))
        return cls(name or path.rsplit("/", 1)[-1].rsplit(".", 1)[0], dims, lsl, usl)

    # ---------- analytical ----------
    @property
    def nominal(self):
        return sum(d.sign * d.nominal for d in self.dims)

    @property
    def mean(self):
        return sum(d.sign * d.mean for d in self.dims)

    def worst_case(self):
        t = sum(d.tol for d in self.dims)
        return {"mean": self.mean, "tol": t, "min": self.mean - t, "max": self.mean + t}

    def rss(self, factor=1.0):
        """RSS assuming each tolerance = +/-3 sigma. factor=1.5 gives modified (Bender) RSS."""
        t = factor * math.sqrt(sum(d.tol ** 2 for d in self.dims))
        return {"mean": self.mean, "tol": t, "min": self.mean - t, "max": self.mean + t}

    def contributions(self):
        """Percent contribution of each dim to the variance (statistical sensitivity)."""
        var = [d.sigma ** 2 for d in self.dims]
        tot = sum(var) or 1.0
        return {d.name: 100.0 * v / tot for d, v in zip(self.dims, var)}

    # ---------- Monte Carlo ----------
    def monte_carlo(self, n=200_000, seed=1):
        rng = np.random.default_rng(seed)
        gap = np.zeros(n)
        for d in self.dims:
            gap += d.sign * d.sample(n, rng)
        out = {"n": n, "mean": gap.mean(), "sigma": gap.std(ddof=1),
               "min": gap.min(), "max": gap.max(), "samples": gap}
        bad = np.zeros(n, dtype=bool)
        if self.lsl is not None:
            bad |= gap < self.lsl
        if self.usl is not None:
            bad |= gap > self.usl
        out["ppm_out"] = 1e6 * bad.mean()
        return out

    # ---------- output ----------
    def report(self, n=200_000, seed=1):
        wc, rs, mr, mc = self.worst_case(), self.rss(), self.rss(1.5), self.monte_carlo(n, seed)
        lines = [f"Stack {self.name}  (nominal gap {self.nominal:.4f}, mean {self.mean:.4f})",
                 f"  spec: LSL={self.lsl}  USL={self.usl}",
                 f"  Worst case : {wc['min']:.4f} .. {wc['max']:.4f}  (+/-{wc['tol']:.4f})",
                 f"  RSS        : {rs['min']:.4f} .. {rs['max']:.4f}  (+/-{rs['tol']:.4f})",
                 f"  MRSS (1.5) : {mr['min']:.4f} .. {mr['max']:.4f}  (+/-{mr['tol']:.4f})",
                 f"  Monte Carlo: mean {mc['mean']:.4f}, sigma {mc['sigma']:.4f}, "
                 f"range {mc['min']:.4f} .. {mc['max']:.4f}, out of spec {mc['ppm_out']:.0f} ppm (n={n}, seed={seed})",
                 "  Contribution:"]
        for k, v in sorted(self.contributions().items(), key=lambda kv: -kv[1]):
            lines.append(f"    {v:6.1f} %  {k}")
        return "\n".join(lines)

    def plot(self, prefix, n=200_000, seed=1):
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        mc = self.monte_carlo(n, seed)
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.hist(mc["samples"], bins=100, color="#4a7bb7")
        for x, lab in ((self.lsl, "LSL"), (self.usl, "USL")):
            if x is not None:
                ax.axvline(x, color="red", ls="--"); ax.text(x, ax.get_ylim()[1] * 0.9, lab, color="red")
        wc = self.worst_case()
        for x in (wc["min"], wc["max"]):
            ax.axvline(x, color="black", ls=":")
        ax.set_title(f"{self.name}: Monte Carlo gap (WC limits dotted), {mc['ppm_out']:.0f} ppm out")
        ax.set_xlabel("gap [mm]")
        fig.tight_layout(); fig.savefig(f"{prefix}-hist.png", dpi=120); plt.close(fig)

        c = sorted(self.contributions().items(), key=lambda kv: kv[1])
        fig, ax = plt.subplots(figsize=(7, 0.5 * len(c) + 1.5))
        ax.barh([k for k, _ in c], [v for _, v in c], color="#d98c3a")
        ax.set_xlabel("% contribution to variance"); ax.set_title(f"{self.name}: contributors")
        fig.tight_layout(); fig.savefig(f"{prefix}-contrib.png", dpi=120); plt.close(fig)


if __name__ == "__main__":
    import sys
    path = sys.argv[1] if len(sys.argv) > 1 else "stacks/S1.csv"
    lsl = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    print(Stack.from_csv(path, lsl=lsl).report())

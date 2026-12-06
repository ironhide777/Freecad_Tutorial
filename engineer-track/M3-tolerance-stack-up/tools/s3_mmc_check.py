"""s3_mmc_check.py - what the MMC bonus really does in stack S3 (stem radial clearance).

stackup.py treats every row as independent. The MMC bonus is NOT independent: it only grows
when the bore grows. This script samples the parts the way they are made, then applies two
inspection rules to the same parts:
  RFS-style : bore axis offset |e| <= t/2                      (bonus not allowed)
  MMC       : |e| <= (t + bonus)/2, bonus = actual bore dia - MMC dia
and reports the clearance of the ACCEPTED parts plus the scrap rate of each rule.

Run in the FreeCAD Python console:
    M3_DIR = r"C:\\path\\to\\engineer-track\\M3-tolerance-stack-up"
    exec(open(M3_DIR + r"\\tools\\s3_mmc_check.py").read())
or headless: freecadcmd tools/s3_mmc_check.py
Writes results/S3-mmc-check.txt. All numbers are PLACEHOLDERS that match stacks/S3.csv.
"""
import os
import numpy as np

M3_DIR = globals().get("M3_DIR") or os.path.dirname(os.path.dirname(os.path.abspath(globals().get("__file__", "tools/x.py"))))
N = int(globals().get("N", 1_000_000))

# ---- drawing values (diameters, mm) - keep in step with stacks/S3.csv ----
BORE_MMC, BORE_LMC = 20.14, 20.19      # bonnet guide bore 20.14 +0.05/0  (hole: MMC = smallest)
STEM_MAX, STEM_MIN = 20.00, 19.96      # stem 20.00 0/-0.04             (shaft: MMC = largest)
POS_T = 0.06                           # position dia 0.06 (M) | A | B
FLOAT = 0.02                           # register float, radial +/- (uniform)
RUNOUT_R = 0.01                        # stem runout 0.02 FIM -> +/-0.01 radial
# ---- process model (same as S3.csv: normal Cpk 1.0 -> sigma = tol/3, stem Cpk 1.33) ----
rng = np.random.default_rng(1)
bore_d = rng.normal((BORE_MMC + BORE_LMC) / 2, (BORE_LMC - BORE_MMC) / 2 / 3, N)
stem_d = rng.normal((STEM_MAX + STEM_MIN) / 2, (STEM_MAX - STEM_MIN) / 2 / (3 * 1.33), N)
e = rng.normal(0.0, POS_T / 2 / 3, N)          # bore axis offset toward the stem's worst side
f = rng.uniform(-FLOAT, FLOAT, N)
g = rng.normal(0.0, RUNOUT_R / 3, N)
clear = bore_d / 2 - stem_d / 2 - e - f - g    # physical radial clearance (rule-independent)

size_ok = (bore_d >= BORE_MMC) & (bore_d <= BORE_LMC) & (stem_d >= STEM_MIN) & (stem_d <= STEM_MAX)
bonus = np.clip(bore_d - BORE_MMC, 0, None)
ok_rfs = size_ok & (np.abs(e) <= POS_T / 2)
ok_mmc = size_ok & (np.abs(e) <= (POS_T + bonus) / 2)

vc = BORE_MMC - POS_T                          # virtual condition of the bore (constant with MMC)
wc_true = vc / 2 - STEM_MAX / 2 - FLOAT - RUNOUT_R
lines = [
    "S3 MMC bonus check (PLACEHOLDER values, n=%d, seed 1)" % N,
    "  Bore virtual condition VC = MMC - t = %.2f - %.2f = %.2f mm" % (BORE_MMC, POS_T, vc),
    "  True worst-case clearance with MMC = VC/2 - stem_max/2 - float - runout = %.4f mm" % wc_true,
    "  Max bonus = LMC - MMC = %.2f mm -> position zone grows from dia %.2f to dia %.2f" % (BORE_LMC - BORE_MMC, POS_T, POS_T + BORE_LMC - BORE_MMC),
    "  Example: bore measured 20.17 -> bonus 0.03 -> allowed position dia %.2f (radial %.3f)" % (POS_T + 0.03, (POS_T + 0.03) / 2),
    "           inner boundary radius = 20.17/2 - %.3f = %.3f = VC/2 (never below it)" % ((POS_T + 0.03) / 2, 20.17 / 2 - (POS_T + 0.03) / 2),
    "",
    "  rule          accepted   scrap ppm   min clearance of accepted   clearance<=0 ppm (accepted)",
]
for lab, ok in (("all made", np.ones(N, bool)), ("RFS (no bonus)", ok_rfs), ("MMC (bonus)", ok_mmc)):
    acc = ok.mean()
    lines.append("  %-14s %8.4f %%  %9.0f   %10.4f mm               %6.1f" % (
        lab, 100 * acc, 1e6 * (1 - acc), clear[ok].min(), 1e6 * (clear[ok] <= 0).sum() / max(ok.sum(), 1)))
lines.append("  Extra parts the bonus saves: %.0f ppm of production, with no part below %.4f mm clearance" % (
    1e6 * (ok_mmc.mean() - ok_rfs.mean()), wc_true))
txt = "\n".join(lines)
print(txt)
os.makedirs(os.path.join(M3_DIR, "results"), exist_ok=True)
with open(os.path.join(M3_DIR, "results", "S3-mmc-check.txt"), "w") as fh:
    fh.write(txt + "\n")

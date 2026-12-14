"""Plot the proved five-pair formulas; no simulation or fitted constants."""
from pathlib import Path
import json
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
plt.rcParams.update({"font.size": 10, "axes.spines.top": False,
                     "axes.spines.right": False, "pdf.fonttype": 42})
fig, axes = plt.subplots(1, 2, figsize=(10.2, 3.8),
                         gridspec_kw={"width_ratios": [1, 1.4]})
ax = axes[0]
pos = {"A": (-1., 0.), "B": (1., 0.), "P": (0., .84), "Q": (0., -.84)}
for u, v in [("A", "P"), ("P", "B"), ("A", "Q"), ("Q", "B")]:
    ax.plot([pos[u][0], pos[v][0]], [pos[u][1], pos[v][1]],
            color="#256a8a", lw=3, zorder=1)
ax.plot([0, 0], [-.84, .84], color="#c56824", lw=3, ls="--", zorder=1)
for name, (x, y) in pos.items():
    ax.scatter([x], [y], s=560, c="#f3f6f8", edgecolors="#19344c", zorder=2)
    ax.text(x, y, name, ha="center", va="center", weight="bold", zorder=3)
ax.text(-1.16, -.25, "2 qubits", ha="center", fontsize=9)
ax.text(1.16, -.25, "2 qubits", ha="center", fontsize=9)
ax.text(.22, .89, "3 qubits", fontsize=9)
ax.text(.22, -.92, "3 qubits", fontsize=9)
ax.text(.08, .02, "weak pair\nentropy ε", color="#a75319", fontsize=9)
ax.text(0, -1.26, "Four fixed pairs: entropy t, variance T\nMinimum cut entropy H = 2t", ha="center", fontsize=9)
ax.set(xlim=(-1.5, 1.5), ylim=(-1.48, 1.2), title="Five pairs attain the sharp constant")
ax.set_aspect("equal")
ax.axis("off")

p = np.logspace(-200, -8, 1000)
eps = -p*np.log(p)-(1-p)*np.log1p(-p)
V = p*(1-p)*(np.log1p(-p)-np.log(p))**2
T = 3/16*math.log(3)**2
uniform = T*V/(4*T+V)
# This rationalized expression avoids cancellation when V is tiny.
tail = T*V/(2*T+V+np.sqrt(4*T*T+V*V))
denom = eps*np.log(1/eps)
ax = axes[1]
ax.plot(eps, uniform/denom, color="#156d80", lw=2, label="Exact uniform squared error")
ax.plot(eps, tail/denom, color="#8a568b", ls=":", lw=2, label="Normalized covariance tail")
ax.axhline(.25, color="#c56824", ls="--", lw=1.5, label="Proved limit 1/4")
ax.set_xscale("log")
ax.set_xticks([1e-200, 1e-150, 1e-100, 1e-50, 1e-7])
ax.set(xlabel="Entropy excess ε (nats)", ylabel="Error / [ε log(1/ε)]",
       title="Both errors approach the optimal coefficient")
ax.legend(frameon=False, loc="upper left", fontsize=8.5)
ax.grid(alpha=.15)
fig.tight_layout(w_pad=2.2)
for ext in ["pdf", "png"]:
    fig.savefig(ROOT/"figures"/("two_helper_sharpness."+ext), dpi=190, bbox_inches="tight")
plt.close(fig)
receipt = {"kind": "plot of exact proved formulas", "fixed_pair_probability": .25,
           "p_min": float(p.min()), "p_max": float(p.max()),
           "points": len(p), "uniform_formula": "T*V/(4*T+V), valid here because V<=3*T",
           "tail_formula": "(2*T+V-sqrt(4*T*T+V*V))/4, rationalized for stability",
           "max_V_over_T": float((V/T).max()), "limit": .25,
           "ratio_at_smallest_p": float((uniform/denom)[0])}
assert receipt["max_V_over_T"] <= 3
(ROOT/"evidence"/"two-helper-figure.json").write_text(json.dumps(receipt, indent=2)+"\n")
print(json.dumps(receipt))

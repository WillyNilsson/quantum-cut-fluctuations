"""Optional matrix diagnostics and reproducible research figure.

NumPy is used only here, not in the default exact checker. These floating-point
experiments are error detectors, never evidence of a universal theorem.
"""
import json
import math
from pathlib import Path
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from verify import lattice_closure


def cut_vector(psi, h, mask):
    n = h+2
    side = [0]+[k+1 for k in range(h) if mask & (1 << k)]
    rest = [k for k in range(n) if k not in side]
    perm = side+rest
    x = psi.reshape([2]*n).transpose(perm).reshape(2**len(side),-1)
    rho = x @ x.conj().T
    p, u = np.linalg.eigh(rho)
    positive = p > 1e-13
    entropy = float(-sum(p[positive]*np.log(p[positive])))
    logs = np.zeros_like(p)
    logs[positive] = -np.log(p[positive])
    kx = (u*logs) @ u.conj().T @ x
    kv = kx.reshape([2]*n).transpose(np.argsort(perm)).reshape(-1)
    return entropy, kv-entropy*psi


def check_state(h, noise, seed):
    rng = np.random.default_rng(seed)
    n = 2**(h+2)
    base = np.zeros(n,dtype=complex)
    base[0] = math.sqrt(.3)
    base[(1 << (h+1)) + 1] = math.sqrt(.7)
    perturb = rng.normal(size=n)+1j*rng.normal(size=n)
    perturb /= np.linalg.norm(perturb)
    psi = base+noise*perturb
    psi /= np.linalg.norm(psi)
    data = [cut_vector(psi,h,s) for s in range(1 << h)]
    f = np.array([x[0] for x in data])
    vec = {s:data[s][1] for s in range(1 << h)}
    minimum = float(min(f))
    gaps = f-minimum
    eps = float(np.quantile(gaps,.6)+1e-12)
    family = {s for s in range(1 << h) if gaps[s] <= eps}
    lattice = lattice_closure(family)
    ch = max(h,h*h//4)
    eta = ch*eps
    assert 0 < eta <= .25
    assert max(gaps[s] for s in lattice) <= eta+1e-10
    bottom = (1 << h)-1
    top = 0
    for s in lattice:
        bottom &= s
        top |= s
    classes = {}
    order = sorted(lattice)
    for k in range(h):
        if (top & (1 << k)) and not (bottom & (1 << k)):
            profile = tuple(bool(s & (1 << k)) for s in order)
            classes.setdefault(profile,0)
            classes[profile] |= 1 << k
    increments = []
    for block in classes.values():
        principal = (1 << h)-1
        for s in order:
            if s & block:
                principal &= s
        minus = principal & ~block
        assert principal in lattice and minus in lattice
        increments.append((block,vec[principal]-vec[minus]))
    max_logd = max(2*(1+s.bit_count())*math.log(2) for s in lattice)
    kappa = 14*math.sqrt(2*eta*(1+max_logd+math.log(1/(2*eta))))
    bound = max(len(classes)-1,0)*kappa
    errors = []
    for s in order:
        w = vec[bottom].copy()
        for block,diff in increments:
            if s & block:
                w += diff
        errors.append(float(np.linalg.norm(vec[s]-w)))
    assert max(errors) <= bound+1e-9
    matrix = np.stack([vec[s] for s in order])
    gram = matrix.conj() @ matrix.T
    eigenvalues = np.linalg.eigvalsh(gram.real)[::-1]
    tail = float(sum(eigenvalues[len(classes)+1:]))
    assert tail <= len(order)*bound*bound+1e-9
    worst_defect = max(float(np.linalg.norm(vec[s]+vec[t]-vec[s&t]-vec[s|t]))
                       for s in order for t in order)
    assert worst_defect <= kappa+1e-9
    for i,s in enumerate(order):
        assert max(abs(gram[i].imag)) <= np.linalg.norm(vec[s])*kappa+1e-9
    return {"helpers":h,"noise_amplitude":noise,"seed":seed,
            "near_minimum_count":len(family),"lattice_count":len(lattice),
            "membership_classes":len(classes),"epsilon":eps,
            "maximum_reconstruction_error":max(errors),"proved_error_bound":bound,
            "actual_normalized_covariance_tail":max(0,tail/len(order)),
            "modular_defect_observed":worst_defect,"modular_defect_bound":kappa}


def figure():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from verify import complete_bipartite_case
    complete_bipartite_case(3,3)
    idx = [(i,j) for i in range(3) for j in range(3)]
    gram = np.array([[4*(i==k and j==l)+2*(i==k)+2*(j==l)+3 for k,l in idx]
                     for i,j in idx])
    p = np.logspace(-32,-4,500)
    w = -p*np.log(p)-(1-p)*np.log1p(-p)
    eps = 2*w
    var = p*(1-p)*(np.log1p(-p)-np.log(p))**2
    ratio = (8*var/9)/(eps*np.log(1/eps))
    plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False})
    fig,ax = plt.subplots(1,2,figsize=(10,3.8),gridspec_kw={"width_ratios":[1,1.35]})
    im = ax[0].imshow(gram,cmap="Blues",vmin=0,vmax=11)
    for i in range(9):
        for j in range(9):
            ax[0].text(j,i,str(gram[i,j]),ha="center",va="center",fontsize=8,
                       color="white" if gram[i,j]>8 else "#16324f")
    ax[0].set_xticks(range(9),[f"{i+1}{j+1}" for i,j in idx],fontsize=8)
    ax[0].set_yticks(range(9),[f"{i+1}{j+1}" for i,j in idx],fontsize=8)
    ax[0].set_title("Nine selected cuts: covariance divided by V")
    ax[1].plot(eps,ratio,color="#156d80",lw=2,label="Exact normalized covariance tail")
    ax[1].axhline(4/9,color="#b55e35",ls="--",label="Limit 4/9")
    ax[1].set_xscale("log")
    ax[1].set_xlabel("Entropy excess ε (nats)")
    ax[1].set_ylabel("(8V/9) / [ε log(1/ε)]")
    ax[1].set_title("The logarithmic scale is necessary")
    ax[1].legend(frameon=False,loc="upper left",fontsize=9)
    ax[1].grid(alpha=.15)
    fig.tight_layout(w_pad=2.3)
    out = ROOT/"figures";out.mkdir(exist_ok=True)
    for ext in ["pdf","png"]:
        fig.savefig(out/("covariance_sharpness."+ext),dpi=180,bbox_inches="tight")
    plt.close(fig)


def main():
    rows = [check_state(h,noise,9100+100*h+i) for h in [2,3,4]
            for i,noise in enumerate([.0001,.0005,.003,.01,.03])]
    result = {"kind":"floating-point diagnostics only","numpy":np.__version__,
              "positive_eigenvalue_threshold":1e-13,"states_checked":len(rows),"results":rows}
    (ROOT/"evidence"/"quantum-diagnostics.json").write_text(json.dumps(result,indent=2)+"\n")
    figure()
    print(json.dumps({"states_checked":len(rows),"all_bounds_passed":True,"figure_created":True}))


if __name__ == "__main__":
    main()

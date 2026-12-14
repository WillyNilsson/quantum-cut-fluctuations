"""Direct quantum diagnostics for the averaged conditional-information theorem.

These finite floating-point checks are error detectors, not proofs. Both pure
and mixed states are represented by a factor X with rho = X X*, so a mixed
state's purifier never increases the dimensions of the measured cut sides.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RNG = np.random.default_rng(2026121403)


def binary_entropy(p):
    return -p * np.log(p) - (1 - p) * np.log1p(-p)


def cut_data(factor, h):
    n = h + 2
    rank = factor.shape[1]
    rows = []
    for mask in range(1 << h):
        keep = [0] + [j + 1 for j in range(h) if mask & (1 << j)]
        rest = [j for j in range(n) if j not in keep]
        order = keep + rest + [n]
        matrix = factor.reshape([2] * n + [rank]).transpose(order)
        matrix = matrix.reshape(1 << len(keep), -1)
        rho = matrix @ matrix.conj().T
        values, basis = np.linalg.eigh(rho)
        assert values.min() > -1e-12
        values = np.maximum(values, 0)
        logarithms = np.zeros_like(values)
        support = values > 1e-13
        logarithms[support] = -np.log(values[support])
        entropy = float(values @ logarithms)
        acted = (basis * logarithms) @ basis.conj().T @ matrix
        acted = acted.reshape([2] * n + [rank]).transpose(np.argsort(order))
        vector = acted.reshape(factor.shape) - entropy * factor
        rows.append((entropy, vector.reshape(-1)))
    return np.array([x[0] for x in rows]), np.stack([x[1] for x in rows])


def checked(label, factor, h):
    factor = factor / np.linalg.norm(factor)
    f, vectors = cut_data(factor, h)
    count = 1 << h
    deficit = float(f.mean() - (f[0] + f[-1]) / 2)
    complement_cmi = f + f[::-1] - f[0] - f[-1]
    assert complement_cmi.min() > -2e-10
    assert abs(deficit - complement_cmi.mean() / 2) < 2e-12
    walsh = np.array([[(-1) ** ((j & s).bit_count())
                       for s in range(count)] for j in range(count)])
    coefficients = walsh @ vectors / count
    low = [j for j in range(count) if j.bit_count() <= 1]
    high = [j for j in range(count) if j.bit_count() >= 2]
    residual = float(np.linalg.norm(coefficients[high]) ** 2)
    approximation = walsh[:, low] @ coefficients[low]
    direct_residual = float(np.linalg.norm(vectors - approximation) ** 2 / count)
    assert abs(residual - direct_residual) < 2e-10
    gram = (vectors.conj() @ vectors.T).real / count
    spectrum = np.linalg.eigvalsh(gram)[::-1]
    tail = max(0.0, float(sum(spectrum[h + 1:])))
    assert tail <= residual + 2e-10

    q = 2 / 3
    mean_u = 0.0
    mean_defect = 0.0
    for s in range(count):
        for t in range(count):
            disagreement = (s ^ t).bit_count()
            probability = (q / 2) ** disagreement * ((1 - q) / 2) ** (h - disagreement)
            u = f[s] + f[t] - f[s & t] - f[s | t]
            e = vectors[s] + vectors[t] - vectors[s & t] - vectors[s | t]
            assert u > -2e-10
            mean_u += probability * u
            mean_defect += probability * float(np.linalg.norm(e) ** 2)
    assert mean_u <= 4 * max(deficit, 0) / 3 + 2e-10
    assert residual <= 9 * mean_defect / 16 + 2e-10
    row = {"case": label, "helpers": h, "purification_columns": factor.shape[1],
           "deficit_D": deficit, "entropy_range": float(np.ptp(f)),
           "walsh_residual": residual, "optimal_normalized_tail": tail,
           "mean_uncrossing_CMI": float(mean_u),
           "mean_squared_vector_defect": float(mean_defect)}
    if deficit > 1e-10:
        logd = (h + 1) * math.log(2)
        delta = min(.1, deficit / (max(2.0, math.log(1 / deficit)) ** 2))
        alpha = 1 - delta
        bdelta = delta * logd + float(binary_entropy(delta))
        hdelta = logd + .5 * math.log(1 / delta) + 1 - .5 * math.log(alpha)
        bound = (3 / 4 * (math.sqrt(4 * hdelta / alpha * (4 * deficit / 3 + 8 * bdelta))
                          + 4 * math.sqrt(delta / alpha))) ** 2
        assert residual <= bound + 2e-10
        row["parameterized_upper_bound"] = bound
        if deficit <= 1.5:
            explicit = 54 * deficit * (1 + logd + math.log(3 / deficit))
            assert residual <= explicit + 2e-10
            row["explicit_upper_bound"] = explicit
    else:
        assert residual < 2e-9
    return row


def factor(rows, columns):
    return RNG.normal(size=(rows, columns)) + 1j * RNG.normal(size=(rows, columns))


def product_factor(h):
    probabilities = np.array([1.0])
    for j in range(h + 2):
        p = .12 + .07 * j
        probabilities = np.kron(probabilities, [p, 1 - p])
    return np.diag(np.sqrt(probabilities)).astype(complex)


def figure():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    p = np.logspace(-20, -3, 400)
    weak_entropy = binary_entropy(p)
    variance = p * (1 - p) * (np.log1p(-p) - np.log(p)) ** 2
    deficit = weak_entropy / 2
    ta, tb = float(binary_entropy(.25)), float(binary_entropy(.1))
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
    axes[0].plot(deficit, np.full_like(p, 2 * ta), label="No helpers", color="#234e70")
    axes[0].plot(deficit, ta + tb + weak_entropy, label="Either single helper", color="#1a7d80")
    axes[0].plot(deficit, np.full_like(p, 2 * tb), label="Both helpers", color="#ac4c30")
    axes[0].set_ylabel("Cut entropy (nats)")
    axes[0].set_title("A fixed entropy trend survives as D tends to zero")
    axes[0].legend(frameon=False, fontsize=9, loc="upper right", bbox_to_anchor=(.98, .86))
    ratio = (variance / 4) / (deficit * np.log(1 / deficit))
    axes[1].plot(deficit, ratio, color="#1a7d80", lw=2, label="Exact Walsh residual ratio")
    axes[1].axhline(.5, color="#ac4c30", ls="--", label="Limit 1/2")
    axes[1].set_ylabel("Residual / [D log(1/D)]")
    axes[1].set_title("The logarithmic error order remains necessary")
    axes[1].legend(frameon=False, fontsize=9, loc="upper left")
    for ax in axes:
        ax.set_xscale("log")
        ax.set_xlabel("Averaged conditional-information deficit D (nats)")
        ax.grid(alpha=.15)
    fig.tight_layout(w_pad=2.2)
    for extension in ("pdf", "png"):
        fig.savefig(ROOT / "figures" / ("averaged_compression." + extension), dpi=180, bbox_inches="tight")
    plt.close(fig)


def main():
    rows = []
    for h in (0, 1, 2, 3, 4):
        dimension = 1 << (h + 2)
        rows.append(checked(f"random_pure_h{h}", factor(dimension, 1), h))
        rows.append(checked(f"random_rank2_mixed_h{h}", factor(dimension, 2), h))
        if h >= 2:
            base = np.zeros((dimension, 1), complex)
            base[0, 0], base[(1 << (h + 1)) + 1, 0] = math.sqrt(.3), math.sqrt(.7)
            perturbation = factor(dimension, 1)
            perturbation /= np.linalg.norm(perturbation)
            for amplitude in (.001, .03):
                rows.append(checked(f"near_Markov_h{h}_a{amplitude}", base + amplitude * perturbation, h))
    for h in (2, 4):
        rows.append(checked(f"mixed_product_exact_zero_h{h}", product_factor(h), h))
    # A separate full-rank factor checks the mixed-state covariance under the
    # canonical square-root representation, with no change of cut dimensions.
    x = factor(16, 16)
    x /= np.linalg.norm(x)
    eigenvalues, eigenvectors = np.linalg.eigh(x @ x.conj().T)
    square_root = (eigenvectors * np.sqrt(np.maximum(eigenvalues, 0))) @ eigenvectors.conj().T
    f1, v1 = cut_data(x, 2)
    f2, v2 = cut_data(square_root, 2)
    assert np.max(abs(f1 - f2)) < 2e-12
    assert np.max(abs(v1.conj() @ v1.T - v2.conj() @ v2.T)) < 2e-12
    rows.append(checked("full_rank_mixed_square_root", square_root, 2))
    result = {"kind": "floating-point diagnostics only; not a universal proof",
              "seed": 2026121403, "numpy": np.__version__, "support_threshold": 1e-13,
              "states_checked": len(rows), "all_checks_passed": True, "results": rows}
    (ROOT / "evidence" / "averaged-compression-diagnostics.json").write_text(json.dumps(result, indent=2) + "\n")
    figure()
    print(json.dumps({"states_checked": len(rows), "all_checks_passed": True, "figure_created": True}))


if __name__ == "__main__":
    main()

"""Deterministic error detectors for the written entropy-rigidity argument.

Numerical diagnostics are not proofs. No external files or network are used.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1] / "evidence"
RNG = np.random.default_rng(20261214)


def unit(n: int) -> np.ndarray:
    x = RNG.normal(size=n) + 1j * RNG.normal(size=n)
    return x / np.linalg.norm(x)


def isometry(rows: int, columns: int) -> np.ndarray:
    x = RNG.normal(size=(rows, columns)) + 1j * RNG.normal(size=(rows, columns))
    return np.linalg.qr(x)[0]


def reduction(dims: tuple[int, ...], keep: tuple[int, ...]):
    """Isometric permutation implementing an actual subsystem reduction."""
    n = math.prod(dims)
    env = tuple(j for j in range(len(dims)) if j not in keep)
    order = keep + env
    w = np.eye(n, dtype=complex).reshape(dims + (n,)).transpose(order + (len(dims),)).reshape(n, n)
    return w, math.prod(dims[j] for j in keep)


def entropy_and_k(sigma: np.ndarray):
    lam, u = np.linalg.eigh((sigma + sigma.conj().T) / 2)
    assert lam.min() > -1e-12
    lam = np.maximum(lam, 0)
    support = lam > 1e-14
    k = np.zeros_like(lam)
    k[support] = -np.log(lam[support])
    return float(np.sum(lam * k)), (u * k) @ u.conj().T


def quantities(psi, channels, c, b=0.0, delta=0.0):
    vals, vecs = [], []
    for w, d in channels:
        e = w.shape[0] // d
        m = (w @ psi).reshape(d, e)
        sigma = m @ m.conj().T
        if delta:
            sigma = (1 - delta) * sigma + (delta / d) * np.eye(d)
        value, k = entropy_and_k(sigma)
        pulled = w.conj().T @ np.kron(k, np.eye(e)) @ w
        mean = float(np.vdot(psi, pulled @ psi).real)
        vals.append(value)
        vecs.append(pulled @ psi - mean * psi)
    defect = sum((x * v for x, v in zip(c, vecs)), np.zeros_like(psi))
    return float(b + np.dot(c, vals)), defect, vecs


def checked_case(label, psi, channels, c, b=0.0, derivative_check=True):
    c = np.array(c, dtype=float)
    a_mass = float(np.sum(np.abs(c)))
    d = max(d for _, d in channels)
    f_raw, z, _ = quantities(psi, channels, c, b)
    assert f_raw > -2e-10, (label, f_raw)
    f = max(0.0, f_raw) / a_mass
    z2 = float(np.vdot(z, z).real)
    result = {'case': label, 'deficit': f_raw, 'coefficient_mass': a_mass, 'output_dimension': d, 'defect_norm_squared': z2}
    if f > 1e-11 and f <= .5:
        ell = 1 + math.log(d) + math.log(1 / f)
        bound = 18 * a_mass * f_raw * ell
        assert z2 <= bound + 2e-10, (label, z2, bound)
        result['theorem_bound'] = bound
        result['ratio_to_bound'] = z2 / bound
        delta = f / (16 * ell)
    else:
        delta = 1e-4
        if f <= 1e-11:
            assert z2 < 2e-9, (label, 'zero-defect failure', z2)

    smooth_f, smooth_z, _ = quantities(psi, channels, c, b, delta)
    err2 = float(np.linalg.norm(z - smooth_z) ** 2)
    compare_bound = a_mass ** 2 * delta / (1 - delta)
    assert err2 <= compare_bound + 5e-10, (label, 'cutoff comparison', err2, compare_bound)
    binary = -delta * math.log(delta) - (1 - delta) * math.log1p(-delta)
    offset = a_mass * (delta * math.log(d) + binary)
    assert abs(smooth_f - f_raw) <= offset + 2e-10
    assert smooth_f + offset >= -2e-10
    result.update({'delta': delta, 'regularized_value': smooth_f, 'regularization_offset': offset, 'centered_vector_error_squared': err2, 'centered_vector_error_bound': compare_bound})

    if derivative_check:
        u = unit(len(psi)); u -= np.vdot(psi, u) * psi; u /= np.linalg.norm(u)
        step = 1e-5
        fn = lambda t: quantities(math.cos(t) * psi + math.sin(t) * u, channels, c, b, delta)[0]
        numerical_derivative = (fn(step) - fn(-step)) / (2 * step)
        analytic_derivative = 2 * (1 - delta) * np.vdot(u, smooth_z).real
        derivative_error = abs(numerical_derivative - analytic_derivative)
        assert derivative_error < 2e-6, (label, 'gradient derivative', derivative_error)
        numerical_hessian = (fn(step) - 2 * fn(0) + fn(-step)) / step ** 2
        hessian_bound = 4 * (1 - delta) * a_mass * (math.log(d / delta) + 2)
        assert abs(numerical_hessian) <= hessian_bound + .02
        result.update({'derivative_error': float(derivative_error), 'numerical_sphere_second_derivative': numerical_hessian, 'sphere_second_derivative_bound': hessian_bound})
    return result


def main():
    cases = []

    # Actual tripartite pure states, with a purifier: the CMI can be nontrivial.
    dims = (2, 2, 2, 2)
    ssa_channels = [reduction(dims, keep) for keep in ((0, 1), (1, 2), (1,), (0, 1, 2))]
    for i in range(12):
        cases.append(checked_case(f'random_CMI_{i}', unit(16), ssa_channels, [1, 1, -1, -1]))

    # A pure-state-only equality with unequal marginal dimensions. Its separately
    # depolarized version can be negative, so offset B_delta cannot be omitted.
    pure_channels = [reduction((2, 3), (0,)), reduction((2, 3), (1,))]
    for i in range(4):
        cases.append(checked_case(f'pure_only_entropy_equality_2x3_{i}', unit(6), pure_channels, [1, -1]))
    assert any(c['regularized_value'] < -1e-7 for c in cases if 'pure_only' in c['case'])

    # Arbitrary channels with a proper Stinespring range: the valid inequality
    # is the affine output-entropy upper bound log(d)-S(output)>=0.
    for i in range(12):
        channels = [(isometry(12, 2), 3)]
        cases.append(checked_case(f'arbitrary_channel_entropy_max_{i}', unit(2), channels, [-1], math.log(3)))

    # Entropic uncertainty for the mutually unbiased qubit Z and X measurements.
    hz = np.eye(2, dtype=complex)
    hx = np.array([[1, 1], [1, -1]], dtype=complex) / math.sqrt(2)
    measurement_channels = []
    for basis in (hz, hx):
        w = np.zeros((4, 2), complex)
        for outcome in range(2):
            w[2 * outcome + outcome, :] = basis[:, outcome].conj()
        measurement_channels.append((w, 2))
    for i in range(8):
        cases.append(checked_case(f'qubit_entropic_uncertainty_{i}', unit(2), measurement_channels, [1, 1], -math.log(2)))

    # A depolarizing channel has the same positive output entropy at every pure
    # input. Its centered pulled-back entropy observable vanishes, although the
    # output entropy variance is positive. These two notions must not be conflated.
    noise = .4
    paulis = [np.eye(2), np.array([[0, 1], [1, 0]]),
              np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
    kraus = [math.sqrt(1 - 3 * noise / 4) * paulis[0]] + [math.sqrt(noise / 4) * p for p in paulis[1:]]
    depol_w = np.stack(kraus, axis=1).reshape(8, 2)
    depol_p = noise / 2
    depol_entropy = -depol_p * math.log(depol_p) - (1 - depol_p) * math.log1p(-depol_p)
    depol_case = checked_case('depolarizing_constant_pure_output_entropy', unit(2), [(depol_w, 2)], [1], -depol_entropy)
    output_variance = depol_p * (1 - depol_p) * math.log((1 - depol_p) / depol_p) ** 2
    assert depol_case['defect_norm_squared'] < 1e-20 and output_variance > .1
    depol_case['output_entropy_variance'] = output_variance
    cases.append(depol_case)

    # Singular states and the sharp fixed-dimensional entropy-nonnegativity family.
    pair_channel = [reduction((2, 2), (0,))]
    sharp = []
    for p in (1e-2, 1e-4, 1e-6, 1e-8, 1e-10):
        psi = np.array([math.sqrt(1 - p), 0, 0, math.sqrt(p)], complex)
        cases.append(checked_case(f'binary_sharpness_{p}', psi, pair_channel, [1], derivative_check=p >= 1e-6))
    for exponent in (10, 20, 50, 100, 200):
        p = 10.0 ** (-exponent)
        entropy = -p * math.log(p) - (1 - p) * math.log1p(-p)
        var = p * (1 - p) * (math.log1p(-p) - math.log(p)) ** 2
        sharp.append({'decimal_exponent': exponent, 'ratio_to_F_log_one_over_F': var / (entropy * math.log(1 / entropy))})
    cases.append(checked_case('singular_exact_entropy_zero', np.array([1, 0, 0, 0], complex), pair_channel, [1]))

    # A restricted-class equality is not a universally valid inequality.
    p = .2
    pair = np.array([math.sqrt(1 - p), 0, 0, math.sqrt(p)], complex)
    psi = np.kron(pair, pair)
    bad_channels = [reduction((2, 2, 2, 2), (0,)), reduction((2, 2, 2, 2), (2,))]
    bad_f, bad_z, _ = quantities(psi, bad_channels, [1, -1])
    expected_bad_var = 2 * p * (1 - p) * math.log((1 - p) / p) ** 2
    assert abs(bad_f) < 1e-13
    assert abs(np.linalg.norm(bad_z) ** 2 - expected_bad_var) < 1e-12

    result = {'seed': 20261214, 'checked_cases': len(cases), 'all_checks_passed': True,
              'scope': 'Numerical error detectors, not formal proofs. Exact inequalities are justified in the written argument.',
              'cases': cases, 'fixed_dimension_log_sharpness': sharp,
              'restricted_class_counterexample': {'entropy_difference': bad_f, 'defect_norm_squared': float(np.linalg.norm(bad_z) ** 2), 'exact_expected': expected_bad_var}}
    (ROOT / 'entropy-rigidity-diagnostics.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'checked_cases': len(cases), 'all_checks_passed': True,
                      'max_gradient_error': max(c.get('derivative_error', 0) for c in cases),
                      'max_ratio_to_theorem_bound': max(c.get('ratio_to_bound', 0) for c in cases),
                      'smallest_p_sharpness_ratio': sharp[-1]['ratio_to_F_log_one_over_F'],
                      'restricted_class_counterexample_variance': expected_bad_var}, indent=2))


if __name__ == '__main__':
    main()

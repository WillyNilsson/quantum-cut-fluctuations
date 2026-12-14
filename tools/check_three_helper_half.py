"""Exact face identities and actual-state checks for the three-helper theorem.

The rational matrix equalities are checked exactly with SymPy. Quantum samples
are floating-point diagnostics and do not prove the analytic entropy bound.
"""
from __future__ import annotations

import itertools
import json
import math
from pathlib import Path
import numpy as np
import sympy as sp
from check_averaged_compression import cut_data

ROOT = Path(__file__).resolve().parents[1]
RNG = np.random.default_rng(2026121404)


def face_certificate():
    h, count = 3, 8
    walsh = sp.Matrix([[(-1) ** ((j & s).bit_count()) for j in range(count)]
                      for s in range(count)])
    faces = []
    for i, j in itertools.combinations(range(h), 2):
        k = next(k for k in range(h) if k not in (i, j))
        for bit in (0, 1):
            base = bit << k
            row = [sp.Rational(0)] * count
            for mask, sign in ((base | (1 << i), 1), (base | (1 << j), 1),
                               (base, -1), (base | (1 << i) | (1 << j), -1)):
                row[mask] += sp.Rational(sign, 4)
            faces.append(row)
    face = sp.Matrix(faces)
    transformed = face * walsh
    target = sp.diag(*[0 if j.bit_count() <= 1 else (6 if j == 7 else 2)
                       for j in range(count)])
    assert transformed.T * transformed == target
    d = sp.Matrix([[sp.Rational(1, count) - (sp.Rational(1, 2) if j in (0, 7) else 0)
                    for j in range(count)]])
    assert sp.ones(1, 6) * face == 2 * d
    assert face * sp.ones(count, 1) == sp.zeros(6, 1)
    assert all(sum(x for x in row if x > 0) == sp.Rational(1, 2) for row in faces)
    return np.array(face, dtype=float), np.array(walsh, dtype=float)


def check_state(label, factor, faces, walsh):
    factor = factor / np.linalg.norm(factor)
    f, v = cut_data(factor, 3)
    D = float(np.mean(f) - (f[0] + f[7]) / 2)
    coeff = walsh.T @ v / 8
    R = float(sum(np.vdot(coeff[j], coeff[j]).real for j in range(8) if j.bit_count() >= 2))
    triple = float(np.vdot(coeff[7], coeff[7]).real)
    W = R + 2 * triple
    F, z = faces @ f, faces @ v
    assert F.min() > -1e-10
    assert abs(F.sum() - 2 * D) < 1e-12
    assert abs(np.linalg.norm(z) ** 2 - 2 * W) < 2e-10
    logd = 4 * math.log(2)
    bounds = []
    for delta in (.0001, .003, .03, .2, .5):
        alpha = 1 - delta
        binary = -delta * math.log(delta) - alpha * math.log(alpha)
        B = delta * logd + binary
        H = logd + .5 * math.log(1 / delta) + 1 - .5 * math.log(alpha)
        bound = (math.sqrt(H / alpha * (max(D, 0) + 6 * B))
                 + math.sqrt(3 * delta / alpha)) ** 2
        assert W <= bound + 2e-10
        bounds.append({'delta': delta, 'upper_bound_for_weighted_energy': bound})
    return {'case': label, 'D': D, 'R2': R, 'degree_three_energy': triple,
            'weighted_energy': W, 'minimum_face_deficit': float(F.min()), 'bounds': bounds}


def main():
    faces, walsh = face_certificate()
    cases = []
    for columns in (1, 2, 8, 32):
        for repeat in range(3):
            x = RNG.normal(size=(32, columns)) + 1j * RNG.normal(size=(32, columns))
            cases.append(check_state(f'random_rank{columns}_{repeat}', x, faces, walsh))
    # First support deficit zero: one-helper amplitudes open bipartite Schmidt
    # values only at higher order. These are actual states, not surrogate cuts.
    for amplitude in (.03, .01, .003):
        x = np.zeros((32, 1), complex)
        x[0] = 1
        for index in (2, 4, 8):
            x[index] = amplitude
        cases.append(check_state(f'degenerate_product_tangent_{amplitude}', x, faces, walsh))
    # Moving backgrounds and unequal spectral scales, covered by the universal
    # finite-delta theorem even where the fixed-ray theorem needs hypotheses.
    for p in (.03, .01, .003):
        x = np.zeros((32, 1), complex)
        x[0] = 1
        x[17] = math.sqrt(p)
        x[6] = p
        x[10] = 1j * p ** 1.5
        x[12] = p * .7
        cases.append(check_state(f'multiple_scales_{p}', x, faces, walsh))
    x = np.zeros((32, 1), complex)
    x[0] = 1
    cases.append(check_state('exact_zero_product', x, faces, walsh))
    result = {'status': 'all checks passed', 'seed': 2026121404,
              'exact_checks': ['six normalized face deficits sum to 2D',
                               'face Gram is diag(0,0,0,2,0,2,2,6) in Walsh coordinates',
                               'each normalized face has positive coefficient mass 1/2'],
              'analytic_scope': 'the finite matrix identities are exact; state samples are diagnostics',
              'states_checked': len(cases), 'finite_delta_checks': 5 * len(cases),
              'results': cases}
    (ROOT / 'evidence' / 'three-helper-half-diagnostics.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: result[k] for k in ('status', 'states_checked', 'finite_delta_checks')}))


if __name__ == '__main__':
    main()

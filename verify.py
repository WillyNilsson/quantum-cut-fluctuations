"""Offline exact checks for the near-minimum quantum-cut construction.

Run with Python 3.12 or later. No third-party packages, network, or writes.
The graph incidence is built from vertex membership, independently of the
closed covariance formula. These finite checks supplement the written proof
and Lean certificates; they do not prove the analytic quantum theorem.
"""
from fractions import Fraction
from itertools import product
import json


def matmul(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def transpose(a):
    return list(map(list, zip(*a)))


def inverse(a):
    n = len(a)
    rows = [[Fraction(x) for x in row] + [Fraction(i == j) for j in range(n)]
            for i, row in enumerate(a)]
    for k in range(n):
        pivot = next(i for i in range(k, n) if rows[i][k])
        rows[k], rows[pivot] = rows[pivot], rows[k]
        scale = rows[k][k]
        rows[k] = [x / scale for x in rows[k]]
        for i in range(n):
            if i != k:
                scale = rows[i][k]
                rows[i] = [x - scale * y for x, y in zip(rows[i], rows[k])]
    return [r[n:] for r in rows]


def lattice_closure(family):
    out = set(family)
    while True:
        new = {x | y for x in out for y in out} | {x & y for x in out for y in out}
        if new <= out:
            return out
        out |= new


def complete_bipartite_case(a, b):
    h, n = a + b, a * b
    index = list(product(range(a), range(b)))
    alice, bob = h, h + 1
    edges = []
    for u, v in index:
        edges.extend([(u, a + v), (u, bob), (a + v, alice)])
    cuts = [(1 << i) | sum(1 << (a + l) for l in range(b) if l != j)
            for i, j in index]

    def incidence(mask):
        vertices = {alice} | {k for k in range(h) if mask & (1 << k)}
        return [int((u in vertices) != (v in vertices)) for u, v in edges]

    # Check every entropy cut directly from actual undirected resource edges.
    for mask in range(1 << h):
        left = sum(bool(mask & (1 << k)) for k in range(a))
        outside_right = sum(not bool(mask & (1 << (a + l))) for l in range(b))
        assert sum(incidence(mask)) == n + 2 * left * outside_right

    m = [incidence(s) for s in cuts]
    gram = matmul(m, transpose(m))
    assert all(gram[i][i] == n + 2 for i in range(n))
    formula = [[4 * int(i == k and j == l) + (2*b-4) * int(i == k)
                + (2*a-4) * int(j == l) + n - 2*a - 2*b + 6
                for k, l in index] for i, j in index]
    assert gram == formula

    # Full rational basis, independently checked against the incidence Gram.
    ba = [[1]*a] + [[int(i == t)-int(i == a-1) for i in range(a)] for t in range(a-1)]
    bb = [[1]*b] + [[int(j == t)-int(j == b-1) for j in range(b)] for t in range(b-1)]
    columns, spectrum = [], []
    for r, c in index:
        columns.append([ba[r][i] * bb[c][j] for i, j in index])
        spectrum.append(((n-a-b+2)**2+a*a+b*b) if r == c == 0 else
                        ((b-2)**2+b*b) if c == 0 else
                        ((a-2)**2+a*a) if r == 0 else 4)
    basis = transpose(columns)
    diagonal = [[spectrum[i] * int(i == j) for j in range(n)] for i in range(n)]
    eye = [[int(i == j) for j in range(n)] for i in range(n)]
    inv = inverse(basis)
    assert matmul(basis, inv) == matmul(inv, basis) == eye
    assert matmul(gram, basis) == matmul(basis, diagonal)
    tail = sum(sorted(spectrum, reverse=True)[h+1:])
    assert tail == 4 * max(0, n-h-1)

    closure = lattice_closure(cuts)
    assert (1 << a)-1 in closure
    if a == b == 3:
        assert sorted(spectrum, reverse=True) == [43]+[10]*4+[4]*4
        assert Fraction(tail,n) == Fraction(8,9)
    return {"helpers": h, "selected_cuts": n, "pair_resources": len(edges),
            "all_cut_entropies_checked": 1 << h, "diagonal": n+2,
            "spectrum": sorted(spectrum, reverse=True),
            "tail_beyond_helpers_plus_one": tail,
            "normalized_tail": str(Fraction(tail,n)), "closure_size": len(closure)}


def closure_check():
    # Every integer near-minimum threshold on four elements, for several
    # independently defined submodular graph cuts. This is a finite diagnostic.
    h = 4
    subsets = range(1 << h)
    value_functions = [lambda s: h-s.bit_count(),
                       lambda s: s.bit_count(),
                       lambda s: (s & 3).bit_count() * (2-((s >> 2) & 3).bit_count()),
                       lambda s: sum(bool(s & (1 << i)) != bool(s & (1 << j))
                                     for i, j in [(0,1),(1,2),(2,3)])]
    checks = 0
    for f in value_functions:
        vals = [f(s) for s in subsets]
        minimum = min(vals)
        for eps in range(max(vals)-minimum+1):
            family = [s for s in subsets if vals[s] <= minimum+eps]
            generated = lattice_closure(family)
            assert all(vals[s]-minimum <= max(h,h*h//4)*eps for s in generated)
            checks += 1
    return checks


def main():
    report = {"kind": "exact finite diagnostics; analytic scope remains in manuscript",
              "physical_networks": [complete_bipartite_case(a,b)
                                    for a,b in [(2,2),(2,3),(3,3),(3,4),(4,4)]],
              "near_minimum_family_closure_checks": closure_check()}
    print(json.dumps(report,indent=2))


if __name__ == "__main__":
    main()

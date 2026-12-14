"""Exact standard-library certificate for the minimal two-helper cycle.

The quantum realization and the asymptotic statements are written proofs.
This script constructs the actual graph cuts and checks the rational algebra.
"""
from fractions import Fraction as Q
from itertools import permutations, product
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1] / "evidence"
subsets = [set(), {'P'}, {'Q'}, {'P', 'Q'}]
edges = [('A', 'B'), ('P', 'Q'), ('P', 'B'), ('Q', 'A')]
B = [[int((u in {'A'} | s) != (v in {'A'} | s)) for u, v in edges] for s in subsets]
assert B == [[1, 0, 0, 1], [1, 1, 1, 1], [1, 1, 0, 0], [1, 0, 1, 0]]


def transpose(a): return list(map(list, zip(*a)))
def multiply(a, b): return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def identity(n): return [[int(i==j) for j in range(n)] for i in range(n)]


G = multiply(B, transpose(B))
expected = [[2,2,1,1],[2,4,2,2],[1,2,2,1],[1,2,1,2]]
assert G == expected

def determinant(a):
    n=len(a)
    total=Q(0)
    for perm in permutations(range(n)):
        sign=(-1)**sum(perm[i]>perm[j] for i in range(n) for j in range(i+1,n))
        term=Q(sign)
        for i,j in enumerate(perm): term*=a[i][j]
        total+=term
    return total

assert determinant(B)==2
assert determinant(G)==4
inverse = [[Q(1),Q(-1,2),0,0],[Q(-1,2),1,Q(-1,2),Q(-1,2)],
           [0,Q(-1,2),1,0],[0,Q(-1,2),0,1]]
assert multiply(G,inverse)==identity(4)==multiply(inverse,G)


def polyadd(a,b):
    c=[Q(0)]*max(len(a),len(b))
    for i,x in enumerate(a): c[i]+=x
    for i,x in enumerate(b): c[i]+=x
    return c


def polymul(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c


charpoly=[Q(0)]
for perm in permutations(range(4)):
    inversions=sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))
    term=[Q((-1)**inversions)]
    for i,j in enumerate(perm): term=polymul(term,[-G[i][j],int(i==j)])
    charpoly=polyadd(charpoly,term)
assert charpoly==[4,-16,21,-10,1]
assert charpoly==polymul([1,-2,1],[4,-8,1])

cube=[]
for y in product((-1,1),repeat=4):
    value=sum(Q(y[i])*inverse[i][j]*y[j] for i in range(4) for j in range(4))
    formula=sum(t*t for t in y)-y[1]*(y[0]+y[2]+y[3])
    assert value==formula
    cube.append(value)
assert max(cube)==7
normal=[[-2],[1],[1],[1]]
image=multiply(B,normal)
assert image==[[-1],[1],[-1],[-1]]
assert sum(x[0]**2 for x in normal)==7
assert [sum(row) for row in B]==[2,4,2,2]
defect=[B[1][j]+B[2][j]-B[0][j]-B[3][j] for j in range(4)]
assert defect==[0,2,0,0]

receipt={'all_checks_passed':True,'helpers':2,'labs':4,'pairs':4,'qubits_per_lab':2,
         'incidence':B,'gram':G,'det_incidence':2,'det_gram':4,'inverse':[[str(x) for x in row] for row in inverse],
         'charpoly_ascending':[int(x) for x in charpoly],
         'factorization':'(lambda-1)^2 (lambda^2-8lambda+4)',
         'spectrum':'4+2sqrt(3), 1, 1, 4-2sqrt(3)',
         'minimax_squared_error':'V/7','inverse_cube_maximum':7,
         'optimal_normal_numerator':[-2,1,1,1],
         'optimal_normal_squared_norm':7,'crossing_CMI_defect':defect,
         'scope':'Exact graph incidence, inverse, characteristic polynomial and rational minimax certificate. Quantum realization and asymptotic limits are written proofs.'}
(ROOT/'four-cycle-exact.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'all_checks_passed':True,'pairs':4,'helpers':2,
                  'charpoly':receipt['factorization'],'exact_minimax_squared_error':'V/7'},indent=2))

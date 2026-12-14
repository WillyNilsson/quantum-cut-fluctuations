"""Exact and scalar checks for sharp two-helper compression.

Default: standard-library rational certificates and scalar asymptotics.
With --quantum: add three direct state-vector checks using NumPy. These use
1024 amplitudes and thin Schmidt matrices, never a 1024-by-1024 density matrix.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
from itertools import permutations, product
from pathlib import Path
import json
import math

ROOT=Path(__file__).resolve().parents[1] / "evidence"
parser=argparse.ArgumentParser()
parser.add_argument('--quantum',action='store_true')
args=parser.parse_args()
subsets=[set(),{'P'},{'Q'},{'P','Q'}]
edges=[('A','P'),('P','B'),('A','Q'),('Q','B'),('P','Q')]
B=[[int((u in {'A'}|s)!=(v in {'A'}|s)) for u,v in edges] for s in subsets]
assert B==[[1,0,1,0,0],[0,1,1,0,1],[1,0,0,1,1],[0,1,0,1,0]]
assert [sum(row[:4]) for row in B]==[2,2,2,2]
assert [row[4] for row in B]==[0,1,1,0]
r=[1,-1,-1,1]
assert [sum(r[i]*B[i][j] for i in range(4)) for j in range(5)]==[0,0,0,0,-2]


def transpose(a): return list(map(list,zip(*a)))
def multiply(a,b): return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def identity(n): return [[int(i==j) for j in range(n)] for i in range(n)]
def polyadd(a,b):
    c=[Q(0)]*max(len(a),len(b))
    for i,x in enumerate(a): c[i]+=x
    for i,x in enumerate(b): c[i]+=x
    return c
def polymul(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
def charpoly(a):
    answer=[Q(0)]
    for perm in permutations(range(len(a))):
        inversions=sum(perm[i]>perm[j] for i in range(len(a)) for j in range(i+1,len(a)))
        term=[Q((-1)**inversions)]
        for i,j in enumerate(perm): term=polymul(term,[-a[i][j],int(i==j)])
        answer=polyadd(answer,term)
    return answer


modal=transpose([[Q(1,2)]*4,[Q(1,2),Q(-1,2),Q(1,2),Q(-1,2)],
                 [Q(1,2),Q(1,2),Q(-1,2),Q(-1,2)],[Q(x,2) for x in r]])
assert multiply(transpose(modal),modal)==identity(4)
radial=[[2,0,0,0],[0,1,-1,0],[0,-1,1,0],[0,0,0,2]]
exact=[]
for T,V in [(Q(1),Q(1)),(Q(2),Q(1)),(Q(3),Q(2)),(Q(1),Q(3)),(Q(1),Q(4)),(Q(7,3),Q(1,101))]:
    weights=[T,T,T,T,V]
    C=[[sum(B[i][k]*B[j][k]*weights[k] for k in range(5)) for j in range(4)] for i in range(4)]
    expected=[[2*T,T,T,0],[T,2*T+V,V,T],[T,V,2*T+V,T],[0,T,T,2*T]]
    assert C==expected
    inv=[[Q(r[i]*r[j])/(4*V)+Q(radial[i][j])/(4*T) for j in range(4)] for i in range(4)]
    assert multiply(C,inv)==identity(4)==multiply(inv,C)
    blocks=multiply(multiply(transpose(modal),C),modal)
    assert blocks==[[4*T+V,0,0,-V],[0,2*T,0,0],[0,0,2*T,0],[-V,0,0,V]]
    assert charpoly(C)==polymul(polymul([-2*T,1],[-2*T,1]),[4*T*V,-4*T-2*V,1])
    cube_values=[]
    for y in product((-1,1),repeat=4):
        quad=sum(y[i]*inv[i][j]*y[j] for i in range(4) for j in range(4))
        explicit=Q((y[0]-y[1]-y[2]+y[3])**2)/(4*V)+Q(2*y[0]**2+2*y[3]**2+(y[1]-y[2])**2)/(4*T)
        assert quad==explicit
        cube_values.append(quad)
    maximum=max(cube_values)
    assert maximum==max(4/V+1/T,1/V+2/T)
    if V<=3*T:assert 1/maximum==T*V/(4*T+V)
    exact.append({'T':str(T),'V':str(V),'inverse_cube_maximum':str(maximum),'optimal_uniform_error':str(1/maximum),'all_exact_checks_passed':True})


def binary(p):
    w=-p*math.log(p)-(1-p)*math.log1p(-p)
    variance=p*(1-p)*(math.log1p(-p)-math.log(p))**2
    return w,variance


t,T=binary(.25)
limits=[]
for exponent in (2,4,8,16,32,64,100,200):
    p=10.0**(-exponent)
    eps,V=binary(p)
    # Rationalization avoids subtracting two almost equal positive quantities.
    eig_min=4*T*V/(2*T+V+math.sqrt(4*T*T+V*V))
    minimax=T*V/(4*T+V)
    scale=eps*math.log(1/eps)
    assert eig_min/4<=minimax*(1+1e-13)
    assert minimax<=V/4*(1+1e-13)
    limits.append({'decimal_exponent':exponent,'epsilon':eps,'weak_pair_variance':V,
                   'normalized_tail_over_epsilon_log':eig_min/(4*scale),
                   'uniform_optimum_over_epsilon_log':minimax/scale,
                   'limiting_constant':.25})

quantum=[]
if args.quantum:
    import numpy as np
    labels={'A':[0,4],'B':[3,7],'P':[1,2,8],'Q':[5,6,9]}

    def pair(p):return np.array([math.sqrt(1-p),0,0,math.sqrt(p)],dtype=float)

    def cut_vector(psi,keep):
        rest=[i for i in range(10) if i not in keep]
        order=keep+rest
        inverse_order=np.argsort(order)
        matrix=psi.reshape((2,)*10).transpose(order).reshape(2**len(keep),-1)
        u,s,vh=np.linalg.svd(matrix,full_matrices=False)
        lam=s*s
        k=np.zeros_like(lam)
        support=lam>1e-14
        k[support]=-np.log(lam[support])
        entropy=float(np.dot(lam,k))
        acted=((u*(s*k))@vh).reshape((2,)*10).transpose(inverse_order).reshape(-1)
        return entropy,acted-entropy*psi

    for p in (.1,.01,.001):
        psi=np.array([1.0])
        for p_edge in (.25,.25,.25,.25,p):psi=np.kron(psi,pair(p_edge))
        eps,V=binary(p)
        entropies=[];vecs=[]
        for subset in subsets:
            keep=sorted(labels['A']+sum((labels[lab] for lab in sorted(subset)),[]))
            entropy,vec=cut_vector(psi,keep)
            entropies.append(entropy);vecs.append(vec)
        computed=np.array([[float(np.dot(x,y)) for y in vecs] for x in vecs])
        expected=np.array([[2*T,T,T,0],[T,2*T+V,V,T],[T,V,2*T+V,T],[0,T,T,2*T]])
        covariance_error=float(np.max(np.abs(computed-expected)))
        entropy_error=float(np.max(np.abs(np.array(entropies)-np.array([2*t,2*t+eps,2*t+eps,2*t]))))
        assert covariance_error<2e-10 and entropy_error<2e-10
        defect=vecs[0]-vecs[1]-vecs[2]+vecs[3]
        defect_error=abs(float(np.dot(defect,defect))-4*V)
        assert defect_error<2e-10
        quantum.append({'weak_pair_p':p,'amplitudes':1024,'covariance_max_error':covariance_error,
                        'entropy_max_error':entropy_error,'CMI_defect_squared_error':defect_error,
                        'all_checks_passed':True})

receipt={'all_checks_passed':True,'graph_edges':edges,'incidence':B,
         'local_qubits':{'A':2,'B':2,'P':3,'Q':3},'constant_baseline_entropy':2*t,
         'constant_baseline_variance':T,'rational_cases':exact,'scalar_asymptotics':limits,
         'direct_quantum_state_checks':quantum,
         'scope':'Exact finite rational certificates plus scalar asymptotics and optional direct small-state diagnostics. The general theorems are written proofs.'}
name='five-pair-quantum-diagnostics.json' if args.quantum else 'five-pair-exact.json'
(ROOT/name).write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'all_checks_passed':True,'rational_cases':len(exact),'scalar_asymptotic_points':len(limits),
                  'direct_quantum_states':len(quantum),'last_uniform_ratio':limits[-1]['uniform_optimum_over_epsilon_log'],
                  'target_limit':.25,'max_quantum_covariance_error':max((q['covariance_max_error'] for q in quantum),default=None)},indent=2))

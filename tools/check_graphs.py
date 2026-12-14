#!/usr/bin/env python3
"""Finite independent checks of graph-pair covariance identities; no optimization claims inferred from numerics."""
from pathlib import Path
import itertools, json
import numpy as np
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]/'evidence'
z=sp.Symbol('z')
T=sp.Rational(2)
V=sp.Rational(4,25)
s=V/4
cases={
 'single_edge': (2,[(0,1)]),
 'path4': (4,[(0,1),(1,2),(2,3)]),
 'star4': (4,[(0,1),(0,2),(0,3)]),
 'cycle4': (4,[(0,1),(1,2),(2,3),(0,3)]),
 'complete5': (5,list(itertools.combinations(range(5),2)))
}
report={'status':'all assertions passed','method':'exact rational row-Gram characteristic polynomials, plus direct finite projection checks','cases':[]}
for name,(h,edges) in cases.items():
    m=len(edges); signs=list(itertools.product([-1,1],repeat=h)); N=len(signs)
    R=sp.Matrix([[(1-x[i])//2 for i in range(h)]+[(1+x[i])//2 for i in range(h)]+[(1-x[i]*x[j])//2 for i,j in edges] for x in signs])
    Gamma=R*sp.diag(*([T]*(2*h)+[V]*m))*R.T/N
    C=h*T/2; L=T/2
    expected=sp.expand(z**(N-h-m-1)*(z-L)**h*(z-s)**(m-1)*(z*z-(C+(m+1)*s)*z+C*s))
    assert sp.Poly(Gamma.charpoly(z).as_expr()-expected,z).is_zero
    cuts=[sum((1-x[i]*x[j])//2 for i,j in edges) for x in signs]
    assert sum(cuts)==N*m//2
    # Independent resource-coordinate row representation and explicit projection.
    raw=np.array(R,dtype=float)*np.sqrt([float(T)]*(2*h)+[float(V)]*m)
    const=raw.mean(axis=0)
    linear=[(np.array([x[i] for x in signs])[:,None]*raw).mean(axis=0) for i in range(h)]
    basis=np.stack([const]+linear,axis=1)
    Q=np.linalg.qr(basis)[0]
    residual=np.sum((raw-raw@Q@Q.T)**2,axis=1)
    exact=[float(m*s-s*s*sum(x[i]*x[j] for i,j in edges)**2/(C+m*s)) for x in signs]
    assert np.max(np.abs(residual-exact))<1e-12
    evals=np.linalg.eigvalsh(np.array(Gamma,dtype=float))[::-1]
    lamminus=2*float(C*s)/(float(C+(m+1)*s)+np.sqrt(float((C+(m+1)*s)**2-4*C*s)))
    tail=float(np.sum(evals[h+1:])); formula=(m-1)*float(s)+lamminus
    assert abs(tail-formula)<1e-11
    assert max(residual)<=float(m*s)+1e-12
    report['cases'].append({'name':name,'helpers':h,'edges':m,'maxcut':max(cuts),'epsilon_leading_coefficient':str(sp.Rational(m,4*max(cuts))),'exact_charpoly_verified':True,'normalized_tail':tail,'tail_formula':formula,'max_residual_of_explicit_subspace':float(max(residual)),'uniform_upper':float(m*s)})
# A finite unequal-weight arrowhead test and its secular sandwich.
weights=np.array([.01,.02,.025,.04]); C=3.0; L=np.array([.5,1.0,1.5])
block=np.block([[np.array([[C+weights.sum()]]),-weights[None,:]],[-weights[:,None],np.diag(weights)]])
ev=np.linalg.eigvalsh(block)
lamplus=ev[-1]; r=lamplus-(C+weights.sum()); tail=ev[:-1].sum()
assert max(weights)<min(L)
assert abs(r-sum(weights**2/(lamplus-weights)))<1e-12
assert weights.sum()-sum(weights**2)/C<=tail+1e-12<=weights.sum()+1e-12
report['weighted_check']={'tail':float(tail),'lower':float(weights.sum()-sum(weights**2)/C),'upper':float(weights.sum()),'secular_residual':float(r-sum(weights**2/(lamplus-weights)))}
# Exact GHZ indicator Walsh energies, r=2,...,7.
report['ghz_checks']=[]
for r in range(2,8):
    xs=list(itertools.product([-1,1],repeat=r)); N=2**r
    g=[int(not(all(t==1 for t in x) or all(t==-1 for t in x))) for x in xs]
    coeff={}
    for mask in range(N):
        coeff[mask]=sp.Rational(sum(gv*np.prod([x[i] for i in range(r) if mask>>i&1],dtype=int) for x,gv in zip(xs,g)),N)
    mu=1-sp.Rational(1,2**(r-1))
    high=sum(a*a for mask,a in coeff.items() if mask.bit_count()>=2)
    assert coeff[0]==mu and high==mu*(1-mu)
    assert all(coeff[1<<i]==0 for i in range(r))
    report['ghz_checks'].append({'size':r,'mean':str(mu),'high_walsh_energy':str(high),'energy_per_mean':str(high/mu)})
(ROOT/'graph-checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'status':report['status'],'graph_cases':len(report['cases']),'ghz_cases':len(report['ghz_checks']),'weighted_check':True},indent=2))

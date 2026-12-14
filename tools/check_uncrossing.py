"""Finite floating-point checks of the proved Walsh uncrossing inequality.

The full quadratic form is constructed directly from all correlated cut pairs;
its eigenvalues are diagnostics, not a proof of a dimension-independent bound.
"""
import json
import numpy as np
from pathlib import Path

def uncrossing(h,q):
 n=1<<h
 vals=np.arange(n)
 S,T=np.meshgrid(vals,vals,indexing='ij')
 D=np.bitwise_xor(S,T)
 k=np.array([i.bit_count() for i in vals])[D]
 weights=(q/2)**k*((1-q)/2)**(h-k)
 I=S&T;U=S|T
 L=np.zeros((n,n))
 indices=[S.ravel(),T.ravel(),I.ravel(),U.ravel()]
 signs=[1,1,-1,-1]
 for ia,sa in zip(indices,signs):
  for ib,sb in zip(indices,signs):
   np.add.at(L,(ia,ib),sa*sb*weights.ravel())
 W=np.array([[(-1)**((i&a).bit_count()) for a in vals] for i in vals],float)
 Q=W.T@L@W
 high=[a for a in vals if a.bit_count()>=2]
 ev=np.linalg.eigvalsh(Q[np.ix_(high,high)])
 diagonal_lower=np.array([2*(1+(1-2*q)**a.bit_count()-2*(1-q)**a.bit_count()) for a in high])
 gap=np.linalg.eigvalsh(Q[np.ix_(high,high)]-np.diag(diagonal_lower))[0]
 assert gap>-1e-8
 return {'h':h,'q':q,'min_full_operator':float(ev[0]),'orthogonal_lower_min':float(min(diagonal_lower)),'remainder_psd_min':float(gap),'max_full_operator':float(ev[-1])}

if __name__ == '__main__':
 results=[uncrossing(h,q) for h in range(2,9) for q in [.5,2/3]]
 target=Path(__file__).resolve().parents[1]/'evidence'/'uncrossing-diagnostics.json'
 target.write_text(json.dumps(results,indent=2)+'\n')
 print(json.dumps({'cases_checked':len(results),'all_checks_passed':True}))

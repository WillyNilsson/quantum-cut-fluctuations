"""Independent graph incidence checks for the round-three analytic theorem."""
from pathlib import Path
import hashlib,itertools,json
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
PROOF=ROOT/'evidence'/'graph-covariance-theorem.md'

def check(name,h,edges,weighted=False):
 m=len(edges);T=np.linspace(.45,.85,h) if weighted else np.repeat(.61,h)
 V=np.linspace(.009,.027,m) if weighted else np.repeat(.018,m)
 n=1<<h;A=np.zeros((n,2*h+m))
 for x in range(n):
  for i in range(h):A[x,2*i+(bool(x>>i&1))]=np.sqrt(T[i])
  for j,(i,k) in enumerate(edges):
   if bool(x>>i&1)!=bool(x>>k&1):A[x,2*h+j]=np.sqrt(V[j])
 C=A@A.T/n;ev=np.linalg.eigvalsh(C)[::-1]
 s=V/4;L=T/2;cc=sum(L)
 assert max(s)<min(L)
 block=np.diag(np.r_[cc+sum(s),s]);block[0,1:]=-s;block[1:,0]=-s
 bev=np.linalg.eigvalsh(block)[::-1]
 predicted=np.sort(np.r_[L,bev,np.zeros(n-h-m-1)])[::-1]
 spectrum_error=float(max(abs(predicted-ev)))
 assert spectrum_error<3e-14
 tail=float(sum(ev[h+1:]));sumsmall=float(sum(s)-(bev[0]-cc-sum(s)))
 assert abs(tail-sumsmall)<3e-14
 assert sum(s)-sum(s*s)/cc-3e-14<=tail<=sum(s)+3e-14
 w0=np.r_[np.repeat(np.sqrt(T)/2,2),np.sqrt(V)/2]
 ws=[w0]
 for i in range(h):
  li=np.zeros(2*h+m);li[2*i]=-np.sqrt(T[i])/2;li[2*i+1]=np.sqrt(T[i])/2;ws.append(li)
 W=np.column_stack(ws);P=W@np.linalg.solve(W.T@W,W.T)
 actual=np.sum((A-A@P)**2,axis=1)
 rhs=[]
 for x in range(n):
  signsum=sum(s[j]*(1 if bool(x>>i&1)==bool(x>>k&1) else -1) for j,(i,k) in enumerate(edges))
  rhs.append(sum(s)-signsum**2/(cc+sum(s)))
 point_error=float(max(abs(actual-rhs)))
 assert point_error<3e-14
 if not weighted:
  ss=s[0];disc=np.sqrt((cc+(m+1)*ss)**2-4*cc*ss)
  pm=np.array([(cc+(m+1)*ss+disc)/2,(cc+(m+1)*ss-disc)/2])
  explicit=np.sort(np.r_[np.repeat(L[0],h),np.repeat(ss,m-1),pm,np.zeros(n-h-m-1)])[::-1]
  assert max(abs(explicit-ev))<3e-14
 return {'name':name,'helpers':h,'edges':m,'weighted':weighted,'spectrum_error':spectrum_error,'projection_formula_error':point_error,'optimal_normalized_tail':tail,'uniform_candidate_error':float(max(actual))}

cases=[('K2',2,[(0,1)]),('K3',3,list(itertools.combinations(range(3),2))),('P4',4,[(0,1),(1,2),(2,3)]),('star4',4,[(0,1),(0,2),(0,3)]),('C4',4,[(0,1),(1,2),(2,3),(3,0)]),('matching4',4,[(0,1),(2,3)]),('K4',4,list(itertools.combinations(range(4),2))),('K5',5,list(itertools.combinations(range(5),2)))]
results=[check(*case) for case in cases]+[check(*case,weighted=True) for case in cases if case[0] in ('P4','C4','K5')]
out={'reviewed_proof_sha256':hashlib.sha256(PROOF.read_bytes()).hexdigest(),'cases':len(results),'all_passed':True,'scope':'Independent graph crossing-incidence matrices; full normalized spectra, weighted tail sandwich and pointwise ambient projection formula. Floating-point error detectors, not proofs.','results':results}
(ROOT/'evidence'/'graph-spectrum-independent-review.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))

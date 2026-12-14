"""Independent basis-index check of the root density-factor diagnostic.

This review imports the diagnostic without running its main or writing root
artifacts. Partial traces are reconstructed by explicit computational-basis
indices instead of tensor axis permutations.
"""
from pathlib import Path
import hashlib, importlib.util, json
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'tools/check_averaged_compression.py'
spec=importlib.util.spec_from_file_location('root_averaged_diagnostic',SOURCE)
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
rng=np.random.default_rng(8146251)
results=[]
for h,rank in [(0,2),(1,3),(2,1),(2,3),(3,2)]:
 n=h+2;N=1<<n
 X=rng.normal(size=(N,rank))+1j*rng.normal(size=(N,rank));X/=np.linalg.norm(X)
 rho=X@X.conj().T
 fs,vs=mod.cut_data(X,h)
 independent_f=[];independent_v=[]
 for mask in range(1<<h):
  keep=[0]+[j+1 for j in range(h) if mask>>j&1]
  rest=[j for j in range(n) if j not in keep]
  def coordinates(index,positions):
   value=0
   for j in positions:value=(value<<1)|((index>>(n-1-j))&1)
   return value
  kidx=[coordinates(x,keep) for x in range(N)]
  ridx=[coordinates(x,rest) for x in range(N)]
  red=np.zeros((1<<len(keep),1<<len(keep)),complex)
  for i in range(N):
   for j in range(N):
    if ridx[i]==ridx[j]:red[kidx[i],kidx[j]]+=rho[i,j]
  ev,U=np.linalg.eigh(red);logs=np.zeros_like(ev);good=ev>1e-13;logs[good]=-np.log(ev[good])
  entropy=float(np.maximum(ev,0)@logs);K=(U*logs)@U.conj().T
  globalK=np.zeros((N,N),complex)
  for i in range(N):
   for j in range(N):
    if ridx[i]==ridx[j]:globalK[i,j]=K[kidx[i],kidx[j]]
  independent_f.append(entropy);independent_v.append(((globalK-entropy*np.eye(N))@X).ravel())
 independent_f=np.array(independent_f);independent_v=np.array(independent_v)
 entropy_error=float(np.max(abs(fs-independent_f)))
 vector_error=float(np.max(abs(vs-independent_v)))
 assert entropy_error<2e-12 and vector_error<2e-11
 # The paper has x_i=+1 when present; root uses the opposite sign.
 chars=np.array([[(-1)**(a.bit_count()-(a&s).bit_count()) for s in range(1<<h)] for a in range(1<<h)])
 coefficients=chars@independent_v/(1<<h)
 low=[a for a in range(1<<h) if a.bit_count()<=1]
 w=chars.T[:,low]@coefficients[low]
 residual=float(np.linalg.norm(independent_v-w)**2/(1<<h))
 checked=mod.checked(f'independent_h{h}_rank{rank}',X,h)
 assert abs(checked['walsh_residual']-residual)<1e-12
 results.append({'h':h,'rank':rank,'entropy_error':entropy_error,'vector_error':vector_error,'walsh_residual':residual})
out={'reviewed_source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'independent_cases':len(results),'all_passed':True,'results':results,'scope':'Basis-index density partial traces, embedded modular operators and paper-sign Walsh projection; no mathematical source changes.'}
(ROOT/'evidence'/'averaged-diagnostics-independent-review.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))

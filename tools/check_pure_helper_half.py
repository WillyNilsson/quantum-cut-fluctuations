#!/usr/bin/env python3
"""Direct actual-state checks of the pure-helper asymptotics and degenerate W ray."""
from pathlib import Path
import itertools, json, os
import numpy as np
import mpmath as mp

ROOT=Path(__file__).resolve().parents[1]
h=4; n=2**h
xs=np.array(list(itertools.product([-1,1],repeat=h)),int)
chars=np.array([np.prod(xs[:,[i for i in range(h) if mask>>i&1]],axis=1) if mask else np.ones(n) for mask in range(n)])

def cut_vectors(psi):
    psi=np.asarray(psi,complex); psi=psi/np.linalg.norm(psi)
    f=[]; v=[]
    for x in xs:
        left=[i for i in range(h) if x[i]==1]; right=[i for i in range(h) if x[i]==-1]
        if not left or not right:
            f.append(0.);v.append(np.zeros(n,complex));continue
        perm=left+right; inv=np.argsort(perm)
        mat=psi.reshape([2]*h).transpose(perm).reshape(2**len(left),-1)
        u,s,vh=np.linalg.svd(mat,full_matrices=False)
        lam=s*s; small=float(sum(lam[1:])); lam[0]=1-small
        logs=np.log(np.maximum(lam,np.finfo(float).tiny));logs[0]=np.log1p(-small)
        ent=float(-np.dot(lam,logs))
        vm=(u*(-s*logs))@vh-ent*mat
        f.append(ent);v.append(vm.reshape([2]*h).transpose(inv).reshape(-1))
    return np.array(f),np.array(v)

def quantities(psi):
    f,v=cut_vectors(psi); coeff=chars@v/n
    D=float(f.mean()); R=float(sum(np.vdot(x,x).real for mask,x in enumerate(coeff) if mask.bit_count()>=2))
    G=np.real(v@v.conj().T)/n
    bare=float(sum(np.linalg.eigvalsh(G)[:n-(h+1)]))
    # Exact normalized covariance of an independent strong pair background,
    # with strong pair variance T=2: affine eigenvalues C=h and L=1.
    G0=(h*np.ones((n,n))+xs@xs.T)/n
    total=float(sum(np.linalg.eigvalsh(G+G0)[:n-(h+1)]))
    return D,R,bare,total

def basis(s):
    v=np.zeros(n,complex);v[int(s,2)]=1;return v

rows=[]
rng=np.random.default_rng(14042027)
for h in range(2,7):
    n=2**h
    xs=np.array(list(itertools.product([-1,1],repeat=h)),int)
    chars=np.array([np.prod(xs[:,[i for i in range(h) if mask>>i&1]],axis=1) if mask else np.ones(n) for mask in range(n)])
    vac=basis('0'*h)
    examples=[]
    for r in [2,3,4]:
        if r<=h: examples.append((f'exact_support_{r}',basis('1'*r+'0'*(h-r))))
    pair=np.zeros(n,complex)
    random=np.zeros(n,complex)
    for k in range(n):
        if k.bit_count()==2: pair[k]=rng.normal()+1j*rng.normal()
        if k.bit_count()>=2: random[k]=rng.normal()+1j*rng.normal()
    examples.extend([('coherent_pair_superposition',pair/np.linalg.norm(pair)),('random_mixed_supports',random/np.linalg.norm(random))])
    for name,phi in examples:
        weights={}
        for k,a in enumerate(phi):
            if abs(a)>0: weights[k.bit_count()]=weights.get(k.bit_count(),0.)+float(abs(a)**2)
        d=sum(w*(1-2**(1-r)) for r,w in weights.items())
        H=sum(w*(1-2**(1-r))*2**(1-r) for r,w in weights.items())
        samples=[]
        for delta in [1e-6,1e-8,1e-10]:
            D,R,bare,total=quantities(np.sqrt(1-delta)*vac+np.sqrt(delta)*phi)
            L=np.log(1/delta)
            if name.startswith('exact_support_'):
                r=int(name.rsplit('_',1)[1]);mu=1-2**(1-r)
                hb=-delta*np.log(delta)-(1-delta)*np.log1p(-delta)
                vb=delta*(1-delta)*(np.log1p(-delta)-np.log(delta))**2
                assert abs(D-mu*hb)<1e-10*D+1e-25
                assert abs(R-mu*(1-mu)*vb)<1e-10*R+1e-25
            samples.append({'delta':delta,'D':D,'R2':R,'D_over_delta_log':D/(delta*L),'R2_over_delta_log2':R/(delta*L*L),'bare_optimal_tail':bare,'tail_with_affine_background':total})
        invL=np.array([1/np.log(1/x['delta']) for x in samples])
        dfit=float(np.polyfit(invL,[x['D_over_delta_log'] for x in samples],1)[1])
        Hfit=float(np.polyfit(invL,[x['R2_over_delta_log2'] for x in samples],2)[2])
        assert abs(dfit-d)<3e-4 and abs(Hfit-H)<2e-4
        rows.append({'helpers':h,'name':name,'support_weights':weights,'d':d,'H':H,'predicted_ratio':H/d,'extrapolated_d':dfit,'extrapolated_H':Hfit,'samples':samples})

h=4;n=2**h
xs=np.array(list(itertools.product([-1,1],repeat=h)),int)
chars=np.array([np.prod(xs[:,[i for i in range(h) if mask>>i&1]],axis=1) if mask else np.ones(n) for mask in range(n)])
vac=basis('0'*h)
# Coherent single-excitation ray, whose first support-opening vector is zero.
a=np.array([1.,.7,1.2j,-.9]); w=abs(a)**2; W=float(sum(w))
first=sum(a[i]*basis(''.join('1' if j==i else '0' for j in range(h))) for i in range(h))
dw=float(sum(w[i]*w[j] for i in range(h) for j in range(i+1,h))/2); Hw=dw/2
wsamples=[]
for t in [1e-2,3e-3,1e-3,3e-4]:
    psi=(vac+t*first)/np.sqrt(1+t*t*W)
    D,R,bare,total=quantities(psi); L=np.log(1/t**4)
    exactD=0.
    for x in xs:
        left=float(sum(w[i] for i in range(h) if x[i]==1)); right=W-left
        c=t**4*left*right/(1+t*t*W)**2
        lam=2*c/(1+np.sqrt(max(0,1-4*c)))
        ent=-lam*np.log(lam)-(1-lam)*np.log1p(-lam) if lam>0 else 0.
        exactD+=ent/n
    assert abs(D-exactD)<1e-8*exactD+1e-27
    assert total<=R+1e-12
    wsamples.append({'t':t,'D':D,'exact_binary_schmidt_D':exactD,'R2':R,'D_over_t4_log':D/(t**4*L),'R2_over_t4_log2':R/(t**4*L*L),'bare_optimal_tail':bare,'tail_with_affine_background':total,'tail_with_background_over_R2':total/R})
invL=np.array([1/np.log(1/x['t']**4) for x in wsamples[-3:]])
dfit=float(np.polyfit(invL,[x['D_over_t4_log'] for x in wsamples[-3:]],1)[1]); Hfit=float(np.polyfit(invL,[x['R2_over_t4_log2'] for x in wsamples[-3:]],2)[2])
assert abs(dfit-dw)<4e-3 and abs(Hfit-Hw)<4e-3

# High precision check of the biased-pair second-order constant, with the
# tiny p factors canceled before converting output to ordinary floats.
mp.mp.dps=50
second=[]
for Lp in [100,1000,10000]:
    p=mp.exp(-Lp); wbin=-p*mp.log(p)-(1-p)*mp.log1p(-p); D=wbin/2
    V=p*(1-p)*(mp.log1p(-p)-mp.log(p))**2; ratio=(V/4)/D
    q=mp.log(1/D); residual=ratio-(q+mp.log(q))/2
    second.append({'log1p':Lp,'two_term_residual_over_D':float(residual),'limiting_constant':float(-(1+mp.log(2))/2)})
assert abs(second[-1]['two_term_residual_over_D']-second[-1]['limiting_constant'])<1e-3

report={'status':'all assertions passed','method':'actual two- through six-helper pure states via cut Schmidt SVD; exact W-ray Schmidt polynomial; independent affine Gram added only for its separately reported optimal tail','pure_helper_examples':rows,'degenerate_W_ray':{'first_support_deficit':0.,'d_at_fourth_order':dw,'H_at_fourth_order':Hw,'predicted_ratio':.5,'extrapolated_d':dfit,'extrapolated_H':Hfit,'samples':wsamples},'biased_pair_two_term':second}
p=ROOT/'evidence'/'pure-helper-half-diagnostics.json';tmp=p.with_suffix('.json.tmp');tmp.write_text(json.dumps(report,indent=2)+'\n');os.replace(tmp,p)
print(json.dumps({'status':report['status'],'pure_helper_cases':len(rows),'W_predicted_d':dw,'W_extrapolated_d':dfit,'W_predicted_H':Hw,'W_extrapolated_H':Hfit,'last_two_term_residual':second[-1]},indent=2))

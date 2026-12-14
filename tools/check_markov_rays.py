#!/usr/bin/env python3
"""Direct Schmidt-matrix diagnostics for the fixed-Markov support-opening theorem.
All reported quantum quantities come from actual pure states and direct SVDs.
Finite checks are diagnostics; they do not prove the asymptotic theorem.
"""
from pathlib import Path
import itertools, json, os
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
rng=np.random.default_rng(14042026)

def unit(z):
    z=np.asarray(z,dtype=complex); return z/np.linalg.norm(z)

def kron_all(xs):
    z=np.array([1.0],complex)
    for x in xs: z=np.kron(z,x)
    return z

def signs(h): return np.array(list(itertools.product([-1,1],repeat=h)),int)

def cut_data(psi,dims,need_vectors=True):
    h=len(dims)-2; xs=signs(h); ds=[]; vs=[]
    tensor=psi.reshape(dims)
    for x in xs:
        left=[0]+[i+1 for i in range(h) if x[i]==1]
        right=[i for i in range(len(dims)) if i not in left]
        perm=left+right; inv=np.argsort(perm)
        shape=[dims[i] for i in perm]
        mat=tensor.transpose(perm).reshape(np.prod([dims[i] for i in left]),-1)
        u,s,vh=np.linalg.svd(mat,full_matrices=False)
        logs=np.log(np.maximum(s,np.finfo(float).tiny))
        entropy=float(-2*np.dot(s*s,logs)); ds.append(entropy)
        if need_vectors:
            km=(u*(-2*s*logs))@vh-entropy*mat
            vs.append(km.reshape(shape).transpose(inv).reshape(-1))
    return np.array(ds),np.array(vs)

def support_vectors(psi,phi,dims):
    h=len(dims)-2; xs=signs(h); vs=[]; ranks=[]
    for x in xs:
        left=[0]+[i+1 for i in range(h) if x[i]==1]
        right=[i for i in range(len(dims)) if i not in left]
        perm=left+right; inv=np.argsort(perm); shape=[dims[i] for i in perm]
        rows=int(np.prod([dims[i] for i in left]))
        mat=psi.reshape(dims).transpose(perm).reshape(rows,-1)
        n=phi.reshape(dims).transpose(perm).reshape(rows,-1)
        u,s,vh=np.linalg.svd(mat,full_matrices=False)
        rank=int(np.sum(s>1e-11*s[0])); ranks.append(rank)
        ur=u[:,:rank]; vr=vh[:rank,:]
        # Double kernel projection Q_L N Q_R; right matrix projector uses V V*.
        y=n-ur@(ur.conj().T@n)
        y=y-(y@vr.conj().T)@vr
        vs.append(y.reshape(shape).transpose(inv).reshape(-1))
    return np.array(vs),ranks

def walsh(x,h):
    xs=signs(h)
    chars=np.array([np.prod(xs[:,[i for i in range(h) if mask>>i&1]],axis=1) if mask else np.ones(2**h) for mask in range(2**h)])
    return chars@x/(2**h)

def high_energy(v,h):
    coeff=walsh(v,h)
    return float(sum(np.vdot(row,row).real for mask,row in enumerate(coeff) if mask.bit_count()>=2))

def deficit(f): return float(f.mean()-(f[0]+f[-1])/2)

def inspect(name,psi,phi,dims,description):
    h=len(dims)-2; psi=unit(psi); phi=unit(phi-psi*np.vdot(psi,phi))
    f0,v0=cut_data(psi,dims)
    rv,ranks=support_vectors(psi,phi,dims)
    weights=np.sum(abs(rv)**2,axis=1)
    d=deficit(weights); H=high_energy(rv,h)
    assert abs(deficit(f0))<1e-12
    assert high_energy(v0,h)<1e-20
    assert d>=-1e-12 and H<=max(d,0)/2+1e-12
    out={'name':name,'description':description,'dimensions':dims,'background_deficit':deficit(f0),'background_high_energy':high_energy(v0,h),'schmidt_ranks':ranks,'support_deficit_d':d,'support_high_energy_H':H,'predicted_limit_H_over_d':H/d if d>1e-12 else None,'samples':[]}
    for t in [1e-2,1e-3,1e-4,1e-5,1e-6]:
        psit=unit(psi+t*phi); f,v=cut_data(psit,dims); D=deficit(f); R=high_energy(v,h)
        cov=np.real(v@v.conj().T)/(2**h)
        eig=np.linalg.eigvalsh(cov)
        tail=float(sum(eig[:max(0,len(eig)-(h+1))]))
        L=np.log(1/t**2)
        assert D>-1e-12 and tail>=-1e-12 and tail<=R+1e-10
        out['samples'].append({'t':t,'D':D,'R2':R,'optimal_normalized_tail_after_h_plus_1':tail,'D_over_t2_log':D/(t*t*L),'R2_over_t2_log2':R/(t*t*L*L),'ratio_R2_over_D_log1D':R/(D*np.log(1/D)) if 0<D<1 else None})
    last=out['samples'][-3:]
    invL=np.array([1/np.log(1/x['t']**2) for x in last])
    dfit=float(np.polyfit(invL,[x['D_over_t2_log'] for x in last],1)[1])
    Hfit=float(np.polyfit(invL,[x['R2_over_t2_log2'] for x in last],2)[2])
    out['extrapolated_support_deficit']=dfit
    out['extrapolated_high_energy']=Hfit
    out['extrapolated_d_error']=abs(dfit-d)
    out['extrapolated_H_error']=abs(Hfit-H)
    assert abs(dfit-d)<3e-4
    assert abs(Hfit-H)<3e-5
    return out

h=4; dims=[3]+[2]*h+[3]; tensor=np.zeros(dims,complex)
angles=[.31,.53,.77,1.02]
a=np.array([1.,0.]); bs=[np.array([np.cos(t),np.sin(t)]) for t in angles]
tensor[(0,)+tuple(slice(None) for _ in range(h))+(0,)]=np.sqrt(.37)*kron_all([a]*h).reshape([2]*h)
tensor[(1,)+tuple(slice(None) for _ in range(h))+(1,)]=np.sqrt(.63)*kron_all(bs).reshape([2]*h)
psi=tensor.reshape(-1)

def phi_sectors(sectors):
    x=np.zeros(dims,complex)
    for j,k in sectors:
        x[(j,)+tuple(slice(None) for _ in range(h))+(k,)]=rng.normal(size=[2]*h)+1j*rng.normal(size=[2]*h)
    return unit(x.reshape(-1))

cases=[]
cases.append(inspect('off_diagonal_supported_sectors',psi,phi_sectors([(0,1),(1,0)]),dims,'Coherent excitation between distinct supported A/B sector labels; arbitrary entangled helper amplitudes. Local support pairs are noncommuting.'))
cases.append(inspect('one_terminal_outside_support',psi,phi_sectors([(2,0),(2,1)]),dims,'A is in its unused third level, B in supported sectors; tests one-sided blocks.'))
cases.append(inspect('mixed_supported_and_nonfaithful',psi,phi_sectors([(0,1),(1,0),(2,0),(0,2),(2,2)]),dims,'One coherent excitation spanning supported off-diagonal, one-sided, and both-unsupported terminal sectors.'))
cases.append(inspect('both_terminals_outside_support',psi,phi_sectors([(2,2)]),dims,'Degenerate d=0 example: rare correlated helper state behind new orthogonal terminal flags. Its leading D is analytic, so the log-normalized ratio tends to zero.'))

# A genuinely quantum product star, with each Ai/Ei/Bi local pure state random.
# Group all Ai into A and all Bi into B; each cut has exact affine entropy at t=0.
local=[unit(rng.normal(size=8)+1j*rng.normal(size=8)).reshape(2,2,2) for _ in range(h)]
full=kron_all([x.reshape(-1) for x in local]).reshape([2]*(3*h))
perm=[3*i for i in range(h)]+[3*i+1 for i in range(h)]+[3*i+2 for i in range(h)]
psi2=full.transpose(perm).reshape(-1)
dims2=[2**h]+[2]*h+[2**h]
phi2=unit(rng.normal(size=len(psi2))+1j*rng.normal(size=len(psi2)))
cases.append(inspect('quantum_product_star',psi2,phi2,dims2,'Four generic entangled Ai/Ei/Bi factors, arbitrary entangled global excitation; noncommuting marginal supports within a supported sector.'))

report={'status':'all assertions passed','method':'actual pure states, direct partial-cut Schmidt SVDs, and double-kernel projections; no effective Boolean model substituted for state calculation','seed':14042026,'cases':cases}
p=ROOT/'evidence'/'markov-ray-diagnostics.json'; tmp=p.with_suffix('.json.tmp'); tmp.write_text(json.dumps(report,indent=2)+'\n'); os.replace(tmp,p)
print(json.dumps({'status':report['status'],'cases':[{'name':x['name'],'d':x['support_deficit_d'],'H':x['support_high_energy_H'],'predicted_ratio':x['predicted_limit_H_over_d'],'extrapolated_d_error':x['extrapolated_d_error'],'extrapolated_H_error':x['extrapolated_H_error'],'smallest_t_D_normalized':x['samples'][-1]['D_over_t2_log'],'smallest_t_R_normalized':x['samples'][-1]['R2_over_t2_log2']} for x in cases]},indent=2))

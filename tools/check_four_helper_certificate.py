"""Exact h=4 all-uncrossing primal/dual certificates.

SymPy is used only for exact rational/algebraic arithmetic. This proves a
method barrier for positive-SSA Hilbert-frame arguments, not a quantum
counterexample to a sharp one-half bound.
"""
from pathlib import Path
from itertools import combinations
import hashlib
import json
import sympy as sp

root = Path(__file__).resolve().parents[1]
h = 4
high = [mask for mask in range(16) if mask.bit_count() >= 2]
chars = sp.Matrix([[(-1) ** ((s & j).bit_count()) for j in high] for s in range(16)])
orbits = {}
for s in range(16):
    for t in range(s + 1, 16):
        lo, hi = s & t, s | t
        if lo in (s, t):
            continue
        key = tuple(sorted((lo.bit_count(), 4-hi.bit_count()))) + tuple(
            sorted(((s ^ lo).bit_count(), (t ^ lo).bit_count())))
        b = (chars[s, :] + chars[t, :] - chars[lo, :] - chars[hi, :]).T
        if key not in orbits:
            orbits[key] = [0, sp.zeros(11, 1), sp.zeros(11)]
        orbits[key][0] += 1
        orbits[key][1] += b
        orbits[key][2] += b*b.T
keys = sorted(orbits)
assert keys == [(0,0,1,3),(0,0,2,2),(0,1,1,2),(0,2,1,1),(1,1,1,1)]
assert [orbits[k][0] for k in keys] == [4,3,24,12,12]
means = [orbits[k][1]/orbits[k][0] for k in keys]
mats = [orbits[k][2]/orbits[k][0] for k in keys]
x = sp.symbols("x1:6")
Q = sum((a*m for a,m in zip(x,mats)), sp.zeros(11))
mean = sum((a*m for a,m in zip(x,means)), sp.zeros(11,1))
pair = [i for i,j in enumerate(high) if j.bit_count() == 2]
triple = [i for i,j in enumerate(high) if j.bit_count() == 3]
full = high.index(15)
r, share, disjoint = map(high.index, (3,5,12))
diag, adjacent, opposite = Q[r,r], Q[r,share], Q[r,disjoint]
cross, full_diag = Q[r,full], Q[full,full]
triple_diag, triple_off = Q[triple[0],triple[0]],Q[triple[0],triple[1]]
pair_trivial = sp.expand(diag+4*adjacent+opposite)
pair_standard = sp.expand(diag-opposite)
pair_harmonic = sp.expand(diag-2*adjacent+opposite)
triple_trivial = sp.expand(triple_diag+3*triple_off)
triple_standard = sp.expand(triple_diag-triple_off)
cost = sp.Rational(4,3)*(3*x[0]+4*x[1]+2*x[2]+x[3]+x[4])
balance = 3*x[0]-4*x[1]-2*x[2]+5*x[3]-7*x[4]
assert sp.simplify(cost+2*mean[r]) == 0
assert sp.simplify(mean[r]-mean[full]-sp.Rational(2,3)*balance) == 0
assert all(mean[j] == mean[r] for j in pair)
assert all(mean[j] == 0 for j in triple)

# A fully explicit rational basis for the invariant decomposition.
def lift_pair(v):
    out=sp.zeros(11,1)
    for j,a in zip(pair,v):out[j]=a
    return out
def lift_triple(v):
    out=sp.zeros(11,1)
    for j,a in zip(triple,v):out[j]=a
    return out
p0=lift_pair([1]*6)
p4=sp.zeros(11,1);p4[full]=1
inc=sp.Matrix([[int(bool(high[j] & (1<<i))) for j in pair] for i in range(4)])
std=[]
for i in range(3):
    vertex=sp.zeros(4,1);vertex[i]=1;vertex[3]=-1
    std.append(lift_pair(inc.T*vertex))
harm=[lift_pair(v) for v in inc.nullspace()]
assert len(harm)==2
odd0=lift_triple([1]*4)
oddstd=[]
for i in range(3):
    v=[0]*4;v[i]=1;v[3]=-1
    oddstd.append(lift_triple(v))
basis=sp.Matrix.hstack(p0,p4,*std,*harm,odd0,*oddstd)
assert basis.det()!=0
reduced=sp.zeros(11)
reduced[0,0]=pair_trivial;reduced[0,1]=cross
reduced[1,0]=6*cross;reduced[1,1]=full_diag
for j in range(2,5):reduced[j,j]=pair_standard
for j in range(5,7):reduced[j,j]=pair_harmonic
reduced[7,7]=triple_trivial
for j in range(8,11):reduced[j,j]=triple_standard
assert (Q*basis-basis*reduced).applyfunc(sp.simplify)==sp.zeros(11)
# Distinct invariant pieces are orthogonal; bases inside each scalar piece
# need not be orthonormal.
groups=[range(0,2),range(2,5),range(5,7),range(7,8),range(8,11)]
gram=basis.T*basis
for a in range(len(groups)):
    for b in range(a+1,len(groups)):
        assert all(gram[i,j]==0 for i in groups[a] for j in groups[b])

delta=sp.symbols("delta", real=True)
weights=sp.Matrix([0,3*delta/16,3*delta/4,
                   sp.Rational(7,32)-11*delta/16,
                   sp.Rational(5,32)-13*delta/16])
sub=dict(zip(x,weights))
assert sp.simplify(balance.subs(sub))==0
assert sp.simplify(cost.subs(sub))==delta+sp.Rational(1,2)
assert sp.simplify(pair_standard.subs(sub))==1
assert sp.simplify(pair_harmonic.subs(sub))==1
assert sp.simplify(pair_trivial.subs(sub))==1+12*delta
assert sp.simplify(full_diag.subs(sub))==6-24*delta
assert sp.simplify(cross.subs(sub))==(delta+sp.Rational(1,2))/3
assert sp.simplify(triple_trivial.subs(sub))==sp.Rational(7,2)+delta
assert sp.simplify(triple_standard.subs(sub))==sp.Rational(17,6)-25*delta/3
slackdet=sp.factor(((pair_trivial-1)*(full_diag-1)-6*cross**2).subs(sub))
assert sp.simplify(slackdet-(-1732*delta**2+356*delta-1)/6)==0

Cstar=(261-12*sp.sqrt(13))/433
dstar=Cstar-sp.Rational(1,2)
assert sp.simplify(slackdet.subs(delta,dstar))==0
assert sp.Rational(18,5)**2 < 13 < sp.Rational(181,50)**2
assert 0 < (89-24*sp.Rational(181,50))/866 < (89-24*sp.Rational(18,5))/866 < sp.Rational(1,100)

# Exact dual family, valid for 0 <= z < 1.
z=sp.symbols("z",real=True)
den=18-z-6*z*z
mu=3*(3-z*z)/(2*den)
nu=3*(1-z*z)/den
eta=1/(4*den)
rho=16*z*(1-z)/den
beta=4*z/(3*den)
v=p0-z*p4
quad=(v.T*Q*v)[0]
identity=cost-mu*pair_standard-nu*pair_harmonic-eta*quad-rho*x[0]-beta*balance
assert sp.factor(identity)==0
dual=(36-17*z*z)/(4*den)
assert sp.simplify(mu+nu+eta*(6+z*z)-dual)==0
zstar=(90-24*sp.sqrt(13))/17
assert sp.simplify(dual.subs(z,zstar)-Cstar)==0
assert sp.simplify(zstar-36*dstar/Cstar)==0

# Particularly simple rational dual barrier and rational feasible primal.
u=5*p0-p4
assert sp.expand(5268*cost-1332*pair_standard-864*pair_harmonic
                 -3*(u.T*Q*u)[0]-768*x[0]-80*balance)==0
assert (u.T*u)[0]==151
rational_lower=sp.Rational(883,1756)
assert sp.simplify(dual.subs(z,sp.Rational(1,5)))==rational_lower
assert rational_lower>sp.Rational(1,2)
drat=sp.Rational(57,20000)
rational_weights=weights.subs(delta,drat)
assert list(rational_weights)==[0,sp.Rational(171,320000),sp.Rational(171,80000),
                               sp.Rational(69373,320000),sp.Rational(49259,320000)]
assert all(a>=0 for a in rational_weights)
assert slackdet.subs(delta,drat)==sp.Rational(53183,600000000)>0
assert triple_trivial.subs(sub).subs(delta,drat)>1
assert triple_standard.subs(sub).subs(delta,drat)>1
assert (pair_trivial-1).subs(sub).subs(delta,drat)>0
assert (full_diag-1).subs(sub).subs(delta,drat)>0
mass=sp.factor(sum(weights))
assert sp.simplify(mass-sp.Rational(3,8)+9*delta/16)==0
assert mass.subs(delta,drat)==sp.Rational(119487,320000)

receipt={
 "all_exact_identities_passed":True,
 "scope":"Exact algebraic primal/dual h=4 Hilbert-frame method certificate; not a quantum counterexample.",
 "orbit_keys":[list(k) for k in keys],"orbit_sizes":[orbits[k][0] for k in keys],
 "exact_optimum":"(261-12*sqrt(13))/433","optimum_decimal":float(Cstar),
 "optimal_delta":"Cstar-1/2",
 "optimal_weights":[str(w) for w in weights],
 "optimal_total_weight":"3/8-9*(Cstar-1/2)/16",
 "optimal_total_weight_decimal":float(mass.subs(delta,dstar)),
 "rational_lower_bound":str(rational_lower),
 "rational_upper_bound":"10057/20000",
 "rational_feasible_weights":[str(w) for w in rational_weights],
 "rational_critical_slack_determinant":"53183/600000000",
 "integer_dual_identity":"5268*C=1332*pair_standard+864*pair_harmonic+3*uTQu+768*x1+80*balance; ||u||^2=151",
 "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
}
(root/"evidence"/"four-helper-certificate.json").write_text(json.dumps(receipt,indent=2)+"\n")
print(json.dumps(receipt,indent=2))

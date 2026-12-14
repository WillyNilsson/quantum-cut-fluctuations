# One-sided curvature and the sharp positive-coefficient asymptotic

Independent proof check, 14 December 2026. This supplements `ADVERSARIAL_REVIEW.md` and the main entropy-rigidity draft. The root and reviewing agents independently obtained the same refinement. No mathematical blocker was found.

## 1. Statement and quantifiers

Retain the hypothesis that

\[
F(\psi)=b+\sum_j c_j S(\Phi_j(|\psi\rangle\langle\psi|))\ge0
\]

for every pure input in the entire input Hilbert space. Let

\[
A=\sum_j|c_j|>0,\qquad
A_+=\sum_{c_j>0}c_j,\qquad A_-=\sum_{c_j<0}|c_j|,
\]

and \(d\) be the largest output dimension. Write \(z\) for the centered sum of pulled-back modular vectors, as in the main draft. Natural logarithms are used.

For a fixed inequality and fixed output dimensions, along any sequence of states with \(F\downarrow0\),

\[
\boxed{\limsup\frac{\|z\|^2}{F\log(A/F)}\le A_+.}
\tag{1}
\]

When \(A_+>0\), this is equivalently a leading coefficient one relative to \(A_+F\log(A/F)\). That universal leading coefficient cannot be decreased. For CMI the coefficient \(A_+=2\) is itself sharp.

When \(A_+=0\), a stronger nonasymptotic conclusion holds for **every** \(F\ge0\):

\[
\boxed{\|z\|^2\le A(\log d+2)F.}
\tag{2}
\]

The assumptions and proof extend to mixed states exactly as in the original theorem, provided the entropy inequality is valid over all density operators on the original input.

**Quantifier caveat.** Relative normalization by \(A_+\) is not uniform over families of inequalities in which \(A_+/A\to0\) while \(F/A\to0\). The uniform form is the parameterized estimate below, or the statement that the normalized leading upper bound is \(A_+/A+o(1)\). For a single fixed inequality there is no ambiguity.

## 2. A one-sided matrix Hessian bound

Normalize \(A=1\), put \(p=A_+\), \(n=A_-=1-p\), \(f=F\), and \(\gamma=z\). For \(0<\delta<1\), set \(a=1-\delta\). For one channel output, flatten its Stinespring amplitude to a matrix \(M\) of Hilbert–Schmidt norm one and let

\[
T_\delta(M)=-\operatorname{Tr}\tau\log\tau,
\qquad \tau=aMM^*+\delta I/d_j.
\]

As in the main proof,

\[
\nabla T_\delta(M)=-2a\,g(M),\qquad
g(M)=(\log\tau+I)M.
\]

Let \(L_j=\log(d_j/\delta)\) and

\[
q(t)=t[\log(at^2+\delta/d_j)+1].
\]

On \(|t|\le1\),

\[
q'(t)=\log(at^2+\delta/d_j)+1+
\frac{2at^2}{at^2+\delta/d_j},
\]

and therefore

\[
\boxed{1-L_j\le q'(t)\le3.}
\tag{3}
\]

The lower bound uses \(at^2+\delta/d_j\ge\delta/d_j\). The upper bound uses \(at^2+\delta/d_j\le1\) and the last fraction being at most two.

For the Hermitian dilation \(H(M)=\begin{pmatrix}0&M\\M^*&0\end{pmatrix}\), the off-diagonal block of \(q(H(M))\) is \(g(M)\). If \(B=H(N)\), finite-dimensional spectral differentiation gives

\[
\operatorname{Tr} B\,Dq(H(M))[B]
=\sum_{r,s}q^{[1]}(\lambda_r,\lambda_s)|B_{rs}|^2.
\]

Every divided difference lies in \([1-L_j,3]\) by (3), including repeated eigenvalues, where it is \(q'\). Hence

\[
(1-L_j)\|B\|_2^2
\le\operatorname{Tr} B\,Dq(H(M))[B]
\le3\|B\|_2^2.
\]

The factors in the rectangular-to-Hermitian passage are important:

\[
\operatorname{Tr} B\,Dq(H(M))[B]
=2\operatorname{Re}\operatorname{Tr}N^*Dg(M)[N],
\qquad \|B\|_2^2=2\|N\|_2^2.
\]

Thus

\[
D^2T_\delta(M)[N,N]
=-a\operatorname{Tr} B\,Dq(H(M))[B],
\]

which proves the two one-sided bounds

\[
\boxed{-6a\|N\|_2^2\le D^2T_\delta(M)[N,N]
\le2a(L_j-1)\|N\|_2^2.}
\tag{4}
\]

They hold throughout the amplitude unit ball, and by smooth extension at its boundary. A channel's Stinespring map is linear and isometric, so restriction to input amplitudes preserves these quadratic-form bounds. No environment-dimension factor is introduced.

## 3. Exact radial term on the sphere

Let \(\sigma=MM^*\) and \(K_\delta=-\log(a\sigma+\delta I/d_j)\). At \(\|M\|_2=1\),

\[
\langle\nabla T_\delta(M),M\rangle_{\mathbb R}
=2a[\operatorname{Tr}\sigma K_\delta-1].
\tag{5}
\]

The expectation satisfies

\[
0\le\operatorname{Tr}\sigma K_\delta
\le S(\sigma)-\log a\le\log d_j-\log a.
\tag{6}
\]

The lower bound holds because every eigenvalue of the regularized state is at most one. For the upper bound, on the support of \(\sigma\) one has \(a\sigma+\delta I/d_j\ge a\sigma\) spectrally, so \(K_\delta\le-\log\sigma-\log a\). Output-kernel directions have zero weight in the expectation.

Along a unit-speed great circle of input amplitudes, \(M''(t)=-M(t)\) and \(\|M'(t)\|_2=1\). Equations (4)–(6) give

\[
\frac{d^2}{dt^2}T_\delta(M(t))
\le2a(L_j-1)-2a(\operatorname{Tr}\sigma K_\delta-1)
\le2aL_j,
\tag{7}
\]

while for the negative entropy term,

\[
\frac{d^2}{dt^2}[-T_\delta(M(t))]
\le6a+2a(\operatorname{Tr}\sigma K_\delta-1)
\le2a[\log d_j+2-\log a].
\tag{8}
\]

This is the key asymmetry. The positive entropy terms have logarithmically divergent **upper** curvature near the support boundary. The negative entropy terms have a dimension-controlled upper curvature even when their spectra are singular. A two-sided Hessian norm bound discards this distinction.

For the full normalized signed sum, (7)–(8) yield the global great-circle upper bound

\[
\boxed{F_\delta''(t)\le2a\,m_\delta,\qquad
m_\delta=p\log(1/\delta)+\log d+n(2-\log a).}
\tag{9}
\]

An upper bound is sufficient: the Glaeser descent argument uses a Taylor **upper** estimate, never a lower second-derivative estimate.

## 4. Refined parameterized theorem

Keep the original regularization estimates

\[
B_\delta=\delta\log d+h_2(\delta),\qquad
|F_\delta-f|\le B_\delta,\qquad
F_\delta+B_\delta\ge0,
\]

and

\[
\|\gamma-\gamma_\delta\|\le\sqrt{\delta/a}.
\]

The negative-gradient great circle has initial derivative \(-g\), where \(g=2a\|\gamma_\delta\|\). By (9),

\[
F_\delta(\psi(t))\le F_\delta(\psi)-gt+a m_\delta t^2.
\]

Its global lower bound \(-B_\delta\), evaluated at \(t=g/(2am_\delta)\), gives

\[
\boxed{\|\gamma_\delta\|^2
\le\frac{m_\delta}{a}(f+2B_\delta).}
\tag{10}
\]

Consequently, for every \(f\ge0\) and every \(0<\delta<1\),

\[
\boxed{\|\gamma\|\le
\sqrt{\frac{m_\delta}{1-\delta}(f+2B_\delta)}
+\sqrt{\frac\delta{1-\delta}}.}
\tag{11}
\]

This finite-parameter statement is stronger and less ambiguous than an asymptotic statement alone. Restoring coefficients means \(f=F/A\), \(\gamma=z/A\), \(p=A_+/A\), \(n=A_-/A\).

## 5. Sharp asymptotics

For \(0<f\le e^{-1}\), let \(\ell=\log(1/f)\ge1\) and choose \(\delta=f/\ell^2\). Then

\[
\log(1/\delta)=\ell+2\log\ell,
\qquad
\frac{B_\delta}{f}
\le\frac{\ell+2\log\ell+\log d+1}{\ell^2}=o(1).
\]

Moreover,

\[
\frac{m_\delta}{\ell}\to p,
\qquad
\frac{\sqrt{\delta/a}}{\sqrt{f\ell}}
=\frac1{\sqrt a\,\ell^{3/2}}\to0.
\]

Dividing (11) by \(\sqrt{f\ell}\) proves

\[
\limsup\frac{\|\gamma\|^2}{f\ell}\le p,
\]

which restores to (1). The upper estimate is uniform over bounded output dimensions and \(p\in[0,1]\), when expressed as \(\|\gamma\|^2/(f\ell)\le p+o(1)\). It does not depend on the input dimension, the number of terms, or the environment dimensions.

The same explicit choice yields the stronger expansion of the upper bound

\[
\frac{\|\gamma\|^2}{f}
\le p\ell+2p\log\ell+\log d+2+o(1),
\tag{12}
\]

for fixed \(d\); the remainder is uniform in \(p\in[0,1]\). This follows by expanding the right side of

\[
\frac{\|\gamma\|^2}{f}
\le\frac1a\left[
\sqrt{m_\delta\left(1+\frac{2}{\ell^2}
(\ell+2\log\ell+\log d+1)\right)}+\frac1\ell
\right]^2.
\]

No second-order optimality claim is made for (12).

When \(p=0\), one need not couple \(\delta\) to \(f\). Simply let \(\delta\downarrow0\) in (11). Since \(m_\delta\to\log d+2\), \(B_\delta\to0\), and the vector comparison error vanishes, (2) follows for arbitrary \(f\ge0\).

## 6. Sharp examples

For one subsystem entropy of a biased entangled qubit pair,

\[
F=h_2(r),\qquad A=A_+=1,\qquad
\|z\|^2=r(1-r)\log^2\frac{1-r}{r}.
\]

As \(r\downarrow0\), \(\|z\|^2/[F\log(1/F)]\to1\). Thus the universal coefficient one multiplying \(A_+\) is optimal.

For CMI, let the conditioning system \(W\) be trivial and let \(AB\) be the pure state

\[
|\psi_r\rangle=\sqrt{1-r}|00\rangle+\sqrt r|11\rangle.
\]

Then

\[
u=I(A:B)=2h_2(r),\qquad
\|(\Delta-uI)\psi_r\|^2=4r(1-r)\log^2\frac{1-r}{r}.
\]

The CMI expression has \(A_+=2\). Therefore

\[
\frac{\|(\Delta-uI)\psi_r\|^2}{2u\log(1/u)}\to1.
\]

The same leading coefficient holds for the uncentered defect, since its additional squared-mean term \(u^2\) is negligible compared with \(u\log(1/u)\).

## 7. Additional prior-art caution

The linear suppression of a single state's varentropy near maximum entropy has a published precedent. Boes, Ng and Wilming, *Variance of Relative Surprisal as Single-Shot Quantifier*, PRX Quantum **3**, 010325 (2022), arXiv:2009.08391, Result 3 and Theorem 12, imply in natural logarithms

\[
V(\rho)\le2(1+\log d)[\log d-S(\rho)],
\]

with a further negative quadratic term available from their monotone. Their result does not by itself establish the present arbitrary-channel signed-entropy theorem. It does mean that the qualitative statement “varentropy is linear in entropy deficit near maximum entropy” must not be presented as newly discovered. The present special-case coefficient \(\log d+2\) is smaller than the above simple coefficient, but its optimality is not asserted.

Primary source personally inspected: <https://arxiv.org/pdf/2009.08391>, especially Result 3 (PDF p. 5), Theorem 12 and Corollary 13 (PDF pp. 10–11).

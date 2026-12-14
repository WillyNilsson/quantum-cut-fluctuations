# Adversarial review: universal entropy fluctuation rigidity

**Review date:** 14 December 2026.  
**Object reviewed:** `exploration-entropy-rigidity/UNIVERSAL_ENTROPY_RIGIDITY.md`, Sections 1–8, together with the existing near-minimum cut manuscript.  
**Status:** independent mathematical review by a second AI agent; not external peer review or a formal proof.

**Subsequent strengthening:** `SHARP_POSITIVE_MASS_EXTENSION.md` independently validates a one-sided-curvature refinement. It proves the sharp leading coefficient \(A_+=\sum_{c_j>0}c_j\) in the \(F\log(A/F)\) asymptotic, including the sharp CMI coefficient two, and a linear all-deficit bound when all entropy coefficients are nonpositive. The original constant-18 audit below remains valid.

## 1. Assessment

I found **no mathematical blocker** in the stated fixed-dimensional theorem, its arbitrary-channel extension, its mixed-state extension with the stronger validity hypothesis, or its conditioned covariance-tail corollary. The explicit constant 18 survives a line-by-line independent check. The argument correctly handles singular output states and signed entropy coefficients.

The theorem establishes the following. Fix finite-dimensional channels \(\Phi_j\), real coefficients \(c_j\), and a constant \(b\). Suppose

\[
F(\psi)=b+\sum_j c_j S(\Phi_j(|\psi\rangle\langle\psi|))\ge0
\]

on the entire pure-state sphere. Write \(A=\sum_j|c_j|\), \(d=\max_j\dim\operatorname{out}(\Phi_j)\), and

\[
z=\sum_j c_j\left[\Phi_j^*(-\log\Phi_j(|\psi\rangle\langle\psi|))-S(\Phi_j(|\psi\rangle\langle\psi|))I\right]\psi.
\]

Then \(F=0\) implies \(z=0\), and for \(0<F\le A/2\),

\[
\|z\|^2\le18AF\left(1+\log d+\log\frac AF\right).
\]

The proof is a quantitative stationarity argument. The entropy output maps have sufficiently controlled curvature after regularization; global nonnegativity then bounds their gradient. The entropy derivative identifies that gradient with a sum of modular observables. The general mechanism is established calculus. The candidate contribution is the dimension-explicit, singularity-safe entropy estimate and its uniform application to arbitrary valid affine entropy inequalities and channels.

**Novelty is not certified.** A bounded search found established components and several specialized precedents, but no inspected source giving this whole arbitrary-inequality/channel statement or the resulting conditioned covariance-face bound. The exact-saturation identity should not be presented as a new physical law. It is an elementary first-variation fact with established special cases.

## 2. Proof audit

### Normalization and smoothing

Dividing all coefficients and the affine offset by \(A\) makes the coefficient absolute sum one. The final restoration has the correct scaling: the fluctuation vector scales as \(A\), its squared norm as \(A^2\), and the deficit as \(A\).

For \(a=1-\delta\), the regularized output is \(\tau=a\sigma+\delta I/d_j\). Concavity and the entropy-of-mixture upper bound imply

\[
0\le S(\tau)-S(\sigma)\le\delta\log d_j+h_2(\delta).
\]

For a signed sum, the correct conclusion is \(|F_\delta-F|\le B_\delta\), hence \(F_\delta+B_\delta\ge0\). The proof uses precisely this corrected nonnegative function; it does not incorrectly assume that independent output regularizations preserve the original entropy inequality.

This distinction matters even for a pure-state identity involving differently sized complementary subsystems: independently depolarizing those subsystems can destroy equality.

### Singular spectra and logarithm comparison

On the support of an output state,

\[
K_\delta-K=-\log a-\log\left(1+\frac{\delta}{ad_j\lambda}\right).
\]

The scalar term disappears after centering. The elementary inequality \(\log(1+t)\le\sqrt t\) gives

\[
\sum_{\lambda>0}\lambda\log^2\left(1+\frac{\delta}{ad_j\lambda}\right)
\le\frac\delta a.
\]

The output kernel annihilates the corresponding purified vector, so the convention of setting the logarithm to zero on the kernel is harmless. Pullback by an isometry's adjoint and centering are contractions. For mixed inputs the same statement follows from purification, or from the Kadison inequality for the adjoint channel. The resulting bound \(\|z-z_\delta\|\le\sqrt{\delta/a}\) after coefficient normalization is correct.

### Matrix-amplitude regularity

For \(T_\delta(M)=-\operatorname{Tr}(aMM^*+\delta I/d_j)\log(aMM^*+\delta I/d_j)\), the real Hilbert–Schmidt gradient is

\[
\nabla T_\delta(M)=-2a(\log\tau+I)M.
\]

On the Hilbert–Schmidt unit ball all eigenvalues of \(\tau\) lie in \([\delta/d_j,1]\). The displayed gradient-norm estimate is therefore valid even though the extension off the unit sphere need not have trace one.

The Hermitian dilation argument is sound. For

\[
q(t)=t[\log(at^2+\delta/d_j)+1],
\]

\(|q'|\le\log(d_j/\delta)+3\) on \([-1,1]\). The Hilbert–Schmidt divided-difference identity transfers this scalar Lipschitz bound to Hermitian matrices. The two off-diagonal blocks of the dilation produce matching factors \(\sqrt2\), so no environment-dimension factor is lost. Pullback through the input isometry preserves the gradient estimates.

### Sphere geometry and real/complex conventions

The centered vector is complex-orthogonal to \(\psi\), because each output logarithm is Hermitian and its expectation is the associated entropy. Thus the chosen great-circle descent direction is permitted and the circle remains on the unit sphere.

The second derivative includes both the Euclidean Hessian term and the curvature term from \(\psi''(t)\). Their sum gives

\[
|F_\delta''(t)|\le4a[\log(d/\delta)+2]=M_\delta.
\]

The sphere-curvature contribution is not omitted. Although the Hilbert space is complex, its underlying real inner product is used for differentiation; the derivative is \(2a\operatorname{Re}\langle u,z_\delta\rangle\), so there is no missing factor of two.

### Descent estimate and constants

Applying nonnegativity to the full great circle gives the classical Glaeser estimate

\[
(2a\|z_\delta\|)^2\le2M_\delta(F_\delta+B_\delta).
\]

The circle exists for every real parameter, so the optimizing step \(t=g/M_\delta\) does not require an additional local-radius condition.

Let \(f=F/A\), \(L=1+\log d+\log(1/f)\), and \(\delta=f/(16L)\). For \(0<f\le1/2\), \(a\ge31/32\), \(B_\delta\le f/4\), and \(\log(d/\delta)+2\le5L\). Consequently,

\[
\|z_\delta/A\|^2\le\frac{480}{31}fL,
\qquad
\|(z-z_\delta)/A\|^2\le\frac{2}{31}\frac fL.
\]

The triangle inequality yields

\[
\|z/A\|^2\le\frac{(\sqrt{480}+\sqrt2)^2}{31}fL
<18fL.
\]

At \(f=0\), the parameterized regularization estimate tends to zero as \(\delta\downarrow0\). This covers singular outputs without an illicit density-matrix derivative at zero eigenvalues.

### Mixed inputs and arbitrary channels

The pure-state theorem needs validity over every pure input of the specified input space. The mixed-state theorem correctly requires validity over all density operators on that input space, because pure-state validity alone need not survive purification and partial trace of an input reference.

For the mixed theorem, use the channels \(\Phi_j\circ\operatorname{Tr}_R\) on a purification. Output dimensions remain unchanged. The resulting purified-vector norm is exactly the Hilbert–Schmidt norm of the centered pullback acting on \(\rho^{1/2}\).

The observable variance for a general channel is the variance of its **pulled-back** modular observable. It need not equal the output modular variance. The draft explicitly makes this distinction.

### Covariance faces

For the real Gram matrix \(C=V^*V\) and coefficient matrix \(Q\), the individual bounds imply \(\|VQ^T\|_{HS}^2\le\sum_\ell E_\ell\). If \(P\) projects onto the row space of \(Q\), then

\[
\|VP\|_{HS}^2\le\sigma_{\min}^+(Q)^{-2}\|VQ^T\|_{HS}^2.
\]

The rank of \(V(I-P)\) is at most \(m-\operatorname{rank}Q\), giving the stated eigenvalue-tail bound. The real Gram matrix is appropriate because entropy coefficients are real. Exact saturation implies \(VQ^T=0\), and hence the rank bound. Eigenvalues should explicitly be stated to be ordered decreasingly.

## 3. Necessary scope: explicit counterexamples

The script `scope_checks.py` evaluates the following exact formulas and writes `scope-checks.json`. These numerical checks illustrate analytic counterexamples; they are not substitutes for the proofs below.

### Restricted state classes do not imply ambient rigidity

Let \(|\phi_p\rangle=\sqrt p|00\rangle+\sqrt{1-p}|11\rangle\), and take two independent identical pairs \(AR_A\) and \(BR_B\). Their product is symmetric under exchange of the pairs and has \(S(A)-S(B)=0\). Nevertheless,

\[
\|(K_A-K_B)\psi\|^2=2p(1-p)\log^2\frac{1-p}{p}>0
\]

for \(p\ne1/2\). At \(p=1/4\) this is approximately \(0.452606\). An entropy equality on a symmetric family does not give the needed ambient stationarity. Universal validity, or a separately justified domain of descent directions, is essential.

### A dimension-free vanishing modulus is impossible

For a classical spectrum

\[
\rho_d=\operatorname{diag}\left(1-p,\frac p{d-1},\ldots,\frac p{d-1}\right),
\qquad p=(\log d)^{-2},
\]

entropy tends to zero while varentropy tends to one. Thus one cannot replace the dimension dependence by a function only of the deficit that vanishes at zero, uniformly over all finite dimensions.

### Coefficient normalization is indispensable

In fixed binary dimension, use the valid inequality \(F_a=aH(p)\) with \(p=a^{-2}\). Its fluctuation squared is \(a^2V(p)\). Then

\[
F_a\sim\frac{2\log a+1}{a}\longrightarrow0,
\qquad a^2V(p)\sim4\log^2a\longrightarrow\infty.
\]

The coefficient mass cannot be omitted from the bound.

### Independent face normals require conditioning

Use normalized rows \((1,0)\) and \((1,t)/\sqrt{1+t^2}\) for the valid inequalities \(S(A)\ge0\) and a positive combination of \(S(A),S(B)\). Let \(A\) be pure and \(B\) a fixed biased qubit. Both gaps tend to zero as \(t\to0\), but \(C=\operatorname{diag}(0,V(B))\) retains positive trace. The two normals span the whole coordinate plane for every \(t>0\), so a claim of vanishing rank-zero approximation based only on the two small gaps would be false. The smallest squared singular value is

\[
1-\frac1{\sqrt{1+t^2}}
=\frac{t^2}{\sqrt{1+t^2}(\sqrt{1+t^2}+1)}.
\]

The inverse-conditioning factor in the correct theorem is therefore substantive.

### The logarithm is sharp already for one entropy

For \(F=h_2(p)\) and \(V=p(1-p)\log^2((1-p)/p)\),

\[
\frac{V}{F\log(1/F)}\longrightarrow1\quad(p\downarrow0).
\]

No uniform \(O(F)\) bound is possible in the claimed class, even in fixed qubit dimension. This proves sharp order, not sharp constant.

## 4. Prior-art boundary

The source index `SOURCE_INDEX.json` records exact URLs, inspection scope, and overlap. The most relevant sources are:

| Source | Established content | Consequence for this project |
|---|---|---|
| Ghisi–Gobbino, *Higher order Glaeser inequalities and optimal regularity of roots of real functions*, arXiv:1107.2694, Eq. (1.1) and Theorem 2.1 | A nonnegative function with controlled second derivative has squared first derivative bounded by its value times curvature; more general Hölder versions | The calculus descent mechanism is classical and should be named/credited |
| Srebro–Sridharan–Tewari, *Smoothness, Low Noise and Fast Rates*, NIPS 2010, Lemma 2.1 | Self-bounding gradients of nonnegative smooth losses | Same mechanism in optimization terminology; does not itself supply the entropy singularity analysis |
| Ruskai–Yard, *Local Additivity Revisited*, arXiv:2111.11385v4, Sections 3 and 6 | Entropy variations in matrix-amplitude coordinates, including rank-deficient cases | The entropy first variation and stationarity framework are established |
| Hayden–Leung–Winter, *Aspects of generic entanglement*, quant-ph/0407049v2, Lemma III.2 | Dimension-dependent Lipschitz bounds for subsystem entropy on the pure-state sphere | Related sphere regularity, but not the arbitrary entropy-deficit-to-variance statement |
| Casini–Teste–Torroba, arXiv:1703.10656v4, Section 7 | Strong-subadditivity saturation and modular-Hamiltonian identities | Exact modular identities at particular entropy faces are established |
| Zhang–Lai, *Entropy Inequalities and Saturations*, arXiv:2612.11014v1, especially Appendix G.5 | Entropy-cone faces, saturation structures, product/Markov conditions, and recovery | Recent adjacent survey; inspected material did not give the general covariance-variance bound |
| Yang, arXiv:2609.09019, retained manuscript text in the project | A CMI-specific modular second-moment estimate already used by the near-cut paper | Do not claim the CMI logarithmic order as new; the general theorem supplies an independent analytic route and different constants |

The current theorem could be framed as an entropy-specific application of Glaeser-type estimates, with an explicit finite-dimensional quantitative result that uniformly covers arbitrary entropy inequalities and channels. The potential novelty is **the combination and its scope**, not the individual ingredients.

The arbitrary-channel version includes classical marginal entropy inequalities by first dephasing the input in a fixed joint basis and then taking the corresponding classical marginals. This does **not** make arbitrary classical inequalities valid for quantum marginals. The distinction is relevant in light of Fanizza's arXiv:2612.06097, whose abstract reports fully separable quantum violations of balanced classical entropy inequalities.

## 5. Relation to the existing cut paper

The new theorem gives, for a CMI defect \(u\) and coefficient mass four,

\[
\|(\Delta-uI)\psi\|^2\le72u[1+\log d_{XYW}+\log(4/u)]
\]

for \(0<u\le2\). Since every crossing CMI in the generated near-minimum lattice is at most \(2\eta\), one may use

\[
\kappa_{\rm new}^2=144\eta[1+\log d_U+\log(2/\eta)]
\]

for \(\eta\le1\). Here \(U\) is the greatest lattice cut. The original paper's \(D\) equals \(d_U^2\), since \(S=T=U\) is allowed in its maximum and all other cuts are subsets of \(U\).

I checked each downstream use in the original manuscript. Ideal reconstruction, covariance approximation, covariance eigenvalue tail, Gaussian coupling, and the imaginary covariance estimate need only the **centered** valuation defect. Consequently this replacement is valid in all those conclusions; there is no hidden need for the stronger uncentered input. The new displayed constant is smaller throughout the original range \(\eta\le1/4\). It also permits a larger stated range \(\eta\le1\), subject to updating all theorem hypotheses consistently.

This makes the existing paper less dependent on a specialized CMI estimate and connects its fluctuation compression to a broader entropy-inequality principle. That is a meaningful structural improvement, even if the general result ultimately proves to overlap prior literature.

## 6. Practical consequence and publication recommendation

An exact validity diagnostic follows immediately. If a candidate affine entropy inequality has \(F(\psi)=0\) but \(z\ne0\), its normalized negative-gradient great circle has

\[
F(\psi(t))=-2t\|z\|+o(t),
\]

and produces nearby violating states. The quantitative estimate similarly rules out universal validity when the measured modular defect exceeds the permitted function of the entropy deficit. This could be useful for computational searches for entropy inequalities. Exact first-order descent is elementary; a separately developed numerical method should not be claimed on the strength of the theorem alone.

Recommended next publication step: retain this as a clearly attributed research note or a self-contained analytic section, with the full proof, sharp binary example, domain counterexamples, coefficient and dimension dependence, and covariance conditioning stated explicitly. A human specialist should assess originality and relevance before strong priority or publication claims. No numerical experiment, AI review, or formalization of a finite combinatorial core constitutes peer review of the analytic theorem.

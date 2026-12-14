# Independent sector completion, rigidity, and fixed-background asymptotic audit

## 1. Established input and notation

Let a pure state \(\psi_0\) on \(A,E_1,\ldots,E_h,B\) satisfy the averaged entropy equality \(D=0\). Each nonnegative split conditional mutual information then vanishes, so the reduced state on \(AE\) is a quantum Markov star centered at \(A\).

The established input is Poulin and Hastings, arXiv:1012.2050, Appendix Theorem 2 and its definition of root splitting in equations (A8)–(A10). It gives a direct-sum tensor decomposition of the center for a Markov star. Source: https://arxiv.org/pdf/1012.2050, printed pages 6–7. The following support-block and Fourier consequences are derived here; the star structure theorem itself is prior work.

For a cut \(AS\), let \(P_{L,S}\) and \(P_{R,S}\) be the supports of the two reduced states of \(\psi_0\), extended to the full space. They act on disjoint cut sides and commute. Define
\[
R_S=(I-P_{L,S})(I-P_{R,S}),\quad
G=\mathbb E_SR_S-\frac{R_\varnothing+R_E}{2},\quad
H=\sum_{|J|\ge2}\widehat R_J^2.
\]

## 2. Purification and all terminal sectors

Discard zero-weight sectors in the star decomposition and restrict each center factor to the support of its marginal. Then
\[
\operatorname{supp}\rho_A=\bigoplus_j A_j,\quad
A_j=\bigotimes_i A_{i,j},\quad
\rho_{AE}=\bigoplus_jp_j\bigotimes_i\rho^{(j)}_{A_{i,j}E_i}.
\]
A spectator center factor can be included or absorbed into one factor. The zero-helper case is separately trivial.

Purify each local state minimally into \(B_{i,j}\). A minimal purification of the whole direct sum has
\[
\operatorname{supp}\rho_B=\bigoplus_j B_j,\qquad
B_j=\bigotimes_iB_{i,j},
\]
and
\[
\psi_0=\sum_j\sqrt{p_j}\bigotimes_i
\psi_{i,j}^{A_{i,j}E_iB_{i,j}}.
\]
Every other purification differs by an isometry on its \(B\)-support. Such a fixed terminal isometry preserves every cut under consideration. The complement of the support in the physical terminal is retained below.

The entire excitation Hilbert space decomposes by \(A\)-sector and \(B\)-sector, plus their support complements. All \(R_S\) preserve these blocks. The excitation need not be diagonal in the classical sector labels: an arbitrary coherent superposition of \((j,k)\) blocks is allowed.

### Inside both terminal supports

On the block \(A_j\otimes E\otimes B_k\), regroup tensor factors as
\[
\bigotimes_i(A_{i,j}\otimes E_i\otimes B_{i,k}).
\]
The left and right cut supports restrict to
\[
P_{L,S}=\prod_{i\in S}P^+_{i,j},\qquad
P_{R,S}=\prod_{i\notin S}P^-_{i,k}.
\]
Unselected left center factors and selected right purifying factors have full marginal support by construction. The local projections on the same helper factor may fail to commute, especially when \(j\ne k\). Operators on distinct regrouped factors commute.

Therefore
\[
R_S=(I-\prod_{i\in S}P^+_{i,j})
     (I-\prod_{i\notin S}P^-_{i,k}).
\]
This is exactly the product-support model already proved by the entropy-rigidity agent. Its endpoints vanish, so \(G=\mathbb E R_S\) on these blocks.

### Outside exactly one terminal support

If the excitation is outside the support of \(\rho_A\) but inside \(B_k\), every left support vanishes on that block, and
\[
R_S=I-\prod_{i\notin S}P^-_{i,k}.
\]
The analogous other side gives \(R_S=I-\prod_{i\in S}P^+_{i,j}\). All projections in each such family commute.

If the excitation is outside both terminal supports, \(R_S=I\) for all cuts, so \(G=H=0\). This block contributes only a constant Fourier component.

These four block types exhaust the full excitation space. Because their reducing projections are common to every \(R_S\), all Walsh coefficients and their squared energies decompose orthogonally into the same blocks. Cross-sector coherence cannot introduce omitted interference terms.

## 3. One-sided blocks and the global half inequality

Simultaneously diagonalize the one-sided local projections. On a joint eigenspace let \(m\) be the number of local projection failures. For \(m=0\), the scalar cut function vanishes. For \(m\ge1\), it is a one-sided OR function:
\[
r(S)=1-\mathbf1_{\{\text{all m failed coordinates lie in S}\}},
\]
up to complementing the cube.

Its mean is \(1-2^{-m}\), and its endpoints are zero and one. Consequently
\[
G=\frac12-2^{-m}.
\]
Its nonconstant Fourier coefficients on nonempty subsets of the m failed coordinates have magnitude \(2^{-m}\). Thus
\[
H=\frac{2^m-m-1}{4^m},
\]
and, more usefully,
\[
K:=\sum_{|J|\ge2}|J|\widehat R_J^2
=\frac{m(2^{m-1}-1)}{4^m}
=\frac{m}{2^m}G\le\frac12G.
\]
The inequality \(m\le2^{m-1}\) holds for every integer \(m\ge1\). It follows that \(H\le K/2\le G/4\). The one-sided coefficient one quarter is attained at m=2.

On inside/inside blocks the proved self-bounding argument gives \(H\le G/2\). Direct summation therefore proves the global operator inequality
\[
\boxed{0\preceq H\preceq\frac12G}
\]
for the support-opening projectors of every fixed exact-Markov background, including nonfaithful terminal marginals and coherent cross-sector perturbations.

## 4. Quantitative near-extremality

Write
\[
W_{\ge3}=\sum_{|J|\ge3}(|J|-2)\widehat R_J^2,
\]
and let \(G_{\rm one}\) be the restriction of \(G\) to the sectors outside exactly one terminal support.

On inside/inside blocks, the original self-bounding proof gives
\[
\frac12G-H=
\frac12\left(G-\sum_J|J|\widehat R_J^2\right)
+\frac12\sum_{|J|=1}\widehat R_J^2
+\frac12W_{\ge3},
\]
with each term positive.

On one-sided blocks, \(H=(K-W_{\ge3})/2\) and \(K\le G/2\), so
\[
\frac12G-H\ \succeq\ \frac14G+\frac12W_{\ge3}.
\]
Consequently the global inequality is
\[
\boxed{\frac12G-H\succeq
\frac14G_{\rm one}+\frac12W_{\ge3}.}
\]

For an excitation \(\phi\), set \(d=\langle\phi,G\phi\rangle>0\). If
\[
\langle\phi,H\phi\rangle\ge(\tfrac12-\delta)d,
\]
then
\[
\langle\phi,G_{\rm one}\phi\rangle\le4\delta d,\qquad
\sum_{|J|\ge3}(|J|-2)\|\widehat R_J\phi\|^2\le2\delta d.
\]
On the inside/inside part, the degree-one Fourier energy and self-bounding defect also each have expectation at most \(2\delta d\).

The first assertion controls one-sided DEFICIT weight, not raw excitation norm. A one-sided m=1 direction has \(G=H=0\) and can carry arbitrary affine amplitude. Likewise, a component outside both terminal supports is invisible to this deficit.

## 5. Independent Schmidt-block asymptotic audit

Consider a fixed finite-dimensional C² normalized pure-state path
\[
\psi(s)=\psi_0+s\phi+O(s^2),\qquad s\downarrow0.
\]
At one cut use fixed Schmidt bases of \(\psi_0\), and represent the amplitude as
\[
M(s)=M_0+sN+O(s^2),\qquad
M_0=\begin{pmatrix}A&0\\0&0\end{pmatrix},
\]
where A is invertible on the original Schmidt support. Let \(Q_L,Q_R\) be the complementary support projectors and \(E=Q_LNQ_R\).

The C² spectral projection \(Q_L(s)\) onto the small-eigenvalue cluster of \(M(s)M(s)^*\) satisfies
\[
Q_L(s)M(s)=sE+O(s^2).
\]
The derivative of the projection cancels the lower-left tangent block. Equivalently, first-order left and right block rotations reduce the small singular block to \(sE+O(s^2)\).

Hence the new singular values are \(s\sigma_j(E)+O(s^2)\). A zero singular value of E produces only O(s²) singular values, hence O(s⁴) density eigenvalues. The small density eigenvalues have leading multiset \(s^2\operatorname{Spec}(EE^*)\).

Put \(L(s)=\log(1/s^2)\). Positive old eigenvalues contribute a C² entropy term. New eigenvalues give
\[
f(s)=f(0)+s\ell+s^2L(s)\|E\|_{\rm HS}^2+O(s^2).
\]

For the modular vector, the potentially singular scalar factor can be written
\[
-\sigma\log(\sigma^2)
=L(s)\sigma-s(\sigma/s)\log((\sigma/s)^2).
\]
Every small singular value is O(s), and \(x\log(x^2)\), with value zero at zero, is bounded on every bounded nonnegative interval. Thus the remainder is O(s) even if E is singular. Combined with the small-cluster projection identity, this yields
\[
(-\log\rho_L(s))M(s)
=(-\log\rho_L(0))M_0+sL(s)E+O(s).
\]
The large spectral cluster varies by O(s). Centering by the entropy also changes only O(s), because \(s^2L(s)=o(s)\). In vector form,
\[
v_S(s)=v_S(0)+sL(s)R_S\phi+O(s).
\]

For complex amplitudes, the right matrix projector acts on the conjugate right Schmidt space; vectorization corresponds to the physical tensor projector. Fixed Schmidt bases make the base support projectors diagonal and avoid an implicit transpose/conjugation error.

At the equality background the vector field is affine, and the first variation of D vanishes. The latter follows either from the exact saturation stationarity theorem or from differentiability of the amplitude entropy functional and nonnegativity in all tangent directions. Therefore
\[
D(s)=s^2L(s)d_\phi+O(s^2),\qquad
R_2(s)=s^2L(s)^2h_\phi+O(s^2L(s)),
\]
where
\[
d_\phi=\langle\phi,G\phi\rangle,\qquad
h_\phi=\langle\phi,H\phi\rangle.
\]
If \(d_\phi>0\), then
\[
\log(1/D(s))=L(s)-\log L(s)-\log d_\phi+o(1),
\]
and
\[
\lim_{s\downarrow0}\frac{R_2(s)}{D(s)\log(1/D(s))}
=\frac{h_\phi}{d_\phi}\le\frac12.
\]

This proves the claimed fixed-background, positive-opening-deficit asymptotic. It is not a uniform theorem over moving equality backgrounds or over tangents with \(d_\phi\to0\).

## 6. Remaining asymptotic gap

If \(d_\phi=0\), the operator inequality implies \(h_\phi=0\), so the leading logarithmic opening vector is affine. The preceding estimates then give only \(D(s)=O(s^2)\) and \(R_2(s)=O(s^2)\), not a universal sharp ratio. Moving backgrounds, multiple small spectral scales, and higher-order opening directions remain separate questions.

The optimal normalized covariance tail is at most R2. Its leading value need not equal R2 when the affine background covariance is degenerate. No uniform maximum-error bound follows from this mean-Walsh statement.

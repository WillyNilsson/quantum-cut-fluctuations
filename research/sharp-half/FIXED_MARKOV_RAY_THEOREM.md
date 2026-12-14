# Sharp one-half suppression along regular support-opening rays

14 December 2026. **Status:** complete mathematical proof for every fixed finite-dimensional entropy-equality background and every twice continuously differentiable purification path whose first support-opening deficit is positive. The operator reduction has been independently checked by the parent and both sibling agents. This is not a uniform theorem over arbitrary moving backgrounds or a theorem for zero-deficit tangent directions.

## 1. Definitions and statement

Let `A`, `B`, and `E_1,...,E_h` be finite-dimensional quantum systems, with `h >= 1`. Write `E=[h]`. For a normalized pure vector `psi` define

\[
 f_S(\psi)=S(\rho_{AS}),\qquad
 v_S(\psi)=(K_{AS}-f_S(\psi))\psi,
 \qquad K_{AS}=-\log\rho_{AS}
\]

on the marginal support. Its assignment on the marginal kernel is immaterial. All operators are extended by the identity on the complementary systems. Let

\[
 D(\psi)=\mathbb E_S f_S(\psi)
       -\frac{f_\varnothing(\psi)+f_E(\psi)}2
 =\frac12\mathbb E_S I(S:E\setminus S\mid A)_\psi\ge0,
\]

and let the error of the affine Walsh approximation be

\[
 R_2(\psi)=\sum_{|J|\ge2}\|\widehat v_J(\psi)\|^2.
\]

Fix a normalized `psi_0` with `D(psi_0)=0`. For each cut let `P_AS` and `P_BS^c` be its two reduced-state support projections at `psi_0`, extended to the full Hilbert space, and put

\[
 R_S=(I-P_{AS})(I-P_{B(E\setminus S)}),\qquad
 G=\mathbb E_S R_S-\frac{R_\varnothing+R_E}{2},
 \qquad H=\sum_{|J|\ge2}\widehat R_J^{\,2}.
\]

The two factors in `R_S` act on opposite sides of the cut, so `R_S` is an orthogonal projection. The central operator assertion is

\[
 \boxed{0\preceq H\preceq \tfrac12G.} \tag{1}
\]

In particular `G` is positive semidefinite. The constant `1/2` is sharp.

Now let `psi(s)` be any normalized `C^2` pure-state path for `s` in a neighborhood of zero, with

\[
 \psi(s)=\psi_0+s\phi+O(s^2),\qquad
 d_\phi=\langle\phi,G\phi\rangle>0.
\]

No product or incoherence assumption is made on `phi`. Then, as `s` decreases to zero through positive values,

\[
 D(\psi(s))=s^2\log(1/s^2)d_\phi+O(s^2), \tag{2}
\]

\[
 R_2(\psi(s))=s^2\log^2(1/s^2)
       \langle\phi,H\phi\rangle
       +O\!\left(s^2\log(1/s^2)\right), \tag{3}
\]

and hence

\[
 \boxed{\lim_{s\downarrow0}
 \frac{R_2(\psi(s))}
 {D(\psi(s))\log(1/D(\psi(s)))}
 =\frac{\langle\phi,H\phi\rangle}{d_\phi}
 \le\frac12.} \tag{4}
\]

The constants in the `O` terms may depend on the fixed background and path. Their uniformity as the background moves is not asserted. The optimal normalized covariance tail beyond `h+1` directions is bounded above by `R_2`, so it satisfies the same upper limsup. Equality for that tail additionally requires that the background affine directions retain sufficient rank; the Walsh statement alone does not establish this.

## 2. Established equality structure

Since every conditional mutual information in the average defining `D` is nonnegative, `D(psi_0)=0` implies that every one of them vanishes. The conditional mutual information chain rule gives the Markov-tree conditions for the star with center `A` and leaves `E_i`.

The star structure theorem is established prior work: **David Poulin and Matthew B. Hastings, _Markov entropy decomposition: a variational dual for quantum belief propagation_, arXiv:1012.2050, Appendix A, Theorem 2**, equations (A8)--(A15), PDF pages 6--7. Primary source: <https://arxiv.org/pdf/1012.2050>. Their theorem recursively applies the Hayden--Jozsa--Petz--Winter structure theorem and does not require full rank.

Restricting each occupied marginal factor to its support, its conclusion can be written

\[
 \mathcal H_A^0=\operatorname{supp}\rho_A^0
   =\bigoplus_{j\in\mathcal J}\bigotimes_{i=1}^h\mathcal H_{A_i^j},
 \qquad
 \rho_{AE}^0=\bigoplus_j p_j\bigotimes_{i=1}^h\rho_{A_i^jE_i}^j,
 \quad p_j>0. \tag{5}
\]

Every reduced `rho_(A_i^j)` is faithful on `H_(A_i^j)` after this restriction. Purify every local factor by a system `B_i^j` of its rank. By a fixed local isometry on `B`, the given purification has the form

\[
 \mathcal H_B^0=\operatorname{supp}\rho_B^0
   =\bigoplus_j\bigotimes_i\mathcal H_{B_i^j},
 \qquad
 \psi_0=\sum_j\sqrt{p_j}\bigotimes_i\omega_i^j,
 \quad \omega_i^j\in A_i^jE_iB_i^j. \tag{6}
\]

The summands have matching `A` and `B` sector labels. Every reduced `rho_(B_i^j)` is faithful on the chosen purification factor. Complete the terminal spaces by the unused complements

\[
 \mathcal H_A=\mathcal H_A^0\oplus\mathcal H_A^\perp,
 \qquad
 \mathcal H_B=\mathcal H_B^0\oplus\mathcal H_B^\perp.
\]

The full ambient Hilbert space, including an arbitrary excitation, decomposes into the joint terminal sectors `(j,k)`, `(perp,k)`, `(j,perp)`, and `(perp,perp)`. **The two occupied labels need not coincide.** All support projections in (1) are block diagonal for this decomposition. Thus cross-sector coherent excitations are covered by an operator inequality on the full direct sum; no dephasing of the excitation is imposed.

## 3. Occupied terminal sectors

On an occupied joint sector `(j,k)`, group the local factors as

\[
 \mathcal H_i=\mathcal H_{A_i^j}\otimes
              \mathcal H_{E_i}\otimes\mathcal H_{B_i^k}.
\]

Let `P_i^+` be the support of `rho_(A_i^j E_i)^j`, with identity on `B_i^k`, and let `P_i^-` be the support of `rho_(E_i B_i^k)^k`, with identity on `A_i^j`. Their same-site commutator can be arbitrary. Their different-site commutators vanish. Formulae (5)--(6) give

\[
 P_{AS}=\prod_{i\in S}P_i^+,\qquad
 P_{B(E\setminus S)}=\prod_{i\notin S}P_i^-.
\]

Consequently

\[
 R_S=\left(I-\prod_{i\in S}P_i^+\right)
     \left(I-\prod_{i\notin S}P_i^-\right),
 \qquad R_\varnothing=R_E=0. \tag{7}
\]

The sharp product-support theorem proved in `SUPPORT_OPENING_HALF_BOUND.md` gives

\[
 \sum_J |J|\widehat R_J^2\preceq\mathbb E_S R_S,
 \qquad H\preceq\frac12\mathbb E_S R_S=\frac12G. \tag{8}
\]

For completeness, its mechanism is finite and elementary. Adjacent `R_S` commute: after conditioning on the other-site products `A` and `B`, their four `(A,B)` sectors are `(I,I)`, `(I-P_i^-,0)`, `(0,I-P_i^+)`, and `(0,0)`. At a fixed cut the positive drops on selected coordinates are mutually orthogonal "exactly one failed `P_i^+`" events and sum to at most `R_S`; the drops on unselected coordinates are the analogous events for `P_i^-` and also sum to at most `R_S`. Hence the sum of all positive drops is at most `2R_S`. Flip invariance and the Walsh Dirichlet identity give

\[
 4\sum_J|J|\widehat R_J^2
 =\mathbb E_S\sum_i(R_S-R_{S\triangle\{i\}})^2
 \preceq4\mathbb E_SR_S.
\]

This proof makes no invalid passage from scalar positive parts to noncommuting operator positive parts.

## 4. Terminal-support complements

On `(perp,k)`, the left support vanishes for every cut and

\[
 R_S=I-\prod_{i\notin S}P_i^-.
\]

The local projections commute across sites. In a common eigenblock let `F` be the set of failed projections and `r=|F|`. If `r=0`, the entire field is zero. For `r>=1`, the scalar field is

\[
 R_S=1-\mathbf1_{F\subseteq S}.
\]

Its endpoint deficit and high Walsh energy are respectively

\[
 G_r=\frac12-2^{-r},\qquad
 H_r=2^{-r}-(r+1)4^{-r}. \tag{9}
\]

For `r=1`, both vanish and the field is affine. For `r>=2`,

\[
 H_r\le\frac14G_r, \tag{10}
\]

with equality at `r=2`. An elementary proof multiplies (10) by `4^r`: it becomes

\[
 2^r-r-1\le2^{2r-3}-2^{r-2}.
\]

It is equality for `r=2`; for `r>=3`, subtracting the left side gives
`2^(r-2)(2^(r-1)-5)+r+1`, which equals 2 at `r=3` and is positive for `r>=4`. Thus the maximum nonzero ratio `1/4` is attained only at failure count 2.

The block `(j,perp)` is the reflected version, with the same bound. On `(perp,perp)` one has `R_S=I` for every cut and `G=H=0`. Combining all blocks with (8) proves (1).

## 5. Matrix-amplitude expansion, including singular marginals

Here is the analytic step rather than an assumed entropy expansion. Let a normalized `C^2` matrix-amplitude curve be

\[
 M(s)=M_0+sN+O(s^2),\qquad \|M(s)\|_{\mathrm{HS}}=1.
\]

Let `P_L`, `P_R` be the left and right singular support projections of `M_0`, and `Q_L=I-P_L`, `Q_R=I-P_R`. The right singular space is the conjugate of the physical right subsystem: a physical action by `A tensor B` sends an amplitude matrix `M` to `A M B^T`. One may choose the fixed Schmidt bases at zero so that the base support projections are diagonal, or keep this transpose convention explicitly when unflattening. Put

\[
 T=Q_LNQ_R,\qquad L_s=\log(1/s^2).
\]

Then

\[
 S(M(s)M(s)^*)=S(M_0M_0^*)+s\ell+s^2L_s\|T\|_{\mathrm{HS}}^2+O(s^2), \tag{11}
\]

where `ell` is the entropy first variation, and

\[
 [K(s)-S(M(s)M(s)^*)]M(s)
 =[K(0)-S(M_0M_0^*)]M_0+sL_sT+O(s). \tag{12}
\]

Here `K(s)` is minus the logarithm on the support. These are statements in Hilbert--Schmidt norm. A value of `K` on a kernel is never applied to a nonzero amplitude there.

### Proof

Separate the positive singular values of `M_0` from zero by a fixed small spectral contour. The corresponding large-singular-value projections `P_L(s)`, `P_R(s)` and their complements `Q_L(s)`, `Q_R(s)` are `C^2`. Functional calculus on the separated positive spectrum shows that its entropy and modular-amplitude contributions are `C^2` and `C^1`, respectively.

The small amplitude block is

\[
 B(s)=Q_L(s)M(s)=M(s)Q_R(s).
\]

Since `Q_L(s)M(s)P_R(s)=0`, differentiating at zero gives

\[
 Q_L'(0)M_0+Q_LNP_R=0.
\]

Thus `B(0)=0` and

\[
 B'(0)=Q_L'(0)M_0+Q_LN=Q_LNQ_R=T,
 \qquad B(s)=sC(s),\quad C(s)=T+O(s). \tag{13}
\]

The entropy of the small singular block is exactly

\[
 -\operatorname{Tr}B(s)B(s)^*\log(B(s)B(s)^*)
 =s^2L_s\|C(s)\|_{\mathrm{HS}}^2
   -s^2\operatorname{Tr}C(s)C(s)^*\log(C(s)C(s)^*).
\]

The last trace is bounded, because `x log x` extends continuously at zero on bounded intervals. Also `||C(s)||^2=||T||^2+O(s)` and `s^3 L_s=O(s^2)`. Adding the smooth positive-spectrum contribution proves (11).

Likewise the small-block modular amplitude is

\[
 -\log(B(s)B(s)^*)B(s)
   =sL_sC(s)-s\log(C(s)C(s)^*)C(s)
   =sL_sT+O(s).
\]

The matrix map `C -> log(CC*)C`, zero on the kernel, is bounded on bounded sets: its singular values are `2 sigma log sigma`, which are continuous at zero. This also follows from continuous functional calculus on the Hermitian dilation of `C`. Adding the regular contribution gives the uncentered version of (12). Centering changes it only by `O(s)`, since (11) gives `S(s)=S(0)+O(s)` and `M(s)=M_0+O(s)`. This proves (12).

The crucial support block is **double-sided**: `Q_LNQ_R`. A single-sided kernel component may merely rotate the original Schmidt support and need not create entropy at order `s^2 log(1/s^2)`.

## 6. Application to the averaged deficit

Flatten the pure amplitude across each cut `AS | B(E\setminus S)`. The matrix `T` in (11)--(12) is precisely the global vector `R_S phi` after undoing the flattening. Therefore

\[
 f_S(\psi(s))=f_S(\psi_0)+s\ell_S
              +s^2L_s\|R_S\phi\|^2+O(s^2),
\]

\[
 v_S(\psi(s))=v_S(\psi_0)+sL_sR_S\phi+O(s).
\]

Because `D` is everywhere nonnegative and differentiable on the normalized pure-state sphere, its first variation vanishes at `psi_0`. Hence its linear combination of the `ell_S` is zero. The entropy formula becomes (2), using `R_S^2=R_S`.

The base field `v_S(psi_0)` is affine. This follows either from the already established exact-saturation fluctuation theorem or directly by taking logarithms of the tensor factors in (5) on their supports. Its high Walsh coefficients vanish. Taking high Walsh coefficients of the vector expansion gives

\[
 \widehat v_J(\psi(s))=sL_s\widehat R_J\phi+O(s),\qquad |J|\ge2.
\]

There are finitely many cuts, so squaring and summing proves (3). For `d_phi>0`, (2) also gives

\[
 \log(1/D(\psi(s)))=L_s-\log L_s-\log d_\phi+o(1),
\]

which proves the equality and inequality in (4).

The same result applies to mixed quantum states along any path admitting a `C^2` purification: absorb the purifying system into terminal `B`. The covariance Gram matrix and its Walsh residual are independent of the chosen purification. For example, a linear mixture of a fixed state and a second state has an analytic flagged purification in the amplitude parameter `s=sqrt(t)`. This statement does not assert that every arbitrarily prescribed density-matrix path has a twice differentiable canonical square root in its original parameter.

## 7. Sharpness and scope

A rare pure entangled pair between two helpers, with a fixed independent background on the terminal-helper factors, gives

\[
 D=\tfrac12h_2(t),\qquad R_2=\tfrac14V(t),
 \qquad V(t)\sim t\log^2(1/t),
\]

so `R_2/[D log(1/D)] -> 1/2`. The corresponding amplitude parameter is `s=sqrt(t)` and `d_phi>0`. Thus (4) has the optimal coefficient within its stated path class. With a background having `h+1` independent affine fluctuation directions, the optimal covariance tail has the same leading coefficient, as established for the graph examples.

What has now been resolved is the fixed-background structural reduction: classical sectors, coherent cross-sector perturbations, nonfaithful terminal marginals, and arbitrary noncommuting local support pairs are all included. What remains unresolved for general `h` is a uniform theorem along arbitrary sequences, especially paths with `d_phi=0`, moving equality backgrounds, and multiple spectral scales. No argument here passes a path-dependent `O(s^2)` bound through such a limit.


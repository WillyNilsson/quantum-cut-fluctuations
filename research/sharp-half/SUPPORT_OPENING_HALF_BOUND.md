# A sharp one-half bound for noncommuting product-support openings

14 December 2026. **Status:** proved operator theorem, independently audited by the adversarial/prior-art agent. It covers arbitrary local projector pairs and arbitrary entangled excitation vectors. It does not yet prove the universal quantum entropy theorem, because the reduction of all entropy-equality backgrounds and all limiting paths to this support model remains to be justified.

## 1. Operator theorem

Let `H=⊗_{i=1}^h H_i`, with an optional spectator factor. On each factor choose arbitrary orthogonal projections `P_i^+` and `P_i^-`. They need not commute with one another. Operators on distinct factors commute. For `S⊆[h]`, define

\[
 A_S=\prod_{i\in S}P_i^+,
 \qquad B_S=\prod_{j\notin S}P_j^-,
 \qquad R_S=(I-A_S)(I-B_S).
\]

Empty products are the identity. Every `R_S` is an orthogonal projection, and `R_empty=R_full=0`. Let

\[
 \widehat R_J=2^{-h}\sum_S\chi_J(S)R_S,
 \qquad M=\widehat R_\varnothing=\mathbb E_S R_S.
\]

Then the following operator inequalities hold:

\[
 \boxed{\sum_J |J|\,\widehat R_J^2\preceq M,}
 \qquad
 \boxed{\sum_{|J|\ge2}\widehat R_J^2\preceq\frac12 M.} \tag{1}
\]

Thus, for every excitation vector `φ`, including arbitrary entangled vectors across the factors,

\[
 \sum_{|J|\ge2}\|\widehat R_J\phi\|^2
 \le\frac12\mathbb E_S\|R_S\phi\|^2. \tag{2}
\]

The constant `1/2` is sharp, already with two active factors and commuting projections. Noncommuting local projectors do not enlarge it within this full model.

## 2. Adjacent projections commute

Fix coordinate `i`, and fix the other coordinates of `S`. Put

\[
 A=\prod_{j\in S\setminus\{i\}}P_j^+,
 \qquad B=\prod_{j\notin S\cup\{i\}}P_j^-.
\]

These are commuting projections on disjoint factors and commute with both local projections at `i`. The cuts without and with `i` give

\[
 R_0=(I-A)(I-BP_i^-),
 \qquad R_1=(I-AP_i^+)(I-B).
\]

Decompose into the four joint eigenspaces of `(A,B)`:

| `(A,B)` | `R_0` | `R_1` |
| --- | --- | --- |
| `(0,0)` | `I` | `I` |
| `(0,1)` | `I-P_i^-` | `0` |
| `(1,0)` | `0` | `I-P_i^+` |
| `(1,1)` | `0` | `0` |

Therefore adjacent `R_0,R_1` commute, regardless of the commutator of `P_i^+` and `P_i^-`. Their positive drops are projections:

\[
 (R_1-R_0)_+=A(I-B)(I-P_i^+),
 \qquad
 (R_0-R_1)_+=(I-A)B(I-P_i^-). \tag{3}
\]

For commuting projections `P,Q`,

\[
 (P-Q)^2=(P-Q)_++(Q-P)_+.
\]

This elementary identity will convert positive drops into Fourier energy. No analogous identity for arbitrary noncommuting neighboring projections is silently assumed.

## 3. Two operator self-bounding groups

For a fixed cut `S` write

\[
 D_i(S)=(R_S-R_{S\triangle\{i\}})_+.
\]

If `i∈S`, equation (3) gives

\[
 D_i(S)=
 \left(\prod_{j\in S\setminus\{i\}}P_j^+\right)
 (I-P_i^+)(I-B_S).
\]

The projectors

\[
 F_i^+=\left(\prod_{j\in S\setminus\{i\}}P_j^+\right)(I-P_i^+),
 \qquad i\in S,
\]

are mutually orthogonal: for `i≠j`, their product contains both `P_i^+` and `I-P_i^+`. Each is a subprojection of `I-A_S`. Hence

\[
 \sum_{i\in S}D_i(S)
 =\left(\sum_{i\in S}F_i^+\right)(I-B_S)
 \preceq(I-A_S)(I-B_S)=R_S. \tag{4}
\]

Likewise, for `i∉S`,

\[
 D_i(S)=(I-A_S)
 \left(\prod_{j\notin S\cup\{i\}}P_j^-\right)(I-P_i^-),
\]

and the analogous mutually orthogonal subprojections sum to at most `I-B_S`. Therefore

\[
 \sum_{i\notin S}D_i(S)\preceq R_S,
 \qquad
 \boxed{\sum_{i=1}^h D_i(S)\preceq2R_S.} \tag{5}
\]

This is the operator analogue of a two-sided self-bounding estimate. The two groups are explicit and use the tensor-product support structure. It is not being inferred from a scalar inequality by an invalid replacement of scalar positive parts with operator positive parts.

## 4. Walsh energy

Adjacent commutation and the flip-invariance of the uniform cube measure give

\[
 \mathbb E_S\sum_i(R_S-R_{S\triangle\{i\}})^2
 =2\mathbb E_S\sum_iD_i(S)
 \preceq4M. \tag{6}
\]

The operator-valued Walsh identity is exact:

\[
 \mathbb E_S\sum_i(R_S-R_{S\triangle\{i\}})^2
 =4\sum_J |J|\widehat R_J^2. \tag{7}
\]

It follows simply by expanding the finite Fourier sum; character orthogonality kills all cross terms even though different coefficient operators need not commute. Equations (6)–(7) prove the first inequality in (1). Since each `widehat R_J` is self-adjoint, its square is positive semidefinite. The second follows by discarding degree-one terms and using `|J|≥2` on the remaining terms.

Also, because `R_S²=R_S`, operator Parseval gives

\[
 M=\sum_J\widehat R_J^2.
\]

Consequently the higher-degree operator can equivalently be written

\[
 H=M-M^2-\sum_i\widehat R_{\{i\}}^2,
\]

matching the operator tested numerically in the prior exploration. The proof covers all unequal-angle cases and all entangled excitation vectors at once, so further numerical searches inside this family cannot refute `1/2`.

## 5. Sharpness and equality conditions

Take two active coordinates, with both local projections equal to zero; take all projections on any other coordinates equal to the identity. Then `R_S=I` exactly when the cut separates those two active coordinates. Thus

\[
 R_S=\tfrac12(I-x_1x_2I),\quad
 M=I/2,\quad \widehat R_{\{1,2\}}=-I/2.
\]

Equation (1) is equality. This is the same quadratic geometry as one rare helper-helper pair.

The positive decomposition

\[
 \frac12M-\sum_{|J|\ge2}\widehat R_J^2
 =\frac12\left(M-\sum_J|J|\widehat R_J^2\right)
   +\frac12\sum_{|J|=1}\widehat R_J^2
   +\frac12\sum_{|J|\ge3}(|J|-2)\widehat R_J^2
\]

shows that equality on an excitation vector requires no degree-one contribution, no contribution above degree two, and saturation of the operator self-bounding energy on that vector. This supports the special role of graph-pair perturbations without establishing that every entropy-equality perturbation has this form.

## 6. Conditional implication for entropy asymptotics

Suppose a fixed-background quantum perturbation admits a support-opening expansion

\[
 v_S(t)=v_S^{(0)}+\sqrt t\log(1/t)R_S\phi
                  +o(\sqrt t\log(1/t)),
\]

where the base field `v^(0)` is affine, and the entropy deficit has

\[
 D(t)=t\log(1/t)\,d_0+o(t\log(1/t)),
 \qquad d_0=\mathbb E_S\|R_S\phi\|^2>0.
\]

Then the Walsh residual obeys

\[
 R_2(t)=t\log^2(1/t)
          \sum_{|J|\ge2}\|\widehat R_J\phi\|^2
           +o(t\log^2(1/t)),
\]

and (2) gives

\[
 \limsup_{t\downarrow0}
 \frac{R_2(t)}{D(t)\log(1/D(t))}\le\frac12.
\]

The optimal normalized covariance tail is at most this Walsh residual. It may be smaller if the background affine covariance is degenerate; no equality with the tail is inferred without a separate spectral argument.

## 7. What remains unproved

1. A simultaneous Markov decomposition for all exact `D=0` states that yields the stated product-support opening model, including classical sectors, nonfaithful terminal marginals and cross-sector coherent perturbations.
2. The support-opening expansion for all paths relevant to a universal limsup, rather than only fixed-background regular paths.
3. Control of directions with `d0=0`, moving backgrounds, multiple small spectral scales and potentially singular Markov strata.

Thus the new theorem closes the entire previously tested noncommuting local-projector family but does not yet close the universal coefficient gap. A quantum counterexample would have to exploit a genuine failure of the reduction or a multiscale effect not covered by the fixed-opening assumptions.

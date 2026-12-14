# Independent review: uniform pure-helper compression

**Conclusion:** no mathematical blocker found in the uniform two-term theorem, its sharpness example, the independent-background extension, or the stated near-equality consequence. The uniformity argument resolves a real gap that a fixed-ray expansion alone would leave.

## Reviewed snapshots

- `exploration-round4-entropy/sharp-averaged-compression.tex`, SHA256 `027f33e196ae0abe2805824fdb7f456a47925dab75dc4b5a59d49679183cf9a6`, subsection “Uniform bounds for pure helper resources”, theorem `thm:pure-helper-half`.
- `exploration-round4-counterexamples/UNIFORM_PURE_HELPER_HALF_THEOREM.md`, SHA256 `f01194c08b0a590eb835f29dc04476d169c4c4a8c0680c50217f23ecf62c522d`.

This is an independent mathematical audit, not a Lean verification. The dimensions are fixed; the pure helper state and its maximizing product vector may vary arbitrarily.

## Main statement checked

For a pure helper resource with trivial terminals and averaged cut entropy `D`, its Walsh energy `R_2` above degrees zero and one satisfies, uniformly for sufficiently small positive `D`,

\[
 R_2\le\frac D2\left[\log(1/D)+\log\log(1/D)\right]
        +C_{\mathbf d}D.
\]

Both displayed coefficients are sharp with an `O(D)` remainder whenever two helper dimensions are at least two. The coefficient of the second logarithm is understood with the first coefficient fixed at its optimum. At `D=0`, the resource is a product vector and `R_2=0`.

## Checks of the uniform proof

1. **Closest-product gauge.** A maximizing product vector exists by compactness, and its overlap is positive because product vectors span the full tensor product. Stationarity in both real directions of a complex one-factor variation removes every one-helper excitation. Thus, after local unitaries,

   \[
   \xi=\sqrt{1-\gamma}\,|0\cdots0\rangle+\sqrt\gamma\,\phi,
   \qquad \|\phi\|=1,
   \]

   with excitation support of size at least two. Degenerate maximizers cause no difficulty; the proof uses any maximizer and a bound uniform over all unit directions.

2. **Uniform proximity.** For the largest local marginal eigenvalues, `1-lambda_i <= -log(lambda_i) <= S(rho_i)`. The commuting local rank-one projectors give `gamma <= sum_i S(rho_i) <= h 2^h D`. The last constant is loose but valid. This forces the chosen gauge into the small-amplitude regime uniformly as `D` tends to zero and proves the zero-deficit product assertion.

3. **Common spectral gap.** Along `sqrt(1-s^2) vacuum + s phi`, for `|s| <= 1/16` each reduced state differs from its rank-one base by at most `4|s| <= 1/4` in operator norm. The circle centered at one with radius one half separates the large eigenvalue and has resolvent norm at most four. The amplitude and its first two derivatives are uniformly bounded. Differentiating the Riesz formula therefore supplies uniform first and second derivative bounds for the separated spectral projection. The resulting small amplitude block is `s Q_S phi + O(s^2)` with a uniform constant.

4. **No hidden lower spectral bound on the opening block.** The entropy and modular-vector remainders only require boundedness of `x log x` and `sigma log sigma` on a bounded interval, including zero, and fixed matrix sizes. They do not require the nonzero singular values of `Q_S phi` to stay away from zero. The large cluster is separated uniformly. The regular entropy first derivative is zero at the normalized rank-one base. These points justify the uniform expansions

   \[
   f_S=\gamma L\|Q_S\phi\|^2+O_{\mathbf d}(\gamma),\qquad
   v_S=\sqrt\gamma LQ_S\phi+O_{\mathbf d}(\sqrt\gamma),
   \quad L=\log(1/\gamma).
   \]

5. **Exact excitation coefficients.** For excitation support `I` of size `r >= 2`, the opening indicator is one exactly when the cut separates `I`. Its mean is `mu_r=1-2^{1-r}`. Complement symmetry kills every odd Walsh coefficient, including degree one. Its high-degree Walsh energy is consequently its variance `mu_r(1-mu_r)`. Orthogonal support sectors have no cross terms, giving

   \[
   d_\phi=\sum_Iw_I\mu_{|I|}\in[1/2,1],\qquad
   b_\phi=\sum_Iw_I\mu_{|I|}(1-\mu_{|I|})\le d_\phi/2.
   \]

6. **Inversion and the second logarithm.** The expansions yield `D=gamma L d_phi+O(gamma)` and `R_2=gamma L^2 b_phi+O(gamma L)`. Because `d_phi >= 1/2`, all comparison and inversion constants are uniform. In particular, `gamma L` is comparable to `D`, and

   \[
   L=\log(1/D)+\log\log(1/D)+O_{\mathbf d}(1).
   \]

   The errors left after substituting this relation are `O(D)`, as required. This argument covers moving product gauges and directions as well as nonanalytic sequences.

## Independent check of sharpness

For one weak pure helper pair with Schmidt probabilities `(1-p,p)`, the exact quantities are `D=h_2(p)/2` and `R_2=V(p)/4`. Put `L_p=log(1/p)` and `q=log(1/D)`. Direct expansions give

\[
 h_2(p)=p(L_p+1)+O(p^2),\quad
 V(p)=pL_p^2+O(p^2L_p^2),\quad
 V(p)/h_2(p)=L_p-1+o(1),
\]

and `q=L_p-log(L_p+1)+log 2+o(1)`. Hence

\[
 R_2=\frac D2\left[q+\log q-1-\log2\right]+o(D).
\]

The constant term and both logarithmic coefficients in the manuscript are correct. Either logarithmic coefficient cannot be decreased at fixed optimal preceding coefficient while retaining an `O(D)` remainder.

## Background and covariance scope

For an independent exact-zero-deficit background, entropies add exactly. After purifying a mixed background into the excluded terminal, centered modular vectors add as tensor summands. The background's high Walsh coefficients vanish by its exact affine property, so the identities `D(beta tensor xi)=D(xi)` and `R_2(beta tensor xi)=R_2(xi)` are exact. They remain true for backgrounds varying with the resource, even with collapsing occupied spectra, since no background-dependent asymptotic estimate is used.

The upper covariance-tail conclusion follows from the existing deterministic approximation bound. The manuscript correctly distinguishes this from sharpness: a bare isolated pair can have zero optimal covariance tail beyond `h+1`, even though its Walsh residual is positive. Adding the stated nondegenerate affine terminal-helper background gives tail `V(p)/4+O(V(p)^2)`. Since `V(p)^2=o(D)`, this transfers the same two-term sharpness to the optimal tail in that augmented construction.

## Near equality

The displayed estimate

\[
 \frac12-\frac{b_\phi}{d_\phi}
       \ge\frac3{16}\sum_{|I|\ge3}w_I
\]

is valid: for `r >= 3`, `mu_r >= 3/4` and `mu_r-1/2 >= 1/4`, while `d_phi <= 1`. It characterizes leading extremality by concentration on two-helper excitation supports. It does not imply factorization into independent physical pairs; the manuscript explicitly avoids that stronger claim.

## Remaining scope boundary

The result does not cover coherent perturbations of arbitrary Markov backgrounds with collapsing marginal spectra unless they split as the independent resource/background tensor product described above. The separate fixed-background theorem has a positive opening-deficit hypothesis. Neither statement alone proves the fully general moving-background one-half conjecture. The reviewed text states this boundary accurately.

# Universal sharp one-half bound with two or three helpers

14 December 2026. **Status:** proved, independently derived by the parent and checked by both mathematical agents. Unlike the fixed-background support-opening result, this theorem is uniform over all states in fixed dimensions and all ways of approaching `D=0`.

## 1. Statement

Use the entropy field `f_S=S(rho_AS)`, centered modular vectors `v_S`, Walsh coefficients, and averaged deficit `D` from the existing manuscript. Natural logarithms are used. Let `d=dim(H_AE)`, and for `0<delta<1` put

\[
 \alpha=1-\delta,\qquad
 B_\delta=\delta\log d+h_2(\delta),\qquad
 H_\delta=\log d+\frac12\log(1/\delta)+1-\frac12\log\alpha.
\]

For **three helpers**, every finite-dimensional pure or mixed state satisfies

\[
 \boxed{\sqrt{R_2+2\|\widehat v_{123}\|^2}
 \le\sqrt{\frac{H_\delta}{\alpha}(D+6B_\delta)}
             +\sqrt{\frac{3\delta}{\alpha}}.} \tag{1}
\]

For **two helpers**, the corresponding bound is

\[
 \boxed{\sqrt{R_2}
 \le\sqrt{\frac{H_\delta}{\alpha}(D+2B_\delta)}
             +\sqrt{\frac{\delta}{\alpha}}.} \tag{2}
\]

The bounds hold for every `D>=0`, with the same freely chosen `delta` for all entropy inequalities. In particular, as `D` decreases to zero in fixed dimensions,

\[
 \boxed{R_2\le\left(\frac12+o_d(1)\right)D\log(1/D).} \tag{3}
\]

For three helpers the stronger weighted result is

\[
 \sum_{|J|=2}\|\widehat v_J\|^2
  +3\|\widehat v_{123}\|^2
 \le\left(\frac12+o_d(1)\right)D\log(1/D). \tag{4}
\]

Thus the triple Walsh coefficient alone has leading coefficient at most `1/6` relative to `D log(1/D)`. The coefficient `1/2` in (3) is optimal, for both the Walsh residual and the optimal normalized covariance tail: use one rare helper-helper entangled pair and the nondegenerate terminal-helper background already constructed in the graph theorem. For zero or one helper, the field is automatically affine.

## 2. Face entropy inequalities

Adopt `x_i=+1` for membership of helper `i` and `x_i=-1` otherwise. For an unordered pair `ij` among three helpers, fix the remaining coordinate `k` to `sigma=+1` or `-1`. The face conditional mutual information is

\[
 u_{ij,\sigma}=f_{i\text{ only}}+f_{j\text{ only}}
                  -f_{\text{neither}}-f_{\text{both}}\ge0,
\]

where all four cuts retain the fixed value of coordinate `k`. Set `F_(ij,sigma)=u_(ij,sigma)/4`. Fourier expansion gives exactly

\[
 F_{ij,\sigma}=-\widehat f_{ij}-\sigma\widehat f_{123},
 \qquad
 z_{ij,\sigma}=-\widehat v_{ij}-\sigma\widehat v_{123}. \tag{5}
\]

Every `F` is a universally nonnegative entropy functional with four coefficients of magnitude `1/4`. Its total absolute coefficient mass is `a=1`, and its positive coefficient mass is `a_+=1/2`. The existing signed entropy-rigidity theorem therefore gives the same estimate for all six faces:

\[
 \|z_{ij,\sigma}\|
 \le\sqrt{\frac{H_\delta}{\alpha}(F_{ij,\sigma}+2B_\delta)}
             +\sqrt{\frac{\delta}{\alpha}}. \tag{6}
\]

No term is divided by its individual entropy gap, so zero face gaps cause no problem.

## 3. Exact scalar and vector sums

For three coordinates, the average of the two opposite endpoint values contains exactly the Fourier terms of even degree. Consequently

\[
 D=-\widehat f_{12}-\widehat f_{13}-\widehat f_{23}.
\]

The signed triple terms cancel in the sum of (5), giving

\[
 \sum_{i<j,\sigma}F_{ij,\sigma}=2D. \tag{7}
\]

The vector cross terms also cancel between the two signs:

\[
 \begin{split}
 \sum_{i<j,\sigma}\|z_{ij,\sigma}\|^2
 &=2\sum_{i<j}\|\widehat v_{ij}\|^2
     +6\|\widehat v_{123}\|^2\\
 &=2R_2+4\|\widehat v_{123}\|^2. \tag{8}
 \end{split}
\]

Apply the Euclidean Minkowski inequality to the six right-hand sides of (6), and use (7):

\[
 \sqrt{\sum\|z_{ij,\sigma}\|^2}
 \le\sqrt{\frac{H_\delta}{\alpha}(2D+12B_\delta)}
             +\sqrt{\frac{6\delta}{\alpha}}.
\]

Dividing by `sqrt(2)` and using (8) proves (1).

With two helpers, `D=u_12/4=-fhat_12` and `z=-vhat_12`. There is a single entropy inequality with the same coefficient masses; (6) directly gives (2).

## 4. Uniform asymptotics and the exact endpoint

Let `L=log(1/D)` and choose `delta=D/L^2` once `D` is small enough. Then

\[
 B_\delta=\frac{D}{L}(1+o_d(1)),\qquad
 H_\delta=\frac12L+\log L+\log d+1+o(1),\qquad
 \alpha\longrightarrow1.
\]

Substitution into (1) gives (4), uniformly in the state at fixed `d`. In particular, the errors do not depend on the smallest nonzero face gap, the spectrum of an equality state, the approach path, or a background rank assumption. The same calculation gives (3) from (2).

At `D=0`, take `delta` to zero directly in (1) or (2). The right-hand side tends to zero, since `H_delta B_delta=O_d(delta log^2(1/delta))`. This recovers exact affine fluctuation geometry.

For a simple closed-form bound, the existing explicit rigidity estimate and Jensen's inequality give, in the three-helper case and for `0<D<=1/4`,

\[
 R_2+2\|\widehat v_{123}\|^2
 \le18D\left(1+\log d+\log\frac3D\right). \tag{9}
\]

Indeed every face gap is at most `2D<=1/2`, and
`sum F log(1/F) <= 2D log(3/D)` for six nonnegative gaps summing to `2D`. The parameterized bound (1) is sharper and applies without this small-gap restriction.

## 5. Scope

The proof uses only universally valid conditional mutual informations and the existing signed entropy-rigidity theorem. Therefore it applies to mixed states through the canonical Hilbert--Schmidt or purified representation exactly as in the manuscript. It controls the average affine Walsh error and hence the normalized covariance tail. It does not assert a helper-independent maximum error over cuts or a uniform guarantee for a sparsely selected family without its sampling factor.

For `h>=4`, `D` also contains even Fourier coefficients of degrees at least four; equation (7) for the elementary faces is then insufficient. Thus this argument closes the universal leading-coefficient question for two and three helpers and makes no universal higher-helper claim.


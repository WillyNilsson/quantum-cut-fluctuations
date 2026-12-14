# Full random-uncrossing coercivity: exact decomposition and method barrier

## Status and scope

This note concerns arbitrary Hilbert-valued cube functions, not entropy-specific fields. It gives an exact orthogonal decomposition of the full random-uncrossing quadratic form and proves the best coercivity constant uniform in helper count. The resulting improvement of the previous entropy argument is modest; it is a method-limit result, not a proposed standalone paper contribution.

Let \(X,Y\in\{-1,1\}^h\) have independent coordinate pairs with mismatch probability \(q\in(0,1)\), uniform marginals, and probabilities \((1-q)/2\) for each equal-sign pair and \(q/2\) for each opposite-sign pair. Write
\[
I=\min(X,Y),\quad U=\max(X,Y),\quad
t=1-2q,\quad \rho=\frac{1-q}{1+q}.
\]
For \(v:\{-1,1\}^h\to H\), let
\[
e=v(X)+v(Y)-v(I)-v(U),\qquad
R_2(v)=\sum_{|J|\ge2}\|\widehat v_J\|^2.
\]

## 1. Biased endpoint coordinates

Define
\[
\xi_i^-=\frac{I_i+q}{\sqrt{1-q^2}},\qquad
\xi_i^+=\frac{U_i-q}{\sqrt{1-q^2}},\qquad
\xi_J^\pm=\prod_{i\in J}\xi_i^\pm.
\]
Within either endpoint marginal these are orthonormal product bases. Jointly,
\[
\mathbb E[\xi_J^-\xi_K^+]=\mathbf1_{J=K}\rho^{|J|}.
\]
Also
\[
\mathbb E[\chi_J(X)\xi_K^-]
=\mathbb E[\chi_J(Y)\xi_K^-]
=\mathbb E[\chi_J(X)\xi_K^+]
=\mathbb E[\chi_J(Y)\xi_K^+]
=\mathbf1_{J=K}\rho^{|J|/2}.
\]
Each identity follows from independence across coordinates and the one-coordinate covariance \(\mathbb E[X_iI_i]=1-q\). Missing or extra coordinates have zero mean.

Let \(A=v(X)+v(Y)\). Its squared norm is
\[
\mathbb E\|A\|^2
=\sum_J2(1+t^{|J|})\|\widehat v_J\|^2.
\]

## 2. Exact projection identity

The subspace of additive endpoint functions consists of \(g(I)+h(U)\). For each nonempty \(J\), the two endpoint basis functions have Gram matrix
\[
\begin{pmatrix}1&\rho^{|J|}\\ \rho^{|J|}&1\end{pmatrix}.
\]
Their two covariance vectors with \(A\) are both \(2\rho^{|J|/2}\widehat v_J\). Therefore the orthogonal projection of \(A\) onto additive endpoint functions is
\[
\Pi A=
2\widehat v_\varnothing+
\sum_{J\ne\varnothing}
\frac{2\rho^{|J|/2}}{1+\rho^{|J|}}\,
(\xi_J^-+\xi_J^+)\widehat v_J.
\]
The constant basis occurs only once, which accounts for the separate first term.

Since \(v(I)+v(U)\) belongs to this subspace, Pythagoras gives the exact identity
\[
\boxed{
\mathbb E\|e\|^2
=\sum_{J\ne\varnothing}\lambda_{|J|}(q)\|\widehat v_J\|^2
+\mathbb E\|\Pi A-v(I)-v(U)\|^2,
}
\]
where
\[
\boxed{
\lambda_k(q)=2[1+(1-2q)^k]
-\frac{8\rho^k}{1+\rho^k}.
}
\]
The same formula has \(\lambda_0=\lambda_1=0\). The coefficients are nonnegative because they are squared orthogonal-projection residuals of single Walsh characters.

This derivation works for real or complex Hilbert-valued functions, using the real norm quadratic form. It does not assume that different vector coefficients are orthogonal.

Consequently
\[
\mathbb E\|e\|^2\ge
\sum_{|J|\ge2}\lambda_{|J|}(q)\|\widehat v_J\|^2
\ge\gamma(q)R_2(v),\qquad
\gamma(q)=\inf_{k\ge2}\lambda_k(q).
\]

## 3. Sharpness uniform in helper count

The relaxation to arbitrary additive endpoint functions is asymptotically attainable by a single cube function as the number of auxiliary coordinates grows.

Fix a degree \(k\ge2\) and use \(k\) principal coordinates \(x\) and \(m\) auxiliary coordinates \(z\). Choose \(0<\eta<q/3\), giving disjoint regions where the auxiliary empirical sign average is within \(\eta\) of \(0,-q,+q\). Define a bounded scalar function \(v_m(x,z)\) as follows:

- In the region near zero, use \(\chi_{[k]}(x)\).
- In the region near \(-q\), use \(c_k\xi_{[k]}^-(x)\).
- In the region near \(+q\), use \(c_k\xi_{[k]}^+(x)\).
- Elsewhere use zero.

Here \(c_k=2\rho^{k/2}/(1+\rho^k)\), and the biased polynomial \(\xi^\pm(x)\) is evaluated at the indicated principal sign vector.

The function is uniformly bounded in \(m\), since \(q\) and \(k\) are fixed. Under a uniform cube input, the auxiliary average converges to zero. Under the intersection marginal it converges to \(-q\), and under the union marginal to \(+q\). The elementary law of large numbers, or Chebyshev's inequality, thus gives the following \(L^2\) limits:

\[
v_m(X)\to\chi_{[k]}(X_{\rm principal}),\quad
v_m(Y)\to\chi_{[k]}(Y_{\rm principal}),
\]
\[
v_m(I)\to c_k\xi^-_{[k]},\qquad
v_m(U)\to c_k\xi^+_{[k]}.
\]
No independence between the four tagged events is needed: the union bound controls their joint exceptional probability.

It follows that
\[
\mathbb E|e_m|^2\longrightarrow\lambda_k(q).
\]
Meanwhile \(v_m\) converges in uniform-cube \(L^2\) to the degree-\(k\) Walsh character. Orthogonal projection onto the constant-and-linear subspace is a contraction, so
\[
R_2(v_m)\longrightarrow1.
\]
Subtracting the affine projection, if desired, leaves the uncrossing defect unchanged.

Thus no constant larger than \(\lambda_k(q)\) can hold uniformly in helper count. Since \(k\) is arbitrary, the exact unrestricted-Hilbert coercivity constant is
\[
\boxed{
\inf_{h\ge2}\ \inf_{R_2(v)>0}
\frac{\mathbb E\|e\|^2}{R_2(v)}
=\inf_{k\ge2}\lambda_k(q).
}
\]

This proves sharpness of the entire full-operator coercivity method, rather than only of a discarded diagonal estimate. The tagging extremizers are arbitrary cube fields; they are not claimed to be quantum modular-vector fields.

## 4. A rigorous exact value at q = 2/3

At \(q=2/3\), \(t=-1/3\) and \(\rho=1/5\). Direct calculation gives
\[
\lambda_2=\frac{224}{117},\qquad
\lambda_3=\frac{352}{189}.
\]
For every \(k\ge4\),
\[
\lambda_k\ge2-\frac2{81}-\frac8{625}
>\frac{352}{189}.
\]
Hence
\[
\gamma(2/3)=\frac{352}{189}.
\]

Combining this exact coercivity with only the scalar estimate
\(\overline u\le2qD\) and the CMI leading estimate with positive coefficient mass two yields a leading coefficient
\[
\frac{4q}{\gamma(q)}.
\]
At \(q=2/3\) this is exactly
\[
\frac{63}{44}=1.431818\ldots.
\]
The prior retained-diagonal argument gave \(3/2\). The full operator therefore improves that route but does not approach \(1/2\).

## 5. Optional numerical optimization

The first two relevant degrees have exact expressions
\[
\lambda_2=\frac{8q^2(q^2-q+1)}{q^2+1},\qquad
\lambda_3=\frac{24q^2(1-q)(2q^2-q+1)}{3q^2+1}.
\]
Their equality has the factor
\[
6q^5-6q^4+9q^3-8q^2+5q-2=0.
\]
Numerically the useful crossing is
\[
q\approx0.6568578058,\qquad
\frac{4q}{\gamma(q)}\approx1.40669056.
\]
A direct numerical scan of degrees 2 through 300 finds degrees two and three controlling this point. These numerical optimization values are diagnostics only; the exact theorem above does not rely on a numerical global-optimization assertion.

Later all-SSA weighted-frame experiments from the parent thread can improve the entropy method much further. The present result should therefore be retained as a precise limitation of this particular random-uncrossing coupling and arbitrary-Hilbert coercivity strategy.

## 6. What this does not bound

R2 is the mean squared residual of the constant-and-linear Walsh reconstruction. It upper-bounds the optimal normalized covariance tail, but is generally not equal to that tail. Neither this calculation nor its tagging examples determines the best uniform pointwise approximation error. A counterexample among arbitrary Hilbert fields is not a quantum counterexample to the proposed entropy-specific coefficient one half.

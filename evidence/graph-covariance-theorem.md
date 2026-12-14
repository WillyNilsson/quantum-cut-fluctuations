# Exact covariance spectra and compression limits for graph pair networks

Research draft, 14 December 2026. Prepared independently of the frozen version-2 manuscript. The claims below are analytic; the companion finite checks are diagnostics. No publication is performed by this note.

## 1. Construction and notation

Let G be a fixed nonempty simple graph on h >= 2 helper laboratories, with m edges and maximum cut M. Each helper i is connected to terminal A and terminal B by two independent, identical, pure biased entangled pairs. Each strong pair has entropy t and strictly positive information variance T. Every helper edge receives another independent pure pair, with Schmidt probabilities (1-p,p), entropy w = h2(p), and variance

V = p(1-p)[log((1-p)/p)]^2.

All logarithms are natural. The total state is the tensor product of these resources; different incident resources occupy different tensor factors at a laboratory. For a terminal cut A S, x_i=+1 means i is in S.

Exactly one strong pair per helper crosses every terminal cut. Therefore

f(S) = h t + w cut_G(S),   min f = h t,   epsilon = w M.

Every one of the 2^h cuts is epsilon-near-minimum. The averaged endpoint deficit from the companion theorem is exactly

D = 2^(-h) sum_S f(S) - [f(empty)+f(E)]/2 = m w/2.

The fixed strong pairs must be biased: maximally entangled pairs have zero information variance and would not supply the positive affine covariance background needed below.

## 2. Orthogonal resource vectors and Walsh expansion

Let a_i and b_i be the centered modular vectors of the two strong resources at helper i. Their squared norms are T. Let r_e be the centered modular vector of the weak resource at edge e, with squared norm V. Resource vectors belonging to different independent tensor factors are mutually orthogonal: their inner products factor and each centered factor has mean zero. The two sides of one pure pair give the same centered modular vector on the total pure state.

Define

c = sum_i (a_i+b_i)/2,   l_i = (b_i-a_i)/2,   q_e = -r_e/2,
a_0 = c - sum_e q_e,
C = h T/2,   L = T/2,   s = V/4.

Then c, all l_i, and all q_e are orthogonal; their squared norms are respectively C, L, and s. The exact vector field of cut fluctuations is

v(x) = a_0 + sum_i x_i l_i + sum_{e={i,j}} x_i x_j q_e.

The distinct Walsh characters 1, x_i, and x_i x_j are orthogonal under the uniform cut distribution. Thus the affine Walsh residual is exactly

R_2 = sum_e ||q_e||^2 = m V/4.

This is the error of the specified affine reconstruction. It is not, at finite V, the best error over all ambient subspaces.

## 3. Exact normalized covariance spectrum

Let Gamma be 2^(-h) times the real Gram matrix of all cut vectors. Its nonzero eigenvalues are the eigenvalues of the Gram matrix of their Walsh coefficients. The h linear coefficients contribute L with multiplicity h. The constant and quadratic coefficients contribute the block

    [ C+m s    -s 1^T ]
    [ -s 1       s I  ].

Its subspace orthogonal to the all-ones edge vector contributes s with multiplicity m-1. The remaining two eigenvalues are

lambda_+/- = [C+(m+1)s +/- sqrt((C+(m+1)s)^2-4Cs)]/2.

Consequently the full spectrum is L (h times), s (m-1 times), lambda_+, lambda_-, and 2^h-h-m-1 zeros. For all sufficiently small p, s<L and the largest h+1 eigenvalues are lambda_+ and the h copies of L. The optimal mean squared error over every real ambient subspace W of dimension at most h+1 is then

E_avg = inf_W E_x dist(v(x),W)^2 = (m-1)s+lambda_-.

In particular,

E_avg = m s - (m/C)s^2 + O(s^3).

The covariance spectra of any two simple graphs with the same h and m are therefore identical in this construction. The entropy tolerance epsilon still distinguishes their maximum cuts. This spectral identity is a consequence of distinct quadratic Walsh characters, not a reconstruction statement about graph topology from general quantum covariance data.

## 4. Uniform error over arbitrary ambient subspaces

Define E_unif = inf_{dim W <= h+1} max_x dist(v(x),W)^2. The standard mean-error lower bound applies to every such W, including subspaces that mix strong and weak resource directions:

E_unif >= E_avg.

For an upper bound choose W = span(a_0,l_1,...,l_h). Orthogonal projection gives the exact pointwise residual

dist(v(x),W)^2 = m s - s^2 [sum_e x_i x_j]^2/(C+m s) <= m s.

Hence

(m-1)s+lambda_- <= E_unif <= m s,

and both optimal mean and optimal uniform squared errors are asymptotic to m V/4. The lower bound does not assume the approximating subspace is the strong-background subspace or a Walsh-coefficient span.

## 5. Sharp-order constants and MaxCut

As p tends to zero, V/[w log(1/w)] tends to one. For every fixed graph,

E_avg/[epsilon log(1/epsilon)] -> m/(4M),
E_unif/[epsilon log(1/epsilon)] -> m/(4M).

A uniformly random cut has expected size m/2, so M>=m/2 and these graph constants do not exceed 1/2. For complete graphs K_h the ratio is

(h-1)/(2h) if h is even;  h/[2(h+1)] if h is odd.

It approaches 1/2 as h grows. This is a sequence of fixed-graph small-p limits; it does not assert uniformity if h and p vary together without further estimates.

Relative to the averaged deficit D=mw/2, every fixed nonempty graph already gives

E_avg/[D log(1/D)] -> 1/2,
E_unif/[D log(1/D)] -> 1/2.

The two-helper one-edge case suffices to establish the lower coefficient 1/2 in the general averaged-deficit theorem. Larger complete graphs are needed only to approach 1/2 when normalizing by the worst-case near-minimum tolerance epsilon.

The number m/(4M) is half the ratio of the random-cut expectation to the optimal cut. It should not be called an SDP integrality gap without an additional SDP comparison theorem.

## 6. Weighted version and finite sandwich

Give edge e a small entropy w_e=a_e w with fixed a_e>0, using the small Bernoulli branch, and let its variance be V_e. Then V_e ~ a_e w log(1/w). Strong pair variances may be T_i>0, equal on the two terminal links of each helper. Put s_e=V_e/4, L_i=T_i/2, and C=sum_i L_i.

The coefficient Gram block becomes

    [ C+sum s_e    -s^T       ]
    [ -s           diag(s_e)  ].

Assume max_e s_e < min_i L_i. By interlacing all eigenvalues of this block other than its largest lambda_+ are at most max s_e. Moreover lambda_+>C+sum s_e and its secular equation gives

r := lambda_+-(C+sum s_e)
   = sum_e s_e^2/(lambda_+-s_e)
   <= (sum_e s_e^2)/C.

The exact optimal normalized tail is E_avg=sum s_e-r. Choosing the span of a_0 and the linear coefficient vectors gives

dist(v(x),W)^2 = sum s_e - (sum s_e x_i x_j)^2/(C+sum s_e).

Therefore the finite, dimension-independent-in-h sandwich is

sum s_e - (sum s_e^2)/C <= E_avg <= E_unif <= sum s_e.

The leading epsilon constant is

(sum_e a_e)/[4 MaxCut(G,a)] <= 1/2.

Parallel edges can be combined into a single resource vector for the same Walsh character; their variances add. They do not circumvent the upper coefficient 1/2 within this independent-pair class.

## 7. Helper-only GHZ hyperedges: an obstruction to improving the example

A biased GHZ resource on a helper hyperedge I of size r>=2 crosses a cut exactly when not all helpers of I lie on the same side. Its Boolean indicator is

g_I(x) = 1 - 1_all+ - 1_all-
       = 1 - 2^(1-r) sum_{J subset I, |J| even} chi_J(x).

Its mean is mu_r=1-2^(1-r); it has no linear Walsh coefficients. Its high-degree Walsh energy is mu_r(1-mu_r). Thus one independent weak GHZ resource contributes mu_r w to D and mu_r(1-mu_r)V to the affine mean squared residual. Relative to D log(1/D), its leading ratio is 1-mu_r=2^(1-r)<=1/2. Weighted collections of independent helper-only GHZ resources inherit this upper ratio by summing orthogonal resource energies. They cannot exceed the pair-network lower constant in the averaged-deficit problem.

For uniform error, centering each resource indicator at 1/2 gives residual squared exactly one quarter of the total resource variance for every cut. Take W to contain c plus half the sum of the weak resource vectors, together with all linear strong directions. The explicitly chosen approximation in W has that exact squared error, and orthogonal projection can only improve it; no asymptotic correction is needed. The endpoint baseline is unchanged. For a collection of hyperedges, the maximum weighted cut is at least its random-cut mean, which is at least half the total edge weight. Thus this class cannot yield a leading epsilon coefficient greater than 1/2 either. No equality claim for arbitrary nonuniform hypergraphs is made here.

## 8. Scope of the unresolved sharp constant

The averaged-deficit theorem proves upper coefficient 3/2, while these examples prove lower coefficient 1/2. Weighted graph and independent GHZ constructions do not close this gap. Noncommuting support changes in a general quantum state are not reduced by the argument above to independent graph or hypergraph resources. Numerical exploration of one product-background family of noncommuting rank-one kernels found no counterexample to coefficient 1/2, but is not a proof of a universal 1/2 bound.

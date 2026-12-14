# Uniform sharp one-half bound for pure helper resources

14 December 2026. **Status:** complete analytic proof. This theorem concerns a pure state on the helper systems, optionally tensored with any independent zero-deficit terminal/helper background. It does not assert the unresolved uniform bound for arbitrary quantum Markov backgrounds.

## 1. Statement

Fix finite-dimensional helper systems E_1,...,E_h, h>=2. For a normalized pure vector psi on their tensor product, let

f_S=S(rho_S),   v_S=(K_S-f_S)psi,   K_S=-log rho_S on its support.

Let uniform subsets be identified with the Boolean cube, and put

D=E_S f_S,   R_2=sum_{|J|>=2} ||vhat_J||^2.

These are the deficit and affine-Walsh residual from the main theorem with trivial terminal systems: f_empty=f_E=0. Then, uniformly over all pure helper states at these fixed dimensions,

R_2 <= (1/2+o(1)) D log(1/D)   as D decreases to zero.

In fact there are constants C and D_0>0, depending only on the fixed helper spaces, such that

R_2 <= (D/2)[log(1/D)+log log(1/D)] + C D,

whenever 0<D<D_0. Both the coefficient of log(1/D) and the coefficient of log log(1/D), in a bound with an O(D) remainder, are optimal. If D=0 then psi is a product vector and R_2=0.

There is an exact leading-direction formula. Choose any product vector that maximizes its squared overlap with psi, use local unitary coordinates to call it |0...0>, and fix the global phase. Write

psi=sqrt(1-delta)|0...0>+sqrt(delta) phi.

For delta>0 the vector phi has norm one and no vacuum or singleton-excitation components. Decompose it into the mutually orthogonal excitation-support sectors

phi=sum_{I subset [h], |I|>=2} phi_I,   w_I=||phi_I||^2,   sum_I w_I=1.

Set

mu_r=1-2^(1-r),
d_phi=sum_I w_I mu_|I|,
H_phi=sum_I w_I mu_|I| (1-mu_|I|).

Then, with L=log(1/delta), uniformly in the chosen direction,

D=delta L d_phi+O(delta),
R_2=delta L^2 H_phi+O(delta L),
1/2 <= d_phi <= 1,
H_phi <= d_phi/2.

Consequently

R_2/[D log(1/D)] = H_phi/d_phi + O(log L/L).

No differentiability, analyticity, fixed direction, or fixed order of approach is imposed on the family of states. The maximizing product vector and phi may move arbitrarily with psi.

## 2. Why a closest-product gauge removes all first-order local components

This maximizing-product construction is established prior work: H. A. Carteret, A. Higuchi, and A. Sudbery, *Multipartite generalisation of the Schmidt decomposition*, Journal of Mathematical Physics 41 (2000), 7932–7939, arXiv:quant-ph/0006125, Theorem 1 and its proof, with the unequal-dimension extension later in the paper. Primary source: <https://arxiv.org/pdf/quant-ph/0006125>. The stationarity argument is included here for completeness; the gauge itself is not a novelty claim.

A maximizing product vector eta=eta_1 tensor ... tensor eta_h exists by compactness. Its overlap a=|<eta,psi>| is positive; some product-basis coefficient of a nonzero psi is nonzero. Choose phases so that <eta,psi>=a>0.

For every i and every xi_i orthogonal to eta_i, vary that factor as

eta_i(z)=(eta_i+z xi_i)/sqrt(1+|z|^2||xi_i||^2).

Stationarity of the squared overlap for both the real and imaginary parts of z gives

<eta_1 tensor ... tensor xi_i tensor ... tensor eta_h, psi>=0.

Thus after a product unitary sends eta to the vacuum, every coefficient with exactly one nonvacuum factor vanishes. The residual phi has support only on sets of at least two excited helpers. This is exact stationarity, not a first-order approximation to a moving path.

Both D and R_2 are invariant under these product unitaries. The scalar cut spectra do not change, and every modular vector is transformed by the same global unitary.

## 3. Small D uniformly forces a small product distance

Let lambda_i be the largest eigenvalue of rho_i and choose a corresponding rank-one projector Pi_i. Since von Neumann entropy bounds min-entropy,

1-lambda_i <= -log lambda_i <= S(rho_i).

The local projections commute, so

I-product_i Pi_i <= sum_i(I-Pi_i).

The product overlap with their chosen local eigenvectors is therefore at least 1-sum_i(1-lambda_i). Since the maximizing product vector does at least as well,

delta=1-a^2 <= sum_i S(rho_i) <= h 2^h D.

The last inequality uses nonnegativity of every cut entropy and its weight 2^(-h) in D. Thus D->0 implies delta->0 uniformly. If D=0, every local marginal is pure and psi is a product vector.

The estimate is deliberately crude; its purpose is compactness at fixed helper dimensions, not an optimal entropy-to-product-distance constant.

## 4. Uniform singular-value expansion at a fixed vacuum

For each cut S flatten the normalized vector

psi(s)=sqrt(1-s^2)|0...0>+s phi,   s=sqrt(delta),

into a Schmidt matrix M_S(s). At s=0 this matrix has exactly one singular value equal to one. For s in one fixed sufficiently small interval, independent of phi, the large singular value remains separated from every small singular value by a fixed gap. The matrices M_S(s) and their first two derivatives are bounded uniformly over all unit phi. There are finitely many cuts.

Choose one contour isolating the large eigenvalue of M_S(s)M_S(s)^*. The resolvent formula then bounds the separated spectral projections and their first two derivatives uniformly in phi. The analogous right projections have the same property. This is the reason the constants below are uniform; compactness alone is not being used to upgrade arbitrary pointwise O terms.

Let Q_L and Q_R be the vacuum left/right kernel projectors. If N_S is the flattening of phi, the small amplitude block satisfies

B_S(s)=s Q_L N_S Q_R+O(s^2),

uniformly. Write B_S(s)=s C_S(s), so C_S(s)=Q_L N_S Q_R+O(s). The identities

-Tr B_S B_S^* log(B_S B_S^*)
 =s^2 log(1/s^2)||C_S||^2-s^2 Tr C_S C_S^* log(C_S C_S^*),

-log(B_S B_S^*)B_S
 =s log(1/s^2)C_S-s log(C_S C_S^*)C_S

give the uniform expansions, because x log x and sigma log sigma extend continuously by zero at zero and are bounded on the relevant fixed compact intervals. The large spectral contribution is smooth with uniform derivative bounds. Its entropy and centered modular vector vanish at the vacuum; the entropy first variation there is zero.

On unflattening, Q_L N_S Q_R is R_S phi, where R_S projects onto vectors having a nonvacuum excitation on each side of the helper cut. Therefore

f_S=delta L ||R_S phi||^2+O(delta),
v_S=sqrt(delta)L R_S phi+O(sqrt(delta)),

uniformly over all unit phi and all cuts. Centering changes the second expression only by O(sqrt(delta)), because f_S=O(delta L).

## 5. Excitation-support calculation

On the sector with excitation support I, R_S acts as the scalar indicator that S splits I. For r=|I| this indicator is

g_I(S)=1-1_(I subset S)-1_(I subset S^c).

Its mean is mu_r=1-2^(1-r). Its linear Walsh coefficients vanish by global-complement symmetry, and its total high-degree Walsh energy is its variance mu_r(1-mu_r).

Different excitation-support sectors are orthogonal. Hence

E_S ||R_S phi||^2=sum_I w_I mu_|I|=d_phi,
sum_{|J|>=2} ||Rhat_J phi||^2=sum_I w_I mu_|I|(1-mu_|I|)=H_phi.

Because every occupied support has r>=2, mu_r>=1/2 and 1-mu_r<=1/2. This gives d_phi>=1/2 and H_phi<=d_phi/2. Applying the uniform expansions and Parseval proves the asymptotic formulas in section 1.

The quotient H_phi/d_phi is a weighted mean of 2^(1-r), with weights proportional to w_I mu_r. It equals 1/2 precisely when all excitation weight is on two-helper supports. Moreover

1/2-H_phi/d_phi >= (3/16) sum_{|I|>=3} w_I.

Thus a sequence attaining the asymptotic half coefficient must concentrate its closest-product excitation weight on pairs. Conversely such pair concentration gives the half coefficient. This describes the leading interaction support; it does not assert factorization into independent physical pair resources.

## 6. The logarithmic remainder and its sharpness

Since d_phi lies in [1/2,1],

D=delta L(d_phi+O(1/L)),
log(1/D)=L-log L-log d_phi+O(1/L).

In particular,

L=log(1/D)+log log(1/D)+O(1),

uniformly. The error expansion and H_phi<=d_phi/2 imply

R_2 <= (1/2)delta L^2 d_phi+O(delta L)
    <= (1/2)D L+O(D).

This proves the two-term upper bound.

For a biased pure pair between two helpers with Schmidt probabilities (1-p,p), and all other helpers in pure product states,

D=h2(p)/2,   R_2=V(p)/4,
V(p)=p(1-p)[log((1-p)/p)]^2.

Writing q=log(1/D), elementary expansion gives

R_2=(D/2)[q+log q-1-log 2]+o(D).

Thus the leading coefficient 1/2 and the log-log coefficient 1/2 cannot be decreased in an upper bound with an O(D) remainder.

This sharpness statement concerns the specified affine-Walsh error. In the pure-helper class alone, the best covariance tail beyond h+1 need not match it; for the two-helper pair that tail is zero.

## 7. Independent zero-deficit backgrounds

Let beta be any independent state on terminals and additional helper factors with D(beta)=0, and let psi be a pure helper resource as above. Purify beta into the excluded terminal if needed. Cut entropies add and centered modular vectors obey

v_S(beta tensor psi)=v_S(beta) tensor psi + beta tensor v_S(psi).

The first field is affine by exact entropy-equality rigidity. Hence all high Walsh coefficients come entirely from the second summand:

D(beta tensor psi)=D(psi),   R_2(beta tensor psi)=R_2(psi).

The uniform bound and the excitation-direction statement therefore apply unchanged. The background may contain noncommuting quantum factors; the independence of the appended pure resource is essential.

If a fixed background supplies h+1 independent affine fluctuation directions, its normalized covariance has a fixed positive gap on the full affine Walsh space. The additional pure-resource covariance tends to zero. The standard finite-dimensional spectral perturbation estimate gives optimal tail R_2+O(||Gamma_psi||^2/gap), and ||Gamma_psi||=O(D log(1/D)). Thus its difference from R_2 is o(D), in particular o(D log(1/D)). Existing pair-network formulas give a direct exact example of this matching. The optimal tail can therefore also attain the half coefficient, and the same two-term lower asymptotic, after such a background is supplied.

## 8. Scope

This result resolves all directions and all approach rates within the pure-helper resource class, including zero first support-opening deficit, arbitrarily high interaction order, moving maximizing product states, and nonanalytic sequences. It does not resolve mixtures or coherent perturbations of arbitrary quantum Markov states whose occupied marginal spectra themselves collapse. Those states need not decompose into an independent pure helper resource and a zero-deficit background.

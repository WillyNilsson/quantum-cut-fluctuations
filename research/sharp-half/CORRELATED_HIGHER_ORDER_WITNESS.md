# A correlated ray with zero first support deficit and a sharp higher-order opening

14 December 2026. This is an exact analytic example, not an independent-pair resource state.

Fix helper basis states |0_i>, |1_i> and complex amplitudes a_i, at least two nonzero. Let |1_i> denote the global basis vector with only helper i excited, and put

psi(t)=[|0...0>+t sum_i a_i |1_i>]/sqrt(1+t^2 W),
w_i=|a_i|^2,   W=sum_i w_i.

The first tangent at zero has only single-helper excitations. Every double-kernel projection R_S kills it, so its first support-opening deficit d_phi is zero. Nevertheless this family is entangled for t>0 and its small Schmidt eigenvalues open at fourth order.

For a cut S define W_S=sum_{i in S}w_i and W_Sc=W-W_S. In the bases consisting of the vacuum and the normalized single-excitation vector on each side, its Schmidt matrix is exactly

M_S(t)=(1+t^2W)^(-1/2) [[1,t sqrt(W_Sc)],[t sqrt(W_S),0]].

Phases may be included in the chosen excitation vectors. It has at most two nonzero Schmidt eigenvalues, lambda_S and 1-lambda_S, satisfying

lambda_S(1-lambda_S)=t^4 W_S W_Sc/(1+t^2W)^2.

Thus f_S=h2(lambda_S), the endpoint entropies vanish, and with L_t=log(1/t^4),

D(t)=t^4 L_t [(1/2) sum_{i<j} w_i w_j]+O(t^4).

The small singular amplitude is the Schur-complement term. In global coordinates,

v_S(t)=-t^2 L_t sum_{i in S,j outside S} a_i a_j |1_i1_j> + O(t^2).

Terms arising from local support rotations are O(t^3 L_t)=O(t^2), and entropy centering contributes O(t^4 L_t)=O(t^2). Distinct unordered pair vectors are orthogonal. Since the cut indicator for a pair is (1-x_i x_j)/2,

R_2(t)=t^4 L_t^2 [(1/4) sum_{i<j} w_i w_j]+O(t^4 L_t).

Consequently

R_2(t)/[D(t) log(1/D(t))] -> 1/2.

This is a nontrivial d_phi=0 case with D(t) of order t^4 log(1/t), rather than a positive analytic t^2 deficit. It demonstrates that the unresolved degenerate-ray regime contains sharp examples, although this particular example obeys the half bound.

## Best tail versus the Walsh residual

Without an additional background, the best covariance tail beyond h+1 can be much smaller than R_2. For four equal-amplitude helpers, the leading pair covariance has six resource directions and the best five-dimensional residual is only one of its small eigenmodes.

Tensoring this helper state with a fixed independent terminal-helper pair background having h+1 independent affine fluctuation directions changes neither D nor R_2. The normalized covariance is a sum Gamma_background+Gamma_psi, because centered resource vectors from independent factors are orthogonal. The fixed positive affine gap then gives

optimal_tail_(h+1)=R_2+O(||Gamma_psi||^2),

and ||Gamma_psi||=O(t^4 L_t^2). Hence the optimal tail also has the leading coefficient 1/2. The direct-state diagnostic records both the bare tail and the tail after adding this exact background Gram matrix, instead of treating them as interchangeable.

The uniform closest-product theorem in `UNIFORM_PURE_HELPER_HALF_THEOREM.md` covers this ray and every other pure helper state approaching a product state, without requiring an analytic path or a nonzero first tangent deficit.

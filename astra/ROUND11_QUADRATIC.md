# 106.0 Quadratic response with a common multiplier and a common radius

**PROVED under the stated inputs.** Work at any smooth vacuum datum in the spaces of [77](ROUND8_SETUP.md). Take a relatively compact coordinate ball without local Killing initial data. Use the supported constraint chart of [96](ROUND10_LOCAL.md) and its real Hilbert space $T=\ker P$ in the norm $H^{s+2}\times H^{s+1}$ of supported seeds, for sufficiently high $s$. Write $w(v)$ for the exact constraint change. The parameter radius below is in this seed norm. Take any continuing finite regular experiment in the wave and anchor identifications of [88](ROUND9_RESPONSE.md), with paths fixed, and **one fixed multiplier** of [89.4](ROUND9_GAIN.md). Use the signed numerator
\[
 F(v)=f(v)-\|D(v)\|_1=\min_i F_i(v),\qquad F_i=f-z_i\cdot D .
\]
Here $D$ includes $K$ and $z_i$ are all extreme sign vectors with entries $\pm1$. A positive value suffices for (87.2). There is no positivity assumption on $f$. At zero put
\[
 F(0)=-\delta\le0,\quad d_i=F_i(0)-F(0),\quad I=\{i:d_i=0\},
 \quad g_i=dF_i(0),\quad H_i=d^2F_i(0).
\]
The derivatives are taken **after** solving the constraints, in the Hilbert seed coordinates. For fractional signs use $F_z=f-z\cdot D$ and the same derivative notation. The first gain is zero if and only if the set
\[
 \Lambda=\{\lambda_i\ge0\ (i\in I):\ \sum_{i\in I}\lambda_i=1,\ 
                            \sum_{i\in I}\lambda_i g_i=0\}
\]
is nonempty. This follows by the nearest point argument in 97.1 applied to $F$, allowing zero velocity.

## 106.1 Exact quadratic alternative

Suppose $\Lambda\ne\varnothing$. With $C=\{v\in T:g_i v\ge0\text{ for all }i\in I\}$ one has
\[
 \lim_{r\downarrow0}\frac{2}{r^2}
 \sup_{\substack{v\in T\ {\rm smooth}\\\|v\|\le r}}(F(v)-F(0))
 =
 \sup_{\substack{a\in C\\\|a\|\le1}}\ 
 \min_{\lambda\in\Lambda}\ \sum_i\lambda_i H_i[a,a].             \tag{106.1}
\]
This limit is nonnegative. Positive quadratic gain is equivalent to one critical velocity on which **all** stationary sign mixtures give positive second variation. Equivalently there is a smooth supported constrained arc with positive quadratic coefficient and vanishing first change of $F$. A zero right side means that the best improvement in the entire ball is $o(r^2)$. This leaves higher orders open.

## 106.2 Same-support radius test

Take a radius $r>0$ for which the entire smooth seed ball continues the experiment within budget. Require a uniform Taylor error at most $E_r$ in each smooth branch through order two on that ball. For small $r$ this holds with $E_r=M r^3/6$ for some fixed $M$ by 106.3. Set
\[
 Q_i(v)=d_i+g_i v+\tfrac12 H_i[v,v],\qquad
 Q_*=\sup_{\|v\|\le r}\min_i Q_i(v).
\]
The best actual gain in the smooth ball differs from $Q_*$ by at most $E_r$ by the uniform error and density. Thus $Q_*>\delta+E_r$ forces a genuine crossing somewhere on a straight seed segment through the same endpoints.

Here is a weaker sufficient test which avoids finding a common positive direction. In the quadratic Taylor polynomial of each coordinate of $D$ fix its sign whenever one sign works throughout the ball. Let $p$ be the remaining number of coordinates. One may instead leave any further signs free, increasing $p$. Only sign vectors consistent with the fixed signs are needed in $\min_i Q_i$. Put $\Delta=\delta+E_r$. If there is **no crossing** in the ball then there is a single fractional sign $z$ consistent with the fixed signs, $|z_j|\le1$, such that
\[
 \|g_z\|\le 2\Delta/r+r\max_i\|H_i\|,\qquad
 \operatorname{ind}_+\!\left(H_z-(2\Delta/r^2)\mathrm{Id}\right)\le p .
                                                               \tag{106.2}
\]
Here $\mathrm{Id}$ denotes the Hilbert inner product and the index is the supremum of dimensions of subspaces of strict positive definiteness. Thus if every allowed sign satisfying the gradient bound has $p+1$ modes of strict positivity above $2\delta/r^2+Mr/3$ for the cubic error, a localized vacuum arc crosses. The positive subspaces may differ with the sign. The test uses the same norm for the projected response, the nonlinear error and the admissible radius.

If (106.1) is zero, there is **one** sign $z$ active at zero with $g_z=0$ and $\operatorname{ind}_+ H_z\le\#\{j:D_j(0)=0\}$. In particular for a unique active sign its constrained Hessian is negative semidefinite. The index conclusion alone is not the converse test for zero gain.

## 106.3 Regularity and the constraint correction

Here and below we use [96](ROUND10_LOCAL.md), [104.1](ROUND10_DUAL.md) and [88.1–2](ROUND9_RESPONSE.md) with the citations and reading status there. For each fixed finite experiment one more derivative than in 104.1 gives bounded mixed third variations in smooth seed directions. To detail the upgrade, differentiate the linearized wave system twice more on the comparison slabs. The highest variation solves the same linearized equation. Its forcing consists of products of first and second variations, or of three first variations, each factor differentiated at most twice, with coefficients depending on the smooth background through order two. This follows by the product and chain rules on the inverse metric, the second derivatives in the principal part and the smooth first jet source. These differentiations on smooth families follow also by taking differences of the second variation equations and applying the convergent difference quotient argument of 88.1, with two spare orders. On one slab take the energies of 88.1 at orders $10,8,6$ for the three successive variations. The forcing for order six is bounded in $H^6$ by the product of the three seed direction norms times a uniform constant. Indeed the lower-order estimates give each factor through two spacetime derivatives in $H^6$, using the equations for two time derivatives, and $H^6$ is an algebra. For differentiated time estimates solve for the two time derivatives and iterate. The initial third variations have the same bound by 96's smooth implicit map and the smooth wave-gauge jet formulas. Use extra finite orders at preceding stages if needed for chart transitions. As in 104.1 choose the finite uniform base metric bounds and margins first and then choose $s$ high enough that small supported seed norm guarantees these on smooth data by compact regular stability and Sobolev embedding. Increase the orders also for coordinate differentiations in the finite anchor ODE if necessary.

Differentiating the anchor and transport ODEs once beyond 88.2 gives a linear equation for the top variation with forcing containing products of lower orders and metric derivatives controlled as above, hence the same bound by integration. On each fixed parametrized path all three derivatives of the frame components of velocity are bounded by the corresponding product of seed norms times a constant times the original coordinate speed. This follows from differentiating the inverse frame on a bounded set of invertible frames. The frame speed is uniformly comparable with that coordinate speed. Differentiation of its Euclidean norm through order three thus gives the same order of bound by homogeneity, with identically zero integrands at stationary points. Integration and the finite row formulas prove the third derivative bound. Increase $M$ to cover all signs. First and second derivatives at the center extend to bounded forms on $T$ by 96.4 and these estimates. Taylor integration gives the claimed remainder. No assertion of uniformity as experiments approach a boundary is used.

The second derivative on a seed $a$ includes the initial acceleration $-A(PA)^{-1}D^2\Phi[a,a]$ of 96.4. Equivalently, in any twice differentiable extension of a scalar branch to unconstrained seeds, if its first variation on the ambient space is $P^*\mu$ then its constrained Hessian on $a$ equals the ambient Hessian on $a$ minus $\langle\mu,D^2\Phi[a,a]\rangle$. This follows by differentiating the constraint twice and applying the chain rule. Such extensions of scalar functions can also be made by composition with the bounded projection in 96.4. The norms $\|g_z\|$ are the distances of any ambient lifts from the adjoint range as in 104.2, independently of the lifts.

## 106.4 Proof of the limit

For the upper bound take radii tending to zero and smooth seeds $r a_r$ of norm at most $r$ realizing the suprema to within $o(r^2)$. Since zero is admissible, Taylor expansion gives $g_i a_r\ge-O(r)$ for each active sign. Pass to a subsequence on which the projections of $a_r$ onto the finite-dimensional span of the active Riesz gradients converge. The projection limit satisfies all the cone inequalities. Replace each of these projections by this limit, retain the orthogonal complement, then divide by the larger of one and the resulting norm. This changes the vector by $o(1)$ to a vector in the unit ball of $C$. For any $\lambda\in\Lambda$, averaging the active expansions cancels the linear terms and bounds the minimum above by
\[
 F(0)+\tfrac12 r^2\sum_i\lambda_i H_i[a_r,a_r]+O(r^3).
\]
Minimize in $\lambda$ and use the uniform continuity of the finitely many quadratic forms on the unit ball to prove the limsup bound, applying this argument to a sequence realizing the limsup.

For the reverse, take $a\in C$ with norm strictly below one. Strict positivity of all active derivatives is impossible by stationarity. Let $J=\{i\in I:g_i a=0\}$. Every stationary mixture is supported on $J$ by nonnegativity. For every real $h<\min_{\lambda\in\Lambda}\sum_i\lambda_i H_i[a,a]$ there exists $b\in T$ with
\[
               g_i b+H_i[a,a]> h\qquad(i\in J).
\]
Otherwise separate the affine image in $\mathbb R^J$ on the left from the open orthant of vectors strictly above $h$. The separating functional is nonzero and nonnegative by unboundedness in positive directions. It annihilates the linear image of $b$ by unboundedness along its lines. Normalizing its weights to sum one yields a stationary mixture with weighted Hessian at most $h$, a contradiction.

Both $a$ and $b$ may be approximated by smooth members preserving all their active derivative values exactly. The joint gradient map takes smooth members onto its finite-dimensional range by density and linearity. Choose smooth lifts of a basis of the range and correct the approximants by the lifts of the vanishing errors. Choose the approximations close enough to retain the strict inequalities and norm margin. For these smooth choices take seed $r a+\tfrac12 r^2 b$. It is in the ball for small $r$. The inactive branches have positive initial gaps and those in $I\setminus J$ have positive first variations. On $J$ the second coefficient, in the convention multiplying $r^2/2$, is strictly above $h$. This proves the liminf bound, since the unit sphere can be approached by radial contraction in $C$. It also proves the assertion about a single smooth arc. Conversely positive quadratic gain on a smooth arc gives positive gain in (106.1) by its $O(r)$ norm at parameter $r$ and the smooth inverse chart.

## 106.5 One sign for the full index estimate

Assume noncrossing. Then $\min_i Q_i\le\Delta$ throughout the Hilbert ball by density. Retain only signs specified in 106.2, say $n$ of them. On any finite-dimensional subspace $W\subset T$ maximize
\[
     -\theta\log\sum_i\exp(-Q_i(v)/\theta)-\kappa\|v\|^2
\]
over its closed $r$-ball, where $\kappa>\Delta/r^2$, $\theta>0$ and $\theta\log n<\kappa r^2-\Delta$. The logarithmic term is between $\min Q_i-\theta\log n$ and $\min Q_i$ by factoring out its largest exponential. The value at zero therefore exceeds every boundary value, so there is an interior maximum. With $\lambda_i$ proportional to $\exp(-Q_i(v)/\theta)$ at this point, write $z=\sum_i\lambda_i z_i$. Differentiation on $W$ gives
\[
    g_z+H_z[v,\cdot]=2\kappa\langle v,\cdot\rangle,\qquad
    H_z-2\kappa\mathrm{Id}-
        \theta^{-1}\operatorname{Cov}_\lambda(dQ_i)\le0 .
\]
Indeed the derivative of a weight is $-\lambda_i(dQ_i-\sum_j\lambda_j dQ_j)/\theta$, so the covariance evaluated twice on a vector is the variance of the derivatives in that direction. The differences of the $dQ_i$ belong to the span of the derivatives of the $p$ free coordinate Taylor polynomials of $D$. On their common kernel, of codimension at most $p$, the variance vanishes. Every subspace of dimension above $p$ intersects this kernel nontrivially. Thus the positive index bound holds on $W$ with $2\kappa$ as threshold. The gradient norm on $W$ is at most $2\kappa r+r\max_i\|H_i\|$.

Let $\kappa$ decrease to $\Delta/r^2$ taking convergent subsequences of $z$ in the compact allowed box. Both bounds pass to limits since strict positivity on a fixed finite-dimensional subspace persists under a small norm perturbation by compactness of its sphere. The closed subsets of signs enforcing the two bounds on each $W$ have the finite intersection property by taking sums of finitely many subspaces. Compactness now gives one $z$ for every $W$, hence both bounds on $T$. This proves (106.2). A strict crossing in the smooth ball is accessible along the straight seed segment because the full ball is regular by assumption.

Finally if (106.1) is zero, repeat this argument with $\Delta$ replaced by the best actual gain plus $E_r$, which still bounds $\min_i Q_i$ and is $o(r^2)$. For small $r$ every initially nonzero coordinate of $D$ has fixed Taylor sign. Pass to a convergent subsequence of the resulting $z$ as $r\downarrow0$. The gradient bound tends to zero and the index threshold tends to zero, proving the stated stationary index obstruction.

**HEURISTIC limit.** Positivity in (106.1) decides infinitesimal quadratic gain. At positive slack it need not suffice to cross. The finite test requires actual Hessian modes above the threshold at a radius where the experiment survives and the Taylor error is controlled. Neither the radius nor those modes have been proved to exist uniformly on an open obstruction. A radius too small makes the condition harder as $r^{-2}$.

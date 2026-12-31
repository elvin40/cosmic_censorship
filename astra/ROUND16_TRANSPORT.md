# 160.0 The exact inequality in terms of parallel transport

**PROVED.** Fix any development and any unmarked box $D$ as in 158 including a lifetime interval. Here $J$ is any permissible starting index and the bound on marks is allowed to vary. For each measurable $S\subset D$ use full flux on $S$ and both endpoints in $S$. Write $\lambda_j^S$ for those restricted edges of 158 and $M_j(S)$ for their mass. On the real Hilbert space $H=L^2(S,\mu;\mathbb R^4)$ set
\[
 q_j(z)=\int |z(p)-A z(q)|^2\,d\lambda_j^S(p,q,A),\qquad
 Q_n(z)=\sum_{j=J}^n2^j q_j(z).
\]
The norm is Euclidean in comoving coordinates. Let $R_n$ be the inverse of identity plus the bounded nonnegative operator of $Q_n$. Define $R$ as its strong limit and
\[
 T_S=\{p:\operatorname{rank}\sum_{\ell\ge1}2^{-\ell}
 (Ru_\ell)(p)(Ru_\ell)(p)^T=4\},\qquad B_S=S\setminus T_S,
\]
where $u_\ell$ is any orthonormal basis (empty for the zero space). The rank is that of attainable finite-energy vector fields. It is different from curvature rank (114.2).

For each $S$ we have
\[
 \boxed{\liminf M_j(S)\ \le\ V\mu(B_S)+\liminf M_j(T_S).}      \tag{160.1}
\]
More precisely the supremum over $S$ of $\liminf M_j(S)-V\mu(B_S)$ equals the supremum of $\liminf M_j$ over all C packets on the box allowing a later start, with zero included. Thus
\[
                \forall S,\quad \liminf_j M_j(S)\le V\mu(B_S)  \tag{160.2}
\]
is necessary and sufficient for no C packet there. Strict violation constructs a packet. No frames need to be selected in evaluating the inequality beyond an arbitrary comoving reference. For A3 the requirement is (160.2) on a residual subset for every box. By 147 this is equivalent to A3, since each failed relative-interior exclusion would cover an open set with one index. The statement is insensitive to a finite change of starting index.

## 160.1 The surviving fields

The forms are bounded for finite $n$ by the marginal and boost bounds. By completing squares
\[
 (u,R_nu)=\sup_z \{2(u,z)-\|z\|^2-Q_n(z)\}.
\]
Indeed the strictly convex minimization giving the negative supremum has a unique minimizer by coercivity and the parallelogram identity forcing minimizing sequences Cauchy. Its Euler equation gives $R_nu$. Thus $0\le R_m\le R_n\le I$ for $m\ge n$. For a positive contraction $P$, $\|Pu\|^2\le(u,Pu)$ by Cauchy–Schwarz for its form. Apply this to the difference to obtain strong convergence. The matrix series is integrable entrywise absolutely by contraction.

Let $\mathcal D=\{z:\sup_n Q_n(z)<\infty\}$. This is linear and contains the range of $R$ since $Q_k(R_nu)\le\|u\|^2$ for $n\ge k$, and $Q_k$ is continuous. Conversely for $z\in\mathcal D$ we have
\[
 |(u,z)|^2\le (u,R_nu)(\|z\|^2+Q_n(z))
\]
by the supremum formula on multiples of $z$. Hence $\ker R\perp\mathcal D$. By self-adjointness the closures of range and $\mathcal D$ coincide. Every particular field in $\mathcal D$ belongs pointwise almost everywhere to the span of the countable displayed fields, by approximation and an almost everywhere convergent subsequence (take summable squared errors). This proves basis independence up to null sets. Changing comoving frame multiplies by pointwise orthogonal matrices and conjugates the transports, so does not change the rank.

For every $\delta>0$ one can find four fields in $\mathcal D$ whose column matrix $Z$ is invertible except on a subset of $T_S$ of measure below $\delta$. Indeed finite prefixes exhaust the full span set. Take four random constant linear combinations of a sufficiently long prefix, with independent absolutely continuous coefficients. At each full-rank point the determinant polynomial is nonzero somewhere, so vanishes with probability zero by induction in variables and Fubini. Another application of Fubini gives the choice. On $B_S$ the matrix is singular almost everywhere. For edges from $T_S$ to $B_S$ with smallest singular value of $Z(p)$ at least $a>0$, the integrand $\|Z(p)-AZ(q)\|_F^2$ is at least $a^2$ by testing a unit kernel vector. Their mass is $O_Z(2^{-j}/a^2)$. The rest costs at most $V$ times the measure on $T_S$ of smaller singular values. Send $j$ to infinity, $a$ to zero and then $\delta$ to zero. Cross mass tends to zero in both directions by reversal. Thus $M_j(S)=M_j(T_S)+M_j(B_S)+o(1)$, proving (160.1).

## 160.2 Building the marks

Discard arbitrarily small measure from $T_S$ to keep $\|Z\|$ and $\|Z^{-1}\|$ bounded, using 160.1's construction of fields. The Gram matrices $G=Z^T\eta Z$ for the Minkowski matrix $\eta$ lie in a compact set of Lorentzian matrices. Cover it by finitely many opens where a fixed first coefficient vector is timelike for $G$, and complete each vector to a fixed coefficient basis. Partition by first applicable open. Shrink the disjoint Borel pieces to compact subsets losing arbitrarily small mass under the image measure of $G$, using regularity of finite Borel measure in Euclidean space. The retained pieces have positive mutual separation when distinct.

On each piece multiply $Z$ by the chosen basis and apply indefinite Gram–Schmidt, first normalizing the timelike column with sign chosen future, then orthonormalizing in its positive complement. Here future refers to the orientation of the test, reversed when needed. Both spatial orientations are allowed. This gives Lorentz marks $b(Z)$ of uniformly bounded rapidity. The map commutes with left multiplication by any orthochronous Lorentz matrix. On the compact ranges including all $AZ(q)$ it is Lipschitz. Indeed the Gram piece is invariant, the formulas extend smoothly locally with nonzero denominators and locally constant sign, and compactness handles pairs far apart. Thus
\[
 \min(1,\|b(Z(p))^{-1}A b(Z(q))-I\|^2)
                    \le C\|Z(p)-AZ(q)\|_F^2 .
\]
The weighted discrepancy sum on the retained labels is finite. Their mass differs from $M_j(T_S)$ by at most $2V$ times the lost measure at every scale. If the liminf was positive this gives actual packets with arbitrarily close liminf, increasing the bound and start as needed.

## 160.3 Necessity

Given a packet with projected density $\rho\le1$, restrict to $S=\{\rho\ge\delta\}$ and use full flux there with the same conditional mark laws. This costs at most $2V\delta\mu(D)$ in the mass lower bound and increases the energy upper bound by at most $\delta^{-2}$. In comoving coordinates let $Z(p)$ be the mean mark matrix. At each edge, the mean squared Frobenius difference of independent marks $b-Ac$ is the sum of the squared mean difference, variance at $p$ and variance of the multiplied mark at $q$. It is bounded by a uniform constant times the mean capped discrepancy by compactness. Choose a measurable actual Lorentz matrix within twice the distance of $Z$ to the compact allowed mark set, taking $Z$ itself if the distance is zero and otherwise the first satisfactory element of a countable dense sequence. The squared change from $Z$ is at most four times the variance. Since $A,A^{-1}$ are bounded the new squared differences are bounded by a constant times the original mean capped discrepancies. Each of the four new columns belongs to $\mathcal D$ and they span everywhere almost surely. Thus $\mu(B_S)=0$. Send $\delta$ down to zero and use 160.2 and (160.1) for the other inequality of suprema. This proves the claims.

**HEURISTIC.** The vacuum question now concerns the rank of a linear form domain after arbitrary deletions. Divergence for a fixed choice of fields does not imply rank loss. Example 157 even has a positive surviving mass with all four directions on a measurable subset, despite dense full curvature rank. This distinguishes the needed inequality from qualitative lack of symmetries.

# 98.0 Volume, initial boosts and the actual causal past

**PROVED under stated inputs.** On every smooth vacuum development of [77](ROUND8_SETUP.md), use either time orientation. Write $N$ for the future unit normal of the initial Cauchy slice $\Sigma$. For a chronological sequence $p_1\ll p_2\ll\ldots$ in $I^+(\Sigma)$ set
\[
 D=\bigcup_j (I^-(p_j)\cap I^+(\Sigma)),\qquad
 U_j=I^-(p_j)\cap\Sigma,\qquad U=\bigcup_j U_j.
\]
Then
\[
 \sup_j d(\Sigma,p_j)<\infty\qquad\Longleftrightarrow\qquad
                      \operatorname{Vol}_4(D)<\infty .                     \tag{98.1}
\]
Either condition implies relative compactness of $U$ in $\Sigma$. More precisely for each $p=p_j$,
\[
 \int_{U_j} d(q,p)\sum_v (-g(v,N_q))\,dA(q)
       \le 4\,\operatorname{Vol}_4(I^-(p)\cap I^+(\Sigma)).                \tag{98.2}
\]
Sum over all future unit initial velocities of maximizing segments from $q$ to $p$. If volume is finite, for each fixed $i$ and $j>i$ the summed initial Lorentz factors have $L^1(U_i)$ norm at most $4\operatorname{Vol}_4(D)/d(p_i,p_{i+1})$, since the reverse triangle inequality bounds $d(q,p_j)$ below by that denominator on $U_i$.

This applies to every future exit of a timelike observer by taking a cofinal sequence. In particular, arbitrarily remote initial events chronologically visible to this observer force both infinite past volume above the slice and unbounded time separation. In that case for a geodesic of finite proper lifetime the relative-factor conclusion of [91.1](ROUND9_EARLIEST.md) applies. No implication from compact shadow alone is claimed.

## 98.1 The fan inequality

**CITED, opened.** [Graf, Proposition 2.13 and Corollary 2.15](https://arxiv.org/pdf/1910.13915) give existence of maximizing geodesics between chronological points and of maximizing normals from the smooth spacelike Cauchy surface.

Shoot from $p$ in each past unit timelike direction $w$ up to intersection with $\Sigma$. A unique crossing occurs by the Cauchy property applied to the maximal timelike geodesic. Its proper duration $l(w)$ and foot $Q(w)$ are smooth by transversality and uniqueness. Restrict to the Borel set where $l(w)=d(Q(w),p)$. Timelike distance is lower semicontinuous there since one can vary a piecewise timelike path near its ends with arbitrarily small length loss. The radial map on these directions and $0<u<l(w)$ is injective. If two rays intersect, both prefixes maximize and have the same length. Exchanging prefixes therefore gives another maximizer. A genuine corner contradicts first variation, since moving the joint between very short geodesic pieces changes the length with differential the difference up to sign of the unit tangent covectors. Equal velocities imply identical rays by geodesic uniqueness.

In a parallel orthonormal spatial frame perpendicular to the radial velocity $V$, write $A(u)$ for the angular Jacobi matrix from an orthonormal basis of the initial unit hyperboloid. Its columns are perpendicular to $V$ by variation at constant speed, and
\[
 A''+R A=0,\quad R=\operatorname{Rm}(\cdot,V)V,\qquad
                         A(0)=0,\quad A'(0)=I.
\]
Use the sign convention of the displayed Jacobi equation. Before $l$ at positive times, $A$ is nonsingular. For detail the index form on perpendicular piecewise smooth fixed-end fields is
\[
                I(W,W)=\int_0^l(|W'|^2-\langle RW,W\rangle)\,du\ge0.
\]
Indeed vary by pointwise exponential displacement with initial field $W$. The squared speed has vanishing first variation since $\langle W',V\rangle=0$. Differentiating the length twice, commuting the variation and path derivatives and using zero variation acceleration gives $-I(W,W)$. Maximality gives the sign. A nonzero Jacobi field vanishing at both zero and an interior time can be extended by zero to $l$. It gives zero index by integration by parts. Polarizing against arbitrary test fields gives zero mixed index, forcing its left derivative at the join to vanish too. This contradicts uniqueness.

The Wronskian $A^TA'-(A')^TA$ is zero initially and constant by the Jacobi equation. Thus $S=A'A^{-1}$ is symmetric and $S'=-R-S^2$. For $r=(\det A)^{1/3}$ the trace equation and vacuum give
\[
          r''=-\tfrac13 r\,\operatorname{tr}((S-(\operatorname{tr}S)I/3)^2)\le0 .
\]
Hence $\det A(u)\ge (u/l)^3\det A(l)$ by continuity, including a possible conjugate endpoint. This determinant is the spacetime volume Jacobian in radial coordinates. At $l$, the orthogonal projection of $dQ=J+V\,dl$ onto $V^\perp$ is precisely the angular Jacobi field $J$. Projection multiplies spatial volume on $T_Q\Sigma$ by $\gamma=g(V,N_Q)$. In fact the projected orthonormal basis has Gram matrix $I+bb^T$ where $b$ is the spatial part of $V$, and $1+|b|^2=\gamma^2$. Thus $\det A(l)=\gamma\,|\operatorname{Jac} Q|$.

Integration in $u$ gives at least $l\det A(l)/4$. Change variables under $Q$, counting each maximizing branch, to obtain (98.2) since the radial images lie inside the indicated chronological region. For clarity the equal-dimensional change of variables used here and below follows by partitioning the regular region into disjoint Borel pieces in countably many inverse charts. Images of critical points have measure zero. On compact coordinate pieces each cube of side $h$ meeting the critical set maps into an $o(h)$ neighborhood of a rank-deficient disk of radius $O(h)$ by uniform first derivative continuity. The total image volume of those cubes tends to zero since their number is $O(h^{-n})$ in dimension $n$. Thus arbitrary multiplicities on critical values do not affect the completed integral.

## 98.2 The shadow and the two bounds

For closed $\Sigma$ the initial shadow is automatically relatively compact. In the asymptotically flat case use the scaled slabs of [91.2](ROUND9_EARLIEST.md). For a point $q\in U$ at large initial radius $R$, rescale space and time by $R$ and lengths by $R^{-1}$. On a fixed annulus around unit radius the data converge smoothly to flat data. Finite stability with interior buffers as in 91.2 gives a uniform small slab about the unit sphere with $\Sigma$ at time zero, metric close to Minkowski and causal coordinate speeds at most two. Take a fixed small positive scaled time $c$ with a buffer of more than $5c$ in space on both sides of unit radius.

Choose a timelike path from $q$ to $p_j$ for some $j>1$. It reaches time $c$ in the slab. Indeed it cannot exit the sides before then, and any point reached before then has its entire causal past to the initial slice confined to the enlarged annulus by the same speed estimate. This rules out $p_j$, chronologically to the future of a fixed point of $U_1$ in the compact region independent of $R$. At the crossing, the initial coordinate ball of radius $c/4$ centered vertically below it has straight timelike links to the crossing of original length at least $cR/2$, by uniform metric closeness. Its area is at least $a R^3$ for a fixed $a>0$. Therefore $d(\Sigma,p_j)\ge cR/2$ and $\operatorname{Vol}_4(D)\ge acR^4/8$ by (98.2), using $\gamma\ge1$ and existence of maximizers. Thus either finite bound in (98.1) forces $K=\overline U$ compact.

Suppose volume is finite but the time separations are unbounded. The maximizing normals start on $K$ and exist uniformly there to some short positive duration $\delta$. Each such endpoint has an open patch of $\Sigma$ strictly in its chronological past, with area at least $b>0$ uniformly by chronological openness, normal flow continuity and a finite cover of $K$. On the corresponding patch $d(q,p_j)\ge d(\Sigma,p_j)-\delta$ whenever the latter is positive. Equation (98.2) now contradicts finite volume.

Finally let $T=\sup_j d(\Sigma,p_j)<\infty$. Every point of $D$ is reached by a maximizing future normal of duration at most $T$ from $K$ by transitivity and the cited existence theorem. For the normal Jacobian the initial conditions are $A(0)=I$, $A'(0)=B$ for $B(W)=\nabla_W N$ on $\Sigma$. The symmetric operator $B$ makes the Wronskian zero. The earlier no-interior-kernel proof applies with an extra term $+\langle BW(0),W(0)\rangle$ in the index form for fields free at $\Sigma$. Indeed the acceleration of the varied starting point within $\Sigma$ has pairing $-\langle BW(0),W(0)\rangle$ with $N$ by differentiating orthogonality. The length second variation gains this pairing at the initial endpoint after integration by parts. This index boundary term cancels the initial term of the Jacobi integration by parts. Consequently the same concavity calculation gives
\[
 \det A(u)\le (1+u\max_K|\operatorname{tr}B|/3)^3
\]
through maximizing times, using $r'(0)=\operatorname{tr} B/3$. Change variables on the Borel set of regular normal parameters maximizing from the slice with feet in $K$ and duration at most $T$, counting overlaps upwards. This yields $\operatorname{Vol}_4(D)\le \operatorname{Area}(K) T(1+T\max_K|\operatorname{tr} B|/3)^3$ as required.

**HEURISTIC limit.** The boost bound concerns initial velocities on a fixed slice. Terminal velocities in a frame close to the exit can be much larger. The volume bound only constrains the causal channels for perturbing a short observer. It does not force any extension to be unstable.

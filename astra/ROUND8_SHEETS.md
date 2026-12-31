# 85.0 Excluding overlap at a spacelike contact

**PROVED under cited inputs.** Under the contradiction hypotheses of [84](ROUND8_CONTACT.md), on a sufficiently small truncated cone $0<-z\le d$, $|x|\le3(-z)$ the map $F$ must be injective. This removes any covering or cut-point assumption in the disk argument. Here is a separate proof, using only the following facts proved before the disk embedding step.

1. $F$ is a local isometry of the regular parameter region to a smooth spacetime, and images of sequences tending to the tip escape every compact set.
2. A smooth orthonormal frame inside the cone extends continuously and invertibly to its tip, with bounded connection matrices in coordinate directions. The metric tends to Minkowski and all causal speeds are below $1.1$.
3. In this frame $|R|\le C r^{-3/2}$ where $r=-z$. All assertions hold also on the lateral surface inside the larger regular region.

Fix a constant frame change making the frame at the tip the coordinate frame. Choose the time orientation so future vertical vectors map to future vectors.

## 85.1 Bounded relative boosts

For two preimages $p_i,q_i$ tending to the tip in the cone with $F(p_i)=F(q_i)$ let $H_i$ be the Lorentz transformation taking frame components at $p_i$ to those at $q_i$ of a single vector in the image. If these transformations were unbounded, then $|H_i v|\to\infty$ along a subsequence for the past unit vertical frame vector $v$. Indeed the time component of a Lorentz matrix's timelike column controls all entries by the row and column norm identities. Put $l_i=|H_i v|$ in Euclidean norm. Shoot from $q_i$ with velocity components $H_i v/l_i$ and from $p_i$ with $v/l_i$. The images are the same affinely parametrized geodesic while both exist by smooth uniqueness.

Both curves exist for a common small positive parameter $u_0$ in the regular cone, taking $i$ large. Indeed for initial size $A\le1$ the velocity in the frame has derivative bounded by $C$ times squared size, so it remains within $C' u A^2$ of its initial value. The curves are past timelike, hence stay inside the expanding spatial balls as $r$ increases toward the bottom. On each fixed curve $r$ stays bounded away from zero by its starting value, so compact continuation applies before the bottom, which is avoided by taking $u_0$ small. For the first curve the rate of increase of $r$ is bounded below by a fixed positive constant by uniform equivalence of frame and coordinate norms and the causal speed bound. Thus its endpoint belongs to a fixed compact regular set. The second endpoint tends to the tip. This contradicts escape. Consequently all relative transformations for pairs sufficiently near the tip have a common bound, by taking sequences if such a bound failed.

## 85.2 Uniqueness at the missing tip

For each fixed past unit timelike frame vector $v$ there exists a unique germ of unit geodesic $c_v(u)$, $u>0$, tending to the tip with frame velocity tending to $v$ at zero. Existence and subsequential convergence from starting points tending to the tip with converging velocities follow by the estimates just used with any fixed velocity bound. Positions and frame velocities are uniformly Lipschitz for small $u$, and $r\ge c u$ by timelikeness. Thus limits are regular geodesics at positive times and have the stated initial limits.

For uniqueness suppose two such curves have coordinate positions $a(u),b(u)$ and frame velocities $V_a,V_b$. Put $D(u)=|a(u)-b(u)|$ in Euclidean coordinates. Both positions equal $uv+o(u)$ and $r\asymp u$. Join them by straight coordinate segments at equal $u$, parametrizing the resulting strip by $(u,\lambda)$ for $0\le\lambda\le1$. It is inside the cone by convexity. Its derivatives have sizes $O(1)$ and $D(u)$ respectively. Let $\theta$ be the coframe. On the regular region $d\theta=-\omega\wedge\theta$ is bounded. Integrating this identity over the strip between $\epsilon$ and $u$ and letting $\epsilon$ decrease to zero bounds the integral of $\theta$ on the terminal connector by
\[
          \int_0^u |V_a-V_b|\,dt+C\int_0^u D(t)\,dt .
\]
The initial connector vanishes in the limit. The terminal integral has norm at least $D(u)/2$ since $\theta$ is uniformly close to identity.

Parallel translate the velocity at $a$ along the connector and call the field $W(u,\lambda)$. Its size is bounded and at $\lambda=1$ its components differ from $V_a$ by at most $C D(u)$ by the connection bound. The covariant derivative $\nabla_u W$ is zero at $\lambda=0$ because $a$ is geodesic. Commuting derivatives with $\nabla_\lambda W=0$ and integrating in $\lambda$ gives
\[
             |(\nabla_u W)(u,1)|\le C u^{-3/2}D(u).
\]
Indeed the connector has $r\asymp u$ throughout and parallel transport is bounded. Subtract the velocity of $b$, parallel along $b$, and integrate from zero with vanishing initial difference. The source is integrable since $D=O(u)$. Thus
\[
              |V_a-V_b|\le C D(u)+C\int_0^u t^{-3/2}D(t)\,dt .
\]
For $M(s)=\sup_{0<t\le s}D(t)/t$ these estimates give $M(s)\le C(s+\sqrt s) M(s)$ by substitution and integration. Hence the curves agree near zero, proving uniqueness. This is where subquadratic curvature growth is used.

## 85.3 Isotropy would force actual coincidence

Suppose distinct pairs exist arbitrarily near the tip and pass to a subsequence with $H_i\to H$. For any fixed past unit timelike $v$ shoot the paired geodesics from $p_i,q_i$ with frame velocities $v,H_i v$. At small positive parameters they converge to $c_v,c_{Hv}$ by 85.2. Hence their images agree for all sufficiently small positive parameters. The relative transformations of this limiting pair tend to $H$ as the parameter decreases to zero. Indeed at positive parameter they are limits of the relative transformations along the approximating curves by smoothness of $F$ there. The latter are obtained by conjugating the initial identification by parallel transports on the two sides, both differing from identity by $O_v(u)$ in frame components by the bounded connection. More precisely the matrix is $P_q(u)H_iP_p(u)^{-1}$.

Iterate this assertion for $v,Hv,\ldots,H^{n-1}v$ for each fixed positive integer $n$. The same intermediate geodesic occurs in each successive comparison by uniqueness at the tip. On the intersection of the finitely many parameter intervals all images agree and the identifications compose, so $H^n$ is a limit of relative transformations. Section 85.1 bounds all these powers by one constant independent of $n$. Therefore $H$ fixes a past timelike vector. Indeed the averages of $v,Hv,\ldots,H^{n-1}v$ are bounded, have a convergent subsequence and differ from their transforms by $O(1/n)$. Their past time components exceed their spatial norms by a fixed positive amount since the orbit stays in a bounded part of the past unit hyperboloid. Normalize the limit to a past unit vector $v_*$.

Now $c_{v_*}=c_{Hv_*}$ by uniqueness, so its relative transformation is the identity. The limit property forces $H=I$. Finally shoot the original pairs with velocities $v_*,H_i v_*$. At a fixed small positive parameter both points converge to the same **regular** point, where $F$ is locally injective. Thus for large $i$ they agree there. Since their images agree throughout, their tangent vectors agree there by local inversion and the original curves coincide backwards by smooth uniqueness. This contradicts distinct starting points. The assertion follows.

**HEURISTIC scope.** A locally invertible family alone does not justify discarding overlaps in a maximal development. The full cone about the spacelike contact permits all past timelike velocities to be tested on a common side, which is essential to this proof.

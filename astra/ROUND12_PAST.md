# 116.0 How far a terminal causal past must reach

**PROVED under stated inputs.** Work in the unrestricted smooth asymptotically flat vacuum class of [77](ROUND8_SETUP.md) with its cone. Assume the uniform launch and curvature hypotheses of [99](ROUND10_LIMIT.md) at a fixed budget $T>1$, with the threshold sufficiently small. Fix $4<p<\infty$. Suppose there is **no** proper extension in the continuous $W^{1,p}_{loc}$ metric class of [107](ROUND11_SHEET.md). On some open angular cap $U$ let $A(s,x)\le T-1$ for all sufficiently large $s$. This is the possible joint obstruction in 107.5. No symmetry, smallness of initial data or choice of background is involved. The absence of this class of extensions is stronger than the Lipschitz inextendibility target.

Fix a generator $x$ inside $U$. For every sufficiently large **fixed** $S$ there is a missing parameter
\[
         q_*=(S,z,t_*),\qquad 0<t_*<T,\qquad d(x,z)\le C/\sqrt S .
\]
Here missing means on the relative frontier of the regular ray domain, with $t_*\ge A(S,z)$. There are regular $q_i\to q_*$ whose images are reached by future causal paths from events $p_i$ escaping every compact set, arbitrarily close to the outgoing launches $C(b_i,x)$ for some $b_i\to\infty$. Closeness can be taken in any prescribed neighborhoods at these launches. In fact for each fixed $b_0$ and each $a\ll C(b_0,x)$, the $F(q_i)$ can be taken eventually chronological successors of $a$. The precise quantifiers are given in 116.4.

If $f_T(x)>0$ for the limit of 99, a possibly different $q_*$ and regular sequence can be chosen with **unbounded proper times** of causal paths from one fixed regular event to $F(q_i)$. Neither assertion gives a regular point with noncompact causal diamond. Neither requires that the ray at the limiting label itself pass through these images. In particular, these are tests of the whole local sheet.

## 116.1 Every missing point, including a jump in lifetime

We give the local details since [107](ROUND11_SHEET.md) as originally stated was for $t=A(y)$. Use $D=\{(s,z,t):0<t<\min(T,A(s,z))\}$ on the tail, with $F$ the incoming ray map. Let $q$ be a relative frontier point at $0<t<T$. The frame coframe $\theta$ on $D$ is the matrix of $dF$ in transported orthonormal components. Locally $\theta,\theta^{-1}$ are bounded, as is the frame connection $\omega$. Indeed (99.2) and its proof give, in initial null components, the columns
\[
 (s',\xi,t')\mapsto (\alpha,Z_0+e,t'+\beta),
 \qquad |e|+|\beta|\le C_T(\epsilon+s^{-1})(s|\xi|+|\alpha|),
 \quad \alpha=s'-\zeta(\xi).
\]
The initial matrix is smooth in the labels. Use its value at the center followed by the fixed null to orthonormal change as a linear parameter chart. In that chart $\|\theta-I\|$ is as small as required, by choosing $\epsilon$ small and the cutoff large and then shrinking about the point. No convergence of $\theta$ at a jump is assumed. The connection bound follows by integrating $\partial_t\omega_j=R(F_t,F_j)$ as in [90.1](ROUND9_RAYS.md), locally using the full curvature bound. Hence $d\theta=-\omega\wedge\theta$ is bounded.

As in 90.1, regular points approaching any missing point escape compact sets under $F$, and no past causal lift in a small box from a regular point can run into a missing point there. This uses compact diamonds for rays launched on a compact set and the uniform parallel velocity bound in a compact diamond. It needs no continuity of $A$. A common downward strict timelike cone now makes $D$ a Lipschitz subgraph locally, exactly by the slope $1/2$ argument in 90.1. Two points tending to $q$ have joining paths of length tending to zero in $D$.

Apply the coframe correction of 107.3 **on the parameter domain before asking for injectivity**. Its proof through the construction of $z$ uses just this subgraph, smooth interior, sufficiently small $\|\theta-I\|_\infty$ depending on $p$, and a bound on $d\theta$ made small by dilation. In its coordinates $dz=(I+\beta_0)\theta$, the frame has matrix $I+\beta_0$ composed with the inverse change of coordinates, continuous and invertible through the missing point. The constant from dilation can equivalently be restored by rescaling the new coordinates. The connection remains bounded by the bounded differential of the inverse chart. Compact escape and the past property persist by the bi-Lipschitz change. A linear normalization and the cone argument again give the subgraph in these coordinates. Thus 107.1–107.2 apply verbatim if relative frame changes at equal images are bounded on some neighborhood. They give injectivity there. The corrected metric already extends as a nondegenerate continuous $W^{1,p}$ metric. The last gluing paragraph of 107.3 then supplies the forbidden proper extension.

Consequently at **each** such $q$ there are regular pairs $u_j,u'_j\to q$ with $F(u_j)=F(u'_j)$ and relative Lorentz transformations $H_j$ of unbounded norm. This statement is made with the original transported frames.

## 116.2 A maximum principle for pasts

Take an event $a$ of the development and $c\ge0$. Define $B(a,c)$ on the missing frontier by the following closed test. There must exist regular $x_i\to q$ and $a_i\to a$ with piecewise smooth future causal paths from $a_i$ to $F(x_i)$ of proper lengths at least $c-o(1)$. Use regular causal pieces and allow a constant path. Equivalently take closure of the relation in the two endpoints and the lower length threshold, then restrict to the frontier. This makes $B(a,c)$ relatively closed by diagonal choice.

**Claim.** No smooth function $\Phi$ has a local minimum on $B(a,c)$ at $q$ if in a regular neighborhood
\[
             d\Phi(V)\ge k |V|\qquad(k>0)
\]
on all future causal vectors, with Euclidean coordinate norm. This uses no vacuum equation once 116.1 holds.

First suppose otherwise. Take the witnessing paths, reverse their last portions and lift from $x_i$ by local inversion. Parametrize the lifts by Euclidean length in frame components. Stop at some sufficiently short fixed length $h$ or upon reaching $a_i$, whichever comes first. The lift exists to that stop. Its coordinate speed is bounded above and below because $\theta$ and its inverse are bounded. It stays in the box for $h$ small. Premature failure would have a limiting parameter point. The past property excludes missingness and local inversion continues the lift at a regular point. This argument also excludes an infinite accumulation of parameter length before reaching the stop, since the frame speed after parametrization is one.

Pass to a subsequence with convergent stopped parameters. A stop at the initial event has regular limit by compact escape. In the other case a missing limit with proper length spent tending to zero would be in $B(a,c)$ with strictly smaller $\Phi$, a contradiction. We record why a missing limit is also impossible if a positive amount of proper length is spent.

Write $v_i(u)$ for the prescribed past frame controls, $0\le u\le h$, $|v_i|=1$. Positive lower bound on the integral of $\sqrt{-\eta(v_i,v_i)}$ gives fixed $m,\sigma>0$ and sets $J_i$ of measure at least $m$ on which the integrand is at least $\sigma$, since it is at most one. By decreasing $m,\sigma$ use finite unions of intervals by piecewise continuity. Vary the controls by adding $w\mathbf1_{J_i}$ for $|w|<r$ with $r$ fixed small. These controls remain past causal. Solutions stay in the same larger box and persist through $h$ by the same past property. For a variation $Y$ with respect to $w$ in direction $e$ the identity for exterior differentiation gives
\[
   (\theta Y)'=e\mathbf1_{J_i}+d\theta(\dot x,Y),\qquad Y(0)=0 .
\]
The last term is bounded by $C|\theta Y|$. Integration gives
$|\theta Y(h)-|J_i|e|\le (e^{Ch}-1)|J_i|\,|e|$.
Choose $h$ initially so the factor is below $1/2$. The endpoint derivative has inverse bounded by $C'/m$ uniformly on this ball. Its image contains a fixed coordinate ball about the unperturbed endpoint. Indeed lift segments of length $<rm/(2C')$ by the local inverse, whose bound keeps the lifted segment in the half ball and permits continuation. All these endpoints are regular. This excludes a missing limit.

## 116.3 Transfer to all approaches and the boost contradiction

For **any** regular sequence $y_i\to q$, replay the stopped controls from $y_i$. Join $x_i$ to $y_i$ by the short regular paths of 116.1 and vary the start along them. At fixed controls the same variation identity reads $(\theta Y)'=d\theta(\dot x,Y)$. Thus the endpoint joining paths have length $o(1)$ by Gronwall, uniformly even for these varying controls. Both stopped points approach the same regular limit. The replayed pieces have precisely the original proper lengths since frame components coincide.

We can replay the remaining reversed path in spacetime from this slightly displaced regular image, allowing the initial event to move by $o(1)$. Here are details. All original remaining paths stay in a common compact diamond since their endpoints converge. Their lengths in a smooth auxiliary Riemannian metric are uniformly bounded. To see this cover the diamond by finitely many small neighborhoods such that every causal segment with ends in one stays in a corresponding larger relatively compact chart with temporal coordinate. Such neighborhoods exist by strong causality. In that chart the temporal coordinate bounds length by a constant times its oscillation by the strict cone margin. Take visits arbitrarily close to first and last in each small neighborhood and sum the bounds. Now cover the compact set by finitely many smaller frame charts contained with positive margin in larger frame charts. Subdivide each path by auxiliary length into a uniformly bounded number of pieces shorter than a Lebesgue number of this cover. Replay its reversed orthonormal controls on each piece using the chosen smooth frame. In auxiliary arclength the controls are uniformly bounded. Ordinary ODE dependence, or Gronwall with the fixed larger chart bounds, keeps each piece within $o(1)$ of the original, composing only a bounded number of estimates. This also ensures existence in the larger charts. Proper lengths are unchanged. A path with no remaining piece needs no replay. We have proved that along the chosen subsequence **every** approaching sequence can witness the threshold, allowing the initial event to tend to $a$.

Use 116.1 and pass to pairs with $\|H_j\|\to\infty$. For the past frame time vector $V$ put $N_j=|H_j V|\to\infty$. Indeed bounded time columns would bound all other columns by Lorentz orthogonality, since unit spacelike vectors orthogonal to time vectors in a compact subset of the unit hyperboloid form a compact set. Shoot geodesics in the sheet from the two preimages with past velocities in frame components
\[
                         V/N_j,\qquad H_j V/N_j .
\]
They have identical spacetime images by uniqueness. Both persist for fixed small duration $h_1>0$ because frame acceleration is at most a fixed constant times squared frame speed, and by the past property. The first endpoint tends to $q$. The second has $\Phi$ decreased by a fixed positive amount since its initial speed is one and stays above $1/2$ in frame norm. A subsequential limit of the second endpoints must be missing by equality of images and compact escape of the first. Replay from the first endpoints as $y_i$ above, passing to subsequences and reindexing as needed. Thus the second limit is in $B(a,c)$. This contradicts minimality.

## 116.4 A barrier from infinity

For any $b\ge2S$ put $K(s)=\kappa/(1/s-1/(2b))$ on $[S,3b/2]$. Use $h(S)=0$, $h'=BH$ plus a nonnegative bump in $(b,3b/2)$ of integral $2T$ and supremum $O(T/b)$, with $H(s)=1/(s\log^2s)$ as in 99. Use $\kappa$ small and $B$ large as in 99.2. Then $h(b)\le B/\log S$ even for arbitrarily large $b/S$.

If $(b,x,A(b,x))\in B(a,c)$, minimize
\[
                    \Phi=t+K(s)d(z,x)^2+h(s)
\]
on $B(a,c)$ in the indicated cylinder with $0<t<T$. A minimum exists. Its value is at most $T-1+B/\log S<T-1/2$, so the artificial top and right face are excluded. A positive lower bound for regular launch lifetimes on this compact label cylinder excludes $t=0$. Closedness supplies attainment. The minimum has $K d^2<T$, well inside the smooth range. At all nearby regular parameters $d\Phi$ is strictly future increasing with a positive local cone margin. Indeed the kernel is the graph of $d(-K d^2-h)$, and the calculation after (99.2) gives on it the lower bound
\[
 c_0D_0^2+(2j-C_0H)\alpha^2-2(r+Cj)D_0|\alpha|,
 \qquad D_0=s|\xi|,\quad r=2Kd/s,\quad j=r^2/(4\kappa)+h'.
\]
Here $j\ge BH$, $j=O(1/S)$ and $r+Cj<\sqrt{c_0j}$ with $B>C_0$. It is uniformly positive definite locally, using $H>0$ on compact label boxes. Also $d\Phi(\partial_t)=1$ on the future null inward direction. By compactness of the bounded frame matrices with bounded inverses after taking closure, these two facts give the stated local margin on causal unit vectors. Therefore 116.2 forces a minimum at $s=S$. Its angular distance is at most $\sqrt{T/(\kappa S)}$. This is a single comparison to $S$, independent of how far out $b$ lies.

Apply this first with $a=C(b,x), c=0$. The initial membership follows by following the regular portions of that very inward ray. Choose $b_i\to\infty$ and corresponding minima at $S$. Pass to a subsequential limit $q_*$, still missing by closedness of the frontier and the same time margins on the fixed launch sphere. Choose witnessing regular points within $1/i$ of the respective minima and initial events in any prescribed neighborhoods of $C(b_i,x)$. The cone launches escape compact sets. Otherwise segments of a future complete affine generator to a subsequence in a compact set are trapped in a compact diamond and have bounded auxiliary lengths by 116.3. Parallel transport in that compact set along bounded lengths bounds its tangent above and away from zero, impossible for unbounded affine intervals. The neighborhoods can therefore also be chosen disjoint from successively larger compact sets of an exhaustion, forcing the initial events to escape. For the chronological assertion choose a countable dense set in the open past of the outgoing generator. Each of its first $i$ points strictly precedes a sufficiently late launch, by the timelike push-up along a null segment. This elementary push-up follows by covering a compact null segment by finitely many convex normal neighborhoods and moving successive joints slightly to the past from the last joint backwards, preserving strict chronology at the initial joint. Take $b_i$ that late and shrink the chosen neighborhood by the finitely many corresponding chronological futures. Each event in the open past precedes a dense-set member there. This proves the asserted eventual property.

Finally suppose $f_T(x)>0$. Fix $\delta>0$ so $A(s,x)>2\delta$ for $s\ge s_0$ by 99. Increase $s_0$ so $\int_{s_0}^\infty B_1 H<\delta/2$ with $2B_1>C_0$ in (99.2). From $a=C(s_0,x)$ use the path at fixed angle with
\[
  t(s_0)=0,\qquad dt/ds=B_1 H(s)+\delta/(2(b-s_0)),\qquad s_0\le s\le b .
\]
It stays regular, $t(b)<\delta$. By (99.2) the tangent has squared norm at most $-\delta/(b-s_0)$ and is future by its pairing with the inward velocity. Thus the path gains at least $\sqrt{\delta(b-s_0)}$ proper time. Continue by the inward ray to approach its missing endpoint. Apply the barrier with this length as $c$ and this **fixed** $a$. Passing to minima and choosing witnesses as before gives initial events converging to $a$ and lengths tending to infinity. Prepend paths from any fixed event strictly before $a$, possible by openness of chronology. This proves the fixed-event version.

## 116.5 Scope and failures

**HEURISTIC.** The structure used is causal reachability with proper length retained under replay in a moving frame. The gain is nonlocal. Nearby identifications force distant outgoing predecessors into a bounded launch region. A proof by comparing only the lifetimes misses the causal past. A proof by compact diamonds alone fails because the terminal events leave every compact set. A proof imposing a pointwise limit of the original Jacobi matrix at all frontier points would miss possible jumps. The pre-injectivity coordinate correction removes that demand. A proof using just continuity of individual past paths at their endpoints would lack uniformity as those paths change. The bounded exterior derivative of the coframe supplies the needed control. Positive limiting lifetime is used only to produce long proper times. A vanishing limit does not supply the same lower bound by this argument.

**CONJECTURE.** To rule out the joint cap and inextendibility scenario, it would now suffice to exclude such returns from arbitrarily distant outgoing launches in one interior direction to missing parameters at a fixed large launch radius within the stated angular bound. A regular compactness theorem for the images of those parameters would already exclude the missing points themselves. The needed estimate is on their incoming causal pasts while allowing the images to escape. I have no proof of that estimate. I assign less than 5 percent to deriving it from the integral hypotheses alone in another round and below 1 percent to resolving unrestricted censorship this way in one round.

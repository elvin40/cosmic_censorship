# 100.0 A whole observer test can be independent of the exterior

**PROVED under stated inputs.** Use the full vacuum spaces [77](ROUND8_SETUP.md). For an anchor of [78](ROUND8_CERTIFICATE.md) let $B_l$ be the set reachable by paths of frame length strictly below $l$. Put $u(x)=d(\Sigma,x)$ above the initial slice, zero on it, and $-d(x,\Sigma)$ below. Define the shadow of $x$ as $J^-(x)\cap\Sigma$ above, with future in place of past below, and $\{x\}$ on the slice.

1. If $|u|$ is bounded on $B_{l'}$, for every $l\le l'$ the union of the shadows of **all** $B_l$ points is relatively compact.
2. Whenever this compact-shadow conclusion holds, arbitrary smooth changes of vacuum data off one compact set preserve the entire $B_l$ path experiment, including all meetings, lengths, finite tests and observer lifetime truncated at $l$. This uses exact agreement on the compact set and allows arbitrary exterior completions in the given space.
3. On an open (94.2), fix $l=L$ and $l'=(1+\eta)L$. On some subopen either every test at budget $L$ is preserved under arbitrary vacuum replacement outside one common compact set, or on a residual set of data there are paths of length below $l'$ reaching arbitrarily large absolute time separation. In the latter case, in a common time orientation on a further subopen, for each nondecreasing locally bounded $B\ge1$ with $\int_1^\infty dv/B(v)=\infty$, the Lorentz factor between the transported time vector and a maximizing normal (taken in absolute value) exceeds $B(|u|)$ at arbitrarily large $|u|$ along a sequence of such paths. The paths need not be causal. On closed slices the first conclusion of the dichotomy is automatic.

## 100.1 Project out the rapid motion

Assume $|u|\le T$ on $B_{l'}$. Only noncompact slices need proof. In any end use the uniform flat scaled slabs of [98.2](ROUND10_VOLUME.md) for every sufficiently large radius $R$, time coordinate $t$ now in original units and space coordinates agreeing with the end coordinates initially. Use inner annulus $0.8R<|x|<1.2R$ with a larger buffer. The metric tends to Minkowski in these coordinates and first derivatives are bounded by $C/R$, by smooth scaled stability. The slab includes $|t|\le cR$ for one sufficiently small fixed $c>0$. Causal speeds are at most two. Every point over this inner annulus with $|t|>2T$ has $|u|>T$ by the vertical timelike segment.

At any point $p$ on a path from the anchor, let $Q$ be the initial foot obtained by following its transported unit time vector geodesically, in the direction toward $\Sigma$. This foot always exists and is unique by the Cauchy property. Its dependence on framed points is smooth by transversality, also at $\Sigma$. Make the vector future directed by a fixed sign change if needed and call it $V$.

Whenever $Q$ has large radius $R$, follow this geodesic from $Q$ to $p$. It cannot leave the annulus before reaching $|t|=cR$ by the speed bound. It cannot get that far since $|u|$ is increasing in the direction away from the initial slice on the geodesic, and $cR>2T$. Thus $|t(p)|\le2T$ and $p$ lies over the inner annulus. Every other shadow point is within coordinate distance $8T$ of $Q$ on the slice by the same speed bound.

Use $n=V/V^0$ in this chart. Its time component is one. The map $\mathcal Q(p,n)$ giving the coordinate foot has bounded first derivatives uniformly for such $p,n$, even as $n$ approaches null. Indeed use $t$ as parameter. The spray is
\[
 \frac{dp}{dt}=n,\qquad
 \frac{dn}{dt}=F(p,n)=-\Gamma(n,n)+n\,\Gamma^0(n,n).
\]
On the uniformly bounded velocity range the right sides and their first derivatives are uniformly bounded by scaled smooth control. Flow to time zero takes at most $2T$, with uniform buffers, so the variational equation gives the derivative bound by Gronwall. In particular
\[
          \mathcal Q_p n+\mathcal Q_n F(p,n)=0.
\]
For path parameter $\lambda$ let $b$ be its frame speed. Write $p'=t'n+e$. Then $|e|\le C b$ independently of the boost. In fact $e$ has zero time component. Subtract the component along $V$ from $p'$ first, getting a spatial vector $Z$ in $V^\perp$ with $g(Z,Z)\le b^2$. The vector $e$ differs from $Z$ by a multiple of $V$ so $g(e,e)\le b^2$ and the horizontal metric is uniformly positive. Since $V$ is parallel, differentiating the normalization gives
\[
          n'=t'F(p,n)-\Gamma(e,n)+n\,\Gamma^0(e,n).
\]
Consequently $|Q'|\le C_T b$ by cancellation of the possibly huge $t'$ terms. This is the reason to follow the transported observer to the slice instead of estimating its coordinate boost.

Integrate this bound on each excursion of the continuous foot outside a fixed sufficiently large radius. All its radii stay bounded by the larger of that radius and the starting radius, plus $C_T l$. If a point $p$ has any shadow point at arbitrarily large radius, the slab argument starting from that point along a causal link to $p$ also applies by monotonicity of time separation. It puts every other shadow point, including $Q$, within $8T$ of that radius. This proves part 1, including $l=l'$.


## 100.2 Exact transfer

Choose a connected relatively compact open $E$ on the slice containing the closed union of shadows strictly inside it. Include also the shadows of the finite anchor chain, compact by the diamond argument of [62.1](ROUND6_EXTERIOR.md) and finite chronological covers. Require agreement on $\overline E$. By the domain identification in 62.1 the two developments share precisely identified copies of the maximal development of $E$, given by their open dependence domains. Every path of the old experiment lies in this common domain, since every prefix is within budget. It therefore transfers with all measurements.

A new path within budget cannot first leave the common domain. Otherwise at its first exit its preceding points have shadows contained in the same fixed compact subset of $E$, since paths there transfer back with identical measurements, and past links down to the slice (future links below it) stay in the common domain. Every initial shadow point at the exit is approximated by shadow points before exit. This holds by chronological openness for timelike links and approximation along the spacelike slice for null links as in 62.1. On the slice use a transverse timelike flow. Thus the exit is still in the domain, a contradiction. This proves the reverse transfer and the truncated lifetime assertion by testing timelike geodesic prefixes whose frame length equals proper time.

## 100.3 The data open

On the given open, confinement of shadows of $B_L$ and of the chain to a fixed closed set of a compact exhaustion is closed. A violation has a finite path or chain point with a timelike link to an initial label outside that set, by approximation as before. For points on the slice itself use continuity of the local timelike foot. These strict witnesses persist by finite stability. If one closed test has interior we obtain the first conclusion, enlarging the compact set as in 100.2. Otherwise their complement intersection is residual. For every such datum the absolute separation is unbounded on $B_L$ by part 1. The events of reaching $u>j$ or $u<-j$ are separately open by finite timelike curves witnessing the separation. The two intersections over positive integers cover the residual set, so one is dense on some subopen and residual there.

Take that sign as future. On every path in $B_L$ the derivative of $u$ at almost every point with $u>0$ equals pairing with the negative covector of any maximizing normal by [91.1](ROUND9_EARLIEST.md). In the path frame its absolute value is bounded by $\sqrt2\,\gamma b$ with $\gamma$ the relative Lorentz factor. If $\gamma\le B(u)$ at all sufficiently high values on all paths, integrate the derivative of $\int_{u_*}^{u}dv/B(v)$ on the last excursion above a fixed sufficiently high $u_*$ above the anchor value. This gives a uniform upper bound $\sqrt2 L$, impossible. For monotone $B$ use the chain rule off the countably many jump levels. On their preimages the path derivative of $u$ is zero almost everywhere by differentiability at nonisolated points of each level. This proves the assertion.

**HEURISTIC limit.** A compact shadow blocks a perturbation entirely supported outside it even if one searches for new paths. It does not block a perturbation inside. The second alternative permits high boosts anywhere on the paths and need not give an incoming radiative channel.

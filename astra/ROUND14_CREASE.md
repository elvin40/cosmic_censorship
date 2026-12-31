# 138.0 Failure of the local sign argument in every regular exterior

**PROVED.** In any smooth vacuum ray sheet of 77 satisfying the launch and small curvature hypotheses of 99 at budget 2 on the entire sphere for $s>S_0$ and regular through $0\le t\le2$, there is a deletion of a causal future, leaving the early cone and its smooth vacuum metric intact, with these properties on the late tail.

1. The first missing times on all inward rays lie in $[3/4,5/4]$. The frontier is a locally Lipschitz null graph generated to the past. The positive estimate (136.1) holds.
2. **No** open subset of the late graph has even nonnegative distributional expansion. This concerns the intrinsic current, in any smooth timelike graph coordinates.

Use the pullback metric, allowing coincidences of images. The regularity here is on the full original sheet, including points to be removed. This is a counterexample to deducing the sign from vacuum transport, early cone, bounds of 99, past generation and finite cut alone. The deleted sheet admits a smooth extension and is not asserted to be a maximal development or satisfy the inextendibility hypothesis of 116.

**CITED for comparison only, opened in the parallel investigation.** [Chruściel–Galloway, Theorem 1.1](https://arxiv.org/pdf/gr-qc/9611032) constructs a horizon with dense nondifferentiability. See also [Budzyński–Kondracki–Królak, Theorems 2–3](https://arxiv.org/pdf/gr-qc/9903098) on dense multiple contacts. We use a related connectedness argument. Here the metric on the exterior is arbitrary under the stated bounds.

## 138.1 A rough source with no open family of contact points

In the regular open parameter sheet $s>S_0$, $0<t<2$ increase $S_0$ until (130.2) applies. Write $\sigma=s+B t$ with the fixed large positive constant there. Along future causal curves $\sigma$ increases with derivative controlling all scaled speeds. Also $dt/d\sigma\ge-C H(\sigma)$ by (130.2), since $s$ differs by a bounded amount. Choose $S$ so late that the integral of this error on $[S-1,\infty)$ is below $1/20$.

On the spacelike sphere $\sigma=S$, $t=1$ take the angular labels $y\in S^2\subset\mathbb R^3$. Perturb each point by flow time
\[
 b(y)=-\delta\sum_{i=1}^3 d_i\sum_{j\ge1}2^{-j}|y_i-q_j|
\]
along $W=\partial_s+\partial_t$. Here $q_j$ are distinct and dense in $(-1,1)$ and $d_i$ are positive with sum one. This is a Lipschitz function of norm $O(\delta)$. Choose $\delta>0$ small so the new compact source lies within $1/100$ of both original time values. It is acausal since the difference of $\sigma$ at two source points is at most $C\delta$ times their angular distance, whereas (130.2) requires at least a fixed positive multiple of that distance along a causal path. At differentiability points its tangent plane is spacelike by smallness.

Delete the causal future of this source within the open sheet. All relevant causal paths to endpoints with $t\le 3/2$ stay in a compact region locally in the endpoints. Indeed their $\sigma$ stays between the endpoint values and the source values, and $t$ can decrease by at most $1/20$. This keeps $t$ away from 0 and 2, and $s>S_0$ with a margin. The causal future is therefore relatively closed there. To check this parametrize curves by $\sigma$ and extract a uniformly convergent subsequence using the uniform speed bound, rescaling the parameter intervals linearly to a fixed interval. The limit is causal or constant by integration of the velocities in small convex enlargements of the time-normalized cones as in 129.2. We use only this portion of the future, or delete its relative closure in the full sheet.

At $s>2S$ no point with $t=3/4$ is reached. Every point there with $t=5/4$ is reached chronologically. Start at the same angular label and increase $s$, taking $dt/ds=C_1 H(s)$ plus a positive constant chosen to hit the prescribed endpoint. This is possible for large $S$ by integrability, with $C_1$ large enough for strict timelikeness by (99.2). The first hit on each incoming line exists by closedness and persistence along $\partial_t$. Each boundary point is reached by a null geodesic from the source, since a causal segment with a timelike improvement or a corner would imply chronological reachability and hence interior by openness. This uses the smooth local convex neighborhood argument in 129.3. The arriving direction differs from $\partial_t$ by geodesic uniqueness since $s$ changed. Thus all higher points on that line are chronological by the same corner argument. Earlier portions of the arriving geodesic remain on the boundary. Locally the boundary is a Lipschitz graph along a timelike direction by the strict cone bound and achronality, and at differentiability points it is null by the arriving tangent.

## 138.2 Dense distinct arrivals

At any arriving foot $y$ take a point just ahead along its null geodesic. Nearby source labels have a smooth height relative to the unperturbed sphere making them null related to this fixed point within a convex normal neighborhood. Indeed the derivative of signed squared geodesic distance in the timelike height direction is nonzero by the first variation formula, the endpoint pairing with the nonzero null velocity times a nonzero constant. This height supports $b$ from below, since any lower source point gives a timelike improvement. If $y_i=q_j$, a smooth spherical arc of derivative $V$ with $V_i\ne0$ gives a strictly negative right minus left derivative jump of $b$, equal to
\[
 -2\delta\sum_{k,\ell:\ y_k=q_\ell} d_k2^{-\ell}|V_k|
\]
by dominated convergence. A lower support would give a nonnegative jump. Hence all feet avoid every wall, and $b$ is differentiable there by termwise differentiation with uniformly small Lipschitz tails. Its differential agrees with that of the supporting function. First variation therefore forces each launch to be normal to the source, leaving just two future null directions at that foot.

If on some connected open patch there were only one foot per point, the foot map would be continuous by compactness and the causal limit argument of 138.1. Each coordinate of its image avoids a dense set and so is constant by connectedness. Two smooth geodesic rays cannot cover an open part of a three-dimensional graph, by projecting to graph labels and covering compact parameter intervals by intervals of length $1/n$ with image volume $O(n^{-3})$ each. Thus multiple feet occur densely. Distinct feet give distinct final directions by uniqueness and acausality of the source.

In smooth coordinates with timelike vertical $\partial_v$ write the graph as $v=f(x)$. Each arriving direction gives a smooth upper support from the local future cone of a point shortly before arrival. Their gradients are distinct since a null tangent plane has just one null direction. If the current has nonnegative divergence locally, then
\[
 \partial_i\big(\sqrt{|\det g|}(g^{ij}f_j-g^{iv})\big)\ge0
\]
in distributions with coefficients evaluated on the graph. At a multiple arrival translate the base point to zero and rescale $f$ to $(f(rx)-f(0))/r$. A locally uniform subsequential limit exists by the Lipschitz bound. Gradients converge weakly against compact integrable tests, so the limit satisfies the constant coefficient subharmonic inequality with positive definite matrix $(g^{ij})$ at the point. Positivity holds since the spatial covectors annihilate the timelike vertical. After linear normalization the limit has value zero at zero and lies below the minimum of two distinct homogeneous linear forms. Its spherical mean is strictly negative since the minimum is half the sum minus half the absolute difference. This contradicts subharmonicity. Indeed mollification gives smooth subharmonic functions whose spherical averages are nondecreasing by integrating the Laplacian over balls, then pass to the continuous limit.

## 138.3 The scale estimate survives

For the deleted sheet the upper comparison of 99.1 uses only that one cannot go from a missing point to a regular point along a future timelike path. This is immediate here from the future set. For the lower comparison in 99.2 any strict spacelike lower support of the first time is impossible. In fact at contact use the arriving generator, which remains on the graph to the past locally. The function $t-\phi$ of 99.2 has future timelike-increasing differential by spacelikeness and its value one on $\partial_t$ for the differential. Moving to the past makes the function negative, contradicting the support. Thus the comparison proof of 99 applies on this tail with budget 2, with exactly those two endpoint arguments substituted. Only the metric on the regular interval up to the proposed contact is needed. Therefore 99.3 and (136.2) hold. The smooth ambient metric already gives the continuous coframe and nullness used in 136.1. This proves the positive window estimate in the same example.

**HEURISTIC limit.** The missing input must distinguish an artificial deletion from loss of maximal evolution. The example has an ordinary extension with the unaltered metric. The unbounded frame identifications of 116 are not forced here.

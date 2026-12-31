# 129.0 An optical loss measured at every event

**PROVED under stated inputs.** In every smooth vacuum development take any event $p$ and orthonormal frame $P$. Choose either time orientation for $P$. Write $\gamma_\omega$ for geodesics launched with tangent $P(1,\omega)$ for $\omega\in S^2$. In the parallel screen (the orthogonal space of the tangent modulo that tangent) let $D$ be the angular Jacobi matrix, using orthonormal bases of the unit sphere for inputs. Put
\[
 m(s,\omega)=\det D(s,\omega)/s^2
\]
up to the first conjugacy or end of the geodesic, with positive sign near zero, and zero from then on. Define
\[
            \mathcal D(p,P,s)=1-\frac1{4\pi}\int m(s,\omega)\,d\omega .
\]
Use the first singularity of $D$ as first conjugacy. No regular cone or absence of multiple images is required.

1. At every framed event $\mathcal D$ is nondecreasing, with values in $[0,1]$ and limit zero at zero.
2. In a smaller box on the regular side of **any first future locally Lipschitz exit** of the kind in 77 and 82, choose past frames with bounded coordinate norms. For uniform $h_0,C>0$ all these events and frames satisfy
\[
                    \mathcal D(p,P,h)\le C h\qquad(0<h<h_0).       \tag{129.1}
\]
The constant is independent of curvature, derivatives of the connection, injectivity radius and distance to the missing graph. Reverse time for a past exit.
3. With normalized angular measure, the fraction having $m(h)<1/2$ is at most $2Ch$. On the remaining directions,
\[
  \int_{\{m(h)\ge1/2\}}\int_0^{h/2} s\,|\widehat\chi|^2\,ds\,\frac{d\omega}{4\pi}
                 \le 4\sqrt2 C h,                               \tag{129.2}
\]
where $\widehat\chi$ is the trace-free part of $D'D^{-1}$.

## 129.1 Monotonicity

The Wronskian $D^t D'-(D')^tD$ vanishes since the tidal matrix is symmetric and $D(0)=0$, $D'(0)=I$. Thus $D'D^{-1}$ is symmetric. As in 126.2, up to first conjugacy,
\[
 r=\sqrt{\det D},\quad r(0)=0,\quad r'(0)=1,\qquad
             r''=-|\widehat\chi|^2 r/2 .
\]
The initial values follow by Taylor expansion. Thus $r/s$ is nonincreasing and at most one. Truncation preserves monotonicity, even at a finite geodesic end with no conjugacy. The active domain is open by ODE dependence and uniform Taylor expansion near the vertex. This gives measurability, and dominated convergence gives the initial limit. On directions with $m(h)\ge1/2$,
\[
 1-r(h)/h=\frac12\int_0^h(1-s/h)|\widehat\chi|^2r(s)\,ds
       \ge\frac{1}{4\sqrt2}\int_0^{h/2}s|\widehat\chi|^2\,ds.
\]
The left side is at most $1-m(h)$. Integration and Markov's inequality give part 3 from part 2.


## 129.2 A local causal comparison

Use the locally achronal Lipschitz graph and regular lower side of [82.1](ROUND8_NULL.md) and [83](ROUND8_LIPSCHITZ.md). Work near the graph in a smaller box with uniform coordinate margin. Translate each vertex to zero and apply the inverse frame as a linear coordinate transformation with time $t$ increasing to the past. Matrices and inverses are uniformly bounded by the frame hypothesis and orthonormality. The metric is Minkowski at zero and within $C_0 |z|$ at $z=(t,x)$ in a uniform ball. All coordinate null slopes there are within $C_1|z|$ of one in spatial norm.

For small $h$, all causal arcs from the origin in this orientation through $t=2h$ stay in $|x|\le2t$ and on the regular side. Indeed a graph hit would give a causal arc from the graph to the vertex in the original future orientation. Continue up the original vertical from the vertex to the graph, staying in the box by the choice of smaller box. This gives a timelike connection by push-up, contrary to achronality. To see push-up for a Lipschitz metric, parametrize the causal arc in the original temporal coordinate with bounded speeds. Shift it to the future by $\varepsilon(e^{Bs}-1)$ along that coordinate, with this parameter $s$ starting at zero. The derivative gain in timelikeness dominates the Lipschitz change of metric for large fixed $B$, since the vertical has uniformly negative pairing with all time-normalized causal velocities. A small displacement fits the remaining vertical gap. The shifted curve is uniformly timelike and can be replaced by short timelike polygonal chords by local convexity of the cones with a margin.

These arcs are compact under uniform convergence for each fixed vertex. Use the uniform speed bound and subsequence convergence. A uniform limit is causal because on small intervals the velocity lies in arbitrarily small convex enlargements of the local closed cone cut by unit time speed. Integrate on those intervals and differentiate the limit. The preceding argument excludes graph hits also for limits. Thus the union of arcs stays in a compact regular set for the fixed vertex.

All null geodesics from the vertex in this orientation cross $t=2h$ at affine times $s_\omega=2h+O(h^2)$ with $|x|=2h+O(h^2)$. Indeed the coordinate acceleration is bounded by a uniform constant times squared speed on the interior by the almost-everywhere connection identity and smooth geodesic-flow approximation of [108](ROUND11_FRONTS.md). More explicitly the identity holds along almost every nearby geodesic with unconstrained initial data by Fubini applied to the smooth flow in the tangent bundle. The integrated velocity difference bound passes to any fixed compact geodesic segment by continuity of the chart differential. Starting at $(1,\omega)$ the speed thus stays bounded and the velocity differs by $O(h)$ up to affine time $3h$ or first crossing. A premature stop before crossing is impossible by the compactness just proved (extend shorter causal arcs by coordinate verticals) and the velocity bound in regular frames on that compact set. The hitting time depends $C^1$ on direction by transversality.


## 129.3 Covering the sky with maximizing directions

On $t=2h$ take the furthest reachable point on each Euclidean spatial radius. Such points exist by compactness and by the strict inner cone of speed $1-O(h)$. An arc reaching such a point is an unbroken null geodesic up to reparametrization. Otherwise in a smooth convex neighborhood two successive points can be joined by a timelike segment, by the local null cone description from the Gauss lemma (the radial null cone is the boundary of the timelike radial cone and causal curves on it follow its unique null tangent direction). Timelike push-up gives a timelike connection in the chart, which persists to slightly larger radius. This is impossible.

For detail, such a geodesic has no interior conjugacy. Write $l$ for its tangent. If there is a first conjugacy, take a nonzero screen Jacobi field vanishing at both the vertex and conjugacy and extend by zero. Its index
$\int(|V'|^2-\langle\mathcal T V,V\rangle)$
is zero by integration by parts, where $D''+\mathcal T D=0$. Its polarized pairing with a smooth endpoint-zero screen test is the derivative at the conjugacy paired with the test value there. The derivative is nonzero by uniqueness. Adding a small signed multiple of that test therefore gives negative index, retained by smoothing in $H^1_0$. Lift this smooth field to the parallel screen. On the spacetime exponential variation along it the first variation of squared speed is zero pointwise. Half the second variation is the index integrand by commuting variation and tangent derivatives and using zero variation acceleration. Add to the exponential displacement a second-order term $\varepsilon^2 f n$, with $n$ parallel and $g(n,l)=-1$. This subtracts $2 f'$ from the coefficient of $\varepsilon^2$ in squared speed. Choose $2 f'$ equal to the integrand minus its average, with $f(0)=0$. Both endpoints stay fixed and the coefficient becomes strictly negative everywhere. Uniform Taylor expansion gives a timelike competitor in the chart, impossible.

Project the geodesic endpoint on $t=2h$ radially to the unit sphere. This $C^1$ map covers the entire sphere using only the closed set of directions with no interior conjugacy up to that hit. Indeed interior conjugacy persists under small changes by the negative test above and continuous dependence of the index on an interior interval (absence of conjugacy gives nonnegative index by completing the square with $D'D^{-1}$, integrating first for compact interior tests then by density). At an endpoint, section tangent vectors from angular changes have time component zero. Their metric Gram matrix is $D^tD$ because the hitting-time variation just adds a multiple of $l$ and angular Jacobi fields are orthogonal to $l$. Thus projection has absolute area Jacobian at most
\[
        (1+C h)\,|\det D(s_\omega)|/(2h)^2
                    \le (1+C' h)m(h,\omega)
\]
on this set. The first estimate uses Euclidean area comparison on the time slice and the endpoint radius bound. The second uses monotonicity and $s_\omega>h$, also allowing a conjugacy exactly at the endpoint. The area of the image is bounded by the integral of the absolute Jacobian, by partitioning regular points into inverse charts and using the critical-image cube estimate of 98.2 in dimension two. Integration proves (129.1).

**HEURISTIC limitation.** Shrinking past cones at every exit have small average optical loss. Neither the average nor its rate gives pointwise curvature control or excludes a null missing graph. Monotonicity here is in affine radius about one vertex, not along a sequence of different vertices.

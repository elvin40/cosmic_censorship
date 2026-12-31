# 146.0 Every extension gives a packet on the marked slice

**PROVED A1.** In [15.1](REPORT_15.md) one can choose deterministic marks on a measurable launch set of positive flux. Only global hyperbolicity and regularity of the extension are needed.

## 146.1 Flux

On the unit mass shell $dV_g\,d\pi$ is invariant. Indeed in cotangent coordinates the Hamiltonian $g^{ij}p_i p_j/2$ has vector field of zero divergence by cancellation of mixed derivatives and is constant along the flow. Disintegrate coordinate volume in this value. In an orthonormal basis integrating out the time component at value $-1/2$ gives $d^3v/v^0$, with the spacetime determinant factor coming from the covector basis change. Invariance holds at this particular level by smooth dependence on nearby negative levels for compact interior tests. Hamilton's equations give $p=g(\dot x,\cdot)$ and the geodesic equation by differentiating this equality. On a spacelike section contraction with the flow leaves $|g(N,v)|dV_3 d\pi$. Thus flux times proper time on an injectively swept phase tube is $dV_g d\pi$ by the local flow determinant. Section changes preserve flux since derivatives of the stopping time are along the flow. This works on $C^{1,1}$ sections by the $C^1$ graph change. Each maximal unit timelike geodesic meets $\Sigma$ once. A finite spacetime endpoint would give continuation, since on a compact final chart with temporal coordinate the bounded slopes give finite auxiliary length and bounded parallel velocity. The same bound precludes convergence to a point in infinite proper time.

Use a first missing graph $t=f(x)$ over a spatial ball as in [82.1](ROUND8_NULL.md). Its construction uses only continuous cones, a $C^1$ timelike link, global hyperbolicity and the embedding. Such a link exists by joining an interior and exterior point by a finite chain of short timelike links as in 78.3 and taking the first exit. Orient toward it. A late point on the link lies above $\Sigma$ since prolonging to the past gives an inextendible timelike curve in the development, which must meet $\Sigma$. Shrink about the exit so the regular lower box is above the slice, by timelike links from an earlier point on the final vertical to a small lower face then along verticals. Use a chart with metric arbitrarily close to Minkowski, $f$ Lipschitz with constant two and $t$ temporal.

For arbitrarily small $r>0$ choose centers $x_0$ in a fixed smaller graph patch so that
\[
 B_r=\{|x-x_0|<r,\ |t-f(x_0)|<4r,\ t<f(x)\},\qquad
 \int_{B_r}|\Gamma|^2\,dt\,dx=o(r^3).
\]
Indeed integrate in $x_0$ and exchange integrals. The result is at most $Cr^3$ times the integral on graph depth below $6r$, tending to zero after division by $r^3$. Inside the regular set the coordinate metric is locally Lipschitz by the embedding class, even in C.

## 146.2 A beam and its terminal frames

Launch on $t=f(x_0)-r$ over $|x-x_0|<r/32$ with spatial proper velocities in a fixed small ball about zero. Stop on first leaving a slightly larger compact velocity ball or reaching the graph. Choose the balls and chart so throughout the larger ball $1/2<v^0<2$, spatial slopes are below $1/16$ and pairwise rapidities below 1 at each event. Depth decreases at rate between $7/8$ and $9/8$ in coordinate time. Thus the stopped portion remains in $B_r$, lasts at most $4r$ in proper time and, if unstopped by velocity, lasts at least $r/4$. Premature termination away from the graph with bounded speed gives a regular endpoint. The tube is injective in phase space because two launch crossings connected within it contradict time monotonicity.

For almost all launches the velocity and parallel equations hold almost everywhere up to the stop by the chain rule in the regular interior and Fubini using the flux identity on a countable exhaustion. With $B$ the future-oriented coordinate Gram–Schmidt frame one has in proper time
\[
 |dv/ds|\le C|\Gamma|,\qquad |B^{-1}\nabla_v B|\le C|\Gamma|
\]
since metric compatibility bounds the metric derivatives by $C|\Gamma|$. The flux integral over launches of $\int|\Gamma|^2 ds$ is $o(r^3)$ by the velocity bound and tube identity. Launch flux is comparable to $r^3$. Fix $r$ sufficiently small and retain a positive-measure set with path integral of $|\Gamma|^2$ at most one. The $L^1$ bound $2\sqrt r$ prevents a velocity stop by the fixed margin. These trajectories end at the missing graph.

Transfer back to $\Sigma$. The feet in phase space are distinct since the earlier of two purported launches runs to its actual end within this tube. Transfer is locally $C^1$ by transversality. Restrict to a positive flux portion in one compact launch box with lifetime between positive rationals $a,b$, possible by countable exhaustion. Stops are measurable by compact regular experiments, integrals by measurable integration and transfer by countably many inverse charts.

Write a parallel frame along the final part as $B U$. Solve $U'=-B^{-1}\nabla_v B\,U$ with final value identity at the missing time. Successive integrals converge by the exponential series in the $L^1$ norm, giving measurable orthonormal frames. Transport further back to the slice. Rapidity relative to velocity stays bounded since it is constant and bounded on the final part. At remaining time $s$ discrepancy from $B$ in its components is at most
\[
             C\int_0^s |\Gamma|(\gamma(\tau-u))\,du
\]
by the same series. Use these marks with restricted flux.

On late dyadic windows the velocity mass density $p_h$ is bounded by a fixed ball volume since phase density is at most one. It has integral $mh$ for retained flux $m>0$, in a layer of depth $Ch$ of volume at most $C' h$. The cutoff equals one. Hence $M_j=h^{-1}\int p_h^2 dV_g\ge m^2/C'$. In L the mark discrepancy is $O(h)$ almost everywhere giving $E_j\le C h^2$. In C bounded frame components and inverses bound the squared pair error by a constant times the sum of individual squared errors. Integrating out the other velocity costs at most a constant. Hence
\[
 \sum_{j\ge J} E_j/h \le C\int_{\rm labels}\int_0^{2h_J}
 s^{-2}\left(\int_0^s|\Gamma|(\gamma(\tau-u))\,du\right)^2ds\,d\mu<\infty.
\]
Indeed integrate the squared primitive against $s^{-2}$ by parts. The lower endpoint term tends to zero by Cauchy–Schwarz and absolute continuity of the square integral. Drop the nonpositive upper term and use Cauchy–Schwarz on the remaining term, obtaining at most four times the square integral (first truncate away from zero). Increase $k,J$ to conclude.

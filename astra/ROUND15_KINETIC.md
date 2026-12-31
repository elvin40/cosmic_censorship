# 153.0 An exact inverse test by velocity increments

**PROVED.** For each datum, in either class of 15.0, extendibility is equivalent to the following two simultaneous properties in one orientation.

1. There is a bounded open box $Q$ with coordinates $(t,x)$, a Lipschitz graph $t=f(x)$ strictly between top and bottom, and a $C^{1,1}_{loc}$ diffeomorphism $e$ from $D=Q\cap\{t<f(x)\}$ onto an open of the development. Every sequence tending to the graph inside $Q$ escapes all compact sets under $e$. The pulled metric extends continuously to the closure of $D$, within $1/10$ of Minkowski in operator norm. Use the time orientation of increasing $t$.
2. In that chart let $V$ denote the coordinate velocity of a future unit timelike geodesic. For $\delta>0$ use all initial phases $(y,V)$ for which the motion stays inside $D$ through proper time $\delta$ with Euclidean velocity norm below 4 throughout. On those phases put
\[
                    B_\delta=\frac{V(\delta)-V(0)}{\delta},
\]
and put zero elsewhere. In C require $\liminf_{\delta\downarrow0}\int |B_\delta|^2 dV_g d\pi<\infty$. In L require finite liminf of its essential supremum norm. A fixed dyadic sequence suffices.

There is no imposed field equation beyond the graph. It suffices to require these bounds on the pullback of the phase measure, equivalently on all marked geodesics times proper time by 146 with both signs of elapsed time if needed. This gives a quantitative construction criterion on **regular** segments for the opposite outcome. It does require one common coordinate map with continuous terminal metric.

## 153.1 Proof

An extension supplies the graph and map by 146.1 after shrinking. On the regular interior the pulled metric is locally Lipschitz. The geodesic equation holds along almost every trajectory almost everywhere by the chain rule and flux invariance as in 146. For the integral test Cauchy–Schwarz bounds the squared difference quotient by $4^4$ times the time average of $|\Gamma|^2$ along the segment. Integrating and changing variables at each intermediate time by invariance bounds the result by $C\|\Gamma\|_{L^2(D)}^2$ since the permitted velocities have uniformly bounded hyperbolic volume. The supremum test follows directly with the analogous bound.

Conversely at almost every interior phase with initial speed norm strictly below 4 the difference quotients converge to $-\Gamma_y(V,V)$. Indeed at almost every point the derivative of the coordinate transformation is differentiable, so the transformed smooth geodesic has the specified second derivative there by the coordinate identity. Every fixed such phase is admitted at all sufficiently small times. Fatou gives an integrated bound on this polynomial in C, and passage on a sequence approaching the liminf gives the essential bound in L. Uniformly over the compact metric range,
\[
   |A|^2\le C\int_{|V|<4}|A(V,V)|^2\,d\pi(V)
\]
for arrays symmetric in the two lower slots. Otherwise take a converging sequence of unit arrays and metrics. Restrict to a common small spatial-velocity ball with time component given by future normalization. The limit polynomial vanishes on an open piece of the unit hyperboloid by continuous dependence and positivity of the density, hence on its open cone by homogeneity. Polarization contradicts unit norm. This also gives the supremum bound. Since the connection is torsion free and the metric is bounded, compatibility now controls the first weak derivatives in $D$ in the required norm.

Restrict to a smaller box about a graph point and reflect the metric **components** from below by $(t,x)\mapsto(2f(x)-t,x)$ above the graph. Choose the box so reflection stays within the old chart. The result is continuous and uniformly nondegenerate. To check the Sobolev assertion flatten the graph by subtracting $f(x)$, a bi-Lipschitz change with determinant one in absolute value. In the interior composition preserves derivative bounds up to a constant by the chain rule and change of variables. In flat variables the reflected components have the same bounds on either side and are continuous across the plane. Integrate by parts away from a strip of thickness $\epsilon$ around the plane. The two trace terms cancel in the limit by continuity; the omitted integrals tend to zero by integrability. Undo the flattening by local smoothing and the same change-of-variables estimate. In L the bounded weak gradient gives a Lipschitz representative on smaller boxes by convolution, agreeing by continuity. Glue this smaller open box to the development along its regular lower side. The graph of identification is closed relative to the product by compact escape and interior continuity, so the quotient is Hausdorff and gives a proper extension by the argument of 148.3. This proves both directions.

**HEURISTIC.** Agreement of transported frames near their endpoints in 146 loses variation at intermediate frequencies. Here the initial phase varies over the entire regular box at every step size and the velocity is measured in one coordinate system. The countermodel of 150 shows why replacing the second test by packet bounds can fail even when the first test holds.

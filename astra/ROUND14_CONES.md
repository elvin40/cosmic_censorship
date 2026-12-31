# 140.0 A common limit of shrinking past cones

**PROVED.** Use any smooth vacuum development, either time orientation, and the angular Jacobi matrix $D$ in parallel screens from [129](ROUND13_SKY.md). Identify input and output screens by parallel transport from the vertex, using the derivative of the initial direction there. Use normalized angular measure. Write $m$ and $\mathcal D$ as there. For $h>0$ put
\[
 S(h)=\sum_{k=0}^\infty\sqrt{\mathcal D(2^{-k}h)},\qquad
 G=\{\omega:m(h,\omega)\ge1/2\}.
\]
Use $s$ for affine length and $x=\log(s/h)\le-\log2$. Define
\[
 A=D/s,\quad U=sD'D^{-1}-I,\quad Q=s^2\mathcal T,
 \qquad D''=-\mathcal T D .
\]
Dots denote $x$ derivatives, primes $s$ derivatives. Define a negative norm on the half-line by
\[
 \|Q\|_-=\sup\{|\int Q:\Phi\,dx|:\Phi\in C_c^\infty,\ 
                      \|\Phi\|_\infty+\|\dot\Phi\|_\infty\le1\},
\]
using compact support in the open half-line. Then $|G^c|\le2\mathcal D(h)$ and on $G$,
\[
 \left\|\int |U|\,dx+\|Q\|_-+
       \sup_x\log(1+|A-I|+|A^{-1}-I|)\right\|_{L^2(G)}
                         \le C S(h).                            \tag{140.1}
\]
In fact there exists a measurable good subset $G'\subset G$ with $|(G')^c|\le C S(h)^2$ on which
\[
 \left\|\sup_x(|A-I|+|A^{-1}-I|)
          +\int (|\dot A|+|\dot{A^{-1}}|)\,dx\right\|_{L^2(G')}
                       \le C S(h).                            \tag{140.2}
\]
The same bounds as in (140.2) hold for $A^t A$ relative to the identity. These are estimates for the full normalized screen maps, including shape, and a signed tidal distribution. No angular derivative control or global cone injectivity is required.

At every first Lipschitz exit of 129 with bounded past frames one has $S(h)\le C\sqrt h$ uniformly. Hence rescalings at **arbitrary moving vertices** in the indicated box converge in measure in angle to the flat screen evolution on the entire radial interval through half scale. Along any sequence with summable radii this holds almost everywhere on a common parameter sky. There is also a uniform version under a single observer test below.

## 140.1 The dyadic estimate

Work first on $G$, with $r=\sqrt{\det D}$. By 129, $1/\sqrt2\le r(s)/s\le1$ and $r$ is concave. In the orthogonal scalar and traceless decomposition,
\[
 U=(sr'/r-1)I+s\widehat\chi,\qquad 0\le 1-sr'/r\le C
\]
on $s\le h/2$, since $r'(s)\ge-r(s)/(h-s)$ by the chord to $h$. The integral in logarithmic time of the scalar loss is exactly $-\log(r(h/2)/(h/2))$, bounded by $C(1-m(h))$ by monotonicity and the lower bound. For $d=2^{-k}h$, the identity of 129.1 gives
\[
 \int_{d/4}^{d/2}s|\widehat\chi|^2 ds\le C(1-m(d)).
\]
By Cauchy–Schwarz in logarithmic time the contribution of this shell to the $L^2(G)$ norm of the radial integral of $s|\widehat\chi|$ is at most $C\sqrt{\mathcal D(d)}$. Sum by the triangle inequality. Moreover $\int |U|^2 dx\le C(1-m(h))$ by 129.1 on the entire interval and the bounded scalar factor. The $L^2(G)$ norm of this last bound is at most $C\sqrt{\mathcal D(h)}$ since the loss lies in $[0,1]$.

Now $\dot U=-U-U^2-Q$ by direct differentiation. Integration by parts against any of the tests gives the claimed tidal estimate. All quantities are measurable, using for the supremum a countable dense family on each compact test interval, obtained for instance by polynomial approximation in $C^1$ and smooth cutoffs with rescaling. Since $\dot A=UA$ and $A(-\infty)=I$, putting $I_0=\int |U|dx$ gives operator norms of $A$ and its inverse at most $\exp I_0$ by integration, and differences from identity bounded by $I_0\exp I_0$. For the inverse use $\dot{A^{-1}}=-A^{-1}U$. These estimates give (140.1), including the logarithm by splitting at $I_0=1$. Restrict to $I_0\le1$ to get (140.2) by integration and the product rule, using Markov's inequality twice for the discarded measure. The exit assertion follows by summing the geometric series in (129.1). For summable radii the sum of exceptional measures for each positive rational tolerance is finite by the squared estimates, so the measure of membership in infinitely many such exceptions is zero.

## 140.2 An estimate at the actual common observer

**PROVED.** Take the fixed anchor of [87](ROUND8_LINEAR.md), budget $L$, tolerance $K$ and $KL<10^{-10}$. Suppose the chosen geodesic is regular through proper time $t_*>0$, $t_*\le L/100$. Launch the past sky at its point at $t_*$ using its parallel frame with the time axis reversed. If (87.2) has no finite violation, then for universal $c,C>0$
\[
        \mathcal D(h)\le CKh,\qquad S(h)\le C\sqrt{Kh},
                        \qquad 0<h<c t_* .                     \tag{140.3}
\]
In particular in **any** common failing open, shrink to ensure survival beyond a common positive time $t_0$ by 77. Then (140.1)–(140.3) are uniform over every datum there and every regular vertex on the observer after $t_0$ until its end. A violation of these bounds on a single such cone forces a finite path witness for that datum. No bound on an unknown extension chart is required.

To prove this take the single sheet $V\cap T$ and the coordinates of 87.3–5. Along the observer the differential in the parallel frame is within $4KL$ of identity. The vertex therefore has a Euclidean ball of radius $c_1 t_*$ inside $T=\{0<t<L/20,\ |x|<t/8\}$ for a universal $c_1>0$. The sheet need not fill that ball. Orient and normalize at the vertex by the inverse frame differential and translation. This changes lengths by factors between $1/2$ and two. By 87.4 the metric on the sheet is Lipschitz with constant $C K$, and within a small universal constant of Minkowski in these coordinates. The transported frames on every null ray considered below have derivative bounded by $C K$ per affine length, by the third row of 87 applied to the observer followed by the ray at any two successive times. The budget suffices through length $3h$ since $t_*+3\sqrt2 h<L$.

Here is the past access argument in place of the missing-graph hypothesis of 129.2. Every regular sheet point has a timelike lift from the anchor. Every past causal arc in this ball on the sheet starting at the vertex thus has all its lifted points in the fixed compact diamond between anchor and vertex. The sheet identification is closed relative to $M\times T$ by 87.5. Consequently the target points of all such arcs in a smaller closed ball have closure inside the sheet, by projection of a closed subset of the product of the compact diamond and that ball. Past arcs to time $2h$ stay there by the slope bound for small universal $c$. Geodesics cannot stop prematurely since the lifted points are in a compact set and velocities are bounded there by local inversion and the transported frame estimate. In particular straight inner-cone segments with speed $1-O(Kh)$ chosen strictly causal in the ball continue to the section by the same compactness. The causal compactness, maximizing-direction and area arguments of 129.2–3 now apply. Specifically the coordinate radial errors at time $2h$ are $O(Kh^2)$ from the frame estimate and the null cone slope bound $1+O(Kh)$ in both directions. The area distortion is $1+O(Kh)$ by metric comparison. Hence $1\le(1+C K h)\int m(h,\omega)d\omega$ in normalized measure. This proves (140.3), then 140.1 gives the claims. On a common open the lifetime upper bound is already imposed and the lower survival event is open at a sufficiently short time at any one datum.

**HEURISTIC limitation.** The curvature conclusion uses a signed norm with a radial derivative on the test. It cannot by itself bound the total curvature flux in 137. The limit tolerates exceptional angles, and generic absence of local Killing fields does not contradict a flat rescaled limit.

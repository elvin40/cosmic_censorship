# 52.0 Direct global reduction when the whole Cauchy horizon has positive radius

**PROVED under the stated diagram hypothesis and cited inputs.** This supplies a second proof of the global step of 42 and 43 on the subclass with the positive bifurcate diagram. It includes the estimates needed for arbitrary accelerated chart verticals. The angular current, corner argument and exterior monotonicity are based on [Li](https://hexagonmath.org/pdf/2612.01235v1), Lemmas 2.1–2.2, 2.11 and Propositions 5.1, 5.3, opened. We give the argument to isolate the dependence on that manuscript. No claim of originality for those methods.

## 52.1 Statement and inputs

In 42 assume additionally that the future boundary of the black-hole interior consists of two positive-radius open Cauchy faces meeting at a positive-radius corner, with a positive lower bound for the interior radius. Then the global step (42.2) and the crossing family used in 43 follow without invoking a theorem from Li. The result in either time direction uses the corresponding diagram. This addendum alone does not establish the diagram hypothesis for every datum of 51.

**CITED, opened.** [Dafermos](https://arxiv.org/pdf/1201.1797), Theorems 3 and 7, gives this geometry under his small perturbation assumptions (18), (23)–(27). [Luk–Oh I](https://arxiv.org/pdf/1702.05715), Theorems 4.1, 5.1, 5.5, Remarks 5.2, 5.6, 10.6 and Lemmas 10.3–10.4 give the spherical diagram, subextremal event horizon limits and compactifications. We use the same gauges as 42. Also use [Sbierski](https://www.pure.ed.ac.uk/ws/portalfiles/portal/466600524/UniquenessExtensionsRev2.pdf), Proposition 2.3, opened, for the future boundary graph. The argument below treats the interior connection in a relatively compact graph chart as integrable. This follows in the applications by convexity. No derivatives of the chart metric on the added side are used.

## 52.2 Getting inside

In a future graph chart take a closed positive-volume ball of spatial labels and the timelike verticals from a common regular time up to first exit, beyond the initial slice. Use proper time and unit tangent $T$. They have finite lengths. Almost all have finite integrated spacelike acceleration $|A|$, $A=\nabla_T T$, by the metric compatibility calculation of 45.1. Each curve is future inextendible in the image.

Suppose such a curve stays outside the open black-hole region. From the two-ended diagram it stays in one exterior, with the horizon allowed. It must run to infinite advanced coordinate $w$ on that end. Indeed both quotient null coordinates are increasing and the retarded one is bounded by the event horizon label in a regular gauge. Any finite upper advanced label cuts out a compact quotient rectangle above the starting point and up to the event horizon, intersected with the future of the initial slice. This follows from the exterior order diagram, using a later finite horizon point as upper corner if needed. Compactness of the sphere then precludes exit. On late advanced levels normalize $w$ by $\kappa=1$ at the event horizon, where
\[
  g=-H\,dU\,dw+r^2\sigma,\quad
  \kappa=-H/(4r_U),\quad F=1-2\varpi/r+e^2/r^2,\quad r_w=\kappa F .
\]
Here $\varpi$ is renormalized mass. The gauge is unbounded toward the future by equivalence in Proposition B.1 with (5.11). The exterior has $r_U<0$, $r_w\ge0$. For example the first sign propagates on each ingoing level back from the initial sign along increasing $U$ by the null constraint, while a negative outgoing derivative would persist and prevent escape to infinity. The horizon signs follow by regularity and strict negativity of the incoming derivative. By the constraint $\partial_U\kappa\le0$. Also $\partial_U\varpi=F r^2\phi_U^2/(2r_U)\le0$ by Luk–Oh (2.8). Therefore $\kappa\ge1$ and $r,\varpi$ are no smaller than their horizon values. The latter tend to $r_+,M$ with $M-e^2/r_+>0$. Hence $r\ge r_*>0$ and $\varpi-e^2/r>0$ throughout the late exterior.

In coordinates $(w,r)$ write the radial metric $-f\,dw^2+h\,dw\,dr$, with $h=4\kappa$, $f=h r_w$ where $r_w$ on the right is the old derivative. Then $h_r\ge0$ and $fh_r-f_r h=-h^2 r_{Uw}/r_U\le0$, since the mixed equation gives $r_{Uw}/r_U=2\kappa(\varpi-e^2/r)/r^2$. Write a dot for $T$ differentiation and $q$ for squared angular speed in the physical sphere metric. Put $Y=h\dot w>0$. Directly
\[
 Y\dot r=-1-q+f\dot w^2,\qquad
 h\ddot w=-(h_w+f_r)\dot w^2+2q/r+h A^w,
\]
by normalization and the $w$ Christoffels (the inverse mixed coefficient is $2/h$). Hence
\[
 \dot Y=-h_r(1+q)/h+(fh_r-f_rh)\dot w^2/h+2q/r+hA^w
            \le 2q/r+Y|A|.
\]
The last estimate uses that the spatial projection relative to $T$ of the null covector $dw$ has norm $\dot w$. 

This inequality suffices for geodesics. For general accelerated curves the angular term need not be bounded just from integrable acceleration if $r$ is unbounded. We now reduce to a geodesic before applying it.

In the original graph chart take a future exiting timelike **geodesic** by the elementary first-exit averaging argument in [47.2](ROUND4_KERR.md), first two paragraphs after its input discussion. Only local integrability is needed. To be explicit, integrate the connection norm in boxes of radius $C l$ centered on the graph and average over a smaller base ball. Each point occurs for at most $C' l^3$ measure of centers, and the boxes lie in a shrinking neighborhood of the graph. Thus some boxes have integral $o(l^3)$. From time $l$ below the selected graph point launch a ball of radius $cl$ of initial positions and slopes of size at most $c$ for small fixed $c$. Their canonical position and momentum volume is at least $c' l^3$ by uniform timelikeness and bounded metric and inverse in a near-Minkowski chart. The Jacobian in slopes is the spatial metric plus the spatial unit momentum outer product divided together by the timelike normalization. Stop at exit, slope $2c$ or time $l$ above the center. Up to stopping, displacements from the center are at most $5cl$ spatially. Choose $5c\,\mathrm{Lip}(f_{\rm graph})<1/2$. An unstopped path cannot reach the upper time below the graph. At each intermediate time the geodesic flow preserves spatial position-momentum volume by restricting the canonical symplectic form to the unit mass shell and then to the transverse slices. Equivalently solve the shell equation for the time covector, whose negative is the time-dependent Hamiltonian in chart time. Canonical Hamilton equations have zero phase-space divergence by equality of mixed partial derivatives. Momentum stays bounded before stop, and at any fixed time positions and momenta determine the earlier state uniquely. Thus the integral over starting states of the time-integrated norm of the connection up to stopping is $o(l^3)$ by Fubini. The slope derivative is bounded by $C|\Gamma|$ by the geodesic equation in chart time. Some arcs therefore cannot reach the slope stop. A finite interruption below the graph is impossible by smooth continuation there. This gives a future geodesic exiting with bounded chart velocity and finite proper length.

For this geodesic $A=0$ and the rotation momenta are constant, so $q=\sum J_i^2/r^2$ stays bounded in the late exterior. The displayed inequality bounds $Y$ above in finite proper time, and $h\ge4$ then bounds $\dot w$, contradicting $w\to\infty$. Hence the geodesic enters the open black hole. Only this geodesic needs the exterior calculation. Take a chart point on it after entry and start a small ball of verticals at that chart time in the open black hole. By the future-set property they stay there until exit. Almost all have finite integrated acceleration as required.


## 52.3 The corner

In the open black hole both future quotient labels are increasing. Their limits must be on its future boundary, since a compact interior endpoint neighborhood times the sphere would prevent exit. Use $U,V$ now for the two labels compactified at their respective horizons with upper values one. Near the corner write $-a\,dU\,dV$ for the radial metric. There $a,r$ are bounded above and away from zero and
\[
 \int^{1}\sup_V(|\partial_U\log a|+|\partial_U\log r|)\,dU <\infty.
\]
Here are details of the cited application. Choose the past sides as interior null segments at fixed labels, each tending to a point of an open Cauchy face. Each side has finite integral of absolute derivatives of $r,\phi,\log a$ in its own varying coordinate by the one-face estimates of Luk–Oh Section 10, (10.4)–(10.7). Changing the other coordinate multiplies $a$ there by a constant. One may choose the sides sufficiently late that $r<|e|$ throughout, by taking a fixed early horizon ray with limiting radius near $r_-<|e|$ by Theorem 5.1 and propagating $r_U<0$ along late $V$ levels by the constraint as in the proof of Theorem 5.5. The assumed lower bound and these upper bounds give (10.1). Lemma 10.3 applied on finite rectangles with these same side bounds and exhaustion gives the integrable envelopes in both directions, as in Remark 10.6. Integrating the two log-lapse bounds from a regular point gives the two-sided bounds on $a$.

For a vertical approaching the corner, $q$ is bounded linewise by the rotation estimate since $r$ has both bounds. Put $b=-g(\partial_U,T)=a\dot V/2$. Then $2b\dot U=1+q$. The warped product formula gives
$\nabla_T\partial_U=(\partial_U\log a)\dot U\,\partial_U+(\partial_U\log r)T_{\rm ang}$.
Differentiating $b$ thus bounds $|(\log b)^{\cdot}|$ by twice the tangential envelope times $\dot U$ plus $|A|$, using $q/b\le2\dot U$ and the null projection inequality. Hence $b$ is bounded above and below linewise, so both speeds are bounded. If a positive measure family tends to the corner, select a positive measure subset with common speed bound and common terminal chart thickness by countable exhaustion. The last $\epsilon$ in chart time has physical volume at least $c\epsilon$ by nondegeneracy. But it lies within $C\epsilon$ of both limiting coordinates and has volume at most $C'\epsilon^2$ by bounded reference density and finite sphere volume. This contradiction leaves a positive-measure subfamily approaching one open face.

## 52.4 Open face

Use a countable exhaustion by compact interior label intervals and regular starting times, selecting positive measure with terminal portions on a common strip. All such selections are measurable by taking limits and suprema of the continuous coordinate functions along the pre-exit lines at rational times. In the coordinates of 42 the estimate $-r_V\ge cB_8$ holds there by 41 and the null constraint calculation in 42.3. Also $r_u<0$ as above. On the collar the speed argument of 52.3 gives exactly the bounds used in 43.

For the metric, use the angular identity of [the original local proof, 3.5–3.6](LEMMA_3_HORIZON.md), which derives Li's current directly. For the angular part $Z$ of the unit chart vertical put $W=Z/(1+q)$. It is bounded in chart norm and annihilates $u,V$. The identity is
\[
 \operatorname{div}W=-2T(\log r)/(1+q)^2+O(|\Gamma|).
\]
Take a compact chart cutoff equal to one on the terminal family, a compact $u$ cutoff equal to one on its labels and a nonnegative smooth weight supported compactly in a late open $V$ interval below one. The product times $W$ extends by zero to a compactly supported smooth field below the graph. Indeed the reference factors confine the support to the image of a compact subset of the development, disjoint from the graph, and the chart cutoff keeps it off the other chart boundaries. Only the chart cutoff contributes a derivative. The main term is nonnegative everywhere on the support and on the selected family bounds $c B_8(1-V)T(V)$ below in the sense that it is at least this quantity, after restricting to a common $q$ bound. Integrate the divergence and change time to $V$ on these lines, using a common terminal $V$ interval and bounded chart density above and below. This gives (42.2) and proves the reduction. The positive-radius hypothesis is essential to this particular proof of the endpoint alternatives.

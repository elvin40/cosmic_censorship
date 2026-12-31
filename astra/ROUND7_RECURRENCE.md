# 71.0 Can the same phase volume feed repeated collapse?

**PROVED.** In the smooth spherical massless Einstein–Vlasov problem of [58](ROUND5_PHOTONS.md), a nonvacuum central past cone with exact discrete scale recurrence of the **metric alone** cannot be supported by a gas with a positive angular momentum floor. More generally, on every sufficiently late regular section of such a cone the occupied reduced phase area defined below must be infinite. This result addresses a proposed mechanism for [61](ROUND6_CONCENTRATION.md). It does not exclude general nonrecurrent concentration.

## 71.1 An inverse statement

Consider a smooth spherical metric
\[
 g=-e^{2\mu}dt^2+e^{2\lambda}dr^2+r^2\sigma
\]
on $t_a<t<T$, $0\le r<R(t)$, regular at zero, with $R>0$ an ingoing radial null curve tending to zero at $T$. Assume radial ingoing light rays from interior points reach the regular center before $T$. All arguments only require this last assumption for the points under comparison and the earlier or later points on the inward comparison curves described below. Assume smooth extension across the side at regular times. Along the initial portion of our proof restrict attention to points whose inward **past** radial null segment reaches the center after $t_a$ as well. These include a full late cone. Indeed send an outgoing ray from $0$ after $t_a$. Its positive increasing radius must meet the decreasing side before $T$. The region strictly to its future inside the cone has the asserted property.

In the normal frame $n=e^{-\mu}\partial_t$, $e=e^{-\lambda}\partial_r$, put $E$ equal to energy and $x$ equal to the radial component of the spatial unit direction. Define brightness
\[
              g_f(t,r,x)=\int_0^\infty f(t,r,E,x)E^3\,dE .
\]
Assume smooth rotation invariant collisionless massless distributions with momenta locally supported in compact sets away from zero on regular slabs. The stress on the cone uniquely determines this brightness in the indicated later region.

To prove it subtract two distributions of equal stress. In any radially boosted frame $N=\cosh\eta\, n+\sinh\eta\,e$, $D=\sinh\eta\,n+\cosh\eta\,e$, use the energy and direction in that frame and write $G$ for the brightness difference, $M_j=\int_{-1}^1 x^j G\,dx$. Then $M_0=M_1=M_2=0$ identically as they are stress components up to sign and $2\pi$. For the frame connection write
\[
 a=\langle\nabla_N N,D\rangle,\quad b=\langle\nabla_D N,D\rangle,
 \quad H=N(r)/r,\qquad c=D(r)/r-a .
\]
Along a null ray with tangent divided by its energy the derivative of log energy is $-a x-b x^2-H(1-x^2)$. Indeed differentiate the contraction with $-N$, using $\nabla_V N=H V$ for a unit angular field $V$ by the warped product. The derivative of the radial component of momentum divided by energy before differentiating the denominator is $-a-bx+(1-x^2)D(r)/r$, by contraction with $\nabla D$. Subtracting the denominator contribution gives the direction derivative $(1-x^2)(c+(H-b)x)$. Hence Liouville transport and integration by parts in energy give
\[
 (N+xD)G+(1-x^2)(c+(H-b)x)\partial_xG
          =-4(ax+b x^2+H(1-x^2))G.
\]
At any point where $b=H$, multiply by $x^2$ and integrate. The derivative term in direction gives $-2cM_1+4cM_3$. Since $NM_2=0$, we obtain
\[
                        D(r^4 M_3)=0 .
\]
Crucially the normal derivative of the boost drops out. Only one integral curve at a time needs to satisfy $b=H$.

Fix any finite terminal boost at the point in question and integrate toward zero with $r$ decreasing along $D$. The equations for the curve and its boost are
\[
 \frac{dt}{dr}=e^{\lambda-\mu}\tanh\eta,\qquad
 \frac{d\eta}{dr}=\tanh\eta/r-\mu_r\tanh\eta-e^{\lambda-\mu}\lambda_t .
\]
Indeed the normal-frame connection on $n,e$ has values $e^{-\lambda}\mu_r,e^{-\mu}\lambda_t$, respectively, and boosting adds $d\eta$. The time stays between the two inward radial light segments by scalar ODE comparison, hence in a compact regular region up to zero. The boost cannot diverge since the first term drives its magnitude down in the inward direction and the others are bounded. This gives existence down to every positive radius. Extend the boost locally off the curve as a function of radius alone to use the moment identity. Since brightness remains bounded in bounded frames near the regular center, $r^4M_3$ vanishes there. Thus $M_3=0$ at the original point for **all** boosts.

In terms of unboosted brightness difference $G_0$ and speed $v=\tanh\eta$, this gives
\[
              \int_{-1}^1 G_0(x)\frac{(x-v)^3}{1-vx}\,dx=0 .
\]
Indeed energy multiplies by $\cosh\eta(1-vx)$, direction becomes $(x-v)/(1-vx)$, and solid angle divides by the squared energy multiplier. Dividing the cubic by $1-vx$ for $0<|v|<1$ leaves remainder $(1/v-v)^3$, while the quadratic quotient integrates to zero. Thus the integral against $(1-vx)^{-1}$ vanishes. Expanding around zero gives all polynomial moments zero. Polynomial approximation of the continuous difference shows it vanishes identically. This proves the inverse statement.

## 71.2 The scale obstruction

Keep these hypotheses. Suppose there is a diffeomorphism onto a later cone
\[
 (t,r,\omega)\mapsto(h(t),q r,\omega),\quad 0<q<1,
 \quad h'>0,\ h(t)>t,\ R(h(t))=q R(t),
\]
pulling back the metric to $q^2 g$. This includes a discrete scale symmetry in central proper time. Assume the Einstein equations with the gas as sole source and zero cosmological constant. At corresponding points take the same orthonormal energy and direction. The distribution sampled at the later point is still collisionless when pulled back this way, since the differential transports geodesics and the additional constant factor $1/q$ on tangent vectors preserves affine geodesic transport. Multiplying the sampled distribution by $q^2$ gives the original stress because orthonormal Einstein components scale by $q^{-2}$. By 71.1,
\[
             g_f(h(t),qr,x)=q^{-2}g_f(t,r,x)
\]
on the late cone. No recurrence of the distribution was assumed.

On nonradial orbits put $\ell=r E\sqrt{1-x^2}>0$, the conserved angular momentum length, and $p=e^\lambda Ex/\ell$, the radial canonical momentum divided by $\ell$. The reduced Hamiltonian, divided by $\ell$, is
\[
                 {\cal H}= e^\mu\sqrt{e^{-2\lambda}p^2+r^{-2}}.
\]
This follows by solving the null shell for minus the temporal covector component, with squared spherical covector norm $\ell^2$. Equivalently divide the affine Hamilton equations by the positive time derivative and implicitly differentiate the shell relation. The factor $\ell$ cancels in both reduced equations. The flow in $(r,p)$ therefore preserves $dr\,dp$, by equality of mixed derivatives and the determinant ODE. The quantity
\[
            B=\int f\,\ell^3 d\ell=r^4(1-x^2)^2g_f
\]
at fixed $r,p$ is transported unchanged since all positive $\ell$ follow the same reduced flow. On regular sections $B$ is bounded by compact momentum support and bounded radius. The echo map on sections is $(r,p)\mapsto(qr,p/q)$ since $\lambda$ is preserved. It preserves area and multiplies $B$ by $q^2$.

At any fixed sufficiently late time $t$ take the set $\mathcal O_t$ where $B>0$ inside the cone. The backward flow from $h(t)$ embeds $\mathcal O_{h(t)}$ in $\mathcal O_t$. Indeed nonradial rays cannot touch zero in finite regular time by angular momentum and bounded energy, and cannot enter from outside a contracting light boundary since their radial speed is strictly greater than $-e^{\mu-\lambda}$. Smooth flow exists on the compact regular slab, since energy has bounded logarithmic rate in Cartesian frames. The echo followed by backward flow therefore gives an area-preserving injection $P:\mathcal O_t\to\mathcal O_t$ with
\[
                       B(Pz)=q^2B(z).
\]
If the area is finite the image has full measure. Integrating gives $\int B=q^2\int B$, impossible for nonempty open support. Nonzero stress anywhere on the original cone guarantees positive occupation on arbitrarily late sections by the Einstein scaling, and hence on every earlier section by backward flow. Smoothness and nonnegativity ensure that positive stress cannot be carried by radial directions alone. This proves the infinite-area statement. A positive angular momentum floor contradicts it since on a regular bounded section $|p|\le e^\lambda E/\ell_{\min}$ is bounded.

## 71.3 A weaker exclusion on unrestricted smooth windows

In a cone reaching a fixed initial slice with a regular side, assume the gas vanishes on a neighborhood of the inward radial directions at the intersection sphere, for all initial energies in the compact momentum window. Then the exact recurrence is again impossible for nonzero cone stress. To see this, a radial null trajectory inside a sufficiently late section, followed to the past, meets the initial slice arbitrarily close to that inward radial set, uniformly over the section. For inward photons bracket the initial radius between the side and the initial foot of the inward generator arriving at the center at that section time. These latter feet tend to the side foot. Indeed every strictly inner initial ray reaches zero before $T$ and inward radial order is preserved. For outward photons first follow back to the center. The central crossing times tend uniformly to $T$ since the outward ray from any fixed earlier center time crosses the side before $T$. Continue radially through zero in Cartesian coordinates. These arguments include initial points of the backward flow exactly on the axis and the limiting side by continuity. On one such late closed section the physical matter support is compact. It contains no radial phase point by the initial vanishing neighborhood, so the angular momentum length has a positive minimum on the support there. This contradicts 71.2.

**HEURISTIC limit.** This rules out exact echoes on cones for broad support classes. The argument uses finite area of the *occupied set*, including regions where the density is arbitrarily small. Approximate recurrence of the metric need not preserve this set. If radial directions are populated, the reduced area can be infinite even on a regular slice. Neither persistence on an open ball in 61 nor its impossibility follows.

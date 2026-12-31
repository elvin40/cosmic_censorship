# 101.0 A failed construction of an open obstruction

**PROVED under stated inputs. Comparison only.** On a closed three-manifold I test a smooth vacuum datum with no global spacetime Killing field and with a genuine smooth local exit satisfying both strict margins (94.2) for one marked observer. An explicit constraint perturbation defeats the same observer test. It uses one fixed sign and one row comparison, with every endpoint regular throughout the interval and a vanishing first variation of the relevant holonomy at zero. The example is locally homogeneous. I count no symmetry-class result toward unrestricted censorship.

## 101.1 Geometry of the candidate

Take the unit three-torus in variables $x,y,z$ modulo the involutions
\[
 a=(x+1/2,-y,-z),\qquad b=(-x,y+1/2,-z+1/2).
\]
They commute modulo periods, preserve orientation and act freely as a group since $ab$ translates $z$ by half a period. On the product of the quotient with $t>0$ use future decreasing $t$ and
\[
 g_\epsilon=-dt^2+\sum_i t^{2p_i}dx_i^2,\qquad
 p_x=\epsilon,\quad p_y=(1-\epsilon-\sqrt{1+2\epsilon-3\epsilon^2})/2,
 \quad p_z=1-p_x-p_y.
\]
Use $|\epsilon|$ small. The coefficients descend. In the orthonormal frame $\partial_t,t^{-p_i}\partial_i$ the connection forms are the boosts $\omega^0_i=\omega^i_0=p_i t^{p_i-1}dx_i$ by the torsion-free and metric identities. Differentiating and adding $\omega\wedge\omega$ gives the independent curvature components $R_{0i0i}=-p_i(p_i-1)t^{-2}$ and $R_{ijij}=p_i p_j t^{-2}$ up to overall sign. The equalities $\sum p_i=\sum p_i^2=1$ give vacuum. Each constant time slice is Cauchy since spatial coordinate speeds of causal curves parametrized by $t$ are bounded on closed positive finite slabs, so a finite positive limiting time would give an endpoint. Thus the induced data at $t=1$ give a smooth constraint curve on this closed manifold.

The product is its MGHD. Embed in the MGHD using [77](ROUND8_SETUP.md). A proper inclusion would allow a first exit by a finite timelike geodesic in one time orientation. Indeed one can join an interior point to an exterior point by finitely many timelike geodesic links of either orientation, since each such reachability class is open by local chronological cones. A finite exit requires $t\to0$ or $t\to\infty$ by compactness of finite positive slabs. The second is impossible by the conserved momenta on the lifted unit timelike geodesic,
\[
 |dt/ds|=\sqrt{1+\sum P_i^2 t^{-2p_i}},\qquad P_i=t^{2p_i}\,dx_i/ds,
\]
since the growth exponent at infinity is less than one. For nonzero small $\epsilon$ the curvature contraction $\operatorname{Rm}_{abcd}\operatorname{Rm}^{abcd}$ diverges at zero by the displayed components, all contributing positively.

For $\epsilon=0$, suppose points at $t_n\to0$ converge in the smooth MGHD. Their normal segments from $t=1$ stay in one compact causal region by global hyperbolicity. The frames above are parallel along those normals and remain bounded in an auxiliary norm by the compact-diamond transport estimate of [78.3](ROUND8_CERTIFICATE.md). At $t_n$ follow a full $z$ period in the covering torus, projected into the MGHD. In a chart around the proposed limit the moving frame $E$ obeys
\[
 E'=-\Gamma(t_n E_z)E+ E B_z
\]
with prime the $z$ derivative and $B_z$ the constant unit boost generator. The initial norm is bounded independently of $n$. On a compact inner chart the derivative bound is $C t_n |E|^2+C|E|$. A bootstrap up to twice the initial uniform bound times $e^{C+1}$ therefore bounds $E$ through one period for large $n$. The chart displacement is $O(t_n)$, closing the chart assumption. Transport around a loop of this coordinate length tends to identity by the bounded Christoffels. Yet the frame returns and the parallel holonomy has trace $2+2\cosh 1$. This contradiction proves escape, hence maximality.

At zero the lifted coordinates $(t\cosh z,t\sinh z,x,y)$ are Minkowski coordinates on a cone. Any lifted Killing field is affine with Lorentz-skew linear part by differentiating the Killing equation and permuting indices to obtain vanishing second derivatives. Invariance under the $x,y$ periods kills the corresponding columns and by skewness the corresponding rows. The $z$ period acts by a nontrivial boost and kills the constant translation in the two cone coordinates. The possibilities remaining are linear combinations of $\partial_x,\partial_y,\partial_z$, all killed simultaneously by requiring invariance under $a,b$.

## 101.2 A genuine observer with slack

Choose a small disk in $x,y$ disjoint from its three translates, possible away from the finite fixed set of the projected $ab$. On the full circle above it set $u=t^2$, $w=z-\log t$ modulo one. Then the metric is
\[
                       dx^2+dy^2+du\,dw+u\,dw^2 .
\]
This extends smoothly to negative $u$. Gluing a disk times a small $u$ interval times the circle along its entire positive part is Hausdorff. Indeed convergence in the added cylinder with positive limiting $u$ respects the identification by continuity, and convergence to zero cannot coincide with convergence inside the original product. Thus the open identification graph is closed. The boundary contains null circles.

Take a marked initial point in the disk in the dense observer labels of 78, using coordinate axes for Gram–Schmidt in this patch. These local labels can be included in the countable system. At zero launch the unit timelike geodesic with velocity $-5\partial_t/4-3\partial_z/4$ at $t=1$. It reaches $t=0$ in proper time $1/2$ by the momentum formula with $P_z=-3/4$. It crosses in the cylinder since $du/ds=-2\sqrt{t^2+P_z^2}$ and $dz/dt=|P_z|/(t\sqrt{t^2+P_z^2})$, so $dw/du$ has a smooth finite limit. Transport the original frame along one link of rational duration approaching $1/2$ from below. Its components for parameter one are rational. The transported frame has a regular limit in the extension. The observer from the resulting anchor uses the transported future normal, which is timelike transverse to $u=0$. Its remaining lifetime tends to zero by smooth geodesic dependence and transversality.

By the coordinate necessity estimate of [87.2](ROUND8_LINEAR.md), a common finite integer tolerance $K_0$ works for all these sufficiently late anchors on some common small length budget. Indeed the frames converge, the extension connection is bounded in a fixed chart, and short paths in transported length stay inside that chart by the parallel transport equation. Take $K=2K_0$, positive rational $L<10^{-10}/K$ with $2L$ inside this common budget and fix a rational link so late that the observer lifetime is below $L/1000$. This realizes (94.2) with $\eta=1/4$ at this one datum.

## 101.3 The failure on every surrounding open set

Retain this anchor along the constraint curve. The link remains regular for all sufficiently small parameters. All velocities involved stay in the $t,z$ plane. The observer remaining lifetime varies continuously by integrating the reciprocal time speed above from zero to the anchor time, using dominated convergence and the continuous momenta. Thus it remains short. Fix any sufficiently small final $e>0$, write $p=p_z(\epsilon)$ and $\alpha=1-p_z(e)>0$. Uniformly for $0\le\epsilon\le e$ we have $0<p\le1$.

Follow the observer to a small time $r$ below all anchor times. Append a loop by continuing the observer to $r/2$, shifting $z$ by $\beta=r^\alpha$, reversing the translated observer arc and undoing the shift at $r$. All these paths and endpoints persist throughout the parameter interval. They may be identified by the same labels. In the disk choose a smooth increasing time reparametrization equal to identity near and below $r$ taking the original anchor time to the new one, by a small translation with cutoff. Translate $z$ by the difference of observer $z$ values at corresponding times. This identifies both observer arcs and the shifted copies, including all meetings. These identifications are only required on a regular neighborhood of the finite paths.

The integrated connection along the observer sides cancels since it is a single commuting boost independent of $z$. The holonomy in the transported observer frame is a boost of absolute rapidity
\[
             \theta=p(2^{1-p}-1)r^{p-1}\beta .
\]
The sign is fixed up to frame convention. Indeed the observer frame itself differs from the adapted future frame only by a boost in the same plane. At zero $\theta=0$ and its derivative is zero since $p_z'(0)=0$. At $\epsilon=e$ the rapidity is a strictly positive constant independent of $r$.

The appended transported length $h$ is at most $C(r+\beta)$ uniformly in the interval. The observer arc costs at most $r$ by proper time. Its parallel frame relative to the adapted frame, and the inverse, have norms bounded by $C r^{-p}$ on this arc by the time speed formula and bounded momenta. A shift costs at most $C\beta$ since its adapted speed per unit $z$ is $t^p$ and the integrated connection on either shift is bounded by $2p r^{p-1}\beta\le 2$ using $p_z(\epsilon)\ge p_z(e)$, which follows from the displayed exponents for small positive parameters. On the reversed translated arc the frame differs from the translated parallel frame by a constant bounded boost from the first shift, so that arc costs at most $Cr$. This proves the estimate including the final shift. The total budget stays below $L$ for small $r$.

At the common endpoint let the time row for the observer prefix be $w$. Direct comparison with the anchor gives $|w_0-1|,|w_z|\le KL$. Meeting substitution as in [89.1](ROUND9_GAIN.md) makes the appended row $wH$ for the boost $H$. The single extension comparison in the $z$ component requires
\[
 K h\ \ge\ |(wH-w)_z|
       \ \ge\ (1-KL)\sinh\theta-KL(\cosh\theta-1).
\]
This is the signed test selecting that row with the sign of $H_{0z}$ and paying the direct prefix uncertainty in the two components. At the final parameter the right side is fixed positive since $\cosh\theta-1\le\sinh\theta$ and $2KL<1$. The left side tends to zero. Thus a sufficiently small fixed $r$ gives a strict violation with the same comparison over the whole interval. By 87.6 this yields (87.2). Taking $e$ arbitrarily small disproves stability of this marked obstruction.

**HEURISTIC limit.** This perturbation changes the Kasner exponents on the whole slice. It supplies no localized perturbation at general data. The exact small-parameter gain here comes from a power of $r$ with varying exponent, invisible at first order in the initial holonomy. The example shows why lack of a global Killing field and strict slack alone are poor evidence for a stable counterexample.

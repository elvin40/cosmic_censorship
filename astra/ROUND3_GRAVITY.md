# 1.0 Gravitational perturbations preserving the sharp annulus

**PROVED conditional result.** We give an exact construction at the level of constraints, with an open dense symmetry-breaking conclusion in a space of gravitational changes. Global future causal geodesic completeness uses a dispersive stability input spelled out below.

## 1.1 Statement and hypotheses

Consider smooth four-dimensional Einstein gravity with $\operatorname{Ric}=2d\phi\otimes d\phi$ and real massless scalar, zero cosmological constant. Use the spherical reflected solutions of [Section 11](LEMMA_11_SHARP_GLOBAL.md) for large finite $T$, with the optional modification of 1.2. Write $u=-x,\ v=y$ on their exterior quadrant. Denote the compact portion of the original outgoing cone $u=-e^T$ from its regular vertex to $v=d_0$ by $C_T$.

Use these stability hypotheses for the global part.

* The background admits smooth double-null coordinates $U(u),V(v)$ increasing onto $\mathbb R$, equal as functions on the center, with common zero at the original central event $u=v=0$. In $t=(V+U)/2,\ R=(V-U)/2$ and spatial coordinates $R\omega$, $\omega$ a unit direction, its future $t\ge0$ satisfies Definition 3.1 of Luk and Oh below, for some $N\ge11$ and $0<\gamma\le1/8$. We call this the dispersive hypothesis.
* Use the compact perturbation consequence of the Luk–Oh stability theorem. Smooth constraint data on the initial slice of a dispersive background, unchanged outside a fixed compact set and sufficiently close with all derivatives there up to order $N+2$, have a future causally geodesically complete development in the common generalized wave gauge. Smallness is relative to the fixed background, with no uniformity in $T$.

Then there is a smooth spherical spacelike Cauchy slice to the past of $C_T$ on which the following hold.

1. There is an infinite-dimensional family of compactly supported smooth constraint changes in a shell. The spatial metric, scalar value, and trace of the second fundamental form stay fixed. The trace-free change is a gravitational tensor, and the normal scalar derivative changes only at quadratic order. The constraints and symmetry-breaking conclusion require no stability hypothesis.
2. For a relatively open dense set in a small open ball of these changes, a Weyl pseudoscalar is nonzero somewhere. The exceptional parameters meet every line parallel to one fixed direction in the ball at most once. The spacetimes with this nonzero pseudoscalar have no spherical symmetry, even in a different slicing.
3. With the stated stability inputs, all the small changes have future causally geodesically complete developments. An open neighborhood of the tested cone $C_T$ remains exactly spherical and unchanged. Selecting symmetry-breaking parameters for each $T\to\infty$ gives smooth, nonspherical, future complete examples retaining the same round spheres and limit
\[
             \frac{m_2-m_1}{d\log(r_2/d)}\longrightarrow\frac14 .
\]
Here the mass on the preserved piece is the spherical Hawking mass and $d=r_2-r_1$. The gravitational changes are outside the causal past of this piece. This proves no general upper bound without symmetry and no conformal regularity assertion at null infinity for the perturbed metrics.

## 1.2 External input and spherical data

**CITED.** [Luk and Oh, Global nonlinear stability of large dispersive solutions to the Einstein equations](https://arxiv.org/pdf/2108.13379), opened, Definitions 3.1 and 3.5, Proposition 4.2, Theorems 3.6 and 5.2, Remark 5.5. The conclusion used here is future causal geodesic completeness and global evolution in the generalized wave gauge. For the compact changes the mass correction $h_S$ is zero. The induced metric is unchanged. Set the initial lapse and shift equal to the background. The initial coordinate derivative of the scalar changes by lapse times the change of normal derivative. The spatial metric time derivative changes by the second fundamental form change times a smooth factor. The gauge equations determine the remaining initial time derivatives algebraically as in Proposition 4.2. All differences are small with the required derivatives on a fixed compact set and vanish off it. We specify the compact perturbation consequence explicitly as an input because (3.7) compares to $\partial_t\phi_B$ while the geometric data preceding Definition 3.2 use the unit normal derivative. Also the last decay condition in the wave version, Theorem 5.2, is printed for $\widehat\phi$. Here we use stability about a fixed background in the sense of Theorem 3.6, with the scalar **differences** in the common gauge. No improved falloff of the unperturbed Cauchy scalar beyond the dispersive hypothesis is inferred.

**CITED.** [Kilgore, Global Non-Linearly Stable Large-Data Solutions to the Einstein Scalar Field System](https://arxiv.org/pdf/2108.13377), opened, Definitions 2.5–2.6, Theorems 3.1 and 3.3, Sections 2.3–2.4 and 6.1–6.3. This supplies a route to the dispersive hypothesis, with two convention issues. Definition 2.5 describes tangential $\partial_u(r\phi)$ data on the incoming cone but its display (2.5) prints $\partial_v$ derivatives there. We check the tangential reading. We normalize the null sums and differences with factors $1/2$ corresponding to $g=-\Omega^2dU\,dV+r^2d\omega^2$ and the metric formula in the proof of Proposition 6.6. We leave the dispersive hypothesis explicit, without claiming to have verified a theorem with the literal transverse derivatives in (2.5).

**PROVED checks.** If a zero value of the scalar at the original central event is desired, modify $b_T$ in 11.3 by a smooth negative bump strictly beyond $T+2$, with integral $-\int b_T$. A fixed smooth compactly supported unit-integral shape rescaled in logarithmic radius to width $T^2$ has resulting amplitude $O(T^{-3/2})$ and even smaller first derivative. Then $f$ vanishes near zero and for large argument, and its scale derivative bounds are unchanged in order. In the region used in 11.4 both cone profiles differ from the old profiles by the same constant. The metric, scalar derivatives and mass there are unchanged by scalar shift invariance and the rectangle and triangle constructions. Sections 7–10 still apply.

The initial rays of the reflected solution are smooth. In gauge (G1) take the labels $1+2u,1+2v$ so the initial radius derivative is $1/2$ and the central event has label 1. The outgoing initial data are compactly supported. On every fixed incoming cone at large finite original $v$, $\partial_u^{j+1}(r\phi)=O((1+|u|)^{-2-j})$ as $u\to-\infty$ by the smoothness in $1/|u|$ from reflection of Section 9.4. This verifies the tangential decay in Definition 2.5 at order 2 for all differentiability indices. If one normalizes the incoming data by radius as in (G3), then $r=|u|+$ a smooth function of $1/|u|$ there, so the same bounds follow by smooth inversion at infinity. Compatibility holds because the entire spherical solution exists.

For local scattering in Definition 2.6 use Theorem 10 and the original gauge of 7.4. There
\[
 |(\log\lambda)_{uv}|\le C|\nu|\epsilon^2/v^2,\qquad
 \int_0^u|\nu(t,v)|dt\le v .
\]
Since $(\log\lambda)_v=0$ on $u=0$, one gets $|(\log\lambda)_v|\le C\epsilon^2/v$. Also $|h_v|\le2\epsilon/v$ and $h$ is bounded on $v\ge1$ by integrating $h_u=-\nu B D$ on a fixed incoming ray, using $|BD|\le C\epsilon^3/v$, the same $\nu$ integral and bounded initial $h$. Hence $(r\phi)_{vv}=(\lambda h)_v=O_f(1/v)$. Each fixed-radius part $r\le r_0$ of an outgoing cone has coordinate length at most $2r_0$ by 7.4. Both local scattering integrals tend to zero. The affine rescaling to (G1) preserves this conclusion.

The global labels of (G2) have derivative proportional to $-\lim_{v\to\infty}\nu(u,v)$, smooth on compact intervals by 9.4 and bounded below by a positive constant by 7–10. They therefore extend over the whole real line. These are the checks leading to Kilgore's Theorem 3.3 under the conventions above.

## 1.3 Locating a scalar level shell

**PROVED.** On the last sphere of $C_T$ let $p=r\phi_x/a$, $q=r\phi_y/b$, $a=r_x$, $b=r_y$, $F=1-2m/r$. From 11.4, $a=1+o(1)$ by the integral bound $|\log a|\le 2d_0 K(T)/e^T$ there, $b=\kappa F=K(T)(1+o(1))$ and
\[
       p=-\zeta/a=-(1+o(1))/\sqrt{2T},\qquad
       q=\theta/b=(1+o(1))\sqrt{T/2}.
\]
Consequently $r^2 g^{-1}(d\phi,d\phi)=Fpq\to-1/2$. In an angular orthonormal frame the Weyl component is
\[
        C_{2323}=\frac{1-F}{r^2}+\frac{\mathrm{Scal}}6
                =\frac{\mu+Fpq/3}{r^2}.
\]
Indeed the angular sectional curvature is $(1-|\nabla r|^2)/r^2$ by the warped metric Christoffels, angular Ricci vanishes and $\mathrm{Scal}=2g^{-1}(d\phi,d\phi)$. Since $\mu=o(1)$ this Weyl component is nonzero. By continuity we can select a point with $x>e^T,\ y>d_0$ arbitrarily near this sphere and an open region there with the strict inequalities, timelike scalar gradient and nonzero Weyl component. The level of the scalar through the point is a smooth spherical spacelike hypersurface locally. Take a small closed shell on it in this region. Its normal scalar derivative $\psi$ is bounded away from zero.

Extend the shell to a smooth spherical spacelike Cauchy graph. In the $U,V$ plane it is locally strictly decreasing $V=V(U)$. We may choose the center label $U_c=V_c$ strictly between the largest $U$ on the shell and $U(-e^T)$. Connect the inner edge to this center decreasing strictly, with slope $-1$ near the center. This is possible since the shell has positive $V$ and $U_c<0$. On the outside connect to $V=-U$ for large negative $U$. Here again the required value at that outer endpoint can be made arbitrarily large. On either connector prescribe a smooth positive negative-slope magnitude, equal to the given ones on very short collars, tiny on the rest, then increase its integral to the required height by an interior nonnegative bump. In the coordinates of 1.1 this gives $t=J(R)$ with compact support, constant near zero and $|J'|<1$. Without the dispersive hypothesis the same construction uses the original $u,v$. The graph is Cauchy since causal coordinate speeds satisfy $|dR/dt|\le1$ in these null-sum coordinates and the slices of constant time are Cauchy by the argument of 9.3. The entire cone $C_T$ is to the future of the graph since its vertex is later on the axis.

Under the dispersive hypothesis replace old time by $t_{\rm old}=t_{\rm new}+\xi(t_{\rm new})J(R)$ with $\xi=1$ near zero, zero at large positive time, and $|\xi'|\sup|J|<1/2$. This puts the new graph at time zero and leaves the chart unchanged off a compact spacetime set in the future. Every slice remains spacelike as $|\xi J'|<1$ for $0\le\xi\le1$. Thus all bounds in Definition 3.1 persist with enlarged constants by smoothness on that compact set, positivity of the induced spatial metric and timelikeness of the time gradient.

## 1.4 Solving the constraints exactly

**PROVED.** On the shell use proper radial distance $s$, so $\widehat g=ds^2+\rho(s)^2\sigma$ with $\sigma$ the unit sphere metric. Write $D$ for its unit sphere connection. Take a real spherical harmonic $Y$ of degree $\ell\ge2$, $X=*dY$ and $S_{AB}=D_{(A}X_{B)}$, with the factor $1/2$ in symmetrization. Thus $D^A X_A=0$, $\operatorname{tr}S=0$ and $D^A S_{AB}=-c X_B$ where $c=(\ell(\ell+1)-2)/2$. This follows by commuting covariant derivatives using unit sphere Ricci equal to $\sigma$, which gives $D^A D_A X_B=(1-\ell(\ell+1))X_B$ and $D^A D_B X_A=X_B$.

Use arbitrary real smooth $f$ supported in a fixed closed subinterval strictly inside the shell, with nonempty interior. Define a symmetric tensor $A$ there and extend by zero:
\[
 A_{ss}=0,\qquad A_{sB}= f X_B,\qquad
 A_{AB}=\frac{\rho^2}{c}\big(f'+2(\rho'/\rho) f\big)S_{AB}.
\]
It has trace zero. With $\Gamma^s_{AB}=-\rho\rho'\sigma_{AB}$ and $\Gamma^A_{sB}=(\rho'/\rho)\delta^A_B$, the radial divergence is $\rho^{-2}fD^A X_A$ minus $\rho'/\rho$ times the tangential trace, hence zero. The angular divergence is
\[
         (f'+2(\rho'/\rho)f)X_B+\rho^{-2}D^C A_{CB}=0 .
\]
The background second fundamental form $k$ is diagonal in radial and angular directions with isotropic angular block, so $\langle k,A\rangle=0$.

Keep the metric and scalar value, set $\widetilde k=k+A$, and put
\[
 \widetilde\psi=\operatorname{sign}(\psi)
                  \sqrt{\psi^2-|A|^2/2}
\]
on the shell with $\widetilde\psi=\psi$ elsewhere. Smallness and the strict lower bound on $|\psi|$ ensure smoothness. The constraints in the stated normalization are
\[
 R_{\widehat g}+(\operatorname{tr}k)^2-|k|^2
       =2(\psi^2+|d_\Sigma\phi|^2),\qquad
 \operatorname{div}k-d\operatorname{tr}k=2\psi\,d_\Sigma\phi .
\]
The momentum equation is unchanged since $d_\Sigma\phi=0$ throughout the shell. Both sides of the Hamiltonian equation decrease by $|A|^2$. The change in $\psi$ vanishes to second order in $A$. The parameter space uses the smooth topology with the fixed support. Take a small open ball in the $C^{N+3}$ norm inside this space, so the data are small through order $N+2$. All changes are compactly supported. Finite sums of different such tensors also work with the norm of the sum inside the square root.

## 1.5 Generic symmetry breaking

**PROVED.** Write $E_{ij}=C_{i n j n}$, $B_{ij}=\tfrac12\varepsilon_i{}^{ab}C_{ab j n}$ for the electric and magnetic Weyl parts with respect to the unit future normal $n$. The quantity $E:B$ is, up to a nonzero constant and orientation choice, the spacetime Weyl pseudoscalar. Indeed in an orthonormal frame $C_{abjn}=\varepsilon_{ab}{}^kB_{kj}$ and the trace identities give $C_{abcd}=-\varepsilon_{ab}{}^i\varepsilon_{cd}{}^j E_{ij}$. Substitution into $C_{\alpha\beta\gamma\delta}({}^* C)^{\alpha\beta\gamma\delta}$ gives $\pm16 E:B$. In a spherically symmetric spacetime a reflection of the round orbit fixing the point reverses local orientation while preserving the metric, so this pseudoscalar vanishes.

At the background $B=0$ by spherical symmetry, since rotations fixing a radial direction allow only the radial and isotropic tangential diagonal blocks for a symmetric tensor, and a tangential reflection negates the magnetic tensor. Also $E_{ss}\ne0$ by $C_{2323}=-E_{ss}$ in an orthonormal radial frame as above, and $E_{\rm tan}=-E_{ss}/2$. The $ss$ magnetic component comes from the Codazzi equation. In $C_{ABsn}$ all Ricci subtraction terms vanish by orthogonality, so its variation gives
\[
                 \delta B_{ss}=\pm\rho^{-2} f\,\varepsilon_\sigma^{AB}D_A X_B.
\]
The additional term in $\nabla_A A_{Bs}$ proportional to $A_{AB}$ cancels by antisymmetry. The unit sphere curl is $\pm\ell(\ell+1)Y$. Choose a fixed point with $Y\ne0$ at an interior radius of the support interval and a bump direction $f_0$ nonzero there. The derivative of $E:B$ at the point in this direction equals $(E_{ss}-E_{\rm tan})\delta B_{ss}\ne0$. Here we used the unchanged spatial metric and the zero trace of $B$.

The Weyl values depend smoothly on the finite data jets. The spatial Riemann components follow from Gauss, components with one normal from Codazzi, and those with two normals by contracting and using $\mathrm{Ric}=2d\phi\otimes d\phi$. Hence the directional derivative has a fixed strict sign on a sufficiently small ball. The zero set is closed there and intersects each line parallel to $f_0$ at most once by strict monotonicity on the convex ball. Its complement is relatively open dense. This argument detects a genuine spacetime effect, independent of the choice of slicing.


## 1.6 Preserving a full cone segment

**PROVED conditionally on the inputs in 1.1.** Use the new time coordinate of 1.3 and write it as $\tau$. The stated stability input gives the complete developments in a common chart. We verify the exact agreement independently of any uniform stability estimate.

Take $d_0<d_*<\min v$ on the chosen closed support shell. In the background consider $\tau\ge0,\ v\le d_*$. This is compact since $U\le V\le V(d_*)$ and $(V+U)/2\ge-\sup|J|$. Its side $v=d_*$ is an ingoing null hypersurface up to the axis tip. All metric and scalar differences $W$ in the common Cartesian chart have zero initial values and first derivatives on its base by 1.2. On this compact region they satisfy
\[
                    |\Box_{g_B}W|\le C(|W|+|\partial W|).
\]
Indeed the reduced system is diagonal in its wave principal part (Luk and Oh, Proposition 4.1 as used in Section 5, opened). The fixed background gauge source agrees for both solutions because the mass correction vanishes. The difference of the two inverse metrics, bounded by $C|W|$ by the inverse matrix identity, multiplies bounded second derivatives of the smooth perturbed solution. All lower terms are smooth algebraic expressions in metric, inverse metric, scalar and first derivatives with fixed smooth coefficients. The same bound follows by subtraction.

For completeness use the background stress tensor of the component functions
\[
 T_{ab}=\sum_\ell\left(\partial_aW_\ell\partial_bW_\ell
      -\tfrac12(g_B)_{ab}\left(g_B^{-1}(dW_\ell,dW_\ell)+W_\ell^2\right)\right).
\]
Let $N$ be the unit future normal to the $\tau$ slices. In an orthonormal frame with time direction $N$, $T(N,N)$ is half the sum of the squares of the fields and all their frame derivatives. The spatial flux norm is at most this density by $2ab\le a^2+b^2$. Hence $P^a=-T^a{}_b N^b$ is future causal or zero, with nonnegative outward flux across the final slice and $v=d_*$ since $v$ is future nondecreasing. The product rule gives $\nabla^a T_{ab}=\sum_\ell(\Box_{g_B}W_\ell-W_\ell)\partial_bW_\ell$. Thus $|\operatorname{div}P|\le C T(N,N)$, using also the bounded derivatives of $N$ and compact equivalence of the coordinate and frame norms.

Denote the integral of the density on a truncated slice by $E(\tau)$. Integrating the divergence to any time before the tip gives $E(\tau)\le C\int_0^\tau E(z)\,dz$ by bounded lapse, zero initial energy and the flux signs. There is no boundary at the regular axis. Multiplying the integral on the right by $e^{-C\tau}$ gives a nonincreasing nonnegative function starting at zero. Thus $W=0$ throughout by smoothness, including at the tip. The whole segment $C_T$ is strictly inside this region. Section 11.4 now gives the asserted ratio on the unchanged spheres. This proves the conditional statement.

**HEURISTIC scope.** The genericity here concerns symmetry breaking among actual constraints in a small family inside a completeness neighborhood. The argument gives no density of dispersive solutions among collapsing data. In particular an exterior gravitational perturbation which reaches the critical round spheres before the test would require further estimates.

**Search record.** Ten keyword searches for this attack including grouped searches covering arXiv, GitHub, Zenodo, Hexagon, Physics Commons and alphaXiv. In-paper finds and opens are excluded. No priority claim.

# 65.0 Complete infinities on punctured positive scalar curvature manifolds

**PROVED under the cited inputs.** Let $S$ be any closed connected orientable smooth three-manifold admitting a smooth metric of strictly positive scalar curvature. Remove **any nonzero finite number** of distinct points. In dimension $3+1$, vacuum, $\Lambda=0$, there is a nonempty open set, relative to the smooth constraint space with exact far ends of [62](ROUND6_EXTERIOR.md), of complete Cauchy data whose maximal globally hyperbolic developments have all future null infinities complete, contain future trapped surfaces and are future null geodesically incomplete. This includes $\mathbb R^3$ by using the round three-sphere with one puncture. Examples have no nontrivial one-parameter group of spatial isometries and have a nonspherical vacuum region outside each throat. No assertion is made that the initial data lack outer trapped surfaces.

**CITED, opened.** Use the inputs of 62.1–2 including the initial-layer formulation of Klainerman and Szeftel, and [Anderson, Corvino and Pasqualotto](https://arxiv.org/pdf/2301.08238), Theorem 1.1 and Proposition 2.1 as there. Use [Dyatlov, MIT 18.155 notes](https://math.mit.edu/~dyatlov/18.155/155-notes.pdf), Theorem 15.2 for smooth elliptic regularity. No priority claim for using a conformal Laplacian near its first zero.

## 65.1 A path with fixed flat balls

Write $L_g=-8\Delta_g+\mathrm{Scal}_g$ with $\Delta=\operatorname{div}\nabla$ and use
\[
 E_g(f)=\int_S(8|df|_g^2+\mathrm{Scal}_g f^2)\,dV_g .
\]
Bounded sequences in $H^1$ have weakly converging subsequences by Hilbert space weak compactness and converge strongly in $L^2$ after extraction. For the latter assertion localize with a finite smooth partition in coordinate cubes, extend by zero and periodize on larger cubes. Fourier modes above frequency $K$ have total squared $L^2$ norm bounded by $C/K^2$ by Parseval, and the finitely many low modes are precompact.

Start with a positive scalar curvature metric. In disjoint normal balls of radius $2d$ about the marked points replace it by the Euclidean metric inside radius $d$, interpolating by a fixed rescaled smooth cutoff. The change and its first two coordinate derivatives are $O(d^2),O(d),O(1)$ by the normal expansion. Thus curvature remains bounded uniformly. For small enough $d$ the form is still coercive on $H^1$. Otherwise a sequence of unit $H^1$ functions could lose a fixed part of the original positive coercivity. The gradient coefficient changes uniformly by $O(d^2)$, and the $L^2$ mass on shrinking balls tends to zero along every such sequence by the compactness just proved, a contradiction.

On another coordinate cube construct a metric equal on a smaller box to
\[
        dx^2+e^{2a(x)}dy^2+e^{-2a(x)}dz^2,\qquad a(x)=\sin(Kx),
\]
by convex interpolation outside the box. The volume density there is one and scalar curvature is $-2(a')^2$. Indeed the mixed sectional curvatures with the $x$ axis are $-a''-(a')^2,a''-(a')^2$, from negative second derivatives of scale factors divided by themselves, and the fibre sectional curvature is $(a')^2$ from the negative product of logarithmic derivatives. A fixed nonzero smooth test supported inside has bounded gradient energy independently of $K$ but its potential integral tends to minus infinity by $\cos^2(Kx)=(1+\cos(2Kx))/2$ and integration by parts. Take $K$ large. Join by a straight segment of metrics preserving the flat balls.

The bottom Rayleigh quotient is continuous. Coefficients vary uniformly, with uniform ellipticity, and unit $L^2$ near-minimizers have uniformly bounded $H^1$ by a fixed smooth test and the potential lower bound. Compare their quotients at nearby parameters in both directions. Take $g_j$ approaching the first zero $g_*$ from the positive side. A minimum at zero is attained by compactness and weak lower semicontinuity. Taking absolute value preserves energy. Variation gives $L_*\psi=0$, so the nonnegative normalized minimizer $\psi$ is smooth by the cited theorem.

A nonnegative solution of $L_g f=0$ on a connected region positive somewhere is strictly positive. Otherwise choose a small geodesic ball centered at a positive point with radius its distance to the zero set, touching the latter inside the region within normal radius. On its outer half annulus use $\Delta_g-C$ with $C>1+\sup|\mathrm{Scal}|/8$ there. Its value on $f$ is nonpositive. Its value on $b=e^{-A r^2}-e^{-A r_0^2}$ is positive for large $A$, since the $4A^2r^2$ term dominates and $\Delta r^2$ is bounded. On both boundary spheres $f\ge\epsilon b$ for small positive $\epsilon$, so also inside by testing at a negative interior minimum. This contradicts zero gradient at the touching point. Thus $\psi>0$. The kernel is simple since for any smooth kernel element $u$, integrating the equation for $\psi$ against $u^2/\psi$ gives $E_*(u)=8\int\psi^2|d(u/\psi)|^2=0$.

## 65.2 Simultaneous normalized ends

Set $a_i=1/\psi(P_i)$ and $F=\sum_i a_i\chi_i/|x_i|$ in the flat coordinates at the punctures, with smooth disjoint cutoffs one near zero supported in the flat balls. In distributions
\[
 L_j F=32\pi\sum_i a_i\delta_{P_i}-f
\]
for a fixed smooth $f$ supported on the cutoff annuli, by the flux of the Euclidean fundamental solution. Solve $L_j w_j=f$. Positivity of the first quotient controls the $L^2$ norm squared by the energy up to a constant, hence also the gradient using bounded potential. Thus the form defines an equivalent Hilbert norm for each $j$. Riesz representation gives a weak solution and elliptic regularity makes it smooth. The function $G_j=F+w_j$ is positive. Its negative part is supported away from the poles and testing the homogeneous equation with that part gives zero energy. Strictness follows from the ball argument and positivity near the poles.

We have $b_j=\|w_j\|_{L^2(g_*)}\to\infty$. A bounded subsequence would have bounded $H^1$ by the energy identity, giving a limit solving $L_*w=f$. This contradicts $\int f\psi\,dV_* =32\pi\sum_i a_i\psi(P_i)>0$ by testing the distributional formula against $\psi$. Likewise $w_j/b_j$ is bounded in $H^1$, with every strong $L^2$ limit a normalized kernel element. The limit is nonnegative since $G_j>0$ and $F/b_j\to0$ in $L^2$. It is therefore $\psi$. Convergence is smooth on smaller flat balls about the poles since there the functions are harmonic. Convolution with a smooth radial kernel of unit mass supported in a sufficiently small ball reproduces each by spherical means, so derivatives converge by differentiation of the kernel.

The metric $b_j^{-2}G_j^4g_j$ is scalar flat off the poles by $\mathrm{Scal}_{G^4g}=G^{-5}L_gG$, obtained by substituting $2\log G$ into the conformal curvature identity $\mathrm{Scal}_{e^{2u}g}=e^{-2u}(\mathrm{Scal}_g-4\Delta u-2|du|^2)$ in dimension three. Near each pole write $x_i=a_i^2Y/b_j$. The metric becomes
\[
 \left(|Y|^{-1}+a_i w_j(a_i^2Y/b_j)/b_j\right)^4 dY^2 .
\]
On every fixed compact annulus this converges smoothly to $(1+1/|Y|)^4 dY^2$. Inverting to $Z=Y/|Y|^2$ gives the same limiting bridge. The charts $R=|Z|>1/2$ are disjoint for large $j$. The weights make all limiting masses two in one common scaling.

## 65.3 Inserting nonspherical vacuum annuli

Write $g_m=(1+m/(2R))^4 dZ^2$. Use the following two operations on a fixed annulus $a<R<2a$ for scalar-flat metrics sufficiently close to $g_2$. The cited gluing gives an exact inner Schwarzschild collar leaving the outer collar unchanged, by setting $Z=ax$ and dividing the metric by $a^2$ (reference mass $2/a$), then restoring scale. To make an exact outer collar leaving the inner one unchanged, first invert $Z$ in the unit sphere, which fixes $g_2$, apply the first operation on the inverted annulus, then invert back. The resulting exact outer form is $(c+1/R)^4dZ^2$ with $c$ near one. Outside the gluing region continue by this formula and change to label $c^2 Z$ to get $g_{2c}$. Make this coordinate change equal to identity before the exact region by a smooth cutoff, as in 62.3. It is a diffeomorphism by strict radial monotonicity for $c$ sufficiently close to one. The resulting end can be taken exact from $R=2.2a$ in the new label by interpolating on $2a<R<2.1a$ in the old one. All changes can be arbitrarily small in any prescribed finite order by first demanding sufficient input closeness. Every gluing uses smooth data and the smooth corrections described in 62.1.

Apply the outer operation on $1<R<2$ to each bridge in 65.2. Denote the resulting outer mass by $m_i$. Independently prepare an annular metric from
\[
             u^4 dZ^2,\quad u=1+\tfrac14\sum_{\ell=1}^4|Z-p_\ell|^{-1}
\]
with the four points affinely independent, sufficiently near zero. Take the inner operation on $3<R<6$ and the outer one on $12<R<24$. These metrics converge to the reference on the annuli as all poles tend to zero. Extend by exact Schwarzschild inward in the inner collar, using its resulting mass $m'$, and outward as above. The nonempty unmodified annulus $6<R<12$ admits no nonzero spatial Killing field, by the conformal Killing and pole argument of 62.4 applied just on that connected annulus. Moreover choose the poles close to two at each of $\pm d e_1$ with $d>0$ small. Before separating coincident poles the calculation in 62.4 at $(0,8,0)$ with radius eight in place of six gives simple spectrum, which persists for sufficiently small separations. This property is at an exterior point.

For end $i$ multiply the independent annular metric by $\alpha_i^2$, $\alpha_i=m_i/m'$, writing its new coordinates as $\alpha_i Z$. The inner metric is now exactly $g_{m_i}$. Choose all mass errors sufficiently small that $0.99<\alpha_i<1.01$. Join to the core end at radius $2.5$ in the common coordinates. The two metrics agree on an open interval around this radius, since $2.2<2.5<3\alpha_i$. Use the independent metric thereafter. Its far tail is exact before radius 32. These operations leave the original compact portion untouched, are disjoint between ends and preserve scalar flatness. Taking second form zero solves the vacuum constraints. Completeness follows from the finite number of complete ends and compact remainder. A spatial Killing field would vanish on the inserted open annulus, hence globally by Jacobi uniqueness.

All required finite-order closeness tests of 62.2 hold by choosing the errors in this finite sequence of constructions sufficiently small. In particular rescaling by $\alpha_i$ near one preserves arbitrary prescribed closeness on compact subannuli if the original approximation and mass errors were sufficiently small. The exact inner overlaps give this also across the joining spheres. Each end has the required outer trapped separator, and 62.2 now gives the conclusions simultaneously on a relatively open neighborhood of the constructed data. The relative constraint space allows nonzero second forms in the interior and exterior inside the cutoff. Neither spatial symmetry nor an exact intermediate matching interval is required of its members.

**HEURISTIC limits.** This is a black-hole initial data result. It leaves genericity, general asymptotic tails and collapse from a slice without outer trapped surfaces unresolved.

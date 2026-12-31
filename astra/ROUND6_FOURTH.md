# 63.0 Open two-sided continuous strong censorship across the charge transition

**PROVED under cited inputs.** In four spacetime dimensions take $S^1\times S^2$, zero cosmological constant, source-free Maxwell and a neutral real massless scalar. Use the convention
\[
 \mathrm{Ric}_{ab}=2\phi_a\phi_b+2F_{ac}F_b{}^c-\tfrac12g_{ab}F_{cd}F^{cd},
 \quad dF=d{*F}=0,\quad \Box_g\phi=0.
\]
Use the full relative smooth constraint topology invariant under the standard rotations on the second factor. Include both electric and magnetic flux as variables. Every homogeneous Kantowski–Sachs datum with **nonzero normal scalar derivative** has an open neighborhood in this space throughout which the smooth maximal globally hyperbolic development is continuously inextendible in both directions. The union includes arbitrarily large charge as well as neighborhoods crossing zero charge. No restriction to perturbations homogeneous along the circle, fixed area on the initial slice, constant mean curvature or fixed sign of the initial area expansion is imposed. Continuous extension means a smooth isometric embedding onto a proper open set of a connected smooth four-manifold with continuous nondegenerate Lorentzian metric. No symmetry or field equation is imposed across its boundary.

## 63.1 Inputs

**CITED, opened.** [Warren Li, *BKL bounces outside homogeneity*](https://arxiv.org/pdf/2408.12434), Proposition 2.2, Proposition 2.3, Theorems 3.1 and 3.2, Lemma 5.5, (B1)–(B4) closed in §7.1. Use his reduced equations (2.8)–(2.12) with $\kappa=1$, matching the coefficient $Q^2$ there. In our convention $F=Q_e r^{-2}\operatorname{vol}_{base}+Q_m\operatorname{vol}_{S^2}$ for constant flux parameters, using the unit sphere volume. Indeed invariant two-forms have only these two blocks, and closedness of the form and its dual fixes their coefficients. The same conclusion on the initial slice follows from the two divergence constraints. The Maxwell contribution in Ricci equals $-Q^2/r^4$ times the base metric and $+Q^2/r^4$ times the sphere block by orthonormal contraction, where $Q^2=Q_e^2+Q_m^2$. This identifies the reduced parameter independently of conventions for the normalization of the two-form.

**PROVED internal input.** Use [46.1](ROUND4_DIAMOND.md). In dimension four, uniform $C^3$ boxes for a constant rescaling $h=s^{-2}g$ centered in an orthonormal basis and $6\mathrm{Ric}_h(U,U)-\mathrm{Scal}_h\ge c(U^0)^2$ there for every unit timelike $U$ exclude a continuous timelike exit through such an end. The direction of time may be reversed.

## 63.2 Exact homogeneous orbit

Write $x$ for the circle coordinate of period $2\pi$, $\sigma$ for the unit sphere. Take harmonic time $\tau$ and set
\[
 g=-N^2d\tau^2+e^{2A}dx^2+r^2\sigma,\quad
 r=e^{B-A},\qquad N=e^{2B-A},\qquad \phi=q\tau+\phi_0 .
\]
Here $q\ne0$. The field equations reduce to
\[
 A''=-Q^2 e^{2A},\qquad B''=-e^{2B},\qquad
 B'^2+e^{2B}=A'^2+Q^2 e^{2A}+q^2.
\]
Indeed the scalar equation gives constant $\phi'$ because the spatial volume density divided by $N$ is time independent. For a scale factor $e^H$ in proper time, its spatial Ricci coefficient is $\ddot H+(\dot A+2(\dot B-\dot A))\dot H$ plus the intrinsic spatial Ricci coefficient. This follows from $\Gamma^0_{ij}=\dot H g_{ij}$ and $\Gamma^i_{0j}=\dot H\delta^i_j$ on each block in proper time. The derivative part is $H''/N^2$ here. The circle gives the $A$ equation and the sphere gives $(B-A)''+e^{2B}=Q^2e^{2A}$. The Hamiltonian constraint from spatial curvature $2/r^2$ and principal rates $A'/N,(B'-A')/N,(B'-A')/N$ gives the third identity. It fixes the remaining temporal field equation since the spatial Ricci equations hold, and the mixed equations vanish. These variables realize every homogeneous datum in the statement by taking initial sizes and principal rates, $q=N\partial_n\phi$ with $n$ the future unit normal, and the two fluxes.

Put $v^2=A'^2+Q^2 e^{2A}$, $u=\sqrt{v^2+q^2}>v\ge0$. Direct differentiation gives
\[
 e^B=u\,\mathrm{sech}(u(\tau-\tau_b)),\qquad
 e^A=\frac{v}{|Q|}\mathrm{sech}(v(\tau-\tau_a))\quad (Q\ne0).
\]
For $Q=0$, $A=a\tau+A_0$, $|a|=v$. The shifts in the hyperbolic formulas fit every initial derivative by the range of tanh and then every size by the energy identities. At either infinite time end $r\to0$, and $D=B'-A'$ has a nonzero limit with absolute value at least $u-v$. Thus each tail has its own areal coordinate $r$ decreasing toward its singular end.

## 63.3 Entry into two stable regions

Use separate gauges $g=-e^{2\mu}dr^2+e^{2\lambda}dx^2+r^2\sigma$ on those tails. The homogeneous formulas give
\[
 e^\mu=e^B/|D|,\quad \lambda=A,\quad
 e^{\mu-\lambda}=r/|D|,\quad r\partial_r\phi=q/D,\quad
 Q^2 e^{2\mu}/r^2=Q^2e^{2A}/D^2 .
\]
Choose the sign of the scalar for applying Li independently on each end so that $r\partial_r\phi>0$. Its magnitude tends to a positive finite constant. The charge term tends to zero for both charged and uncharged data. Also $e^{2\mu}/r=e^{B+A}/D^2\to0$ and $e^{2(\mu-\lambda)}/r=r/D^2\to0$. Each $f=\mu,\lambda,\phi$ is $O(1+|\log r|)$ with $r\partial_rf=O(1)$ by the formulas.

Choose $\eta$ sufficiently large that the limiting scalar velocities lie strictly between $1/\eta$ and $\eta$. With the derivative order and positive $\gamma$ of Li fixed, choose $\zeta$ sufficiently large. Conditions (3.1)–(3.3) are then strict on both tails for all small enough $r$. Indeed the only nonzero terms in the energy are bounded radial velocities and $r^{2\gamma}f^2$ terms, with a fixed finite number of summands. Now fix $r_0$ on each tail sufficiently small to meet Li's threshold $r_*(\eta,\zeta)$, also taking the initial Cauchy slice strictly between these two sections. Every sufficiently small smooth perturbation on the two sections therefore qualifies, including variations of flux. One must choose the sections before taking the size of the perturbation.

Here is a direct finite-time argument to transfer the strict tests from an arbitrary intermediate Cauchy slice. Use conformal coordinates on the quotient with base $e^{2h}(-dt^2+dx^2)$ and initial time zero. On the initial slice $e^h$ is its circle length density. The normal rates multiplied by $e^h$ give the initial derivatives of $h,r,\phi$, using the positive expansion convention for the second form. Write $L=\partial_t^2-\partial_x^2$. The equations on the cylinder are
\[
 rLr=e^{2h}(Q^2/r^2-1)-r_t^2+r_x^2,\quad
 Lh=-Lr/r-\phi_t^2+\phi_x^2-Q^2e^{2h}/r^4,\quad
 L\phi=-2(r_t\phi_t-r_x\phi_x)/r .
\]
For verification the base Ricci block is $(Lh)\operatorname{diag}(-1,1)-2r^{-1}\nabla^2_{base}r$ and the angular coefficient relative to $\sigma$ is $1+e^{-2h}(rLr+r_t^2-r_x^2)$. These follow by inserting the mixed connection coefficients $\Gamma^i_{aj}=r_a\delta^i_j/r$, $\Gamma^a_{ij}=-r\nabla^a r\,\sigma_{ij}$ and the two factor connections. Taking the base trace and angular equation gives the first two evolution equations. The scalar divergence formula gives the last. The residual Ricci equation tensor has only a trace-free base block $S$, hence equals the Einstein equation residual. Its divergence vanishes by the contracted Bianchi identity and the matter equations. Thus $\nabla^a_{base}(r^2 S_{ab})=0$. In null coordinates the mixed entry vanishes, so $\partial_-(r^2 S_{++})=\partial_+(r^2 S_{--})=0$ by the diagonal null Christoffels. Initial constraints give $S_{tt}=S_{tx}=0$, hence both null components vanish everywhere.

For the homogeneous solution $dt=N e^{-A}d\tau$. Take a compact regular slab extending slightly past both chosen sections. For perturbations the displayed cylinder system is semilinear with smooth source in fields and first derivatives while $r>0$. To see stability directly, transport $\partial_t f\pm\partial_x f$ for each unknown $f$ at speeds $\mp1$ with the stated sources after substituting for $Lr$, and recover $f$ by time integrating the half sum. The half difference equals $\partial_x f$ by differentiating this identity and using transport. On a fixed bounded neighborhood of the background variables away from $r=0$ the sources are Lipschitz, so characteristic integration is a contraction on a short interval in the supremum norm. Differences obey the integral Lipschitz estimate and remain small by Gronwall on the fixed slab by iteration. Differentiating in space gives linear equations in the highest derivatives with lower order sources. Induction by the same integral estimate gives smooth dependence in each fixed finite norm (equivalently apply the estimates first to difference quotients and pass to derivatives). The equations supply all time derivatives.

Both $r=r_0$ sections persist as nearby spacelike graphs by transversality and compactness. Transport the circle labels from each graph along its area gradient for a short collar to get the stated diagonal areal gauge. The metric, scalar and derivatives in the gauge are close in every required fixed order by the smooth ODE for the threading and the implicit function theorem. They satisfy the radial constraints since they come from a solution. Thus Li applies on both sides and uniqueness in Proposition 2.3 identifies the overlaps. Smoothness on regular substrips follows also from the cylinder system locally, or by Li's continuation criterion Lemma 2.4 at each higher order since $\mu$ stays bounded on compact regular substrips.

## 63.4 Uniform geometry even through a charge transition

**CITED, opened.** Apply Li's Theorem 3.1, (3.4), the closed bootstrap bounds (B1)–(B4) in §7.1 and Lemma 5.5 (5.17). For $D_r=r\partial_r$ the following estimates hold on either end, for constants allowed to depend on the solution:
\[
 c\le |D_r\phi|\le C,\qquad
 |D_r f|\le C,\quad e^{2\mu}+e^{2(\mu-\lambda)}\le Cr,\quad
 Q^2e^{2\mu}/r^2\le C,\qquad
 |\partial_x^k f|+|\partial_x^k D_r f|\le C r^{-1/2}\quad(1\le k\le3)
\]
for $f=\phi,\mu,\lambda$.

At $P=(R,x_*,\omega_*)$ define $s=R e^{\mu(P)}$, $\ell=R e^{\mu(P)-\lambda(P)}$. In fixed small boxes set $r=R e^w$, $x=x_*+\ell y$, $\omega=\exp^\sigma_{\omega_*}(e^{\mu(P)}z)$ with an orthonormal basis at the angular center. These are embedded for small $R$ since $\ell=O(R^{3/2})$ and $e^{\mu(P)}=O(R^{1/2})$. With $\sigma_{ij}$ the normal-coordinate coefficients of the unit sphere,
\[
 s^{-2}g=-e^{2w+2(\mu-\mu(P))}dw^2
 +e^{2(\lambda-\lambda(P))}dy^2+e^{2w}\sigma_{ij}(e^{\mu(P)}z)\,dz^i dz^j.
\]
It equals Minkowski at the center. The fields minus their central values and all derivatives through order three with at most one $w$ derivative are bounded by the displayed estimates and integration. To bound the others put $P_1=\phi_w$, $b=r e^{\mu-\lambda}/\ell$, $H=(1-Q^2/r^2)e^{2\mu}$. These coefficients $b,H$ are bounded with first derivatives by the existing bounds and definitions. The scalar equation in (2.12) gives
\[
 \phi_{ww}=b^2(\phi_{yy}+(\mu_y-\lambda_y)\phi_y)+H P_1.
\]
It bounds $\phi_{ww}$ and its $y$ derivative (the $y$ derivative of $H$ is bounded). Then the $w$ derivative of the same formula bounds $\phi_{www}$. The constraints (2.8)–(2.9) give
\[
 2\mu_w=P_1^2+b^2\phi_y^2+1+H,\qquad
 2\lambda_w=P_1^2+b^2\phi_y^2-1-H.
\]
One $w$ derivative bounds the second derivatives, which also bounds the second $w$ and mixed derivatives of $b,H$ by their definitions. One more $w$ or $y$ derivative now bounds the remaining derivatives through order three. Thus the required uniform $C^3$ boxes hold.

The scalar differential at the center has time component of magnitude $\ge c$ and spatial norm $O(R)$ since $\phi_y=\ell\phi_x$. Its contraction with a unit timelike $U$ therefore has magnitude at least $c|U^0|/2$ for small $R$. The scalar curvature in the scaled metric is twice the squared Lorentz norm of this differential, hence negative. The electromagnetic part of Ricci has nonnegative timelike contraction, directly from the block formula in 63.1. Consequently $6\mathrm{Ric}_{s^{-2}g}(U,U)-\mathrm{Scal}_{s^{-2}g}\ge 3c^2(U^0)^2$. This proves the hypotheses of 46 at both ends.

## 63.5 Maximal development

The joined solution has the original slice as a Cauchy surface. In either end $r$ is temporal with compact levels and bounded spatial speeds on compact regular strips. Every causal curve continued toward the middle reaches its joining graph, since an internal limiting time gives a spatial limit and continuation. The middle has the same property in $t$, between two spacelike graphs lying on opposite sides of the initial slice. Each joining graph can be crossed in only one direction by future causal curves by spacelikeness. It follows likewise that every candidate timelike first exit goes toward $r=0$ at one of the two ends. Theorem 46 excludes both. Any connected proper continuous extension would give such an exit. Indeed finite chains of short smooth timelike arcs of either orientation connect all points, since the equivalence classes are open by existence of common nearby timelike future points. Take the first missing point on a chain from inside to outside.

**CITED, opened.** For the global identification use the proof of [Sbierski, *On the Existence of a Maximal Cauchy Development …*, Theorem 2.7](https://arxiv.org/pdf/1309.7591), via Theorems 3.4, 3.6 and 3.13. Its statement is for vacuum. The common-development construction uses geometric local uniqueness and gluing of solutions on isometric overlaps. To explain its applicability here, require isometries to preserve both fields. Agreement extends to corresponding boundary points with all jets by smoothness in the local comparison charts, and ordinary local uniqueness on a spacelike slice extends that agreement to the next common patch. Gluing then identifies the fields as well. The causality and separation parts are unchanged.

Specifically, local geometric uniqueness between smooth developments follows by wave coordinates with common initial labels, initial lapse one and shift zero. The remaining metric velocities are fixed by the wave gauge and the second form. On a contractible patch take $F=dA$ and impose $g^{ab}\partial_a A_b=0$ by solving the linear scalar gauge equation for an added gradient. Initial spatial potential can be fixed the same by exactness of the difference, and initial temporal component set to zero, using the two free scalar gauge data. The Maxwell field fixes the initial spatial potential velocities and the gauge fixes the remaining velocity. The reduced metric and scalar equations have wave principal part and sources depending on at most first derivatives. So does the Maxwell equation for $A_b$, since $g^{ac}\partial_a\partial_b A_c=-(\partial_b g^{ac})\partial_a A_c$ in this gauge. Linear wave Cauchy theory supplies the coordinates and scalar gauge. Subtracting the reduced systems yields a linear wave system with bounded lower terms on smaller regular patches, since second derivatives of the known smooth solution are coefficients. The wave energy estimate with vanishing initial differences gives local agreement. This is the local uniqueness input used in the cited proof. Thus every other smooth globally hyperbolic development has a common enlargement with ours. Continuous inextendibility forces that enlargement to coincide with ours. This proves maximality even against nonsymmetric enlargements.

## 63.6 Scope

**HEURISTIC.** Small scalar data here can approach electrovacuum in the homogeneous family, but there is no radius of stability asserted uniformly as $q\to0$. Even when $Q$ tends to zero with $q$ fixed, final asymptotic velocities need not vary continuously. In fact the formulas in 63.2 give magnitudes $|q|/(u-v)$ at both ends for $Q\ne0$, while for $Q=0$, $|a|>0$, one end has $|q|/(u+v)$ instead. The exclusion uses the positive lower bound along the whole tail. There is no assertion of density throughout spherical data or openness against angular perturbations.

**Search record.** Fourteen keyword queries including arXiv, GitHub, Zenodo, Hexagon, Physics Commons and alphaXiv. No priority claim.

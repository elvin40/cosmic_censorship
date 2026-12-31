# 25.0 A continuous weak Einstein extension through the naked point

**PROVED.** This uses the decaying pulse past of [Section 24](ROUND2_LOG.md) with the reflected exterior. There is no genericity claim.

## 25.1 Statement and extension category

**Theorem 25.** There are asymptotically flat spherical real massless scalar data in $X$ whose determined AC development has incomplete future null infinity, with a continuous nondegenerate Lorentzian metric extension and a continuous scalar extension through the missing center point in a local Cartesian chart. In this chart
\[
 g,\phi\in W^{1,4}_{\rm loc},\qquad
 \mathrm{Ric}(g)=2d\phi\otimes d\phi,\qquad
 \partial_i(\sqrt{|\det g|}\,g^{ij}\partial_j\phi)=0
\]
in distributions. Use the coordinate Ricci formula with distributional derivatives of the Christoffels and ordinary quadratic products. The squared Ricci contraction is essentially unbounded on the original side near the point.

Precisely, an open neighborhood in the extended chart contains the missing point, the nearby original past and exterior, and a future center segment. On the original side the identification is a $C^1$ diffeomorphism onto its open image, using the normalized AC coordinates off the axis and their regular polar Cartesian version at the axis. This is a local statement in this category. It neither requires smooth chart transitions from rough characteristic data nor gives a regular extension in the original center gauge. In particular it does not refute a smooth-data SCC conjecture.

## 25.2 Reflected approximations

Use the finite solutions of 16.2 for the weights of 24.2, with the full exterior and reflection $(x,y)\mapsto(y,x)$ of [Section 8](LEMMA_8_REFLECTION.md). Near the origin the axis is $x+y=0$, and $x,y$ can each have either sign with $x+y\ge0$. The domain determined in the limit by the initial cone has $0<x\le1$ and $y\ge-x$. Use $a=r_x$, $b=r_y$, $p=r\phi_x/a$, $q=r\phi_y/b$, $F=1-\mu$, $B=\mu/(rF)$ as in Section 16. Off the axis
\[
                     g=4ab\,dx\,dy/F+r^2d\omega^2.
\]

Take $\eta=1/16$ in the majorant $A_N$ of 16.2 and $\delta\le1/8$. All integrations there and in 17.2 still satisfy the strict exponent inequalities. For $0<x\le1$ let $A=A_N$ and $D(x)=(1+|\log x|)^{-1/2}$. Then $A(x)\le C D(x)$ and its supremum is uniformly as small as desired for large $m_0$. All constants below are independent of truncation. The estimate in 24.2 for $b_N(1,-z)$ also holds for $b_N(1,z)$. Indeed the oscillation estimate for $C_*$ in 17.2 holds for both signs and comparison starts at $2z$, where both factors are bounded above and away from zero. Thus the uniform integrable majorant of 24.2 for $j_y$ works on both sides, with $z=|y|<\rho/2$, $x\ge\rho>0$. The estimates of 16.3–16.4 through (16.4) used only the majorant properties checked in 24.2. We need no pulse-count lower bound (16.5).

Consequently 16.5–16.8 apply with the following changes. Use this common integrable majorant, and use $K\to0$ from 24.2 instead of scalar discontinuity to exclude a regular center at the terminal label. The top tail bounds used only the uniform small amplitude and vanishing cone profile for arguments larger than 1. Thus the initial mass is finite, the radiation limit exists, all earlier rays escape and the incoming affine lengths are uniformly bounded at large labels. On compact sets away from the origin use the same converging subsequence and reflection also for $x\le0$. On positive-radius sets with $x,y$ nonzero the convergence includes $a,b,p,q,\mu$ in the original variables. This follows on the reversed triangle from 16.6, and on the exterior by 16.7 with $V_N'(y)=2b_N(1,y)$ converging on compact positive $y$ intervals. For the latter assertion integrate $(\log b)_x=aB$ from zero where $b=1$. For $y$ away from zero the integrand is bounded near $x=0$ by $C x^{-\delta}$ by 16.1 and symmetry. Away from $x=0$, $a,\mu,r$ converge uniformly in the original variables by composition with the uniformly converging $V_N$. This proves uniform convergence of $b_N(1,y)$ by splitting the integral. The same identification holds at the reflected points. On the seams only the derivative in the long direction is needed, and it is one there.

## 25.3 Derivatives on the side $x\ge |y|$

In this section all estimates concern the finite solutions. On $-x\le y\le x$ put $d=(x+y)/x$ for $y\le0$ and $d=1$ for $y\ge0$. The estimates already proved imply
\[
 \begin{gathered}
 r\asymp xd,\quad |p|\le C A(x)d,\quad \mu\le C A(x)^2d^2,
 \quad |q|\le C A(x)(x/|y|)^\eta d,\\
 |B|\le C A(x)^2 d/x,\qquad |B_x|\le C A(x)^2/x^2 .
 \end{gathered}                                                     \tag{25.1}
\]
For the $q$ estimate integrate $q_x+aBq=-ap/r$ from $|y|$, using the diagonal bound on the exterior and zero axis value inside. When $x\le2|y|$ this gives the extra factor $d$ on the reversed side. Otherwise integrate $A(w)/w\le A(x)(x/w)^\eta/w$. For $B_x$ use $\mu_x=a(Fp^2-\mu)/r$. Bounds with a power of $|y|^{-1}$ are for $y\ne0$.

Since $\log a=\int_0^y bB\,dy'$ and $b_x=abB$, differentiation gives
\[
       |a-1|\le C A(x)^2,\qquad |a_x|\le C A(x)^2/x .
\]
Indeed $\int b\,|dy'|\le C x$ on these intervals. Write $a_c(x)=a(x,-x)$, so $|a_c'|\le C A(x)^2/x$ since $a_y=abB$ vanishes at the axis. For $y\le0$ integration from the axis gives $|a/a_c-1|\le C A(x)^2 d^2$. For $x/2\le y\le x$ one has in addition $|b-1|\le C A(x)^2$ and $|b_y|\le C A(x)^2/x$. In fact at $(y,y)$ use reflection of the bounds for $a,a_x$. Continue from the diagonal by integrating $(\log b)_x=aB$. Differentiation in $y$ uses the diagonal derivative $b_x+b_y$ there, $a_y=abB$ and $|B_y|\le C A(x)^2/x^2$ on this comparable region from $\mu_y=b(F q^2-\mu)/r$ and (25.1). Reflection gives both bounds on the other half $x\le y\le2x$.

On the comparable region $r=x+y+O(x A(x)^2)$. Indeed on the diagonal $d r(x,x)/dx=2a(x,x)$ and $\int_0^x A(w)^2 dw\le C x A(x)^2$ by power comparison. Integrate $r_x$ or $r_y$ the remaining distance from the diagonal. Second derivatives of $r$ here are bounded by $C A(x)^2/x$ by the pure derivative estimates and $a_y=abB$.


## 25.4 One Cartesian chart

Put $I(x)=\int_0^x a_c(w)dw$ for $x\ge0$. On the side $x>0,\ y\le x/2$ use $T=T_1=r-2I(x)$. On the reflected side $y>0,\ x\le y/2$ use $T=T_2=2I(y)-r$. Between them put
\[
           T=(1-\chi(y/x))T_1+\chi(y/x)T_2
\]
with a fixed smooth cutoff zero below $1/2$ and one above 2. Put $T=0$ at the origin. Use $X=r\omega\in\mathbb R^3$ where $\omega$ is the unit direction. On the overlap $T_i=y-x+O(x A(x)^2)$, their gradients differ from $(-1,1)$ by $O(A(x)^2)$ and second derivatives are $O(A(x)^2/x)$. These bounds carry over to $T$ by the product rule since the first two cutoff derivatives cost $C/x$ and $C/x^2$. Thus the map $(x,y)\mapsto(T,r)$ has a uniformly invertible derivative there for small amplitude.

Fix $h>0$ small. On $x,y\le h$, $x+y\ge0$, each contour $0\le r<h/4$ connects $x=h$ to $y=h$ by strict increase of $r$ in either coordinate. More explicitly at fixed $x$ the lower boundary $y=-x$ has radius zero, and the upper boundary $y=h$ has radius strictly increasing from zero to $r(h,h)\ge h$ as $x$ runs from $-h$ to $h$. On the contour from $x=h$ to $y=h$, $T$ increases strictly. This follows from $dT_1/dx|_r=-2a_c(x)$, $dT_2/dy|_r=2a_c(y)$ and $dT/dx|_r=T_x-T_y a/b\le-1$ on the overlap. End times are $\pm(2I(h)-r)$. Hence every approximation covers the common cylinder $|T|<h/4$, $|X|<h/4$ exactly once, identifying all angular labels at zero radius.

The same is true in the limit. In fact $r,T$ converge uniformly on the small triangle. Away from the origin this follows from 25.2 and integration of the uniformly bounded $a_c$. At the origin use $r+|T|\le C\max(x,y)$ uniformly. Strict radial monotonicity persists since $a,b$ are bounded below by positive constants by 16.1 and reflection. Strict time monotonicity along the contours follows on the two sides from the formulas with $I$ increasing, and in the overlap from the derivative bound. Thus inverse base labels converge at each point by compactness and uniqueness.

On the original side $x>0$ off the axis these coordinates are $C^1$ in normalized labels, including the seam where $T=T_1$ and $r_v>0$ in those labels. At the original regular axis use $t=(u+v)/2$, $R=(v-u)/2$ and spatial coordinates $R\omega$. There $r_t=0$, $r_R=2r_v>0$, $r/R\to r_R$. Also $x_R=r_v/a_c$ and $x_t=-r_v/a_c$, by $r_u=-r_v$ and $x=x(u)$. Thus $T_R=0$ and $T_t=2r_v$ at the axis. These derivative limits give a $C^1$ coordinate change with invertible differential in Cartesian variables, since the radial and tangential spatial derivatives of $r\omega$ have the same limit. The terminal point itself is outside the original side.

## 25.5 Metric estimates

On the first side use $dy=(dr-a dx)/b$. With $D_1=a/a_c$ the base metric becomes
\[
 \frac{4a}{F}dx\,dr-\frac{4a^2}{F}dx^2
 = F^{-1}\left[-D_1^2dT^2+2(D_1^2-D_1)dT\,dr
                         +(2D_1-D_1^2)dr^2\right].
\]
Thus the transverse derivative $b$ has disappeared. Add $r^2d\omega^2$. In Cartesian variables the deviation from Minkowski has size $O(A(x)^2d^2)$ by 25.3. On the second side use reflection with $T$ reversed. On the overlap the derivative estimates for $T,r,a,b$ and $\mu$ give deviation $O(A(x)^2)$ and first derivatives $O(A(x)^2/x)$ in base coordinates. Indeed the inverse Jacobian is bounded, its derivatives are bounded by a constant times the second derivatives of $T,r$, and first derivatives of $F$ are bounded by the mass equations. These estimates also hold in Cartesian coordinates since $r\asymp x$ in the overlap and angular differentiation of the unit radial vector costs $C/r$.

On the first side, in $(x,r)$ coordinates the radial derivative is $b^{-1}\partial_y$ and the derivative at fixed $r$ is $\partial_x-(a/b)\partial_y$. Apply these to $D_1,F,\phi$ using (25.1), $a_y=abB$, $\mu_y=b(Fq^2-\mu)/r$, $\mu_x=a(Fp^2-\mu)/r$, $\phi_x=ap/r$ and $\phi_y=bq/r$. The additional change to $(T,r)$ has bounded differential in both directions. With Euclidean coordinate norms one gets
\[
 |\partial g|\le C A(x)^2 x^{-1}(x/|y|)^{2\eta},\qquad
 |\partial\phi|\le C A(x)x^{-1}(x/|y|)^\eta .
\]
The Cartesian angular terms cost at most $C A(x)^2 d^2/r\le C A(x)^2/x$. On the comparable part use the bounds above and $|\partial\phi|\le C A(x)/x$ from (25.1) and reflection. Since $dT\,d^3 X$ in absolute value is bounded by $C x^2 (x/|y|)^\delta dx\,dy\,d\omega$ on this half, the fourth power integrals are bounded by
\[
 C\int_0^h (D(x)^4+D(x)^8)\frac{dx}{x}
                   \int_0^1 t^{-8\eta-\delta}dt<\infty .
\]
Both estimates are uniform in truncation. The scalar itself is $O(A(x))$ by 16.3. The metric and scalar limits are continuous at the origin by these value bounds, and at regular axis points by the quadratic angular estimates and continuity of the scalar. Elsewhere continuity follows from the side formulas, including the normalized seams by 16.7 and reflection. The metric is uniformly nondegenerate by smallness. These statements apply to every approximation as well.

## 25.6 Passage of the equations

For finite truncation the equations hold classically off the axis. The weak first derivatives of the fields equal their ordinary derivatives there extended as integrable functions. To see this, cut off a tube $|X|<\rho$ with a smooth cutoff changing on $\rho<|X|<2\rho$. Its gradient has $L^{4/3}$ norm $O(\rho^{5/4})$ on a bounded time cylinder. Integration by parts errors vanish by Hölder. The same cutoff gives the distributional Ricci and wave equations on the cylinder because the Christoffels and wave flux are in $L^4$, and their undifferentiated products in the equations are locally integrable. Smooth Cartesian regularity of the chosen time at the axis is unnecessary.

The components and their first derivatives converge almost everywhere in the common chart, passing to the subsequence of 25.2. Here are details for the derivatives. Work off the axis, the origin and the seam images. The latter lie on graphs $T=\pm(r-2I(r))$, of measure zero. On compact pieces of the remaining open sectors the converging first-order fields give all needed derivatives except the pure $a_x,b_y$ and the derivative of $a_c$. For $a_x$ differentiate $\log a=\int_0^y bB\,dy'$ as in 25.3. The integrand $abB^2+b B_x$ uses only converging fields by the formula for $\mu_x$. For $x$ bounded away from zero it is dominated near $y'=0$ by $C |y'|^{-\delta}$ and is bounded near the regular axis by (25.1). Splitting off both ends gives convergence also along convergent sequences of evaluation points, including $a_c'=a_x(x,-x)$. Reflection gives $b_y$ on its side and the diagonal integration argument in 25.3 covers the overlap. Consequently the required chart derivatives converge by substitution, since inverse points converge. On the first side no $b_y$ is required in the metric formula, and on the reflected side no $a_x$ is required.

Uniform $L^4$ bounds and almost everywhere convergence give strong $L^2$ convergence of the derivatives on compact subsets by truncating at height $L$, with squared tail cost $O(L^{-2})$. They identify the limit derivatives by integration against smooth tests and put them in $L^4$ by Fatou. Bounded inverse metrics converge pointwise almost everywhere, so the Christoffels and wave flux also converge strongly in $L^2$ by the same argument. Products of two such factors converge in $L^1$ by Cauchy–Schwarz. Pass to the limit in the tested equations. This proves the distributional assertion with no extra source on the seams or vertex. Essential curvature divergence follows from 24.3 on the common past. The constructed chart supplies a future timelike continuation of the center line, while the original characteristic triangles cannot include the point because their normalized $\lambda$ vanishes there.


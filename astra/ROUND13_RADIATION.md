# 132.0 A fixed polarization recipe on arbitrary regular null data

**PROVED under stated inputs.** Use the strip of [126](ROUND13_NULL.md) in any smooth vacuum development in 77. Assume it lies in a regular null hypersurface with positive two-area Jacobian through $2h$. Use the initial orthonormal labels of 126.2. Write $u=v/h$, $y=x/h$, and regard $r,H$ there as functions of $u,y$. Let $\kappa=Kh$, $d=200\kappa$, $I=[3/4-d,5/4+d]$. Define
\[
       M_0=\int_0^1\int_I q(y,u)\,du\,dy
\]
in these variables. The necessary condition from (126.2) is $M_0\ge(1-1200\kappa)/2$. That condition uses regularity only through $3h/2$, since the synchronizing levels and their error bands are earlier.

There are universal $a_*,c>0$ and a smooth change of the free conformal matrix $H$ supported in $1/4<u<1/2$, with the following properties. It keeps the initial values of $r,r'$ and evolves the radius by the vacuum optical equation (126.3). For every amplitude $0\le a\le a_*$ the radius stays positive through $u=3/2$. It preserves $H$ exactly throughout the observation window. Put $M(a)$ equal to the new integrated separation on that window. Then
\[
      M(a')-M(a)\ \ge\ c M_0(a^2-(a')^2),\qquad
                           0\le a'\le a\le a_* .                \tag{132.1}
\]
One can make the uniform change of the conformal matrix as small as desired on this fixed strip. One sign and one frequency work throughout the amplitude interval. No symmetry or polarization of the old shear is required. No angular derivative bound occurs in $a_*,c$. The frequency may depend on the strip. This is an exact estimate on smooth free data and the optical equation, hence a necessary obstruction in every vacuum realization preserving these launches. **It does not solve the other characteristic equations or supply a returning Cauchy perturbation.**

## 132.1 The prescription

Write, uniquely with real $b,z$,
\[
 H=\begin{pmatrix}e^{2b}&e^{2b}z\\e^{2b}z&e^{-2b}+e^{2b}z^2\end{pmatrix}.
\]
Directly, for the derivative in $u$, $\operatorname{tr}(H^{-1}H')=0$ and $-\det H'=4(b')^2+e^{4b}(z')^2$. Thus the scaled focusing coefficient is
$P=(b')^2+e^{4b}(z')^2/4$.
Take one fixed smooth nonzero real bump $\phi$ in $(1/4,1/2)$ normalized by $\int\phi^2=2$. Replace
\[
                    b\mapsto b+\varepsilon a\,\phi(u)\sin(nu)/n,
                           \qquad\varepsilon=\pm1 ,
\]
keeping $z$ fixed. This is a smooth prescription also in the other label by extension of coordinates on a regular parameter strip, working on the parameter domain if several sheets are present. Compact transverse cutoffs equal to one on the tested portion can be used if that portion has a larger coordinate patch. We impose no consistency between different sheets identified in spacetime.

Uniformly in the labels, on each bounded amplitude interval and with up to two amplitude derivatives, the primitives from zero of $P_{\varepsilon,a,n}$ converge uniformly to those of $P+a^2\phi^2/2$. Indeed the extra derivative is $\varepsilon a(\phi\cos(nu)+\phi'\sin(nu)/n)$, and integration by parts makes the primitive of the cross term and the double-frequency term $O(1/n)$. The exponential term changes by $O(1/n)$ for the fixed smooth background. All coefficients involved and their first two amplitude derivatives are uniformly bounded in $n$ for this strip.

Solutions of the radius equation and their first $u$ derivatives therefore converge uniformly, also through two derivatives in $a$, to the solutions for the averaged coefficient. For detail use the first-order system on $(r,r')$ and its two differentiated copies, a block triangular system with coefficients involving only these bounded entries. Subtract the limiting solution. The integral of the coefficient difference applied to the limiting solution tends uniformly to zero by integration by parts against its bounded first derivative. The remaining integral has size bounded by a constant times the integral of the unknown difference, so iteration of the integral inequality gives convergence. These estimates are uniform on the compact label set for both signs.

## 132.2 Why the constants are independent of the background

Divide the limiting radius by the original radius and call the ratio $R$. Put $w=\phi^2/2$. The equation $(r^2 R')'=-a^2 w r^2 R$ with $R=1$ before the change gives
\[
 R=1-a^2\mathcal K R,\qquad
 \mathcal K f(u)=\int_{1/4}^u w(s)\int_s^u
                    \frac{r(s)^2}{r(t)^2}\,dt\, f(s)\,ds
\]
for $u\ge1/4$, with zero operator before that. In $1/4\le s\le t\le3/2$ concavity and positivity of $r$ on $[0,2]$ give
\[
               1/6\le s/t\le r(s)/r(t)\le (2-s)/(2-t)\le4 .
\]
This follows from the chords to the left and right ends respectively. Consequently $\|\mathcal K\|_{\infty\to\infty}\le24$ and on $I$ one has $\mathcal K 1\ge k_0=1/200$ since $u-s>1/5$ there on the support of $w$.

Choose $a_*$ so $24a_*^2<1/4$ and
$\sum_{j\ge2} 2j(2j-1)24^j a_*^{2j-2}\le k_0/2$,
possible by convergence for small amplitude. The series $\sum_{j\ge0}(-a^2\mathcal K)^j1$ gives $R\ge2/3$ and $\partial_a^2 R\le-3k_0/2$ on the observation interval for the latter bound. The original radius has a strictly positive minimum on the fixed compact strip through $3/2$. Hence for sufficiently large finite $n$ both signs have positive new radius and ratio second derivative at most $-k_0$ on $I$. Uniform smallness of the matrix change costs only increasing $n$. Since $q_a=q_0 r_a/r$ on $I$, this gives $M''\le-k_0 M_0$. Choose the sign making $M'(0)\le0$, possible because the two families exchange by $a\mapsto-a$. Two integrations give (132.1) with $c=k_0/2$.

## 132.3 A universal local test and the obstruction to using it globally

At every fixed regular prefix endpoint, all sufficiently small strips can be chosen as above with $M_0=1/2+400 Kh+O(h^2)$. Indeed extend the short base geodesic to a spacelike two-disk by exponentiating in its transported second spatial direction. The disk has the two specified tangents on the base, so one can choose its null normal agreeing there with the prescribed launch. Flow the normal geodesics in a sufficiently small coordinate neighborhood. The three initial columns are independent so this gives a regular null patch by the inverse function theorem and null orthogonality. The initial $J$ is unit with zero covariant derivative along each launch since the launch direction is parallel on the base. The Jacobi equation with locally bounded coefficients gives $q=1+O(h^2)$ uniformly. Integration proves the formula.

Take $a^2=BKh$ with a fixed $B$ large enough that $c B/3>1100$. Then $a\le a_*$ for sufficiently small $h$, and (132.1) violates the final bound in 126. Such a prescription at any fixed regular endpoint therefore cannot persist under smooth convergence in 77 with the same fixed prefix. Indeed the curvature and parallel frames stay uniformly bounded on a fixed regular neighborhood by finite stability. The Jacobi estimate there remains $q=1+O(h^2)$ even as $h$ shrinks, contradicting the required deficit. Equivalently the integrated optical coefficient added in physical affine time tends in the high-frequency limit to $a^2/h=BK$ for fixed $h$, despite the vanishing conformal displacement. Thus small displacement alone is misleading.

For moving strips a precise sufficient violation test is
\[
            c\,a^2 M_0 > M_0-(1-1200Kh)/2 .
\]
Every proposed failure open must prevent realization of these prescriptions with a regular prefix below half budget and the indicated geodesic launches through $3h/2$ whenever this inequality holds. Access from that prefix needs no separate control of later frames. The inequality is sufficient only. The cost of creating this directed fluence from the original smooth data, as well as persistence of the launching prefix, is unresolved.

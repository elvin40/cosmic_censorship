# 16.0 Naked AC data with arbitrarily slow terminal focusing

**PROVED.** Sections 16.1–16.9 use the first-round elementary estimates and the cited AC framework of Section 20. The construction is by exact solutions and compactness.

## 16.1 Result

**Theorem 16.** Given any nondecreasing $D(t)\to+\infty$, there are asymptotically flat spherical real massless scalar characteristic data in $X$ of [Section 20](ROUND2_AC.md), with regular vertex and finite initial mass, whose maximal characteristic development has incomplete future null infinity. At the first missing center point the scalar has no continuous limit. In the whole development $0\le2m/r\le C\epsilon^2$ for arbitrarily small fixed $\epsilon>0$. In the notation of [Section 12](ROUND2_DIFFERENCE.md), on its terminal ray
\[
                  G(t)\to\infty,\qquad G(t)\le D(t)
                  \quad\hbox{eventually}.
\]
The same upper statement can be required for the terminal Doppler exponent $\gamma$. The profiles can be chosen outside every local $W^{1,q}$, $q>1$, at the foot of the ray. No genericity is asserted.

**CITED conventions.** Use characteristic AC regularity and uniqueness from the references of 20.2. For the completeness convention see [Singh, A construction of approximately self-similar naked singularities](https://arxiv.org/pdf/2210.11325), opened, Definition 2.4, (2.22). We compute the normalized incoming affine lengths directly in 16.8. The domain in question is the future determined by a cone with its regular center. In particular its center interval cannot continue through a point where the scalar has no continuous limit. Future null infinity here is that of this characteristic development.

## 16.2 Regular approximants

Choose a nonzero real smooth $P$ compactly supported in $(1,2)$. Let $s_i=e^{-T_i}$ with $T_1>10$, $T_{i+1}-T_i>10$, and $T_i/i\to\infty$. We will increase the spacings as needed. For a finite truncation put
\[
 f_N(x)=\epsilon\sum_{i=1}^N P(x/s_i),\qquad
 A_N(x)=\epsilon\sum_{i=1}^N \exp(-\eta|\log(x/s_i)|),\quad \eta=1/8 .
\]
Write $A=A_N$. Then $\sup A\le C\epsilon$, $A(z)\le A(x)\max(x/z,z/x)^\eta$ and $|f_N|+|xf_N'|+|x^2 f_N''|\le C A(x)$. Constants can depend on $P$, and are independent of the gaps and $N$ unless otherwise indicated.

Apply [Sections 7](LEMMA_7_VERTEX.md) and [8](LEMMA_8_REFLECTION.md) to each $f_N$ after rescaling its flat corner to unit size. Return to the original length scale by simultaneous scaling of radii, null coordinates and mass. Use $x=-u_{\rm old}$ and $y=v_{\rm old}$ from those sections. The portion needed is
\[
                      0<x\le1,\qquad -x\le y<\infty .
\]
The top $x=1$ is the initial outgoing cone. The terminal incoming ray is $y=0$, with $r=x,\phi=f_N(x)$. For $y\le0$ this is Section 7 in reversed coordinates with its outgoing label $x$ and its other label $-y$. For $y\ge0$ it is the spacelike quadrant of Section 8. Define
\[
 a=r_x,\ b=r_y,\ F=1-\mu,\ \mu=2m/r,\quad
 p=r\phi_x/a,\ q=r\phi_y/b,\ h=\phi+p,\ j=\phi+q,\ C_*=\frac{a\mu}{rF}.
\]
In both regions $a,b>0$ and the line element is $4ab\,dx\,dy/F+r^2d\omega^2$. In particular $b$ is positive on the reversed side. Equations (8) of Section 8 apply on both sides. Throughout $F\ge1-C\epsilon^2$. We take $\epsilon$ sufficiently small for all absolute smallness conditions below.

For $0<z=|y|\le x$ the estimates of Sections 7–8 give
\[
 c\le a\le C,\quad c\le b\le C(x/z)^\delta,\qquad
 r\asymp x+y,\qquad \delta=C_0\epsilon^2\le1/8.                    \tag{16.1}
\]
On the reversed side integrate $b_x/b=C_*$ from $x=z$, where $b=a\in[1/2,1]$. Use $\mu\le C\epsilon^2(x-z)^2/x^2$ and $r\ge(x-z)/2$. On the exterior side integrate from $x=0$, where $b=1$, using the bound in 8.4. When $y\ge x>0$ exchange coordinates on the exterior. Uniformly $|\phi|\le C\epsilon$, by 8.5 outside and radial averaging of $h$ inside, where $|h-h(x,0)|\le C\epsilon^3$ by integrating (7) using the estimates of 7.4.

## 16.3 Bounds resolved by scale

For $z=|y|\le x$ set $d=(x-z)/x$ on the reversed side and $d=1$ on the exterior. We claim
\[
 |p|\le C A(x)d,\quad \mu\le C A(x)^2d^2,\quad
 |q|\le C A(z)(x/z)^\eta d\qquad (z>0).                           \tag{16.2}
\]

Inside, bootstrap $|h_x|\le M A(x)/x$. At $y=0$ this holds with a fixed constant by the profile derivative bound. The averaging formula of 7.4 gives
$|p|\le C M A(x)d$. For $z\ge x/2$ use $A(w)\le2^\eta A(x)$ on $[z,x]$, and for $z<x/2$ use $\int_0^x A(w)\,dw\le xA(x)/(1-\eta)$. Integrating $2m_x=aFp^2$ in the same two ranges gives $\mu\le C M^2 A(x)^2d^2$ since $2\eta<1$. In particular with $B=\mu/(rF)$,
\[
 |B|\le C M^2 A(x)^2 d/x,\qquad
 |B_x|\le C M^2 A(x)^2/x^2,\quad |p_x|\le C M A(x)/x .
\]
These follow from $\mu_x=a(Fp^2-\mu)/r$ and $\phi_x=ap/r$. Differentiating $h_y=-b B p$ using $b_x=abB$ gives $|h_{xy}|\le C M^3 b A(x)^3/x^2$ for $M\epsilon$ sufficiently small. Integrate in $y$ using $\int_{-x}^0 b\,dy=x$. Choose $M$ larger than twice the initial constant, then $\epsilon$ small to close. This continuity argument runs from $y=0$ in increasing $z$ on compact triangles, starting in the flat corner near zero for each finite truncation. Finally $q_x+C_*q=-ap/r$ with $q(z,-z)=0$. For $x\le2z$ integrate $C A(w)/w$ from $z$ to $x$ and use $(x-z)/z\le2d$. For $x>2z$ integrate using $A(w)\le A(z)(w/z)^\eta$. This proves the third estimate.

Outside, bootstrap $|p|\le M A(x)$ for $x\ge y$ and its reflection. Integrate $2m_x=a F p^2$ and its reflection along the diagonal first, then in the larger coordinate as in 8.4. This gives $\mu\le CM^2 A(\max(x,y))^2$. Integrate $q_x+C_*q=-ap/r$ from the diagonal, where $|q|\le M A(y)$, to get $|q|\le CM A(y)(x/y)^\eta$ for $x\ge y>0$. Next integrate $h_y=-b\mu p/(rF)$. Up to $y=x$ its difference from $h_0(x)=(xf_N)'$ is bounded by $CM^3\epsilon^2 A(x)$, since $\int_0^x b/r\,dy\le\log3$. Above the diagonal $|p|\le CM A(x)(y/x)^\eta$ by reflection and $b/r\le3/y$. This gives
\[
 |h(x,y)-h_0(x)|\le CM^3\epsilon^2 A(x)\max(1,y/x)^\eta .
\]
For $x\ge y$ use $r\phi=y f_N(y)+\int_0^x a(w,y)h(w,y)dw$. The first term divided by $r$ is bounded by $CA(x)$. In the integral $a(w,y)\le(3x/w)^\delta$, $A(w)\le A(x)(x/w)^\eta$. Since $2\eta+\delta<1$, this proves $|\phi|\le C(1+M^3\epsilon^2)A(x)$, and the same bound for $p=h-\phi$. Fix $M$ large and then $\epsilon$ small, closing the symmetric bootstrap on expanding squares as in 8.6. Thus (16.2) holds on both sides.

## 16.4 The short derivative and damping

A direct differentiation using (8) gives
\[
 (C_*)_y=ab(q^2-2\mu)/(r^2F),\qquad
 j_x=-C_*q,\qquad
                 (b j_y)_x=\frac{ab^2}{r^2 F}(3\mu-q^2)q .        \tag{16.3}
\]
Indeed $q_y=j_y-bq/r$ and $b_x=b C_*$. On the reversed side at $x=z$ we have $j_y=2\phi_y=-h_x$ by smoothness at the center and reflection of the radial coordinate. Its magnitude there is at most $C A(z)/z$. On the exterior side start at $x=0$, where $j_y=(yf_N)''$ obeys the same bound. For $0<x<z$ on that side use $r\ge z$, $|q|\le C A(z)$, $\mu\le C A(z)^2$, $b\le3$, $\int_0^z a\,dx\le3z$. This portion of the integral costs at most $C A(z)^3/z$.

For $x\ge z$ the absolute integrand is at most
\[
       C A(z)^3 x^{-2}(x/z)^{2\delta+3\eta}.
\]
In the interior the two inverse powers of $d$ from the radius are canceled by three positive powers from (16.2). As $2\delta+3\eta<1$, integration gives
\[
                  |j_y(x,y)|\le C A(z)/(z b(x,y)),\quad x\ge z.  \tag{16.4}
\]

We need a lower bound for $b$. On fixed fractional subintervals of each $(s_i,2s_i)$, $|p(x,0)|=|x f_N'(x)|\ge c_P\epsilon$. Since $\mu,p$ have the bounds in 8.4 or 7.4, on $z\le x/2$ one has $|q|\le C\epsilon(1+\log(x/z))$ by integrating its damped equation from $x=z$ using $|p|\le C\epsilon d$. Integrate $p_y=-b(q+\mu p/F)/r$ from zero to either side. This gives
\[
 |p(x,y)-p(x,0)|\le C\epsilon(z/x)^{1-\delta}(1+\log(x/z)).
\]
Choose a fixed large $L$ so this is less than $c_P\epsilon/2$ when $x\ge Lz$. On every indicated pulse with $s_i\ge L z$, integration of $2m_x=aFp^2$ gives $\mu\ge c\epsilon^2$ on the latter half of its subinterval. Therefore for $x\ge z$
\[
 b(x,y)\ge c\exp\big(c_1\epsilon^2\#\{i\le N:Lz\le s_i,\ 2s_i\le x\}\big) .  \tag{16.5}
\]
This uses $\partial_x\log b=C_*$ and nonnegativity of the mass elsewhere.

For each fixed $\rho>0$, (16.4)–(16.5) give a single integrable majorant for $|j_y|$ at $x\ge\rho$ and $0<z<\rho/2$, independent of $N$. To see this, assign the $i$th summand of $A$ the bound
\[
 C_\rho\epsilon e^{-c_1\epsilon^2 i}
       \frac{\exp(-\eta|\log(z/s_i)|/2)}{z}.
\]
Indeed at most $C_\rho+C|\log(z/s_i)|$ of the first $i$ indices are lost from the count, by separation of the $T_i$ and the fixed factor $L$. Reduce $\epsilon$ so that $C c_1\epsilon^2<\eta/2$. Each kernel without its prefactor has integral at most $4/\eta$. Summing over all $i$ proves the assertion. This estimate is independent of the lengths of the gaps.

## 16.5 Characteristic data on the top

Use $v=V_N(y)=2r_N(1,y)$ for the normalized initial label. These maps are increasing from zero at $y=-1$ with $V_N(0)=2$ and $V_N'\ge c>0$. On bounded intervals they are uniformly absolutely continuous by (16.1), its reflection and the bound for $b$ near zero. The top fields $\phi,j$ are uniformly absolutely continuous there as well. Indeed (16.4) gives the common majorant near zero for $j_y$, and $|\phi_y|=|bq|/r$ is bounded there by $C |y|^{-\delta}(1+|\log|y||)$ using (16.1) and 16.4's preceding logarithmic bound for $q$. Near the center use the $d$ factor in (16.2). For $y>1$ on a compact interval the integral (16.3) from zero to $x=1$ is bounded by the same argument as its portion $x<z$ in 16.4. At $y=1$ the fields are uniformly bounded, hence so are their values on compact intervals. The normalized free profile is
\[
                   f_{\rm top}(V_N(y))=q(1,y)/2.
\]
Indeed $r_v=1/2$. Composition with $V_N^{-1}$ preserves uniform absolute continuity on compact intervals because the inverses have a common Lipschitz constant. We mean here the smallness of sums of increments on disjoint intervals of small total length.

For $y\ge2$, the start $q(0,y)=0$ and $j_y(0,y)=0$. Integrate $q_x+C_*q=-ap/r$ to $x=1$ using $a\le(3y/x)^\delta$, $|p|\le C\epsilon(1+\log(y/x))$ by reflection of the logarithmic estimate. This gives
\[
 |q(1,y)|\le C\epsilon y^{-1+\delta}(1+\log y),\qquad
 |j_y(1,y)|\le C\epsilon^3 y^{-2+\delta}.
\]
The second estimate follows by integrating (16.3) using $b\le3$ and $|q|\le C\epsilon$ throughout $0<x\le1$. There $r\ge y$. Thus $q_y=j_y-bq/r$ has a common integrable tail bound. Since $V_N\asymp y$ and $b(1,y)\asymp1$ there, the profiles have uniformly bounded variation, $L^2(dv)$ norm and $L^1(dv/v)$ norm. Near $v=0$ use $q=O(v)$ by (16.2). The masses on the entire domain are uniformly bounded by the top masses by $m_x\ge0$.

On bounded intervals take a diagonal subsequence converging locally uniformly in $V_N$ and the two top traces. This follows from equicontinuity and boundedness, or by convergence on a countable dense set followed by the common modulus of continuity. The increasing limit $V$ has a locally Lipschitz inverse, and the inverses converge uniformly on compact intervals by their common Lipschitz estimate. The limiting normalized profile belongs to $X$. Indeed the uniform absolute continuity property passes to finite sums of increments, the variation bound passes to each partition, and the remaining integrals pass by Fatou. The limiting vertex value of the scalar can be shifted to any desired constant by the symmetry $\phi\mapsto\phi+c$. We keep the unshifted values in the proof.

## 16.6 Compactness up to every regular center segment

Here we verify that the limit really solves the characteristic problem. Uniform convergence of AC functions by itself would not give convergence of their derivatives in $L^1$.

First stay on the reversed triangle $-y=z\ge\rho>0$, $z\le x\le1$. All the fields $r,\phi,m,a,b,h,j,\mu$ are uniformly Lipschitz with constants allowed to depend on $\rho$. For clarity, (16.1)–(16.2) bound $\phi_x,\phi_y$, the two mass derivatives and $\mu_x,\mu_y$ since $p,q=O_\rho(r)$, $\mu=O_\rho(r^2)$. Both derivatives of $h,j$ are bounded by 16.3–16.4 and their first order equations. Here and below references to sections omit parentheses. Set $B=\mu/(rF)$. Its derivatives are bounded on this triangle by the same estimates. Since $(\log a)_y=bB$ and $a(x,0)=1$, differentiating in $x$ and integrating from the seam bounds $a_x$. In detail, for $-x\le y\le0$ use $|B|\le C/x$, $|B_x|\le C/x^2$ from 16.3, $b_x=abB$ and $\int_{-x}^0 b\,dy=x$, giving $|a_x|\le C/x$. Finally $(\log b)_x=aB$. Its initial value at $x=-y$ is $\log a(-y,y)$, with bounded derivative along that axis segment because $a_y=0$ there. Differentiation of the integral in $y$ bounds $b_y$ on the triangle by the bounds on $a_y,B_y$. These bounds include one-sided limits on the axis.

Extract locally uniform limits on these triangles for $\rho\downarrow0$. The integral equations hold off the axis by uniform convergence on compact sets with $r>0$. The axis has $r=m=p=q=0$, $a=b>0$, and the continuous quotient fields satisfy the regular characteristic AC conditions, including bounded variations on each compact triangle. In detail all just listed fields are Lipschitz there, $\mu=O_\rho(r^2)$, and the apparently singular transport terms $p/r,q/r,\mu/r$ have bounded envelopes there, so their integral identities extend to the axis by truncation. The lapse in these coordinates is $4ab/F$ and the constraint identities involving pure derivatives can be written as the integrated equations for $\lambda/H,\nu/H$ with continuous sources away from the axis. They pass to the limit in the same way. The normalized labels are $u=V(-x)$, $v=V(y)$. The maps on the negative half away from zero are $C^1$ with locally Lipschitz derivatives by the convergence of $b(1,y)$ and its uniform Lipschitz bounds. They give $r_v=1/2$ on the top, $r_u=-r_v$ on the axis, and regular triangles for every $u\le v\le v_b<2$. Thus AC uniqueness in Section 20 identifies the limit up to each such triangle.

## 16.7 Crossing the distinguished ray at positive radius

Fix $\rho>0$ and any finite upper $y$ endpoint. Work on $x\in[\rho,1]$ and $y\ge-\rho/2$ up to this endpoint. The radii are bounded below there. Use the normalized $v=V_N(y)$ and retain $x$ as the other coordinate. The derivative in the new label is
\[
       \lambda_N=\frac{b_N(x,y)}{2b_N(1,y)}
              =\frac12\exp\!\left(-\int_x^1 C_{*,N}(w,y)\,dw\right).
\]
It has positive uniform upper and lower bounds since $a,r^{-1},F^{-1}$ are bounded on the compact strip. In these coordinates $r,m,\phi,a,p$ have bounded first derivatives in $v$ by the first-order equations and bounded $p,q$. For $q$ use the uniform variation bound for $j$ from (16.4)–(16.5) with fixed $\rho$, starting from the bounds at $y=-\rho/2$. For $|y|\ge\rho/2$ use (16.4) for $|y|\le x$ and direct integration of (16.3) from $x=0$ for $y>x$. For $p$ use (16.2) or the logarithmic bound on the compact exterior away from $x=0$. In $x$, the derivatives of $r,m,\phi,j$ are directly bounded. For $a_x,h_x$ the reversed estimates apply for $y\le0$. Outside, $(\log a)_y=bB$ and $h_y=-b B p$. First $|B|,|B_x|$ are bounded since $p$ and $a$ are bounded. Integration in $y$ using $b_x=abB$ and $\int b\,dy$ bounded gives a bound for $a_x$ as above. Differentiate the $h$ equation in $x$, using $p_x=h_x-ap/r$. The coefficient of $h_x$ and the remaining terms are bounded by $C_\rho b$ on this strip with the chosen finite upper endpoint. Integrating from the uniformly bounded $h_x(x,0)$ and using the exponential integral bound gives a uniform bound for $h_x$. This also bounds $p_x$. The displayed formula for $\lambda_N$ now gives bounded first derivatives in both new variables since $C_*=a\mu/(rF)$ has bounded derivatives in $v$. The remaining $j$ has uniform absolute continuity in $v$ by the same common majorant and inverse Lipschitz argument as at the top.

Consequently on compact subrectangles the fields converge uniformly after further diagonal extraction, and all limiting fields have the required characteristic absolute continuity. Endpoints in the new label can be taken slightly inside the limiting intervals because $V_N\to V$ locally uniformly. The integral system and both constraints pass to the limit by continuity as in 16.6. In particular no jump across $v=2$ is introduced. This constructs the AC solution for every $0\le u<2$, $u\le v<\infty$. The two constructions agree by overlap of the same subsequence. The radius, mass and sign estimates persist. Characteristic uniqueness may also be seen by first using the regular triangle uniqueness up to any $b<2$, then the rectangle argument of 20.3 beyond $b$ with an upper $u$ endpoint smaller than $b$.

## 16.8 First breakdown and visibility

On $v=2$ one has $r=x$ and
$\phi(x,2)=\epsilon\sum_{i\ge1}P(x/s_i)$ in the normalized coordinates. This follows at every fixed $x>0$ by eventual equality. It has no limit as $x\downarrow0$, since it is zero in every gap and reaches the same nonzero value in each pulse. Thus no regular AC center can include $(2,2)$. All earlier center points are regular by 16.6. The characteristic domain determined by the initial cone and the regular center ends at outgoing label 2. In the center-normalized triangle convention an outgoing ray beyond that label would require the missing center in its past. Equivalently a past outgoing null generator ending at the missing vertex, or on a missing center segment beyond it, would miss the initial cone. Continuations with extra boundary data beyond a Cauchy horizon are not included.

Every earlier outgoing ray escapes to infinity since $r(x,V(y))\ge y$ for $y\ge0$. For completeness use the affine length on incoming rays of fixed large $v$, normalized by the initial tangent $-\partial_x$ on $x=1$. This vector is parallel along the initial generator by the vanishing mixed base Christoffels. In the $(x,v)$ coordinates let $H=4a\lambda/F$. The null geodesic equation gives total affine length
\[
                 \int_0^1 H(x,v)/H(1,v)\,dx .
\]
Indeed $H\,dx/ds$ is constant for an affine parameter $s$. The formula also follows by the one-dimensional AC chain rule. For $y=V^{-1}(v)>4M+2$ with $M$ a common upper mass bound, $F\ge1/2$, $\lambda(x,v)\le\lambda(1,v)$ and $a(1,v)\ge1$. Fix $Y>4M+2$. Integrating $(\log a)_v=2m\lambda/(r^2 F)$ from $V(Y)$ to $v\ge V(Y)$ gives $a(x,v)\le e^{4M/Y}a(x,V(Y))$. Hence the length is at most
\[
        2 e^{4M/Y}\int_0^1 a(x,V(Y))\,dx
                 \le 2 e^{4M/Y}r(1,V(Y))<\infty .
\]
This is uniform as $v\to\infty$. Any fixed earlier reference slice $x=x_0>0$ works by the same proof. The lengths of outgoing generators themselves diverge since $a\ge1$ on the exterior and $\int\lambda\,dv=\infty$. Thus the normalized transverse affine lengths stay finite, giving incomplete future null infinity in the stated convention.

The unshifted scalar also satisfies the radiation condition of Singh's Definition 2.3, opened. Work first in the finite approximants on $y\ge Y$. There $(r\phi)_{xy}=ab\mu\phi/(r F)$ by the wave equation, and $(r\phi)_y(0,y)=0$. The preceding estimate gives $a(x,y)\le C a(x,Y)\le C_Y x^{-\delta}$, and $b\le3$, $\mu\le2M/y$, $r\ge y$ and $|\phi|\le C\epsilon$. Integrating in $x$ yields $|(r\phi)_y(x,y)|\le C_Y x^{1-\delta}y^{-2}$. Thus the differences at any two late labels are bounded by $C_Y$ divided by the smaller label. This passes to the limit at each pair of finite labels by compact convergence. It gives finite limits on all escaping rays, including the initial cone. The mass has finite limits by monotonicity. If the vertex constant is changed, subtract the new asymptotic constant when computing radiation. In particular these data also lie in the finer space of Section 18.5.

## 16.9 Slow rate and roughness at the foot

On the seam $p=x f_N'(x)$ eventually at each $x>0$. The normalized lapse in the $R=x$ gauge satisfies $(\log K)_x=p^2/x$. Each full pulse contributes
\[
           c_P\epsilon^2,\qquad c_P=\int_1^2 s P'(s)^2\,ds>0
\]
to $G$. Hence $G(t)$ differs from $c_P\epsilon^2\#\{i:T_i\le t\}$ by at most one such increment. The exponent from $\lambda$ differs from $G$ by a bounded endpoint log ratio of $F$, bounded by $C\epsilon^2$ by 16.2. Choose $T_i$ so large that $D(T_i-\log2)\ge i(1+c_P\epsilon^2)+C\epsilon^2$ as well as the earlier spacing conditions. This proves the claimed rate.

We finally verify the regularity cost. On a fixed subinterval of $y/s_i\in(1,2)$ the derivative $(yf_N)''$ at $x=0$ has fixed sign and magnitude at least $c\epsilon/s_i$ for every $N\ge i$. Such an interval exists since a nonzero compactly supported $sP(s)$ is not affine. By (16.3) and the integrated source bounds of 16.4, $b j_y(1,y)$ differs from this value by at most $C\epsilon^3/s_i$. On this interval $b(1,y)\le C\exp(C\epsilon^2 i)$. Indeed integrate $C_*$ first up to $x=y$ using (16.1) by reflection, then from $y$ to 1 using $\mu\le C A(x)^2$ and $\int_y^1 A(x)^2dx/x\le C\epsilon^2(i+1)$. The latter follows by bounding one factor by $C\epsilon$ and summing the kernels, with the smaller shells contributing a bounded geometric tail. For the initial part $x\le y$ use directly $b(y,y)\le3$. Thus the change of $j$ across this interval is at least $c\epsilon e^{-C\epsilon^2 i}$. The change of $\phi$ there is at most $C\epsilon s_i^{1-\delta}(1+T_i)$ by 16.5. The physical label length is at most $C s_i e^{C\epsilon^2 i}$. All bounds pass to the limit for fixed $i$. Because $T_i/i\to\infty$, the oscillation of $q/2$ on these physical intervals exceeds every fixed positive Hölder power of their lengths times any fixed constant for large $i$. Local $W^{1,q_0}$ with $q_0>1$ would imply a Hölder bound of exponent $1-1/q_0$ by integrating the derivative and applying Hölder's inequality. This proves the last assertion.

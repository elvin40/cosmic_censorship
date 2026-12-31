# 7.0 A regular triangle from a pointwise derivative bound

**PROVED.** This label covers Theorem 7 and its proof.

## 7.1 Statement

Use the real uncharged system of 1.1, now with future null coordinates $u,v$ and center $u=v$. Let $V>0$ be finite. On $u=0$ prescribe $r=v$ and $\partial_v(r\phi)=h_0(v)$ on $[0,V]$. Suppose $h_0$ is smooth and constant near zero. There is no genericity or sign condition. 

**Theorem 7.** There is an absolute $\epsilon_*>0$ such that
\[
             \sup_{0<v\le V}v|h_0'(v)|\le\epsilon\le\epsilon_*
\]
gives a smooth regular solution on $0\le u\le v\le V$ with
\[
 1/2\le r_v\le1,\qquad r_u<0,\qquad
 0\le \mu=2m/r\le C\epsilon^2 (v-u)^2/v^2,\qquad
 |\partial_v h|\le2\epsilon/v,\qquad h=\partial_v(r\phi)/r_v .
\]
At the vertex take $\mu=0$. Constants are independent of $V$ and of the constant mode. No uniform bound on $-r_u$ for all $V$ or assertion about affine completeness is needed.

## 7.2 Evolution from the axis

Put $\lambda=r_v$, $\nu=r_u$, $F=1-\mu$. Given a real $h$ and positive $\lambda$, define on each $u$ slice
\[
 r=\int_u^v\lambda\,dw,\qquad \phi=r^{-1}\int_u^v\lambda h\,dw,
 \qquad D=h-\phi,\qquad
 E(v)=\int_u^v\lambda D^2/r\,dw ,
\]
\[
 2m=e^{-E(v)}\int_u^v e^{E(w)}\lambda D^2\,dw,\qquad
 \mu=2m/r,\quad B=\mu/(rF),\qquad
 \nu=-\lambda(u,u)\exp\int_u^v\lambda B\,dw .
\]
All integrands use the running radius. Set
\[
                    \lambda_u=\nu B\lambda,\qquad h_u=-\nu B D.       \tag{7}
\]
At $u=0$ take $\lambda=1,h=h_0$. Quotients have their limiting values at the axis. In particular $D=O(v-u)$, $m=O((v-u)^3)$, and $B=O(v-u)$. The mass equation is $2m_v=\lambda F D^2$. In the positive-radius region $F>0$ follows also from
$(r-2m)_v=\lambda-\lambda D^2(r-2m)/r$, with zero initial value for $r-2m$ and positive source. We will use uniform lower bounds.

## 7.3 Local existence and continuation

Here are details for the removable singularities in the evolution. Fix a starting slice $u=s$. Work first on the fixed interval $[s,V]$ in $v$, allowing $v<u$ during a local step by oriented integration. The right sides depend only on values between $u$ and $v$. Write $x=v-u$ and denote averaging from $u$ to $v$ by
$\mathcal A f=\int_0^1 f(u+t x)\,dt$ at fixed $u$. Thus $r=x\mathcal A\lambda$ and $\phi=\mathcal A(\lambda h)/\mathcal A\lambda$. Use $C^k$ in $v$ for every integer $k\ge1$. Averaging has norm at most one for each derivative order, by differentiating under the integral.

We detail the estimate for $D^2/x$. For two $C^k$ functions $f,g$ vanishing at $u$, $fg/x$ extends as a $C^k$ function and is a bounded bilinear map in these norms on intervals of bounded length. Indeed $f/x=\mathcal A f'$ has $k-1$ controlled derivatives. For the highest derivative use $f(g/x)$. The only term needing care away from zero is
\[
 f(g/x)^{(k)}=(f/x)\,[g^{(k)}-k(g/x)^{(k-1)}] .
\]
This has a continuous limit since the bracket tends to zero by the average formula. The lower derivatives extend and integrating the extended highest derivative proves differentiability also at zero. For $k\ge2$ the terms of order $k$ are bounded by a constant depending on the lower norms times $1+\|f\|_{C^k}+\|g\|_{C^k}$. In the product rule the term with one derivative on $f$ may involve $g^{(k)}$ and all other intermediate terms use only lower derivatives. This argument applies to differences by bilinearity.

It follows that $\lambda D^2/r=\lambda(D^2/x)/\mathcal A\lambda$ is controlled in $C^k$. For $B$ use
\[
 B=\frac{e^{-E}}{F(\mathcal A\lambda)^2}
       \int_0^1 t\,\left(e^E\lambda\,\frac{D^2}{w-u}\right)(u+t x)\,dt ,
\]
where the denominator inside uses the evaluation variable $w=u+t x$. The formula follows by dividing the mass integral by $x^2$. The other expressions use just products, averages, integrals, smooth compositions, and evaluation at $u$. In particular $\mu=e^{-E}\mathcal A(e^E\lambda D^2)/\mathcal A\lambda$. Thus (7) is bounded and locally Lipschitz in $C^k$ on bounded sets with $\lambda,F$ uniformly positive. The bounds are uniform for $u\in[s,V]$, and the right side is continuous in $u$ by the same average formulas and continuity of the input derivatives. For $k\ge2$ the highest norm of the right side grows at most linearly in the highest norm when lower ones and reciprocal bounds are fixed, by the displayed product estimate and the chain rule.

For the starting functions extended unchanged during the first step, the positive lower bound for $F$ persists for short time. For uniform restart with only $C^1$ bounds, this follows directly from the averages for $\phi,\mu$ and the formula for $E$. In detail, moving the lower endpoint by $h$ changes averages of fixed Lipschitz functions by $O(|h|)$, hence changes $D$ by $O(|h|)$. In the common interval the change of $D^2/r$ is $O(|h|)$ since each $|D|\le C|r|$ and $|\Delta r|\le C|h|$. To see it, subtract using the larger absolute denominator for the difference of squares and the smaller numerator in the reciprocal difference. On the interval between the endpoints both integrands are $O(|h|)$. Thus $E$ and the average for $\mu$ change by $O(|h|)$, since $E$ also has bounded first derivative. The estimates hold for either orientation.

The contraction iteration of 2.2 in $C^k$ now applies. Restrict the solution to $v\ge u$. Overlapping constructions agree there by the integral difference estimate on nested slices $[u,V]$ (at earlier times these contain the required arguments). Namely the supremum difference on a slice in $C^1$ is bounded by a constant times its time integral from the common starting slice, so vanishes. The same argument gives uniqueness upon restricting the upper endpoint. The uniform restart argument continues the solution as long as the $C^1$ norms and reciprocals are bounded. For each $k\ge2$ the linear highest norm bound integrated in $u$ on the nested slices prevents a first loss of $C^k$ by induction, as in 2.2. All mixed derivatives follow by differentiating (7). In doing this the apparent quotients may be written using $D/x=\int_0^1 D_v(u,u+t x)\,dt$ and averages. If derivatives up to a given order in $u$ exist with arbitrarily many $v$ derivatives, these formulas preserve them, giving one more $u$ derivative in (7). These arguments concern each finite triangle only.

## 7.4 Uniform bootstrap

The case $\epsilon=0$ is the constant scalar solution. Otherwise bootstrap
$\lambda\ge1/2$, $F\ge1/2$ and $|h_v|\le2\epsilon/v$. Initially $\lambda=1$ and the derivative estimate is strict. The bounds for $D,\mu$ below at $u=0$ need no bootstrap on $F$ and give the strict initial bound on $F$. Since $\nu<0$, $\mu\ge0$, we have $\lambda\le1$. For $x=v-u>0$, $x/2\le r\le x$. Integration by parts gives
\[
 D=\frac1r\int_u^v r(u,w)h_v(u,w)\,dw,\qquad
 |D|\le C\epsilon x/v .
\]
Indeed $(w-u)/w\le x/v$ throughout. By $2m_v=\lambda F D^2$ and the same monotonicity,
\[
 0\le\mu\le C\epsilon^2 x^2/v^2,\quad
 |B|\le C\epsilon^2 x/v^2,\quad
 |\mu_v|=|\lambda(FD^2-\mu)/r|\le C\epsilon^2 x/v^2 .
\]
Consequently $|B_v|\le C\epsilon^2/v^2$ by differentiating $\mu/(rF)$, and $|D_v|\le C\epsilon/v$ since $\phi_v=\lambda D/r$. All constants in this section are absolute for $\epsilon\le1$.

Differentiating the integral for $r$ in $u$ gives
$r_u=-\lambda(u,u)+\int_u^v\nu B\lambda\,dw=\nu$, using $\nu_v=\nu B\lambda$. Thus at fixed $v$,
$\int_0^u|\nu(t,v)|\,dt=v-r(u,v)\le v$. Equation (7) now gives
\[
 |\log\lambda|\le C\epsilon^2,\qquad
 |(h_v)_u|\le |\nu|(|\lambda B^2D|+|B_vD|+|BD_v|)
           \le C|\nu|\epsilon^3/v^2 .
\]
Integrating the second bound gives $|h_v|\le(\epsilon+C\epsilon^3)/v$. All three bootstrap bounds improve strictly for sufficiently small absolute $\epsilon_*$. The factor $v$ in the weighted estimate makes it continuous at the vertex for a smooth local solution.

To check continuation at finite $V$, choose $v_0>0$ with constant data on $[0,v_0]$. This subtriangle is flat by uniqueness in 7.3. On $v\ge v_0$ the displayed estimates bound $h_v,B,B_v$; here and below the symbol $v_0$ can be decreased. The integral for $\nu$ is then bounded on the finite triangle, including the flat part. Equation (7) bounds $h$ by integration since the initial sup is finite. Finally $(\log\lambda)_{uv}=\nu(\lambda B^2+B_v)$ bounds $(\log\lambda)_v$ by integration from its initial zero value. The $C^1$ criterion of 7.3 applies. This proves the bounds on the entire triangle.

## 7.5 The field equations

By definition $\phi_v=\lambda D/r$. Equation (7) gives $(r\phi)_{uv}=(\lambda h)_u=\nu B\lambda\phi=r_{uv}\phi$, hence the wave equation. Put $\zeta=r\phi_u$ so $\zeta_v=-\nu\lambda D/r$. Differentiating $m_v=\lambda F D^2/2$, using $F_u=-2m_u/r+\mu\nu/r$ and $D_u=-\nu BD-\phi_u$, gives
\[
 m_{uv}=-(\lambda D^2/r)m_u-F\lambda D\phi_u .
\]
Also $(F/\nu)_v=-F\lambda D^2/(r\nu)$. Thus $C=m_u-F\zeta^2/(2\nu)$ satisfies $C_v=-(\lambda D^2/r)C$. It vanishes at the axis by smoothness and cubic vanishing of $m$. Therefore $C=0$. With $\kappa=\lambda/F$, the equation for $\lambda_u$ and this mass identity give $\kappa_u/\kappa=\zeta^2/(r\nu)$. Taking $R=-u$ in the differential identities of 1.2 (the gauge $r(R,0)=R$ is unnecessary there) recovers the field equations with lapse $H=-4\nu\lambda/F$.

## 7.6 Regularity at the center

We verify smoothness in spatial Cartesian coordinates, beyond one-sided smoothness of the quotient. Write $\tau=(u+v)/2$, $x=(v-u)/2$ in this section and $\psi=r\phi$. We show the Taylor series in $x$ of $r,\psi$ are odd and that of $m$ is odd starting at degree three. Coefficients are smooth in $\tau$. Both $r,\psi$ vanish at zero and $r_x=2\lambda>0$ there. The equations read
\[
 m_x=\tfrac12 r^2F(\phi_v^2/\lambda-\phi_u^2/\nu),\quad
 r_{xx}=r_{\tau\tau}-4\nu\lambda\mu/(rF),\quad
 \psi_{xx}=\psi_{\tau\tau}-4\nu\lambda\mu\phi/(rF).
\]
Assume parity of $r,\psi$ through degree $n+1$ and of $m$ through $n+1$, starting at $n=0$. Then $\phi=\psi/r$ is even through $n$. The coefficient of degree $n+1$ in $m_x$ is zero for $n=0$ by the factor $r^2$. Otherwise it uses the parenthesis only through $n-1$, where it is even since reflection exchanges $\lambda$ with $-\nu$ and $\phi_v$ with $\phi_u$. Also $F$ is even through $n$. This gives odd parity of $m$ through $n+2$. In the two remaining equations $\mu/r=2m/r^2$ is now odd through $n$ (its leading degree is one), and $F$ is even through $n$. The other factors $\nu\lambda,\phi$ are even through $n$. Thus the right sides are odd through $n$, giving the induction step for $r,\psi$.

It follows that $H,\phi,r/x$ have smooth even reflections and $H=(r/x)^2$ at zero. In coordinates $X=x\omega$ the spatial coefficients are
$(r/x)^2\delta_{ij}+[H-(r/x)^2]X_i X_j/x^2$, with time coefficient $-H$ and zero mixed coefficients. The bracket divided by $x^2$ is smooth even by Taylor's formula. A smooth even function of $x$ is smooth as a radial function of $X$ since its Taylor polynomials contain only powers of $|X|^2$ and the remainders after any fixed number of Cartesian derivatives tend to zero on taking sufficiently high Taylor order (each derivative costs at most one radial order). The same holds with $\tau$ derivatives. This proves regularity and the field equations at the axis by continuity.

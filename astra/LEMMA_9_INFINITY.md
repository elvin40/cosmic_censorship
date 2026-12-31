# 9.0 Asymptotic flatness and complete null infinity

**PROVED.** This label covers Theorem 9 and its proof.

## 9.1 Statement

Under Theorem 8 suppose also that $f$ vanishes beyond a finite radius. Decrease the absolute smallness constant if needed.

**Theorem 9.** The reflected spacetime is globally hyperbolic with a smooth time-symmetric asymptotically flat Cauchy surface. The Hawking mass is globally bounded. There is a smooth conformal future null infinity at $v=\infty$ with round cuts of area $4\pi$ in the conformal metric, whose generators have infinite future affine length. Every point can send a signal there. In particular the black hole region relative to this infinity is empty.

## 9.2 Mass on the exterior quadrant

Use $x,y,a,b$ from 8.2 and set $\rho=x+y,\ \psi=r\phi$. Away from the origin
\[
 \psi_{xy}=K\psi,\qquad
 K=r_{xy}/r=ab\mu/(r^2F)\ge0 .
\]
Take $K=0$ in the flat square. By 8.4, with $\alpha\le1/4$ and $x,y>0$,
\[
 K\le C\epsilon^2 \rho^{-2}(\rho/x)^\alpha(\rho/y)^\alpha .
\]
Fix $\gamma=1/4$. On $\rho\le N$ let $B_N$ be the supremum of $|\psi|/(1+\rho)^\gamma$. Integrate the equation twice, starting with $x f(x)+y f(y)$, a bounded quantity. The double integral at $(x,y)$ is bounded in absolute value by
\[
 C\epsilon^2 B_N\int_1^{\max(1,\rho)}
       (1+s)^\gamma\,\frac{ds}{s}
       \int_0^1[t(1-t)]^{-\alpha}\,dt .
\]
Indeed enlarge to the simplex where the sum of the two variables is at most $\rho$, use $s$ for the sum and $t$ for the fraction in the first variable, with Jacobian $s$, and recall that $K=0$ for $s<1$. The angular integral is uniformly finite by comparison with $t^{-1/4}$ on the first half and by reflection. The radial integral is at most $C(1+\rho)^\gamma$. Thus $B_N\le C_f+C\epsilon^2 B_N$, and absorption gives $|\psi|\le C_f(1+\rho)^\gamma$ uniformly. Constants with subscript $f$ can depend on the whole datum.

At $x=y=t$ beyond the support, $\psi_x=\int_0^t K(t,s)\psi(t,s)\,ds=O_f(t^{\gamma-1})$, by the bound above and integration of $(t/s)^\alpha$. Likewise for $\psi_y$. Since $a,b$ are bounded on the diagonal and $\phi=O_f(t^{\gamma-1})$, equation (8) gives
\[
 \frac{d}{dt}m(t,t)=
 \frac{F}{2a}(\psi_x-a\phi)^2+\frac{F}{2b}(\psi_y-b\phi)^2
 =O_f(t^{2\gamma-2}).
\]
This is integrable. Monotonicity in both variables bounds the mass by its finite diagonal limit $M$. The other triangles inherit the bound since in the future triangle $m_u\le0$ and the past triangle is its reflection.

Now $a,b$ are bounded globally on the quadrant. For instance integrate $(\log a)_y=2bm/(r^2F)$ using $b\,dy=dr$ from a radius at least one, with $a=1$ at the axis $y=0$ or at the edge of the flat square for $x<1$. Thus $K=O_f((1+\rho)^{-3})$. In the double integral for $\psi$ this gives a uniform bound since $\int_1^\infty s^{\gamma-2}\,ds<\infty$. Consequently
\[
 \psi=O_f(1),\qquad \psi_x=O_f((1+x)^{-2}),\qquad
 \psi_y=O_f((1+y)^{-2}) .
\]
For the derivatives integrate $K\psi$ in one variable and add the compactly supported boundary derivative.

## 9.3 The Cauchy data

Write $\tau=(u+v)/2$, $z_s=(v-u)/2$. The slices of constant $\tau$ are spacelike. For causal curves $|dz_s|\le d\tau$ in the future direction. On any compact time interval with bounded $z_s$ the smooth Lorentz metric in $(\tau,z_s\omega)$ has positive definite spatial part and no shift, with bounded lapse and uniformly bounded inverse spatial metric. Thus spatial coordinate speed with respect to $\tau$ is bounded there, including at the center. An inextendible future causal curve with bounded upper $\tau$ would have a spatial limit by this estimate and could continue timelike. The same holds to the past. Hence every slice is Cauchy. Here global hyperbolicity is expressed by existence of a Cauchy hypersurface.

Reflection fixes $\tau=0$ pointwise and reverses the normal. The second fundamental form and normal scalar derivative vanish there. On this slice $x=y=t$, $a=b$, $dr/dt=2a$, so the induced metric is
\[
              F^{-1}dr^2+r^2\sigma .
\]
It is complete by regularity at zero and $F\le1$. The limits above give $m=M+O_f(r^{-1})$, $\phi=O_f(r^{-1})$, and $\partial_r\phi=O_f(r^{-2})$. For $m$ use the improved diagonal derivative $O_f(t^{-2})$.

For precision the asymptotic estimates differentiate to all orders. Put $E=x\partial_x+y\partial_y$ and $P=\psi_x,\ Q=\psi_y$. Inductively, $E^k$ applied to $r,\psi,m,a,b,P,Q$ preserves the respective bounds
\[
 O_f(1+\rho),\ O_f(1),\ O_f(1),\ O_f(1),\ O_f(1),\
 O_f((1+x)^{-2}),\ O_f((1+y)^{-2}).
\]
Constants may depend on the order. At order $k\ge1$ use the preceding orders in
$Er=xa+yb$, $E\psi=xP+yQ$, and
$Em=xF(P-a\phi)^2/(2a)+yF(Q-b\phi)^2/(2b)$.
These give the first three bounds, and $E^k m=O_f((1+\rho)^{-1})$ on the diagonal. Quotients by $r$ here are used only for $\rho\ge1$, the rest being smooth and compact. For $\log a$ apply $E^k$ under the integral from 0 to $y$ of $2mb/(r^2F)$. Each $E$ becomes $E+1$ on the integrand by scaling both variables including the integration measure. The only unknown highest derivative there is $E^k b$ with coefficient bounded by $C_f(1+\rho)^{-2}$. The remaining terms have the same decay by the already established bounds. The equation for $b$ is symmetric. Since $E^k a=a E^k\log a$ plus bounded lower terms, the joint supremum $N(s)$ of the two highest derivatives up to $\rho=s$ satisfies
$N(s)\le C+C\int_0^s(1+w)^{-2}N(w)\,dw$.
Differentiating this majorant gives a uniform bound by $C\exp(C\int_0^\infty(1+w)^{-2}dw)$. Hence $E^k K=O_f((1+\rho)^{-3})$. Apply the same scaling differentiation to the single integrals for $P,Q$ to finish the induction.

On the diagonal $E=t\,d/dt$, while $r\partial_r=(r/(2ta))E$ with coefficient bounded together with all scaling derivatives for $t\ge1$. Thus ordinary derivatives of order $j$ of $m-M$ and $\phi$ are $O_f(r^{-1-j})$ by expansion of the powers of $r\partial_r$. In Cartesian coordinates the metric differs from Euclidean by $(F^{-1}-1)X_i X_j/r^2$, whose derivatives have the same decay by the product rule. This is the asymptotic flatness used here.

## 9.4 A regular conformal boundary

Take any compact $u$ interval enlarged to contain zero and $v$ large. Write $\nu=r_u,\lambda=r_v$. In the exterior quadrant $|\nu|,\lambda$ are bounded above and below by 9.2. In the future triangle $1/2\le\lambda\le1$, and $|\nu|$ starts at $\lambda$ on the axis. The exponential formula in 7.2 bounds $|\nu|$ above uniformly. Indeed for $r\ge1$ integrate $2m/(r^2F)$ with respect to radius using $m\le M$. For $r<1$ and $v\ge1$ the estimate of 7.1 gives $\mu\le C\epsilon^2 r^2$ since $v-u\le2r$. For $v<1$ the triangle is flat. Also $|\nu|\ge1/2$. Thus $r=v+O_f(1)$ on the chosen interval by integration from $u=0$, with constants now also depending on that interval. The lapse $H=-4\nu\lambda/F$ is bounded above and below.

Set $z=1/v$, $w=r-v$ and again $\psi=r\phi$. First $\psi$ is bounded on the interval. At $u=0$ it vanishes for large $v$, and $\psi_{uv}=-Hm\psi/(2r^3)$. Integrate on rectangles based at $u=0,v=v_0$ with $v_0$ large. The double integral is bounded by $C\int_{v_0}^\infty v^{-3}dv$ times the supremum on each finite rectangle. Choose $v_0$ large to absorb this term. Then $\psi_u$ is bounded by integration in $v$. In $(u,z)$ put $D_0=1+zw$ and $U=\log H$. The equations become
\[
 \begin{split}
 w_{uz}&=Hm/(2D_0^2),\qquad
 \psi_{uz}=Hm z\psi/(2D_0^3),\\
 U_{uz}&=-Hm z/D_0^3-2\phi_u\phi_z,\qquad
 \phi=z\psi/D_0,\\
 m_u&=F(\psi_u-w_u\phi)^2/(2w_u),\\
 m_z&=-F(z\psi_z+\lambda\psi/D_0)^2/(2\lambda),\qquad
 \lambda=1-z^2 w_z,\quad F=1-2zm/D_0 .
 \end{split}                                                       \tag{9}
\]
For the $U$ equation use $2\nu\lambda/r^2+H/(2r^2)=Hm/r^3$. At $u=0$ both $w,\psi$ vanish for large $v$, $m$ is constant, and $H$ is constant since $r_v=1$ and $\phi_v=0$ in the $vv$ constraint. Thus the $z$ derivatives there vanish. The first line of (9) bounds $w_z,\psi_z$ by integration in $u$. It follows that $\phi_z,\phi_u$ are bounded. Integrating the next mixed equation in both directions bounds $U_z,U_u$ and the two mass equations bound $m_u$ and $m_z$.

Here are details of smooth extension to $z=0$. For $Y=(w,\psi,U)$ the mixed right side is smooth in $(u,z,Y,Y_u,Y_z,m)$ on the bounded range, with denominators bounded away from zero. Suppose all derivatives through order $k\ge1$ of $Y,m$ are bounded. Mixed derivatives of $Y$ of order $k+1$ are bounded by differentiating the equation $k-1$ times. For $\partial_u^{k+1}Y$ differentiate it $k$ times in $u$ and integrate in $z$ from $z=1/v_0$. The only unknown of that order on the right is $\partial_u^{k+1}Y$, entering linearly with bounded coefficient. The integral majorant estimate gives boundedness. The same argument for $\partial_z^{k+1}Y$ integrates from $u=0$. Now differentiate the two first-order mass equations to obtain every derivative of $m$ of order $k+1$. This proves the induction. Each derivative has a continuous limit since its first derivatives are bounded, and the limits are the one-sided derivatives by integration. These arguments work on both sides of $u=0$.

## 9.5 Completeness

The conformal metric is
\[
             z^2g=H\,du\,dz+D_0^2\sigma .
\]
It is smooth and nondegenerate up to the null face $z=0$ with $dz\ne0$ and round unit cuts. Along a generator $\nabla_{\partial_u}\partial_u=U_u\partial_u$ in this metric, by the base Christoffel formula. Thus affine length is proportional to $\int H(u,0)\,du$. Since $H=-4\nu\lambda/F\ge1$ uniformly and every finite $u$ occurs on the boundary, this is infinite into the future. Each point has an outgoing radial null ray of constant $u$ reaching this boundary, with physical affine length proportional to $\int H\,dv=\infty$. This proves the claim.

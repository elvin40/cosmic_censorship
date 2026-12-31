# 4.0 Mass inflation with a Sobolev metric extension

**PROVED.** This label covers the example and the full argument below.

## 4.1 Statement

In the model of 3.1 take $Q=1,\Lambda=0$. For every $0<\beta\le1/2$ there are smooth solutions on an open strip $0<u<\delta$, $-1<v<0$, with continuous positive limiting radius and lapse and continuous scalar. Both radius derivatives are negative, with $r_u$ bounded away from zero. At $v=0$ the Hawking mass tends uniformly to positive infinity. For $1\le p<\infty$ a metric crossing as in 3.2 exists exactly when
\[
                    p(1-2\beta)<1 .
\]
The scalar cannot belong to $W^{1,2}_{\rm loc}$ in any continuous nondegenerate metric crossing of that type. In particular for $1/4<\beta\le1/2$ the metric alone admits an $H^1_{\rm loc}$ crossing.

This is a local existence assertion with specified characteristic behavior. There is no genericity claim or identification of this boundary with a Cauchy horizon formed from complete data.

## 4.2 Data

Take $U=0$ on both initial rays. At $v=-1$ put $r=2-u$, $\phi=0$. At $u=0$ prescribe
$\phi_v=\varepsilon |v|^{\beta-1}$ with $\varepsilon>0$, $\phi(-1)=0$, $r(-1)=2$, $r_v(-1)=-1/4$. Integrate $r_{vv}=-r\phi_v^2$ there. The linear ordinary equation has a smooth solution on each compact interval before zero by iteration of its first-order system on short intervals, as in 2.2. While positive it is decreasing and
\[
 r(v)=2-(1+v)/4-\int_{-1}^v(v-s)r(s)\varepsilon^2|s|^{2\beta-2}\,ds
       \ge 7/4-\varepsilon^2/\beta .
\]
Use $v-s\le |s|$ and $r\le2$. Choose $\varepsilon^2/\beta<1/8$. This prevents a first zero and gives $r>3/2$ to the endpoint. Both scalar and radius converge by integrability and monotonicity. In particular both initial derivatives in $v$ are integrable in absolute value. Both null constraints hold on their respective initial rays.

## 4.3 A solution of uniform width

Write $Y=(r,U,\phi)$. In 3.1 solve for the mixed derivatives, obtaining
\[
 Y_{uv}=N(Y,Y_u,Y_v)=
 \left(\frac{e^U f-r_u r_v}{r},\
 \frac{2r_u r_v}{r^2}+e^U j-2\phi_u\phi_v,\
 -\frac{r_u\phi_v+r_v\phi_u}{r}\right).
\]
In particular $N$ is smooth for $r>0$ and affine in each derivative separately. To handle the endpoint set
\[
 y(v)=\int_{-1}^v(1+\phi_v(0,s)-r_v(0,s))\,ds,\qquad
 Y_{\max}=\lim_{v\uparrow0}y(v)<\infty .
\]
The name $Y_{\max}$ denotes a scalar length. Use $y$ solely as an integration variable. The unknown $U$ still denotes the logarithm of the old lapse. In the new equation $Y_{uy}$ replace $v$ derivatives inside $N$ by $y$ derivatives and multiply only the derivative-free terms by $dv/dy\le1$. Denote this right side by $\widehat N$. The data $Y(0,y)$ have bounded first derivative and are smooth before the endpoint.

For clarity, solve as an ordinary equation in $u$ in the space of bounded continuously differentiable triples in $y$ with bounded continuous derivative on $[0,Y_{\max})$. The sum of the two sup norms is complete since uniform limits of functions and their derivatives satisfy the fundamental theorem on every compact subinterval. For a triple $Z$ at fixed $u$ define $A$ by
\[
 A_y=\widehat N(y,Z,A,Z_y),\qquad A(0)=(-1,0,0).
\]
This is linear inhomogeneous in $A$. On a fixed small ball about the initial triple with $r>3/2$ its coefficients are uniformly bounded and Lipschitz as functions of $(Z,Z_y)$. Iteration of the integral equation converges throughout the finite interval. Indeed the $k$th iterated integral of a bounded coefficient of norm at most $C$ has norm at most $(CY_{\max})^k/k!$, by integrating successive powers. This also bounds $A$ uniformly and then its derivative by the equation. For two triples the difference solves a linear system with zero initial value and forcing bounded by a constant times their norm difference. The same series and derivative estimate bound its full norm by that difference times a fixed constant. Thus the map $Z\mapsto A$ is bounded and Lipschitz on the ball.

Solve $Y_u=A(Y)$ by the short-time integral iteration of 2.2. This gives a solution up to some $\delta>0$ independent of proximity to $v=0$. The boundary value at $y=0$ follows by integrating $A(0)$. Smoothness holds on closed shorter $y$ intervals. In detail, restriction gives the same unique solution there. In $C^k_y$ the map is locally Lipschitz by differentiating $A_y$ up to $k-1$ times, using the preceding bound at order one. For $k\ge2$ the highest derivative of $Z$ occurs only linearly in $A^{(k)}$, with lower quantities bounded inductively. Integration in $u$ gives the same exponential bound as in 2.2, so no higher norm prevents continuation on a shorter $y$ interval. Differentiability in $u$ follows by differentiating the linear integral equation for $A$. More explicitly, the difference quotient of $A$ satisfies the same linear equation with forcing from the coefficient difference quotients times the unshifted solution and from the inhomogeneous difference quotient. These converge uniformly on compact intervals since $Y_u$ exists in each $C^k_y$. The linear estimate gives convergence of the quotient. Iteration gives all derivatives. Bounded first derivatives in $u,y$ give continuous endpoint traces of the three fields.

The constraints propagate. For $C_v=r_{vv}-U_v r_v+r\phi_v^2$, direct differentiation in the original coordinates gives
\[
 (C_v)_u=-r_u C_v/r+H(f'/r-2f/r^2-j)r_v.
\]
Indeed differentiating $r_{uv}=(Hf-r_u r_v)/r$ in $v$ produces the terms $H U_v f/r$, $H(f'/r-2f/r^2)r_v$, $2r_u r_v^2/r^2$ and $-r_u r_{vv}/r$. Subtracting $U_{uv}r_v+U_v r_{uv}$ and adding $r_u\phi_v^2+2r\phi_v\phi_{uv}$ yields the formula. The parenthesis vanishes by 3.1. Interchanging the two variables gives $(C_u)_v=-r_v C_u/r$ for the other defect. Each is zero by its initial value.

## 4.4 Threshold and obstruction for the scalar

Here $r>3/2$ and $f<0$. Integrating $(rr_u)_v=Hf$ from the lower edge and $(rr_v)_u=Hf$ from the left shows the asserted signs and a uniform negative upper bound on $r_u$ for small $\delta$. Moreover $-r_v$ is comparable to $1+P_0(v)$ where
\[
 P_0(v)=\varepsilon^2\int_{-1}^v |s|^{2\beta-2}\,ds .
\]
This follows by the initial constraint, the bounded mixed equation, and the radius bounds. It diverges like $|v|^{2\beta-1}$ for $\beta<1/2$ and like $\log(1/|v|)$ at equality. Thus $m=r(1+4r_u r_v/H)/2$ tends uniformly to infinity. Theorem 3 applies since (3) also compares every interior primitive to $1+|r_v|$ after adding a constant. The power integral converges exactly as stated, with logarithmic divergence at $p(1-2\beta)=1$. The logarithmic profile itself has all finite powers integrable.

The coupled wave identities for $r\phi_u,r\phi_v$ have nonnegative off-diagonal coefficients $-r_u/r,-r_v/r$. Their respective starting values are zero and $r(0,v)\varepsilon|v|^{\beta-1}$. Thus $\phi_u\ge0$ and $\phi_v\ge c\varepsilon|v|^{\beta-1}$. To justify positivity, iterate the two integral identities from the starting values on compact rectangles. All iterates are nonnegative. Each pair of integrations orders one $u$ and one $v$ variable. After $2k$ steps the error is bounded by the supremum of the original error times $(C^2\Delta u\Delta v)^k/(k!)^2$, which tends to zero there.

In any crossing choose the common terminal interval of a positive measure set as in 3.5, without needing a connection bound. On it $\partial_t\phi\ge c\varepsilon|v|^{\beta-1}\partial_t v$ since both coordinate speeds are positive. Multiply by a nonnegative smooth compactly supported test $\psi(v)$ and integrate on those segments. Substituting $v$ on each line and using bounded chart densities yields
\[
 c'\int |v|^{\beta-1}\psi(v)\,dv
 \le \|\partial_t\phi\|_{L^2(\text{tube},d\mu_g)} C\|\psi\|_{L^2(dv)} .
\]
For the right side use the bounded reference density and finite angular and $u$ ranges. If the scalar had a local $H^1$ extension the first norm would be finite on this compactly contained tube. Testing with cutoffs times $|v|^{\beta-1}$ as in 3.6 would imply its square integrability, contrary to $\beta\le1/2$.

# 8.0 Joining two regular cones across the exterior

**PROVED.** This label covers Theorem 8 and its proof.

## 8.1 Statement

Use the model of Theorem 7. Let $f$ be smooth on $[0,\infty)$, constant on $[0,1]$, and suppose
\[
             |s f'(s)|+|s^2 f''(s)|\le\epsilon .
\]
There is no genericity assumption. The size of the constant part of $f$ need not be controlled.

**Theorem 8.** For sufficiently small absolute $\epsilon$ there is a smooth spherical spacetime on $-\infty<u\le v<\infty$, with regular center $u=v$. On $u=0,v\ge0$ it has $r=v,\phi=f(v)$ and on $v=0,u\le0$ it has $r=-u,\phi=f(-u)$. Reflection $(u,v)\mapsto(-v,-u)$ preserves the metric and scalar. Everywhere off the axis $r_u<0<r_v$ and $0\le 2m/r\le C\epsilon^2$. The constant is independent of the number of scales on which $f$ varies.

## 8.2 The spacelike quadrant

The two triangles $0\le u\le v$ and $u\le v\le0$ come from Theorem 7 and reflection, since $h_0=(s f)'$ satisfies $s|h_0'|\le2\epsilon$. Solutions on increasing finite triangles agree by the uniqueness argument there. Write $H$ for the lapse coefficient in $-H\,du\,dv$.

On the remaining quadrant use $x=-u,\ y=v$, both nonnegative. Set $a=r_x$, $b=r_y$, $\mu=2m/r$, $F=1-\mu=4ab/H$ and
\[
 p=r\phi_x/a,\quad q=r\phi_y/b,\quad h=\phi+p,\quad j=\phi+q .
\]
On the two axes give the stated $r,\phi$ and use $H$ from the adjacent triangles. These data are symmetric and exactly flat with constant scalar near the corner. The null constraints on these rays hold. In the open quadrant the equations imply
\[
 \begin{split}
 r_{xy}&=ab\mu/(rF),\\
 2m_x&=a F p^2,\qquad 2m_y=b F q^2,\\
 p_y&=-\frac b r(q+\mu p/F),\qquad
 q_x=-\frac a r(p+\mu q/F),\qquad
 h_y=-\frac b r\frac\mu F p .
 \end{split}                                                        \tag{8}
\]
The formulas follow from 1.2 by $x=-u$, or by using $r\phi_{xy}=-a\phi_y-b\phi_x$ and differentiating $F$. The equation for $j_x$ is obtained by exchange. The boundary values are $a(x,0)=b(0,y)=1$, $p(x,0)=xf'(x)$, $q(0,y)=yf'(y)$.

## 8.3 Local construction and the continuation test

For details solve the mixed equations for $Z=(r,U,\phi)$, $U=\log H$,
\[
 Z_{xy}=\left((H/4-ab)/r,\ 
             2ab/r^2-H/(2r^2)-2\phi_x\phi_y,\
             -(a\phi_y+b\phi_x)/r\right)=N .
\]
The two null constraints propagate as in 4.3 after changing the sign of $u$ and setting $Q=\Lambda=0$. Equations (8) therefore hold wherever the displayed quotients are defined. In the corner square $[0,1]^2$ take the exact solution $r=x+y,H=4,\phi=f(0)$.

Away from the corner the following elementary construction applies. On a rectangle with known bottom and left data, solve for $Z,P=Z_x,Q'=Z_y$ by integrating $N(Z,P,Q')$ twice for $Z$ (adding the sum of the two traces less the corner), once in $y$ for $P$ from the bottom and once in $x$ for $Q'$ from the left. On a bounded ball with $r$ bounded away from zero the integrand is bounded and Lipschitz. For side lengths at most $l<1$ the difference bound in the maximum norm is at most $C l$ times the input difference. The same length factor bounds the increment over the boundary expressions. The latter for $Z$ differs from the corner by at most twice $l$ times the boundary derivative bound. Thus a uniform small $l$ gives a contraction staying in a larger bounded ball with positive radius, by the geometric iteration in 2.2. The integrals give $Z_x=P,Z_y=Q'$. For smoothness, pure derivatives in $x$ of $P$ are obtained successively by differentiating $P_y=N$. At each order the highest derivative of $P$ solves a linear equation in $y$ with known bottom value. Derivatives of $Q'$ in $x$ use $Q'_x=N$ and only lower orders. The differentiated equation is justified by taking difference quotients and the linear integral estimate in 4.3. Exchange $x,y$ to treat the other pure derivatives. The mixed equations then give all derivatives. On adjacent rectangles all transverse derivatives agree because they obey these same linear equations along the common edge from matching corner values. In particular the same argument works across the boundary of the flat square, starting on the axes where all data jets match by smoothness.

One may tile the region outside the flat square by such rectangles. Extend a constructed square first along its two sides and then fill the small remaining corner. The side rectangles can be subdivided into lengths at most $l$ and constructed in order from the axes. Hence bounded first derivatives and bounded $Z$, with positive lower bound on $r$ outside the flat square, suffice to continue through any finite square. In this argument one can also start at a square strictly before a proposed finite maximal side length, using the same uniform $l$ for one further layer. Intermediate data in the new layer are controlled by the estimates below on each symmetric pair of partially constructed sides. Equivalently these estimates apply on any symmetric union of tiles closed under decreasing either coordinate, since every integration path used below lies in that union. Uniqueness gives symmetry. Across the two axes the jets agree with the adjacent triangles, since the mixed equations continue smoothly through each axis away from the origin and the transverse jets start in the common flat neighborhood. This proves smooth joining as long as continuation holds.

## 8.4 Estimates on the dominant side

We give the bootstrap in detail. Put $e=M\epsilon$, with $M$ an absolute large constant to be fixed first. Bootstrap $a,b>0,\ F\ge1/2$, and
\[
 |p(x,y)|\le e \quad(x\ge y),\qquad |q(x,y)|\le e\quad(y\ge x).
\]
Start in the flat square and on the axes, with the estimates on the axes also following by integration of the mass constraint. More precisely along either axis the tangential normalized derivative is bounded by $\epsilon$, $2m$ starts at zero and has derivative $F(sf')^2$. The linear equation for $r-2m$ as in 7.2 gives positivity, and $0\le\mu\le\epsilon^2$ follows by integration. The transverse radius derivative is positive by the mixed radius equation, or the matching triangle. Take $M>2$.

The mass is nonnegative by (8). Along the diagonal,
$2\,d m(t,t)/dt\le e^2\,d r(t,t)/dt$. Integrate from zero and then along the larger coordinate to obtain $\mu\le e^2$ everywhere. Thus $\mu/F\le\alpha=2e^2$, taking $e$ small. Assume $\alpha\le1/4$. The mixed equation gives $a,b\ge1$ and $r\ge x+y$. For $x>0$,
\[
     1\le a(x,y)\le (r(x,y)/x)^\alpha
\]
by integrating $(\log a)_y\le\alpha b/r$ from zero. Exchange the coordinates for $b$. Integrating $r_x/r^\alpha\le x^{-\alpha}$ from zero gives
\[
 r^{1-\alpha}\le x^{1-\alpha}+y^{1-\alpha},\qquad
 r\le 3\max(x,y).
\]
In particular $a\le 3$ when $x\ge y$, while for $0<x\le y$ we have $a\le(3y/x)^\alpha$.

For $x\ge y>0$ solve the linear equation for $q$ in (8) from $(y,y)$. The coefficient of $q$ on the left is nonnegative. Hence
\[
 |q(x,y)|\le e+e\log(r(x,y)/r(y,y))
 \le C e(1+\log(x/y)).
\]
Reflection gives the corresponding bound on $p$ in $y\ge x>0$. In particular, writing $\log_+ z=\max(0,\log z)$,
\[
 |h(x,y)-h_0(x)|
 \le C e^3(1+\log_+^2(y/x)),\qquad x>0,\quad h_0=(sf)' .
\]
Indeed integrate $h_y$ with $b/r=\partial_y\log r$. Up to $y=x$ the logarithmic increase of $r$ is at most $\log 3$. Beyond $y=x$, $b/r\le3/y$ and the preceding bound applies to $p$.

## 8.5 Averaging closes the argument

For $x\ge y>0$ the identity $(r\phi)_x=a h$ gives
\[
 r[\phi(x,y)-h_0(x)]
 =y[f(y)-h_0(x)]+\int_0^x a(s,y)[h(s,y)-h_0(x)]\,ds .
\]
The first term divided by $r$ is bounded by
$\epsilon(y/x)(1+\log(x/y))\le C\epsilon$ by integration of $f'$. For the integral use
$|h_0(s)-h_0(x)|\le2\epsilon\log(x/s)$ and
$a(s,y)\le(3x/s)^{1/4}$ for $0<s\le x$. The error bound of 8.4 gives
\[
 |\phi(x,y)-h_0(x)|\le C(\epsilon+e^3),
\]
since $\int_0^1 t^{-1/4}(1+\log^2 t)\,dt$ is finite by exponential substitution. All constants are independent of $M$ while $\alpha\le1/4$. The same estimate holds at $y=0$ by continuity. Subtracting from $h$ gives $|p|\le C_1(\epsilon+e^3)$ on $x\ge y$. Reflection gives the analogous bound for $q$. Choose $M>4(C_1+1)$, then choose $\epsilon$ so small that $C_1 e^2<1/4$ and $\alpha\le1/4$. This improves the bootstrap, including $F\ge1-e^2$.

## 8.6 Continuation

There is no singular bound at the short coordinate on a finite square. For instance if $x<1<y$, start the integration for $a$ at $y=1$, where $a=1$, giving $a\le(r(x,y)/r(x,1))^\alpha\le r(x,y)^\alpha$. Also $p(x,1)=0$ and integration in $y$ of its damped equation gives $|p|\le e\log(r(x,y)/r(x,1))$. Interchange the coordinates for the other side. Thus on any finite square $a,b,p,q$ are bounded and $F$ is bounded away from zero. Outside the flat square $r\ge1$, so $\phi_x,\phi_y$ and then $\phi$ are bounded. Since $H=4ab/F$, $U$ is bounded. Its mixed equation bounds $U_{xy}$ and integration from the smooth axes bounds $U_x,U_y$. The right sides vanish for $U$ in the flat region. This proves the continuation test of 8.3. For clarity about bootstrap on new tiles, start along each new side at the axis and enlarge a tile and its reflection continuously from the known edges, using smaller matched rectangles. The unions remain closed under coordinate decrease. After both sides, enlarge the corner as a square. A first loss of a bootstrap bound is excluded by the strict improvements on each such union. This gives uniform restart bounds on every finite target square. The case $\epsilon=0$ is flat. Together with 7.6 this proves Theorem 8.

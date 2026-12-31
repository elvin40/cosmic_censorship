# 36.0 The last escaping label and sharp ordering to arbitrarily large radius

**PROVED.** Use the smooth spherical real massless scalar setting of [Section 35](ROUND3_PULSE.md). Now take the entire initial cone, with the function $h$ supported in $[1-\epsilon,1]$ and $\int h^2=1$. Either initial convention of that section works. In particular these are data in $X$ after the coordinate conversion of Section 29. In the first convention the initial $r\phi_v$ has an inverse-radius tail. Let $U_s$ denote the supremum of the escaping regular prefixes of Section 18, in physical labels. Put $z=s^2$.

## 36.1 Theorem

**Theorem 36.**

1. On each compact interval $0<z_0\le z\le z_1<\infty$ one has
\[
                         U_s=e^{-z}+O_{z_0,z_1}(\epsilon) .          \tag{36.1}
\]
Future null infinity is complete throughout that interval for all sufficiently small widths. In particular the family has a strictly ordered limit for its last escaping label, uniformly in pulse shape.
2. Fix $0<B<1$, $0<Z<\log(1/B)$. For all sufficiently small widths, $0\le z\le Z$, the whole strip $0\le u\le B$, $u\le v<\infty$ is regular, untrapped and escaping. The sharp amplitude inequality holds at **all** its points, with
\[
 \partial_z[(1-\lambda(u,v))/z]\ \ge\ \frac{u}{4v^2},
                      \qquad v\ge1 .                               \tag{36.2}
\]
Use the continuous limit at zero. Constants and width thresholds here depend only on $B,Z$. Neither estimate controls the evolution after the pulse has reached the axis.

## 36.2 Locating the last escaping ray

On $v\ge1$ write $\Theta=r\phi_v/s$ and $P=r\phi_u/s$ as in 35.2. At $u=0$ we have $\Theta=0$ or $\Theta=-v^{-1}\int h$, bounded by $\sqrt\epsilon/v$. The top mass satisfies $2m_v=z(1-2m/v)\Theta^2$. Thus
\[
           2m(0,\infty)=q+O(\epsilon),\qquad q=1-e^{-z},
\]
by (35.5) and integration. This holds also with two $z$ derivatives on any bounded interval. For the derivatives, differentiate the linear mass equation. Its coefficient and its first $z$ derivative are bounded by $C\epsilon/v^3$, and the inhomogeneous term and its derivatives by $C\epsilon/v^2$. Integrate first for the mass, then for each derivative using the exponential integral bound. All tail increments are $O(\epsilon)$ in this norm.

For part 1 choose a fixed $B_1$ strictly between $e^{-z_0}$ and 1. The estimates in 35.2 hold on $u\le B_1$ for all $z\le z_1$. The proof of those estimates used only a fixed upper parameter bound and works with the larger one. In particular
\[
 r(u,1)=1-u+O(\epsilon),\qquad
 \min_{u\le v\le1}\lambda(u,v)
       =1-\frac{u}{1-u}(e^z-1)+O(\epsilon).
\]
The same expansion holds at $v=1$. Choose a fixed large $C$ and $b_\pm=e^{-z}\pm C\epsilon$. For small widths both lie strictly between 0 and $B_1$. Since $(e^z-1)/(1-u)^2$ has a uniform positive lower bound, $\lambda(b_+,1)<0$ while the prefix through $b_-$ is strictly untrapped up to $v=1$. Also $r(b_-,1)>2m(0,\infty)$ by increasing $C$. This implies escape through $b_-$.

Here is the argument for that last assertion. A prefix ending at $v=1$ with the stated strict signs and $r_{\min}>2M$, where $M=m(0,\infty)$, extends to infinity. While regular with strict signs, $0\le m\le M$, $r\ge r_{\min}$ and $F\ge1-2M/r_{\min}>0$. From $\partial_u\log\lambda=-2ma/(r^2 F)$ and $r_u=-a$, integration gives $\lambda\ge \exp(-2M/(r_{\min}\inf F))>0$. Also $\partial_v\log a=2m\lambda/(r^2 F)$ gives positive lower and finite upper bounds by changing variable to radius. The finite rectangle continuation argument of 18.2 now applies, using the same bounded scalar coefficients on bounded rectangles. The positive lower bound for $\lambda$ gives escape. Thus $b_-\le U_s\le b_+$. If completeness failed, Section 18 would give $\lambda(u,U_s)\to0$ as $u\uparrow U_s$. But $U_s\le b_+<1-\epsilon$ and the entire triangle there is flat. This proves part 1.

For part 2 the gap $1-B-q=e^{-z}-B$ has a uniform positive lower bound. The same argument gives the escaping strip and a uniform lower bound for $F$ on its exterior. The portion up to 1 already satisfies the desired sharp inequality by Section 35. We prove the quantitative exterior statement next.


## 36.3 A vacuum comparison uniform in two amplitude derivatives

Define the comparison functions on $v\ge1$ by
\[
 \bar m=q/2,\qquad
 \bar r_v=\frac{1-q/\bar r}{1-q/v},\qquad
 \bar r(u,1)=1-u,\qquad \bar\lambda=\bar r_v,\qquad
 \bar a=-\bar r_u,\qquad \bar F=1-q/\bar r .
\]
The solution is unique by integrating the scalar equation, remains above $1-B>q$ and has $\bar r\ge c v$. Differentiating in $u$ gives $\bar a_v=q\bar a/(\bar r^2(1-q/v))$ with $\bar a(u,1)=1$. In particular $\bar r(0,v)=v$, $1\le\bar a\le C$, and $\bar r\le v$. For $0\le z\le Z$ this comparison has $\bar a,\bar\lambda,\bar r-v$ uniformly bounded in $C_z^2$. For detail, write $d=v-\bar r$. Then
\[
                  d_v=\frac{q d}{(v-q)(v-d)},\qquad d(u,1)=u.
\]
The coefficient of $d$ is $O(v^{-2})$, so $d$ is bounded. The right side and its first two partial derivatives in $d,z$ along the solution are $O(v^{-2})$ by the positive gap and $\bar r\ge cv$. The two differentiated equations and the exponential integral bound control both derivatives of $d$ uniformly. The same conclusion for $\bar\lambda,\bar a$ follows by the displayed formulas and the exponential integral for $\bar a$.

We claim uniformly in the strip
\[
 \|r-\bar r\|+\|a-\bar a\|+\|m-\bar m\|
        +v^2\|\lambda-\bar\lambda\|\le C\epsilon ,                  \tag{36.3}
\]
where norms are $C^2$ in $z$. Use (35.3) through the pulse and the following exterior equations, also satisfied by the comparison with scalar variables zero:
\[
 r_v=\lambda,\quad a_v=-\lambda_u=L=2ma\lambda/(r^2F),
 \quad m_v=z F\Theta^2/(2\lambda),\quad
 P_v=a\Theta/r,\quad\Theta_u=-\lambda P/r .
\]
All parameter derivatives exist on compact pieces. On the initial pulse this was shown in 35.2. On positive-radius regular rectangles differentiate the integral equations as in 20.3 with the two scalar equations scaled as here. The integral map in the exponential norm has derivative norm below one on a small neighborhood by increasing the weight. The difference quotient argument of 31.3 then applies with smooth scaled data, also at zero. Equivalently the equations above have the same contraction with $m$ included among the $v$ integrations, and smooth compatible top and left data. At zero the scaled scalar system is linear with bounded coefficients on every finite exterior rectangle and the metric is flat. The compact bounds for fixed profiles suffice for differentiability.

Here are the uniform estimates. Bootstrap the four unweighted geometric differences in (36.3) below a small fixed constant in norm on a finite exterior strip. This preserves uniform reciprocal bounds on $F,\lambda$ and $r/v$. The left differences in $r,a,m$ are $O(\epsilon)$ by 35.2, and $P(u,1)=O(\sqrt\epsilon)$ in the same norm by the integral in (35.3). The initial $\lambda$ difference is zero and $\|\Theta(0,v)\|\le\sqrt\epsilon/v$. With $P_*(v)=\sup_{u\le B}\|P(u,v)\|$, integration in $u$ gives
\[
   \|\Theta(u,v)\|\le C(\sqrt\epsilon+P_*(v))/v,\qquad
   P_*(v)\le C\sqrt\epsilon+C\int_1^v(\sqrt\epsilon+P_*(t))t^{-2}dt .
\]
Thus $P_*=O(\sqrt\epsilon)$ and $\Theta=O(\sqrt\epsilon/v)$ in norm. Integrating $m_v$ yields $\|m-\bar m\|\le C\epsilon$.

Let $D(v)$ be the supremum in $u$ of the sum of the three differences in $r,a,m$. The product rule applied through order two gives
\[
 \|L-\bar L\|\le C v^{-2}(D(v)+\|\lambda-\bar\lambda\|),
\]
by writing $v^2 L$ as a smooth function of $m,a,\lambda,r/v,1/v$ on bounded ranges with denominators separated from zero. Integrating in $u$ with zero initial difference and using the exponential integral inequality gives $\sup_u\|\lambda-\bar\lambda\|\le C v^{-2}D(v)$. Integrating in $v$ for $r,a$ now gives
\[
                 D(v)\le C\epsilon+C\int_1^v D(t)t^{-2}dt .
\]
This proves (36.3) and improves the bootstrap for sufficiently small widths, uniformly on every finite strip. The bootstrap starts by 35.2 at $v=1$, also for $\lambda$ by integration of (35.2). This establishes the claim.

## 36.4 The sharp sign outside

For $u>0$ and $q>0$, differentiate the equation for $d$ in $q$. The coefficient $q/[(v-q)(v-d)]$ and its $d$ derivative are nonnegative. Its partial $q$ derivative is $v/[(v-q)^2(v-d)]$. Thus $d_q\ge0$ by the linear differentiated equation with zero initial value. Hence
\[
   \partial_q\log d \ge\int_1^v\frac{dt}{(t-q)^2}
                   =\frac1{1-q}-\frac1{v-q}.
\]
Since $1-\bar\lambda=q d/[(v-q)(v-d)]$, this gives
\[
 \partial_q\log(1-\bar\lambda)\ge \frac1q+\frac1{1-q}.
\]
It follows that $(1-\bar\lambda)/(e^z-1)$ is nondecreasing, with limit $u/[v(v-u)]$ at $z=0$. This limit uses $d=u$ at $q=0$. Since $\partial_z[(e^z-1)/z]=\int_0^1 t e^{tz}dt\ge1/2$, we have
\[
       \partial_z[(1-\bar\lambda)/z]\ge u/(2v^2).
\]
For the actual solution the difference $\lambda-\bar\lambda$ vanishes at $z=0$. Its second $z$ derivative is bounded by $C\epsilon u/v^2$ by integrating the estimate for $L-\bar L$ in $u$ and (36.3). The same integral identity as in 35.3 bounds the error in the last inequality by $C\epsilon u/v^2$. This proves (36.2). At $u=0$ equality holds.

**HEURISTIC limitation.** The convergence in (36.1) orders pairs separated by more than the combined errors in their limiting labels. It does not order arbitrarily close amplitudes. The argument loses uniform constants as the exterior gap tends to zero.



# 22.0 A past-side obstruction to robust naked singularities

**PROVED.** This result combines an estimate inside the last center cone with the exterior comparison. No power law or lower focusing rate is assumed.

## 22.1 The theorem

Use the real characteristic AC model and $X$ of Section 20. Fix $0<\beta<1$. In addition to $X$ require either local $W^{1,q}$ on $(0,\infty)$ for $q=1/(1-\beta)$ or local little $C^\beta$ there. The latter means finite Hölder seminorm on each compact interval with the quotient tending uniformly to zero at short distances. Give the space $Y$ the joint topology, optionally fixing both scalar endpoints. It is complete metrizable as in 14.1 since little Hölder spaces are closed under Hölder norm convergence. Sobolev regularity here implies the little Hölder condition by Hölder's inequality and absolute continuity of the integral of the derivative power.

On the last incoming cone of an incomplete solution write $x=r$ and extend $x$ as a label constant on each earlier outgoing cone. Fix $\sigma>0$. Consider the single geometric bound
\[
             0\le\mu=2m/r\le\epsilon^2(r/x)^{2\sigma}              \tag{22.1}
\]
on the past triangle at $0<x\le x_0$ from the axis through the last incoming cone, for some $x_0>0$.

**Theorem 22.** For sufficiently small $\epsilon>0$ depending only on $\sigma$, the incomplete data in $Y$ satisfying (22.1) lie on the relative boundary of $Y\cap Z$, where $Z$ is the closure in $X$ of all incomplete data. This boundary is closed nowhere dense. More precisely on their last incoming cone one must have
\[
             \limsup_{x\downarrow0}\frac{(x/K(x))^\beta}{K(x)}
                   =\infty,\qquad K=\lambda/(1-\mu).              \tag{22.2}
\]
The lapse uses the original initial label of Section 20. If the initial free profile is locally Lipschitz at the foot, no incomplete solution can satisfy (22.1) for such small $\epsilon$. These are exclusions of a specified geometry in the full data space. They do not classify all exceptional data.

**CITED comparison.** [An, Chen and Singh, arXiv:2610.20468](https://arxiv.org/pdf/2610.20468), opened, Definition 1.1 and Theorems 1.1–1.3. Their $C^1$-admissibility requires two derivatives of $r,\phi$ along outgoing cones. Theorem 1.3 uses a finite-blueshift hypothesis in addition to the stated mass bound. The present argument uses AC past triangles, a stronger weighted mass smallness and a little Hölder assumption at the foot. Its conclusion for low regularity is a generic exclusion.

## 22.2 Interior coordinates and bounds

Rescale lengths by a fixed constant so $x_0=1$, shrinking $x_0$ first to stay away from the initial vertex. Use $z\in[0,x]$ as the incoming label equal to the $x$ of its center, with $z=0$ on the last incoming cone. The original incoming label $v$ increases as $z$ decreases. This is a valid change for $z>0$ since on the terminal ray $r_u<0$ and the original axis is $u=v$. Write $y=-z$ and use
\[
 a=r_x,\quad b=r_y,\quad p=r\phi_x/a,\quad Q=r\phi_y/b,\quad
 j=\phi+Q,\quad F=1-\mu,\quad C_* = a\mu/(rF).
\]
These are the quantities of Section 16 with $Q$ denoting the real scalar ratio, not a charge. The field $b$ is used only for $z>0$. Below arguments $(x,z)$ mean evaluation at $y=-z$. The AC equations away from the axis give
\[
 \begin{aligned}
 (\log a)_y&= b\mu/(rF),&(\log b)_x&=C_*,&
  2m_x&=aFp^2,& 2m_y&=bFQ^2,\\
 Q_x+C_*Q&=-ap/r,&j_x&=-C_*Q,&
 (C_*)_y&=ab(Q^2-2\mu)/(r^2F).
 \end{aligned}                                                     \tag{22.3}
\]
These follow from (20.3) by substitution, also for the last derivative using $\mu_y=b(FQ^2-\mu)/r$. They only require transport derivatives. On the axis $a=b$ and $Q=0$ by regularity. The scalar is the radial average of $j$ from the axis, since $(r\phi)_y=b j$.

With constants depending only on $\sigma$, integration in radius from $a(x,0)=1$ gives $1/2\le a\le1$ since $\int_0^x\mu\,dr/(rF)\le C_\sigma\epsilon^2$. Thus $(x-z)/2\le r\le x-z$. Integrating $C_*$ from the axis at fixed $z$ gives
\[
       1/2\le b(x,z)\le C(x/z)^\delta,\qquad
       \delta=C_\sigma\epsilon^2<1/8.
\]
Indeed up to $x=2z$ integrate $C\epsilon^2((x-z)/z)^{2\sigma}/(x-z)$ and above it integrate $C\epsilon^2/x$.

For $d=(x-z)/x$ we have
\[
             |Q(x,z)|\le C_\sigma\epsilon d^\sigma(1+\log(x/z)).
                                                                    \tag{22.4}
\]
On a shell $s\le w-z\le2s$ ending at or before $x$, integration of $2m_x$ bounds $\int a p^2 dw$ by $C\epsilon^2 s\min(1,s/z)^{2\sigma}$. Thus Cauchy–Schwarz bounds $\int a|p|/r\,dw$ by $C\epsilon\min(1,s/z)^\sigma$. Take successive halves of $x-z$ down to zero and sum, using the damping in (22.3) and zero axis value.

Let $\lambda_0(x)=r_v(x,0)=K(x)F(x,0)$ in the original incoming label. Then $(\log\lambda_0)'=C_*(x,0)$. On $x\ge 2z$ the last identity of (22.3) and (22.4) imply
\[
 |C_*(x,z)-C_*(x,0)|
 \le C\epsilon^2 z x^{-2}(x/z)^\delta (1+\log(x/z))^2 .
\]
For this estimate integrate from zero using $\int_0^1 s^{-\delta}(1+|\log s|)^2ds\le C$ and continuity of $a,\mu,r$ in the original labels there. The displayed bound has $x$ integral at most $C\epsilon^2$ from $2z$ to 1. Thus
\[
 b(1,z)\asymp1/K(z),\qquad
 |v(z)-v(0)|\asymp z/K(z).                                         \tag{22.5}
\]
For the first comparison integrate $(\log b)_x$ from $2z$, using the estimates for $b(2z,z)$ and $\lambda_0(2z)\asymp K(z)$. Constants may now depend on the fixed regular cut $x=1$. For the second use $|v'(z)|=b(1,z)/r_v(1,z)$ with the original $r_v$ bounded above and below there. The comparison
\[
 K(w)/K(z)\le C(w/z)^{C\epsilon^2},\quad z\le w\le1               \tag{22.6}
\]
follows by integrating the $\lambda_0$ equation and bounding the ratio of $F$ values. It proves (22.5) by integration.

The trace $j(1,\cdot)$ in the original incoming label is locally little Hölder of exponent $\beta$ near the foot. Indeed in a positive-radius rectangle up to this fixed cut one has bounded $v$ derivatives of $r,\nu,\phi,\zeta$ by (20.3), and of $m$ by its constraint. The $\lambda$ equation is linear with coefficient $\nu(1-F)/(rF)$ uniformly Lipschitz in $v$ there. Hence $\lambda$ is Lipschitz by its constant initial value. The equation for $\theta$ now gives a Lipschitz change from its initial trace in $v$. Thus $j=\phi+\theta/\lambda$ has the asserted regularity. With locally Lipschitz data it is Lipschitz.


## 22.3 Oscillations on the past side

Let $I_n=[2^{-n-1},2^{-n}]$ for $n\ge0$. Put
\[
 H_n=\sup_{0<x\le1}\operatorname{osc}_{t\in I_n,\ t\le x}j(x,t),
 \qquad A_n=\sup_{t\in I_n} b(1,t)\ \operatorname{osc}_{I_n} j(1,\cdot),
\]
using zero for an empty interval. Each $H_n$ is finite by regularity away from the terminal point. We claim, for $n\ge1$,
\[
 H_n\le C A_n+C_\sigma\epsilon^2\sum_{k=0}^n 2^{-(n-k)/2}H_k .    \tag{22.7}
\]
The constant in the second term is independent of the data.

Write $z=2^{-n-1}$, $t_1,t_2\in[z,2z]$. For $x\ge4z$ in $I_k$, put $S=\sum_{i=k}^n H_i$. For every $t$ between the two labels, $|Q(x,t)|\le S$ by the radial average of $j$ and subdivision of $[t,x]$ at dyadic endpoints. In particular
\[
 |\Delta\phi|\le C (z/x)(x/z)^\delta S,\qquad
 |\Delta C_*|\le C\epsilon^2 z x^{-2}(x/z)^\delta(1+\log(x/z))^2
\]
by integrating $\phi_y$ and (22.3), using (22.4) in the second bound. Here $\Delta$ means value at $t_1$ minus value at $t_2$. Subtraction gives
\[
    (b(x,t_1)\Delta j)_x
      =b(x,t_1)\big(C_*(x,t_1)\Delta\phi-\Delta C_* Q(x,t_2)\big).
\]
Its absolute right side is at most
\[
        C\epsilon^2 z x^{-2}(x/z)^{2\delta}
                       (1+\log(x/z))^2 S .
\]
Integrate back from 1 and divide by $b(x,t_1)\ge1/2$. On each $I_k$ the integral costs at most
$C\epsilon^2 2^{-3(n-k)/4}(1+n-k)^2\sum_{i=k}^n H_i$.
Summing first over $k\le i$ gives the weights in (22.7), because the polynomial can be absorbed by $2^{(n-k)/4}$ with a uniform constant. The top term costs at most $2A_n$.

If $\max(t_1,t_2)\le x<4z$, integrate separately from $4z$ to $x$ using $j_x=-C_*Q$. For $t=t_i$ the integral of $C_*(w,t)$ from $t$ to $4z$ is at most $C_\sigma\epsilon^2$ by the same axis integral as in 22.2. The radial average now costs at most $H_n+H_{n-1}$. This proves (22.7), including the axis by continuity. No derivative estimate of the top oscillations is needed.

## 22.4 Two uses of the same inequality

Suppose (22.2) fails. By (22.5)–(22.6) and little Hölder regularity,
\[
        A_n=o(1)\,(z/K(z))^\beta/K(z)=o(1).
\]
Choose $\epsilon$ so the sum of the coefficients in the last term of (22.7), even after multiplication by $2^{(n-k)/4}$, is less than $1/2$. Taking finite running maxima shows boundedness of $H_n$. Taking the upper limit after splitting the summable kernel at a finite lag gives $\limsup H_n\le\tfrac12\limsup H_n$, hence $H_n\to0$.

For $x\in I_k$ and $t\in I_n$ with $0<t\le x$, $n\ge k$, the same radial averaging gives $|Q(x,t)|\le\sum_{i=k}^n H_i$. As $2m_y=bFQ^2$,
\[
       \mu(x,0)\le C\sum_{n\ge k}2^{-(1-\delta)(n-k)}
                                \left(\sum_{i=k}^n H_i\right)^2
                    \le C'\sup_{i\ge k}H_i^2 .
\]
Consequently $\mu(x,0)\to0$. The identity $(\log\lambda_0)'=\mu(x,0)/(xF(x,0))$ implies $K(z)^{-1}\le C_\eta z^{-\eta}$ for every $\eta>0$, by integrating from a sufficiently small fixed radius. Return to the top estimate with $\eta=\beta/(2(1+\beta))$. Now $A_n\le C 2^{-n\beta/2}$. Apply (22.7) to the weighted sequence $2^{n\beta/4}H_n$. Its running maxima are bounded by the same absorption. Thus $\mu(x,0)\le C x^{\beta/2}$ and the integral of $\mu/(x F)$ converges at zero. This contradicts the divergence of the terminal Doppler exponent in Theorem 18.

For a Lipschitz trace the same proof starts directly with $A_n\le C z/K(z)^2\to0$ by (22.6). In the second step use exponent $1$ instead of $\beta$. This gives the asserted deterministic exclusion.

## 22.5 From the past to genericity

By (22.6) the one-sided bound (13) in Section 12 holds for all late times with $p=1/2$ and some fixed $C_0$, enlarging the latter for the earlier compact part of the ray. Rescaling the incoming label by the constant factor of Section 14 changes (22.2) only by a constant. If the datum were interior to $Y\cap Z$, the perturbations of 14.3 of size $c h^\beta$ at width $h$ would remain in $Z$ for small fixed $c$. This holds also in the little Hölder case since the smooth rescaled bumps have uniformly bounded Hölder norms after multiplication by $h^\beta$ and each belongs to the little space. Their scalar endpoint integral vanishes. Section 14.2 and Theorem 12 applied at width proportional to $x/K(x)$ therefore imply $(x/K(x))^\beta\le C K(x)$ for all small $x$. This contradicts (22.2). Since the datum belongs to the relatively closed set $Y\cap Z$, it lies on its nowhere dense boundary.

In particular if all exceptional data in the chosen space satisfy (22.1), complete data contain an open dense set. No such universal geometric assumption is proved here. The periodic shell examples in 21.3 show why replacing little Hölder by full Hölder in the past-side implication (22.2) would fail. They satisfy (22.1) for $\sigma=1$ with arbitrarily small constant by (16.1)–(16.2), and at their critical exponent the ratio in (22.2) stays bounded.

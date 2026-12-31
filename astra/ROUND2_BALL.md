# 19.0 Two-sided bounds for the size of a naked exterior family

**PROVED.** Use the real massless scalar and characteristic AC conventions of [Section 18](ROUND2_ESCAPE.md). Openness here is relative to a fixed past. We make no stability claim for changes to that past.

## 19.1 The scale and hypotheses

Fix a past triangle regular on strict subtriangles, regular on the terminal incoming cone away from its vertex, with strict signs as in 18.1. Suppose it cannot extend regularly through its last center point and the radius goes to zero along the cone. Use $x=r$ on this cone, with top radius 1. Use $v=r-1$ on the exterior part of the initial outgoing cone $x=1$. Thus the original label of Section 20 is $2+2v$ and the incoming cone has $v=0$. Use
\[
 a=r_x,\quad \lambda=r_v,\quad F=1-\mu=1-2m/r,\quad
 \kappa=\lambda/F,\quad p=r\phi_x/a,\quad \theta=r\phi_v.
\]
Here $x$ decreases to the future. Subscript 0 denotes $v=0$ and $K=\kappa_0$. Then $a_0=1$, $K(1)=1/F_0(1)$ and $(\log K)'=p_0^2/x$. Require
\[
 K(0+)=0,\quad 0\le\mu_0\le e^2,\qquad
       |p_0|\le e,\qquad |\theta_0|\le e K                         \tag{19.1}
\]
for small $e>0$. All data, including continuations, belong to $X$ in the original top label. No derivatives of $p_0$ enter the estimates.

The width function is
\[
 y(z)=z/K(z),\quad 0<z\le1,\quad y_* = y(1),\qquad
 y'(z)=(1-p_0(z)^2)/K(z).
\]
It increases from zero since $K(w)/K(x)\le(w/x)^{e^2}$ for $x\le w$. Write $z(v)$ for the inverse, with $z(0)=0$. Prescribe $\theta(1,v)=\theta_0(1)+E(v)$ with $E(0)=0$. Define
\[
 \mathcal N(E)=\sup_{0<z\le1}\frac{1}{K(z)}
   \left(\frac1{y(z)}\int_0^{y(z)} |E(v)|^2\,dv\right)^{1/2}.
\]

**Theorem 19.** There is an absolute $e_*>0$ such that for $e\le e_*$ the following hold.

1. Every continuation with $\mathcal N(E)\le e$ and limiting initial mass $M<1/64$ has incomplete future null infinity. In $0<x\le1,\ 0\le v\le y_*$ one has $\mu\le C e^2$.
2. For every continuation in the $X$ closure of incomplete data, $\mathcal N(E)<\infty$. The bound near zero is uniform with common top bounds as in Theorem 12 and a fixed past.

Thus the restriction is sharp in its dependence on scale up to constants. It allows pointwise spikes with small integrated energy. Part 1 gives a nonempty relative open set in the topology with $\mathcal N$ added. Keep $\theta$ constant through $y_*$ and cut it off smoothly by $2y_*$. Its mass is $O(e^2)$ by the top constraint $m_v=F\theta^2/2$. Use this trace as base point and add changes in $X$ vanishing through the foot with finite $\mathcal N$. Completeness in the sum norm follows from uniform trace convergence under $X$ convergence and taking the supremum of the fixed-interval bounds.

**CITED comparison.** [Singh, arXiv:2210.11325](https://arxiv.org/pdf/2210.11325), opened, Theorem 2, constructs exteriors of approximately self-similar interiors. [Junbin Li, arXiv:2508.07655](https://arxiv.org/pdf/2508.07655), opened, Theorem 1.2 and discussion at the end of Section 3.3, discusses the regularity threshold for self-similar naked singularities. We test an integrated condition varying with the actual lapse, including cases with no positive power law.

## 19.2 Continuation and bootstrap

Use the equations of [Theorem 1](LEMMA_1_STRIP.md), in particular
\[
 \begin{split}
 (\log a)_v&=\kappa\mu/r,\quad (\log\kappa)_x=a p^2/r,\quad
 m_v=\theta^2/(2\kappa),\\
 p_v&=-\theta/r-\kappa\mu p/r,\qquad
 \theta_x=-a\kappa Fp/r .
 \end{split}                                                      \tag{19.2}
\]
Fix $x_{\min}>0$. On $[x_{\min},1]$ solve by 20.3, reversing the first coordinate. Existence on a sufficiently short strip follows by the cutoff and continuity argument of 18.2, now along $v=0$. We obtain estimates independent of $x_{\min}$ to continue to $v=y_*$.

Write $Z=\max(x,z(v))$. Bootstrap on a growing strip
\[
 0\le\mu\le1/8,\qquad 1/2\le\kappa/K(Z)\le2,\qquad
                  |\theta-E(v)|\le N e K(Z) .                    \tag{19.3}
\]
The first lower bound follows from $m_v\ge0$. The other inequalities start strictly for $N>2$. Constants $C$ below do not depend on $N,e,x_{\min}$. A subscript $N$ allows dependence on $N$. Take $N$ large first and then $e$ small depending on it. Under (19.3)
\[
 Z/4\le r\le3 Z,\qquad 1\le a\le (r/x)^{1/4}.
\]
Indeed for $v\le y(x)$ one has $x\le r\le x+2vK(x)$. At later $v=y(t)$ the derivative in $t$ of $r(x,y(t))$ lies between $1/4$ and 2 by the formula for $y'$. Integrate $(\log a)_v=(\mu/F)(\log r)_v$ for the last bound.

## 19.3 The part $x\ge z(v)$

Fix $0<v\le y_*$ within the bootstrap. Put $z=z(v)$. On $\max(z,x_{\min})\le w\le1$ set
\[
 X(w)=vK(w)/w,\qquad
 H(w)=\sup_{0\le s\le v}|\theta(w,s)-E(s)|/K(w)\le Ne .
\]
Here $X(w)\le(z/w)^{1-e^2}$. The rms of $\theta(w,\cdot)$ over $[0,v]$ is at most $(H(w)+e)K(w)$. Hence by integration for every $s\le v$,
\[
 |m(w,s)-m_0(w)|\le C_N e^2 vK(w),\quad
 |\mu(w,s)-\mu_0(w)|\le C_N e^2 X(w),\quad
 |a(w,s)-1|\le C_N e^2 X(w).
\]
The middle estimate uses $0\le r-w\le2vK(w)$ and the last follows from (19.2). The damped $p$ equation gives $|p|\le e+C X(w)(H(w)+e)$ by Cauchy–Schwarz. Integrating once more with this bound gives
\[
             |p(w,s)-p_0(w)|\le C X(w)(H(w)+e)+ C_N e^3 X(w).
\]
In particular the difference of $a p^2/r$ from $p_0^2/w$ is bounded by $C_N e^2 X(w)/w$. At $w=1$, $\kappa=1/F$, so the logarithm of the lapse ratio to $K(1)$ is $O_N(e^2 X(1))$. Integrating in $w$ yields
\[
 \left|\log\frac{\kappa(w,s)}{K(w)}\right|\le C_N e^2 X(w)
\]
since $\int_w^1 X(t)dt/t\le X(w)/(1-e^2)$.

Subtract the last equation of (19.2) at $s$ and at zero. The absolute difference of the right sides is at most
\[
             C K(w) X(w)\big(H(w)+e+C_N e^3\big)/w.
\]
Indeed the coefficient $a\kappa F/r$ differs from $K(w)F_0(w)/w$ by at most $C_N e^2 X(w)K(w)/w$, multiplying $p_0$ in the subtraction. At $w=1$ the difference of the traces is precisely $E(s)$. Integrating down to $x\ge\max(z,x_{\min})$ and using $K(w)X(w)/K(x)\le(z/w)^{1-2e^2}$ gives
\[
 H(x)\le e+C\int_x^1 (z/w)^{1-2e^2}(H(w)+e+C_N e^3)\,dw/w .
\]
Choose $e$ so $C_N e^2\le1$. The kernel has integral at most 2, so the exponential integral inequality gives $H(x)\le C_1 e$ independent of $N$. This inequality follows by iterating the integral, the $n$th ordered simplex contributing at most the $n$th power of the kernel integral divided by $n!$. It also gives $|p|\le C_2 e$ by the damped bound. This improves all estimates in this part for $N>2C_1$ and sufficiently small $e$.


## 19.4 The part $x\le z(v)$

For a strip through $v=y(z_{\max})$ with $z_{\max}\ge x_{\min}$ define
\[
 h(x,z)=|\theta(x,y(z))-E(y(z))|/K(z),\qquad
 B(\rho)=\sup_{\substack{x_{\min}\le x\le z\le z_{\max}\\ x/z\ge\rho}} h(x,z),
 \quad 0<\rho\le1 .
\]
Thus $B\le Ne$. For $x_{\min}\le w\le z$ integrate $p_v$ from $y(w)$ to $y(z)$ using damping. The contribution of $E$ on $y(d)\le s\le y(\min(2d,z))$ for $w\le d<z$ is at most
\[
 \frac4d \int_0^{y(\min(2d,z))}|E(s)|\,ds\le 8 e .
\]
This follows from the rms condition and $y(t)K(t)=t$. Sum over $d=2^j w<z$. The contribution of $\theta-E$ is bounded by $4\int_w^z B(w/t)\,dt/t$ by the derivative of $y$. As $B$ is nonincreasing we obtain
\[
 |p(w,y(z))|\le C e(1+\log(z/w))+ C B(w/z)\log(z/w).            \tag{19.4}
\]
Now integrate $\theta_x$ from $z$ to $x$, using Section 19.3 at $x=z$ and $a(w,y(z))\le(3z/w)^{1/4}$. After dividing by $K(z)$, taking suprema gives
\[
 B(\rho)\le C e+C\int_\rho^1 t^{-1/4}\log(1/t) B(t)\,dt .
\]
The constant absorbs the finite integral of $t^{-1/4}(1+\log(1/t))$. The same exponential integral bound gives $B\le C_3 e$ independent of $N$. Thus $|p|\le C e(1+\log(z/x))$. Integrate $(\log\kappa)_x$ at fixed $v$ from $z$ to $x$. The cost is at most
\[
              C e^2\int_0^1 t^{-1/4}(1+\log(1/t))^2 dt\le C'e^2 .
\]
Together with Section 19.3 this improves the lapse bounds.

Finally $m(x,y(x))\le C_N e^2 x$ by Section 19.3. From there to $y(z)$ the contribution of $(\theta-E)^2/\kappa$ is $O(e^2 z)$ by substitution. For $E^2/\kappa$ on the dyadic intervals used above the integral is at most
\[
        C e^2\, y(d') K(d')^2/K(d)\le C'e^2 d,\qquad d'=\min(2d,z),
\]
by monotonicity and $K(d')/K(d)\le2^{e^2}$. Summing gives $m(x,y(z))\le C_N e^2 z$, hence $\mu\le C_N' e^2$. This closes the bootstrap after fixing $N>2\max(C_1,C_3,2)$ and decreasing $e_*$.

## 19.5 Global conclusion and necessity

On each truncated strip these bounds keep the solution in a compact regular range, since $E$ is bounded for the given AC data, $K(x_{\min})>0$ and $r\ge x_{\min}$. The scalar follows by integrating $\phi_v$, and $a,p$ bound $\zeta=-ap$. The cutoff extension of 18.2 excludes an earlier endpoint. Uniqueness gives compatible strips as $x_{\min}\downarrow0$. At $v=y_*$ the radius is at least $1/4>4M$. Here $m$ is bounded by the limiting initial mass by monotonicity. Thus one can use this $M$ in place of the coarser norm bound in 18.2. The large-radius argument of 18.2 applies with lower radius $1/4$ in place of $D_0$, yielding escape for each $x>0$. It gives
\[
       a(x,\infty)\le \exp(16M) a(x,y_*)\le C x^{-1/4}.
\]
The integral in $x$ is finite. The integral in (18.1) is invariant under this reparametrization by substitution since $a=|r_x|$. No regular center is possible past the given terminal label. This proves incompleteness.

For necessity compare any indicated continuation to the constant-then-cutoff continuation of part 1. The latter is incomplete and shares the past. Section 14.2 supplies untrapped strips for the one in the closure. The hypothesis (13) in Section 12 holds at all times with $p=1/2,C_0=1$ since $p_0^2\le e^2$. Thus the rms difference at width $c y(x)$ is at most $C_c K(x)$ for a fixed sufficiently small $c>0$ and all small $x$. Given sufficiently small $z$, take $y(x)=y(z)/c$. Then $x/z\le c^{-1/(1-e^2)}$, so $K(x)/K(z)\le c^{-e^2/(1-e^2)}$. The difference is exactly $E$ on this interval. Widths bounded away from zero are harmless by continuity. This proves part 2.

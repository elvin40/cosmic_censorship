# 30.0 A mass-variance test through large compactness

**PROVED.** Use exactly the smooth or $C^k$ spherical setting, last cone and variables of [Section 27](ROUND3_RATE.md). Start at $x=x_0$ on a regular cut. For $t=\log(x_0/x)$ use $y=r/x$ and denote evaluation at that fraction of the cut by $(t,y)$. Write $H=Q^2=(\mu+r\mu_r)/F$. The quantities below use only the geometry and the choices of labels. Put
\[
 q(t,y)=\sqrt{F(t,y)} Q(t,y),\qquad M(t)^2=\int_0^1 q(t,y)^2dy=\mu(t,1).
\]
This is the mass side of the variance identity (23.3).

## 30.1 The operator

For $0\le s\le t$, let $w=x_0e^{-s}$. At fraction $z$ of the $t$ cut follow the same incoming label back to the $s$ cut, to fraction $p(z)$. Thus
\[
 p(z)=r(w,v(x,xz))/w,\qquad
 p'(z)=x b(s,p(z))/(w b(t,z)),
\]
where $v(x,R)$ inverts radius on the $x$ cut. This is an increasing diffeomorphism onto $[p(0),1]$. Use
\[
 (A(t,s)g)(y)=
 \frac{x\sqrt{F(t,y)}}{w y}\int_0^y z
 \left(\frac{b(s,p(z))}{b(t,z)}\right)^2
 \frac{a(s,p(z))(H-3\mu)(s,p(z))}{p(z)^2 F(s,p(z))^{3/2}}\,
 g(p(z))\,dz .                                                   \tag{30.1}
\]
Let $\mathcal A_L$ on $L^2([0,L]\times[0,1])$ be the time integral from $s=0$ to $t$ of $A(t,s)$ applied to $g(s,\cdot)$. Define
\[
 W_L=\sup_{\|g\|_2=1}\langle g,\mathcal A_Lg\rangle,\qquad
 B(t,y)=\frac{x\sqrt{F(t,y)}}{y}\int_0^y z
            \left(\frac{b(0,p(z))}{b(t,z)}\right)^2 dz ,
\]
where $p$ in $B$ uses $s=0$. All spaces are real. In particular the first quantity tests the symmetric part, retaining the signs of $H-3\mu$.

**Theorem 30.** If $B$ is square integrable on the infinite strip, each incomplete datum satisfies
\[
                    \lim_{L\to\infty} W_L\ \ge\ 1.                \tag{30.2}
\]
In fact the same bound applies to the restriction with both times after any fixed $S$, provided $B$ is square integrable there. Thus no finite episode by itself counts. A single sufficient condition ruling out incompleteness is
\[
       \lim_{S\to\infty}\sup_{L>S} W_{[S,L]}
                  +\lim_{S\to\infty}\|B\|_{L^2([S,\infty)\times[0,1])}<1 .
                                                                    \tag{30.3}
\]
Either term is allowed to be infinite. This test does not require small pointwise compactness on any of the late cuts. The condition on $B$ holds, for example, if $\inf_y b(t,y)\ge c x^\alpha$ with $\alpha<1/2$ by direct substitution. No converse is asserted.


## 30.2 Proof

On any finite strip the estimates of 27.2 give $J$ bounded, $Q=O(r)$ and $\mu=O(r^2)$ uniformly. Thus (30.1) has bounded coefficients after the indicated removal at zero. In particular $z/y\le1$, and $p'$ and its reciprocal are bounded on this strip. Changing variables to $p$ gives a bounded measurable kernel in the four variables. All operators on finite strips are therefore bounded by Cauchy–Schwarz. Zero extension of test functions shows the supremum is nondecreasing under enlargement of a strip. It is nonnegative by testing unit functions supported in arbitrarily short time intervals, where the bounded kernel gives a pairing tending to zero.

By (27.2) and $b_x/b=a\mu/(rF)$ at fixed incoming label,
\[
             (b^2 J)_x=b^2 a(3\mu-H)Q/(r^2F).
\]
Integrate from the initial cut to $x$, changing variables by $dw=-w\,ds$. Divide by $b(t,z)^2$, insert in $Q(t,y)=x y^{-1}\int_0^y z J(t,z)\,dz$ and multiply by $\sqrt F$. This yields exactly
\[
                 q=I+\mathcal A_L q,\qquad
                 |I|\le \sup |J(0,\cdot)| B .
\]
The reversal of sign in (30.1) comes from $dw$. The same identity holds starting at $S$ with a new $I_S$. For fixed $S$, $|I_S|\le C_S B$, since the derivative on that cut is bounded and the ratio of $b$ there to its initial value at the same label is at most one. Thus square integrability suffices for every fixed restart.

By [Theorem 18](ROUND2_ESCAPE.md), $\int_0^\infty\mu(t,1)/F(t,1)\,dt=\infty$ from the equation for $b$. In fact $\int_0^\infty M^2dt=\infty$. Otherwise $\mu_t(t,1)=\mu(t,1)-F(t,1)p_{\rm in}^2\le\mu(t,1)$ with $p_{\rm in}=r\phi_x/a$ would imply $\mu(t,1)\to0$, since the integral on $[t-1,t]$ is at least $(1-e^{-1})\mu(t,1)$. Then $\mu/F\le 2\mu$ eventually, a contradiction.

Pair the restarted equation with $q$ on $[S,L]$. It gives
\[
        W_{[S,L]}\ge 1-\|I_S\|_2/\|q\|_2
\]
as soon as the denominator is positive. Let $L\to\infty$. This proves both conclusions, since the tail norm of $B$ is either zero in the limit or infinite. The same proof needs only $\|I_S\|_2=o(\|q\|_2)$ for each fixed $S$.


## 30.3 Removing the leading data from the test

**PROVED.** For smooth data let $N\ge0$ be any fixed integer. Define $P_t$ to be orthogonal projection on the span of the $N+1$ functions obtained by inserting $(V-v(x,xz))^i$ in the integral for $B$, for $0\le i\le N$. Let $D_t=1-P_t$ and $h(t)=V-u(x)$. Here $v$ denotes the original incoming label. Let $\widetilde W_{[S,L]}$ be the same supremum as before with $D_t A(t,s)$ instead of $A(t,s)$. Define a geometric number
\[
 \sigma(t)=1-\sup_{\|g\|=1,\,g\in\mathrm{ran}\,P_t}
          \frac{\big(\int_0^1 |g|\sqrt{FH}\,dy\big)^2}{M(t)^2}
\]
when $M(t)>0$, and set it to one otherwise. Then $0\le\sigma\le1$. For each incomplete datum with $h^{N+1}B$ square integrable,
\[
 \lim_{S\to\infty}\sup_{L>S}\widetilde W_{[S,L]}
 \ \ge\
 \limsup_{L\to\infty}
 \frac{\int_0^L\sigma(t)M(t)^2dt}{\int_0^L M(t)^2dt}.              \tag{30.4}
\]
Thus even a divergent leading forcing need not spoil the test. For instance if $h\le Cx^\delta$, $\delta>0$, and $b\ge c x^\alpha$ uniformly on each cut for any finite $\alpha$, take $1-2\alpha+(N+1)\delta>0$. No smallness of $\alpha$ is needed. This removes a rate barrier in the test, without estimating the operator on that regime.

**Proof.** The spanning functions depend continuously on time on compact intervals and are independent. Indeed a vanishing linear combination gives a vanishing indefinite integral in $y$. Differentiation on $0<y<1$ forces the polynomial to vanish on an interval. The invertible Gram matrix gives continuous projections and the supremum over the unit sphere is measurable by a continuous orthonormal frame. For each fixed $S$ the incoming function $b(S,v)^2 J(S,v)/b(0,v)^2$ is smooth near $V$ in the original labels. Only positive radii are involved along this compact terminal segment. For detail, the original equations for $j,b$ in 27.2 start with smooth data. Given continuous $v$ derivatives through order $k$ of $j,b$ on a small rectangle up to $V$, the radial equations for $\phi,\mu,a,r$ give order $k+1$ there, by direct integration in $v$. The linear equations $b_x=b C_*$ and $j_x=-C_*(j-\phi)$ with these coefficients give order $k+1$ by the integrating factor formula. Induction from continuity suffices. Start the cut at the initial cone or use the entire positive-radius segment back to that cone in this argument.

For large $t$ use the Taylor polynomial at $V$ through degree $N$ of this incoming function. Its entire contribution to $I_S$ lies in $\mathrm{ran}\,P_t$. The error is bounded by $C_S h^{N+1}B$ pointwise before projection. Orthogonality gives $D I_S$ square integrable, including the omitted finite interval by boundedness. Now $\|D_t q\|^2=M^2-\|P_t q\|^2\ge\sigma M^2$ by the dual characterization of the norm and $|q|=\sqrt{FH}$. Pair the projected equation with $q$ and divide by $\int_S^L M^2$. The forcing contribution tends to zero by Cauchy–Schwarz as before. Removing the fixed initial interval from the quotient does not change its upper limit since $M^2$ has infinite integral. This proves (30.4).



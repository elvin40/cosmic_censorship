# 23.0 A uniform compactness alternative for rough data

**PROVED.** This strengthens [Section 22](ROUND2_PAST.md). We give the proof independently of the weighted oscillation estimate. In particular we drop all extra decay hypotheses at the axis.

## 23.1 Statement

Use the four-dimensional uncharged spherical Einstein real massless scalar characteristic problem, zero cosmological constant, AC regularity and completeness as in Sections 18 and 20. On the last incoming cone of an incomplete datum use $x=r$, constant along outgoing rays. Write $\mu=2m/r$. Keep the original incoming label $v$ and $K(x)=r_v/(1-\mu)$ on the last cone $v=V$.

**Theorem 23.** There is an absolute $\epsilon_*>0$ with the following property. Suppose
\[
                    \sup_{0<x\le x_0,\ u(x)\le v\le V}\mu
                                  \le\epsilon_*^2                 \tag{23.1}
\]
for some $x_0>0$. Write $f=r\phi_v$ on the initial ray. If for some $0<\beta<1$
\[
            |f(V-t)-f(V)|=o(t^\beta)\quad(t\downarrow0),
\]
then
\[
                   \limsup_{x\downarrow0}
                   \frac{(x/K(x))^\beta}{K(x)}=\infty .           \tag{23.2}
\]
Even a one-sided Lipschitz bound $|f(V-t)-f(V)|\le Ct$ at $V$ precludes (23.1) for an incomplete solution.

For the full spaces $Y$ of 22.1, including $X$ with local $W^{1,q}$ for any $1<q<\infty$, all incomplete data satisfying (23.1) therefore lie on a single closed nowhere dense set in $Y$. This is generic exclusion in the full topology. No restriction on neighboring solutions is required. In particular away from that set every incomplete solution must have spheres with $\mu>\epsilon_*^2$ arbitrarily late inside its last center cone.

**CITED comparison.** See [Section 22.1](ROUND2_PAST.md) for An, Chen and Singh, Theorems 1.1–1.3, opened. Here we obtain no explicit optimal constant. We use the AC reduction of Section 18. For rough data the uniform compactness bound alone does not give regular extension, as Section 16 shows.

## 23.2 Coordinates and the mass on a cut

Rescale lengths so the cut $x_0$ has radius 1, moving it to a later cut first if needed. Write $t=V-v$ and let $t=T(x)$ be the regular center of the outgoing cone labeled by $x$. Thus $0\le t\le T(x)$ and $T$ is increasing, with $T(0+)=0$. Use $a=r_x>0$, $b=r_v>0$, $F=1-\mu$, $p=r\phi_x/a$, $Q=r\phi_v/b$, $j=\phi+Q$, $C_*=a\mu/(rF)$. The identities (22.3) still hold with $y=v$, so a derivative in $t$ has the opposite sign. In particular
\[
 a(x,0)=1,\quad (\log a)_v=b\mu/(rF),\quad
 (\log b)_x=C_*,\quad 2m_x=aFp^2,\quad 2m_v=bFQ^2 .
\]
Take $\epsilon=\epsilon_*$ small, $\delta=\epsilon^2/(1-\epsilon^2)$. At any point of this triangle,
\[
          (r/x)^\delta\le a\le1,\qquad
          \mu(x,t)\le\min(\epsilon^2,x M(x)^2/r),\qquad
          M(x)=\sqrt{\mu(x,0)}.
\]
These follow by integrating $\log a$ in radius up to $x$, and by mass monotonicity. In the proof all constants are absolute unless subscripted or explicitly allowed to depend on the regular cut. We decrease $\epsilon_*$ finitely many times.

For any constant $c$,
\[
 x M(x)^2=\int_0^x F Q^2 dr\le\int_0^x Q^2dr
     =\int_0^x(j-c)^2dr-x(\phi(x,0)-c)^2.                         \tag{23.3}
\]
Indeed $\partial_r[r(\phi-c)^2]=(j-c)^2-Q^2$ along a fixed outgoing cone, with zero boundary term at the regular center. Here $dr$ in integrals is positive radial measure, equal to $b(x,t)dt$ when integrating in $t$ from zero to $T(x)$. It suffices to control the distance of $j$ from a constant. This choice permits an $L^2$ argument through the axis.

## 23.3 Transferring to a larger cut

Fix $0<x\le1/4$. On $x\le w\le1$ let $s(w)=r(w,T(x))$, so $s(x)=0$, $s'=a(w,T(x))$. Then
\[
 s(w)^{1-\delta}\ge w^{1-\delta}-x^{1-\delta}.
\]
Integrate the lower bound $s'\ge(s/w)^\delta$ first away from $x$ and take the limit. In particular $r(w,t)\ge c w$ for $w\ge4x$ and $0\le t\le T(x)$. Also $s(w)\le w-x$ by $a\le1$.

We claim
\[
 \|j(x,\cdot)-j(4x,\cdot)\|_{L^2(b(x,t)dt)}
              \le C\epsilon^2\sqrt x\, U,\qquad
                 U=\sup_{x\le w\le4x}M(w),                        \tag{23.4}
\]
on the interval $0\le t\le T(x)$. If $U=0$ this follows directly from $j_w=-C_*Q$. Otherwise let $\rho=4xU^2/\epsilon^2$. At each such $w$ integrate the sharper bound on $\mu$ using $w M(w)^2\le\epsilon^2\rho$. This gives
\[
 s'(w)\ge e^{-\delta}\min(1,(s(w)/\rho)^\delta)
\]
since the part of $\int_s^w\mu\,dr/(r F)$ above $\rho$ is at most $\delta$. As $b(x,t)\le b(w,t)$, $a\le1$ and $F\ge1/2$, we have
\[
 \|j_w(w,\cdot)\|_{L^2(b(x,t)dt)}^2
       \le C\int_{s(w)}^w(\mu/r)^2 dm
       \le C\min\left(\frac{\epsilon^6}{s(w)},
                           \frac{(xU^2)^3}{s(w)^4}\right).
\]
Here $dm=F Q^2 dr/2$ along the $w$ cut. For the first bound split at consecutive doublings of $s(w)$, use $\mu\le\epsilon^2$ and $m\le\epsilon^2 r/2$, and sum the geometric series. For the second use $m\le2xU^2$ throughout. Integrate the square root in $w$ and change variable to $s$. On $s\le\rho$ the cost is at most
$C\epsilon^3\int_0^\rho s^{-1/2}(\rho/s)^\delta ds\le C'\epsilon^3\sqrt\rho$
since $\delta<1/4$. Above $\rho$ it is at most $C(xU^2)^{3/2}/\rho$. Both bounds give (23.4) by the triangle inequality for integrals. This argument uses only regular cuts at fixed $x>0$. One can integrate first from $w>x$ and pass to $x$ by continuity.

## 23.4 Comparison of labels far from the axis

On $[0,T(x)]$ put $dP=b(4x,t)dt/D$ with $D=4x-s(4x)\in[x,4x]$. For $w\ge4x$ the bound $C_*\le C\epsilon^2/w$ gives
\[
 b(w,t)\le(w/(4x))^\eta b(4x,t),\qquad \eta=C\epsilon^2\le1/8 .
\]
Let $I_k=[2^{-k-1},2^{-k}]$, $M_k=\sup_{I_k} M$. For $x\in I_n$, $w\in I_k$, $w\ge4x$, put $S_{kn}=\sum_{i=k}^n M_i$. Then
\[
                \|Q(w,\cdot)\|_{L^2(P)}\le C S_{kn}.              \tag{23.5}
\]
At $4x$ this follows from the mass constraint and $D\ge x$. From there solve $Q_w+C_*Q=-ap/r$ with nonnegative damping. On each dyadic subinterval $[w_1,w_2]\subset I_i\cap[4x,w]$, at fixed $t$,
\[
 \int_{w_1}^{w_2} a|p|/r\,dw'
 \le\left(\int a p^2 dw'\right)^{1/2}
      \left(\int a/r^2 dw'\right)^{1/2}
 \le C\sqrt{m(w_2,t)/w_1}\le C M_i.
\]
The unmarked integrals have the same endpoints. Summation proves (23.5).

By integrating $(C_*)_v=ab(Q^2-2\mu)/(r^2 F)$ and $\phi_v=bQ/r$ over this interval of labels,
\[
 \begin{aligned}
 \operatorname{osc} C_*(w,\cdot)&\le
     C\epsilon^2 x w^{-2}(w/x)^\eta(1+\log(w/x))^2,\\
 \operatorname{osc}\phi(w,\cdot)&\le C(x/w)(w/x)^\eta S_{kn}.
 \end{aligned}                                                    \tag{23.6}
\]
Use $S_{kn}\le C\epsilon(1+\log(w/x))$ in the first estimate. Its integral from $4x$ to 1 is at most $C\epsilon^2$. Hence integrating $(\log b)_w=C_*$ and using the positive upper and lower bounds for $b(1,t)$ near zero gives, uniformly for small $x$,
\[
           b(4x,t)\asymp b(4x,0)\asymp K(x),\qquad
                       T(x)\asymp x/K(x).                         \tag{23.7}
\]
The constants here may depend on the cut at 1. The second comparison for $b$ uses $b(x,0)=K(x)F(x,0)$ and $\int_x^{4x} C_*(w,0)dw\le\delta\log4$. The comparison for $T$ follows from the bounds on $D$.


## 23.5 Closing the argument

For two labels $t_1,t_2$ in the interval, write $\Delta$ for their difference operator. Subtract $j_w=-C_*Q$ to obtain
\[
       (b(w,t_1)\Delta j)_w
              =b(w,t_1)\big(C_*(w,t_1)\Delta\phi-\Delta C_* Q(w,t_2)\big).
\]
Integrate from 1 back to $4x$ and divide by $b(4x,t_1)$. Use the $L^2(P\times P)$ norm of pairs. The top term is bounded by
\[
 A(x)=\sup_{0\le t\le T(x)}\frac{b(1,t)}{b(4x,t)}
                \operatorname{osc}_{[0,T(x)]}j(1,\cdot).
\]
Equations (23.5)–(23.6) bound the integrand after division in this norm by
\[
       C\epsilon^2 x w^{-2}(w/x)^{2\eta}(1+\log(w/x))^2 S_{kn}.
\]
Importantly this term uses the ratio at the **same** label, bounded by $(w/(4x))^\eta$ with no cut-dependent constant. Integration over $I_k$ costs at most
$C\epsilon^2 2^{-3(n-k)/4}(1+n-k)^2 S_{kn}$.
Sum in $k$ and reverse the order of the two sums, absorbing the polynomial by a constant times $2^{(n-k)/4}$. This bounds the pair norm at $4x$ by
\[
                A(x)+ C\epsilon^2\sum_{i=0}^n 2^{-(n-i)/2}M_i .
\]
Choose $c$ to be the $P$ mean of $j(4x,\cdot)$. Its $L^2(P)$ distance from $c$ is at most the pair norm by averaging. Transfer this bound to $L^2(b(x,t)dt)$ at cost at most $\sqrt D\le2\sqrt x$, since $b$ increases in $w$. Combining (23.3)–(23.4) and dividing by $\sqrt x$ gives for $n\ge2$
\[
        M_n\le 2\sup_{x\in I_n} A(x)
                    +C\epsilon^2\sum_{i=0}^n 2^{-(n-i)/2}M_i .    \tag{23.8}
\]
The term $U$ of (23.4) is covered by the last three dyadic terms. All constants multiplying $\epsilon^2$ are absolute.

At the regular cut 1 the same rectangle argument as in 22.2 gives
$|j(1,t)-j(1,0)|=o(t^\beta)$. Only the difference to zero is needed, since the oscillation on $[0,T]$ is at most twice the largest such difference. If (23.2) fails, (23.7) therefore yields $A(x)=o(1)$. In the Lipschitz case we have directly $A(x)\le C x/K(x)^2\to0$ since $b(x,0)\ge b(1,0)x^\delta$.

Choose $\epsilon_*$ small enough that the kernel in (23.8) has sum below $1/2$ even with the extra weights $2^{(n-i)/4}$. Since $M_n\le\epsilon$, split at a finite lag and take upper limits to get $M_n\to0$. It follows from $(\log b(x,0))_x=\mu(x,0)/(x F(x,0))$ that $1/K(x)\le C_\gamma x^{-\gamma}$ for every $\gamma>0$. Indeed integrate from a fixed radius below which $\mu/F\le\gamma$. Use $\gamma=\beta/(2(1+\beta))$ in (23.7) to improve $A(x)$ to $O(x^{\beta/2})$. In the Lipschitz case use $\beta=1$ in this step. Multiply (23.8) by $2^{n\beta/4}$ and take finite running maxima. The weighted sum below $1/2$ gives uniformly bounded maxima, including the first two finite terms. Hence $\mu(x,0)=O(x^{\beta/2})$. Now $\int_0^1 \mu(x,0)\,dx/(xF(x,0))$ is finite, contradicting Theorem 18. This proves (23.2) and the deterministic Lipschitz assertion.

Finally $K(w)/K(x)\le(1-\epsilon^2)^{-1}(w/x)^\delta$ for $x\le w\le1$ by the same equation. This is (13) of Theorem 12 with a fixed constant enlarged to account for the preceding compact part of the last cone. The bump and relative-boundary proof of 22.5 applies verbatim and gives the asserted generic exclusion.

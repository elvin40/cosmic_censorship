# 37.0 Strict ordering of the last escaping label

**PROVED.** Use the entire initial cones, matter model, coordinates and normalization of [Theorem 36](ROUND3_EXTERIOR.md). Put $q=1-e^{-z}$, $z=s^2$. This proof is local in $q$ near any fixed $0<q_*<1$. Constants can be chosen on a closed neighborhood and then on any compact subinterval of $(0,1)$ by finite covering. No uniformity as $q\downarrow0$ is claimed.

## 37.1 Statement

**Theorem 37.** Fix $0<z_0<z_1<\infty$. For every sufficiently thin pulse of Section 36 the last escaping label is continuously differentiable on this interval in squared amplitude, and
\[
             \frac{d}{dz}U_{\sqrt z}=-e^{-z}+O_{z_0,z_1}(\epsilon).
                                                                    \tag{37.1}
\]
In particular it is strictly decreasing there, uniformly over the smooth pulse shapes. This is an ordering of event horizon labels. It is not an ordering of every pointwise expansion in the spacetime.

## 37.2 Coordinates regular at the horizon

Write $\delta=\sqrt\epsilon$, $a=-r_u$, $\lambda=r_v=\kappa F$, $F=1-2m/r$ in the original null coordinates. On $v\ge1$ use $(v,r)$, with $r$ increasing towards smaller $u$. Let $D=\partial_v+\lambda\partial_r$ and $w=P/a$ with $P=r\phi_u/s$ and $\Theta=r\phi_v/s$ in the original labels. Subscripts on functions of $(v,r)$ below refer to these new independent variables. The equations are
\[
\begin{aligned}
  m_r &= z F w^2/2, &(\log\kappa)_r &= z w^2/r, &
         \lambda_r&=\gamma=2m\kappa/r^2,\\
  \Theta_r &=\lambda w/r,&
  Dw&=\Theta/r-\gamma w,& Dm&=z\Theta^2/(2\kappa).
\end{aligned}                                                       \tag{37.2}
\]
In fact the $v$ constraint of Section 35 is the derivative along fixed $u$. The other formulas follow by division of $u$ derivatives by $-a$ and $Da=a\gamma$. In particular
\[
 \Theta(v,r)=\Theta(v,v)-\int_r^v\lambda(v,t)w(v,t)\,dt/t .
\]
The edge values at $r=v$ are the original initial data, with $\kappa(v,v)=1/F(v,v)$, $\lambda(v,v)=1$ and $|\Theta(v,v)|\le\delta/v$ independent of $q$.

Take $c<q_*$ sufficiently close to $q_*$ and restrict $q$ sufficiently near $q_*$ so that $c<q$ and $q-c$ is bounded below by a positive constant. We will shrink these choices finitely many times. At $v=1$, $c\le r\le1$, the solution of 35.2 is available by choosing $B_1>1-c$ and slightly enlarging it within $(0,1)$. It has
\[
           |w|+|w_r|+|w_q|\le C\delta,\quad
          2m=q+O(\epsilon),\quad r(u,1)=1-u+O(\epsilon).           \tag{37.3}
\]
Here and below $q$ derivatives of fields in radius coordinates are at fixed $(v,r)$. For (37.3), $P=O(\delta)$ with its parameter derivative. Its $u$ derivative is $O(\delta)$ by differentiating the integral for $P$ in (35.3). The $u$ derivatives of $r,m,\kappa,\Theta-H$ are bounded there by that system and $a_u$ is bounded by differentiating its integral. Changing $u$ to $r$ costs a bounded reciprocal $1/a$. The last error in (37.3) has first $u,q$ derivatives $O(\epsilon)$ by 35.2. The initial mass on $r=v$ satisfies $2m(v,v)=q+O(\epsilon)$ with first $q$ derivative of the error also $O(\epsilon)$ by 36.2.

## 37.3 Uniform exterior and a small inner collar

We prove existence on $v\ge1,\ c\le r\le v$, with
\[
  2m=q+O(\epsilon),\qquad \kappa=(1-q/v)^{-1}+O(\epsilon),
  \qquad \sup |w|+\|w(v,\cdot)\|_{L^2(c,v)}\le C\delta .           \tag{37.4}
\]
Begin on any interval where $|2m-q|\le\eta$, $|\kappa-(1-q/v)^{-1}|\le\eta$, with $\eta$ sufficiently small compared to $q-c$ and $1-q$. In particular $m,\kappa$ stay between positive constants and $\lambda(v,c)<0$. Local existence follows by continuing the original solution across $v=1$ on compact rectangles from the initial cone and the previous cut. A continuation argument with this outflow boundary is given below.

At the root $r=\rho(v)$ of $F=0$, $\lambda_r=\gamma>0$. There is exactly one such root between $c$ and $v$. At the root $m_r=0$, hence
\[
             \rho'=z\Theta(v,\rho)^2/\kappa(v,\rho)\ge0
\]
by (37.2). Since $\rho(1)=q+O(\epsilon)$, and $2m(v,v)=q+O(\epsilon)$ bounds $\rho$ from above by $m_r\ge0$ outside the root, $\rho=q+O(\epsilon)$. Also
\[
             \int_\rho^v F w^2dr\le C\epsilon .
\]
Thus for $r\ge\rho$, Cauchy–Schwarz in the integral for $\Theta$ gives
\[
                |\Theta(v,r)|\le C\delta/\sqrt r.
\]
Indeed $\lambda=\kappa F$ and $\int_r^v F\,dt/t^2\le1/r$ there.

On $c\le r\le\rho$ the added integral costs at most $C(\rho-c)^2\sup_{[c,\rho]}|w|$, since $|\lambda|\le C|\rho-r|$. On this collar $\gamma$ has a fixed positive lower bound. All constants in these two observations can be chosen using only a fixed compact neighborhood of $q_*$, independently of a further decrease of $q-c$. Along a characteristic $r'=\lambda$ through the collar the damping term in $Dw$ therefore controls this added integral. Explicitly on $r\ge2$, $\lambda\ge c_1>0$ after taking $\eta$ small, and $\int r^{-3/2}dv$ along such a segment is bounded by $2/(c_1\sqrt 2)$. The characteristic cannot return below 2. Below 2 the damping has a uniform lower bound $c_2>0$. From $v=1$ up to any finite time the supremum of $|w|$ on $r\le2$ is at most
\[
 C\delta+C c_2^{-1}\sup_v(\rho-c)^2
                     \sup_{r\le2}|w| .
\]
This follows by integrating the damped equation on each characteristic, which starts at $v=1$ by the outward sign at $c$ and tangency at $r=v$. Choose the collar thin enough to absorb the second term. Above 2 the integrable bound gives the same $O(\delta)$ estimate. Now $F$ has a uniform lower bound above 2, so the integrated flux estimate there and the pointwise bound below 2 yield $\int_c^v w^2dr\le C\epsilon$. Integrating the radial equations for $m,\kappa$ proves (37.4), improving the two bootstrap bounds for small widths.


For the continuation in detail, at any finite $v_0$ take all original outgoing labels from zero to the one at $r=c$ there. If $v_0=1$ the left data were just constructed. On increasing $v$ for a short interval use the evolution of 2.2. Transport $r,m,\kappa,\Theta$ in $u$ by (35.3), with
\[
   a=a(u,v_0)\exp\int_{v_0}^v 2\kappa m/r^2,\qquad
   P=P(u,v_0)+\int_{v_0}^v a\Theta/r.
\]
The left values at $v_0$ of all four transported fields then match by ordinary uniqueness in $u$. The defects for the two $v$ constraints are exactly those of 2.2 since the same differential equations hold.

To make uniformity explicit, argue as follows. Up to any proposed finite terminal time, $r,a,\kappa$ and their inverses are bounded on the retained region by the bootstrap, $r\ge c$ and integration of $a_v=a\gamma$ from $v=1$. Each characteristic stays in the region backwards. Also $m,P,\Theta$ are bounded. On a slightly larger compact range of the four transported variables the $u$ right sides are uniformly Lipschitz by the integral formulas. For the solution on a strip of width $\sigma$ subtract the solution constant in $v$ equal to the left data. The integral terms contribute errors bounded by $C\sigma$ in the vector field. The initial values at $u=0$ differ by at most $C\sigma$ for fixed smooth data on a bounded $v$ interval. Integrating in $u$ over length at most 1 yields an $O(\sigma)$ difference by the exponential integral inequality. Thus the strip exists with width independent of $v_0$ up to that finite time, by local contraction and restart as in 2.2. The last original label enters $r<c$ since $\lambda(v_0,c)$ is strictly negative with a fixed margin. Keeping only $r\ge c$ gives the continuation, and the improved bootstrap bounds persist by continuity. The differential equations preserve smoothness for each fixed profile by the same differentiated integral argument as 2.2. On finite strips the same construction gives smooth parameter dependence locally by 35.2. For points on $r=c$ one may keep the small extra margin across that edge using the construction from the preceding strip. At $v=1$ the original pulse rectangle already has a margin. The inverse label is smooth since $a>0$. This proves global validity of (37.2)–(37.4) on this region.



## 37.4 The derivative at fixed radius

All norms in this subsection are $L^2([c,v],dr)$ unless indicated otherwise. For any smooth $f$ on the region,
\[
  \tfrac12(\|f\|^2)'=\int_c^v (f Df+\tfrac12\gamma f^2)dr
                               +\tfrac12\lambda(v,c) f(v,c)^2 .
\]
This is integration by parts using $\lambda(v,v)=1$. For $f=w_r$,
\[
       D w_r=-2\gamma w_r+\lambda w/r^2-\Theta/r^2-\gamma_r w.
\]
All terms after the first have joint norm at most $C\delta$ by (37.4), the bounds on $\Theta$ and $\gamma_r=\partial_r(2m\kappa/r^2)=O(r^{-2})$ by (37.2). Dropping the nonpositive terms gives $\|w_r\|\le C\delta(1+v)$. Here and in the next norm inequality one can differentiate $\sqrt{\|f\|^2+\tau^2}$ and then let $\tau$ decrease to zero.

Now take $f=w_q$, $N=\|f\|$. The radial constraints and the initial mass estimate give
\[
 \sup_{c\le r\le v}
 \left(|2m_q-1|+
    |\kappa_q-\partial_q(1-q/v)^{-1}|\right)
                     \le C(\epsilon+\delta N).                    \tag{37.5}
\]
Indeed differentiation of $m_r$ gives terms bounded by $C[(1+|m_q|)w^2+|wf|]$. Integration costs at most $C(\epsilon+\epsilon\sup |m_q|+\delta N)$, allowing absorption. For $\log\kappa$ the differentiated integral costs at most $C(\epsilon+\delta N)$ and the edge $\kappa(v,v)$ follows from the top mass. Multiplication by $\kappa$ and (37.4) give (37.5). Thus with $\bar\lambda(v,r)=(1-q/r)/(1-q/v)$ in fixed-radius coordinates,
\[
       |\lambda_q-\bar\lambda_q|\le C(\epsilon+\delta N),
       \qquad |\lambda_q|+r^2|\gamma_q|\le C(1+\delta N).
\]

The differentiated scalar equation is
\[
 D f=-\gamma f-\frac1r\int_r^v\lambda(v,t) f(v,t)\frac{dt}{t}
     -\frac1r\int_r^v\lambda_q(v,t)w(v,t)\frac{dt}{t}
     -\gamma_q w-\lambda_q w_r .
\]
The second term has absolute pairing with $f$ at most
\[
       \frac12\left(\int_c^v |f|\,dr/r\right)^2\le N^2/(2c),
\]
since $|\lambda|\le1$ by monotonicity in $r$, its top value and the thin collar. The latter ensures $|\lambda(v,c)|<1$ by the bound on $\gamma$ and $\rho-c$. The next integral has norm at most $C\delta(1+\delta N)$ by Cauchy–Schwarz with $1/r$ in $L^2$. For the last term we use a weighted estimate. Set $G=\lambda w/r^2-\Theta/r^2-\gamma_r w$. For $r\ge2$ integrate along characteristics, using $|G|\le C\delta/r^2$ and $\lambda\ge c_1$. On $c\le r\le2$ damping and bounded forcing already give $|w_r|\le C\delta$ from (37.3). These pointwise estimates alone also do not control the full norm. For the far region use (37.5) more precisely:
\[
            |\lambda_q(v,r)|\le C(1+\delta N)/r .                 \tag{37.6}
\]
Indeed the $\log\kappa$ integral from $r$ to $v$ gains $1/r$ on every differentiated term, its top derivative is $O(1/v)$, and $F_q=-2m_q/r$. Therefore the uniform **weighted** bound $\|w_r/r\|\le C\delta$ from the pointwise estimates suffices. We require no uniform unweighted bound.



Consequently
\[
            N'\le (1/(2c)+C\epsilon)N+C\delta .
\]
Choose $c$ sufficiently close to $q_*$, then $\epsilon$ sufficiently small, so the coefficient is less than $\sigma=3/(4q_*)$. Since $N(1)\le C\delta$,
\[
        N(v)\le C\delta e^{\sigma(v-1)},\qquad
        |\lambda_q-\bar\lambda_q|\le C\epsilon e^{\sigma(v-1)} .    \tag{37.7}
\]

## 37.5 Backward rays and identification

For $T>1$ solve $R_T'=\lambda(v,R_T)$ backwards from $R_T(T)=q$. By (37.4), at $q\pm C_0\epsilon$ the signs of $\lambda$ are strictly positive at the upper and strictly negative at the lower barrier, with $C_0$ fixed sufficiently large. The barriers are strictly between $c$ and 1. Thus the solutions stay in this band. There
\[
    \gamma\ge\beta=7/(8q_*),\qquad
    |\lambda_q+\gamma|\le C\epsilon e^{\sigma(v-1)}
\]
after shrinking the neighborhood of $q_*$ and taking sufficiently small width. The first bound uses $\kappa=(1-q/v)^{-1}+O(\epsilon)\ge1-O(\epsilon)$ and $2m=q+O(\epsilon)$. For the second use (37.7) and $\gamma=\bar\lambda_r+O(\epsilon)$, noting $\bar\lambda_q+\bar\lambda_r=0$ at $r=q$ with bounded radial derivative throughout the band.

Differences of two such terminal-value solutions shrink backwards by at least the factor $e^{-\beta(T-v)}$ on the common interval ending at the earlier $T$, by the mean value equation. Thus a limiting ray $R(v)$ exists locally uniformly, also uniformly in $q$ on our neighborhood. It solves the same equation by passing to the integral and stays in the band. For $Y_T=\partial_q R_T-1$ one has $Y_T(T)=0$ and
\[
       Y_T'=\gamma(v,R_T)Y_T+(\gamma+\lambda_q)(v,R_T).
\]
Integrating backwards gives
\[
    Y_T(1)=-\int_1^T
       \exp\left(-\int_1^v\gamma(l,R_T(l))dl\right)
                       (\gamma+\lambda_q)(v,R_T(v))\,dv .
\]
The integrand is bounded by $C\epsilon e^{-(\beta-\sigma)(v-1)}$ with $\beta>\sigma$. It converges uniformly on every compact interval by smooth dependence of the fields there. Thus the derivatives at 1 converge uniformly, and their limit differs from 1 by $O(\epsilon)$. Integrating these derivatives in $q$ and taking limits proves $R(1)$ is continuously differentiable with that derivative.

Let $u_H$ be the original label of $R(1)$, so $r(u_H,1)=R(1)$ in original coordinates. We check that $U_s=u_H$. At every finite $v\ge1$, $\lambda(v,R(v))\ge0$. Indeed a negative value makes $R$ decrease, while the root $\rho$ is nondecreasing. Then $R$ remains strictly below the root and must leave the band in finite time by the positive lower bound on $\gamma$ there and near the root, a contradiction. Every original ray with $u<u_H$ crosses $v=1$ at larger radius. It remains above $R$ by uniqueness, has strictly positive $\lambda$, and its radial separation from $R$ increases. It cannot stay bounded, since then $\gamma$ has a positive lower bound between the two rays and the separation increases at least exponentially. The ray exists for all $v$ by the constructed region, with its upper edge the characteristic $r=v$. On $v\le1$ strict signs for these labels follow from positivity at $v=1$ and the following radial observation on the pulse. At **fixed** $u$, $r_v=\kappa F$ and $m_v\ge0$ imply
\[
                  (r-2m)_v\le(\kappa/r)(r-2m).
\]
An integrating factor propagates positivity at 1 backwards to $v_0$. On the earlier part the solution is flat. These rays thus constitute regular escaping prefixes, whereas $R$ itself is bounded. By uniqueness of the determined development this proves the identification.

Finally differentiate $r(u_H,1)=R(1)$. The left side has partial $q$ derivative $O(\epsilon)$ at fixed $u$ and partial $u$ derivative $-1+O(\epsilon)$ by (37.3). Hence $\partial_q u_H=-1+O(\epsilon)$, giving (37.1).



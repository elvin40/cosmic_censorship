# 38.0 Sharp ordering throughout the escaping exterior of a pulse

**PROVED.** Use [Section 37](ROUND3_HORIZON.md) including both smooth initial conventions, the entire cone, and the four-dimensional spherical real massless scalar equations with zero cosmological constant. In particular $q=1-e^{-z}$, $z=s^2$, $\delta=\sqrt\epsilon$. A subscript $q$ on a function of $(v,r)$ denotes differentiation at fixed radius. A derivative in the original null coordinates will be written out separately.

## 38.1 Theorem

**Theorem 38.** For every compact amplitude interval $0<z_0\le z\le z_1<\infty$, all sufficiently small pulse widths depending only on this interval, and every allowed shape in Section 36, the inequality
\[
                 s\partial_s K(u,v)\ \ge\ 2(e^{K(u,v)}-1)
\]
holds for every $0\le u<U_s$, $u\le v<\infty$. It is strict for $u>0$ once the initial pulse has nonzero energy on $[0,v]$. In particular the comparison holds between any two such amplitudes on their common escaping region. There is no lower bound required on $U_s-u$ and no upper cutoff in $v$.

The last assertion follows from the differential one and Theorem 37, which keeps $u$ in the escaping region between the amplitudes. At $v\le1$ the result follows directly from the proof of 35.2–35.3 on any fixed $B_1$ larger than all $U_s$ and smaller than one, using the fixed parameter bound $z_1$. At $v\ge1$ it suffices to prove
\[
       -\frac{d}{dq}\lambda(v,R(v))>
       C(q)(1-\lambda(v,R(v))),\qquad C(q)=\frac1{z(1-q)},          \tag{38.1}
\]
for $u>0$ and $R(v)=r(u,v)$ on that ray, with $u$ fixed in the derivative. Indeed $dq/dz=1-q$.

## 38.2 The near-horizon and far portions of one ray

Work locally around $q_*$ as in Section 37. By (37.4) we may choose a fixed $d_0>0$ sufficiently small that $q+d_0<1$ and
\[
          \gamma(v,r)\ge\beta=7/(8q_*)\quad(c\le r\le q+d_0)
\]
after shrinking the neighborhood and the collar and taking small width. Outside this band, at $r\ge q+d_0$ we have $\lambda\ge c_0>0$. Suppose $R(1)<q+d_0$ and let $E$ be the first $v$ with $R(v)=q+d_0$. This exists since the ray escapes. The following estimates concern $E\ge2$. We treat the other rays later. On $v\ge E$,
\[
 R(v)\ge q+d_0+c_0(v-E),\quad
 \Delta(v)=v-R(v)\le C E,\quad
 \ell(v)=1/R(v)-1/v,\qquad
                   \int_E^\infty\ell(v)\,dv\le C\log(2+E).         \tag{38.2}
\]
Indeed $1-\lambda=\int_R^v\gamma(v,t)dt\le C\Delta/(vR)$. Hence $\Delta'\le C\Delta/R^2$. Integrate using the first bound to get the second. For the last integral use $1/R$ through $2E$ and $C E/v^2$ later.

We need the analogue of (37.7) on just the exterior of this ray. Put
\[
               N(v)=\|w_q(v,\cdot)\|_{L^2([R(v),v])}.
\]
Choose $\sigma'=13/(16q_*)$, strictly between $\sigma=3/(4q_*)$ and $\beta$. We claim
\[
              N(v)\le C\delta e^{\sigma'(E-1)}\qquad(v\ge E).       \tag{38.3}
\]
For clarity all radial estimates for $q$ derivatives integrate inward from $r=v$, so (37.5) applies throughout $R(v)\le r\le v$ with this smaller $N$. In particular
\[
 |\gamma_q|\le C(1+\delta N)/r^2,\qquad
 |\lambda_q(v,r)|\le C(1+\delta N)(1/r-1/v)                      \tag{38.4}
\]
by differentiating $\gamma=2m\kappa/r^2$ and integrating from the top where $\lambda_q=0$.

Apply the calculation of 37.4 to $f=w_q$ on this moving interval. The lower boundary term now vanishes since $R'=\lambda(v,R)$. The integral containing $f$ has absolute pairing at most $\ell N^2/2$. The other three source terms have joint norm bounded by
\[
 C\delta(1+\delta N)J(v),\qquad
 J(v)=\ell(v)+R(v)^{-2}+
               \left(\int_{R(v)}^v(1/r-1/v)^2dr\right)^{1/2}.
\]
Indeed the integral containing $\lambda_q w$ uses $\sup|\lambda_q|\le C(1+\delta N)/c$ and twice the $L^2$ norm of $1/r$ as factors, together with $\|w\|_2\le C\delta$. The $\gamma_q w$ term uses $R^{-2}$ and the last term uses $\sup|w_r|\le C\delta$ from 37.4. Thus
\[
            N'\le(\ell/2+C\epsilon J)N+C\delta J .
\]
By (38.2), $\int_E^\infty J\le C\sqrt E$. For the square root term use $1/\sqrt R$ to $2E$, then $C\Delta^{3/2}/v^2$ by $R\ge c' v$ and (38.2). These two integrals cost at most $C\sqrt E$. At $E$ use (37.7). The exponential integral bound gives
\[
 N(v)\le C\delta(e^{\sigma(E-1)}+\sqrt E)
                   \exp(C\log(2+E)+C\epsilon\sqrt E).
\]
The additional factors are absorbed in the strictly larger exponential in (38.3), uniformly for $\epsilon\le1$. This proves the claim.


## 38.3 Strict sign for rays with late exit

Let $Y(v)=-\partial_q R(v)$ at fixed $u$. By (37.3), $Y(1)=O(\epsilon)$. The equation is
\[
                     Y'=\gamma Y-\lambda_q(v,R(v)).
\]
Before exit (37.7) gives
\[
 -\lambda_q(v,R(v))\ \ge\
       \frac{1/R(v)-1/v}{(1-q/v)^2}- C\epsilon e^{\sigma(v-1)} .
\]
The first term has a uniform positive lower bound since $R\le q+d_0<1$ with fixed margin. Write $I(v)=\int_1^v\gamma(l,R(l))dl$. On $2\le v\le E$, integrate the equation for $e^{-I}Y$. The positive contribution on $[1,2]$ has a fixed lower bound by the uniform upper bound on $\gamma$, and the total error is at most $C\epsilon/(\beta-\sigma)$ since $I(l)\ge\beta(l-1)$. Therefore
\[
               Y(v)\ge c_4 e^{\beta(v-1)}\quad (2\le v\le E).
\]
We have $-d\lambda/dq=\gamma Y-\lambda_q$ along the ray. By the preceding estimates this exceeds the bounded right side of (38.1) on $V_0\le v\le E$ for a sufficiently large fixed $V_0\ge2$. Here $0<\lambda\le1$ on the escaping region.

After exit, (38.2)–(38.4) give
\[
 \int_E^\infty |\lambda_q(v,R(v))|\,dv
              \le C(1+\epsilon e^{\sigma'(E-1)})\log(2+E).
\]
Since $\gamma\ge0$, the integrating factor starting at $E$ now gives $Y(v)\ge(c_4/2)e^{\beta(E-1)}$ for $v\ge E$ whenever $E$ exceeds a fixed constant. Furthermore
\[
 \gamma(v,R)\ge c_5/R^2,\qquad
 |\lambda_q(v,R)|+C(q)(1-\lambda(v,R))
             \le C(1+\epsilon e^{\sigma'(E-1)}) E/R^2
\]
by (38.4), (38.2), and $1-\lambda\le C\ell$. The lower bound for $\gamma Y$ dominates since $\beta>\sigma'$. Choose a fixed $E_0\ge V_0$ sufficiently large. This proves (38.1) on $v\ge V_0$ for every ray exiting at $E\ge E_0$.

## 38.4 Completing the comparison

On rays whose initial radius is below $q+d_0$ and which exit by $E_0$, the distance from the horizon at $E$ is at least $d_0/2$ for sufficiently small width by 37.5. The difference of the two radii solves a linear equation with coefficient at most $\sup\gamma\le C$. Therefore the distance at 1 is at least $(d_0/2)e^{-CE_0}$. If the ray starts above or at $q+d_0$, its initial separation is already at least $d_0/2$. By (37.3) and the horizon band this implies $u\le1-q-\tau$ for a fixed $\tau>0$. Theorem 36 gives the strict comparison for all these rays at $v\ge1$. More explicitly, shrink the parameter neighborhood so the largest $1-q-\tau$ is less than the smallest $1-q$ there. Take $B$ strictly between the two and $Z$ equal to the maximum $z$ on the closed neighborhood. All arguments above persist on shrinking it.

It remains to compare on $1\le v\le V_0$ for rays exiting late. They satisfy $u\ge u_0>0$ uniformly since $R(1)\le q+d_0$ and $r(u,1)=1-u+O(\epsilon)$. In the vacuum comparison of 36.3 the solution with $u=1-q$ is the constant radius $q$. On the compact domain $0\le u\le 1-q$, $1\le v\le V_0$, the vacuum solutions stay at radius at least $q$. They extend smoothly a little beyond this range of $u$ on that finite interval, staying strictly above $c$, by the bounded derivative of the vacuum right side near the horizon. The inequality of 36.4 for the vacuum gives
\[
       -\frac{d}{dq}\bar\lambda(v,\bar R(v))
             - C(q)(1-\bar\lambda(v,\bar R(v)))
                  \ge \frac{zu}{2(1-q)v^2}.
\]
Indeed multiply the inequality for the derivative of $(1-\bar\lambda)/z$ by $z/(1-q)$. The bound extends by continuity to $u=1-q$. For $u\ge u_0$ it has a fixed strict margin on this compact region, persisting with half the margin in a small enlargement. Actual escaping labels satisfy $u\le1-q+O(\epsilon)$ by Theorem 36.

On this finite interval (37.4) and (37.7) give $O(\epsilon)$ differences from the vacuum for $\lambda,\lambda_q,\gamma$ in fixed-radius coordinates. Initial radii and their derivatives agree to $O(\epsilon)$ by (37.3). Subtract the equations for the radii and apply the exponential integral inequality using bounded $\gamma$. Then subtract the two equations for $Y$ above, using bounded radial derivatives of the vacuum coefficients, and apply the same inequality. Thus the two radii and their $q$ derivatives differ by $O(\epsilon)$, with constants allowed to depend on $V_0$. Consequently the strict margin persists for (38.1). This finishes the proof after a finite covering of the prescribed compact parameter interval.

**HEURISTIC scope.** The theorem includes rays as close to the event horizon as desired on the escaping side. It does not reach the pulse interaction with a regular axis or prove monotonicity of a general dispersal threshold. The compact amplitude interval must be chosen before the width.


## 38.5 Finite observations that need not escape

**PROVED.** In the same compact range of positive squared amplitudes, fix $u>0$, $v\ge\max(1,u)$. The set of squared amplitudes admitting a regular strictly untrapped prefix $\{0\le x\le u,\ x\le y\le v\}$ is a relatively initial interval, possibly empty. On it (38.1) holds at the observation point. The width threshold can be chosen independently of the observation point.

To check this, fix $B_1$ as in 38.1 with a fixed margin beyond $\max e^{-z}$. Then $\lambda(B_1,1)<0$ by (35.2), so a strictly untrapped prefix must have $u<B_1$. At $(u,1)$ it requires $u\le1-q+O(\epsilon)$, again by that estimate. On the remainder of the ray the radius stays above $\rho>c$ by positivity of $\lambda$. The sign proof in 38.2–38.4 applies also if $\lambda$ is positive up to the endpoint and zero there, or merely nonnegative throughout this part. Indeed all the estimates before exit need only that portion of the ray. If the ray has not exited by observation, use just the pre-exit argument of 38.3 for observation beyond $V_0$, and the last compact comparison of 38.4 for earlier observations. If there is an exit, positivity thereafter follows from $\lambda\ge c_0$ above the band. Thus the strict sign for the derivative in (38.1) holds even at a marginal endpoint. For $v=1$ this also follows directly from 35.3.

For these finite rays strict positivity at the observation, provided the radius trajectory stays above $c$, is sufficient for strict positivity throughout the prefix. Propagate backwards along the last ray using the integrating factor in 37.5, valid on $v\ge1$ too. For smaller outgoing labels, $\lambda_u=-a\gamma<0$ on the exterior, and their radii stay larger by uniqueness. Up to $v=1$ use (35.4), the same backwards argument and the flat triangle. The regular rectangle and the exterior construction supply these solutions. Strict positivity is open in amplitude by continuous dependence on finite intervals.

If a component had a left endpoint in the chosen range missing from the set, approach it from within the component. The radius trajectories stay above $\rho\ge c+\tau$ with a uniform $\tau>0$ by 37.3 and the choice of collar. Compact-interval continuous dependence gives a limiting trajectory there. Explicitly the initial radii converge and the radius vector fields are continuous in parameter and uniformly Lipschitz in radius on this compact region, so subtracting the integral equations gives uniform convergence. Its expansion is nonnegative. A positive final value puts the endpoint in the set, a contradiction. A zero final value has strictly negative derivative with respect to $q$, also a contradiction to positive values converging from the right. This proves the interval claim, including the lower endpoint of the parameter range whenever the set is nonempty.


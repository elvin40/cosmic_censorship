# 32.0 Finite-dimensional projections and the concentration obstruction

**PROVED.** Use the four-dimensional spherically symmetric real massless scalar system, zero cosmological constant, smooth initial profiles and the late regular past of [Section 30](ROUND3_OPERATOR.md). All conclusions are deterministic. We assume on the cuts in that section, after choosing the initial cut sufficiently late,
\[
        0<F_*\le F(t,y)\le1,\qquad
        c x_t^\alpha\le b(t,y)\le C x_t^\alpha,
        \qquad x_t=x_0e^{-t},\qquad 0\le\alpha<1 .                 \tag{32.1}
\]
Here $0\le y\le1$, $t\ge0$, and $c,C>0$ are fixed. The statement assumes neither convergence of rescaled profiles nor a bound on $H$ uniform in time.

## 32.1 Statement

Let $v_t(z)=v(x_t,x_tz)$ denote the original incoming label at radial fraction $z$. In particular $v_t(1)=V$ is the terminal label. In the notation of Section 30 let
\[
 B_i(t,y)=\frac{x_t\sqrt{F(t,y)}}{y}\int_0^y z
       \left(\frac{b(0,p_{t,0}(z))}{b(t,z)}\right)^2
       (V-v_t(z))^i dz,
 \qquad 0\le i\le N ,
\]
where $p_{t,s}(z)$ is the earlier radial fraction at time $s$ of the label $v_t(z)$. As in Section 30, $B_0=B$. Define $\Pi_{S,L}$ as the orthogonal projection in the **whole** space $L^2([S,L]\times[0,1])$ onto the span of these $N+1$ functions with constant coefficients. Let $\mathcal A_{[S,L]}$ denote the Volterra integral of (30.1) starting at $S$. Put
\[
 W^*_{[S,L]}=\sup_{\|g\|_2=1}
           \langle g,(1-\Pi_{S,L})\mathcal A_{[S,L]}g\rangle .
\]
This differs from $\widetilde W_{[S,L]}$ in 30.3, which allows a fresh set of projection coefficients on each cut.

**Theorem 32.**

1. Put $\kappa_i=1-2\alpha+i(1-\alpha)$. If $\kappa_{N+1}>0$ and $\kappa_i\ne0$ for $0\le i\le N$, then every incomplete solution satisfying (32.1) has
\[
                 \liminf_{L\to\infty} W^*_{[S,L]}\ge1
                 \quad\text{for each fixed } S\ge0 .            \tag{32.2}
\]
In particular this bound has no factor measuring the angle of the solution to the removed profiles.
2. Suppose $\alpha>1/3$ and for some $s_0>S$ one has $(H-3\mu)(s_0,1)\ne0$. For every fixed finite $N$, for all sufficiently large $L$,
\[
 \min\{W_{[S,L]},\widetilde W_{[S,L]},W^*_{[S,L]}\}
          \ \ge\ c' x_L^{(1-3\alpha)/2} .                      \tag{32.3}
\]
Here $c'>0$ may depend on the fixed early time interval, solution and $N$. This second assertion does not require the restrictions on $\kappa_i$ in part 1. Thus deleting finitely many polynomial profiles cannot by itself make the numerical radius test coercive in this range.

## 32.2 A uniform bound for the Gram matrices

Let $C_i(t,y)=x_t^{-\kappa_i} B_i(t,y)$. Define
\[
  \xi_t(z)=\frac{V-v_t(z)}{x_t^{1-\alpha}},\qquad
  w_t(z)=x_t^{2\alpha}\left(\frac{b(0,p_{t,0}(z))}{b(t,z)}\right)^2 .
\]
Then $\xi_t(1)=0$ and $-\xi_t'=x_t^\alpha/b(t,z)$ is between two fixed positive constants. Also $w_t$ is bounded above and bounded away from zero. We have
\[
 C_i(t,y)=\frac{\sqrt{F(t,y)}}{y}
       \int_0^y z w_t(z)\xi_t(z)^i dz .
\]
The functions $C_i$ are uniformly bounded. For each fixed nontrivial closed interval $J\subset(0,1)$ there are constants $c_J,C_J>0$ such that for all coefficient vectors $d\in\mathbb R^{N+1}$ and times $t$,
\[
         c_J|d|^2\le\int_J\left|\sum_i d_i C_i(t,y)\right|^2dy
                      \le C_J|d|^2.                              \tag{32.4}
\]
The upper bound follows by boundedness. For the lower bound suppose a sequence of times and unit vectors made the middle integral tend to zero. Extract subsequences of vectors converging to a unit vector $d$, of $\xi_t$ converging uniformly to $\xi$, and of the primitives $\int_0^y w_t$ converging uniformly to $W$. The last two extractions follow by boundedness, equicontinuity and a diagonal choice on rational points. The positive two-sided difference quotient bounds on $-\xi_t$ and on the primitives persist. Thus $\xi$ is strictly decreasing and $W$ has a derivative bounded above and away from zero almost everywhere.

For any continuous $g$, the primitives $\int_0^y g w_t$ converge uniformly to $\int_0^y g W'$ by uniform approximation by step functions and the uniform bounds on the weights. The same conclusion holds for uniformly convergent $g_t$ with continuous limit. Apply this to the functions $z\sum_i d_i(t)\xi_t(z)^i$ along the subsequence. Since $\sqrt F/y$ is bounded below on $J$, the limiting primitive vanishes identically on $J$. Its almost everywhere derivative forces $\sum_i d_i\xi(z)^i=0$ there almost everywhere, hence everywhere by continuity. The image $\xi(J)$ contains an interval, contradicting the unit norm of the polynomial coefficients. This proves (32.4). The Gram matrices on $J$ and their inverses are measurable in time, with uniformly bounded entries. In particular (32.4) and the uniform upper bound give the same norm comparison on the full unit interval.

## 32.3 Proof of the spacetime estimate

A unit vector $g=\sum_i d_i B_i$ in the range of $\Pi_{S,L}$ satisfies
\[
          \sum_i d_i^2\int_S^L x_t^{2\kappa_i}dt\le C
\]
by (32.4) applied to the rescaled coefficients. Therefore
\[
 \int_S^L\|g(t,\cdot)\|_2dt
    \le C'\sum_i\frac{\int_S^L x_t^{\kappa_i}dt}
                   {(\int_S^L x_t^{2\kappa_i}dt)^{1/2}}
    \le C'\sum_i\sqrt{2/|\kappa_i|}.
\]
Indeed the square of each ratio is $2|1-e^{-\kappa_i(L-S)}|/(|\kappa_i|(1+e^{-\kappa_i(L-S)}))$. Since $\|q(t,\cdot)\|_2=M(t)\le1$, duality yields a bound on $\|\Pi_{S,L}q\|_2$ uniform in $L$.

In the identity $q=I_S+\mathcal A_{[S,L]}q$, Taylor expansion at $V$ as in 30.3 gives a single polynomial for this fixed $S$. Its contribution is a linear combination of $B_i$ with coefficients independent of $t$. On all sufficiently late cuts the error is pointwise at most $C_S(V-v_t(0))^{N+1} B_0(t,y)\le C'_S x_t^{\kappa_{N+1}}$. On the earlier finite interval the error obtained by subtracting the same combination is bounded. Thus $\|(1-\Pi_{S,L})I_S\|_2\le C''_S$ uniformly in $L$. Pair the projected equation with $q$. Its left side is $\|q\|_2^2-\|\Pi_{S,L}q\|_2^2$. By 30.2, $\|q\|_2^2=\int_S^L M(t)^2dt\to\infty$ on every incomplete solution. Dividing by this quantity proves (32.2).

## 32.4 Two packets for the numerical radius

Choose a fixed compact time interval $E\subset(S,\infty)$ of positive length about $s_0$. By continuity we may take $E$ small enough that there are $p_*\in(3/4,1)$, a sign $\epsilon\in\{-1,1\}$ and $c_0>0$ with
\[
    \epsilon (H-3\mu)(s,p)\ge c_0,\qquad a(s,p)\ge c_0
            \quad(s\in E,\ p_*\le p\le1).
\]
The second bound uses regularity at positive radius on the fixed compact block. Let $T_L=[L-1,L]$ lie strictly after $E$, and put $d_L=x_L^{1-\alpha}$. Throughout this proof implicit positive constants are uniform for large $L$.

On $T_L$ the decreasing function $\zeta_t(z)=(V-v_t(z))/d_L$ vanishes at 1 and satisfies $m_1\le-\zeta_t'\le m_2$ with fixed $0<m_1\le m_2$ by (32.1). Put $d_1=m_1/8$, $d_2=m_1/4$. The set
\[
  Z_t=\{z:d_1\le\zeta_t(z)\le d_2\}
\]
is an interval of length at least $(d_2-d_1)/m_2$ contained in $[3/4,1-m_1/(8m_2)]$. Indeed $m_1(1-z)\le\zeta_t(z)\le m_2(1-z)$. Write $y_*=1-m_1/(16m_2)$.

For each $s\in E$ put
\[
  G_L^0(s,p)=\epsilon d_L^{-1/2}
       \mathbf 1_{\{d_1d_L\le V-v_s(p)\le d_2d_L\}},
\]
and set it to zero outside $E$. The derivative of $v_s$ is bounded above and below by positive constants on $E$ by (32.1). The support interval in $p$ therefore has length comparable to $d_L$ and lies in $[p_*,1]$ for large $L$. Thus each of these nonzero time slices has $L^2$ norm comparable to one and $L^1$ norm at most $C d_L^{1/2}$.

We arrange orthogonality on each cut. Fix $J=[1/4,1/2]$. For any input $f$ on a cut subtract $\mathbf 1_J\sum_i e_i C_i$ so that the result is orthogonal to all $C_i$ on the full interval $[0,1]$. Indeed solve the Gram system on $J$ with right sides $\int_0^1 f C_i$. By (32.4) and the uniform bound on $C_i$, the correction has supremum norm at most $C\|f\|_1$ and is measurable in time for measurable bounded inputs. Apply this construction to $G_L^0$, giving $G_L$, and separately to $D_L^0(t,y)=\mathbf 1_{T_L}(t)\mathbf 1_{[y_*,1]}(y)$, giving $D_L$. The corrections have respective sizes at most $C d_L^{1/2}$ and $C$. The initial spatial supports are disjoint from $J$, so each corrected packet has spacetime norm bounded above and below by positive constants. Both are orthogonal slicewise to the $B_i$ and thus also to the whole spacetime span.

For $t\in T_L$, $s\in E$, every earlier fraction $p_{t,s}(z)$ lies above $p_*$ for large $L$, since $V-v_t(z)\le m_2d_L$ and $v_s'$ is bounded below. Thus the correction to the early packet has no effect on its late output. The nonzero part of $G_L(s,p_{t,s}(z))$ occurs exactly on $Z_t$, with value $\epsilon d_L^{-1/2}$. In (30.1) this produces a nonnegative output, vanishing identically for $y\in J$. For $y\ge y_*$ the integral includes all of $Z_t$. Using $x_s$ bounded above and below on $E$, (32.1) and the sign bounds gives
\[
   (A(t,s)G_L(s,\cdot))(y)
             \ge c_2 x_L^{1-2\alpha}d_L^{-1/2}
             = c_2 x_L^{(1-3\alpha)/2}.
\]
The late correction is supported on $J$ and so contributes nothing to the cross pairing. Integration in $s,t,y$ yields the same lower bound with a changed constant for $\langle D_L,\mathcal A_{[S,L]}G_L\rangle$. The opposite cross pairing vanishes by time ordering.

## 32.5 Bounding the two diagonal terms

The early self pairing is bounded in absolute value by the finite-strip bound from 30.2 on the fixed interval $E$ and the uniform norm bound on $G_L$. For the late self pairing it suffices to estimate $s,t\in T_L$, $s\le t$, and $y\ge1/4$. The input is uniformly bounded in absolute value and vanishes at $p<1/4$. On this block $x_t/x_s$ and $b(s,p)/b(t,z)$ stay between fixed positive constants by (32.1). Thus $p_{t,s}'$ is bounded below uniformly. The field $a$ is at most one by the radial integral for $\log a$ in 23.2. Consequently the absolute value of the integrand in (30.1), including its prefactor, is bounded by
\[
             C\mathbf 1_{\{p_{t,s}(z)\ge1/4\}}
                     (1+H(s,p_{t,s}(z))).
\]
Changing variables from $z$ to $p$ in its integral gives a uniform bound since $\int_0^1 H(s,p)dp\le M(s)^2/F_*\le1/F_*$. The late self pairing is therefore bounded independently of $L$. This step uses a bounded test on a fixed band and does not require a uniform operator norm on late strips.

Take $g=G_L+D_L$. The two time supports are disjoint and $\|g\|_2$ stays bounded above and away from zero. The pairing $\langle g,\mathcal A_{[S,L]}g\rangle$ is bounded below by $c_3 x_L^{(1-3\alpha)/2}-C$. Since $g$ is orthogonal to both projection ranges, inserting either orthogonal complement on the output leaves the pairing unchanged. Divide by $\|g\|_2^2$ and use $\alpha>1/3$ to absorb the bounded cost. This proves (32.3).

**HEURISTIC scope.** The input packet varies with $L$ and is a test in a linear function space. Nothing here asserts it is the mass profile of an Einstein solution. Its role is to show a limitation of using the numerical radius over the entire space. The result does not settle smooth cosmic censorship or order amplitudes.


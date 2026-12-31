# 97.0 Fixed multiplier ascent with the same endpoints

**PROVED under the stated inputs.** Use any smooth finite packet of actual compactly supported variations of vacuum data as in [96](ROUND10_LOCAL.md). The setting is the full space [77](ROUND8_SETUP.md). Take a bounded connected parameter open $\Omega$ in Euclidean space $E$ throughout which the same network and observer chain continue in common smooth identifications with each whole path below $L$. Fix one multiplier $y$ from [89.2](ROUND9_GAIN.md), taking $\Omega$ in $f>0$ as necessary for crossing. Put
\[
 D=K D_x(y),\quad u(x)=\log(f_x(y)/\|D\|_1),\qquad
 r(x)=\mathrm{dist}(x,E\setminus\Omega).
\]
Thus $u>0$ forces (87.2), whereas [94.2](ROUND9_DILATION.md) implies $u\le\log(1-\eta)$. Use the actual constrained derivatives through every endpoint from [88](ROUND9_RESPONSE.md). Set
\[
 b_z=df/f-z\cdot dD/\|D\|_1,\quad
 Z=\{z:|z_j|\le1,\ z\cdot D=\|D\|_1\},\quad
 m(x)=\min_{z\in Z}\|b_z\|_{E^*}.                          \tag{97.1}
\]

1. The exact optimal right gain in $u$ per unit parameter cost, allowing rest, is $m$. It is also the supremum of rates guaranteed throughout a sufficiently short straight variation. Zero gain means one common active sign choice annihilates all packet directions.
2. Give $\Omega$ the distance $\rho$ obtained by infimizing $\int|dx|/r$ on polygonal paths. Start at $x_0$ with $u_0=u(x_0)\le0$. For positive continuous $a$ on $[0,R]$ with $R>0$, this estimate guarantees a finite polygonal perturbation giving a strict violation on the same network.
\[
 rm>a(\rho(x_0,x))\quad\text{whenever }\rho(x_0,x)\le R,\quad u_0\le u(x)\le0,
 \qquad\int_0^R a(s)\,ds>-u_0.                              \tag{97.2}
\]
3. On a putative open (94.2) **every** packet, network and multiplier as above obeys
\[
 \int_0^\infty \inf_{\rho(x_0,x)\le s,\ u(x)\ge u_0}r(x)m(x)\,ds
       \le\sup_\Omega u-u_0\le\log(1-\eta)-u_0.              \tag{97.3}
\]
Thus close to the supremum one can force the product $rm$ arbitrarily small while retaining at least the starting value. A large response for each sign separately would allow this obstruction.

## 97.1 Proof of the exact local rate

Locally $u$ is the minimum of the finitely many smooth functions $\log f-\log(z\cdot D)$ for the extreme signs active at the point. Their denominators stay positive and inactive extreme signs stay below the maximum. Its right derivative in any direction is the minimum of their derivatives $b_z$ applied to that direction. Their convex hull gives all $b_z$ in (97.1). Identify the dual with $E$. At the nearest point $p$ of this compact convex set to zero, every element has inner product at least $|p|^2$ with $p$ by minimization on segments. Thus $p/|p|$ achieves the rate if $p\ne0$. Testing against $p$ gives the upper bound even along unit speed bounded curves by the uniform first-order expansion of finitely many functions. Use rest if $p=0$. Each strictly smaller positive rate holds on a short straight segment by continuity of all initially active derivatives. Integrate on any subsegment and then take the minimum. This controls the actual nonlinear gain even across sign changes.

## 97.2 Proof of the full interval estimate

The distance is finite by polygonal connectedness (the reachable set and its complement are relatively open). It gives the norm topology by short straight segments and boundedness of $\Omega$. It is complete since $|\log r(y)-\log r(x)|\le\rho(x,y)$ by the 1-Lipschitz property of $r$. Indeed a Cauchy sequence is norm Cauchy and its norm limit has positive $r$.

Use distance cost $s$ on each straight piece, so norm speed is $r$. Put $d(s)=\rho(x_0,x(s))$. Wherever the strict rate inequality holds, the maximizing direction gives a short piece with
\[
 u(x(t))-u(x(s))\ge\int_s^t a(d(v))\,dv
\]
on every subinterval by 97.1. Extend $a$ constantly just past $R$ for choosing pieces. By the strict margin and continuity of the finitely many derivatives, the same direction works for all nearby starting points for a common positive cost.

Choose cost cap $N>R+(-u_0+1)/\min a$. At each step choose a straight piece of cost greater than half the supremum of admissible costs up to the remaining cap, requiring the integral inequality on every subinterval. Stop if distance reaches $R$ or strict crossing occurs. If infinitely many pieces accumulate at a cost below the cap without either event, completeness gives a limit point with distance at most $R$ and $u_0\le u\le0$. A common direction with common positive cost near this point contradicts the choice of steps. Reaching $N$ yields gain exceeding $-u_0$. Reaching distance $R$ also does, since $d$ is 1-Lipschitz and $a(d)d'\le a(d)$ integrates to the desired comparison. These strict contradictions also hold at limits. Thus finitely many pieces suffice. For constant rate one can take cap $R$ directly and guarantee that rate throughout. Smoothly reparametrize each piece by integrating a positive bump flat at both ends if desired. The rate refers to distance cost.

## 97.3 Proof of the obstruction

Replace target zero by $B=\sup_\Omega u$ in the proof. The radial infimum $h(s)$ in (97.3) decreases weakly and lies between zero and $r(x_0)m(x_0)$. If its integral exceeds $B-u_0$, truncate at finite $R$ with $h(R)>0$ and integral already strictly above this difference, stopping before the first zero if necessary. Lower sums on fine equal partitions approximate the integral since upper and lower sums differ by at most mesh times $h(0)$. Round each downward step by descending just before it and subtract a small constant to get a continuous positive strict minorant retaining the strict integral inequality. This contradicts 97.2 with target $B$. For the near-supremum conclusion start within $\epsilon$ of $B$. The infimum through distance one is then at most $\epsilon$.

**HEURISTIC limit.** This is an exact local obstruction and a necessary restriction on full-interval signed ascent. Failure of a sufficient rate need not prevent a specially chosen path from succeeding. Small $r m$ may come from small $r$ alone, including an artificial chart edge. No open failure is thereby constructed.

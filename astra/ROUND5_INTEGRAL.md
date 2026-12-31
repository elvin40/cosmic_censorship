# 59.0 A single spacetime integral for generic polar existence

**PROVED using 57.5 and 58.** Use the smooth massless data, equations, maximal regular polar solution and notation of 58. Write $T_*$ for its forward lifespan, possibly infinite. For every fixed $d>0$ and $T>0$ set
\[
 A_{d,T}=\int_0^{\min(T,T_*)}\int_0^d4\pi e^{\mu+3\lambda}\rho\,dr\,dt .
\]
Use an improper integral if necessary. There is no area weight. Then
\[
                   T_*>T\quad\Longleftrightarrow\quad A_{d,T}<\infty. \tag{59.1}
\]
In each fixed compact phase window of 58 the following **one inequality** is necessary and sufficient for residual global regular polar existence. It suffices for residual complete future null infinity. For every nonempty relatively open $U$ and every positive integer $n$ require
\[
                  \inf_{f_0\in U} A_{d,n}(f_0)<\infty.             \tag{59.2}
\]
Here $d$ may be fixed once and for all. I make no claim of necessity for censorship.

**CITED motivation.** [Andréasson, *Regularity results for the spherically symmetric Einstein-Vlasov system*, §4, (4.10)–(4.14)](https://arxiv.org/pdf/1006.2248), opened. The Green formula for the radial connection motivates the proof. No continuation theorem from there is assumed.

## 59.1 Control of the radial frame

Write $D=e^{\mu+\lambda}\le1$ and let $a(t)$ be the inner integral with $d=\infty$. Since $D_r=4\pi r e^{\mu+3\lambda}(\rho+p)$, the part beyond $d$ costs at most $1/d$ per unit time. Suppose $A_{d,T}$ finite and $T_*\le T$. Work strictly before $T_*$. Then $a$ is integrable in time.

Put $Q(t)=\int_0^\infty m_r/(r-2m)\,dr$. Differentiating and integrating $m_{rt}/(r-2m)$ by parts gives
\[
 Q'=\int_0^\infty\frac{m_t(1-2m_r)+2m_rm_t}{(r-2m)^2}dr
 =-4\pi\int_0^\infty e^{\mu+3\lambda}j\,dr .
\]
At zero $m=O(r^3)$ and $m_t=O(r^3)$. Outside the support $m=M$ is constant by 58.2. All differentiations on regular compact time slabs are thus justified. Hence $|Q'|\le a$. Integrating $\lambda_r=(m_r-m/r)/(r-2m)$ from zero and integrating $(\mu+\lambda)_r$ from infinity give
\[
 0\le\lambda\le Q\le C,\qquad 0\le-(\mu+\lambda)\le 2Q,\qquad
 C=Q(0)+\int_0^{T_*}a(t)dt .
\]
For the form $\omega=B\mu_r dt+(\lambda_t/B)dr$ write $d\omega=K\,dt\wedge dr$. The angular equation is
\[
 e^{-2\lambda}[\mu_{rr}+(\mu_r-\lambda_r)(\mu_r+1/r)]
 -e^{-2\mu}[\lambda_{tt}+\lambda_t(\lambda_t-\mu_t)]=8\pi p_T
\]
with $p_T=(\rho-p)/2$ by the massless trace. Indeed the left side is the angular mixed Einstein component from the polar metric, the base curvature term plus $e^{-2\lambda}(\mu_r-\lambda_r)/r$. Multiplying by $D$ and substituting the constraints gives
\[
 K=\partial_t(\lambda_t/B)-\partial_r(B\mu_r)
   =D[2m/r^3-4\pi(\rho-p)-8\pi p_T].
\]
Integrating by parts, $\int D\,2m/r^3\,dr=\int(Dm_r+D_r m)/r^2\,dr\le2a$, using $m/r<1/2$, $p\le\rho$ and the vanishing of $Dm/r^2$ at the two ends. Thus $\int |K|dr\le4a$.

## 59.2 One estimate through all angular turning points

Let $I(t,r)=\int_r^\infty(\lambda_t/B)(t,s)ds$, $J(t,r)=\int_r^\infty K(t,s)ds$. Then $|I|\le Q$ by $|j|\le\rho$. Integrating the expression for $K$ and using $B\mu_r\to0$ gives along every particle
\[
 \omega(1,\dot r)=J-\dot I .
\]
Away from the center, $\dot E=-w\omega(1,\dot r)$ and $\dot w=-E\omega(1,\dot r)+H$ with $H=BE(1-x^2)/r\ge0$, by 58.2. Consequently
\[
 U=e^I(E-w),\quad V=e^{-I}(E+w),\qquad
 \dot U=JU-e^I H,\qquad \dot V=-JV+e^{-I}H .
\]
The angular term has a good sign in $Z=e^{2C}U+V$. Indeed $e^{2C+I}\ge e^{-I}$, so
\[
 2e^{-C}E\le Z\le 2e^{3C}E,\qquad \dot Z\le |J|Z\le4a Z .
\]
Only a radial ray can reach the center at a regular time, by conservation of $L$. In smooth Cartesian coordinates its energy is continuous and $w$ jumps from $-E$ to $E$. Thus $Z$ can only decrease there. A radial ray starting at zero uses its outgoing value. There is at most one crossing since off zero $\dot r=\pm B$ with fixed sign on each radial segment. Gronwall therefore bounds $E$ uniformly on all the support.

Bounded $f$ and bounded momentum now give bounded stress. The gap follows from $\lambda\le C$. On the finite spatial box, $m/r^3$ is bounded, $\mu_r,\lambda_t=O(r)$ and $|(\log E)^{\cdot}|$ is bounded. Thus momenta stay separated from zero. The Jacobi argument of 58.3 works up to the center as follows. The angular curvature $2m/r^3$ is bounded, so all orthonormal curvature components are bounded by the same Ricci reconstruction there. The orthonormal Cartesian spatial vectors have spatial matrix $\mathrm{Id}+(e^{-\lambda}-1)n\otimes n$. Its spatial derivatives are bounded since $\lambda_r=O(r)$ and $e^{-\lambda}-1=O(r^2)$. Time derivatives are bounded by $\lambda_t$. Spatial metric derivatives obey the same bounds. With unit normal $e^{-\mu}\partial_t$ the other connection entries use the spatial lapse gradient and the time derivative of the spatial metric divided by the lapse, by the Christoffel formula. The time derivative of the lapse cancels on differentiating the unit normal. The lapse is bounded below by $e^{-3C}$. All hypotheses of the fixed-time variation argument in 58.3 hold. Thus the first derivatives stay bounded and 58.2 continues the solution, a contradiction. Conversely a regular slab through $T$ gives a finite integral by smoothness. This proves (59.1).

## 59.3 Localization and genericity

At any finite breakdown the divergence must persist even inside $r<(T_*-t)^\alpha$ for each $0<\alpha<1$, since the exterior cost is at most $(T_*-t)^{-\alpha}$. Moreover writing $F(t)=\sup_r4\pi e^{\mu+3\lambda}\rho$, splitting at $F^{-1/2}$ gives $a\le2\sqrt F$ (also true when $F=0$). Thus $\int^{T_*}\sqrt F\,dt$ must diverge.

In a fixed compact phase window the ambient nonnegative invariant cone is closed in the Fréchet space of smooth functions supported there. The initial strict gap defines a relatively open subset by the constraint integral, compact support and regular center. This space is Baire. By 58.2 each $\{T_*>n\}$ is open. By (59.1) and nonnegativity, (59.2) is precisely density of every such set. Their intersection is then residual. Conversely residual global existence implies density of every such set by Baire.

Finally a global regular polar domain is a Cauchy development by the finite-time speed argument of 57.5. For $r\ge d_1>4M+1$ it has a uniform gap at least $1/2$. The lapse bound of 57.5 there needs only this exterior gap. All outward rays there escape and have infinite affine length by the same radial mass computation. All future inward rays starting on one such outgoing ray at radii tending to infinity reach $d_1$. The parallel normalization and affine lower bound of 57.5 apply up to $d_1$, with every segment in the past of infinity. These curves remain in the maximal development under the Cauchy embedding. This gives precisely the completeness test of 57.1 without requiring the polar chart to exhaust the interior.

**CONJECTURE.** (59.2) on all windows. The remaining issue is control or removal by perturbation of concentration in the shrinking central tube. The criterion deliberately also forbids a finite polar breakdown which might be invisible from infinity.

# 10.0 Causal geodesic completeness

**PROVED.** This label covers Theorem 10 and its proof.

## 10.1 Statement

**Theorem 10.** For sufficiently small absolute $\epsilon$ the spacetimes of Theorem 9 are future and past causally geodesically complete.

## 10.2 Energy

Let a dot denote differentiation in an affine parameter of any nonzero future causal geodesic. Write $\lambda=r_v,\ \nu=r_u$. Off the axis define
\[
                  E=\lambda\dot v-\nu\dot u .
\]
We have $E\ge(\dot v+\dot u)/2$ by Sections 7–9 and $\dot v,\dot u\ge0$. In $\tau=(u+v)/2$, $s=(v-u)/2$ this is $r_s\dot\tau+r_\tau\dot s$. The coefficient $r_s$ is even and $r_\tau$ odd in the regular reflection through the center by 7.6 and its time reverse. Thus $E$ is a smooth linear form evaluated on the velocity, since $\dot s=X\cdot\dot X/s$ in Cartesian coordinates. It stays positive for nonzero future causal velocities.

Along the geodesic
\[
 \dot E=r\phi_u^2\dot u^2-r\phi_v^2\dot v^2 .
\]
Indeed the mixed radius derivatives cancel. The angular terms in $\lambda\ddot v-\nu\ddot u$ cancel because the two angular Christoffels are $2r\nu\sigma/H$ and $2r\lambda\sigma/H$, respectively. The two remaining pure terms use the null constraints of 3.1. Consequently
\[
              (\log E)^{\boldsymbol{\cdot}}\le
              \frac{(r\phi_u)^2}{r|\nu|}\dot u .                 \tag{10}
\]
At an axis event the right side of the equality for $\dot E$ tends to zero for locally bounded velocities, by smoothness. Equivalently use the smooth geodesic spray and continuity of the left side as a function on the tangent bundle. Thus $\dot E=0$ there. The function $u=\tau-|X|$ is locally absolutely continuous and nondecreasing along the geodesic, so (10) can be integrated also through axis events with the coefficient assigned zero there.

## 10.3 Growth bound

For $u>0$, the wave equation and Section 7.4 give
\[
 |r\phi_u(u,v)|\le
 \int_u^v |\nu|\,|\phi_v|\,dw
 \le C\epsilon\sup_{u\le w\le v}|\nu(u,w)|\,\log(v/u).
\]
Here $r\phi_u$ vanishes at the axis and $|\phi_v|=\lambda|D|/r\le C\epsilon/v$ in the notation of 7.2. For $u\ge u_b=\max(1,M)$ the supremum is bounded by an absolute constant. In the exponential for $|\nu|$ in 7.2 integrate $\mu/(rF)$ in radius. Up to $r=u$ use $\mu\le C\epsilon^2 r^2/u^2$ by 7.1, and beyond that radius use $2M/r$ for $\mu$. The exponent is at most $C\epsilon^2+CM/u$. Since $r\ge(v-u)/2$, $|\nu|\ge1/2$, we get
\[
 \frac{(r\phi_u)^2}{r|\nu|}\le \frac{C\epsilon^2}{u}
\]
with absolute constant, since $\log^2 t/(t-1)$ is bounded on $t>1$ by its endpoint limits and continuity.

On every bounded interval of $u$ the same coefficient has a finite bound depending on the interval and datum. For bounded $v$ this follows by smoothness, including at the center. For large $v$ use 9.4, which gives bounded $r\phi_u=\psi_u-\nu\phi$ and a positive lower bound on $|\nu|$. Thus integrating (10) from the initial point gives
\[
       E\le C_{\rm data,initial}(1+\max(u,0))^{C\epsilon^2}.
\]
The absolute exponent can be taken below one. Therefore $\dot u\le2E$ a.e. prevents $u$ from tending to infinity in finite affine time, by integrating $(1+u)^{-C\epsilon^2}$ for $u\ge0$. It follows that $E$ and $\dot\tau$ remain bounded on every finite future affine interval. The geodesic then stays over a compact spacetime region by the speed estimate of 9.3, and its spatial velocity is bounded there by causality. A smooth geodesic ODE with position and velocity in a compact set continues past any finite endpoint by uniform local existence on a finite chart cover. This excludes a finite future endpoint. Reflection gives past completeness.

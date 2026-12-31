# 40.0 One crossing on the entire amplitude line for a fixed outgoing label

**PROVED.** Use both conventions of Theorem 36 on the complete smooth cone with unit norm initial pulse shape. Fix any $0<A<B<1$.

**Theorem 40.** For sufficiently small width depending only on $A,B$, there is a continuously differentiable function $Z_H$ on $[A,B]$ such that for every $u$ in this interval and on the **entire** positive amplitude line
\[
 \{s^2: U_s>u\}=(0,Z_H(u)),\qquad
        Z_H(u)=-\log u+O_{A,B}(\epsilon),\qquad
        Z_H'(u)=-1/u+O_{A,B}(\epsilon).
\]
In addition, for each $v\ge1$ the strictly untrapped regular prefixes through $(u,v)$ occur exactly for $0<s^2<Z_v(u)$, where
\[
         Z_H(u)\le Z_v(u)\le -\log u+C_{A,B}\epsilon,\qquad
                  \lim_{v\to\infty} Z_v(u)=Z_H(u).
\]
On each such interval the proposed sharp differential inequality holds at the observation. For $u\le v\le1$ the same inequality holds whenever $U_s>u$.

## 40.1 Proof

Choose $0<z_0<-\log B$ and $z_1>-\log A+1$. For $0<z\le z_0$ Theorem 36, with an upper outgoing label slightly larger than $B$, gives escape past every $u$ in the interval, with the sharp sign. For $z\ge z_1$ Theorem 35 applied at $A$ gives a trapped sphere by $A$ at or before label 1. Thus neither escape past $u$ nor a strict prefix through $(u,v)$ for $v\ge1$ is possible. For intermediate $z$, Theorems 36 and 37 give a continuously differentiable and strictly decreasing $U_{\sqrt z}$ from above $B$ to below $A$. Its derivative is bounded away from zero. The unique inverse is $Z_H$. Substitution of $U_{\sqrt z}=u$ in (36.1) and taking logarithms give the first error by $u\ge A$. Taking the reciprocal in (37.1) gives the second. The strict sign assertion where there is pulse energy, and the weak sign elsewhere, follow on the escaping region by Theorem 38.

Section 38.5 proves the finite interval claim at intermediate amplitudes, including the sharp inequality. The interval contains all escaping amplitudes through this label. By (35.2) at $v=1$ its upper endpoint is at most $-\log u+C_{A,B}\epsilon$, since the leading expansion there has derivative $-u e^z/(1-u)$ with magnitude bounded below by $A$. The endpoints are nonincreasing with $v$ by restriction.

Fix an intermediate $z>Z_H(u)$. If all finite prefixes were strictly untrapped, the ray would remain at $r\ge\rho(v)>c$ after the pulse by 38.5. It lies strictly below the horizon ray of 37.5 since $u>U_{\sqrt z}$. The horizon has bounded radius. On the bounded interval between these two rays $\gamma$ has a uniform positive lower bound by (37.4). Thus their positive radial separation grows at least exponentially by the mean value equation, impossible for two bounded positive radii. Some finite prefix must fail. This proves convergence of the finite endpoints and completes the proof.

**HEURISTIC scope.** The outgoing labels in this theorem stay a fixed distance from both the initial vertex and the pulse. The transition measured here is whether one prescribed ray escapes. Unlimited escape simultaneously at every label is a different event.


## 40.2 Speed of convergence and differentiability of the finite thresholds

**PROVED.** In fact for constants depending only on $A,B$ and some $\beta_*>0$,
\[
     0\le Z_v(u)-Z_H(u)\le C\epsilon e^{-\beta_*(v-1)},\qquad
     Z_v'(u)=-1/u+O_{A,B}(\epsilon).                               \tag{40.1}
\]
For each fixed profile the convergence is in $C^1([A,B])$.

Work on the compact parameter interval in 40.1 and the finite cover of Section 37. For any $Z_H(u)<z<Z_v(u)$ the ray lies between $\rho$ and the horizon for $1\le t\le v$, by strict positivity of expansion and ordering of the original labels. Their separation at 1 is at least $c_6(z-Z_H(u))$ by the mean value theorem, (37.1) and $-r_u=1+O(\epsilon)$ on the pulse edge. The mean value equation grows that separation by at least $e^{\beta(t-1)}$, with $\beta$ from 37.5 since both radii are $q+O(\epsilon)$. At observation, the separation is at most $C\epsilon$ by the bounds for $\rho$ and the horizon. Take the limit in $z$ and the smallest $\beta$ over the cover to get the first bound. If the interval is empty this is immediate.

At $z=Z_v(u)$ the trajectory exists by the compact continuation of 38.5, and the terminal expansion is zero since a positive value gives an open interval. It remains between the root and the horizon throughout by continuity, including when $Z_v=Z_H$. In particular it stays a fixed distance from the lower edge $c$. Its terminal expansion as a function of the original label and parameter is smooth locally, and its parameter derivative at fixed original label is strictly negative by 38.5. The implicit function theorem therefore gives a local smooth graph. This graph is the threshold since a positive value nearby gives a strict prefix by 38.5 and a negative value precludes one. The construction works also at the endpoints by taking a slightly larger closed label interval in $(0,1)$ from the outset.

Along this terminal trajectory write $I(t)=\int_1^t\gamma(l,R(l))\,dl$ and $Y=-\partial_q R$ at fixed original label. The total $q$ derivative of the terminal expansion at fixed $u$ is $\lambda_q-\gamma Y$ in radius notation. The $u$ derivative is $-a(1)e^{I(v)}\gamma(v)$, where $a(1)$ denotes $a(u,1)$ and the other coefficients are evaluated on the trajectory. Thus the ratio of the first derivative to the second equals
\[
 \frac{Y(1)-\int_1^v e^{-I(t)}\lambda_q(t)\,dt
                   -e^{-I(v)}\lambda_q(v)/\gamma(v)}{a(1)} .
\]
Throughout this trajectory the argument of 37.5 gives $\gamma\ge\beta$, $|\lambda_q+\gamma|\le C\epsilon e^{\sigma(t-1)}$ with $\sigma<\beta$. Since $\int_1^v e^{-I}\gamma\,dt=1-e^{-I(v)}$, the ratio is $1+O(\epsilon)$, using also $Y(1)=O(\epsilon)$ and $a(1)=1+O(\epsilon)$. Implicit differentiation gives $Z_v'$ equal to the negative reciprocal of this ratio times $1/(1-q)$. Here $1-q=u+O(\epsilon)$, proving (40.1).

For fixed data the trajectories at $Z_v(u)$ converge on every bounded time interval uniformly in $u$ to the horizon trajectories at $Z_H(u)$. This follows from uniform convergence of parameters, smooth dependence on compact regions, and the common initial labels. In the displayed ratio the final term tends uniformly to zero and the integral tails after $T$ are bounded by $C e^{-(\beta-\sigma)(T-1)}$, uniformly on each member of the finite cover. On compact intervals all the coefficients converge uniformly by continuity. Thus the derivatives converge uniformly, and integration on $[A,B]$ identifies the limit as $Z_H'$. This proves the claim.


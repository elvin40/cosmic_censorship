# 89.0 Exact signed gain and a bound independent of network size

**PROVED under the stated inputs.** Work with any continuing finite network on a smooth constraint arc as in [88](ROUND9_RESPONSE.md). Add the direct extension rows from the constant path to each path. Include all prefixes used as nodes and their comparisons with any other representatives of the same endpoint. Denote by $k(t)$ the smallest simultaneous tolerance for all four indices in place of $K$ in 87.1.

An exact integral of an optimized first variation decides the crossing of $K$. There is also a bound independent of the number, length ratios and arrangement of all paths. Align the anchor point and frame throughout by the identifications, using a local coordinate change with prescribed derivative at the anchor. Paths are fixed in these identifications. Define
\[
 M(t)=\max_{\gamma,l}\sup_{|v|\le1}
 \left\|P_{\gamma}(l)^{-1}
     (\partial_t\nabla)_{P_{\gamma}(l)v}P_{\gamma}(l)\right\|
\]
over all path prefixes including intermediate points. Then
\[
 \left|\log\frac{1+6Lk(t)}{1+6Lk(0)}\right|
                \le 6L\int_0^t M(s)\,ds,\qquad t\ge0 .        \tag{89.1}
\]
Thus multiplying the number of paths or decreasing loop size cannot overcome a fixed slack when this connection variation is too small.

## 89.1 Eliminate all meeting equations

For one scalar index choose a representative $\gamma_x$ for each endpoint, the constant one at $p$. Put $a_x=w_{\gamma_x}$ and substitute
\[
               w_\gamma=a_x(P_{\gamma_x}^{-1}P_\gamma).
\]
All meeting equations now hold identically and conversely force this substitution. Fix anchor values. For $X=(a_x,z_x)_{x\ne p}$ the direct rows to the representatives give
\[
       |X-X^0|\le k b,\quad X^0_x=(e_i^{\mathsf T},e_i^{\mathsf T}u_{\gamma_x}),
                  \quad b_x=(h_x,h_x,h_x,h_x,h_x^2)
\]
using their lengths $h_x$. Write remaining rows $|B X+c|\le k d$, where $d$ consists of the segment lengths and their squares. Delete zero-length comparisons, which are identities. All retained weights are positive. Entries are twice continuously differentiable by 88. A minimizer exists since direct bounds give compactness for bounded tolerances, and large tolerances suffice by using $X^0$. Combine the four systems by block sums.

For each unit vector $y$ on the remaining row space put
\[
 f_t(y)=y^T(B X^0+c),\quad
 D_t(y)=\big(\operatorname{diag}(d)y,\operatorname{diag}(b) B^Ty\big).
\]
Feasibility means $B X^0+c$ belongs to the sum of the two symmetric sets $k\operatorname{diag}(d)[-1,1]^m$ and $k B\operatorname{diag}(b)[-1,1]^n$. By separating a point outside a compact convex set using its nearest point,
\[
                   k(t)=\max_{|y|=1} f_t(y)/\|D_t(y)\|_1 .      \tag{89.2}
\]
With no remaining rows set $k=0$. Otherwise the denominator has a uniform positive lower bound on each compact regular interval. Thus $k$ is locally Lipschitz by the uniform Lipschitz bound on the quotients.

## 89.2 Eliminate optimizer differentiation

Choose primal optimizers $X_*$ as specified below and put $u=(X_*-X^0)/b$, $v=(BX_*+c)/d$ componentwise. For a.e. $t$ and every optimal $y$ of (89.2),
\[
 k'(t)=
 \frac{ y^T(B'X_*+c'-\operatorname{diag}(d')v)
       +(B^T y)^T\big((X^0)'+\operatorname{diag}(b')u\big)}
       {\|D_t(y)\|_1} .                                        \tag{89.3}
\]

Indeed freeze $B$ and $y$ at $t$. At $t'$ a primal optimizer satisfies
\[
 y^T(B_{t'} X(t')+c_{t'})-(B^T y)^T(X(t')-X^0_{t'})
 \le k(t')\big(|y|\cdot d_{t'}+|B^Ty|\cdot b_{t'}\big).
\]
At $t$ this is equality by dual optimality. At differentiability times take differences approaching from both sides with $X(t')\to X_*$. The derivative of $X$ drops out since its surviving coefficient is $y^T(B_{t'}-B)$. Thus both derivatives agree. The derivative of the weight times $k(t)$ is $y^T\operatorname{diag}(d')v-(B^Ty)^T\operatorname{diag}(b')u$ by saturation of each nonzero multiplier at $t$. This proves the formula.

Choose a vertex of the compact optimizer polytope by successively maximizing coordinates on remaining faces. The active normals span the variable space since otherwise both signs of a small displacement in the common kernel are feasible at that vertex. Enumerate the finitely many bases and select the first giving a feasible solution at level $k(t)$ by an invertible linear system. On each selection set this solution is relatively continuous. Except for countably many points each such set has accumulation from both sides at its points, since points isolated on one side admit disjoint one-sided intervals free of the set for each choice of side. This suffices for the difference proof. With zero variables the constant empty array suffices.

Consequently if $k(0)\le K$, there is a violation by this network at time $t$ exactly when the integral of (89.3) exceeds $K-k(0)$ by absolute continuity and 87.6. The integrand equals the derivative a.e. This tests signed accumulation of **actual constraint variations**, including changes in all normalizing lengths. It requires first variations along the arc, not merely one linearized solution.

## 89.3 Uniform control

For two close parameters write $P_{\rm new}=P_{\rm old}R$ along every path. Let $m$ bound the finite connection difference as in $M$, in the old frames. In old accumulated frame length $l$,
\[
 \|R^{\pm1}\|\le e^{mL},\quad
 \|R-I\|\le e^{mL}-1,\quad
 \|R(l+h)-R(l)\|\le mhe^{mL}
\]
by integrating the relative transport equation $\dot R=-P_{\rm old}^{-1}(\nabla_{\rm new}-\nabla_{\rm old})_{\dot\gamma}P_{\rm old}R$. New segment lengths are at least $e^{-mL}h$.

Transfer an old minimizer by $z'=z$, $w'_\gamma=w_\gamma R_\gamma$. Meeting equations persist. Each old row vector has norm at most $1+2kL$ by direct anchor comparison. For a segment of old length $h$ the frame residual per component is bounded by
\[
 kh[1+2(e^{mL}-1)]+(1+2kL)mhe^{mL}
\]
by expanding the transferred difference into the old difference times the new relative matrix and the initial row times the relative matrix change. The position residual is at most
\[
                  kh^2+(1+2kL)me^{2mL}h^2/2
\]
since at distance $r$ along the segment the factor $R(l)R(l+r)^{-1}$ differs from identity by at most $me^{2mL}r$. Divide by new length and its square respectively. Expansion at zero gives $k_{\rm new}\le k+m(1+5kL)+O(m^2)$. Take $m\le |\Delta t|(M(t)+o(1))$. Applying the comparison to either side at differentiability times gives $|k'|\le(1+6Lk)M$. Integration proves (89.1).

## 89.4 Exact nonlinear obstruction for a fixed multiplier

For $y$ fixed put $D=K D_t(y)$ and $f=f_t(y)$. At zero let $\delta=\|D(0)\|_1-f(0)\ge0$. Let $d$ be the right derivative of $\|D(0)+tD'(0)\|_1$ at zero and $G=f'(0)-d$. The first-jet sign-change penalty is
\[
 J(t)=\|D(0)+tD'(0)\|_1-\|D(0)\|_1-td\ge0 .
\]
For each coordinate use the secant slope $S_j$ of absolute value between $D_j(t)$ and $D_j(0)+tD'_j(0)$, zero for equal inputs. Thus $|S_j|\le1$. Taylor's formula gives a strict violation for this multiplier exactly when
\[
 tG>\delta+J(t)+\int_0^t(t-r)[S\cdot D''(r)-f''(r)]\,dr.         \tag{89.4}
\]
All terms are bounded by 88 and ordinary product differentiation. If $G,\delta>0$ and the network persists in budget until $t=2\delta/G$ with $J(t)\le\eta\delta$ for some $\eta<1$, failure forces
\[
             \sup_{[0,t]}(|f''|+\|D''\|_1)
                        \ge (1-\eta)G^2/(2\delta).
\]
Indeed the integral must be at least $(1-\eta)\delta$ and the integral of its kernel is $t^2/2$. With zero slack and $G>0$ there is immediate violation by the right derivative. These conclusions concern a fixed network with the same regular endpoints. They leave open the size of the gain compared with the time to loss of that regular domain.

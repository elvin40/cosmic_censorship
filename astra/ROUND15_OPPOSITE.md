# 150.0 Can the packet itself build the extension?

**PROVED, logical countermodel outside vacuum.** Keep the observer, metric and flux tests. There are smooth globally hyperbolic metrics carrying packets of both orders whose every end is inextendible in C. This tests the converse of the main argument. It gives no vacuum counterexample.

On $(0,1)\times\mathbb T^3$ take
\[
 g=-dt^2+a(t)^2 h(t,x),
\]
where $h$ is any smooth Riemannian family through both endpoints. Let $r$ be distance in $t$ to the nearer endpoint and set $a=1+\epsilon r\sin(1/r)$ near each, with fixed $0<\epsilon<1/4$ and any positive smooth interpolation inside. No symmetry of $h$ is needed. The metric extends continuously in this presentation. Causal spatial speeds in $t$ are uniformly bounded. Inextendible causal curves cross every interior slice since finite interior time limits give spatial limits by the speed bound and compactness, hence continuation. Diamonds are compact by the same speed estimate and uniform limits of time-parametrized causal curves as in 129.2. The slice at $1/2$ is Cauchy. In either orientation toward an end write $t$ for increasing time.

## 150.1 Parallel frames can miss oscillation

Use global torus coordinate momenta $p_i=g(V,\partial_i)$ for unit future velocity $V$. Then
\[
 dt/ds=\gamma=\sqrt{1+a^{-2}|p|_h^2},\qquad
 dp_i/ds=\partial_i g_{\alpha\beta}V^\alpha V^\beta/2
\]
in geodesic proper time. Thus $|dp/dt|\le C|p|$ uniformly and the same estimate works in reverse. Compact momentum launches remain bounded to the end with $x,p$ Lipschitz in time. In the frame $e_0=\partial_t$, $e_i=a^{-1}\bar e_i$ with $\bar e_i$ obtained by spatial Gram–Schmidt for $h$, a parallel matrix solves
\[
                 P'=a'A(a,t,x,p)P+B(a,t,x,p)P .
\]
Indeed Christoffels and frame derivatives are linear in first metric derivatives and all other factors depend smoothly on $a,t,x,p$ in a compact range. With independent scale variable $u$ solve $\partial_u U=A(u,t,x,p)U$, $U(1,t,x,p)=I$. Substitution $P=U(a,t,x,p)Q$ cancels the $a'$ term. All remaining coefficients are uniformly bounded by smooth parameter dependence on compact ranges and bounded $x',p'$. The terminal prescription $Q=I$ gives $P=I+O(r)$ because $|a-1|\le Cr$. The result is Lorentz by conservation of inner products and the limiting frame. Dependence is measurable by integral iteration on interior intervals and the uniform terminal estimate.

Use the full flux of a sufficiently small closed launch momentum ball so all velocities have $\gamma<1.1$ and relative rapidities below 1 at meetings. All sufficiently small momenta at every late point are included by the reverse bound. All lifetimes are between fixed positive rationals. For $1.2h_{\rm step}<r<1.8h_{\rm step}$ these velocities have remaining time between $h_{\rm step}$ and $2h_{\rm step}$, so $M_j$ has a fixed positive lower bound. All contributing velocities have $r\le2.2h_{\rm step}$, hence $E_j=O(h_{\rm step}^2)$ by the uniform bounded velocity volumes, layer volume and terminal matrix estimate. This gives both packets.

## 150.2 No coordinate system restores finite energy

Suppose C holds as an extension regularity. Use a first exit graph as in 146, with timelike vertical $\partial_v$ and base $z$ in a compactly contained patch. Set $N=\partial_v/\sqrt{-g_{vv}}$ on the regular subgraph. In the positive norm in $N$-adapted frames,
\[
                       E=|\nabla N|_N\in L^2(dV_g)
\]
there by uniform coordinate comparison and the weak derivative assumption. Orient $t$ toward the end approached on these verticals. They tend uniformly on compact base sets to that time end, since they are monotone, begin a fixed distance from the other end and any sequence approaching the graph with interior times bounded away from the ends would have a convergent subsequence inside by compactness.

Write $\gamma=-g(N,e_0)$. Almost every vertical has finite integral of the magnitude of its acceleration $D=\nabla_N N$ in proper time by Fubini and Cauchy–Schwarz. Along it the momentum equation acquires the extra term $g(D,\partial_i)$ bounded by $C\gamma |D|$ by projection to $N^\perp$. The differentiated identities hold almost everywhere by local Lipschitz regularity in the interior. Thus $d|p|/dt\le C |p|+C|D|$ in the upper derivative sense. Equivalently $d\log(1+|p|)/ds\le C\,dt/ds+C|D|$ since $\gamma\le C(1+|p|)$. This gives a finite bound for $\gamma$ on each good vertical. A positive-measure subset has a common bound by countable union.

Take a smooth nonnegative compactly supported base cutoff $\phi$ positive on such a subset. At each sufficiently late original $t$ the verticals on its support hit the slice exactly once above a common bottom by monotonicity. Its volume element in these labels is comparable with $dz/\gamma$, since $dt/dv=\gamma\sqrt{-g_{vv}}$ and $dV_g=dt\,dV_t$. Hence $\int_{\rm supp}\gamma dV_t\le C$ and $\int\phi\,dV_t/\gamma\ge c>0$. Extend $\phi$ by zero off its slice patch. Its spatial derivative in direction $e_1$ is bounded by $C\gamma$ since the $N$-frame size of $e_1$ is at most $C\gamma$.

Put $n=g(N,e_1)$, $F=\arctan n$, $H=a'/a$. In the old frame $\nabla_{e_1}e_1=H e_0+O(1)$ by the spatial connection of $h$ and $\partial_t(a^2h)/2$. Therefore
\[
 e_1 F=-H\gamma/(1+n^2)+O(\gamma+E).
\]
Both occurrences of $e_1$ in $g(\nabla_{e_1}N,e_1)$ cost at most $\sqrt{1+2n^2}$ in the positive norm. Integrate against $\phi$ on almost every such slice. Integration by parts costs a bounded amount since $F$ is bounded, $\operatorname{div}_t e_1$ is uniformly bounded and $\int_{\rm supp}\gamma\,dV_t$ is bounded. Since $1+n^2\le\gamma^2$ and $H$ has a single value per slice, this gives
\[
                 |H(t)|\le C(1+\|E\|_{L^2(dV_t)}).
\]
This contradicts $H\notin L^2(dt)$, since $\cos(1/r)/r$ has divergent squared integral by substitution $u=1/r$ and all other terms of $a'$ are bounded. Thus neither end admits an extension in C. The metric need not solve any matter equations. In particular the term $a''/a$ in the timelike Ricci curvature precludes vacuum (it dominates the bounded and $O(1+|a'|)$ family terms on sequences with $|\sin(1/r)|=1$).

**HEURISTIC limit.** Packet synchronization suppresses a large oscillatory derivative by solving an auxiliary ODE in its primitive. A vacuum argument has to address why the equations forbid that loss or use stronger observations. The example alone does not establish either.

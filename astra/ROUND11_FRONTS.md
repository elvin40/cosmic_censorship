# 108.0 The time separation fronts of an arbitrary Lipschitz exit

**PROVED under stated inputs.** Work with the unrestricted smooth vacuum data of [77](ROUND8_SETUP.md) and any first timelike exit in a locally Lipschitz metric extension with locally $C^{1,1}$ charts and embedding. Orient toward the exit. Use a small chart $(t,x)$ in which $t$ is temporal, $\partial_t$ is future timelike and the first missing graph is $t=f(x)$ as in [83](ROUND8_LIPSCHITZ.md). Restrict to the lower side above the Cauchy surface $\Sigma$. Indeed choose a late regular point on the exiting timelike curve above $\Sigma$, then a chart whose lower subgraph is chronologically above this point, by vertical and short timelike links in the subgraph. Use several nested compact spatial boxes in this chart with positive margins. The following constants are local. No field equation is imposed beyond the graph.

Write $\tau(p)=d(\Sigma,p)$ and $\lambda(x)=\lim_{t\uparrow f(x)}\tau(t,x)$, possibly infinite. For $U$ above the maximum of $\tau$ on a fixed regular bottom face define $F_U(x)$ by the vertical level $\tau=U$, setting $F_U=f$ where that level is not reached. Put $D(U)=\sup_x(f-F_U)$ on the larger compact spatial box.

1. The fronts $F_U$ are continuous and increase uniformly to $f$. At an interior level point $p=(F_U(x),x)$ let $N$ be **any** future unit final tangent of a maximizing normal from $\Sigma$, $\gamma=N^t$ and $V=N/\gamma$. The coordinate $\gamma$ is comparable to the Lorentz factor relative to the normalized vertical. For all sufficiently large $U$ on the smaller box,
\[
                 \gamma^{-2}\le C D(U-1).                         \tag{108.1}
\]
Every sequence tending to the graph with $\tau\to\infty$ has, after extraction, a limiting backward segment of its maximizing normals normalized at the endpoint by $\gamma$. This segment has common positive parameter length, is null, is $C^{1,1}$ and lies entirely on the graph. Each of its points is a cluster point of diverging time separation. This last assertion need not give vertical divergence there.

2. Put
\[
        b_i(V)=-g_p(V,\partial_i)/g_p(V,\partial_t).
\]
At every such level point,
\[
       F_U(y)\le F_U(x)+b(V)\cdot(y-x)+C|y-x|^{3/2}.              \tag{108.2}
\]
At capped points the same estimate uses a past graph generator ending there, with $V$ its future tangent normalized to time component one. The graph itself satisfies this upper bound using such tangents. Along a graph generator continuing a fixed positive time both ways, $f$ has a two-sided expansion with the same error. For those points where $F_U<f$, with $W$ the corresponding graph tangent,
\[
                  |b(V)-b(W)|\le C D(U)^{1/3}.                   \tag{108.3}
\]
The constants can depend on the uniform two-sided generator length.

3. On every future graph generator $G(s)=(s,x(s))$, the vertical terminal value $\Lambda(s)=\lambda(x(s))$ is nondecreasing. At any point with finite value and finite right derivative, every bounded limiting vertical-approach maximizing tangent $N_*$ satisfies
\[
         \Lambda'(s)\ \ge\ -g(N_*,G'(s))\ \ge\ c/N_*^t .           \tag{108.4}
\]
Every sequence of such vertical approaches with $\gamma\to\infty$ satisfies $N/\gamma\to G'(s)$. In particular at every interior point of a generator interval with constant finite $\Lambda$, all these maximizing tangents have unbounded boost tending to infinity and align projectively with the generator. On an interval with constant infinite $\Lambda$ the same conclusion follows from parts 1 and 2.

## 108.1 Chart and elementary estimates

By [91.1](ROUND9_EARLIEST.md) time separation is continuous and strictly increasing on verticals. Continuity of $F_U$ follows by trapping an interior level between lower and upper strict inequalities on its vertical. At a capped point use lower strict inequalities and $F_U\le f$. Every regular point has finite time separation. Consequently $F_U\uparrow f$, uniformly on compact boxes by a finite subcover of the increasing open sets $f-F_U<\epsilon$.

Inside the chart all future causal vectors of unit time component have bounded coordinate norm and pairing with $\partial_t$ at most $-c<0$, by uniform cone bounds. Thus $\gamma$ and the vertical Lorentz factor are comparable. Interior maximizing geodesics normalized at an endpoint by $\gamma$ admit a uniform backward affine interval $[-h_0,0]$ when that endpoint has $t$ close enough to $f$ and spatial coordinate in the smaller box. Their speeds and accelerations there are uniformly bounded, with time speed at least $1/2$. Indeed, in the smooth interior expressed in these low regularity coordinates their acceleration is bounded by $C$ times squared coordinate speed. To see this even on curves in the exceptional set for second derivatives, the coordinate change from smooth coordinates is locally $C^{1,1}$. Along any compact regular segment the acceleration inequality holds almost everywhere in parameter for almost every nearby geodesic by the connection identity and Fubini in smooth geodesic flow coordinates on the tangent bundle. The integrated speed variation inequalities pass by $C^1$ convergence to the given geodesic. Bootstrap on the initial speed bound, shrink $h_0$ to fit the chart margins and require $h_0/\gamma<1$. This interval is available since the maximizer continues to $\Sigma$, $\tau$ is bounded below near the graph by the minimum on a regular bottom face, and the curve cannot hit a missing graph point.

Take $q$ at parameter $-h_0$. It has $\tau(q)=U-h_0/\gamma$ by maximality of subsegments. Shift $q$ vertically up by $\alpha/\gamma^2$, interpolating the shift linearly to zero at $p$. The squared speed differs from $-1/\gamma^2$ by at most $C_{h_0}\alpha/\gamma^2$ for small $\alpha$, using the Lipschitz metric and the uniform speed bound. Choose $\alpha>0$ making the curve future timelike within the chart for every such geodesic. A future timelike curve ending below the graph remains below it, by the strict crossing direction proved in [82.1](ROUND8_NULL.md). Thus $f(q_x)-q_t\ge\alpha/\gamma^2$, proving (108.1). The same normalized geodesic segments along a diverging sequence admit $C^1$ convergent subsequences by the speed and acceleration bounds. Their limiting squared speed is zero and all limiting points lie on the graph by the uniform convergence of $F_{U-1}$, since every such point of the original segments has $\tau\ge U-1$.

## 108.2 The generator estimates

Use the existence of past null segments through all graph points from 83. These can be continued a uniform short time into the past in the chart, on a smaller box. Here are details. Consider lengths in coordinate time of all past graph segments from one point, allowing continuation by concatenation. The spatial velocities are uniformly bounded. A limit of segments realizing the supremum up to the chosen short time exists by uniform Lipschitz compactness. It stays on the graph and is causal. Indeed on a sufficiently short interval all normalized velocities lie in an arbitrarily small enlargement of a single closed convex cone by metric continuity. The bound transfers to secants and limits and then to derivatives at differentiability points. A shorter supremum would permit another past segment from the limiting endpoint, since the prescribed duration ensures a chart buffer.

These segments are maximizing within the chart. A positive-length causal competitor would yield a timelike curve between the endpoints, contradicting graph achronality. For detail parametrize by chart time. Such a competitor has a measurable set $A$ of positive measure on which the squared speed is below some $-\delta<0$. Perturb its time by $\epsilon z(t)$ with $z$ initially and finally zero, taking $z'=K|z|+1-M{\bf1}_A$. Choose $K$ large and then $M$ so the final value is zero. Indeed the integral equation is Lipschitz in $z$ with continuous dependence on $M$. The terminal value is positive at zero. After division by $M$ the large $M$ limit solves $w'=K|w|-{\bf1}_A$ with initial zero, whose solution $-\int_{t_0}^t e^{-K(t-s)}{\bf1}_A(s)\,ds$ is negative at the end. Outside $A$ the first-order reduction of squared speed is at least $2c\epsilon(K|z|+1)$ against a metric error bounded by $C\epsilon |z|$ and an $O(\epsilon^2)$ remainder. On $A$ fixed slack suffices. Thus the curve becomes uniformly timelike, and short chords give a polygonal timelike competitor by uniform cone margins and convexity.

**CITED, opened.** [Lange–Lytchak–Sämann, Theorem 1.1](https://arxiv.org/pdf/2009.08834) gives a $C^{1,1}$ Filippov geodesic parametrization of such a maximizing curve in a Lipschitz metric. Its affine acceleration is bounded almost everywhere by $C$ times squared coordinate speed because the essential Christoffel bounds also bound the Filippov convex hull. Speed cannot vanish at a point, by the integrated inequality and nonconstancy. In chart time the quotient rule and the causal speed bound now give uniformly bounded acceleration. In particular every generator used here has a uniform quadratic Taylor estimate in time, independently of its chosen length inside the chart.

## 108.3 Support by endpoint variations

At an interior level use its normalized maximizing segment. At a graph point use a backward generator in chart time. Write $p$ for the current endpoint and $V$ for its normalized tangent. Given a small spatial increment $d$, let $h=\sqrt{|d|}$ and
\[
            \Delta=(b(V)\cdot d+B|d|^{3/2},d).
\]
On the final parameter interval of length $h$ add a displacement varying linearly from zero to $\Delta$. At $p$, $g(V,\Delta)\le-cB|d|^{3/2}$. The entire displacement has norm at most $C|d|$ with constant independent of $B$ once $hB\le1$. At every parameter the change in squared speed is therefore at most
\[
                 -2cB|d|+C'|d|.
\]
Indeed displacement changes metric by $O(|d|)$, the velocity change $\Delta/h$ has square $O(|d|)$, and replacing the undisplaced metric and tangent in the cross term by their final values costs $O(h)|\Delta|/h$. Fix $B$ sufficiently large. In the graph case the varied curve starts on the graph and is future timelike so ends above it. In the interior case if it ends strictly below the graph, the whole comparison is regular and has strictly larger proper time, so its endpoint has $\tau>U$. If it ends on or above the graph the upper comparison is automatic. This proves (108.2) for all sufficiently small increments. Reverse the time orientation on a forward generator to obtain the graph lower comparison with the same linear term.

At a two-sided generator point compare the lower graph estimate minus $D(U)$ with the upper front estimate for $d$ in both directions of each spatial coordinate, of length $\ell$. This gives
\[
              |b(V)-b(W)|\le C(\sqrt\ell+D(U)/\ell).
\]
Taking $\ell=D(U)^{2/3}$ proves (108.3) for large $U$ whenever $F_U<f$. A normalized null direction is determined by $b$ since its lowered covector is determined up to scale and its time component is fixed. Thus at a vertical divergent point in a two-sided segment, every normalized maximizing tangent converges to the generator tangent.


## 108.4 Transport along the boundary

Shift the generator down vertically by $\epsilon e^{-Ks}$ on any fixed compact parameter subinterval. Its time velocity increases by $K\epsilon e^{-Ks}$, so the curve becomes future timelike by the same uniform cone and Lipschitz estimates as in 108.2, for fixed $K$ large and then $\epsilon$ small. It lies below the graph. Monotonicity of $\tau$ along the shifted curves gives monotonicity of $\Lambda$ by taking the limit.

Recenter a point of finite value and finite right derivative at $s=0$. Put $p=G(0)$, $W=G'(0)$. Take regular points $p_n=p-\epsilon_n\partial_t$ vertically below $p$ with $\epsilon_n\downarrow0$, writing $N_n,\gamma_n,V_n$ for any choice of normalized data as above. Suppose first $N_n\to N_*$ boundedly. Vary the final segment of affine duration $h=\sqrt s$ by a linear displacement from zero to $\Delta=G(s)-p$ so that the new endpoint is vertically below $G(s)$. The squared speed difference is $2g_{p_n}(V_n,\Delta)/h+O(s)$ by the estimates of 108.3. With bounded $\gamma_n$ the varied velocity stays timelike for small $s$ and the curve lies below the graph. Taylor expansion of the square root around $\gamma_n^{-2}$ gives proper length
\[
              h/\gamma_n-g_{p_n}(N_n,\Delta)+O(s^{3/2}).
\]
Concatenate with the earlier part of the maximizing normal and send $n\to\infty$. Since $\Delta=sW+O(s^2)$ this proves the first bound in (108.4). In an orthonormal frame with time vector the normalized vertical, $W$ has time component bounded below and its spatial norm equals that component. If $a$ is the time component of $N_*$ there, then $-g(N_*,W)\ge c(a-\sqrt{a^2-1})\ge c/(2a)$, proving the second bound by comparability.

Finally suppose $\gamma_n\to\infty$ but $V_n$ tends along a subsequence to a different future null vector $V_*\ne W$. Set $h=\kappa\sqrt s$ for a small fixed $\kappa>0$ and take the starting point $q_n$ of the last affine interval of length $h$ on the normalized maximizing segment. The straight chord from there to $G(s)-\epsilon_n\partial_t$ has displacement $h V_n+s W+O(h^2+s^2)$. Along the chord the metric differs from $g_p$ by $O(h+\epsilon_n)$ for $s<h$. Thus the squared speed in unit parameter is bounded above by
\[
           -c h s+C h^3+o_n(1)
\]
for small $s$, using $g_p(V_*,W)<0$ and taking $n\to\infty$ at fixed $s$. The constant in the cubic term is independent of $\kappa$ for $s<h$. Choose $\kappa$ so $C\kappa^2<c/2$. The chord is then future timelike for large $n$ and lies below the graph. Its length is at least $c'\sqrt{hs}$ whereas the original terminal length is $h/\gamma_n$. Sending $n$ to infinity gives $\Lambda(s)-\Lambda(0)\ge c''s^{3/4}$, impossible at finite right derivative. Compactness of normalized directions proves the stated alignment without subselection.

**HEURISTIC limit.** These are restrictions on every first Lipschitz exit, including the local extension supplied by [87](ROUND8_LINEAR.md). The normalized directions refer to maximizing normals. They need not be the directions of vacuum waves emitted by any chosen perturbation. The decay of $D(U)$ is uncontrolled in terms of data norms. The alignment estimate alone produces no signed perturbation.

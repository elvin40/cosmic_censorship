# 95.0 The persistent alternative forces an open failure or dense curvature measurements

**PROVED under stated inputs.** Work on a cone patch of [77](ROUND8_SETUP.md) in the unrestricted AF vacuum data with the additional launch bounds of [86](ROUND8_ALARM.md) on a comeagre set. The following is a dichotomy.

* If the second alternative of 86 is absent on every subopen, then a nonmeagre failure of even **uniform** completeness implies there is a nonempty data open $O$, a fixed nonempty angular cap $U$, a fixed $S$ and a finite integer $T$ such that
\[
             A_d(s,\omega)\le T\qquad
          (d\in O,\ s>S,\ \omega\in U).                         \tag{95.1}
\]
In particular then generic W, generic uniform W and density of data satisfying pointwise W coincide. Persistent alternative 1 on an open set also forces (95.1) under this same absence assumption, without assuming a moving-angle W1 witness.
* In this case one may shrink the data open and increase the starting radius to have nondegenerate terminal Jacobi columns and locally bounded full incoming curvature integrals as in 90 for **all** these launches. Then on a smaller open region one of the following three phenomena occurs. All its data violate S2's inextendibility target, or bounded-speed backward curvature concentration occurs on a residual set of data and launches in a fixed finite launch window, or arbitrarily large sheet boosts do. The last two possibilities are specified below. The first can be taken with the strict common margin of 94.

## 95.1 An entire open patch of short lifetimes

Fix the integer time and rational threshold in the second alternative of 86. The event of some strict finite observation beyond $N$ is open and decreases with $N$. If on no nonempty open are these events dense for every cutoff, the intersection of their closures has empty interior. Off this closed nowhere dense set, observations stop eventually. Intersect over positive rational thresholds and integer times. On the resulting comeagre set and under the launch bounds, on regular portions through each fixed budget, $w=o(1)$, $p^2+q=o(H)$ uniformly as $s\to\infty$, in the notation of 86.1, $H=1/(s\log^2 s)$. Also the full integrals stay below $s$ for all sufficiently large launches.

Fix one such datum and a sequence of arbitrarily late short launches at some common budget $T_0$. For the Jacobi comparison in [80.1 and 80.4](ROUND8_ACTION.md) with cap $T=T_0+1$, we may use
\[
                 w_{\rm path}=K s^2|\omega'|^2+C H(s)
\]
at every sufficiently late launch. This follows by the component estimates of 80.4. The cost tail of $H$ is integrable, so a deterministic path suffices. At a short launch $(R,\omega_0)$ take any final angle within $d/\sqrt R$ and traverse the short sphere geodesic at constant speed for $0\le u\le R$, then hold position. Solve $s'=1+\zeta(\omega')$, $s(0)=R$, as in 80. The bound $|\zeta|\le C s$ gives $|s-(R+u)|\le C' d\sqrt R$ on the first interval by Gronwall, with constant offset afterwards. In particular $s\ge R/2$ and $s\le3R$ on that interval. Kinetic cost is at most $9K d^2$. Potential cost is bounded by $C R H(R/2)+C\int_R^\infty H$, tending to zero. Choose $d>0$ small and then $R$ large to spend less than $1/2$. The comparison forces $A<T$ on the whole cap for all $s>3R$.

If uniform completeness fails on a nonmeagre set, this construction applies to a nonmeagre subset. Countably many choices of $T$, integer $S$ and caps in a countable sphere basis suffice by shrinking the cap and increasing the cutoff. For each choice, (95.1) for a single datum is closed in the patch since $A$ is lower semicontinuous at fixed labels and arbitrary intersections preserve closedness. One closed set has nonempty interior. An open of persistent short minima already gives nonmeagre failure of uniform completeness. The implications for genericity and density now follow by the Baire property and the obvious implication from uniform to pointwise.

## 95.2 Fixing the estimates on the data open

In the open just obtained the launch bounds with integer constants $c^{-1},C$ (decrease $c$ if necessary) and integer starting radius are closed tests by finite continuity. They cover a comeagre subset, so fix them on a subopen. For $T+1$ choose a common small rational $\epsilon$ and sufficiently large common radius as in 90.5 to ensure screen invertibility whenever the two tests of 86 are absent. The constants in that argument depend only on $c,C,T$ and the smallness condition $w\le1$. Absence of the dense observation alternative yields a further subopen on which those tests are absent after one fixed cutoff: choose a cutoff for which the open event is not dense there and take the complement of its relative closure. This proves the asserted bounds for all launches in the open cap past the increased radius. For (90.1) use local label boxes with a bounded upper launch radius and time cap strictly below $T+1$.

## 95.3 A common finite window

If extendible data contain an open subset here, 78 and Baire give a fixed test there on a smaller open, and 94 gives its common margin. Otherwise by 78 the inextendible data are residual. Fix any bounded open label box $B$ compactly inside $(S,\infty)\times U$. In the product $O\times B$, inextendible data times all labels form a comeagre subset by taking products of dense opens. For each integer $n\ge1$ define these open observations at $(d,y)$.

1. $P_{m,n}$, with fixed integer $m\ge2$. Some launch within $1/n$ of $y$ in $B$, at positive regular time below $T+1$, admits a past unit timelike shot with initial component norm below $m$, duration below $1/n$ and integrated parallel curvature above $n$.
2. $Q_n$. Two distinct regular parameters with labels in $B$ within $1/n$ of $y$, positive times below $T+1$ differing by less than $1/n$, map to the same point with both differentials invertible and relative frame norm above $n$.

Use fixed smooth frames on the initial label box. The events are open by regular persistence and local inversion as in 90.5. By the local theorem of [90](ROUND9_RAYS.md) the comeagre subset above lies in
\[
               \bigcup_{m\ge2}\bigcap_n P_{m,n}
                        \quad\cup\quad \bigcap_n Q_n .
\]
Indeed if the boost alternative fails, the short timelike integral bound must fail for some one velocity bound in every neighborhood for arbitrarily short times and arbitrarily high thresholds. Increase that velocity bound by one for strictness. One of the indicated countably many $G_\delta$ sets is nonmeagre. Its closure has interior, containing a product subopen. On this subopen every one of its open tests is dense, proving the assertion. If desired, the quantifiers separate. For a countable basis of label subopens, project the intersection of each test with each such subopen onto the data factor. Those projections are open dense. On their countable intersection the corresponding test is dense open in the label factor for every $n$.

**HEURISTIC limit.** This rules out an unstable, merely nonmeagre W failure without dense curvature observations of 86. It gives no construction of a stable failure. The bounded-velocity events can be extremely short and the sheet events involve different incoming histories. Neither follows just from the size of curvature on the launch cone.

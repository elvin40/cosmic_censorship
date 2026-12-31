# 10.0 Unrestricted vacuum censorship, 30 December 2026

**CONJECTURE.** Neither conjecture is settled. I found an exact obstruction to first-order localized gain and an integral obstruction to maintaining a lower bound throughout the perturbation. I did not show that every open set admits a successful perturbation. I also did not construct an open set on which every perturbation fails.

**Scope.** Use the full smooth $3+1$ vacuum constraint spaces of [77](ROUND8_SETUP.md), $\Lambda=0$. Each asymptotically flat end has $h-\delta=o(r^{-q})$, $k=o(r^{-1-q})$ with all derivatives and $1/2<q<1$. Use the corresponding weighted smooth topology. For strong censorship also allow closed slices. Generic means comeagre on the specified fixed manifold. The strong target is inextendibility of the maximal globally hyperbolic development (MGHD) with locally Lipschitz metric and locally $C^{1,1}$ atlas and embedding. The weak target is divergent transverse affine lifetimes on every generator of the selected early cones. As in round eight, the early cone input E is separate. No theorem here asserts E.

## 10.1 The signed perturbation question

**PROVED under cited inputs.** In the observer test of [87](ROUND8_LINEAR.md), measure path length by integrating Euclidean velocity components in the parallel frame. Write $C_d(L)$ for the least simultaneous tolerance for every finite network of paths of length below $L$. Write $\tau_d$ for the observer lifetime. By [94](ROUND9_DILATION.md) failure of S2 on an open is equivalent, after shrinking, to a fixed test with
\[
   \tau_d\le (1-\eta)L/100,\qquad C_d((1+\eta)L)\le(1-\eta)K
\]
for some $\eta>0$. The question is whether such an open can exist.

**PROVED under cited inputs.** [96](ROUND10_LOCAL.md) solves the localization problem on any relatively compact coordinate ball. With zero local Killing initial data (KIDs), every smooth supported linearized constraint direction integrates. With KIDs a finite smooth residual describes all small solutions exactly. Its second derivative is the negative pairing of the quadratic constraint variation with the KIDs. The proof uses the linear theory of Isett–Mao–Oh–Tao, with a translation averaging argument to preserve smoothness. This result supplies actual data curves. It does not assume the whole manifold has no symmetry.

**PROVED under stated inputs.** For one continuing finite network and fixed multiplier of [89.4](ROUND9_GAIN.md) put $u=\log(f/\|D\|_1)$ on its positive numerator region. A positive $u$ is a strict violation. On the proposed open, $u\le\log(1-\eta)<0$. In a ball with zero local KIDs, [104](ROUND10_DUAL.md) gives the optimal rate per unit supported Sobolev norm at the chart center as
\[
 m=\min_{z,\lambda}\|\ell_z-P^*\lambda\|,\qquad
 |z_i|\le1,\quad z\cdot D=\|D\|_1 .
\]
Here $P$ is the linearized constraint operator, $P^*$ the transpose on the indicated supported spaces, and $\ell_z$ lifts $df/f-z\cdot dD/\|D\|_1$. **One** choice of signs giving an adjoint covector is necessary and sufficient for zero optimal first-order gain. The proof allows ties and changes of sign. The multiplier never changes.

**PROVED under stated inputs.** [97](ROUND10_ASCENT.md) continues the perturbation by adapting its direction. Let $r$ be distance to the boundary of a bounded regular parameter domain. Let $\rho$ be its internal distance measured in units $|dx|/r$. From $x_0$ define $h(s)$ as the infimum of $rm$ within distance $s$ and with $u\ge u(x_0)$. The derivative at each seed includes the full nonlinear constraint correction. Every proposed open failure must obey
\[
      \int_0^\infty h(s)\,ds\le \sup u-u(x_0)
                            \le\log(1-\eta)-u(x_0).            \tag{97.3}
\]
A strict lower profile with integral exceeding $-u(x_0)$ forces a violation in finitely many pieces through the same endpoints. Section 104 passes from finite packets to the full supported kernel on a high Sobolev comparison domain. Such a domain exists locally for each fixed regular experiment. Its size is uncontrolled over networks. Near the supremum a single approximately active sign gives arbitrarily small radius-weighted response against **all** supported unit seed directions.

**PROVED under stated inputs.** [102](ROUND10_SCALE.md) localizes even an entire deformation of an interior region when its transition can be covered by the specified balls without KIDs. It solves simultaneous equations on overlapping balls. For a localized dilation by $e^{-t}$ the exact logarithmic gain is $t$ for a pure frame or pure position multiplier. Mixed multipliers give a piecewise quadratic crossing test in $e^{-t}$. The integral bound above is attained in the pure one-dimensional calculation. Scaling still needs a positive interval of at least $-\log(1-\eta)$ to reach threshold.

**HEURISTIC limit.** This breaks the proposal of a uniform nonintegrable lower rate on a putative open failure. The integral bound is necessary, not a characterization of every successful path. It can be small just because $r$ shrinks at an artificial chart edge. Neither first-order cancellation nor failure of the uniform estimate excludes a successful nonlinear perturbation.

## 10.2 Where a perturbation must come from

**PROVED under stated inputs.** [100](ROUND10_SHADOW.md) gives an exact exterior insensitivity result. If absolute time separation from the initial slice is bounded on the entire observer path ball, the union of initial causal shadows lies in a compact set. Even arbitrary vacuum replacements outside a sufficiently large compact set preserve the whole test, including paths that one might hope become newly available. The essential estimate projects the transported time direction geodesically back to the initial slice. The large coordinate speed of a boosted path cancels in the derivative of this projection.

On any open obstruction, after shrinking, either a common compact set suffices or a residual set has paths reaching unbounded absolute separation in one orientation. Relative Lorentz factors along a sequence of such paths then exceed each nondecreasing locally bounded $B\ge1$ with $\int^\infty du/B(u)=\infty$ at arbitrarily high separations. No signed wave amplification at the observer follows.

**PROVED under cited inputs.** [98](ROUND10_VOLUME.md) shows that for any increasing chronological sequence above the slice, bounded time separation is equivalent to finite spacetime volume of its collective past above the slice. Either forces relatively compact initial shadow. The proof bounds an integral of the initial boosts of all maximizing branches by four times the past volume, using the time separation from each foot as weight. A bound for one observer alone does not control all paths in 100.

## 10.3 What an incomplete infinity would look like

**PROVED under stated inputs.** [99](ROUND10_LIMIT.md) uses the launch bounds of [86](ROUND8_ALARM.md) and absence on the tail of its two regular curvature tests at one sufficiently small threshold per fixed budget $T$. Then
\[
 a_s(\omega)=\min(T,A(s,\omega))\longrightarrow f_T(\omega)
 \quad\text{uniformly},\qquad
 \|a_s-f_T\|_\infty\le C/\log s.
\]
The limiting function is continuous with logarithmic modulus. A lower angular comparison from vacuum continuation and an upper comparison from causality contract the angular differences on successive scales. In the common-cap scenario of [95](ROUND9_PATCH.md), after shrinking the data open one gets the same rate and modulus there for a budget above the cap bound. At a datum with the estimates at all budgets, failure anywhere forces bounded lifetimes in an angular open for all large launches.

**CONJECTURE.** I neither exclude a finite continuous limiting cut nor control the dense late curvature alternative in 86. Both remain obstacles to W1.

## 10.4 Opposite outcomes

**PROVED under stated inputs, comparison only.** [101](ROUND10_TRIAL.md) constructs a smooth vacuum datum with no global Killing field, a genuine local smooth null exit and strict observer slack. A nearby exact perturbation preserves short lifetime and breaks the same test with a fixed row comparison. The first variation of the loop holonomy vanishes. The example is locally homogeneous and the perturbation global. This is a failed counterexample, excluded from the unrestricted progress claims.

**NUMERICAL.** The [scale check](code/round10_scale.csv) for 101 shows a diagnostic radius near $10^{-62245}$ at parameter $0.01$. It tests the ratio of shift and holonomy, without the constants of the observer inequality. The actual crossing is proved analytically.

**PROVED under stated inputs.** [103](ROUND10_CUT.md) constructs the full short cap by deleting a causal future in any development satisfying its stated launch and achronality assumptions. It preserves the Cauchy data, charges, early cone and regular upper bounds. It fails maximality at a regular vertex. Thus those inputs and the causal comparison by themselves cannot exclude a cap. The [structure audit and failure log](ROUND10_FAILURES.md) records the other attempted mechanisms and literature comparisons.

## 10.5 Next step and probabilities

**HEURISTIC.** The highest priority is to test (104.1) on a sequence of small loops whose incoming histories are controlled in one common physical region. Seek a lower bound for the projected signed variation and a lower bound for the admissible comparison radius in the same norm. The compact-shadow branch of 100 is the first place to try. It removes the possibility that new witnesses require ever more remote sources. Compactness of initial shadows alone gives no uniform evolution time estimate near the exit.

**HEURISTIC.** For another comparable round I assign 5% to a useful effective lower bound on this product in an unrestricted branch, 3% to excluding an entire weak alternative, and below 1% each to a stable smooth vacuum counterexample or a resolution of either conjecture. These are subjective estimates.

**HEURISTIC.** [136 searches](ROUND10_SEARCH.md), counted by query string. Sections 96–104 underwent adversarial review. External inputs and reading status are in the numbered files. I make no priority claim.


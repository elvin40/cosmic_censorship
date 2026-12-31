# 9.0 Unrestricted vacuum censorship, 30 December 2026

**CONJECTURE.** S2 and W1 remain open. I found no stable counterexample. I proved a strict perturbation result at saturation, excluded a compact-horizon mechanism on every open set, and obtained a common angular cap of incomplete rays conditional on the absence of the second alternative in 86. I did not exclude or construct either alternative unconditionally.

**Scope.** Use the [full spaces and targets of 77](ROUND8_SETUP.md). These are smooth vacuum data in three spatial dimensions with zero cosmological constant. On each of finitely many asymptotically flat ends use weighted smooth little-oh decay of orders $q,1+q$ for $h-\delta,k$, with $1/2<q<1$ and one extra power per derivative. Strong censorship also includes closed slices. Generic means comeagre in the full constraint space for each fixed manifold and weight. There is no restriction to a symmetry or to data close to a solution.

## 9.1 Can the finite observer test be broken?

**PROVED under cited inputs.** [87](ROUND8_LINEAR.md) identifies generic inextendibility for locally Lipschitz metrics with S2, using locally $C^{1,1}$ charts and embeddings. For an observer based at a marked frame let $\tau_d$ be its remaining proper lifetime. Measure paths by integrating the Euclidean speed in its parallel frame. For a finite network let $k$ be the least tolerance for the simultaneous position and frame comparisons (87.1). Write $C_d(R)$ for the supremum of $k$ over networks with each whole path shorter than $R$. The strict dual violation (87.2) is equivalent to $k>K$. For each fixed test, S2 requires a datum in every nonempty open of its domain with $\tau_d>L/100$ or $C_d(L)>K$.

**PROVED.** [94](ROUND9_DILATION.md) constructs smooth vacuum perturbations $d_c$ retaining the observer even after a prescribed chain of geodesic links. It rescales the spacetime, solves the chain backwards, changes the slice on a compact patch and restores the asymptotic coordinates. For $c$ near one,
\[
 \tau_{d_c}=c\tau_d,\qquad C_{d_c}(R)=c^{-1}C_d(R/c).
\]
At $C_d(L)=K$ take $c<1$ and an original network with $k>cK$. All its endpoints survive and its lengths decrease. Its new tolerance exceeds $K$ even if the original supremum was never attained. For $c=1-t$ the gain is $tk+t^2 k/(1-t)$. This is an actual nonlinear crossing.

**PROVED under stated inputs.** Failure of this fixed test throughout some nonempty open is equivalent to existence of a possibly smaller nonempty open and a common $\eta>0$ on which
\[
       \tau_d\le(1-\eta)L/100,\qquad
       C_d((1+\eta)L)\le(1-\eta)K.                              \tag{94.2}
\]
This is the remaining open-set obstruction. The scaling proof settles boundary equality. It preserves the existence of an extension.

## 9.2 What the derivative has to beat

**PROVED under stated inputs.** [88](ROUND9_RESPONSE.md) differentiates the wave evolution, frames, developed velocities, lengths and meeting matrices twice through the same finite endpoints along smooth constraint curves. Its bound (88.1) controls the error in the finite separation test. A finite subdivision can certify every strict crossing by a continuing network. [92](ROUND9_CONSTRAINTS.md) integrates any smooth linearized constraint direction at closed data with zero adjoint kernel and controls the initial nonlinear correction. This last construction has no claimed general asymptotically flat version here.

**PROVED.** [89](ROUND9_GAIN.md) eliminates the meeting equations. Formula (89.3) differentiates the optimized tolerance almost everywhere without differentiating the optimizer. The signed integral must exceed $K-k(0)$. For a fixed multiplier write $\delta$ for initial slack, $G>0$ for first gain and $J$ for the cost of sign changes in the linear prediction. If $\delta>0$, the network persists in budget through $t=2\delta/G$ and $J(t)\le\theta\delta$ for $\theta<1$, noncrossing forces
\[
 \sup_{[0,t]}(|f''|+\|D''\|_1)\ge (1-\theta)G^2/(2\delta).
\]
Here $f-\|D\|_1$ is the signed test of 89.4, which also gives the exact remainder. Independently of network size, the change of $\log(1+6Lk)$ in absolute value is at most $6L\int M$, with $M$ the supremum of the connection variation in the specified transported frames.

**HEURISTIC.** Under (94.2) I cannot produce a constraint perturbation forcing enough signed gain while keeping the endpoints. The second derivatives may grow at the scale above, the sign penalty may be large, or the regular interval may end first. Equations (88.1) and (89.4) decide a given continuing experiment. They do not exhaust all new paths appearing under a perturbation. A universal nonlinear lower bound is missing.

## 9.3 Could a smooth open set actually be extendible?

**PROVED under cited inputs.** [93](ROUND9_COMPACT.md) proves that data realizing the following mechanism are nowhere dense. Take a smooth Ricci-flat extension with the original slice closed and acausal, a partial Cauchy surface whose open domain is the development. Suppose the entire future Cauchy horizon is nonempty, smooth, connected, compact without boundary and totally geodesic, with a future incomplete generator and its inner collar in the development. The same conclusion holds to the past. This mechanism is impossible for noncompact slices.

**PROVED under cited inputs.** The compact horizon supplies nearby spacelike barriers with expansion $-1/\sqrt{-2t}+O(\sqrt{-t})$ in the normalized collar. The development then has a compact constant-mean-curvature Cauchy surface and a global Killing field. These two properties together are nowhere dense, even when the original slice has arbitrary mean curvature. The proof perturbs on the new slice, smooths the constrained data and transfers back. The conditional discussion of degenerate horizons in 93.3 is separate.

**PROVED under stated inputs.** The more general local Lipschitz case still allows a null boundary as in [83](ROUND8_LIPSCHITZ.md). [91](ROUND9_EARLIEST.md) gives a necessary global condition. Along an incomplete unit timelike geodesic from the initial slice with unbounded time separation $u$, the relative Lorentz factor to maximizing normals exceeds every nondecreasing locally bounded $B\ge1$ with divergent $\int^\infty du/B(u)$ arbitrarily late. If some terminal separation is finite, the least such time is attained by a maximizing normal. Arbitrarily close to its initial direction and terminal length, either the integrated absolute parallel curvature or the final relative Lorentz factor is unbounded. The observation may be far from the proposed exit. This gives no universal wave blueshift rate there.

**CITED and HEURISTIC.** The [comparison and failure log](ROUND9_FAILURES.md) gives the precise causal-past alternative of Lesourd–Minguzzi under its additional hypotheses. It compares a continuous inner horizon with Lipschitz obstruction and a vacuum naked singularity with nonsmooth characteristic data. Neither supplies a stable smooth example for these targets.

## 9.4 Weak censorship and the two alternatives

**CONJECTURE.** Retain the early outgoing cone input E of 77 and the launch bounds of [86](ROUND8_ALARM.md). W asks that the transverse inward affine lifetime $A_d(s,\omega)$ tend to infinity along each generator. [W1](ROUND8_BRANCH.md) excludes a nested tree of open sets with short lifetimes at unbounded launch radii along a common direction for each surviving datum. Alternative 1 of 86 is a persistent short minimum over angles on an open. Alternative 2 requires dense finite inward curvature observations beyond every cutoff on one open, for a common time budget and threshold. They test screen, mixed and longitudinal tidal integrals at separate scales or a full curvature integral above $s$.

**PROVED under those inputs.** [95](ROUND9_PATCH.md) shows that if alternative 2 is absent on every subopen, either alternative 1 or nonmeagre failure of even uniform completeness forces
\[
   A_d(s,\omega)\le T\quad(d\in O,\ s>S,\ \omega\in U)
\]
for a nonempty data open $O$, a fixed open cap $U$ and fixed finite $S,T$. This is for every datum and every indicated launch. An affordable angular change from one short ray gives the cap for one datum. Countable selection and closedness give the open set. Under the same absence hypothesis, density of pointwise completeness suffices for generic uniform completeness.

**PROVED under those inputs.** [90](ROUND9_RAYS.md) and 95 then force an open S2 obstruction or, after restriction to a common finite launch window, one of two residual observations in the product of data and labels. Either very short backward timelike segments of bounded starting speed carry arbitrarily large integrated curvature, or distinct nearby regular ray parameters meet with arbitrarily large relative frame boosts. The test uses four fixed past endpoints to construct Lipschitz coordinates when the bounds and injectivity permit this. An unbounded boost can send a limiting shot along the missing graph.

## 9.5 Assessment and next experiment

**HEURISTIC.** My first choice is a localized constrained perturbation selected by a fixed dual multiplier in 89.4. Seek a signed transport estimate on the full parameter interval of length $2\delta/G$, controlling $J$ and the second variation in that same multiplier. Prove or break it first on an open satisfying (94.2). Success for a datum in each such open would give S2. For W1 the highest-value missing estimate would suppress the observations of 86 on a subopen for each prescribed cutoff-independent threshold and time budget. Even then the common cap must be excluded.

**HEURISTIC.** Subjective chances for one more comparable round are 5% for a useful gain estimate inside the strict margin, 3% for excluding one of 86's alternatives in the full space, below 1% for constructing a stable failure and below 1% for settling either unrestricted conjecture. These are judgments about this approach.

**HEURISTIC.** [174 searches](ROUND9_SEARCH.md) counted by query string. Independent adversarial reviews covered 88–95. The [failure log](ROUND9_FAILURES.md) records the candidates and why they stop. There is no numerical claim. Exact inequalities settled the finite threshold tests. No short computation identified here can certify the remaining uniform open-set statements.

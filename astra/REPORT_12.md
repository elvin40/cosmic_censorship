# 12.0 Unrestricted vacuum censorship, 30 December 2026

**PROVED under cited inputs.** The main results are [121](ROUND12_GLOBAL.md) and [123](ROUND12_AF.md). In the full smooth vacuum constraint space on any connected closed three-manifold, data without global Killing initial data are open dense. On a comeagre set the maximal development has no local Killing field on any connected open region. No constant-mean-curvature assumption enters. The argument addresses the smooth zero-cosmological-constant case of the question following [Beig–Chruściel–Schoen, Theorem 1.3](https://arxiv.org/pdf/gr-qc/0403042#page=3), **CITED, opened**. I make no priority claim. Independent expert checking is particularly warranted here.

**CONJECTURE.** Both censorship targets remain open. The full settings are those of [77](ROUND8_SETUP.md). Use smooth vacuum data in $3+1$ dimensions with zero cosmological constant. Strong censorship asks for generic inextendibility with locally Lipschitz metric and $C^{1,1}_{loc}$ atlas and embedding. It allows closed slices and the specified asymptotically flat ends. The weak target uses transverse affine completeness on each end under the separate early cone hypothesis E. On the ends the topology uses all derivatives of $h-\delta=o(s^{-\beta})$, $k=o(s^{-1-\beta})$, $1/2<\beta<1$, with one further power per derivative. Generic means comeagre. The residual spacetime rank conclusion also holds on the unrestricted asymptotically flat spaces by [123](ROUND12_AF.md).

## 12.1 The cost in spacetime

**PROVED.** [112](ROUND12_ENERGY.md) gives an obstruction even on moving sections. Under (112.1) the pulse forces negative Kretschmann scalar of magnitude at least $c A^2/r^2$ on volume at least $cr^3$. The final derivative of curvature has spatial $L^2$ norm at least $cA/\sqrt r$. Equation (112.3) gives the necessary growth of integrated connection, foliation and wall costs if the returned data converge smoothly. The proof uses the commuted Bianchi system and an integration by parts that avoids the supremum of curvature. A large boost alone cannot fake the scalar. The estimates leave unbounded incoming flux and degenerating slabs open.


## 12.2 Attempt at a counterexample

**PROVED under cited inputs, comparison only.** [113](ROUND12_EXAMPLE.md) constructs a single smooth closed vacuum datum with a genuine smooth local exit, a strict short observer test and no local Killing initial data on any open set meeting the exterior of a solid torus. That exterior can occupy arbitrarily close to the whole initial volume. The volume argument does nothing to remove the local symmetry supplying the exit. Arbitrarily small exact smooth perturbations break this very test, even fixing a neighborhood of any preassigned exterior point. This datum realizes the individual exit requirements. The requirements involving *all nearby deformations* already fail for it. There is no claim of unrestricted stability.


## 12.3 Weak censorship and the causal past

**PROVED under stated inputs.** [116](ROUND12_PAST.md) uses the weak obstruction of [99](ROUND10_LIMIT.md) and [107](ROUND11_SHEET.md). Assume a late open cap with bounded transverse affine lifetimes, the stated uniform launch and curvature bounds, and inextendibility even for continuous $W^{1,p}_{loc}$ metrics at one fixed $p>4$. For every sufficiently large fixed launch radius $S$, regular events approaching a missing sheet point there have causal predecessors arbitrarily close to arbitrarily remote outgoing launches. The angular error is $O(S^{-1/2})$. If the limiting lifetime in the tested direction is positive, causal paths to such a region from one fixed event have unbounded proper time. The proof replays past-directed paths with the same frame velocities. The terminal events escape. There is no contradiction with compact causal diamonds. This result does not exclude the cap or treat the alternative of large curvature observations.


## 12.4 Two spatial scales

**PROVED under stated inputs.** [114](ROUND12_JET.md) uses the vacuum Weyl tensor and its first derivative at the center. At $k(p)=0$, the four translations and six Lorentz directions of the flat adjoint kernel split at orders three and two respectively if $(v,B)\mapsto\nabla_v W+B\cdot W$ is invertible. The proof identifies the adjoint coefficients by moving the slice and differentiating its curvature in an orthonormal frame.

**PROVED under stated inputs.** [115](ROUND12_BALANCE.md) gives a matching two-sided threshold up to constants. Prescribe the momentum pulse of 110 at physical radius $r=\rho\lambda$, allow correction in the ball of radius $3\rho$, and bound that correction by $C_0\rho\lambda^{3/2}$ in $H^2\times H^1$ after scaling by $\rho$. Necessarily $r\le C\rho^{7/3}$. Conversely $r\le c\rho^{7/3}$ suffices for small $c$ with the rank hypothesis above. The exact smooth vacuum family retains the signed boost $a r+o_A(r)$ uniformly through $0\le a\le A$. Moving patches require uniform Taylor and matrix bounds. Section 115.4 gives a sufficient inequality for a varying inverse. These are sharp estimates for the specified prescription and correction norm. Smooth return to the original slice is a separate problem.

**PROVED.** On such patches (112.1) holds. Hence the right side of (112.3) must grow at least as $\rho^{-7/6}$ for smooth return at fixed amplitude, by substitution. Even then the accessible loop at bounded relative frame would defeat the test for sufficiently large fixed $A$ by [110.3](ROUND11_NONLOCAL.md).


## 12.5 A necessary rate at every order

**PROVED.** [117](ROUND12_HIERARCHY.md) improves the return test. On any comparison slab with the causal cutoff stated there let $D$ integrate the normal deformation and let $V$ bound the spatial cutoff gradient, normal derivative, square root of the supremum of curvature and time integral of that supremum, as in 117. Then for the pulse to return to smoothly converging data,
\[
 \liminf \frac{\log V+CD}{\log(1/r)}\ge1 .
\]
The numerator must also grow at least at rate $7/3$ relative to $\log(1/\rho)$ under 115. The argument propagates *all* spacetime derivative slots, retaining a constant linear in derivative order in the exponent. Final high derivatives are detected even though the prescribed profile converges only at low order. There is no assertion that one can find a low-cost slab in every development.


## 12.6 A test using only first derivatives

**PROVED.** [118](ROUND12_CONNECTION.md) removes the curvature cost. On every such slab with bounded $\int n(P+\Gamma)$, write $\Gamma$ for spatial frame connection size, and $L$ for one plus this size and the gradients of the partition and causal cutoff. Then
\[
           1+\int n\Gamma L^m\,dt\ \ge c_m r^{-m+1/2}
                 \qquad(m=1,2,\ldots).
\]
This forces the same logarithmic lower exponent one on $\sup L$. The proof starts interpolation one order below curvature. Its bottom step integrates the spatial connection identity in vacuum. The wall restriction is genuine. A short observer's bounded chart need not cover the causal past of a pulse.


## 12.7 Testing the opponent's use of symmetry

**PROVED under cited inputs.** [119](ROUND12_DENSITY.md) is a comeagre statement in the full closed smooth vacuum data space. Either every Cauchy slice has a global Killing initial datum, or the Weyl test (114.2) holds on an open dense set of spacetime points. In the second branch even one open region with an exact local symmetry is impossible. The proof gives a 34-parameter exact vacuum family controlling the full allowed curvature and first derivative at a point on a KID-free slice with $k(p)=0$, then moves between Cauchy surfaces. The density statement gives no uniform quantitative lower bound at late times.

**NUMERICAL.** [The rank diagnostic](code/round12_jet.csv) gave 12 independent spatial derivative columns per curvature array and rank 10 for the Weyl test. [The script](code/round12_jet.js) runs in plain JavaScript. Section 119 verifies the ranks analytically.


## 12.8 Removing the remaining symmetry branch

**PROVED under cited inputs.** [120](ROUND12_TAUB.md) and [121](ROUND12_GLOBAL.md) eliminate the first branch of 119 on an open dense set. A finite collection of oscillatory gravitational perturbations produces a regular zero of the quadratic charges unless a nonzero Killing initial datum obeys $N\ge |Y|$. In that exception the lapse is strictly positive. A stationary product supplies a complete maximizing timelike line by a selection argument using proper time on long segments. Lorentzian splitting reduces the problem to a flat product slice. One pure trace velocity there supplies the missing charge sign. The proof uses no CMC approximation theorem.

**PROVED consequence.** Thus a closed failure open must contain residual data admitting full-rank points arbitrarily close to every exit. This rules out the construction in 113 as a mechanism for every member of such an open. It leaves room for regular sides with no exact local symmetries and arbitrarily poor quantitative rank.

## 12.9 Extending the rank result to asymptotically flat data

**PROVED under cited inputs.** [122](ROUND12_END.md) and [123](ROUND12_AF.md) prove the same residual spacetime rank statement in the full asymptotically flat space of 77. A chain of overlapping balls carries the ten constraint moments out through one end. The weighted series converges since $\beta<1$. Averaging the inverse over rotations and dilations allows smoothness with decay in all orders. After creating one full-rank point outside, a supported perturbation in a ball joining it to the chosen event supplies the desired jet. This establishes no decay estimate on the evolving spacetime at infinity.


## 12.10 The observer's boost can be arbitrary

**PROVED.** [124](ROUND12_STEER.md) removes the frame restriction from 110.3 with a new choice of pulse. For *every* arriving frame of relative Lorentz norm $D$, it supplies an exactly closed spatial loop of arriving frame length at most $Cr$ and holonomy distance at least $cArD$ from identity. Its tangent is kept orthogonal to a parallel null vector so the boost never increases the length. A reflected pair of projected loops permits a scalar adjustment giving exact closure. Taking the Lorentz-skew part of the holonomy makes the error estimate uniform even when $D$ grows without bound. The same exact vacuum correction, two-scale threshold and return obstructions apply. Thus at a fixed sufficiently large amplitude, a returned pulse inside an S2 failure open **must lose every prefix to its center of length below half the budget**. Loss of bounded relative boost alone no longer suffices.

**NUMERICAL.** [Plane-loop test](code/round12_detector.csv) with [script](code/round12_detector.js). All 1,003 directions in the larger run, including the three coordinate axes, passed the leading sign and sampled transverse tests. The proof works for all directions independently of the computation.

## 12.11 The combined obstruction

**PROVED under stated inputs.** [125](ROUND12_OBSTRUCTION.md) puts the ingredients together. If S2 fails, take the open and common short-lived marked observer of (94.2). For a comeagre subset of that open, in either data topology, there are actual smooth vacuum families on Cauchy slices through arbitrarily late neighborhoods of that observer. Their centers escape every compact set. Before perturbation they cost less than $L/4$ to reach in the parallel frame length of the observer. One can choose the radii so that
\[
                   \log(1/r_j)/\log(1/\rho_j)\to7/3 .
\]
This uses a separate choice at each point. It is no lower bound on the usable physical radii. At a fixed sufficiently large amplitude every return inside the failure open forces the infimum of lengths to the center to be at least $(1+\eta)L-Cr_j$, where $\eta$ is the common margin of (94.2). Smoothly converging returns must also pay the geometric costs of 117 and 118 on any eligible comparison slabs.

**CONJECTURE.** The unresolved question is whether at least one of these constrained deformations can return inside the original open with a short path to its center. The theorem gives an explicit necessary disjunction and cost bounds. It is not a converse transfer theorem. No upper bound on the cost of actual backward evolution through singular geometry is proved. Even a construction with the correct amplitude and second form on a late slice can fail to have any suitable earlier Cauchy surface.

## 12.12 Distance to censorship

**HEURISTIC.** The single most promising next step is to prescribe a directed incoming gravitational wave on a regular null hypersurface in the past of the exit. Test the signal on the part of that same hypersurface reached by a continued short observer path. The advantage to seek is that a single transport problem would control the path and the signal together. A proof must still solve the characteristic constraints, return to the marked data topology, and obtain a signed holonomy above the length tolerance. The all-orders cost of the spatial pulse is a reason to test directed radiation separately.

**CONJECTURE.** No stable counterexample was obtained. The datum in 113 passes the individual strict exit test. It fails both the common perturbation test and the stronger generic absence of local symmetry. I found no single example combining an extendible exit with the full generic properties now required on residual data in any failure open. The nonsymmetry result gives no lower bound on radiation or instability. For weak censorship neither the large-curvature alternative nor the causal returns in 116 are excluded. The unrestricted early cone hypothesis is still separate.

**HEURISTIC.** My subjective chances in another comparable round are 10% for a useful signed null propagation bound with controlled access, 3% for actual return and access in an unrestricted branch, 3% for excluding the causal returns of 116 from its hypotheses alone, 2% for a smooth extendible example with dense full rank, below 1% for a stable failure open and below 1% for settling either censorship conjecture. These numbers are judgments about further work.

**HEURISTIC.** [176 search strings](ROUND12_SEARCH.md) including parallel investigations. The [failure log](ROUND12_FAILURES.md) records rejected steps. All proofs received a separate adversarial reading. The genericity argument in 119–123 merits independent expert review. The computations test algebraic and loop choices only. There was no numerical Einstein evolution.


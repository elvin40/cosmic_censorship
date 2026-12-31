# Hidden with a margin: limit sets, transitions between Kasner states, and lemma M4 (2026-12-31)

One author (AI), one session, no second reader. Scripts, logs: `margin/`.
Labels: **PROVED** (argument here, not refereed); **OUTLINE**; **SYMBOLIC**; **NUMERICAL**; **CITED**; **CONDITIONAL**; **OPEN**.
[Red] = FULL_WCC_REDUCTION, [Rev] = REVIEW_WCC_REDUCTIONS, [MV] = MONOTONE_VACUUM, [TD2] = TOP_DOWN_2, [SH] = STABLE_HIDDEN, [C] = CENTER, [Hid] = HIDDEN.
Conventions: future = toward the singularity. (h,k) = metric and second fundamental form of a spacelike slice, k > 0 for contraction. For a closed surface S = ∂Ω with outward unit normal ν: θ⁺ = H_S − (tr k − k(ν,ν)), θ⁻ = −H_S − (tr k − k(ν,ν)), H_S = div ν. "Outer trapped with margin δ": θ⁺ ≤ −δ on S. Kasner exponents p₁ ≤ p₂ ≤ p₃, parameter u ≥ 1, D = 1+u+u²: 1−p₁ = (1+u)²/D, 1−p₂ = u²/D, 1−p₃ = 1/D. φ = (1+√5)/2.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **Theorem 1.** An outer trapped ball with margin in a rescaled limit persists in the actual solution if the metrics converge only **weakly** in H² × H¹ on a neighborhood of the ball. C¹ convergence is not needed. The surface must be moved; the fixed surface is not sufficient | PROVED |
| 0.2 | **Theorem 2.** One hidden element of the limit set is sufficient. Compactness, a uniform margin, and the order of the pieces are not needed | PROVED, under hypothesis (E) of 1.3. The remark "one element" is already in [SH] 8.3; the weak topology is new here |
| 0.3 | **Theorem 3.** Every vacuum Bianchi II transition is hidden at every stage, with explicit spheres. The margin, relative to the expansion rate, is never below the smaller of the two end values | PROVED; NUMERICAL 4-dimensional check (10⁻²⁸) |
| 0.4 | The homoclinic golden-ratio solution: min_i(2−Σ_i) ≥ 3/(2φ²) = 0.5729 at every time, with equality at the two ends | PROVED |
| 0.5 | **Theorem 4.** The margin tends to 0 like u⁻² at the flat states. The smallest outer trapped ball in a Kasner slice has transversal radius ~ 2.405·u·t (two-sided bound) | PROVED |
| 0.6 | **Theorem 5.** Each infinite orbit of the Kasner map has infinitely many epochs with u ≤ φ. So 1−p₃ ≥ 1/(2φ²) = 0.19098 there, and round spheres of radius 11t are trapped. The golden-ratio orbit is the worst case. Long eras do not break the argument | PROVED |
| 0.7 | A uniform margin on the whole limit set is **false** if the set contains flat states. So idea (2) in its original form fails for dense Kasner orbits. The conclusion "hidden" survives, by 0.2 and 0.6 | PROVED |
| 0.8 | **M4 is not weakened.** Its hypothesis already excludes every limit set that contains an enclosed germ. The gain is in step 9 of T-W: it now works in the topology that M2 gives | Section 4 |
| 0.9 | **Defect found in M2.** Its slices are maximal. A maximal slice in Kasner cannot stay away from the singularity. M2 must be stated for another foliation, or the region of the trapped spheres is not controlled | PROVED for the local statement; 1.5 |

**Plain meaning.** A collapse may oscillate forever between simple states, in any order. If just one of the simple states is covered by a trapped sphere, and the collapse comes close to that state again and again, then the collapse is covered. We checked the changes between the simple states also: they are covered too, and never worse than the states that they connect.
**Implication:** oscillating limit sets built from Kasner states are not a danger for weak censorship, if the rescaled region around the vertex is controlled. Limit sets with no covered state remain open. **Verdict: good for oscillating limit sets and for step 9, neutral for M4, bad for the present wording of M2.**

---

## 1. The theorem

### 1.1 Persistence under weak convergence
> **Theorem 1 [PROVED].** *Let U be an open neighborhood of a compact ball Ω in a 3-manifold, S = ∂Ω smooth, and (h,k) smooth on U, with θ⁺ ≤ −δ on S. Let (h_n,k_n) be smooth, h_n ⇀ h weakly in H²(U), k_n ⇀ k weakly in H¹(U). Then for n large there are smooth surfaces S_n = ∂Ω_n, S_n → S in C¹, with sup|θ⁺_n[S_n] − θ⁺[S]| → 0 (points of S_n and S identified by the graph). So θ⁺_n[S_n] ≤ −δ/2. If x ∈ int Ω, then x ∈ int Ω_n.*

*Proof.* Use normal coordinates (x,z) of h near S and graphs z = v(x).
1. *Form.* θ⁺_n[v] = −A_n^{ij}(x,v,∇v)∇²_{ij}v + B_n(x,v,∇v). A_n depends on h_n only. B_n is affine in (∂h_n,k_n), with coefficients smooth in (v,∇v,h_n). Same for the limit, A and B smooth, B(x,0,0) = θ⁺[S].
2. *Traces, uniform in v.* Let w be bounded in H¹. For 2 < r < 4 and every graph,
 (1.1) ∫_S|w(x,v(x))|^r dx ≤ C(‖w‖_{L^r}^r + ‖w‖_{L^{2(r−1)}}^{r−1}‖∂_zw‖_{L²}),
 since only ∂_zw enters. Here 2(r−1) < 6. Apply this to w = ∂h_n−∂h and k_n−k: they are bounded in H¹ ⊂ L⁶ and tend to 0 in L² (Rellich), so in L^{2(r−1)}. Also h_n → h uniformly. So f_n(v) := B_n(·,v,∇v)−B(·,v,∇v) tends to 0 in L^r(S), uniformly for ‖v‖_{C¹} ≤ η.
3. *Equation.* For such v solve −A_n(x,v,∇v)∇²w + w = −f_n(v). The coefficients are uniformly close to those of −A(x,0,0)∇²+1, which is an isomorphism W^{2,r}(S) → L^r(S) (maximum principle, index 0). So w exists, is unique, and ‖w‖_{W^{2,r}} ≤ C‖f_n(v)‖_{L^r} → 0. W^{2,r} is compact in C¹ for r > 2. For fixed n the map v ↦ w is continuous in C¹. Schauder's theorem gives a fixed point u_n, u_n → 0 in C¹. It is smooth, since h_n and k_n are.
4. *Value.* θ⁺_n[u_n] = −u_n−f_n(u_n)+B_n(·,u_n,∇u_n) = B(x,u_n,∇u_n)−u_n → θ⁺[S] uniformly. ∎

- **The surface must be moved.** Take h_n = h+n^{−1/2}χ(n(x−x₀))e, x₀ ∈ S, χ a bump function. It is bounded in H², but its first derivatives are ~n^{1/2} near x₀. So θ⁺_n on the fixed S can be large and positive at x₀. Persistence "in C¹" as in idea (1) and in [Hid] Corollary 2 does not cover this.
- **Threshold.** The proof uses trace exponent r > 2, that is regularity above H^{3/2}, the critical one. At H^{3/2} itself data near flat space can contain trapped surfaces ([2204.09855](https://arxiv.org/abs/2204.09855), search extract), so smallness gives no control there.
- *Consequence.* On sets with bounded H²×H¹ norm, "contains an outer trapped ball around the base point" is open in the weak topology.

### 1.2 Elements of the limit set
Let P be the terminal past set of the end point, with base points q(s) ∈ P at remaining scale s. A **germ** is a pointed spacelike piece (U,h,k,x), a limit of the pieces around q(s_n) in the metrics s_n⁻²g, together with its development. A germ need not be self-similar. Ω_lim = set of all such limits.
> **Definition.** *A germ is hidden with margin (δ,R) if it contains a compact ball Ω ⊂ B_R(x), x ∈ int Ω, with smooth boundary and θ⁺ ≤ −δ.*

It is a statement on one bounded slice piece at unit scale. It does not mention a homothety. It also does not require that Ω encloses the whole set P∩Σ: x ∈ P is sufficient for the use below.

### 1.3 Hypothesis on the exterior
> **(E)** *For the sequence s_n used: (E1) smooth embeddings of U into M are given, whose pulled-back data of s_n⁻²g converge weakly in H²×H¹ on U, U a neighborhood of closed Ω; (E2) the base points q(s_n) ∈ P correspond to points that converge to x; (E3) the images of the compact balls near Ω are acausal in M, in J⁺(H).*

By Bernal–Sánchez ([gr-qc/0512095](https://arxiv.org/abs/gr-qc/0512095)) a compact acausal spacelike ball in a globally hyperbolic spacetime is a part of a smooth spacelike Cauchy hypersurface. So (E3) gives the hypothesis of [Red] 3.2. "Achronal" is not sufficient for this extension.

> **Theorem 2 [PROVED].** *Let M satisfy the hypotheses of [Red] Proposition 3.2 (null energy condition, regular segments (R1)–(R4)). If one germ in Ω_lim is hidden with a margin and (E) holds for it along one sequence s_n → 0, then outer trapped balls Ω_n meet P at scales ~s_n, and P is not visible from a regular part of null infinity.*

*Proof.* Theorem 1 gives Ω_n with θ⁺ < 0 and, by (E2), q(s_n) ∈ int Ω_n. By (E3) Ω_n is a compact region of a Cauchy hypersurface. [Red] Proposition 3.2 (reviewed: [Rev] 3.1; ledger 6.1) gives Ω_n∩𝓘 = ∅. P meets Ω_n, so P is not contained in 𝓘. ∎

> **Corollary 1 (idea (2), all scales) [PROVED].** *Suppose Ω_lim is sequentially compact in this topology on balls of each radius, every element is hidden, and (E) holds with every limit. Then one pair (δ₀,R₀) serves all elements, and outer trapped balls exist at every sufficiently small scale.*

*Proof.* If no pair serves, take elements X_j without margin (1/j,j). A limit X is hidden with some (δ,R). Theorem 1 gives margin (δ/2,R+1) for X_j, j large. Contradiction. The second part is the same argument with scales s_j. ∎

Theorem 2 is the useful statement. Corollary 1 needs much more and gives nothing more for visibility.

### 1.4 Does the past cone determine the exterior?
**No, and the theorem must not assume it.**
1. N alone does not determine the exterior. A characteristic problem needs a second null hypersurface, and the data on it are free. Finite speed of propagation determines P from P, and Cauchy stability transports only data that are given.
2. The exterior of a *limit* is determined in special cases. If the solution is smooth across N, the free part is flat to all orders on N, and rescaling contracts it. For Kasner this is [C] Proposition 5.
3. *Extension to oscillating solutions [OUTLINE].* Let the solution on P∪N be a homogeneous oscillating one (τ = Hubble time toward the singularity). The region |x| ≤ R at depth τ depends on initial data within distance ~e^{−I(τ)} of P, I = ∫min_i(2−Σ_i)dτ. The free part is O(e^{−MI}) for every M; energy estimates lose e^{Aτ}. So the exterior converges along depths τ_j with I(τ_j) ≥ cτ_j, c > 0. This holds if u stays bounded (golden ratio: c = 0.5729). **Here the mean of the margin matters, not one value.** For orbits with unbounded u I did not decide it.
4. *In the general proof* (E1) must come from **M2**, whose energy bound is stated for the slice part within Rs of P for each R. That includes the exterior. So M2 already contains the exterior control of ledger 6.7.

| input | needed for Theorem 2? |
|---|---|
| bound of ∫(\|E\|²+\|B\|²) on U and noncollapse (M2, exterior included) | yes: it gives weak H²×H¹ compactness ([TD] 7.2 (ii), OUTLINE there, from the L² curvature theorem); one sequence of scales is sufficient |
| M3 (no loss of curvature energy, continuity of the pair germ and defect measure) | **no.** Weak limits are sufficient |
| slices suitable for the limit | yes, see 1.5 |

### 1.5 Maximal slices are not suitable [correction to M2]
> **Lemma 2 [PROVED].** *In a nonflat Kasner solution a maximal spacelike hypersurface has no interior local minimum of t. (Singularity at t = 0.)*

*Proof.* The area functional of a graph t = f(x) at a point with ∇f = 0 gives Δf = −1/t < 0 for tr k = 0. At a local minimum Δf ≥ 0. ∎
- So each maximal piece dips toward the singularity, and t takes its minimum over the piece at the edge. A complete maximal slice with inf t > 0 does not exist [OUTLINE: translate to an almost minimal point and use local compactness].
- M2 and L2 speak of a maximal foliation with lapse ≥ c₀ and bounds at distance Rs for each R. I did not verify this for any Kasner end, and Lemma 2 is evidence against it. The check "s𝓔 = 10.08 on Kasner" uses the slices t = const, which are not maximal.
- **Repair.** State M2 for some foliation with bounded strain (for example constant mean curvature 1/s), not necessarily maximal. The strain estimates of L2_L3 are stated for any unit timelike field T. The cited L² curvature theorem uses maximal slices; its version for another gauge must be named. This is not done here.
- An outer trapped sphere can also be looked for in the domain of dependence of a maximal piece. I did not prove that this domain contains one.

---

## 2. Transitions

### 2.1 The exterior is defined
A vacuum Bianchi II solution is defined on (0,∞)×ℝ³. Its slices are complete left-invariant metrics on the Heisenberg group. So the exterior is known for all time. Explicit form, with A² = 1+b²t^{4p₁}:
 (2.1) −A²dt²+t^{2p₁}A^{−2}(dx+4p₁bz dy)²+t^{2p₂}A²dy²+t^{2p₃}A²dz².
Ricci = 0 checked at a rational point for u = 2 in 30 digits (`check.py`).

### 2.2 The spheres
> **Theorem 3 [PROVED].** *Let H > 0 be the mean contraction rate and H(1+Σ_i), ΣΣ_i = 0, the principal contraction rates in a vacuum Bianchi I or II slice. Put m = H·min_i(2−Σ_i). For each R > 0 and each point x the slice contains an embedded sphere S_R = ∂Ω_R around x with constant mean curvature 2/R, and the Ω_R exhaust the slice. On S_R*
>  (2.2) *θ⁺ ≤ 2/R−m, θ⁻ ≤ −2/R−m.*
> *So S_R is trapped in both directions for R > 2/m. m > 0 on every Bianchi II solution, and m > 0 on every nonflat Kasner solution. Along one Bianchi II solution m/H is at least the smaller of its two limit values 3(1−p₃).*

*Proof.*
1. *Spheres.* The slice metric is dρ²+ρ²dφ²+(dX+κρ²dφ)² in suitable coordinates, κ constant (κ = 0: flat). The function X−f(ρ) has gradient −f′e_ρ−κρe_φ+e_X, and the volume density is ρ. So its level sets have H_S = ρ^{−1}(ρs)′ with s = −f′/√(1+f′²+κ²ρ²). Take s = ρ/R = sin α. Then H_S = 2/R and X(α) = ∫_α^{π/2}R sin a·√(1+κ²R²sin²a)da. This is smooth through the equator, and the isometry (X,φ) → (−X,−φ) gives the lower half. (Same choice sin α = ρ/R as in [Hid] Theorem 2.)
2. *Trace.* k is diagonal in the invariant frame, so tr k−k(ν,ν) = HΣν_i²(2−Σ_i) ≥ m.
3. *Sign.* The constraint is Σ₊²+Σ₋²+¾N₁² = 1. In the unit disc Σ_i ≤ 2, with equality only at the flat state (Σ_i = 2, N₁ = 0).
4. *Chord.* The orbit in the (Σ₊,Σ₋) plane is a segment of the line Σ₋ = const·(2−Σ₊). min_i(2−Σ_i) is concave on it, so its minimum is at an end. There 2−Σ_i = 3(1−p_i). ∎

- *Check [NUMERICAL, 30 digits, `check.log`].* θ± computed from the 4-metric and the embedding, without (2.2): agreement with ±2/R−Σν_i²(tr k−k_i) to 1.1·10⁻²⁸ or better at 12 points in each of six cases (u = 1, φ, 3, 10; for φ three times: 0.05, 1, 20). All values are negative at R = 2.5/m.
- *Ends and middle.* Smallest m/H on 801 points of the orbit: 0.09677 (u = 1.2), 0.57295 (φ), 0.30769 (2.5), 0.02703 (10). Each equals the smaller end value, as proved.
- **No interval program is needed.** The programs of HIDDEN and FAMILY_SPHERES are not used.
- *Margin.* At R = 4/m the margin is m/2.

### 2.3 The golden-ratio solution
Both ends have 1−p₃ = 1/(1+φ+φ²) = 1/(2φ²). So m ≥ 3H/(2φ²) = 0.5729 H at every time, and S_R is trapped for R > 3.4908/H. **The homoclinic solution that excludes monotone functionals (ledger 4.1) is hidden at every stage.** This proves the statement of [MV] 4.4 item 1 for all times, not only near the ends.

### 2.4 Other transitions
1. *A general reason.* Let X(τ) be any rescaled solution that converges, in the topology of 1.1 on large balls around the base point, to a nonflat Kasner state for τ → ∞ or τ → −∞. If X is in a closed invariant limit set, so is this Kasner state. By Theorem 2 the vertex is hidden. **So transitions that connect nonflat Kasner states never need a separate check.** This includes inhomogeneous ones with two Killing fields ("spikes"), if the convergence at their ends is in this sense; I did not verify that for any spike solution.
2. *Types VI₀, VII₀.* The constraint also gives Σ₊²+Σ₋² ≤ 1, so m > 0 except at the flat states. Spheres with small mean curvature exist in these slices, since the groups are unimodular and amenable (CITED from memory; not needed here). Type VIII slices: this argument fails, since large spheres have mean curvature bounded below. Type IX slices are closed.

---

## 3. Uniformity

### 3.1 Rate at the flat states
> **Theorem 4 [PROVED].** *Kasner slice t = 1, u > 1, e = 1−p₃ = 1/D.*
> *(i) Round spheres are trapped for R > 2D.*
> *(ii) Put r(A) = the first ρ > 0 with √e·J₁(X) = √(A−e)·J₀(X), X = √(e(A−e))ρ. No outer trapped ball is contained in a cylinder of radius r(1−p₁) around a line in direction 3. For each ρ > r(1−p₂) there is an outer trapped ball of transversal radius at most ρ.*
> *(iii) For u → ∞ both radii are j₀₁u(1+o(1)), j₀₁ = 2.4048….*

*Proof.* (i) (2.2). (ii) A graph x₃ = f(ρ) with s = sin of the slope angle has H = ρ^{−1}(ρs)′. The equation H = e+(A−e)s² is a Riccati equation. With s = −w′/((A−e)w) it gives w = J₀(X), s = √(e/(A−e))·J₁(X)/J₀(X), increasing from 0 to 1 on [0,r(A)].
*Lower bound:* A = 1−p₁, so e+(A−e)(1−ν₃²) ≥ Σν_i²(1−p_i). Let Ω lie in the open cylinder ρ < r(A). Move the graph over a disc that contains the projection of Ω, of radius below r(A), down from above until it touches Ω. At the contact point the normals agree and H_S ≥ H_graph ≥ tr k−k(ν,ν). So θ⁺ ≥ 0 there.
*Upper bound:* A = 1−p₂, and replace e, A by e−δ, A−δ. At s = 1 the curve is vertical and s′ > 0. Reflect it. The result is a smooth sphere with θ⁺ ≤ −δ and radius near r(1−p₂). (iii) √(e/(A−e)) → 0, so X → j₀₁; √(e(A−e)) ~ 1/u. ∎

| u | 1−p₃ | round sphere 2/(1−p₃) | r(1−p₁) (necessary) | r(1−p₂) (sufficient) |
|---|---|---|---|---|
| φ | 0.19098 | 10.47 | 4.27 | 6.63 |
| 5 | 0.03226 | 62 | 11.69 | 13.88 |
| 10 | 0.009009 | 222 | 23.43 | 25.69 |
| 100 | 9.90·10⁻⁵ | 20202 | 239.5 | 241.9 |
| 1000 | 1.0·10⁻⁶ | 2.0·10⁶ | 2403.8 | 2406.2 |

- **So the margin of balls of bounded size goes to zero, and fails at a finite u for each bound R.** In the flat state no compact outer trapped surface exists. Compactness (Corollary 1) fails exactly there.
- A sphere that encloses all of P∩{t = 1} needs diameter of order u², since P has extent 1/(1−p₃) = D in direction 3. Theorem 2 does not need this.

### 3.2 Long eras
Near the singularity u ↦ u−1 (u ≥ 2), u ↦ 1/(u−1) (1 < u < 2). An era with first value u has about u epochs.
> **Theorem 5 [PROVED].** *Let u₀ be irrational. Then infinitely many epochs have u ≤ φ, in fact at least one in any two consecutive eras. There 1−p₃ ≥ 1/(2φ²) = 0.190983. The constant is optimal: the golden-ratio orbit has u = φ always.*

*Proof.* The last epoch of an era has u = 1+x, 0 < x < 1, and the last one of the next era has 1+x′, x′ = 1/x−⌊1/x⌋. If x > 1/φ, then 1 < 1/x < φ, so x′ = 1/x−1 < φ−1 = 1/φ. And 1−p₃ = 1/D decreases in u. ∎
- **Size:** at these epochs spheres of radius 11t are trapped (margin (0.1909−2/11)/t > 0.009/t). So the exterior is needed only out to a universal multiple, 11, of the remaining proper time.
- *Unbounded log-time near flat states does occur.* A typical orbit has arbitrarily long eras. The mean of the partial quotients of a typical continued fraction diverges (Khinchin), so the share of epochs with u ≤ φ tends to 0 along a subsequence at least. In 8 random orbits of 4000 eras it is between 0.007 and 0.074 (`era.log`, illustration).
- **This does not break the argument.** Hiding needs one sequence of scales. Corollary 1 fails, Theorem 2 holds.
- *Rational u₀:* the orbit ends at a flat state. Taub–NUT type solutions (locally rotationally symmetric type IX) go to that state and have a Cauchy horizon there, not a singularity. This is the correct control: a limit set with only flat pieces must not be called hidden.

> **Corollary 2 [CONDITIONAL].** *Let the limit set contain a Kasner state with u < ∞, or a Bianchi II germ, or a complete chain of these with irrational u₀, and let (E) hold on balls of the size above for one such germ. Then the vertex is hidden.* In particular this covers ends modeled on Bianchi IX solutions that are not of Taub type: their limit set contains a nonflat Kasner state (Ringström, gr-qc/9911115, through MINIMAL_CHAIN 5.1).

---

## 4. Scope, and what remains of M4

1. **Covered:** each limit set that contains at least one hidden germ: Kasner (nonflat), Bianchi II, all vertices of HIDDEN Theorem 1 and of F(ε,c), c < c\*, and any other germ with an outer trapped ball around the base point. No symmetry of the germ and no list of types is used in Theorem 2. The list enters only when one *verifies* that a germ is hidden (ledger 1.3).
2. **Conditional theorem.**
> *Under M2 in the form (E) (exterior included, suitable slices): a singular end with a hidden germ in its limit set is hidden. So a visible end has a limit set in which **no** element is hidden, transitions and limits of orbits included.*

 M3 is not used here. The version "all pieces are hidden with margin" has a stronger hypothesis and the same conclusion.
3. **Is M4 replaced by a statement on single pieces? No.** The hypothesis of M4 already reads "whose limit set contains no enclosing trapped sphere". So the sets covered here were never a part of M4. To replace M4 one needs
> **(T′) [OPEN]** *Every closed invariant limit set of rescaled smooth vacuum ends that contains a nonflat germ contains a hidden germ.*

 (T′) implies M4: its hypothesis becomes empty. It is stronger than M4, since M4 permits unstable visible pieces. It is false with matter (sigma model, ledger 3.1). **So this replacement is a restatement of the visible case, not a reduction.**
4. **What is a real gain.** Step 9 of T-W and T-W′ quotes "openness of trapping". This is a C¹ statement, but the space 𝒦 of step 7 has the weak H² topology. Theorem 1 closes this mismatch (given (E2), (E3)). The set of germs with an outer trapped ball around the base point is open in 𝒦. So its complement is closed, and a visible end has its whole limit set in that closed set.
5. **What M4 still contains:** compact invariant sets with no hidden germ: visible self-similar or echoing solutions, connecting orbits and chaotic sets among such solutions, and germs that are neither hidden nor visible (such a type exists in the sigma model, [SH] 1.5). By 2.4 no nonflat Kasner state occurs in them.
6. **Flat pieces.** If every element is flat, nothing here applies. [TD2] step 8 excludes this, given M3 (a). So M3 stays necessary there.

**Implication:** in a proof of M4 one may assume that the limit set contains no nonflat Kasner state and no solution that tends to one. This removes the known example of a homoclinic orbit from the obstacles inside M4. **Verdict: good (a clear restriction), but M4 is as hard as before.**

---

## 5. Three places where an error is most likely

1. **Theorem 1, uniform trace bound (1.1).** The surface S_n is not known in advance, so the bound must hold for all graphs at once. Checked: only the vertical derivative enters, and r < 4 is exactly 2(r−1) < 6. The choice 2 < r < 4 is consistent with W^{2,r} ⊂ C¹. For the fixed point only smoothness of h_n for each single n is used, with no uniform bound.
2. **Theorem 3, direction of ν and twist of the slice.** In a Bianchi II slice the normal has a component κρ along e_φ, which could change both H_S and k(ν,ν). Checked by the separate 4-dimensional computation in the original coordinates: error at most 1.1·10⁻²⁸. The chord argument was checked on 801 points for four values of u.
3. **Theorem 2, use of [Red] 3.2 and of the exterior.** Checked against the text and [Rev] 3.1: needed are a compact Ω in a Cauchy hypersurface, θ⁺ < 0 on all of ∂Ω, and P∩Ω ≠ ∅; no condition on θ⁻, no enclosure of all of P∩Σ. *Not derivable from the current wording of M2:* suitable slices (1.5) and acausality in M (E3). **This is the weakest link.** It is a hypothesis and not a proved step.

Also unproved here: patching of local coordinates in the compactness theorem ([TD] 7.2 (ii) is an outline), and 1.4 item 3.

## 6. One line
**The argument closes for limit sets that contain one hidden germ, in the weak topology and under (E); it does not close M4. No assumed lemma is removed or weakened; M3 is not needed for this step, and M2 needs a corrected choice of slices.**

## 7. Prior work (brief)
Three web searches (31 December 2026) on trapped surfaces in Bianchi and Kasner collapse with BKL and censorship, on openness of trapped surfaces at low regularity, and on constant mean curvature spheres in the Heisenberg group. GitHub: three repository queries, 0 hits. **Zenodo: no information** (code 429 twice, then 403 on the retry). Hexagon and Physics Commons were not queried.

| source | relation | read |
|---|---|---|
| Luk–Moschidis [2204.09855](https://arxiv.org/abs/2204.09855) | no trapped surfaces in data near flat space in a critical Besov norm; fails for H^{3/2} | abstract in extracts |
| Andersson–Metzger [gr-qc/0512106](https://arxiv.org/abs/gr-qc/0512106) | limits of marginal surfaces under C^{1,α} convergence | search extract |
| Bernal–Sánchez [gr-qc/0512095](https://arxiv.org/abs/gr-qc/0512095) | extension of compact acausal pieces to Cauchy hypersurfaces | statement in search extract |
| Berdinsky [2501.08721](https://arxiv.org/abs/2501.08721), Espinar–Mira [2611.08309](https://arxiv.org/abs/2611.08309) | constant mean curvature spheres in the Heisenberg group: one for each H ≠ 0 | search extract |
| Surveys and spike solutions ([1304.6905](https://arxiv.org/abs/1304.6905), [1206.0932](https://arxiv.org/abs/1206.0932)) | background; no statement on trapped surfaces found | search extract |

I found no source for Theorems 1, 3, 4, 5. All use standard tools, and the search is short. **No claim of novelty.**

## 8. Files (`margin/`)
`check.py` (Ricci of (2.1); 4-dimensional expansions; chord; radii of Theorem 4; two-era bound), `check.log`; `era.py`, `era.log`. Run with `../.venv/bin/python`, under two minutes, small memory.

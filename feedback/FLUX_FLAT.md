# The flux integral near the flat Kasner state: exact identity, homogeneous vacuum models, and the obstruction to openness (2027-01-01)

**Link to WCC/SCC:** strong cosmic censorship (SCC) on a closed manifold, in the class "continuous metric, locally integrable connection", reduces through the reviewed flux criterion to divergence of one integral. The missing step was control of this integral near the flat Kasner state (exponents (1,0,0)). This report treats that step. Weak censorship (WCC) is not treated.

**Result:** does not close (W) for data without symmetry. Closes the flat-state step for all closed locally homogeneous vacuum models: the integral converges exactly for the solutions with an extra rotational symmetry and a horizon, and these extend analytically. For data without symmetry, (W) is replaced by a density statement about finite times, (D). The set of data that satisfies the criterion is a countable intersection of open sets. It contains every homogeneous class A solution without rotational symmetry (at each contracting end) and generic T³ Gowdy solutions. All statements are claimed; there is no review.
**Implication:** the extendible homogeneous solutions of Taub–NUT, NUT, and flat Kasner type are limits of data with a divergent integral. So no neighborhood of them consists of extendible data. The remaining question is whether finite-time data with a large integral are dense near a given big-bang datum. If the external result of 2026-12-31 (family 390) can be transferred to closed manifolds (Section 7.3, outline), then (D) is false as a statement on all data on closed manifolds. It must then be restricted to neighborhoods of big-bang data.
**Verdict: good** for the homogeneous models and for the exact form of the bound; **neutral** for SCC without symmetry, where (D) is open; **bad** for a version of (W) for all data on closed manifolds, if the external result transfers.

One author (AI), one session, no second reader. Marks: **[PROVED]** proved here, not reviewed; **[CITED]** text opened and compared with the use, unless stated; **[NUM]** numerical; **[OUTLINE]**; **[OPEN]**. Script: `flux_flat/check.py` (runs in 10 seconds).

## 1. The open statement and the earlier attempts

### 1.1 Notation
t is harmonic, with compact spacelike Cauchy level sets, and the singular end is in the future. N is the lapse, K the second fundamental form (contraction positive), k = NK, κ = tr k, and λ₁, λ₂, λ₃ are the eigenvalues of k. For a timelike curve with velocity v relative to the slices, |v| < 1, put

 I(γ;t) = ∫ᵗ (κ − k(v,v)) dt′, P = κ − λ_max = sum of the two smaller eigenvalues.

If κ > 0 then λ_max > 0, so κ − k(v,v) ≥ P for every v with |v| < 1.

**Flux criterion** [CITED: FLAT_KASNER Theorem 2, REVIEW_FLAT_KASNER Section 2]. If an extension has a continuous metric and Γ ∈ L¹_loc, then in each boundary chart lim inf I < ∞ along almost every vertical curve.

> **(W) [OPEN].** For generic data in the open set under study: each boundary chart has a set of vertical curves of positive measure along which I → ∞.

### 1.2 What was tried
| attempt | why it did not give (W) |
|---|---|
| OPEN_SET_GLUING: small localized perturbation, finite speed, and the bounce map | A region removed near a rational angle has a fixed width at a fixed finite stage. A perturbation that tends to 0 cannot free a ball inside it (Proposition 2 there). The arithmetic of the late digits does not help |
| OPEN_SET_GLUING Section 5: shear reversal in place of an ordinary block | The count of exponents fails: the twist is too small |
| FLAT_KASNER: volume alone | Refuted by its Example 5: a polarized Gowdy solution with velocity 1 on a small interval extends there |
| FLAT_KASNER Proposition 6: comparison with Gowdy solutions near the flat state | Conditional on a preprint. It stops at derivative bounds (G1) and at speed near 1 (G2), which is the flat state again |
| `flux_generic/check.py` (stopped run, no report) | Not a failure. It has the geodesic formula, a billiard count, and one type IX run. I ran it again; all its assertions pass |

This report uses none of the refuted routes.

## 2. An exact identity, without symmetry

> **Lemma 1 [PROVED].** *Let the vacuum Hamiltonian constraint hold, R the scalar curvature of the slice, δ the difference of the two smaller eigenvalues of k. Then*
> (2.1) P(4κ − 3P) = δ² − 2N²R.
> *If κ > 0, then P ≥ (δ² − 2N²R)/(4κ), and for every timelike curve*
> (2.2) I(γ) ≥ ¼ ∫ (δ² − 2N²R)/κ dt.

*Proof.* Let λ₃ be the largest. The constraint is λ₁λ₂+λ₁λ₃+λ₂λ₃ = Q with Q = −N²R/2. Insert λ₃ = κ−P and λ₁λ₂ = (P²−δ²)/4. This is (2.1). Here P ≤ 2κ/3. If P ≥ 0, then P·4κ ≥ P(4κ−3P). If P < 0, then |P|(4κ+3|P|) = |δ²+4Q|, so |P| ≤ |δ²+4Q|/(4κ). ∎

**Meaning.** Put d² = (δ² + 2N²R₋)/κ². This is the squared distance from the flat state with zero transverse shear and zero curvature. With logarithmic time dT = κdt and ∫N²R₊/κ dt < ∞:

 ¼∫d² dT − C ≤ ∫P dt ≤ ½∫d² dT + C′. [PROVED; the upper bound uses 4κ−3P ≥ 2κ]

So **∫P diverges exactly when the distance from the flat state is not square integrable in logarithmic time.** Closeness to the flat state is not enough for convergence. The distance must tend to 0 in the mean-square sense.

Harmonic time also gives [PROVED, from the standard evolution equation of K]
 (2.3) ∂ₜκ = N²R − NΔN = −2Q − NΔN.

## 3. Exact and controlled families

| family | integrand for the best curve | integral | hypotheses of the criterion |
|---|---|---|---|
| Kasner, ratio u, κ = 1 | P = 1/(1+u+u²) = d²/(4−3P) | T/(1+u+u²) → ∞ for each u < ∞; the rate tends to 0 as u → ∞ | all hold; no extension [PROVED] |
| flat Kasner on T³, Misner space × T² | P = 0 | 0 on the aligned curves | all hold except divergence; extendible [PROVED] |
| Taub–NUT, NUT, and planar case, b² = r²+l² | P = −d(ln b²)/dt | **ln[(r₀²+l²)/(r_h²+l²)]**, r_h the horizon radius; finite | all hold except divergence; extendible [PROVED; equations checked symbolically] |
| Schwarzschild interior to r_h (S²×S¹) | the same with l = 0 | ln(r₀²/r_h²) < 0, finite | the same [PROVED] |
| Schwarzschild interior to r → 0 | rates → m(−1,2,2), P → m > 0 | ∞ | no extension in this class [PROVED] |
| closed hyperbolic surface × S¹, m = 0: −dr²+r²dσ²+dx², r → 0 | P = r = 1/t = κ/2 | ln t → ∞ | no extension in this class, although the metric is flat [PROVED] |
| closed hyperbolic 3-manifold, contracting Milne | P = 2κ/3 | ∞ | the same [PROVED] |
| T³ Gowdy, areal form | min{((\|U\|−1)²+\|J\|²)/4, 3/4} | see below | [CITED: FLAT_KASNER Corollary 3] |

**Gowdy.** Ringström, Ann. Math. 170 (2009), Proposition 1 [CITED, opened]: |U| → v_∞(θ₀) and |J| → 0, uniformly on |θ−θ₀| ≤ e^{−τ}, for every smooth solution and every angle. The use is for all curves, which satisfy |dθ/dτ| < e^{−τ}, so the statement fits. The rate at θ₀ tends to min{(v_∞(θ₀)−1)²/4, 3/4}. So it vanishes exactly at velocity 1, and d² corresponds to (|U|−1)²+|J|².

*Numerical minimum over all causal curves* [NUM; 1024 points; the region near spikes is not resolved at late times]:

| solution | τ = 2 | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|
| two polarizations, P_τ = 2cos θ, Q = cos θ | 0.138 | 0.183 | 0.212 | 0.240 | 0.268 | 0.296 |
| polarized, P_τ = 2cos θ, Q = 0 | 0.100 | 0.123 | 0.124 | 0.124 | 0.124 | 0.124 |

In the second row the velocity passes through 1 at isolated angles. The curves that end there have a finite integral. They have measure zero in a chart in which the angle varies. So a minimum over all curves is sufficient for divergence and not necessary.

## 4. Theorem A: all closed locally homogeneous vacuum models

**Models.** The universal cover of the data is one of: left-invariant data on a class A group (types I, II, VI₀, VII₀, VIII, IX), an invariant product on S²×ℝ or H²×ℝ, or H³ with K = λh.

> **Theorem A [PROVED].** *Consider such data on a closed manifold, with κ > 0 at one time, and the future end of the development. The harmonic time runs to +∞, κ stays positive, and the slice volume tends to 0. The integral of P over (0,∞) exists in (−∞,+∞]. It is the minimum of I over all curves in the limit.*
> *(a) Either ∫P dt = +∞. Then there is no extension through this end with continuous metric and Γ ∈ L¹_loc.*
> *(b) Or ∫P dt < ∞. Then the metric is locally rotationally symmetric about the direction of largest contraction, κ has a positive limit, and there is an analytic vacuum extension through this end.*

"Extension" in (b) means at least a partial extension through an open piece of the horizon.

### 4.1 Equations for class A
The momentum constraint says that K commutes with the structure matrix, so the metric is diagonal in a left-invariant frame for all time [standard; Ringström gr-qc/9911115, quoted through MIXMASTER 2.1]. Let h = Σaᵢ²ωᵢ², xᵢ = ln aᵢ, yᵢ = nᵢaᵢ², nᵢ ∈ {−1,0,1}, N = V = a₁a₂a₃. Then λᵢ = −xᵢ′ and, with cyclic permutations,

 (4.1) 2x₁″ = (y₂−y₃)² − y₁², Q = ¼(Σyᵢ² − 2Σ_{i<j}yᵢyⱼ) = λ₁λ₂+λ₁λ₃+λ₂λ₃.

With f₁ = κ−λ₁ and D = x₂−x₃ [checked symbolically]:

 (4.2) κ′ = −2Q, f₁′ = y₁(y₂+y₃−y₁), D″ = −(y₂−y₃)(y₂+y₃−y₁).

**The second equation is the main structural fact.** If axis 1 contracts fast, y₁ is exponentially small. Then the loss rate f₁ is constant up to an exponentially small error, for as long as the epoch lasts.

### 4.2 Bounds
1. *Curvature sign.* If the nᵢ do not all have the same sign with none zero, then Q ≥ 0. In type IX, −4Q ≤ 3V^{4/3}: for a triangle with sides aᵢ², Heron's formula and the isoperimetric inequality give it, and otherwise Q ≥ 0.
2. *θ = κ/V is nondecreasing,* since θ′ = Σλᵢ²/V. So κ > 0 stays true, and the proper time to the end is finite.
3. *κ is bounded and has a limit κ_∞ ≥ 0.* If Q ≥ 0 this is clear. In type IX, κ′ ≤ (3/2)V^{4/3}, and with κ ≥ θ₀V,
 ∫V^{4/3}dt = ∫V^{1/3}κ^{−1}(−dV) ≤ 3V(0)^{1/3}/θ₀.
 So all x and x′ are bounded on finite intervals, and the solution exists for all t. Since V′ = −κV and ∫V dt < ∞, V → 0.
4. *The negative part of P is integrable.* P < 0 occurs only if Q < 0, and then |P| ≤ |Q|/κ ≤ ¾ρκ with ρ = V^{4/3}/κ². One has (ln ρ)′ = −2|σ|²/κ, σ the trace-free part of k. If P < 0 then λ_max > κ, so |σ|² ≥ (2/3)κ². So ∫P₋dt ≤ ¾∫_{P<0}ρκ dt ≤ (9/16)ρ(0).
5. *All yᵢ, λᵢ, and λᵢ′ are bounded.* For nᵢnⱼ ≠ 0, (ln|yᵢyⱼ|)′ = −2(κ−λ_k) ≤ 2P₋, so the products are bounded. Since Σλᵢ² = κ²−2Q, both 4Q ≤ 2κ² and the bound on −Q hold, so Σyᵢ² = 4Q+2Σyᵢyⱼ and the λᵢ are bounded. Then (4.1) bounds λᵢ′.

### 4.3 The case κ_∞ = 0
By Lemma 1, P ≥ (δ²+4Q)/(4κ) ≥ Q/κ = −κ′/(2κ). So

 (4.3) **∫₀ᵗ P ≥ ½ ln(κ(0)/κ(t))** for every class A solution and every t.

So κ_∞ = 0 gives ∫P = ∞.

### 4.4 The case κ_∞ > 0 and ∫P < ∞
P is Lipschitz and |P| is integrable, so P → 0. Here V decays exponentially, so ∫V^{4/3} < ∞. By (2.1) δ → 0. So the two smaller rates tend to 0, and one fixed axis, say 1, has λ₁ → κ_∞. Hence |y₁| ≤ Ce^{−ct}. By Lemma 1, **∫D′² dt < ∞ and ∫Q₊ dt < ∞**. Put M = a₂a₃. Then (ln M)′ = −P, so M → M_∞ > 0. There are four cases for the pair (n₂,n₃). They cover all types.

- *n₂n₃ < 0.* (y₂−y₃)² ≥ 4M², so 4Q ≥ 4M² − o(1). This contradicts ∫Q₊ < ∞.
- *Exactly one is nonzero, say n₂.* 4Q = (y₂−y₁)², so ∫a₂⁴dt < ∞. Also D″ = −y₂(y₂−y₁), and D′ → 0 because D′ is Lipschitz and square integrable. So D′(t) = ∫ₜ^∞(y₂²−y₁y₂) ≥ −Ce^{−ct}. Hence D is bounded below, and a₂² = Me^{D} has a positive lower bound. This contradicts ∫a₂⁴ < ∞.
- *Both are zero.* D″ = 0, so D′ = 0. After a constant rescaling a₂ = a₃.
- *n₂ = n₃ = s ≠ 0.* D″ = −2M²sinh 2D + 2s y₁M sinh D. Put e = ½D′² + M²(cosh 2D−1). Since 2M|sinh D||D′| ≤ e,
 (4.4) |e′| ≤ (|y₁| + 2|P|) e.
 The coefficient is integrable. So e has a positive lower bound unless e ≡ 0. If ∫D′² < ∞, multiply the equation by D and integrate: ∫D sinh 2D < ∞. Since D is bounded, ∫e < ∞. This contradicts the lower bound. So e ≡ 0 and D ≡ 0.

So a₂ = a₃ for all time: the metric is rotationally symmetric about axis 1. ∎ (class A, first part of (b))

*Compared with the literature.* Ringström gr-qc/9911115, Proposition 1 [CITED, opened]: a type VIII or IX solution converges to a flat point of the Kasner circle only if it is contained in the rotationally symmetric set. His function (4/3)Σ₋²+(N₂−N₃)² is e, up to normalization, for small D. So the convergence part is known for VIII and IX. New here, as far as I found: the integral statement, the bound (4.3), and one argument for all types.

### 4.5 The extension in case (b)
All rotationally symmetric cases (class A and the products) have one form: W = a₁², b² = a₂², base of constant curvature k₀, connection curvature ν:

 (4.5) x₁″ = −½ν²W², x₂″ = ½ν²W² − k₀Wb², W′ = 2x₁′W.

W → 0 and x₁′ → −κ_∞ ≠ 0. Use W as the variable. Then d(x₁′²)/dW = −ν²W/2, dx₂′/dW = (ν²W−2k₀b²)/(4x₁′), and d ln b²/dW = x₂′/(x₁′W). Since x₂′ → 0, the last quotient is regular. So x₁′, x₂′, and b² are analytic in W near W = 0. Put ω₁ = ω̂₁ + b²dW/(2x₁′W). Then

 −N²dt² + Wω₁² = W ω̂₁² + (b²/x₁′) dW ω̂₁, N²dt² = b⁴dW²/(4x₁′²W).

The change of ω₁ is a flow along axis 1. It preserves ω₂²+ω₃², and it commutes with the left action. So the metric is analytic and nondegenerate across W = 0. If the closed quotient contains elements that reverse axis 1, use the cover over a small disc of the base; its translates can be taken disjoint because the action is free. ∎

### 4.6 The products and H³
Products: −dr²/G + G dx² + r²dσ²_{k₀}, G = 2m/r − k₀ > 0. Here dt = ±dr/(Gr²), the rates are (±m, ∓Gr, ∓Gr), and the contracting ends are r → 0, and the horizon G = 0 reached from inside. Section 3 gives the integral. At a horizon m ≠ 0, so κ_∞ > 0, and 4.5 applies. H³: k is a multiple of the identity, so P = 2κ/3 and ∫κ = −ln V → ∞. Part (a) follows in all cases from the flux criterion: the slices are compact, the flux is finite, and I ≥ ∫P on every curve. ∎

### 4.7 Scope
- Chruściel–Rendall gr-qc/9410040, Theorem 1.4 [CITED, opened]: for closed locally homogeneous vacuum data, a nonempty boundary of the domain of dependence of a maximal partial Cauchy surface forces at least four local Killing fields. Ringström gr-qc/9911115 gives C² inextendibility for VIII and IX. Theorem A agrees with both. It lowers the class of extensions to Γ ∈ L¹_loc.
- In this class Theorem A covers **every** type VIII solution without rotational symmetry. MIXMASTER Theorem 1 (continuous metric) has only Brehm's class for type VIII. MIXMASTER is stronger where it applies, since it needs no condition on Γ.
- The expanding direction is not covered by Theorem A.

*Numerical control* [NUM]: 12 random solutions in each class A type, to t = 300. The minimum of ∫P − ½ln(κ(0)/κ) is 0, attained at t = 0, in all 72 runs.

## 5. Theorem B: one passage near the flat state

> **Theorem B [PROVED].** *Let a class A solution with κ > 0 have axis 1 as the axis of largest contraction on [t₁,t₂]. Put η = ∫_{t₁}^{t₂}[y₁(y₂+y₃−y₁)]₊dt and f₁ = P.*
> *(a) ∫_{t₁}^{t₂}P dt ≥ (f₁(t₁) − η₋)(t₂−t₁), η₋ the integral of the negative part.*
> *(b) If the passage ends with P = κ/4 at t₂, then*
> (5.1) ∫_{t₁}^{t₂}P dt ≥ ½ ln( κ(t₁) / (4[f₁(t₁)+η]) ).
> *Also f₁ = (δ²+4Q)/(4κ−3f₁), so up to terms in y₁, f₁/κ is between d²/4 and d²/2, where κ²d² = δ²+(y₂−y₃)².*

*Proof.* (a) is (4.2). (b) κ(t₂) = 4f₁(t₂) ≤ 4(f₁(t₁)+η). Use (4.3) from t₁ to t₂. ∎

**So a passage that starts at distance d from the rotationally symmetric solutions has two forms of lower bound:** c d² × (length in logarithmic time) before the exit, and ln(1/d) − C over the complete passage. **The closer the solution is to an extendible one, the larger is the total loss in the passage.** The integral is finite only at d = 0. It is not continuous there.

*Numerical test* [NUM]: type IX near Taub–NUT, transverse difference D₀. Here κ and f₁ are values at t = 4.

| D₀ | f₁ | f₁/(e/2κ) | exit time | ∫P over the passage | ln(κ/f₁) | bound (5.1), η = 0 |
|---|---|---|---|---|---|---|
| 0.30 | 9.0e−2 | 1.095 | 14 | 0.86 | 2.15 | 0.38 |
| 0.10 | 1.03e−2 | 1.006 | 333 | 3.38 | 4.55 | 1.58 |
| 0.03 | 7.5e−4 | 0.997 | 8.3e3 | 6.18 | 7.40 | 3.00 |
| 0.01 | 8.0e−5 | 0.980 | 1.0e5 | 8.44 | 9.64 | 4.13 |

f₁ scales as D₀². The loss is ln(κ/f₁) − 1.2, so the factor ½ in (5.1) is not sharp. Averaging over the oscillation of D gives Q ≈ κP/2 in the limit of small d, so κ decays at the rate P, and the factor 1 [heuristic].

## 6. Data without symmetry

### 6.1 Theorem C: the passage bound with named errors

> **Theorem C [PROVED as an implication].** *Let a vacuum development have harmonic time with κ > 0 along a timelike curve γ. On [t₁,t₂] let λ_max be simple along γ, P = κ/4 at t₂, and put*
> *η₁ = ∫(dP/dt)₊dt along γ, η₂ = ∫ (N|ΔN| + N|∇κ|)/κ dt along γ.*
> *Then I(γ;t₁,t₂) ≥ ½[ ln( κ(t₁)/(4(P(t₁)+η₁)) ) − η₂ ].*

*Proof.* Along γ, d/dt = ∂ₜ + N v·∇. By (2.3) and P ≥ Q/κ, −d ln κ/dt ≤ 2P + (N|ΔN|+N|∇κ|)/κ. Integrate, and use κ(t₂) = 4P(t₂) ≤ 4(P(t₁)+η₁). ∎

**Consequence [PROVED].** (W) holds for a datum if the following estimates hold on almost every vertical curve of each boundary chart:

- **(S1)** there are infinitely many disjoint passages with P(t₁)/κ(t₁) ≤ c₀ and η₁ ≤ C P(t₁);
- **(S2)** η₂ ≤ C on each passage, where c₀ is small, depending on C;
- **(S3)** ∫N²R₊/κ dt < ∞ on the curve.

If κ and N²R₊ are controlled, one can replace (S1) and (S2) by "d is not square integrable in logarithmic time", by (2.2). (S1) to (S3) are **[OPEN]** without symmetry. They do not contain digits, blocks, or labels. In contrast to (G2) of FLAT_KASNER, repeated returns to the flat state are not a difficulty here: each return with small errors adds at least a fixed amount.

### 6.2 Theorem D: a finite-time formulation

Let Σ be closed. Consider triples d = (h,K,N₀): smooth vacuum data and a smooth positive function N₀, with the C^∞ topology. Let t be the harmonic function with t = 0 and lapse N₀ on Σ. Let m(d;t) be the infimum of I over all timelike curves from Σ to the level t. Let 𝒪_L be the set of d for which, for some finite t, the levels up to t are compact spacelike Cauchy surfaces that foliate the region between, and m(d;t) > L. Put 𝓡 = ∩_L 𝒪_L.

> **Theorem D [PROVED].** *(a) Each 𝒪_L is open. So 𝓡 is a countable intersection of open sets.*
> *(b) If d ∈ 𝓡, the development has no extension to the future with continuous metric and Γ ∈ L¹_loc.*
> *(c) 𝓡 contains the contracting homogeneous class A data in case (a) of Theorem A, and the T³ Gowdy solutions in Ringström's set 𝒢_c, with their homogeneous and areal harmonic times.*
> *(d) If 𝓡 is dense in 𝒰 × {N₀}, 𝒰 an open set of data, then a residual set of data in 𝒰 has no such extension.*

*Proof.* (a) For fixed t this is Cauchy stability on a compact slab. The integrand is continuous in the metric, its first derivatives, and v. The light cones of a nearby metric are close, so a curve for one metric gives a curve for the other after a small change of the velocity. So m(·;t) is continuous.

(b) Choose levels t_L with m(d;t_L) > L. Let ℬ be the union of the pasts of these levels in J⁺(Σ).
*Estimate.* Take a chart with vertical timelike curves, graph boundary, and region W ⊂ ℬ below the graph, whose curves all cross the level t_L for L large, and with ∫_W|Γ| < ∞. Connect the compact bottom of W to Σ by timelike curves on which I is bounded. So I ≥ L−C on every vertical curve at the level t_L. The proof of the flux criterion gives ∫_D C(z)^{−1}e^{I(t_L,z)}dz ≤ Cμ₀, with C(z) < ∞ almost everywhere. So e^{L−C}∫C(z)^{−1}dz ≤ Cμ₀ for all large L, a contradiction.
*ℬ is all of J⁺(Σ).* If not, ℬ has a boundary point in the interior of the development. The boundary is an achronal Lipschitz graph there. In a smooth chart Γ is bounded, and vertical curves cross the level t_L for L large, since the level is a Cauchy surface. The estimate gives a contradiction.
*Extension.* A boundary chart of an extension to the future exists (Galloway–Ling–Sbierski arXiv:1704.00353, quoted through FLAT_KASNER Section 1). Its vertical curves are future inextendible in the development, so they cross each level t_L. The estimate gives a contradiction. Only a sequence of times is used, so no lower bound between these times is needed.

(c) *Homogeneous:* m(d;t) = ∫₀ᵗP, and this tends to ∞. *Gowdy:* by Definition 4 and Proposition 2 in Ringström's paper, for a solution in 𝒢_c, v_∞ is in (0,1) except at finitely many true spikes, where it is in (1,2) [CITED, opened]. So v_∞ ≠ 1 at every angle. Let q ≥ 0 be the bound of Section 3. If m stays bounded by C, take minimizing curves γⱼ up to τⱼ → ∞. Since |dθ/dτ| ≤ e^{−τ}, a subsequence converges locally uniformly to a curve γ, and ∫q(γ)dτ ≤ C. But q(γ) → min{(v_∞−1)²/4, 3/4} > 0 at the limit angle of γ. This is a contradiction.

(d) 𝓡 is residual in the product of two second countable Baire spaces. By the theorem of Kuratowski and Ulam, for a residual set of data there is a residual set of N₀, in particular one. Use (b). ∎

> **(D) [OPEN].** *For a given open set 𝒰 of data near a big-bang solution: for each L, the set 𝒪_L is dense in 𝒰 × {N₀}.*

**What (D) changes.**
- It concerns finite times and one perturbation at a time. No control up to the singularity is asked.
- It gives the conclusion for which (W) was introduced, and it implies divergence on the sequence t_L only.
- It is sufficient and not necessary, as the polarized Gowdy example in Section 3 shows.
- It is not easy: one perturbation must give a large integral on *all* curves at one time. The regions of OPEN_SET_GLUING Proposition 2 persist under small perturbation. So (D) needs either that the integral grows inside these regions for the unperturbed datum, or a perturbation that acts after many passages. Theorem C is the tool for the first case.

### 6.3 What is unconditional near homogeneous data
> **Corollary E [PROVED].** *Let d₀ be homogeneous class A data on a closed manifold in case (a) of Theorem A. For each L there is an open neighborhood of d₀ in all smooth vacuum data, without symmetry, and a finite time t_L, such that every timelike curve from Σ has I > L at t_L.*

This is Theorem D (a) and (c). The neighborhood shrinks as L → ∞. So the corollary does not give I = ∞ on an open set. To obtain it, one needs (S1) to (S3) uniformly on a neighborhood.

## 7. Search for an open set with a convergent integral

### 7.1 Near the extendible homogeneous solutions: excluded
> **Corollary F [PROVED].** *Let Σ be a quotient of a class A group by a discrete subgroup of left translations, and let d be rotationally symmetric extendible data on Σ (Taub–NUT, NUT, the type II horizon solution, or flat Kasner). Each neighborhood of d contains, for each L, a nonempty open set of data without symmetry with I > L on all curves at a finite time, and it contains data in 𝓡. So no neighborhood of d consists of data with a boundary chart on which I is finite almost everywhere.*

*Proof.* Let axis 1 be the symmetry axis of d. Arbitrarily near d there are left-invariant data that satisfy the constraint and have D′ ≠ 0. They are not rotationally symmetric about axis 1. Near the end, d has λ₁ > λ₂ = λ₃ with a fixed gap, and by Cauchy stability the nearby data have this gap at one time. So they are not rotationally symmetric about axis 2 or 3 either. By Theorem A they are in case (a). Use Theorem D (a) and (c). ∎

**So openness cannot hold at a Taub–NUT type solution.** The mechanism is (5.1): the integral over the first passage grows like ln(1/d) as d → 0.

- Any open set 𝒰 on which the integral converges in some chart is disjoint from 𝓡. So it is disjoint from the closure of 𝓡. On T³ this closure contains all Gowdy data in Ringström's areal form that satisfy his constraint (16), since 𝒢_c is dense there (his Theorem 2 [CITED, opened]).
- Products on S²×S¹ and on (hyperbolic surface)×S¹ are not quotients of this type, and Corollary F does not cover them. For S²×S¹, GOWDY_TOPOLOGIES Theorem 1 gives nearby inextendible polarized data (one report, no review). For all closed manifolds, data with a smooth Ricci-flat extension through a *compact* Cauchy horizon are nowhere dense (ledger entry 6.2). This is a statement on smooth extensions and not on the integral.

### 7.2 Near velocity-dominated ends [heuristic]
In the Gowdy class the convergence on a set of positive measure needs v_∞ ≡ 1 on an open interval. This is a condition on a function and not on a number. Without symmetry, by (2.1), a finite integral on a full-measure set of curves needs d ∈ L²(dT) on these curves, hence vanishing transverse shear in the mean. This again is a condition on functions of the label. I found no mechanism near a big bang that enforces it on an open set. This is not a proof.

### 7.3 Far from big-bang data: a conditional counterexample to the unrestricted statement
Assume:
- **(E1)** the external claim (family 390): a nonempty open set of asymptotically flat vacuum data on ℝ³, in a weighted topology of finite order, whose developments have smooth vacuum extensions through a Cauchy horizon. The campaign accepts it; it was not verified in this project (CHECK_OPENAI_COLLAPSE);
- **(E2)** for an open set of these data, some horizon point q has a past that meets the initial slice in a bounded set, and the curvature is unbounded in this past;
- **(E3)** this open set contains data that satisfy the decay and regularity conditions of Hintz arXiv:2210.13960, Theorem 1.2, and that have no local Killing initial data in some annulus.

> **Claim G [OUTLINE, conditional on (E1) to (E3)].** *Each closed 3-manifold X with smooth vacuum data that have no local Killing initial data near one point carries a nonempty open set of smooth vacuum data whose developments have a smooth extension through an open piece of a Cauchy horizon.*

*Outline.*
1. Hintz, Theorem 1.2 [CITED, opened]: a rescaled asymptotically flat data set is glued near a point p of X, if X has no Killing initial data near p. The inner set K̂ that he removes may be empty. In rescaled coordinates the glued data converge to the given data, smoothly on compact sets. The statement is on data only, as needed here.
2. Take a large ball B that contains the past of q. Data on X that are close, after rescaling, to the given data on B extend to asymptotically flat data in the open set of (E1). For this, interpolate in the annulus and correct the constraints there (Corvino–Schoen gr-qc/0301071, Theorem 2, quoted through OPEN_SET_GLUING 1.2). The absence of Killing initial data in the annulus is used.
3. By domain of dependence the development over B is unchanged. So the extension near q can be attached. q is not in the development of the data on X, because the curvature is unbounded in the past of q.

**Consequences if Claim G holds.**
- SCC fails on closed manifolds for an open set of data, in every class that contains smooth extensions.
- By Theorem D (b), 𝓡 is disjoint from this set. So (D) fails there, and (W) is false as a statement on all generic data on closed manifolds. By the flux criterion, if the region before q has a harmonic time with finite flux, the integral has a finite lower limit along almost every vertical curve near q.
- This does not conflict with Corollary F. These data are not near homogeneous data; they contain a small, strongly nonlinear collapsing region.
- So the correct target is a statement in a neighborhood of a big-bang solution. In the open set of data of hexagon:2612.10818v2 nothing in this report excludes a divergent integral.

(E2) is suggested by the description "the Cauchy horizon goes out from the tip", but I did not check it in the source. A separate run searches for a counterexample on closed manifolds. Claim G should be compared with it.

## 8. Status

| statement | status |
|---|---|
| identity (2.1), bounds (2.2) and (4.3) | proved here |
| Theorem A, all closed locally homogeneous vacuum models, contracting end | proved here, from the flux criterion (reviewed once) |
| Theorem B, passage bound | proved here |
| Theorem C, passage bound without symmetry | proved here as an implication; its errors are not estimated |
| Theorem D, 𝓡 is a countable intersection of open sets and its data do not extend | proved here, from the flux criterion and arXiv:1704.00353 |
| Corollary E, large integral at a finite time on an open set without symmetry | proved here |
| Corollary F, no open set of convergence near Taub–NUT type solutions | proved here |
| divergence on an open set without symmetry, with one neighborhood for all L | open; sufficient: (S1) to (S3) |
| (D) near big-bang data, hence generic SCC there in the class Γ ∈ L¹_loc | open |
| (W) for all generic data on closed manifolds | false if Claim G holds; Claim G is an outline conditional on (E1) to (E3) |

**Supported wording:** "For closed locally homogeneous vacuum spacetimes, the flux integral at a contracting end diverges unless the solution is locally rotationally symmetric and has a horizon there; in the divergent case there is no extension with continuous metric and locally integrable connection. (One report, no review.)"
**Not supported:** "(W)", "SCC for an open set of data without symmetry", and "SCC fails on closed manifolds".

## 9. Weak points and search record
1. Section 4.4, the choice of a fixed axis, uses that P is Lipschitz in t. This depends on the bounds in 4.2, item 5. A reviewer should check these first, in type VII₀ and type IX.
2. Theorem D (a) uses continuity of m under a change of the metric. The argument is short and standard, and I did not write the constants.
3. Theorem D (b) repeats the estimate of the flux criterion at a sequence of levels. The review of the criterion covers the estimate, but not this use.
4. In Corollary F the perturbation must respect the quotient. So quotients that use right translations are excluded.
5. The criterion does not decide extensions with only a continuous metric, and it cannot exclude weak null singularities (REVIEW_FLAT_KASNER 2.5).
6. *Search:* one web query on SCC for closed homogeneous vacuum models with weak connections. It returned gr-qc/9410040 and gr-qc/9911115, and no statement in the class Γ ∈ L¹_loc. This is not a claim of priority. Opened: Ringström Ann. Math. 2009 (Sections 1.3 to 1.5 in part), gr-qc/9911115 (Sections 4 and 5 in part), gr-qc/0006035 (introduction in part), gr-qc/9410040 (introduction), and arXiv:2210.13960 (introduction). All copies were deleted.

**Next step:** estimate η₁ and η₂ of Theorem C for a small perturbation of a class A solution during one passage, with constants that depend only on d and κ. This decides whether the neighborhoods in Corollary E can be taken independent of L.

# Lean: generic Gowdy data on T³ with two polarizations, true spikes included (2026-12-31, seventh run)

One author (AI). No second reader. Earlier: LEAN_GOWDY.md (polarized), REVIEW_LEAN_GOWDY.md. Paper proof of the same statement by another group: `astra/ROUND5_GOWDY.md`, reviewed in REVIEW_ASTRA_GOWDY.md. The proof here is different at regular angles and at spikes.

**Link to WCC/SCC.** Strong cosmic censorship asserts that maximal developments of generic vacuum data cannot be extended in a weak class. The T³ Gowdy class has two commuting Killing fields and zero twist. Ringström (2009) proved the C² form for an open dense set of data in this class. This run concerns continuous metrics, for the same generic set 𝒢_c. Weak censorship and data without symmetry are not touched.

## 0. Result

1. **Lean theorem** `no_big_bang_point_generic_gowdy`: given the published expansions, no point of a continuous extension of (0,∞) × T³ is a limit of points with t → 0. True and false spikes are included. No `sorry`, no axiom, no `native_decide`.
2. **No assumption beyond the published statements is needed at the spikes.** The behavior at a true spike is derived in Lean from "Inv ∘ GE of the solution has the expansions (9)–(12), and q(θ₀) = 0".
3. **The conformal form of the (t,θ) block does not make the spike step trivial.** It gives |dθ/dt| ≤ 1 for all solutions. But the capture step also needs slow variation of the light cones in the directions x, y. This fails near a true spike (Section 3).

**Implication:** for generic T³ Gowdy data the direction t → 0 depends on quoted theorems, one Lean theorem, and one paper step (manifold to chart). **Verdict: good for this class, neutral for the conjecture without symmetry.**

## 1. Published statements

[Ann] = H. Ringström, Ann. Math. 170 (2009) 1181–1240 (PDF of the journal). [R] = H. Ringström, Living Rev. Relativity 13 (2010) 2 (PMC5253924, XML; sections and equation numbers, no pages). [21] in [Ann] = [79] in [R] = H. Ringström, CPAM 59 (2006) 977: **not opened.** One web search and one arXiv author search found no open copy. Its statements are quoted from [Ann] and [R]. Formulas below are transcribed from the text layer into Unicode.

### 1.1 Metric and equations
- [Ann] (1): g = e^{(τ−λ)/2}(−e^{−2τ}dτ² + dθ²) + e^{−τ}[e^P dσ² + 2e^P Q dσdδ + (e^P Q² + e^{−P})dδ²]. "The functions P, Q and λ only depend on τ and θ."
- (2) P_ττ − e^{−2τ}P_θθ − e^{2P}(Q_τ² − e^{−2τ}Q_θ²) = 0; (3) Q_ττ − e^{−2τ}Q_θθ + 2(P_τQ_τ − e^{−2τ}P_θQ_θ) = 0; (4) λ_τ = P_τ² + e^{−2τ}P_θ² + e^{2P}(Q_τ² + e^{−2τ}Q_θ²); (5) λ_θ = 2(P_θP_τ + e^{2P}Q_θQ_τ). [R] (15) to (19) are the same.
- [Ann] after (1): "we have set some constants to zero. However, the discrepancy can be eliminated by a coordinate transformation which is local in space."
- **Conventions.** t = e^{−τ}, so e^{−2τ}dτ² = dt² and e^{(τ−λ)/2} = t^{−1/2}e^{−λ/2}. This is the Lean metric. [R] (2) has e^{+λ/2} together with [R] (13), (14), which is the opposite sign of λ; at [R] (15) the sign of λ changes without a remark. [R] (15) as printed also has one bracket at a wrong place (dδ² is outside the factor e^{−τ}); [Ann] (1) is correct.
- **Check (sympy).** With (2) to (5), all ten Ricci components of the metric with −λ are 0. With +λ the components ττ, τθ, θθ are not 0.

### 1.2 Asymptotic velocity: theorems for ALL solutions
- [Ann] 1.3: "Given a solution to (2), (3), the limit lim_{τ→∞} 𝒦(τ,θ) exists for every θ. We define the asymptotic velocity to be the nonnegative square root of this limit". 𝒦 = P_τ² + e^{2P}Q_τ². [R] Definition 4 refers to [79, Corollary 6.9].
- [Ann] Proposition 1, D_{θ₀,τ} = [θ₀ − e^{−τ}, θ₀ + e^{−τ}]: |P_τ| → v_∞(θ₀), e^P Q_τ → 0, and 𝒫 → 0, each uniformly on D_{θ₀,τ}; 𝒫 = e^{−2τ}(P_θ² + e^{2P}Q_θ²). "P_τ(τ,θ₀) converges to v_∞(θ₀) or to −v_∞(θ₀)." In the second case Inv(Q,P) has the limit +v_∞, "if v_∞(θ₀) > 0, then Q₁(τ,θ₀) converges to 0." **No rate is given.**
- [Ann] Proposition 2 (condition: 0 < v_∞(θ₀) < 1): "If P_τ(τ,θ₀) converges to v_∞(θ₀), then there is an open interval I containing θ₀, v_a, φ, q, r ∈ C^∞(I,ℝ), 0 < v_a < 1, polynomials Ξ_k and a T such that for all τ ≥ T": (9) ‖P_τ − v_a‖_{C^k(I)} ≤ Ξ_k e^{−ατ}; (10) ‖P − p‖ ≤ Ξ_k e^{−ατ}; (11) ‖e^{2p}Q_τ − r‖ ≤ Ξ_k e^{−ατ}; (12) ‖e^{2p}[Q − q] + r/(2v_a)‖ ≤ Ξ_k e^{−ατ}, "where p(τ,·) = v_a·τ + φ and α > 0. If P_τ(τ,θ₀) converges to −v_∞(θ₀), then Inv(Q,P) has expansions of the above form in a neighborhood of θ₀." The bounds are uniform on I.

### 1.3 Spikes, and the generic set: theorems for GENERIC solutions
- [Ann] (7) Inv(Q,P) = (Q/(Q²+e^{−2P}), P + ln(Q²+e^{−2P})); (15) GE: P₁ = τ − P, Q₁_τ = −e^{2(P−τ)}Q_θ, Q₁_θ = −e^{2P}Q_τ.
- Before Definition 3, for 1 < v_∞(θ₀) < 2 and P_τ → v_∞: (Q₂,P₂) = Inv(GE(Q,P)) "have smooth expansions in a neighborhood I of θ₀ … By the above, q₂(θ₀) = 0." Definition 3: "If ∂_θq₂(θ₀) ≠ 0, then θ₀ is called a nondegenerate true spike." **So at a true spike the published theorem describes the solution in a full neighborhood, through (Q₂,P₂).** v_∞ is not continuous there.
- Definition 4: 𝒢_{l,m} = solutions "with l nondegenerate true spikes … and m nonegenerate [sic] false spikes … such that lim P_τ = v_∞(θ) for all θ ∉ {false spikes} and 0 < v_∞(θ) < 1 for all θ ∉ {true spikes}"; 𝒢_c = union over l, m, with ∫(P_τP_θ + e^{2P}Q_τQ_θ)dθ = 0.
- Proposition 3: 𝒢_{l,m} is open in the C²×C¹ topology on initial data; also 𝒢_{l,m,c} in 𝒮_{p,c}. Theorem 2: "𝒢 and 𝒢_c are dense in 𝒮_p and 𝒮_{p,c} respectively with respect to the C^∞-topology on initial data."
- Remark in 1.4: "All T³-Gowdy spacetimes have the property that every causal geodesic is complete to the future and incomplete to the past".

## 2. Published statement → Lean

| Lean | source | status |
|---|---|---|
| `GowdySol`: derivatives, `lam_τ`, `lam_θ` | P, Q, λ smooth on ℝ × S¹; (4), (5) | implied |
| `GowdySol`: `P_per`, `Q_per`, `lam_per`, `per_pos` | functions on S¹; (16) for λ | implied |
| (2), (3) | | **not used** in Lean; used only through the expansions |
| `LowExp.va_mem`, `d_*`, `c_*` | Prop. 2: v_a, φ, q, r ∈ C^∞(I), 0 < v_a < 1 | implied, on a closed interval in I; only C¹ is assumed |
| `e9`, `e11` | (9), (11), k = 0 | implied |
| `e10`, `e10'` | (10), k ≤ 1 | implied |
| `e12`, `e12'` | (12), k ≤ 1 | implied; `e12'` is the θ-derivative written out |
| `E_lim`: E → 0 | Ξ(τ)e^{−ατ} | implied (`tendsto_poly_exp`); weaker than the source, no rate is assumed |
| `RegularAt` | Prop. 2, first case | implied for θ₀ not a spike |
| `FalseSpikeAt` | Prop. 2, last sentence; Def. 2 | implied; q(θ₀) = 0 and q′(θ₀) ≠ 0 are not used |
| `TrueSpikeAt` | text before Def. 3 | implied; q′(θ₀) ≠ 0 is not used |
| `GowdyExpansionNP`, `spikes : Finset ℝ` | Def. 4 and the paragraph after it | implied for each element of 𝒢_c |
| `hΛ`, `TorusChart` | as in LEAN_GOWDY.md and REVIEW_LEAN_GOWDY.md 4.4 | rectangular lattice only |

**No field is missing from the sources.** I made this comparison; a human or a second referee must confirm it.
**Control in Lean.** `kasner_example`: P = vτ, Q = 0, 0 < v < 1 satisfies all hypotheses, without spikes. `trueSpike_example`: an explicit local pair (P,Q) with a true spike at θ = 0 satisfies `TrueSpikeAt`. I have **no** Lean example that is periodic and has a true spike.

## 3. The argument, and the role of the spike

1. **Speeds, for each solution** (`GowdySol.speedBd`). |dθ/dt| ≤ 1. In the orbits the cone is given by Γ = e^{−3τ/2+λ/2}(e^P(x+Qy)²+e^{−P}y²). (4) and (5) give ∂_τ ln Γ ≥ −3/2 + 𝒦/2 − √𝒦 ≥ −2. So the coordinate speeds are at most C/t. No asymptotic statement is used.
2. **Regular angles and false spikes** (`lowBd_of_lowExp`, `lowBd_of_inv`, `kasnerOn_strip`). On a strip √𝒦 ≤ 1−δ, and 𝒫 decays exponentially. 𝒦 and 𝒫 are invariant under Inv, so a false spike is a regular angle. The direction θ expands toward t = 0. This gives `KasnerOn`, and the earlier theorem `no_past_point` applies.
3. **True spikes** (`wedgeBd_of_spike`, `kasnerOn_wedge`). In the wedge |θ−θ₀| < 4t: √𝒦 ≥ 1+δ and 𝒫 = O(t^{2e}), e > 0. **Outside the wedge this is false.** At |θ−θ₀| ~ t^{v_a} the density 𝒫 does not tend to 0. For the solution of `trueSpike_example` (v_a = 1/2) sympy gives 𝒫 = 0.2501, 0.2500, 0.2500 at θ = t^{1/2}, τ = 10, 20, 40; at θ = t it gives 4.5e−5, 2.1e−9, 4.2e−18. So the hypothesis `ConeBd` of the polarized case is false near a true spike, and `limit_unique`, `capture_theta`, and `exists_angle` do not apply.
4. **Capture with bounds in the wedge only** (`Reg.bridge`, `Reg.end_unique`, `Reg.capture_wedge`). Timelike curves that start in |θ−θ₀| ≤ 7t/2 stay in the wedge. This is where |dθ/dt| ≤ 1 is used. Then the chart contains a point X with θ(X) = θ − 5t/2, where |θ−θ₀| ≤ t.
5. **A regular angle in the same chart** (`no_corner_of_wedge`). Below X there is a boundary point with angle in [θ₀−9t/2, θ₀−t/2]. True spikes are isolated, so this angle is regular or a false spike, and step 2 gives a contradiction. One boundary point is sufficient; the interval argument is not needed.

## 4. Lean statements (namespace `Flrw.Gen`)
```lean
theorem no_big_bang_point_generic_gowdy (X : GowdySol P Q lam Pt Pθ Qt Qθ (Λ 0)) {spikes : Finset ℝ}
    (Y : GowdyExpansionNP P Q Pt Pθ Qt Qθ (Λ 0) spikes) (hΛ : ∀ j, 0 < Λ j) (E : TorusChart Λ (Ioi 0) (gowdyτ P Q lam))
    {q : V 3} (hq : q ∈ E.U) (hqW : q ∉ E.W) : ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ (E.φ z).1 < ε
theorem no_big_bang_point_gowdyNP (X : GowdySol P Q lam Pt Pθ Qt Qθ (Λ 0))
    (h : ∀ θ, LowBd P Pt Pθ Qt Qθ θ ∨ WedgeBd P Pt Pθ Qt Qθ θ ∧ ∀ᶠ θ' in 𝓝[≠] θ, LowBd P Pt Pθ Qt Qθ θ') … -- same conclusion
theorem GowdySol.speedBd (X : GowdySol P Q lam Pt Pθ Qt Qθ Λ) : ∃ C, SpeedBd (gowdyτ P Q lam) 1 C
theorem gowdyNP_zero (P lam : ℝ → ℝ → ℝ) : gowdyNP P (fun _ _ => 0) lam = gowdy P lam
```
`#print axioms` for these, and for `no_big_bang_point_torus_wedge`, `Reg.capture_wedge`, `wedgeBd_of_spike`, `LowExp.bounds`, `kasner_example`, `trueSpike_example`: `[propext, Classical.choice, Quot.sound]`. No existing theorem was changed.

**Polarized case.** `gowdyNP_zero`: the metric for Q = 0 is `gowdy`. `no_big_bang_point_generic_polarized_gowdyτ` restates the earlier theorem for the new metric form; its proof is the earlier theorem. **The new theorem does not imply the polarized one**: polarized data can have |v| ≥ 1 on intervals, which 𝒢 does not contain.

## 5. The resulting statement
> **Let (P,Q) be in Ringström's set 𝒢_c, and let g be the metric [Ann] (1) on (0,∞) × T³ with θ, σ, δ periodic. Then no extension of g to a Hausdorff manifold with continuous Lorentzian metric has a boundary point that is a limit of points with t → 0.** The extension need not be symmetric or a solution. 𝒢_c is open (C²×C¹) and dense (C^∞) in the data (P, Q, P_τ, Q_τ) with the constraint (16); λ has a free constant.

Inputs:
1. **Lean:** `no_big_bang_point_generic_gowdy`.
2. **Published, quoted:** [Ann] Propositions 1 to 3, Definitions 2 to 4, Theorem 2.
3. **Paper, not in Lean:** the step from the manifold to `TorusChart`. REVIEW_LEAN_GOWDY.md Section 5 writes it for the polarized metric. That text uses only the covering map, compact time slabs, and the time function t, so I expect it to apply without change. This was not checked by a second reader.

**Inextendibility of the whole development** needs also the direction t → ∞: future completeness ([Ann], Remark in 1.4) and Galloway–Ling–Sbierski Theorem 3.6, as in REVIEW_LEAN_GOWDY.md Section 5. This is not in Lean.

**Words not to use:** "proved in Lean" for the statement about initial data; "generic vacuum data" without "T³ Gowdy, of the form (1)".

## 6. Not covered
1. The expansions, the map from data to asymptotics, and genericity: hypotheses or quoted.
2. The expanding direction t → ∞.
3. Constants g^a ≠ 0 in [R] (1), and other lattices that are not rectangular. S³, S²×S¹, lens spaces.
4. The larger set 𝒢_{i,c} of [Ann] Corollary 1 (open in C¹×C⁰). There v_∞ ∈ (0,1) ∪ (1,2) at each angle, but the angles with v_∞ > 1 need not be isolated. The Lean theorem assumes a finite set.
5. Solutions with v_∞ = 0 or v_∞ = 1 at some angle, except the polarized ones of the earlier theorem.
6. Novelty: no search in this run. See REVIEW_ASTRA_GOWDY.md Section 5 for prior work on the statement.

## 7. Build and memory
`lake build Censorship`: "Build completed successfully (18954 jobs)", "8018 project declarations; axioms used: [propext, Classical.choice, Quot.sound]". Largest process in this build: 3.74 GB. `Censorship/Flrw.lean`: 3.54 GB.

| file (`Flrw/`) | content | lines | largest resident size |
|---|---|---|---|
| `GowdyNP.lean` | metric, cones, orbit form, linear differential inequalities | 159 | 3.29 GB |
| `GowdyNPCone.lean` | `GowdySol`, growth and variation of Γ | 227 | 3.25 GB |
| `GowdyNPExample.lean` | controls | 101 | 3.23 GB |
| `GowdyNPExpansion.lean` | published expansions and consequences | 228 | 3.33 GB |
| `GowdyNPGeneric.lean` | final theorems | 123 | 3.21 GB |
| `GowdyNPRegion.lean` | speeds C/t, strip, wedge | 255 | 3.29 GB |
| `GowdyNPSpike.lean` | Inv, GE, bounds at regular angles and spikes | 313 | 3.34 GB |
| `RegionBridge.lean` | family of curves, bounds on a region | 253 | 3.33 GB |
| `RegionCapture.lean` | boundary points with the same end are equal | 162 | 3.25 GB |
| `RegionSpeed.lean` | facts from the speed bound | 141 | 3.22 GB |
| `RegionSpike.lean` | isolated exceptional angles, torus form | 263 | 3.29 GB |
| `RegionWedge.lean` | capture in θ, bounds in a wedge | 136 | 3.24 GB |

**One process exceeded the 4 GB limit:** a `lake build` after a faulty rename in `Flrw/GowdyNP.lean` reached 6.06 GB in an elaboration that failed. `lake build` had no memory cap. Afterwards each edited file was first checked with `-M 3700`. A separate `#print axioms` run reached 3.91 GB.
Commands: `cd lean && LEAN_NUM_THREADS=2 lake build Flrw`, then `LEAN_NUM_THREADS=2 lake build Censorship`.
**Duplicate proofs.** `RegionBridge.lean`, `RegionCapture.lean`, and `RegionSpeed.lean` repeat proofs of `PerturbedUnique.lean`, `PerturbedApex.lean`, `PerturbedCapture.lean`, and `PerturbedAngle.lean` in a more general form. The older files were not changed.

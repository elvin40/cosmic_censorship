# Lean: metrics with Kasner-like bounds, and quotients by a torus (2026-12-31, fifth run)

One author (AI). No second reader. Earlier runs: LEAN_FLRW.md, LEAN_FLRW_2.md, LEAN_FLRW_3.md, LEAN_KASNER_VACUUM.md.

**Link to WCC/SCC.** Strong cosmic censorship asserts that maximal developments of generic vacuum data cannot be extended in a weak class. Until now the Lean theorems concerned exact Kasner metrics. The cases for open or generic sets of data concern metrics that approach a Kasner solution at each point of the singularity, with exponents that depend on the point, on T³. This run proves the Lean theorem for a class that contains such metrics, with the asymptotic bounds as hypotheses. **No asymptotic theorem is proved in Lean, so no case with generic data is proved in Lean.** The direction t → ∞ is not treated.

## 0. Result

1. **Local theorem** (`no_past_point`). If the bounds `KasnerOn` hold near (0,x₀), then no continuous extension has a past boundary point over x₀.
2. **Diagonal metrics with variable exponents** (`no_past_point_dmet`), and **polarized Gowdy metrics** (`no_past_point_gowdy`) at each angle with asymptotic velocity v ≠ ±1. The asymptotic bounds are hypotheses.
3. **Quotients** (`no_big_bang_point_torus`). The lifting step from (0,T) × Tⁿ to (0,T) × ℝⁿ is proved. It is not a hypothesis.
4. **Pointwise comparability is not sufficient** (`comparable_not_sufficient`). There is a metric −dt² + f²dx² on (0,∞) × ℝ with (1/3)t⁻¹ ≤ f ≤ t⁻¹ that has a continuous extension with a past boundary point over x = 0. So a condition on the variation of the light cones in x is necessary.
5. Exact Kasner with exponents in (−1,1), one negative, is a special case (`no_local_extension_kas_neg_of_perturbed`).

**Implication:** a published asymptotic theorem can now be used by checking the fields of `KasnerOn` or `GowdyAsym`. **Verdict: good for the link to data, neutral for the conjecture.** Generic polarized Gowdy data (angles with v = ±1) and generic Gowdy data (true spikes) are not covered completely: see 5.

**Prior work.** No search was made in this run. SCC_CASES 1.2 and REVIEW_ASTRA_GOWDY 5.2 cite hexagon:2612.08052, Theorem 1.6, for local collars with a negative exponent and log-Lipschitz coefficients. This overlaps with items 1 and 2 on paper. This report claims only the Lean proofs.

## 1. The hypotheses: `KasnerOn S 𝔥` (file `Flrw/PerturbedCurve.lean`)
S is a set of points (t,x) with t > 0. 𝔥 is any field of bilinear forms. A shift and off-diagonal terms are permitted: they enter only through the light cones and through `expand`.

| field | plain reading |
|---|---|
| `a`, `C`, `speed` | Light moves in direction j with coordinate speed at most C t^(−aⱼ). If g ≥ c t^(2pⱼ(x)) dxⱼ² and the lapse is bounded, take aⱼ ≥ pⱼ(x) on S |
| `e`, `e_pos`, `a_le` | e > 0 and aⱼ + e ≤ 1. So aⱼ < 1: the speeds are integrable up to t = 0 (particle horizons). One can always decrease e |
| `L`, `cones` | The light cones vary slowly in space. Over a horizon distance, \|Δxⱼ\| ~ t^(1−aⱼ), the cones at equal time change by a relative amount O(t^e). Exactly: if v is timelike at (t,x), then (v⁰,(1−θ)v) is timelike at (t,x′) for each θ < 1 with θ ≥ L Σⱼ t^(aⱼ+e−1)\|x′ⱼ−xⱼ\| |
| `i`, `κ`, `c`, `Λ`, `expand` | Coordinate direction i expands toward the singularity: 𝔥(w,w) ≥ c t^(−2κ)wᵢ², κ > 0, for w tangent to a slice t = constant. For other w one adds Λ(t)(w⁰)², Λ any function |
| `C_nonneg`, `L_nonneg`, `κ_pos`, `c_pos` | signs of the constants |

**Not assumed:** upper bounds of the metric components, convergence of rescaled components, curvature, field equations, symmetry, Σpᵢ = 1, a bounded lapse, continuity of 𝔥. The index i is the same for all points of S, and xᵢ is a coordinate. A negative direction given by a coframe that is not closed is not covered.

`KasnerNear M 𝔥 x₀`: there are T, ρ > 0 with {0 < t ≤ T, |xⱼ−x₀ⱼ| < ρ} ⊆ M, and `KasnerOn` holds on this set.

**"Past boundary point over x₀"** (`PastPoint E q x₀`, E an `ExtChart`, W the part of the chart in M, ψ = (t,x) the coordinates):

| field | plain reading |
|---|---|
| `mem`, `not_mem` | q is in the chart and not in M |
| `time` | t → 0 along the points of W that converge to q |
| `accum` | some points of W converge to q in the chart and to (0,x₀) in the coordinates |

**Concrete class: `PowerLaw x₀ T ρ m m′ ℓ p f`** (`Flrw/PerturbedDiag.lean`): f(t,x) = A(t,x) t^(p(x)) near x₀.

| field | plain reading |
|---|---|
| `lower`, `upper` | m ≤ A ≤ m′ |
| `lip` | A is Lipschitz in x with constant ℓ, uniformly in t. No limit for t → 0 is assumed |
| `lip_exp` | p is Lipschitz with constant ℓ |

**`GowdyAsym P λ θ₀ T ρ B k v`** (`Flrw/PerturbedGowdy.lean`): for t ≤ T, |θ−θ₀| < ρ, the functions P + v ln t and λ + v² ln t are bounded by B and Lipschitz in θ with constant k, and v is bounded and Lipschitz (fields `P_bdd`, `P_lip`, `lam_bdd`, `lam_lip`, `v_bdd`, `v_lip`).

## 2. Theorems (namespace `Flrw.Gen`)
```lean
theorem no_past_point (hM0 : M ⊆ pos n) {x₀ : Fin n → ℝ} (h : KasnerNear M 𝔥 x₀) (E : ExtChart M 𝔥) (q : V n) :
    ¬ PastPoint E q x₀

theorem no_past_point_uniform {T : ℝ} (hT : 0 < T) (hM0 : M ⊆ pos n) (hM : {z : V n | 0 < z 0 ∧ z 0 ≤ T} ⊆ M)
    (K : KasnerOn {z : V n | 0 < z 0 ∧ z 0 ≤ T} 𝔥) (E : LocalExtension M 𝔥)
    (ht : Tendsto (fun z => E.ψ z 0) (𝓝[E.W] E.q) (𝓝 0)) : False

theorem no_past_point_dmet {M : Set (V n)} (hM0 : M ⊆ pos n) {x₀ : Fin n → ℝ} {T ρ m m' ℓ : ℝ} (hT : 0 < T)
    (hT1 : T ≤ 1) (hρ : 0 < ρ) (hm : 0 < m) (hM : cyl x₀ T ρ ⊆ M) {p₀ : (Fin n → ℝ) → ℝ} {p : Fin n → (Fin n → ℝ) → ℝ}
    {N : V n → ℝ} {f : Fin n → V n → ℝ} (hN : PowerLaw x₀ T ρ m m' ℓ p₀ N)
    (hf : ∀ j, PowerLaw x₀ T ρ m m' ℓ (p j) (f j)) (h1 : ∀ j, p j x₀ - p₀ x₀ < 1) (h2 : ∃ i, p i x₀ < 0)
    (E : ExtChart M (dmet N f)) (q : V n) : ¬ PastPoint E q x₀        -- dmet N f = -N²dt² + Σ fⱼ²dxⱼ²

theorem no_past_point_gowdy {P lam : ℝ → ℝ → ℝ} {x₀ : Fin 3 → ℝ} {T ρ B k : ℝ} {v : ℝ → ℝ} (hT : 0 < T) (hρ : 0 < ρ)
    (hB : 0 ≤ B) (hk : 0 ≤ k) (h : GowdyAsym P lam (x₀ 0) T ρ B k v) (h1 : v (x₀ 0) ≠ 1) (h2 : v (x₀ 0) ≠ -1)
    (E : ExtChart (pos 3) (gowdy P lam)) (q : V 3) : ¬ PastPoint E q x₀

theorem no_big_bang_point_torus (hP : ∀ j, 0 < P j) (hper : ∀ k z, 𝔥 (z + lat P k) = 𝔥 z)
    (hs : ∀ z ∈ tslab n I, ∀ w : V n, w 0 = 0 → 0 ≤ 𝔥 z w w) (hI0 : I ⊆ Ioi 0) {c : ℝ} (hc : 0 < c) (hI : Ioc 0 c ⊆ I)
    (hK : ∀ x₀, KasnerNear (tslab n I) 𝔥 x₀) (E : TorusChart P I 𝔥) {q : V n} (hq : q ∈ E.U) (hqW : q ∉ E.W) :
    ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ (E.φ z).1 < ε

theorem no_big_bang_point_gowdy_torus {P lam : ℝ → ℝ → ℝ} {v : ℝ → ℝ} {L : Fin 3 → ℝ} (hL : ∀ j, 0 < L j)
    (hP : ∀ t θ, P t (θ + L 0) = P t θ) (hlam : ∀ t θ, lam t (θ + L 0) = lam t θ)
    (h : ∀ θ₀, ∃ T > 0, ∃ ρ > 0, ∃ B ≥ 0, ∃ k ≥ 0, GowdyAsym P lam θ₀ T ρ B k v) (hv : ∀ θ, v θ ≠ 1 ∧ v θ ≠ -1)
    (E : TorusChart L (Ioi 0) (gowdy P lam)) {q : V 3} (hq : q ∈ E.U) (hqW : q ∉ E.W) :
    ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ (E.φ z).1 < ε

theorem no_local_extension_kas_neg_of_perturbed {p : Fin n → ℝ} (h0 : ∀ i, -1 < p i) (h1 : ∀ i, p i < 1)
    (hneg : ∃ i, p i < 0) : ¬ Nonempty (LocalExtension (pos n) (kas p))

theorem comparable_not_sufficient : ∃ f : V 1 → ℝ, ContinuousOn f (pos 1) ∧
    (∀ z ∈ pos 1, 1 / 3 * z 0 ^ (-1 : ℝ) ≤ f z ∧ f z ≤ 1 * z 0 ^ (-1 : ℝ)) ∧
    ∃ (E : ExtChart (pos 1) (dmet (fun _ => 1) fun _ => f)) (q : V 1), PastPoint E q 0
```
The conclusion of the torus theorems in words: no point outside I × Tⁿ is a limit in the extension of points with t → 0. The points need not lie on one curve. `no_big_bang_point_kas_torus` is the same for exact exponents pᵢ < 1, one negative; pᵢ > −1 is not needed there. `no_local_extension_kas_neg_of_perturbed` with `kasner_exponents` gives the nonflat vacuum case.

`#print axioms`, for each headline theorem of this run: `[propext, Classical.choice, Quot.sound]`. No `sorry`, no new axiom, no `native_decide`.

## 3. Quotients: what is formalized
`TorusChart P I 𝔥` is a chart of an extension of (I × ℝⁿ)/lattice. The coordinates φ on W take values in ℝ × Π AddCircle(Pⱼ), φ is injective, it has C¹ local lifts to ℝ^(1+n) that are isometries, and `closed` says that W is all of (I × Tⁿ) ∩ U. Steps of `TorusChart.exists_lifted`:
1. *Times near q.* By compactness of the torus and `closed`, the times of points of W near q are smaller than c/3 or larger than 2c/3. Keep the first part.
2. *The region above q* (`TimeRegion`). Let `up` be the part in which t increases upward. Steep segments that start in `up` stay in `up`. This uses only that dt ≠ 0 on timelike vectors.
3. *Contractibility* (`TimeRegion.contractible`). In a box, move each point vertically to a fixed height, then to the axis.
4. *Lift.* Each circle coordinate lifts, by the lifting theorem of Mathlib for simply connected spaces (`exists_real_lift`). The lift is locally a given lift plus a lattice vector, so it is C¹ and isometric.
5. The result is an `ExtChart` of (0,c) × ℝⁿ with boundary point 0 and t → 0 there. In `no_big_bang_point_torus`, compactness of the torus and `stay_near` give a limit x₁ in ℝⁿ. Then `no_past_point` applies.

**Not formalized:** the step from an extension manifold M̃ to the chart (INDEX 5.7.3), here for `TorusChart`.

## 4. Places where the argument had to change

| exact Kasner | problem for the class | replacement |
|---|---|---|
| `Causal.homotopy`: timelike curves with common end points are homotopic, by convex combination | not available when the cones depend on x; in general I expect it to be false at finite times | `OChart.confine` for one explicit family of curves (`bridge`) |
| `Causal.complete` | false: the time is bounded | `OChart.stay_of`: t is bounded in the chart, the speeds are integrable, and the limit is in the region |
| translations are isometries (`Chr.add`, `chr_of_same_end`) | false | `KasnerOn.follow`: move the start point and contract in space by 1−θ, with θ ~ change of the cones. θ → 0 near t = 0 by `cones` |
| `end_unique` with diamonds of the end | uses homotopy | `bridge`: from an early point of the first line, follow the second line, then the first line. All curves have end points near 0 in the chart, so they stay near 0 |
| `capture_shift`: shift of a whole curve | uses translations | `Apex.capture`: shift of one point at a time along direction i |
| `vert_lim` on all of ℝⁿ | the bounds are local in x | `no_past_point` uses a region with radius ρ/2 + C t^(1−aⱼ)/(1−aⱼ). Future directed curves do not leave it through the side |
| `slice` with `kas_self` | lapse not 1 | the term Λ(t)(w⁰)² in `expand` |

**The slice argument itself uses only a lower bound**, as expected in the task. The uniqueness of the end does not follow from pointwise bounds. For the example of item 4: with U = t³ and V = (x−t²)/t³ the metric is 2dUdV/(3(2+3Vt)) + (t²/(2+3Vt))²dV², continuous and nondegenerate at U = 0. A null segment of the boundary lies over the one point x = 0. (Lean has n = 1. For n ≥ 2 the product with flat directions gives an example; this sentence is on paper.)

`GenBoundary.lean` was changed: `ExtChart.time_ne_of` and `ExtChart.exists_ochart_of` are the old proofs with the hypothesis `spacelike` only and with a more detailed conclusion. The old theorems have the same statements and follow from them. No existing theorem was weakened.

## 5. Published asymptotic statements and the fields that they would discharge
**Each row is to be compared with the source.** The statements are taken from the project reports. No source was opened in this run. The derivations in the third column are on paper, not in Lean.

### 5.1 Polarized Gowdy on T³
Sources in the reports: SCC_CASES Theorem 5; REVIEW_SCC_CASES 2.2 (proof for the linear equation P_ττ = e^(−2τ)P_θθ, τ = −ln t). λ satisfies λ_τ = P_τ² + e^(−2τ)P_θ², λ_θ = 2P_θP_τ.

| asymptotic statement | field of `GowdyAsym` | status |
|---|---|---|
| P − vτ → ω in each C^k, error O(τe^(−2τ)) | `P_bdd`, `P_lip` (P + v ln t = P − vτ) | to be compared with the source |
| v smooth | `v_lip`, `v_bdd` | to be compared with the source |
| λ_τ = v² + integrable error | `lam_bdd` | to be compared with the source |
| λ_θ = 2P_θP_τ = (v²)′τ + O(1) | `lam_lip` | to be compared with the source |
| v(θ₀) ≠ ±1 | hypotheses `h1`, `h2` | condition on the data |

**Coverage.** If v ≠ ±1 at all angles, the torus theorem applies. This is an open condition on v, but it is not dense. The generic set of SCC_CASES Theorem 5 has simple zeros of v ∓ 1. At such angles all three exponents are ≥ 0, `expand` fails, and Lean excludes only the boundary points over the other angles. On paper SCC_CASES uses its volume criterion there.

### 5.2 Generic Gowdy on T³
Sources in the reports: astra 54.1 to 54.2 (Ringström, Annals 170 (2009), Proposition 2 and Definitions 1 to 4), REVIEW_ASTRA_GOWDY 2.4. Near an angle that is not a spike, 0 < v < 1. The metric is not diagonal, so one must check `KasnerOn` directly, with i = θ, a_θ = 0.

| asymptotic statement | field of `KasnerOn` | status |
|---|---|---|
| \|dθ/dt\| ≤ 1 | `speed`, j = θ | to be compared with the source |
| P = vτ + O(1), λ = v²τ + O(1) near θ₀, Q bounded | `speed`, j = x, y: aⱼ < 1 because v ≠ 1 | to be compared with the source |
| e^(2P)Q_τ and Q_θ bounded, P_θ = O(τ) | `cones`: relative change O((t^(−v) + τ)\|Δθ\|), so 0 < e < 1−v and aⱼ + e ≤ 1 | to be compared with the source |
| g_θθ = e^((τ−λ)/2) ~ t^((v²−1)/2) | `expand`, κ < (1−v²)/4 | to be compared with the source |
| false spikes: the inversion exchanges x and y | the same fields after the exchange | to be compared with the source |
| **true spikes**: v is discontinuous, v = 1 + a at the spike | **none.** `expand` with i = θ fails near the spike | **not covered** |

Generic data can have finitely many true spikes. The local theorem then concerns the boundary points over the other angles only. **So Theorem 54 of astra is not obtained in Lean, also not conditionally.**

### 5.3 Fournodavlos–Rodnianski–Speck type theorems
The bounds in KASNER_SCC Section 3 (e, ω, γ = O(t^(−q)), tk bounded, N → 1) give `speed` with aⱼ = q. They do not give `cones` or `expand` directly: the norms permit a relative change t^(−2q)|Δx| of the cones, and `expand` needs a coordinate xᵢ whose differential belongs to the expanding direction. For polarized U(1) with the negative exponent along the symmetry direction x³ and g₁₃ = g₂₃ = 0, `expand` with i = 3 is plausible. This was not worked out. If all exponents are positive, this method does not apply.

## 6. Not verified
- All asymptotic statements of Section 5. That `gowdy P λ` solves the field equations.
- The step from a manifold to the chart (`ExtChart`, `TorusChart`). A human must check that these structures say what is intended.
- Labels with v = ±1, true spikes, and metrics without a negative exponent.
- The future direction. `PastPoint` and the torus theorems concern t → 0 only. A statement "no extension" needs a second theorem for t → ∞ (on paper: Galloway–Ling–Sbierski with future completeness).

## 7. Build and memory
`/usr/bin/time -l`, `LEAN_NUM_THREADS=2`.

| file | content | lines | largest resident size |
|---|---|---|---|
| `Flrw/PerturbedCurve.lean` | `KasnerOn`, limits, contracted curves | 296 | 3.27 GB |
| `Flrw/PerturbedChart.lean` | `Stay`, `confine`, vertical lines | 265 | 3.28 GB |
| `Flrw/PerturbedUnique.lean` | `bridge` | 256 | 3.31 GB |
| `Flrw/PerturbedApex.lean` | uniqueness, `capture` | 314 | 3.30 GB |
| `Flrw/PerturbedSlice.lean` | slice estimate, contradiction | 224 | 3.31 GB |
| `Flrw/Perturbed.lean` | `PastPoint`, main theorem, exact case | 345 | 3.31 GB |
| `Flrw/PerturbedDiag.lean` | variable exponents | 249 | 3.29 GB |
| `Flrw/PerturbedGowdy.lean` | polarized Gowdy | 157 | 3.24 GB |
| `Flrw/PerturbedRegion.lean` | contractible region | 229 | 3.32 GB |
| `Flrw/PerturbedLift.lean` | `TorusChart`, lifting | 138 | 3.24 GB |
| `Flrw/PerturbedTorus.lean` | torus theorem | 351 | 3.38 GB |
| `Flrw/PerturbedSharp.lean` | counterexample | 277 | 3.34 GB |
| `Flrw/PerturbedGowdyTorus.lean` | Gowdy and Kasner on T³, Tⁿ | 47 | 3.17 GB |
| `Flrw/GenBoundary.lean` | changed, see 4 | | 3.33 GB |
| `Censorship/Flrw.lean` | statements and axioms | | 3.54 GB |
| `Censorship/Index.lean` | "7665 project declarations; axioms used: [propext, Classical.choice, Quot.sound]" | | 3.74 GB |

`lake build Censorship`: "Build completed successfully (18916 jobs)." The largest process during development was a separate `#print axioms` test, 3.85 GB. The 4 GB limit was not exceeded.

Commands: `cd lean && LEAN_NUM_THREADS=2 lake build Flrw`, then `LEAN_NUM_THREADS=2 lake build Censorship`.

# Lean: flat FLRW with a = t^p, core of the proof (`lean/Flrw`) (2026-12-31)

One author (AI). [VB] = VOLUME_BLIND, [RV] = REVIEW_VOLUME_BLIND. J = open unit diamond of Minkowski space, d₀ = Minkowski separation, m = p/(1−p).

**Link to WCC/SCC.** Strong cosmic censorship asserts inextendibility of maximal developments in a weak class; the weakest class in common use is that of continuous metrics. Flat FLRW with 0 < p < 1 is the isotropic model of a big bang with particle horizons. It is one exact metric, not a generic datum. This run checks the method. It proves no case of the conjecture.

## 0. Result
1. Lean checks: the facts in `BoundaryChart` (Section 3) contradict each other for n ≥ 2 and 0 < p < 1. So a continuous extension has no past boundary point, if Lemmas 1, 2, and 4 of [VB] hold as stated there.
2. **Proved in Lean without geometric hypotheses:** the limit lemma (Proposition 6), Lemma 5(a) and 5(b), formula (1) for the separation defined by curves, and the statement that the limit space is not a Minkowski diamond.
3. **The end of the proof is shorter than in both reports.** It uses no convex neighborhoods, no geodesics, no smoothness of f, and no curvature. So R3 of [RV] and the theorem of Beem are not needed.
4. **Theorem A is not proved in Lean without hypotheses.** Lemmas 1 to 4 on the manifold M̃ remain on paper.

**Implication:** a human expert must read Lemmas 1 to 4 of [VB] (Sections 2.1 to 2.4), R1 of [RV], the statement F1, and the definitions in Section 3 below. The content of Sections 2.5 to 2.9 is machine-checked, 2.8 and 2.9 by a different proof. **Verdict: good for the FLRW statement, neutral for strong cosmic censorship.**

## 1. Files
- `lean/Flrw.lean` (root, axiom check). In `lean/Flrw/`:
  - `Limit.lean`: Proposition 6, abstract.
  - `Cone.lean`: causal cone, reverse Cauchy–Schwarz inequality, conformal Lorentz maps in every dimension.
  - `Curve.lean`: timelike curves, length, separation, calibration, transport by C¹ maps.
  - `Conformal.lean`: δ_ξ, positivity, joint continuity.
  - `Sharp.lean`: explicit values of δ_ξ.
  - `NoIsometry.lean`: the limit is not a Minkowski diamond.
  - `Dimension.lean`: the case n = 1; Lemma 7 algebra; Lemma 3 growth.
  - `Rigid.lean`: rigidity of maps between Minkowski diamonds; R3 step 5.
  - `Model.lean`: FLRW, conformal time, horizon, formula (1).
  - `Chart.lean`: Lemma 5(a).
  - `Assembly.lean`: `BoundaryChart` and the contradiction.
- Changed: `lakefile.toml` (one entry), `Censorship/Index.lean` (import, headlines, library list of the axiom check), `INDEX.md` 5.7.

## 2. Findings about the mathematics (what changed against the reports)
1. **Proposition 6: the equalities for the vertices are not needed.** [VB] 2.5, [RV] 6.7, and R6 use d(0,X) = λδ(0,z) and d(X,e₀) = λδ(z,e₀), which need a supremum argument. In Lean a limit point is in J because it has a limit point before it and one after it. The bounds for λ_k use the points ¼e₀ and ¾e₀.
2. **Proposition 6: the short statement in [RV] 6.7 is not sufficient as written.** "Compact spaces, δ_k → δ, bijections F_k" does not give a bijection (take d = 0, δ = 0). The hypotheses used in Lean are: bounds 0 < a ≤ λ_k ≤ b; each point of J is finally in D_k; limit points of D_k are in J̄; and the three properties in `Core` (points before and after, detection of J, the separation distinguishes points). The proof in [VB] 2.7 uses all of them, so the proof is not affected.
3. Proposition 6 needs only compactness. Metrizability, a countable dense set, and the diagonal sequence are replaced by one ultrafilter.
4. **R3 is replaced, not formalized.** Only its step 5 is in Lean (`lorentz_of_unit`; step 4 uses expansions in normal coordinates and is not in Lean). The task text describes R3 as a statement on maps between two Minkowski diamonds. In [RV] it concerns f: (J, m₀) → (J, λ²ĝ_b). Both are covered: the first by `minkowski_diamond_rigid`, the second by `no_isometry`. The new proof:
   - A line on which δ_ξ is additive goes to a straight segment (equality in the reverse triangle inequality, `Rigidity.equality_flat`). So Minkowski squares between such segments are quadratic polynomials in the arc lengths.
   - ξ timelike (b < 1): take two parallel comoving lines. Arc length is const·w^q, q = m+1. The light cone between them is w′ = w + ρ. So a quadratic polynomial in w^q and (w+ρ)^q vanishes on an interval, hence for all w > 0. The limit w → ∞ gives equal directions, and then a contradiction, because (w+ρ)^q − w^q is unbounded for q > 1.
   - ξ null (b = 1): δ_ξ(x,y)² = [(S(ωy)−S(ωx))/(ωy−ωx)]·(−m₀(y−x,y−x)), S(w) = w^q/q, q = 2m+1. A line and one point off the line, displaced by a vector orthogonal to ξ, would make (w^q−w₀^q)/(w−w₀) a quadratic polynomial in w^q. This is false for q > 1.
5. **The conclusion is stronger.** For n ≥ 2 no map g of J satisfies d₀(g x, g y) = μδ_ξ(x,y). Injectivity, surjectivity, and continuity are not assumed. So the bijection in Proposition 6 is more than the proof needs.
6. **Lemma 7 is not used.** Its algebraic part is checked (`lemma7_algebra`). That the tensor equation is equivalent to flatness is not formalized.
7. Lemma 5(b): the theorem of Arzelà and Ascoli is not needed. Curves from z to w are moved to curves from z′ to w′ by a conformal Lorentz map near the identity.
8. The parameter is ξ in the compact set {ξ causal, ξ⁰ = 1} instead of b ∈ [0,1]. No rotation is necessary in formula (1).
9. **n = 1:** for null ξ there is a bijection f: J → J with d₀ = √(2m+1)·δ_ξ(f,f) (`isometry_dim_one`). So the null case is exactly where n ≥ 2 is necessary. The timelike case needs only one direction orthogonal to ξ, so its argument also applies for n = 1; Lean states it for n ≥ 2 only.
10. Formula (2) with R1 is derived in Lean from `first_exit`, `homotopy`, and the isometry. The length comparison is therefore not a hypothesis.

No statement of [VB] with the repairs of [RV] was found to be false.

## 3. What is assumed
`flrw_inextendible` has the hypotheses F1 (the timelike boundary of an extension is not empty; Sbierski), F2 (∂⁺M = ∅; Lemma 3), and F3 (a past boundary point has a `BoundaryChart`). Extension, Past, and Future are bare propositions there. The geometry is in this structure:
```lean
structure BoundaryChart (n : ℕ) (p : ℝ) where
  U : Set (V n)
  g : Met n
  /-- Lemma 1 (existence of the chart): `g` is continuous, `g(q) = m₀`, `g` is close to `m₀`. -/
  chart : NearMinkowski g U
  W : Set (V n)
  ψ : V n → V n
  χ : V n → V n
  /-- `M` is isometrically embedded: `ψ` is `C¹`, has the inverse `χ`, and respects the metrics and
  the time orientations. -/
  isom : ∀ z ∈ W, ContDiffAt ℝ 1 ψ z ∧ ψ z ∈ pos n ∧ χ (ψ z) = z ∧ ∀ v, FutAt g z v →
    0 < fderiv ℝ ψ z v 0 ∧ flrw p (ψ z) (fderiv ℝ ψ z v) (fderiv ℝ ψ z v) = g z v v
  /-- The same for the inverse. -/
  isom_inv : ∀ z ∈ W, ContDiffAt ℝ 1 χ (ψ z) ∧ ∀ v, FutAt (flrw p) (ψ z) v →
    0 < fderiv ℝ χ (ψ z) v 0 ∧ g z (fderiv ℝ χ (ψ z) v) (fderiv ℝ χ (ψ z) v) = flrw p (ψ z) v v
  W_sub : W ⊆ U
  x₀ : Fin n → ℝ
  r₀ : ℝ
  r₀_pos : 0 < r₀
  /-- Lemma 4(a) (first exit, from `∂⁺M = ∅`): `I⁺(q,U) ⊆ M`, and timelike curves in `U` that start
  in the diamond stay in `M`. -/
  first_exit : ∀ r ∈ Ioo 0 r₀, ∀ X ∈ dia g U (r • e0), X ∈ W ∧
    ∀ Y γ, TL g U γ X Y → ∀ t ∈ Icc (0 : ℝ) 1, γ t ∈ W
  /-- Lemma 2 with repair R1 (timelike homotopy): FLRW timelike curves between two points of the
  diamond stay in the chart. -/
  homotopy : ∀ r ∈ Ioo 0 r₀, ∀ X ∈ dia g U (r • e0), ∀ Y ∈ dia g U (r • e0), ∀ γ,
    TL (flrw p) (pos n) γ (ψ X) (ψ Y) → ∀ t ∈ Icc (0 : ℝ) 1, γ t ∈ ψ '' W
  /-- Lemma 4(c): `P_r = r e₀` is in the future of `(0,x₀)`. -/
  vertex : ∀ r ∈ Ioo 0 r₀, ψ (r • e0) ∈ horizon p x₀
  /-- Lemma 4(d): `I⁺(q,U) ∩ I⁻(P_r,U) = {η > |x-x₀|} ∩ I⁻_M(P_r)`. -/
  diamond : ∀ r ∈ Ioo 0 r₀, ψ '' dia g U (r • e0) = pastOf p x₀ (ψ (r • e0))
```
Definitions of curves, length, and separation:
```lean
/-- A field of bilinear forms on `ℝ^(1+n)`. -/
abbrev Met (n : ℕ) := V n → V n →L[ℝ] V n →L[ℝ] ℝ

/-- Future timelike vectors of `g` at `x`. The time orientation is `0 < v 0`. -/
def FutAt (g : Met n) (x v : V n) : Prop := 0 < v 0 ∧ g x v v < 0

/-- Future directed piecewise `C¹` timelike curves in `U`. -/
structure TL (g : Met n) (U : Set (V n)) (γ : ℝ → V n) (x y : V n) : Prop where
  cont : ContinuousOn γ (Icc 0 1)
  src : γ 0 = x
  tgt : γ 1 = y
  mem : ∀ t ∈ Icc (0 : ℝ) 1, γ t ∈ U
  pw : ∃ S : Set ℝ, S.Finite ∧ ∀ t ∈ Ioo (0 : ℝ) 1, t ∉ S → ContDiffAt ℝ 1 γ t
  right : ∀ t ∈ Ico (0 : ℝ) 1, ∃ v, FutAt g (γ t) v ∧ Tendsto (deriv γ) (𝓝[>] t) (𝓝 v)
  left : ∀ t ∈ Ioc (0 : ℝ) 1, ∃ v, FutAt g (γ t) v ∧ Tendsto (deriv γ) (𝓝[<] t) (𝓝 v)

/-- Weighted length `∫ Ω √(-g(γ',γ'))`. -/
noncomputable def length (g : Met n) (Ω : V n → ℝ) (γ : ℝ → V n) : ℝ :=
  ∫ t in (0 : ℝ)..1, Ω (γ t) * √(-g (γ t) (deriv γ t) (deriv γ t))

/-- Time separation: the supremum of the lengths of the timelike curves in `U` from `x` to `y`.
It is `0` if there is no such curve. -/
noncomputable def sep (g : Met n) (U : Set (V n)) (Ω : V n → ℝ) (x y : V n) : ℝ :=
  sSup {L | ∃ γ, TL g U γ x y ∧ L = length g Ω γ}
```
`sSup` of an unbounded set is 0 in Lean. This does not occur for the separations used here: each has a proved upper bound.

## 4. Not verified
- The manifold M̃, the definition of a continuous extension, F1, F2, F3, and each field of `BoundaryChart`. For Lemma 3, only the growth of the lower bound is checked.
- Consistency of the fields of `BoundaryChart` apart from n ≥ 2. For n = 1 the known extension should give an instance. It is not constructed.
- [VB] Theorems A′, B, B′, all volume statements, and K = ±1.

## 5. Build and axioms
- `lake build Flrw`: "Build completed successfully (18510 jobs)."
- `lake build Censorship`: "6492 project declarations; axioms used: [propext, Classical.choice, Quot.sound]" and "Build completed successfully (18801 jobs)."
- Largest resident size of a process in the `Flrw` build: 4.05 GB, slightly above the 4 GB rule. `time -l` reported 0.4 GB as its peak memory footprint; most of the resident size is probably mapped library files.
- No `sorry`, no `axiom`, no `native_decide`.
```
'Flrw.limit_isometry' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.limit_isometry_uniform' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.lorentz_of_unit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.minkowski_diamond_rigid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.delta_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.tendsto_delta' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.delta_time' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.delta_null' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.no_embedding' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.no_isometry' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.isometry_dim_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.lemma7_algebra' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.lemma3_growth' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.integral_horizon' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.ofConf_good' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.flrw_chron' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.flrw_sep' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.NearMinkowski.contConv' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.NearMinkowski.limit_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.BoundaryChart.sep_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.limit_of_chart' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.no_boundary_chart' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.flrw_inextendible' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## 6. Lean statements
Context of the variables: `V n` = ℝ^(1+n); `η`, `Fut`, `len`, `e0`, `IsLorentz`, `diamond` from `Rigidity`; `Xi n` = future causal ξ with ξ⁰ = 1; `lin ξ z` = −η z ξ; `cdia n` = J̄; `delta m ξ` = δ_ξ. In `delta_pos`, `delta_time`, `delta_null`: `0 ≤ m`, `ξ ∈ Xi n` (and `x, y ∈ cdia n` in `delta_pos`). In `no_embedding`, `no_isometry`: `0 < m`, `ξ ∈ Xi n`. In `Model.lean`: `p < 1`. In `contConv`, `limit_mem`: `NearMinkowski g U`.
```lean
def ContConv {ι X : Type*} [TopologicalSpace X] (l : Filter ι) (K : Set X)
    (dk : ι → X → X → ℝ) (d : X → X → ℝ) : Prop :=
  ∀ x ∈ K, ∀ y ∈ K, Tendsto (fun q : ι × X × X => dk q.1 q.2.1 q.2.2)
    (l ×ˢ (𝓝[K] x ×ˢ 𝓝[K] y)) (𝓝 (d x y))

/-- The three facts on a limit space that the lemma uses. `J` is the open diamond, `C` contains all
limit points of the approximating diamonds, `d` is the limit separation. -/
structure Core {X : Type*} (C J : Set X) (d : X → X → ℝ) : Prop where
  sub : J ⊆ C
  /-- Each point of `J` has a point of `J` before it and one after it. -/
  inner : ∀ x ∈ J, ∃ x₁ ∈ J, ∃ x₂ ∈ J, 0 < d x₁ x ∧ 0 < d x x₂
  /-- A point of `C` between two points of `C` is in `J`. -/
  detect : ∀ x₁ ∈ C, ∀ x ∈ C, ∀ x₂ ∈ C, 0 < d x₁ x → 0 < d x x₂ → x ∈ J
  /-- The separation distinguishes the points of `J`. -/
  separate : ∀ x ∈ J, ∀ y ∈ J, (∀ z ∈ J, d x z = d y z ∧ d z x = d z y) → x = y

-- Flrw/Limit.lean
theorem limit_isometry {l : Filter ι} [l.NeBot]
    {KX CX JX : Set X} {KZ CZ JZ : Set Z} (hKX : IsCompact KX) (hKZ : IsCompact KZ)
    (hCX : CX ⊆ KX) (hCZ : CZ ⊆ KZ)
    {D : ι → Set X} {E : ι → Set Z} {F : ι → X → Z} {μ : ι → ℝ} {a b : ℝ} (ha : 0 < a)
    {dk : ι → X → X → ℝ} {d : X → X → ℝ} {δk : ι → Z → Z → ℝ} {δ : Z → Z → ℝ}
    (hd : ContConv l KX dk d) (hδ : ContConv l KZ δk δ)
    (hDK : ∀ᶠ i in l, D i ⊆ KX) (hEK : ∀ᶠ i in l, E i ⊆ KZ)
    (hDC : ∀ x, (∀ U ∈ 𝓝 x, ∃ᶠ i in l, (D i ∩ U).Nonempty) → x ∈ CX)
    (hEC : ∀ z, (∀ U ∈ 𝓝 z, ∃ᶠ i in l, (E i ∩ U).Nonempty) → z ∈ CZ)
    (hJD : ∀ x ∈ JX, ∀ᶠ i in l, x ∈ D i) (hJE : ∀ z ∈ JZ, ∀ᶠ i in l, z ∈ E i)
    (hF : ∀ᶠ i in l, BijOn (F i) (D i) (E i))
    (hμ : ∀ᶠ i in l, μ i ∈ Icc a b)
    (heq : ∀ᶠ i in l, ∀ x ∈ D i, ∀ y ∈ D i, dk i x y = μ i * δk i (F i x) (F i y))
    (cX : Core CX JX d) (cZ : Core CZ JZ δ) :
    ∃ μ₀ ∈ Icc a b, ∃ f : X → Z, BijOn f JX JZ ∧
      ∀ x ∈ JX, ∀ y ∈ JX, d x y = μ₀ * δ (f x) (f y)

-- Flrw/Limit.lean
theorem limit_isometry_uniform [CompactSpace X] [CompactSpace Z]
    {JX CX : Set X} {JZ : Set Z}
    {D : ℕ → Set X} {F : ℕ → X → Z} {μ : ℕ → ℝ} {a b : ℝ} (ha : 0 < a)
    {dk : ℕ → X → X → ℝ} {d : X → X → ℝ} {δk : ℕ → Z → Z → ℝ} {δ : Z → Z → ℝ}
    (hd : TendstoUniformly (fun k (p : X × X) => dk k p.1 p.2) (fun p => d p.1 p.2) atTop)
    (hdc : Continuous fun p : X × X => d p.1 p.2)
    (hδ : TendstoUniformly (fun k (p : Z × Z) => δk k p.1 p.2) (fun p => δ p.1 p.2) atTop)
    (hδc : Continuous fun p : Z × Z => δ p.1 p.2)
    (hDC : ∀ x, (∀ U ∈ 𝓝 x, ∃ᶠ k in atTop, (D k ∩ U).Nonempty) → x ∈ CX)
    (hJD : ∀ x ∈ JX, ∀ᶠ k in atTop, x ∈ D k)
    (hF : ∀ k, BijOn (F k) (D k) JZ) (hμ : ∀ k, μ k ∈ Icc a b)
    (heq : ∀ k, ∀ x ∈ D k, ∀ y ∈ D k, dk k x y = μ k * δk k (F k x) (F k y))
    (cX : Core CX JX d) (cZ : Core (closure JZ) JZ δ) :
    ∃ μ₀ ∈ Icc a b, ∃ f : X → Z, BijOn f JX JZ ∧
      ∀ x ∈ JX, ∀ y ∈ JX, d x y = μ₀ * δ (f x) (f y)

-- Flrw/Rigid.lean
theorem lorentz_of_unit (F : V n → V n)
    (h : ∀ v w : V n, Fut v → η v v = -1 → Fut w → η w w = -1 → η (F v) (F w) = η v w) :
    ∃ A : V n →ₗ[ℝ] V n, IsLorentz A ∧ ∀ v, Fut v → η v v = -1 → F v = A v

-- Flrw/Rigid.lean
theorem minkowski_diamond_rigid {f : V n → V n} {μ : ℝ} (hμ : 0 < μ)
    (h : ∀ X ∈ diamond n, ∀ Y ∈ diamond n, d0 X Y = μ * d0 (f X) (f Y)) :
    ∃ (A : V n →ₗ[ℝ] V n) (c : V n), IsLorentz A ∧ ∀ X ∈ diamond n, f X = c + μ⁻¹ • A X

-- Flrw/Conformal.lean
theorem delta_pos : 0 < delta m ξ x y ↔ Fut (y - x)

-- Flrw/Conformal.lean
theorem tendsto_delta {m : ℝ} (hm : 0 ≤ m) {α : Type*} {l : Filter α} {ξ x y : α → V n}
    {ξ₀ x₀ y₀ : V n} (hξ₀ : ξ₀ ∈ Xi n) (hx₀ : x₀ ∈ cdia n) (hy₀ : y₀ ∈ cdia n)
    (hξ : Tendsto ξ l (𝓝 ξ₀)) (hx : Tendsto x l (𝓝 x₀)) (hy : Tendsto y l (𝓝 y₀))
    (mξ : ∀ᶠ a in l, ξ a ∈ Xi n) (mx : ∀ᶠ a in l, x a ∈ cdia n) (my : ∀ᶠ a in l, y a ∈ cdia n) :
    Tendsto (fun a => delta m (ξ a) (x a) (y a)) l (𝓝 (delta m ξ₀ x₀ y₀))

-- Flrw/Sharp.lean
theorem delta_time (hf : Fut ξ) {x : V n} (hx : x ∈ cdia n) (h0 : 0 < lin ξ x) {s : ℝ} (hs : 0 < s)
    (hy : x + s • ξ ∈ cdia n) : delta m ξ x (x + s • ξ) =
      (lin ξ (x + s • ξ) ^ (m + 1) - lin ξ x ^ (m + 1)) / ((m + 1) * len ξ)

-- Flrw/Sharp.lean
theorem delta_null (hn : η ξ ξ = 0) {x y : V n} (hx : x ∈ cdia n) (hy : y ∈ cdia n)
    (h0 : 0 < lin ξ x) (hxy : Fut (y - x)) :
    delta m ξ x y = √((lin ξ y ^ (2 * m + 1) - lin ξ x ^ (2 * m + 1)) / (2 * m + 1) /
      (lin ξ y - lin ξ x) * -η (y - x) (y - x))

-- Flrw/NoIsometry.lean
theorem no_embedding (hn : 2 ≤ n) {μ : ℝ} (hμ : 0 < μ) :
    ¬ ∃ g : V n → V n, ∀ x ∈ diamond n, ∀ y ∈ diamond n, d0 (g x) (g y) = μ * delta m ξ x y

-- Flrw/NoIsometry.lean
theorem no_isometry (hn : 2 ≤ n) {μ : ℝ} (hμ : 0 < μ) :
    ¬ ∃ f : V n → V n, BijOn f (diamond n) (diamond n) ∧
      ∀ x ∈ diamond n, ∀ y ∈ diamond n, d0 x y = μ * delta m ξ (f x) (f y)

-- Flrw/Dimension.lean
theorem isometry_dim_one {m : ℝ} (hm : 0 ≤ m) {ξ : V 1} (hξ : ξ ∈ Xi 1) (h0 : η ξ ξ = 0) :
    ∃ μ : ℝ, 0 < μ ∧ ∃ f : V 1 → V 1, BijOn f (diamond 1) (diamond 1) ∧
      ∀ x ∈ diamond 1, ∀ y ∈ diamond 1, d0 x y = μ * delta m ξ (f x) (f y)

-- Flrw/Dimension.lean
theorem lemma7_algebra {n : ℕ} (hn : 2 ≤ n) {m : ℝ} (hm : 0 < m) {ξ : V n} (hξ : ξ ∈ Xi n) :
    ∃ v : V n, m * (m + 1) * (lin ξ v * lin ξ v) + 1 / 2 * m ^ 2 * (-η ξ ξ) * η v v ≠ 0

-- Flrw/Dimension.lean
theorem lemma3_growth {m a c C : ℝ} (hm : 0 ≤ m) (ha : 0 < a) (hc : 0 < c) (hC : 0 < C) :
    Tendsto (fun E => √(c / (E - a)) * ∫ s in a..E, C * s ^ m) atTop atTop

-- Flrw/Model.lean
theorem integral_horizon (t : ℝ) : ∫ s in (0 : ℝ)..t, s ^ (-p) = ctime p t

-- Flrw/Model.lean
theorem ofConf_good {z : V n} (hz : z ∈ pos n) : ContDiffAt ℝ 1 (ofConf p) z ∧ ofConf p z ∈ pos n ∧
    ∀ v, FutAt flat z v → FutAt (flrw p) (ofConf p z) (fderiv ℝ (ofConf p) z v) ∧
      1 * √(-flrw p (ofConf p z) (fderiv ℝ (ofConf p) z v) (fderiv ℝ (ofConf p) z v)) =
        1 * (cfac p z * √(-flat z v v))

-- Flrw/Model.lean
theorem flrw_chron {z P : V n} (hz : z ∈ pos n) (hP : P ∈ pos n) :
    (∃ γ, TL (flrw p) (pos n) γ z P) ↔ Fut (toConf p P - toConf p z)

-- Flrw/Model.lean
theorem flrw_sep (h0 : 0 < p) {x₀ : Fin n → ℝ} {P : V n} (hP : P ∈ horizon p x₀) :
    ∃ ξ ∈ Xi n, ∃ ρ : ℝ, 0 < ρ ∧ ∃ Θ : V n → V n,
      BijOn Θ (diamond n) (horizon p x₀ ∩ {z | ∃ γ, TL (flrw p) (pos n) γ z P}) ∧
      ∀ X ∈ diamond n, ∀ Y ∈ diamond n,
        sep (flrw p) (pos n) (fun _ => 1) (Θ X) (Θ Y) = ρ * delta (cexp p) ξ X Y

-- Flrw/Chart.lean
theorem contConv : ContConv (𝓝[>] (0 : ℝ)) (Metric.closedBall (0 : V n) 2)
    (fun r X Y => r⁻¹ * sep g U (fun _ => 1) (r • X) (r • Y)) d0

-- Flrw/Chart.lean
theorem limit_mem {X : V n}
    (h : ∀ W ∈ 𝓝 X, ∃ᶠ r : ℝ in 𝓝[>] 0, ({Y | r • Y ∈ dia g U (r • e0)} ∩ W).Nonempty) :
    X ∈ cdia n

-- Flrw/Assembly.lean
theorem BoundaryChart.sep_eq (B : BoundaryChart n p) {r : ℝ} (hr : r ∈ Ioo 0 B.r₀) {X Y : V n}
    (hX : X ∈ dia B.g B.U (r • e0)) (hY : Y ∈ dia B.g B.U (r • e0)) :
    sep (flrw p) (pos n) (fun _ => 1) (B.ψ X) (B.ψ Y) = sep B.g B.U (fun _ => 1) X Y

-- Flrw/Assembly.lean
theorem limit_of_chart (B : BoundaryChart n p) (h0 : 0 < p) (h1 : p < 1) :
    ∃ ξ ∈ Xi n, ∃ μ : ℝ, 0 < μ ∧ ∃ f : V n → V n, BijOn f (Rigidity.diamond n) (Rigidity.diamond n) ∧
      ∀ X ∈ Rigidity.diamond n, ∀ Y ∈ Rigidity.diamond n, d0 X Y = μ * delta (cexp p) ξ (f X) (f Y)

-- Flrw/Assembly.lean
theorem no_boundary_chart (hn : 2 ≤ n) (h0 : 0 < p) (h1 : p < 1) : IsEmpty (BoundaryChart n p)

-- Flrw/Assembly.lean
theorem flrw_inextendible (hn : 2 ≤ n) (h0 : 0 < p) (h1 : p < 1) {Extension Past Future : Prop}
    (F1 : Extension → Past ∨ Future) (F2 : ¬ Future) (F3 : Past → Nonempty (BoundaryChart n p)) :
    ¬ Extension
```

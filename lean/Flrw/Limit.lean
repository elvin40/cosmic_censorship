import Rigidity.Minkowski

/-! # The abstract limit lemma (Proposition 6 of `feedback/VOLUME_BLIND.md`, item 6.7 of
`feedback/REVIEW_VOLUME_BLIND.md`)

Maps `F i : D i → E i` satisfy `d_i(x,y) = μ_i δ_i(F_i x, F_i y)`. The functions `d_i` and `δ_i`
converge to `d` and `δ`. Then there is a bijection `f` between the limit sets with
`d(x,y) = μ δ(f x, f y)`.

Differences from the report:
* no metric, no countable dense set, no diagonal sequence: limits are taken along an ultrafilter, so
  compactness is sufficient;
* no equality for the vertices `0`, `e₀` is used. A limit point is in the interior because it has a
  point before it and a point after it (`Core.detect`). -/

open Set Filter Topology

namespace Flrw

/-- `dk i → d` on `K`, in the sense of continuous convergence: `dk i (x_i) (y_i) → d x y` when
`x_i → x` and `y_i → y` in `K`. Uniform convergence to a continuous limit implies this
(`ContConv.of_uniform`). -/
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

theorem ContConv.of_uniform {ι X : Type*} [TopologicalSpace X] {l : Filter ι} {K : Set X}
    {dk : ι → X → X → ℝ} {d : X → X → ℝ}
    (hu : TendstoUniformlyOn (fun i (p : X × X) => dk i p.1 p.2) (fun p => d p.1 p.2) l (K ×ˢ K))
    (hc : ContinuousOn (fun p : X × X => d p.1 p.2) (K ×ˢ K)) : ContConv l K dk d := by
  intro x hx y hy
  rw [Metric.tendsto_nhds]
  intro ε hε
  have h1 := Metric.tendstoUniformlyOn_iff.1 hu (ε / 2) (by positivity)
  have h2 := Metric.tendsto_nhds.1 (hc (x, y) ⟨hx, hy⟩) (ε / 2) (by positivity)
  rw [nhdsWithin_prod_eq] at h2
  have h3 : ∀ᶠ p : X × X in 𝓝[K] x ×ˢ 𝓝[K] y, p ∈ K ×ˢ K :=
    prod_mem_prod self_mem_nhdsWithin self_mem_nhdsWithin
  filter_upwards [h1.prod_mk (h2.and h3)] with q hq
  have a1 := hq.1 q.2 hq.2.2
  have a2 := hq.2.1
  rw [dist_comm] at a1
  exact (dist_triangle _ _ _).trans_lt (by linarith)

theorem exists_lim {ι Y : Type*} [TopologicalSpace Y] {K : Set Y} {𝒰 : Ultrafilter ι}
    (hK : IsCompact K) (u : ι → Y) (hu : ∀ᶠ i in (𝒰 : Filter ι), u i ∈ K) :
    ∃ y ∈ K, Tendsto u 𝒰 (𝓝 y) :=
  hK.ultrafilter_le_nhds (𝒰.map u) (le_principal_iff.2 hu)

theorem mem_of_freq {ι Y : Type*} [TopologicalSpace Y] {l : Filter ι} {𝒰 : Ultrafilter ι}
    (hU : (𝒰 : Filter ι) ≤ l) {A : ι → Set Y} {C : Set Y}
    (h : ∀ y, (∀ U ∈ 𝓝 y, ∃ᶠ i in l, (A i ∩ U).Nonempty) → y ∈ C) (u : ι → Y) (y : Y)
    (hu : ∀ᶠ i in (𝒰 : Filter ι), u i ∈ A i) (hy : Tendsto u 𝒰 (𝓝 y)) : y ∈ C := by
  refine h y fun U hUy => ?_
  have h1 : ∀ᶠ i in (𝒰 : Filter ι), (A i ∩ U).Nonempty := by
    filter_upwards [hu, hy hUy] with i h1 h2 using ⟨u i, h1, h2⟩
  exact h1.frequently.filter_mono hU

section
variable {ι X Z : Type*} [TopologicalSpace X] [TopologicalSpace Z]

/-- **Proposition 6 (abstract form).** Any index set and any nontrivial filter are permitted;
for a sequence take `l = atTop`. -/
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
      ∀ x ∈ JX, ∀ y ∈ JX, d x y = μ₀ * δ (f x) (f y) := by
  classical
  let 𝒰 : Ultrafilter ι := Ultrafilter.of l
  have hU : (𝒰 : Filter ι) ≤ l := Ultrafilter.of_le l
  obtain ⟨μ₀, hμ₀, hμl⟩ := exists_lim isCompact_Icc μ (hμ.filter_mono hU)
  have hμp : 0 < μ₀ := ha.trans_le hμ₀.1
  -- the limit relation
  let R : X → Z → Prop := fun x z => ∃ u : ι → X, (∀ᶠ i in (𝒰 : Filter ι), u i ∈ D i) ∧
    Tendsto u 𝒰 (𝓝 x) ∧ Tendsto (fun i => F i (u i)) 𝒰 (𝓝 z) ∧ x ∈ CX ∧ z ∈ CZ
  have hDK' := hDK.filter_mono hU
  have hEK' := hEK.filter_mono hU
  have hF' := hF.filter_mono hU
  -- each choice of points in `D i` has a limit pair
  have ex : ∀ u : ι → X, (∀ᶠ i in (𝒰 : Filter ι), u i ∈ D i) → ∀ x, Tendsto u 𝒰 (𝓝 x) →
      ∃ z, R x z := by
    intro u hu x hx
    have hE : ∀ᶠ i in (𝒰 : Filter ι), F i (u i) ∈ E i := by
      filter_upwards [hu, hF'] with i h1 h2 using h2.mapsTo h1
    obtain ⟨z, _, hz⟩ := exists_lim hKZ (fun i => F i (u i)) (by
      filter_upwards [hE, hEK'] with i h1 h2 using h2 h1)
    exact ⟨z, u, hu, hx, hz, mem_of_freq hU hDC u x hu hx, mem_of_freq hU hEC _ z hE hz⟩
  have tot : ∀ x ∈ JX, ∃ z, R x z := fun x hx =>
    ex (fun _ => x) ((hJD x hx).filter_mono hU) x tendsto_const_nhds
  have sur : ∀ z ∈ JZ, ∃ x, R x z := by
    intro z hz
    have h1 : ∀ᶠ i in (𝒰 : Filter ι), ∃ x, x ∈ D i ∧ F i x = z := by
      filter_upwards [(hJE z hz).filter_mono hU, hF'] with i h1 h2 using h2.surjOn h1
    obtain ⟨_, x₀, _⟩ := h1.exists
    have : Nonempty X := ⟨x₀⟩
    obtain ⟨u, hu⟩ := h1.choice
    have huD := hu.mono fun _ h => h.1
    obtain ⟨x, _, hx⟩ := exists_lim hKX u (by filter_upwards [huD, hDK'] with i h1 h2 using h2 h1)
    have hz' : Tendsto (fun i => F i (u i)) 𝒰 (𝓝 z) :=
      tendsto_const_nhds.congr' (hu.mono fun _ h => h.2.symm)
    exact ⟨x, u, huD, hx, hz', mem_of_freq hU hDC u x huD hx, cZ.sub hz⟩
  -- the identity persists
  have key : ∀ x z y w, R x z → R y w → d x y = μ₀ * δ z w := by
    rintro x z y w ⟨u, hu, hux, huz, hxC, hzC⟩ ⟨v, hv, hvy, hvw, hyC, hwC⟩
    have t1 : Tendsto (fun i => dk i (u i) (v i)) 𝒰 (𝓝 (d x y)) := by
      refine (hd x (hCX hxC) y (hCX hyC)).comp
        ((tendsto_id.mono_right hU).prodMk ((tendsto_nhdsWithin_iff.2 ⟨hux, ?_⟩).prodMk
          (tendsto_nhdsWithin_iff.2 ⟨hvy, ?_⟩)))
      · filter_upwards [hu, hDK'] with i h1 h2 using h2 h1
      · filter_upwards [hv, hDK'] with i h1 h2 using h2 h1
    have t2 : Tendsto (fun i => δk i (F i (u i)) (F i (v i))) 𝒰 (𝓝 (δ z w)) := by
      refine (hδ z (hCZ hzC) w (hCZ hwC)).comp
        ((tendsto_id.mono_right hU).prodMk ((tendsto_nhdsWithin_iff.2 ⟨huz, ?_⟩).prodMk
          (tendsto_nhdsWithin_iff.2 ⟨hvw, ?_⟩)))
      · filter_upwards [hu, hEK', hF'] with i h1 h2 h3 using h2 (h3.mapsTo h1)
      · filter_upwards [hv, hEK', hF'] with i h1 h2 h3 using h2 (h3.mapsTo h1)
    refine tendsto_nhds_unique t1 ((hμl.mul t2).congr' ?_)
    filter_upwards [hu, hv, heq.filter_mono hU] with i h1 h2 h3 using (h3 _ h1 _ h2).symm
  have memC : ∀ x z, R x z → x ∈ CX ∧ z ∈ CZ := fun x z ⟨_, _, _, _, h⟩ => h
  -- limit points of points of the open diamonds are in the open diamonds
  have toZ : ∀ x z, R x z → x ∈ JX → z ∈ JZ := by
    intro x z h hx
    obtain ⟨x₁, h1, x₂, h2, p1, p2⟩ := cX.inner x hx
    obtain ⟨z₁, r1⟩ := tot x₁ h1
    obtain ⟨z₂, r2⟩ := tot x₂ h2
    rw [key _ _ _ _ r1 h] at p1
    rw [key _ _ _ _ h r2] at p2
    exact cZ.detect z₁ (memC _ _ r1).2 z (memC _ _ h).2 z₂ (memC _ _ r2).2
      ((mul_pos_iff_of_pos_left hμp).1 p1) ((mul_pos_iff_of_pos_left hμp).1 p2)
  have toX : ∀ x z, R x z → z ∈ JZ → x ∈ JX := by
    intro x z h hz
    obtain ⟨z₁, h1, z₂, h2, p1, p2⟩ := cZ.inner z hz
    obtain ⟨x₁, r1⟩ := sur z₁ h1
    obtain ⟨x₂, r2⟩ := sur z₂ h2
    exact cX.detect x₁ (memC _ _ r1).1 x (memC _ _ h).1 x₂ (memC _ _ r2).1
      (by rw [key _ _ _ _ r1 h]; positivity) (by rw [key _ _ _ _ h r2]; positivity)
  have hex : ∀ x, ∃ z, x ∈ JX → R x z := by
    intro x
    by_cases hx : x ∈ JX
    · obtain ⟨z, hz⟩ := tot x hx; exact ⟨z, fun _ => hz⟩
    · obtain ⟨i, hi⟩ := (hF.filter_mono hU).exists
      exact ⟨F i x, fun h => absurd h hx⟩
  choose f hf using hex
  have hfJ : ∀ x ∈ JX, f x ∈ JZ := fun x hx => toZ _ _ (hf x hx) hx
  refine ⟨μ₀, hμ₀, f, ⟨hfJ, ?_, ?_⟩, fun x hx y hy => key _ _ _ _ (hf x hx) (hf y hy)⟩
  · intro x hx y hy hxy
    refine cX.separate x hx y hy fun z hz => ⟨?_, ?_⟩
    · rw [key _ _ _ _ (hf x hx) (hf z hz), key _ _ _ _ (hf y hy) (hf z hz), hxy]
    · rw [key _ _ _ _ (hf z hz) (hf x hx), key _ _ _ _ (hf z hz) (hf y hy), hxy]
  · intro z hz
    obtain ⟨x, r⟩ := sur z hz
    have hx := toX _ _ r hz
    refine ⟨x, hx, cZ.separate _ (hfJ x hx) _ hz fun w hw => ?_⟩
    obtain ⟨y, r'⟩ := sur w hw
    have e1 := (key _ _ _ _ (hf x hx) r').symm.trans (key _ _ _ _ r r')
    have e2 := (key _ _ _ _ r' (hf x hx)).symm.trans (key _ _ _ _ r' r)
    exact ⟨mul_left_cancel₀ hμp.ne' e1, mul_left_cancel₀ hμp.ne' e2⟩

/-- **Proposition 6 with the hypotheses of the review**: compact spaces, uniform convergence,
continuous limits, the same target `JZ` for every `i`. -/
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
      ∀ x ∈ JX, ∀ y ∈ JX, d x y = μ₀ * δ (f x) (f y) :=
  limit_isometry (KX := univ) (KZ := univ) (E := fun _ => JZ) isCompact_univ isCompact_univ
    (subset_univ _) (subset_univ _) ha
    (.of_uniform hd.tendstoUniformlyOn hdc.continuousOn)
    (.of_uniform hδ.tendstoUniformlyOn hδc.continuousOn)
    (.of_forall fun _ => subset_univ _) (.of_forall fun _ => subset_univ _) hDC
    (fun z hz => mem_closure_iff_nhds.2 fun U hU => by
      obtain ⟨_, h⟩ := (hz U hU).exists; rwa [inter_comm]) hJD
    (fun z hz => .of_forall fun _ => hz) (.of_forall hF) (.of_forall hμ) (.of_forall heq) cX cZ

end

end Flrw

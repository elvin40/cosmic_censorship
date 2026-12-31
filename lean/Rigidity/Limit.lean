import Rigidity.Diamond

/-! # From equality of lengths in the limiting metric to flatness (Section 48.4)

The limiting metric enters only through its squared geodesic separation `σ` and its components `G`.
The structure `LimitData` lists the facts that Sections 48.2 and 48.3 of the source supply. -/

open Set Filter Topology

namespace Rigidity

variable {n : ℕ}

/-- The rational points of the open diamond. -/
def ratDiamond (n : ℕ) : Set (V n) := {x | x ∈ diamond n ∧ ∀ i, ∃ q : ℚ, x i = q}

theorem dense_rat : Dense {x : V n | ∀ i, ∃ q : ℚ, x i = q} := by
  have h := DenseRange.piMap (fun _ : Fin (n + 1) => (Rat.denseRange_cast (𝕜 := ℝ)))
  refine h.mono ?_
  rintro _ ⟨y, rfl⟩ i
  exact ⟨y i, rfl⟩

theorem diamond_subset_closure : diamond n ⊆ closure (ratDiamond n) :=
  dense_rat.open_subset_closure_inter isOpen_diamond

/-- The points used in 48.3: the rational points of the open diamond, and the two end points. -/
def pts (n : ℕ) : Set (V n) := insert 0 (insert e0 (ratDiamond n))

/-- The facts on the limiting metric that 48.2 and 48.3 supply.
`σ p q` is the squared length `G_p(w,w)` of the direct geodesic from `p` to `q`, where `w` is its
initial velocity. It is negative for a timelike geodesic, so the proper length is `√(-σ p q)`.
`G p` is the metric at `p`, `Ω` is the open ball in which the direct geodesics are controlled, and
`K` is the smaller closed ball that contains the limit points `F a`. -/
structure LimitData (σ : V n → V n → ℝ) (G : V n → V n →L[ℝ] V n →L[ℝ] ℝ) (Ω K : Set (V n))
    (F : V n → V n) : Prop where
  isOpen : IsOpen Ω
  isClosed : IsClosed K
  sub : K ⊆ Ω
  symm : ∀ p u v, G p u v = G p v u
  cont : ContinuousOn G Ω
  /-- First-order expansion of the separation (geodesic equation, inverse estimate). -/
  first : ∀ p ∈ Ω, ∀ a b : V n, Tendsto (fun t : ℝ => σ (p + t • a) (p + t • b) / t ^ 2)
    (𝓝[>] 0) (𝓝 (G p (b - a) (b - a)))
  /-- The coordinates are normal at `0`. -/
  radial : ∀ x ∈ Ω, σ 0 x = η x x
  /-- Equality in the reverse triangle inequality from `0` forces a common radial direction. -/
  equality : ∀ x ∈ Ω, ∀ y ∈ Ω, 0 < √(-σ 0 x) → 0 < √(-σ x y) →
    √(-σ 0 x) + √(-σ x y) = √(-σ 0 y) → ∃ s : ℝ, 0 ≤ s ∧ x = s • y
  F_zero : F 0 = 0
  F_e0 : F e0 = e0
  F_mem : ∀ a ∈ pts n, F a ∈ K
  /-- Equation (48.3). -/
  length : ∀ a ∈ pts n, ∀ b ∈ pts n, Fut (b - a) → √(-σ (F a) (F b)) = len (b - a)

theorem continuous_ev (u v : V n) : Continuous fun T : V n →L[ℝ] V n →L[ℝ] ℝ => T u v :=
  (ContinuousLinearMap.apply ℝ ℝ v).continuous.comp
    (ContinuousLinearMap.apply ℝ (V n →L[ℝ] ℝ) u).continuous

namespace LimitData

variable {σ : V n → V n → ℝ} {G : V n → V n →L[ℝ] V n →L[ℝ] ℝ} {Ω K : Set (V n)} {F : V n → V n}

theorem zero_mem_pts : (0 : V n) ∈ pts n := Or.inl rfl
theorem e0_mem_pts : (e0 : V n) ∈ pts n := Or.inr (Or.inl rfl)
theorem rat_mem_pts {a : V n} (h : a ∈ ratDiamond n) : a ∈ pts n := Or.inr (Or.inr h)

theorem smul_rat {a : V n} (ha : a = e0 ∨ a ∈ ratDiamond n) {q : ℚ} (h0 : 0 < q) (h1 : q < 1) :
    (q : ℝ) • a ∈ ratDiamond n := by
  have h0' : (0 : ℝ) < q := by exact_mod_cast h0
  have h1' : (q : ℝ) < 1 := by exact_mod_cast h1
  rcases ha with rfl | ⟨⟨h2, h3⟩, h4⟩
  · exact ⟨smul_e0_mem h0' h1', fun i => ⟨if i = 0 then q else 0, by
      by_cases h : i = 0 <;> simp [e0, h]⟩⟩
  · refine ⟨⟨h2.smul h0', ?_⟩, fun i => ?_⟩
    · -- `e₀ - q a = (1-q) e₀ + q (e₀ - a)`, a sum of two future timelike vectors
      have e : (e0 : V n) - (q : ℝ) • a = (1 - q : ℝ) • e0 + (q : ℝ) • (e0 - a) := by module
      have h5 := h3.1
      have h6 := h3.2
      have hee := η_e0 (n := n)
      have hea : η (e0 : V n) (e0 - a) = -((e0 - a : V n) 0) := by simp [η_apply, e0]
      refine ⟨?_, ?_⟩
      · rw [e]
        simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
        have : (e0 : V n) 0 = 1 := by simp [e0]
        rw [this]; nlinarith
      · rw [e]
        generalize (e0 : V n) - a = w at *
        simp only [map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul,
          hee, hea, η_symm w e0]
        nlinarith [mul_pos h0' h0', mul_pos (mul_pos h0' h0') (neg_pos.2 h6),
          mul_pos (sub_pos.2 h1') h0', mul_pos (mul_pos (sub_pos.2 h1') h0') h5,
          mul_pos (sub_pos.2 h1') (sub_pos.2 h1')]
    · obtain ⟨r, hr⟩ := h4 i
      exact ⟨q * r, by simp [hr]⟩

theorem fut_of {a : V n} (ha : a = e0 ∨ a ∈ ratDiamond n) : Fut a := by
  rcases ha with rfl | h
  exacts [fut_e0, h.1.1]

theorem mem_pts_of {a : V n} (ha : a = e0 ∨ a ∈ ratDiamond n) : a ∈ pts n := Or.inr ha

variable (H : LimitData σ G Ω K F)
include H

theorem zero_mem : (0 : V n) ∈ Ω := H.sub (H.F_zero ▸ H.F_mem 0 zero_mem_pts)

/-- `F` preserves the squares. -/
theorem F_sq {a : V n} (ha : a = e0 ∨ a ∈ ratDiamond n) : η (F a) (F a) = η a a := by
  have h := H.length 0 zero_mem_pts a (mem_pts_of ha) (by simpa using fut_of ha)
  rw [H.F_zero, H.radial _ (H.sub (H.F_mem a (mem_pts_of ha))), sub_zero] at h
  exact sq_eq_of_sqrt_eq (fut_of ha).2 h

/-- `F(ta) = t F(a)` for rational `0 < t < 1`. -/
theorem F_smul {a : V n} (ha : a = e0 ∨ a ∈ ratDiamond n) {q : ℚ} (h0 : 0 < q) (h1 : q < 1) :
    F ((q : ℝ) • a) = (q : ℝ) • F a := by
  have h0' : (0 : ℝ) < q := by exact_mod_cast h0
  have h1' : (0 : ℝ) < 1 - q := by have : (q : ℝ) < 1 := by exact_mod_cast h1
                                   linarith
  have hq := smul_rat ha h0 h1
  have hfa := fut_of ha
  have hla := hfa.len_pos
  have hd : a - (q : ℝ) • a = (1 - q : ℝ) • a := by module
  have l1 := H.length 0 zero_mem_pts _ (rat_mem_pts hq) (by simpa using hq.1.1)
  have l2 := H.length _ (rat_mem_pts hq) a (mem_pts_of ha) (by rw [hd]; exact hfa.smul h1')
  have l3 := H.length 0 zero_mem_pts a (mem_pts_of ha) (by simpa using hfa)
  rw [H.F_zero, sub_zero, len_smul _ h0'.le] at l1
  rw [hd, len_smul _ h1'.le] at l2
  rw [H.F_zero, sub_zero] at l3
  obtain ⟨s, hs, hx⟩ := H.equality _ (H.sub (H.F_mem _ (rat_mem_pts hq))) _
    (H.sub (H.F_mem a (mem_pts_of ha))) (by rw [l1]; positivity) (by rw [l2]; positivity)
    (by rw [l1, l2, l3]; ring)
  have l4 : len (F a) = len a := by rw [len, len, H.F_sq ha]
  have l5 : len (F ((q : ℝ) • a)) = q * len a := by
    rw [← len_smul _ h0'.le, len, len, H.F_sq (Or.inr hq)]
  rw [hx, len_smul _ hs, l4] at l5
  rw [hx, mul_right_cancel₀ hla.ne' l5]

/-- The metric at the center is the Minkowski form. -/
theorem G_zero (v : V n) : G 0 v v = η v v := by
  have h := H.first 0 H.zero_mem 0 v
  simp only [smul_zero, zero_add, sub_zero] at h
  refine tendsto_nhds_unique h (tendsto_const_nhds.congr' ?_)
  filter_upwards [(tendsto_smul_zero v).eventually (H.isOpen.mem_nhds H.zero_mem),
    self_mem_nhdsWithin] with t ht ht0
  have ht0 : t ≠ 0 := (show (0 : ℝ) < t from ht0).ne'
  rw [H.radial _ ht]
  simp only [map_smul, LinearMap.smul_apply, smul_eq_mul]
  field_simp

omit H in
/-- A sequence of rational numbers in `(0,1)` that tends to zero. -/
theorem tendsto_q : Tendsto (fun k : ℕ => (((1 / ((k : ℚ) + 2) : ℚ)) : ℝ)) atTop (𝓝[>] 0) := by
  refine tendsto_nhdsWithin_iff.2 ⟨?_, Eventually.of_forall fun k => ?_⟩
  · have := (tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)).comp (tendsto_add_atTop_nat 1)
    refine this.congr fun k => ?_
    simp only [Function.comp]; push_cast; ring
  · rw [mem_Ioi]
    push_cast; positivity

/-- `F` preserves the squares of the ordered differences. -/
theorem F_diff {a b : V n} (ha : a ∈ ratDiamond n) (hb : b ∈ ratDiamond n) (hab : Fut (b - a)) :
    η (F b - F a) (F b - F a) = η (b - a) (b - a) := by
  have h := (H.first 0 H.zero_mem (F a) (F b)).comp tendsto_q
  rw [H.G_zero] at h
  refine tendsto_nhds_unique h (tendsto_const_nhds.congr fun k => ?_)
  have h0 : (0 : ℚ) < 1 / ((k : ℚ) + 2) := by positivity
  have h1 : 1 / ((k : ℚ) + 2) < 1 := by
    rw [div_lt_one (by positivity)]; linarith [(Nat.cast_nonneg k : (0 : ℚ) ≤ k)]
  simp only [Function.comp, zero_add]
  generalize 1 / ((k : ℚ) + 2) = q at *
  have h0' : (0 : ℝ) < q := by exact_mod_cast h0
  have hl := H.length _ (rat_mem_pts (smul_rat (Or.inr ha) h0 h1)) _
    (rat_mem_pts (smul_rat (Or.inr hb) h0 h1)) (by rw [← smul_sub]; exact hab.smul h0')
  rw [← smul_sub] at hl
  have := sq_eq_of_sqrt_eq (hab.smul h0').2 hl
  rw [← H.F_smul (Or.inr ha) h0 h1, ← H.F_smul (Or.inr hb) h0 h1, this]
  simp only [map_smul, LinearMap.smul_apply, smul_eq_mul]
  field_simp

/-- **Section 48.4, first part.** `F` is the restriction of a linear Lorentz map that fixes `e₀`. -/
theorem exists_lorentz : ∃ A : V n →ₗ[ℝ] V n, IsLorentz A ∧ A e0 = e0 ∧
    ∀ x ∈ ratDiamond n, F x = A x := by
  obtain ⟨A, hA, hF⟩ := lorentz_of_dense (S := ratDiamond n) (fun _ h => h.1)
    diamond_subset_closure F (fun a ha => by rw [len, len, H.F_sq (Or.inr ha)])
    (fun a ha b hb hab => by rw [len, len, H.F_diff ha hb hab])
  refine ⟨A, hA, ?_, hF⟩
  have h0 : (0 : ℚ) < 1 / 2 := by norm_num
  have h1 : (1 / 2 : ℚ) < 1 := by norm_num
  have h2 := H.F_smul (Or.inl rfl) h0 h1
  rw [hF _ (smul_rat (Or.inl rfl) h0 h1), map_smul, H.F_e0] at h2
  exact smul_right_injective _ (by norm_num : ((1 / 2 : ℚ) : ℝ) ≠ 0) h2

/-- **Section 48.4, second part.** The limiting metric is the Minkowski metric on the open image of
the diamond under a Lorentz map that fixes `e₀`. -/
theorem flat : ∃ A : V n →ₗ[ℝ] V n, IsLorentz A ∧ A e0 = e0 ∧
    ∀ x ∈ diamond n, A x ∈ K ∧ ∀ u v, G (A x) u v = η u v := by
  obtain ⟨A, hA, hAe, hF⟩ := H.exists_lorentz
  have hAc : Continuous A := A.continuous_of_finiteDimensional
  refine ⟨A, hA, hAe, ?_⟩
  have hK : ∀ x ∈ diamond n, A x ∈ K := fun x hx =>
    closure_minimal (t := A ⁻¹' K) (fun a ha => by
      rw [mem_preimage, ← hF a ha]; exact H.F_mem a (rat_mem_pts ha))
      (H.isClosed.preimage hAc) (diamond_subset_closure hx)
  -- the statement at rational points
  have hrat : ∀ a ∈ ratDiamond n, ∀ u v, G (A a) (A u) (A v) = η u v := by
    intro a ha u v
    let B : LinearMap.BilinForm ℝ (V n) := LinearMap.mk₂ ℝ (fun x y => G (A a) (A x) (A y) - η x y)
      (by intros; simp; ring) (by intros; simp; ring) (by intros; simp; ring)
      (by intros; simp; ring)
    have hB : ∀ x y, B x y = G (A a) (A x) (A y) - η x y := fun _ _ => rfl
    have := bilin_eq_zero B (fun x y => by rw [hB, hB, H.symm, η_symm]) ?_
      (isOpen_fut continuous_id) ⟨e0, fut_e0⟩ (S := {x : V n | ∀ i, ∃ q : ℚ, x i = q})
      (fun x _ => dense_rat x) ?_ u v
    · rw [hB] at this; linarith
    · simp only [hB]
      exact (((G (A a)).continuous.comp hAc).clm_apply hAc).sub (continuous_id.eta continuous_id)
    · rintro w ⟨hwr, hw⟩
      have hw : Fut w := hw
      rw [hB, sub_eq_zero]
      have h := (H.first (A a) (H.sub (hK a ha.1)) 0 (A w)).comp tendsto_q
      rw [sub_zero] at h
      refine tendsto_nhds_unique h (tendsto_const_nhds.congr' ?_)
      have hc : Tendsto (fun t : ℝ => a + t • w) (𝓝[>] 0) (𝓝 a) := by
        simpa using tendsto_const_nhds.add (tendsto_smul_zero w)
      filter_upwards [(hc.comp tendsto_q).eventually (isOpen_diamond.mem_nhds ha.1)] with k hk
      simp only [Function.comp] at hk ⊢
      have h0 : (0 : ℚ) < 1 / ((k : ℚ) + 2) := by positivity
      generalize 1 / ((k : ℚ) + 2) = q at *
      have h0' : (0 : ℝ) < q := by exact_mod_cast h0
      have hk' : a + (q : ℝ) • w ∈ ratDiamond n := ⟨hk, fun i => by
        obtain ⟨r, hr⟩ := ha.2 i
        obtain ⟨s, hs⟩ := hwr i
        exact ⟨r + q * s, by simp [hr, hs]⟩⟩
      have hl := H.length a (rat_mem_pts ha) _ (rat_mem_pts hk')
        (by rw [add_sub_cancel_left]; exact hw.smul h0')
      rw [add_sub_cancel_left] at hl
      have := sq_eq_of_sqrt_eq (hw.smul h0').2 hl
      rw [smul_zero, add_zero, ← map_smul, ← map_add, ← hF a ha, ← hF _ hk', this]
      simp only [map_smul, LinearMap.smul_apply, smul_eq_mul]
      field_simp
  refine fun x hx => ⟨hK x hx, fun u v => ?_⟩
  obtain ⟨u, rfl⟩ := hA.surjective u
  obtain ⟨v, rfl⟩ := hA.surjective v
  rw [hA]
  have hx' : (𝓝[ratDiamond n] x).NeBot := mem_closure_iff_nhdsWithin_neBot.1
    (diamond_subset_closure hx)
  have h1 : Tendsto (fun y => G (A y) (A u) (A v)) (𝓝[ratDiamond n] x) (𝓝 (G (A x) (A u) (A v))) := by
    have h2 : ContinuousAt G (A x) := H.cont.continuousAt (H.isOpen.mem_nhds (H.sub (hK x hx)))
    have h3 : Tendsto (fun y => G (A y)) (𝓝[ratDiamond n] x) (𝓝 (G (A x))) :=
      (h2.tendsto.comp (hAc.tendsto x)).mono_left nhdsWithin_le_nhds
    exact ((continuous_ev (A u) (A v)).tendsto _).comp h3
  refine tendsto_nhds_unique h1 (tendsto_const_nhds.congr' ?_)
  filter_upwards [self_mem_nhdsWithin] with y hy using (hrat y hy u v).symm

set_option maxSynthPendingDepth 4 in
/-- **Flatness at the center.** If the limiting metric is `C²`, its first and second derivatives
vanish at the center `0` and on the open image of the diamond, which contains the central segment
`t e₀`, `0 < t < 1`. So every curvature component, which is a polynomial in the
second derivatives (linear), the first derivatives (quadratic), and the inverse metric, vanishes. -/
theorem derivatives_vanish (hG : ContDiffOn ℝ 2 G Ω) :
    ∀ x, (x = 0 ∨ ∃ t : ℝ, 0 < t ∧ t < 1 ∧ x = t • e0) →
      (∀ u v, G x u v = η u v) ∧ fderiv ℝ G x = 0 ∧ fderiv ℝ (fderiv ℝ G) x = 0 := by
  obtain ⟨A, hA, hAe, hflat⟩ := H.flat
  have hAc : Continuous A := A.continuous_of_finiteDimensional
  let U : Set (V n) := A '' diamond n
  have hUo : IsOpen U :=
    (A.isOpenMap_of_finiteDimensional hA.surjective) _ isOpen_diamond
  have hGU : ∀ x ∈ U, ∀ y ∈ U, G x = G y := by
    rintro _ ⟨x, hx, rfl⟩ _ ⟨y, hy, rfl⟩
    ext u v
    rw [(hflat x hx).2, (hflat y hy).2]
  have h1 : ∀ x ∈ U, fderiv ℝ G x = 0 := fun x hx => by
    have : G =ᶠ[𝓝 x] fun _ => G x := by
      filter_upwards [hUo.mem_nhds hx] with y hy using hGU y hy x hx
    rw [this.fderiv_eq]; simp
  have h2 : ∀ x ∈ U, fderiv ℝ (fderiv ℝ G) x = 0 := fun x hx => by
    have : fderiv ℝ G =ᶠ[𝓝 x] fun _ => 0 := by
      filter_upwards [hUo.mem_nhds hx] with y hy using h1 y hy
    rw [this.fderiv_eq]; simp
  have hseg : ∀ t : ℝ, 0 < t → t < 1 → t • (e0 : V n) ∈ U := fun t h0 h1 =>
    ⟨t • e0, smul_e0_mem h0 h1, by rw [map_smul, hAe]⟩
  have hGm : ∀ x ∈ U, ∀ u v, G x u v = η u v := by
    rintro _ ⟨x, hx, rfl⟩; exact (hflat x hx).2
  rintro x (rfl | ⟨t, h0, h3, rfl⟩)
  · have h0 := H.isOpen.mem_nhds H.zero_mem
    have hc : ContDiffAt ℝ 2 G 0 := hG.contDiffAt h0
    have hc1 : ContDiffAt ℝ 1 (fderiv ℝ G) 0 := hc.fderiv_right (by norm_num)
    have hc2 : ContDiffAt ℝ 0 (fderiv ℝ (fderiv ℝ G)) 0 := hc1.fderiv_right (by norm_num)
    have hl := tendsto_smul_zero (e0 : V n)
    have hev : ∀ᶠ t in 𝓝[>] (0 : ℝ), t • (e0 : V n) ∈ U := by
      filter_upwards [Ioo_mem_nhdsGT (zero_lt_one' ℝ)] with t ht using hseg t ht.1 ht.2
    refine ⟨fun u v => ?_, ?_, ?_⟩
    · have := ((continuous_ev u v).tendsto _).comp (hc.continuousAt.tendsto.comp hl)
      refine tendsto_nhds_unique this (tendsto_const_nhds.congr' ?_)
      filter_upwards [hev] with t ht using (hGm _ ht u v).symm
    · refine tendsto_nhds_unique (hc1.continuousAt.tendsto.comp hl) (tendsto_const_nhds.congr' ?_)
      filter_upwards [hev] with t ht using (h1 _ ht).symm
    · refine tendsto_nhds_unique (hc2.continuousAt.tendsto.comp hl) (tendsto_const_nhds.congr' ?_)
      filter_upwards [hev] with t ht using (h2 _ ht).symm
  · exact ⟨hGm _ (hseg t h0 h3), h1 _ (hseg t h0 h3), h2 _ (hseg t h0 h3)⟩

end LimitData

end Rigidity

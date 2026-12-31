import Flrw.Conformal
import Rigidity.Diamond

/-! # Rigidity of maps between Minkowski diamonds

* `lorentz_of_unit`: repair R3, steps 4 and 5, algebraic part (item 6.8 of the review).
* `minkowski_diamond_rigid`: a map of the Minkowski diamond that multiplies the time separation by a
  constant is a Lorentz map composed with a dilation and a translation.

The contradiction for FLRW (`Flrw.no_embedding`) does not use this file. -/

open Set Filter Topology Rigidity

namespace Flrw

variable {n : ℕ}

theorem len_eq_of_η {x y : V n} (h : η x x = η y y) : len x = len y := by rw [len, len, h]

/-- **R3, step 5.** A map of the unit future timelike vectors that preserves the inner products is
the restriction of a linear Lorentz map. No continuity is assumed. -/
theorem lorentz_of_unit (F : V n → V n)
    (h : ∀ v w : V n, Fut v → η v v = -1 → Fut w → η w w = -1 → η (F v) (F w) = η v w) :
    ∃ A : V n →ₗ[ℝ] V n, IsLorentz A ∧ ∀ v, Fut v → η v v = -1 → F v = A v := by
  let G : V n → V n := fun x => len x • F (unit x)
  have hG : ∀ x y : V n, Fut x → Fut y → η (G x) (G y) = η x y := by
    intro x y hx hy
    have e : ∀ z : V n, Fut z → z = len z • unit z := fun z hz => by
      rw [unit, smul_smul, mul_inv_cancel₀ hz.len_pos.ne', one_smul]
    conv_rhs => rw [e x hx, e y hy]
    simp only [G, map_smul, LinearMap.smul_apply, smul_eq_mul,
      h _ _ (fut_unit hx) (η_unit hx) (fut_unit hy) (η_unit hy)]
  obtain ⟨A, hA, hGA⟩ := lorentz_of_dense (S := diamond n) subset_rfl subset_closure G
    (fun a ha => len_eq_of_η (hG a a ha.1 ha.1)) (fun a ha b hb _ => len_eq_of_η (by
      simp only [map_sub, LinearMap.sub_apply, hG _ _ ha.1 ha.1, hG _ _ ha.1 hb.1,
        hG _ _ hb.1 ha.1, hG _ _ hb.1 hb.1]))
  refine ⟨A, hA, fun v hv h1 => ?_⟩
  have h2 : ∀ᶠ t in 𝓝[>] (0 : ℝ), Fut (e0 - t • v) :=
    (tendsto_const_nhds.sub (tendsto_smul_zero v)).eventually
      ((isOpen_fut continuous_id).mem_nhds (by simpa using fut_e0))
  obtain ⟨t, ht, ht0⟩ := (h2.and self_mem_nhdsWithin).exists
  have ht0 : 0 < t := ht0
  have hl : len v = 1 := by rw [len, h1]; simp
  have h3 := hGA (t • v) ⟨hv.smul ht0, ht⟩
  have h4 : unit (t • v) = v := by
    rw [unit, len_smul _ ht0.le, hl, mul_one, smul_smul, inv_mul_cancel₀ ht0.ne', one_smul]
  simp only [G, h4, len_smul _ ht0.le, hl, mul_one, map_smul] at h3
  exact smul_right_injective _ ht0.ne' h3

/-- **Rigidity of the Minkowski diamond.** If `d₀(X,Y) = μ d₀(f X, f Y)` on the diamond, then
`f X = c + μ⁻¹ A X` with one Lorentz map `A` and one vector `c`. No continuity, injectivity, or
surjectivity is assumed. -/
theorem minkowski_diamond_rigid {f : V n → V n} {μ : ℝ} (hμ : 0 < μ)
    (h : ∀ X ∈ diamond n, ∀ Y ∈ diamond n, d0 X Y = μ * d0 (f X) (f Y)) :
    ∃ (A : V n →ₗ[ℝ] V n) (c : V n), IsLorentz A ∧ ∀ X ∈ diamond n, f X = c + μ⁻¹ • A X := by
  have hpair : ∀ X ∈ diamond n, ∀ Y ∈ diamond n, Fut (Y - X) → len (Y - X) = μ * len (f Y - f X) := by
    intro X hX Y hY hXY
    have h1 := h X hX Y hY
    have h2 : Fut (f Y - f X) := d0_pos.1 ((mul_pos_iff_of_pos_left hμ).1
      (by rw [← h1, d0_of_fut hXY]; exact hXY.len_pos))
    rwa [d0_of_fut hXY, d0_of_fut h2] at h1
  -- after each point `t e₀` of the axis
  have loc : ∀ t ∈ Ioo (0 : ℝ) 1, ∃ (A : V n →ₗ[ℝ] V n) (c : V n), IsLorentz A ∧
      ∀ X ∈ diamond n, Fut (X - t • e0) → f X = c + μ⁻¹ • A X := by
    intro t ht
    have hs : 0 < 1 - t := by linarith [ht.2]
    have hb : t • (e0 : V n) ∈ diamond n := smul_e0_mem ht.1 ht.2
    have hmem : ∀ a ∈ diamond n, t • e0 + (1 - t) • a ∈ diamond n := fun a ha => by
      refine ⟨fut_add hb.1 (ha.1.cfut.smul hs.le), ?_⟩
      have : (e0 : V n) - (t • e0 + (1 - t) • a) = (1 - t) • (e0 - a) := by module
      rw [this]; exact ha.2.smul hs
    let F : V n → V n := fun a => (μ / (1 - t)) • (f (t • e0 + (1 - t) • a) - f (t • e0))
    have hc : 0 ≤ μ / (1 - t) := by positivity
    obtain ⟨A, hA, hF⟩ := lorentz_of_dense (S := diamond n) subset_rfl subset_closure F
      (fun a ha => by
        have e : t • e0 + (1 - t) • a - t • e0 = (1 - t) • a := by abel
        have h1 := hpair _ hb _ (hmem a ha) (by rw [e]; exact ha.1.smul hs)
        rw [e, len_smul _ hs.le] at h1
        simp only [F]
        rw [len_smul _ hc, div_mul_eq_mul_div, ← h1, mul_div_cancel_left₀ _ hs.ne'])
      (fun a ha b hb' hab => by
        have e : t • e0 + (1 - t) • b - (t • e0 + (1 - t) • a) = (1 - t) • (b - a) := by module
        have h1 := hpair _ (hmem a ha) _ (hmem b hb') (by rw [e]; exact hab.smul hs)
        rw [e, len_smul _ hs.le] at h1
        have e2 : F b - F a =
            (μ / (1 - t)) • (f (t • e0 + (1 - t) • b) - f (t • e0 + (1 - t) • a)) := by
          simp only [F]; module
        rw [e2, len_smul _ hc, div_mul_eq_mul_div, ← h1, mul_div_cancel_left₀ _ hs.ne'])
    refine ⟨A, f (t • e0) - μ⁻¹ • A (t • e0), hA, fun X hX hXt => ?_⟩
    obtain ⟨a, ha⟩ : ∃ a, a = (1 - t)⁻¹ • (X - t • e0) := ⟨_, rfl⟩
    have hXa : X = t • e0 + (1 - t) • a := by
      rw [ha, smul_smul, mul_inv_cancel₀ hs.ne', one_smul]; abel
    have haJ : a ∈ diamond n := by
      refine ⟨by rw [ha]; exact hXt.smul (inv_pos.2 hs), ?_⟩
      have : (e0 : V n) - a = (1 - t)⁻¹ • (e0 - X) := by
        have e : (e0 : V n) - X = (1 - t) • (e0 - a) := by rw [hXa]; module
        rw [e, smul_smul, inv_mul_cancel₀ hs.ne', one_smul]
      rw [this]; exact hX.2.smul (inv_pos.2 hs)
    have h1 := hF a haJ
    simp only [F] at h1
    rw [← hXa] at h1
    have h2 : f X - f (t • e0) = μ⁻¹ • A ((1 - t) • a) := by
      rw [map_smul, ← h1, smul_smul, smul_smul]
      have : μ⁻¹ * (1 - t) * (μ / (1 - t)) = 1 := by field_simp
      rw [this, one_smul]
    have h3 : (1 - t) • a = X - t • e0 := by rw [hXa]; abel
    rw [h3, map_sub, smul_sub] at h2
    rw [sub_eq_iff_eq_add.1 h2]; abel
  obtain ⟨A, c, hA, hf⟩ := loc (1 / 2) (by norm_num)
  refine ⟨A, c, hA, fun X hX => ?_⟩
  have h1 : ∀ᶠ t in 𝓝[>] (0 : ℝ), Fut (X - t • e0) :=
    (tendsto_const_nhds.sub (tendsto_smul_zero e0)).eventually
      ((isOpen_fut continuous_id).mem_nhds (by simpa using hX.1))
  obtain ⟨t, htX, ht⟩ := (h1.and (Ioo_mem_nhdsGT one_pos)).exists
  obtain ⟨A', c', hA', hf'⟩ := loc t ht
  -- both affine maps agree on a nonempty open set
  let O : Set (V n) := diamond n ∩ ({Y | Fut (Y - (1 / 2 : ℝ) • e0)} ∩ {Y | Fut (Y - t • e0)})
  have hO : IsOpen O := isOpen_diamond.inter
    ((isOpen_fut (continuous_id.sub continuous_const)).inter
      (isOpen_fut (continuous_id.sub continuous_const)))
  obtain ⟨Y₀, hY₀⟩ : O.Nonempty := by
    obtain ⟨s, hs1, hs2⟩ := exists_between (max_lt (show (1 : ℝ) / 2 < 1 by norm_num) ht.2)
    refine ⟨s • e0, smul_e0_mem (by linarith [le_max_left (1 / 2 : ℝ) t]) hs2, ?_, ?_⟩
    · change Fut (s • e0 - (1 / 2 : ℝ) • e0)
      rw [← sub_smul]; exact fut_e0.smul (by linarith [le_max_left (1 / 2 : ℝ) t])
    · change Fut (s • e0 - t • e0)
      rw [← sub_smul]; exact fut_e0.smul (by linarith [le_max_right (1 / 2 : ℝ) t])
  have hag : ∀ Y ∈ O, c + μ⁻¹ • A Y = c' + μ⁻¹ • A' Y := fun Y hY => by
    rw [← hf Y hY.1 hY.2.1, ← hf' Y hY.1 hY.2.2]
  have hAA : ∀ w, A w = A' w := by
    intro w
    have h2 : ∀ᶠ s in 𝓝[>] (0 : ℝ), Y₀ + s • w ∈ O := by
      have : Tendsto (fun s : ℝ => Y₀ + s • w) (𝓝[>] 0) (𝓝 Y₀) := by
        simpa using tendsto_const_nhds.add (tendsto_smul_zero w)
      exact this.eventually (hO.mem_nhds hY₀)
    obtain ⟨s, hs, hs0⟩ := (h2.and self_mem_nhdsWithin).exists
    have hs0 : s ≠ 0 := (show (0 : ℝ) < s from hs0).ne'
    have h3 := hag _ hs
    rw [map_add, map_add, smul_add, smul_add, ← add_assoc, ← add_assoc, hag _ hY₀,
      add_right_inj, map_smul, map_smul] at h3
    exact smul_right_injective _ hs0 (smul_right_injective _ (inv_ne_zero hμ.ne') h3)
  have hcc : c = c' := by
    have := hag _ hY₀
    rwa [hAA, add_left_inj] at this
  rw [hf' X hX htX, hcc, hAA]

end Flrw

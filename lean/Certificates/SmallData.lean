import Certificates.ConeBounds

/-! # Small data: a priori bounds from the equations

For data `s·h_i` with `|s| L ≤ Λ/2`, `Λ ≤ 1/200`, `N Λ² ≤ 1/200²`, every solution on the triangle satisfies `|K| ≤ 1` and
`|∂_v h| ≤ Λ`. Proof: the bounds improve themselves on each cone (`ConeBounds.lean`), and they pass from
cone to cone by uniform continuity. No bound is assumed in advance. -/

open MeasureTheory Set Filter Topology intervalIntegral

namespace Certificates

/-- The triangle of labels. -/
def Tri : Set (ℝ × ℝ) := {p | 0 ≤ p.1 ∧ p.1 ≤ p.2 ∧ p.2 ≤ 1}

theorem Tri_compact : IsCompact Tri := by
  have c : IsClosed Tri := (isClosed_le continuous_const continuous_fst).inter
    ((isClosed_le continuous_fst continuous_snd).inter (isClosed_le continuous_snd continuous_const))
  refine (isCompact_Icc (a := ((0 : ℝ), (0 : ℝ))) (b := (1, 1))).of_isClosed_subset c ?_
  rintro ⟨y, v⟩ ⟨h0, h1, h2⟩
  exact ⟨⟨h0, h0.trans h1⟩, ⟨h1.trans h2, h2⟩⟩

/-- Extension of a function on `[y,1]` to the line by constants. -/
noncomputable def ext (f : ℝ → ℝ) (y w : ℝ) : ℝ := f (max y (min w 1))

theorem ext_eq (f : ℝ → ℝ) {y w : ℝ} (h1 : y ≤ w) (h2 : w ≤ 1) : ext f y w = f w := by
  unfold ext; rw [min_eq_left h2, max_eq_right h1]

/-- A derivative is bounded by the Lipschitz constant. -/
theorem deriv_le_lip {f : ℝ → ℝ} {f' C y v : ℝ} (hy : y < 1) (hv : v ∈ Icc y 1)
    (hf : HasDerivWithinAt f f' (Icc y 1) v) (hl : ∀ w ∈ Icc y 1, |f w - f v| ≤ C * |w - v|) : |f'| ≤ C := by
  have ne : (𝓝[Icc y 1 \ {v}] v).NeBot :=
    accPt_principal_iff_nhdsWithin.1 (uniqueDiffWithinAt_iff_accPt.1 (uniqueDiffOn_Icc hy v hv))
  have t := (hasDerivWithinAt_iff_tendsto_slope.1 hf).abs
  refine le_of_tendsto t ?_
  filter_upwards [self_mem_nhdsWithin] with w hw
  have hn : w - v ≠ 0 := sub_ne_zero.2 hw.2
  rw [slope_def_field, abs_div, div_le_iff₀ (abs_pos.2 hn)]
  exact hl w hw.1

variable {ι : Type*} [Fintype ι]

/-- Regular solution of the spherically symmetric Einstein equations with several massless fields.
`H i` is `h_i`, `hv i` is `∂_v h_i`. The right sides are `AA` and `AA·θ_i` of `ConeBounds.lean`, with
`θ² = Σ θ_i²`. For one field this is `BondiSolution` (`BondiSolution.system`). -/
structure BondiSystem (h₀ : ι → ℝ → ℝ) (K : ℝ → ℝ → ℝ) (H hv : ι → ℝ → ℝ → ℝ) : Prop where
  K_cont : ContinuousOn (fun p : ℝ × ℝ => K p.1 p.2) Tri
  H_cont : ∀ i, ContinuousOn (fun p : ℝ × ℝ => H i p.1 p.2) Tri
  hv_cont : ∀ i, ContinuousOn (fun p : ℝ × ℝ => hv i p.1 p.2) Tri
  H_v : ∀ i y v, 0 ≤ y → y ≤ v → v ≤ 1 → y < 1 → HasDerivWithinAt (H i y) (hv i y v) (Icc y 1) v
  K_init : ∀ v ∈ Icc (0 : ℝ) 1, K 0 v = 0
  H_init : ∀ i, ∀ v ∈ Icc (0 : ℝ) 1, H i 0 v = h₀ i v
  K_y : ∀ y v, 0 ≤ y → y < v → v ≤ 1 →
    HasDerivWithinAt (fun y => K y v) (AA (K y) (fun i => H i y) y v) (Icc 0 v) y
  H_y : ∀ i y v, 0 ≤ y → y < v → v ≤ 1 →
    HasDerivWithinAt (fun y => H i y v) (AA (K y) (fun i => H i y) y v * tt (K y) (H i y) y v) (Icc 0 v) y

theorem unit_AA (k η : ℝ → ℝ) (y v : ℝ) : AA k (fun _ : Unit => η) y v = Real.exp (-k y) / rr k y v ^ 2
    * ∫ w in y..v, tt k η y w ^ 2 * Real.exp (∫ z in y..w, tt k η y z ^ 2 * Real.exp (-k z) / rr k y z)
      * Real.exp (-k w) := by
  simp only [AA, II, LL, T2, Finset.univ_unique, Finset.sum_singleton]

/-- One field: the structure of `FromData.lean` is the system with one field. -/
theorem BondiSolution.system {h₀ : ℝ → ℝ} {K H hv r th : ℝ → ℝ → ℝ} (S : BondiSolution h₀ K H hv r th) :
    BondiSystem (fun _ : Unit => h₀) K (fun _ => H) (fun _ => hv) := by
  have er : ∀ y z, r y z = rr (K y) y z := fun y z => S.r_def y z
  have et : ∀ y z, th y z = tt (K y) (H y) y z := fun y z => by rw [S.th_def, er]; rfl
  refine ⟨S.K_cont, fun _ => S.H_cont, fun _ => S.hv_cont, fun _ => S.H_v, S.K_init, fun _ => S.H_init, ?_, ?_⟩
  · intro y v h0 hyv h1
    have a := S.K_y y v h0 hyv h1
    simp only [er, et] at a
    rw [unit_AA]; exact a
  · intro _ y v h0 hyv h1
    have a := S.H_y y v h0 hyv h1
    simp only [er, et] at a
    rw [unit_AA]; exact a

/-- Conversely, a solution of the system with one field gives a `BondiSolution`. -/
theorem BondiSystem.solution {h₀ : ℝ → ℝ} {K H hv : ℝ → ℝ → ℝ}
    (S : BondiSystem (fun _ : Unit => h₀) K (fun _ => H) (fun _ => hv)) :
    BondiSolution h₀ K H hv (fun y v => rr (K y) y v) (fun y v => tt (K y) (H y) y v) where
  K_cont := S.K_cont
  H_cont := S.H_cont ()
  hv_cont := S.hv_cont ()
  H_v := S.H_v ()
  K_init := S.K_init
  H_init := S.H_init ()
  r_def _ _ := rfl
  th_def _ _ := rfl
  K_y y v h0 hyv h1 := by have a := S.K_y y v h0 hyv h1; rwa [unit_AA] at a
  H_y y v h0 hyv h1 := by have a := S.H_y () y v h0 hyv h1; rwa [unit_AA] at a

variable {h : ι → ℝ → ℝ} {L s Λ : ℝ} {K : ℝ → ℝ → ℝ} {H hv : ι → ℝ → ℝ → ℝ}

/-- The equations with the extended functions. -/
theorem BondiSystem.K_y' {h₀ : ι → ℝ → ℝ} (S : BondiSystem h₀ K H hv) {y v : ℝ} (h0 : 0 ≤ y)
    (hyv : y < v) (h1 : v ≤ 1) : HasDerivWithinAt (fun y => K y v)
      (AA (ext (K y) y) (fun i => ext (H i y) y) y v) (Icc 0 v) y ∧
    ∀ i, HasDerivWithinAt (fun y => H i y v)
      (AA (ext (K y) y) (fun i => ext (H i y) y) y v * tt (ext (K y) y) (ext (H i y) y) y v) (Icc 0 v) y := by
  obtain ⟨e1, e2⟩ := AA_congr (k := ext (K y) y) (η := fun i => ext (H i y) y) (k' := K y)
    (η' := fun i => H i y) hyv.le (fun w hw => ext_eq _ hw.1 (hw.2.trans h1))
    (fun i w hw => ext_eq _ hw.1 (hw.2.trans h1))
  refine ⟨by rw [e1]; exact S.K_y y v h0 hyv h1, fun i => ?_⟩
  have e2 := e2 i
  rw [e1, e2]; exact S.H_y i y v h0 hyv h1

/-- The bounds on the cone `y`. -/
def Good (K : ℝ → ℝ → ℝ) (hv : ι → ℝ → ℝ → ℝ) (Λ y : ℝ) : Prop :=
  ∀ v ∈ Icc y 1, |K y v| ≤ 1 ∧ ∀ i, |hv i y v| ≤ Λ

theorem clamp_mem {y w : ℝ} (hy : y ≤ 1) : max y (min w 1) ∈ Icc y 1 :=
  ⟨le_max_left _ _, max_le hy (min_le_right _ _)⟩

theorem clamp_lip (y w w' : ℝ) : |max y (min w 1) - max y (min w' 1)| ≤ |w - w'| := by
  have a := abs_max_sub_max_le_abs (min w 1) (min w' 1) y
  have b := abs_min_sub_min_le_max w 1 w' 1
  rw [max_comm y, max_comm y]
  refine a.trans (b.trans ?_)
  simp

theorem BondiSystem.coneData {h₀ : ι → ℝ → ℝ} (S : BondiSystem h₀ K H hv) {y : ℝ}
    (h0 : 0 ≤ y) (h1 : y ≤ 1) (hΛ : 0 ≤ Λ) (hs : Λ ≤ 1 / 3)
    (hN : Fintype.card ι * Λ ^ 2 ≤ 1 / 9) (g : Good K hv Λ y) :
    ConeData (ext (K y) y) (fun i => ext (H i y) y) Λ where
  kc := by
    have : ContinuousOn (K y) (Icc y 1) := S.K_cont.comp (f := fun v => (y, v)) (by fun_prop)
      fun v hv => ⟨h0, hv.1, hv.2⟩
    exact this.comp_continuous (by fun_prop) fun w => clamp_mem h1
  k1 w := (g _ (clamp_mem h1)).1
  Λ0 := hΛ
  lip i w w' := by
    have l : ∀ a ∈ Icc y 1, ∀ b ∈ Icc y 1, |H i y a - H i y b| ≤ Λ * |a - b| := by
      rcases h1.lt_or_eq with h1 | rfl
      · intro a ha b hb
        exact (convex_Icc y 1).norm_image_sub_le_of_norm_hasDerivWithin_le
          (fun v hv => S.H_v i y v h0 hv.1 hv.2 h1) (fun v hv => (g v hv).2 i) hb ha
      · intro a ha b hb
        have : a = b := by linarith [ha.1, ha.2, hb.1, hb.2]
        rw [this]; simp
    exact (l _ (clamp_mem h1) _ (clamp_mem h1)).trans (by have := clamp_lip y w w'; gcongr)
  small := hs
  smallN := hN

/-- The bounds improve: from `Good` on all cones up to `y` to better bounds on the cone `y`. -/
theorem BondiSystem.improve (D : ∀ i, Data (h i) L) (S : BondiSystem (fun i v => s * h i v) K H hv)
    (hs : |s| * L ≤ Λ / 2) (hΛ : 0 ≤ Λ) (hsm : Λ ≤ 1 / 200)
    (hN : Fintype.card ι * Λ ^ 2 ≤ (1 / 200) ^ 2) {y : ℝ} (h0 : 0 ≤ y) (h1 : y < 1)
    (g : ∀ y' ∈ Ico 0 y, Good K hv Λ y') : ∀ v ∈ Icc y 1, |K y v| ≤ 1 / 2 ∧ ∀ i, |hv i y v| ≤ 9 / 10 * Λ := by
  have cd : ∀ y' ∈ Ico 0 y, ConeData (ext (K y') y') (fun i => ext (H i y') y') Λ := fun y' hy' =>
    S.coneData hy'.1 (hy'.2.le.trans h1.le) hΛ (by linarith) (by linarith) (g y' hy')
  have nh : ∀ {x v : ℝ}, 0 ≤ x → x < v → Icc 0 v ∈ 𝓝[≥] x := fun h0 hv =>
    mem_of_superset (Icc_mem_nhdsGE hv) (Icc_subset_Icc_left h0)
  have cK : ∀ v ∈ Icc y 1, ContinuousOn (fun y => K y v) (Icc 0 y) := fun v hv =>
    S.K_cont.comp (f := fun y => (y, v)) (by fun_prop) fun x hx => ⟨hx.1, hx.2.trans hv.1, hv.2⟩
  have cH : ∀ i, ∀ v ∈ Icc y 1, ContinuousOn (fun y => H i y v) (Icc 0 y) := fun i v hv =>
    (S.H_cont i).comp (f := fun y => (y, v)) (by fun_prop) fun x hx => ⟨hx.1, hx.2.trans hv.1, hv.2⟩
  intro v hv
  have i0 : (0 : ℝ) ∈ Icc (0 : ℝ) 1 := by simp
  constructor
  · have := norm_image_sub_le_of_norm_deriv_right_le_segment (C := 1 / 2) (cK v hv)
      (fun x hx => (S.K_y' hx.1 (hx.2.trans_le hv.1) hv.2).1.mono_of_mem_nhdsWithin
        (nh hx.1 (hx.2.trans_le hv.1)))
      (fun x hx => by
        refine ((cd x hx).A_le (hx.2.trans_le hv.1) (by linarith [hv.2, hx.1])).trans ?_
        have a : v - x ≤ 1 := by linarith [hv.2, hx.1]
        have b : 0 ≤ v - x := by linarith [hx.2, hv.1]
        have c0 : 0 ≤ Fintype.card ι * Λ ^ 2 := by positivity
        nlinarith [mul_nonneg c0 b]) y ⟨h0, le_rfl⟩
    rw [S.K_init v ⟨h0.trans hv.1, hv.2⟩, sub_zero] at this
    exact this.trans (by nlinarith)
  · intro i
    refine deriv_le_lip h1 hv (S.H_v i y v h0 hv.1 hv.2 h1) fun w hw => ?_
    have := norm_image_sub_le_of_norm_deriv_right_le_segment (f := fun y => H i y w - H i y v)
      (C := 7047 * (Fintype.card ι * Λ ^ 3) * |w - v|) ((cH i w hw).sub (cH i v hv))
      (fun x hx => ((S.K_y' hx.1 (hx.2.trans_le hw.1) hw.2).2 i |>.mono_of_mem_nhdsWithin
        (nh hx.1 (hx.2.trans_le hw.1))).fun_sub ((S.K_y' hx.1 (hx.2.trans_le hv.1) hv.2).2 i |>.mono_of_mem_nhdsWithin
        (nh hx.1 (hx.2.trans_le hv.1))))
      (fun x hx => (cd x hx).At_lip i (hx.2.trans_le hv.1) (hx.2.trans_le hw.1) (by linarith [hv.2, hx.1])
        (by linarith [hw.2, hx.1])) y ⟨h0, le_rfl⟩
    rw [S.H_init i v ⟨h0.trans hv.1, hv.2⟩, S.H_init i w ⟨h0.trans hw.1, hw.2⟩, Real.norm_eq_abs] at this
    have l := (D i).lip w ⟨h0.trans hw.1, hw.2⟩ v ⟨h0.trans hv.1, hv.2⟩
    have m : |s * h i w - s * h i v| ≤ Λ / 2 * |w - v| := by
      rw [← mul_sub, abs_mul]
      calc _ ≤ |s| * (L * |w - v|) := by gcongr
        _ = |s| * L * |w - v| := by ring
        _ ≤ _ := by gcongr
    have e : H i y w - H i y v = (H i y w - H i y v - (s * h i w - s * h i v)) + (s * h i w - s * h i v) := by ring
    rw [e]
    have a0 := abs_nonneg (w - v)
    have c : 7047 * (Fintype.card ι * Λ ^ 3) ≤ 2 / 5 * Λ := by
      have e : 7047 * (Fintype.card ι * Λ ^ 3) = 7047 * (Fintype.card ι * Λ ^ 2) * Λ := by ring
      rw [e]; gcongr; linarith
    calc _ ≤ 7047 * (Fintype.card ι * Λ ^ 3) * |w - v| * (y - 0) + Λ / 2 * |w - v| := (abs_add_le _ _).trans (add_le_add this m)
      _ ≤ 7047 * (Fintype.card ι * Λ ^ 3) * |w - v| * 1 + Λ / 2 * |w - v| := by gcongr; linarith
      _ ≤ 2 / 5 * Λ * |w - v| * 1 + Λ / 2 * |w - v| := by gcongr
      _ = _ := by ring

/-- **A priori bounds** on all cones. -/
theorem BondiSystem.good (D : ∀ i, Data (h i) L) (S : BondiSystem (fun i v => s * h i v) K H hv)
    (hs : |s| * L ≤ Λ / 2) (hΛ : 0 < Λ) (hsm : Λ ≤ 1 / 200)
    (hN : Fintype.card ι * Λ ^ 2 ≤ (1 / 200) ^ 2) : ∀ y ∈ Icc (0 : ℝ) 1, Good K hv Λ y := by
  have uK := Metric.uniformContinuousOn_iff.1 (Tri_compact.uniformContinuousOn_of_continuous S.K_cont)
    (1 / 2) (by norm_num)
  have cP : ContinuousOn (fun p : ℝ × ℝ => fun i => hv i p.1 p.2) Tri := continuousOn_pi.2 S.hv_cont
  have uH := Metric.uniformContinuousOn_iff.1 (Tri_compact.uniformContinuousOn_of_continuous cP)
    (Λ / 10) (by positivity)
  obtain ⟨ρ₁, h1, u1⟩ := uK
  obtain ⟨ρ₂, h2, u2⟩ := uH
  set ρ := min ρ₁ ρ₂ / 2 with hρ
  have ρ0 : 0 < ρ := by have := lt_min h1 h2; positivity
  have r1 : ρ < ρ₁ := by have := min_le_left ρ₁ ρ₂; have := lt_min h1 h2; linarith
  have r2 : ρ < ρ₂ := by have := min_le_right ρ₁ ρ₂; have := lt_min h1 h2; linarith
  -- transfer from the cone `x` to cones with label up to `x + ρ`
  have step : ∀ x, 0 ≤ x → x < 1 → (∀ y' ∈ Ico 0 x, Good K hv Λ y') →
      ∀ y ∈ Icc x 1, y ≤ x + ρ → Good K hv Λ y := fun x h0 hx g y hy hyρ v hv' => by
    obtain ⟨a, b⟩ := S.improve D hs hΛ.le hsm hN h0 hx g v ⟨hy.1.trans hv'.1, hv'.2⟩
    have m1 : ((y, v) : ℝ × ℝ) ∈ Tri := ⟨h0.trans hy.1, hv'.1, hv'.2⟩
    have m2 : ((x, v) : ℝ × ℝ) ∈ Tri := ⟨h0, hy.1.trans hv'.1, hv'.2⟩
    have d : dist ((y, v) : ℝ × ℝ) (x, v) ≤ ρ := by
      rw [Prod.dist_eq]; simp only [dist_self]
      rw [Real.dist_eq, abs_of_nonneg (by linarith [hy.1])]
      exact max_le (by linarith) ρ0.le
    have e1 := u1 _ m1 _ m2 (d.trans_lt r1)
    have e2 := u2 _ m1 _ m2 (d.trans_lt r2)
    rw [Real.dist_eq] at e1
    dsimp only at e1 e2
    constructor
    · have := abs_add_le (K y v - K x v) (K x v); rw [sub_add_cancel] at this; linarith
    · intro i
      have e2 := (dist_le_pi_dist _ _ i).trans_lt e2
      rw [Real.dist_eq] at e2
      have b := b i
      have := abs_add_le (hv i y v - hv i x v) (hv i x v); rw [sub_add_cancel] at this; linarith
  have ind : ∀ n : ℕ, ∀ y ∈ Icc (0 : ℝ) 1, y ≤ n * ρ → Good K hv Λ y := fun n => by
    induction n with
    | zero =>
      intro y hy hy0
      have : y = 0 := le_antisymm (by simpa using hy0) hy.1
      exact step 0 le_rfl one_pos (fun y' hy' => absurd hy'.2 (not_lt.2 hy'.1)) y hy (by linarith)
    | succ n ih =>
      intro y hy hyn
      push_cast at hyn
      by_cases hc : y ≤ n * ρ
      · exact ih y hy hc
      · have hc : (n : ℝ) * ρ < y := not_le.1 hc
        have hn : 0 ≤ (n : ℝ) * ρ := by positivity
        exact step (n * ρ) hn (hc.trans_le hy.2)
          (fun y' hy' => ih y' ⟨hy'.1, by linarith [hy'.2, hy.2]⟩ hy'.2.le) y ⟨hc.le, hy.2⟩ (by linarith)
  intro y hy
  obtain ⟨n, hn⟩ := exists_nat_ge (y / ρ)
  exact ind n y hy ((div_le_iff₀ ρ0).1 hn)

/-- The integrated equations. -/
theorem BondiSystem.integrated (D : ∀ i, Data (h i) L) (S : BondiSystem (fun i v => s * h i v) K H hv)
    (hs : |s| * L ≤ Λ / 2) (hΛ : 0 < Λ) (hsm : Λ ≤ 1 / 200)
    (hN : Fintype.card ι * Λ ^ 2 ≤ (1 / 200) ^ 2) {y v : ℝ} (h0 : 0 ≤ y) (hyv : y ≤ v)
    (h1 : v ≤ 1) :
    (IntervalIntegrable (fun x => AA (ext (K x) x) (fun i => ext (H i x) x) x v) volume 0 y ∧
      K y v = ∫ x in (0 : ℝ)..y, AA (ext (K x) x) (fun i => ext (H i x) x) x v) ∧
    ∀ i, (IntervalIntegrable (fun x => AA (ext (K x) x) (fun i => ext (H i x) x) x v * tt (ext (K x) x) (ext (H i x) x) x v)
        volume 0 y ∧
      H i y v = s * h i v + ∫ x in (0 : ℝ)..y,
        AA (ext (K x) x) (fun i => ext (H i x) x) x v * tt (ext (K x) x) (ext (H i x) x) x v) := by
  have cd : ∀ x ∈ Icc (0 : ℝ) 1, ConeData (ext (K x) x) (fun i => ext (H i x) x) Λ := fun x hx =>
    S.coneData hx.1 hx.2 hΛ.le (by linarith) (by linarith) (S.good D hs hΛ hsm hN x hx)
  -- integrability of a bounded derivative
  have key : ∀ {f f' : ℝ → ℝ} {c : ℝ}, (∀ x ∈ Ioo 0 y, HasDerivAt f (f' x) x) → (∀ x ∈ Ioo 0 y, |f' x| ≤ c) →
      IntervalIntegrable f' volume 0 y := fun {f f' c} hd hb => by
    rw [intervalIntegrable_iff_integrableOn_Ioo_of_le h0]
    have : IntegrableOn (deriv f) (Ioo 0 y) := bdd_int (measurable_deriv f) fun x hx => by
      rw [(hd x hx).deriv]; exact hb x hx
    exact this.congr_fun (fun x hx => (hd x hx).deriv) measurableSet_Ioo
  have nh : ∀ x ∈ Ioo 0 y, Icc 0 v ∈ 𝓝 x := fun x hx => Icc_mem_nhds hx.1 (hx.2.trans_le hyv)
  have dK : ∀ x ∈ Ioo 0 y, HasDerivAt (fun x => K x v) (AA (ext (K x) x) (fun i => ext (H i x) x) x v) x :=
    fun x hx => (S.K_y' hx.1.le (hx.2.trans_le hyv) h1).1.hasDerivAt (nh x hx)
  have dH : ∀ i, ∀ x ∈ Ioo 0 y, HasDerivAt (fun x => H i x v) (AA (ext (K x) x) (fun i => ext (H i x) x) x v
      * tt (ext (K x) x) (ext (H i x) x) x v) x :=
    fun i x hx => ((S.K_y' hx.1.le (hx.2.trans_le hyv) h1).2 i).hasDerivAt (nh x hx)
  have bA : ∀ x ∈ Ioo 0 y, |AA (ext (K x) x) (fun i => ext (H i x) x) x v| ≤ 243 * (Fintype.card ι * Λ ^ 2) := fun x hx =>
    ((cd x ⟨hx.1.le, by linarith [hx.2]⟩).A_le (hx.2.trans_le hyv) (by linarith [hx.1])).trans
      (mul_le_of_le_one_right (by positivity) (by linarith [hx.1]))
  have bT : ∀ i, ∀ x ∈ Ioo 0 y, |tt (ext (K x) x) (ext (H i x) x) x v| ≤ Λ := fun i x hx =>
    ((cd x ⟨hx.1.le, by linarith [hx.2]⟩).t_le i (hx.2.trans_le hyv)).trans
      (mul_le_of_le_one_right hΛ.le (by linarith [hx.1]))
  have iA := key dK bA
  have iT := fun i => key (c := 243 * (Fintype.card ι * Λ ^ 2) * Λ) (dH i) fun x hx => by
    rw [abs_mul]; exact mul_le_mul (bA x hx) (bT i x hx) (abs_nonneg _) (by positivity)
  have cK : ContinuousOn (fun y => K y v) (Icc 0 y) :=
    S.K_cont.comp (f := fun y => (y, v)) (by fun_prop) fun x hx => ⟨hx.1, hx.2.trans hyv, h1⟩
  have cH : ∀ i, ContinuousOn (fun y => H i y v) (Icc 0 y) := fun i =>
    (S.H_cont i).comp (f := fun y => (y, v)) (by fun_prop) fun x hx => ⟨hx.1, hx.2.trans hyv, h1⟩
  have vm : v ∈ Icc (0 : ℝ) 1 := ⟨h0.trans hyv, h1⟩
  refine ⟨⟨iA, ?_⟩, fun i => ⟨iT i, ?_⟩⟩
  · rw [integral_eq_sub_of_hasDerivAt_of_le h0 cK dK iA, S.K_init v vm, sub_zero]
  · rw [integral_eq_sub_of_hasDerivAt_of_le h0 (cH i) (dH i) (iT i), S.H_init i v vm]; ring

end Certificates

import Quasi.Basic

/-! # Quasilinear wave systems in wave-coordinate form satisfy `Coef.Hyp`

The system is `∑ G^{cd}(t,U) ∂_c∂_d U + ∑ a_c(t,U,∂U) ∂_c U + e(t,U,∂U) U = 0`. The indices `c, d` run
over `Option d`: `none` is time, `some i` is space. `G` is one scalar matrix for all components of `U`
(diagonal principal part). `Wave.coef` divides by `-G^{00}`:
`ν = (-G^{00})⁻¹ = (lapse)²`, `X_i = ν G^{0i}` (shift), `g_ij = ν G^{ij} + X_i X_j = (lapse)² γ^{ij}`.
`Wave.op_eq` proves that the result is the original system. `Wave.Hyp.coefHyp` proves `Coef.Hyp`. -/

namespace Sobolev
open H Set Filter Topology
open scoped ComplexConjugate

variable {d : Type*} [Fintype d] [DecidableEq d] {E : Type*} [NormedAddCommGroup E]
  [InnerProductSpace ℂ E] [CompleteSpace E] {κ T : ℝ}

/-- The data of the system. `ν` is `(-G^{00})⁻¹`. -/
structure Wave (d E : Type*) [Fintype d] [NormedAddCommGroup E] [InnerProductSpace ℂ E] (κ : ℝ) where
  G : Option d → Option d → ℝ × H d E (κ + 1) → H d ℂ (κ + 1)
  ν : ℝ × H d E (κ + 1) → H d ℂ (κ + 1)
  a : Option d → ℝ × St d E (κ + 1) κ → H d (E →L[ℂ] E) κ
  e : ℝ × St d E (κ + 1) κ → H d (E →L[ℂ] E) κ

lemma Lev.gt1 (h : Lev d κ) : (Fintype.card d : ℝ) < 2 * (κ + 1) := by linarith [h.gt]
lemma Lev.nn (h : Lev d κ) : 0 ≤ κ := by linarith [h.two_le]

/-- The shift `ν G^{0i}`. -/
noncomputable def Wave.X (h : Lev d κ) (w : Wave d E κ) (i : d) (p : ℝ × H d E (κ + 1)) : H d ℂ (κ + 1) :=
  ml h.alg (w.ν p) (w.G none (some i) p)
/-- `(lapse)² γ^{ij} = ν G^{ij} + X_i X_j`. -/
noncomputable def Wave.g (h : Lev d κ) (w : Wave d E κ) (i j : d) (p : ℝ × H d E (κ + 1)) : H d ℂ (κ + 1) :=
  ml h.alg (w.ν p) (w.G (some i) (some j) p) + ml h.alg (w.X h i p) (w.X h j p)
/-- `ν` times a matrix function. -/
noncomputable def Wave.lo (h : Lev d κ) (w : Wave d E κ) (f : ℝ × St d E (κ + 1) κ → H d (E →L[ℂ] E) κ)
    (p : ℝ × St d E (κ + 1) κ) : H d (E →L[ℂ] E) κ :=
  mul (smulM (E →L[ℂ] E)) (h.pa1 h.nn (by linarith)) (w.ν (p.1, p.2.fst)) (f p)

/-- The system after division by `-G^{00}`. -/
noncomputable def Wave.coef (h : Lev d κ) (w : Wave d E κ) : Coef d E κ where
  g i j t u := w.g h i j (t, u)
  g' i j t u := fderiv ℝ (w.g h i j) (t, u)
  X i t u := w.X h i (t, u)
  X' i t u := fderiv ℝ (w.X h i) (t, u)
  a i t y := w.lo h (w.a (some i)) (t, y)
  b t y := w.lo h (w.a none) (t, y)
  e t y := w.lo h w.e (t, y)

/-- The conditions on the system. All of them are at or near the background `U = 0`. -/
structure Wave.Hyp (h : Lev d κ) (w : Wave d E κ) (T : ℝ) : Prop where
  G_adm : ∀ c c', Adm T (w.G c c')
  ν_adm : Adm T w.ν
  a_adm : ∀ c, Adm T (w.a c)
  e_adm : Adm T w.e
  G_real : ∀ c c', ∀ t ∈ Icc 0 T, ∀ᶠ p in 𝓝 (t, 0), IsReal (w.G c c' p)
  G_symm : ∀ c c', ∀ t ∈ Icc 0 T, ∀ᶠ p in 𝓝 (t, 0), w.G c c' p = w.G c' c p
  /-- `-G^{00} ν = 1`: the slices are space-like. -/
  ν_inv : ∀ t ∈ Icc 0 T, ∀ᶠ p in 𝓝 (t, 0), ∀ x, ev h.gt1 (w.G none none p) x * ev h.gt1 (w.ν p) x = -1
  /-- The spatial metric of the background is positive definite. -/
  ell : ∃ c > 0, ∀ t ∈ Icc 0 T, ∀ (x : UnitAddTorus d) (ξ : d → E),
    c * ∑ i, ‖ξ i‖ ^ 2 ≤ ∑ i, ∑ j, (inner ℂ (ev h.gt1 (w.g h i j (t, 0)) x • ξ j) (ξ i)).re

section
variable {h : Lev d κ} {w : Wave d E κ}

lemma Wave.Hyp.X_adm (hw : w.Hyp h T) (i : d) : Adm T (w.X h i) :=
  hw.ν_adm.bilC (sm (E := ℂ) h.alg) (hw.G_adm _ _)
lemma Wave.Hyp.g_adm (hw : w.Hyp h T) (i j : d) : Adm T (w.g h i j) :=
  (hw.ν_adm.bilC (sm (E := ℂ) h.alg) (hw.G_adm _ _)).add ((hw.X_adm i).bilC (sm (E := ℂ) h.alg) (hw.X_adm j))
lemma Wave.Hyp.lo_adm (hw : w.Hyp h T) {f : ℝ × St d E (κ + 1) κ → H d (E →L[ℂ] E) κ} (hf : Adm T f) :
    Adm T (w.lo h f) :=
  (hw.ν_adm.pull (WithLp.fstL 2 ℝ (H d E (κ + 1)) (H d E κ))).bilC (mul _ _) hf

lemma ev_ml (h : Lev d κ) (f g : H d ℂ (κ + 1)) (x : UnitAddTorus d) :
    ev h.gt1 (ml h.alg f g) x = ev h.gt1 f x * ev h.gt1 g x := ev_sm h.gt1 h.gt1 h.alg f g x

lemma isReal_ml (h : Lev d κ) {f g : H d ℂ (κ + 1)} (hf : IsReal f) (hg : IsReal g) : IsReal (ml h.alg f g) :=
  isReal_of_ev h.gt1 fun x => by rw [ev_ml h, map_mul, conj_ev h.gt1 hf, conj_ev h.gt1 hg]

omit [DecidableEq d] in
/-- The form on `L²` changes by at most `n C δ` if the coefficients change by at most `δ`. -/
lemma form_perturb (h0 : PA d (κ + 1) 0 0) {δ : ℝ} (hδ : 0 ≤ δ) {f : d → d → H d ℂ (κ + 1)}
    (hf : ∀ i j, ‖f i j‖ ≤ δ) (q : d → H d E 0) :
    -(Fintype.card d * (PC d (κ + 1) 0 0 * δ) * ∑ i, ‖q i‖ ^ 2)
      ≤ ∑ i, ∑ j, (inner ℂ (sm h0 (f i j) (q j)) (q i)).re := by
  have hP := PC_nonneg (d := d) (s₁ := κ + 1) (s₂ := 0) (s₀ := 0)
  have h1 : ∀ i j, -(PC d (κ + 1) 0 0 * δ * ((‖q j‖ ^ 2 + ‖q i‖ ^ 2) / 2))
      ≤ (inner ℂ (sm h0 (f i j) (q j)) (q i)).re := fun i j => by
    refine neg_le_of_abs_le ((Complex.abs_re_le_norm _).trans ((norm_inner_le_norm _ _).trans ?_))
    have h2 : ‖sm h0 (f i j) (q j)‖ ≤ PC d (κ + 1) 0 0 * δ * ‖q j‖ :=
      (norm_sm_le h0 _ _).trans (by gcongr; exact hf i j)
    calc _ ≤ PC d (κ + 1) 0 0 * δ * ‖q j‖ * ‖q i‖ := by gcongr
      _ = PC d (κ + 1) 0 0 * δ * (‖q j‖ * ‖q i‖) := by ring
      _ ≤ _ := by gcongr; nlinarith [sq_nonneg (‖q j‖ - ‖q i‖)]
  refine le_trans (le_of_eq ?_) (Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => h1 i j)
  simp only [Finset.sum_neg_distrib, ← Finset.mul_sum, ← Finset.sum_div, Finset.sum_add_distrib,
    Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  ring

/-- **`Coef.Hyp` holds for quasilinear wave systems in wave-coordinate form**, on a small ball. -/
theorem Wave.Hyp.coefHyp (hw : w.Hyp h T) (hT : 0 ≤ T) :
    ∃ M ≥ 0, ∃ c₀ > 0, ∀ᶠ ε in 𝓝[>] (0 : ℝ), (w.coef h).Hyp h T M c₀ ε := by
  obtain ⟨M₁, hM₁, e₁⟩ := Adm.unif_fin (f := fun p : d × d => w.g h p.1 p.2) fun p => hw.g_adm p.1 p.2
  obtain ⟨M₂, hM₂, e₂⟩ := Adm.unif_fin (f := w.X h) hw.X_adm
  obtain ⟨M₃, hM₃, e₃⟩ := Adm.unif_fin (f := fun c => w.lo h (w.a c)) fun c => hw.lo_adm (hw.a_adm c)
  obtain ⟨M₄, hM₄, e₄⟩ := Adm.unif_fin (ι := Unit) (f := fun _ => w.lo h w.e) fun _ => hw.lo_adm hw.e_adm
  obtain ⟨c, hc, hell⟩ := hw.ell
  have h0 : PA d (κ + 1) 0 0 := h.pa1 le_rfl (by linarith [h.two_le])
  have hP := PC_nonneg (d := d) (s₁ := κ + 1) (s₂ := 0) (s₀ := 0)
  set K := Fintype.card d * (PC d (κ + 1) 0 0 * M₁) with hK
  have hK0 : 0 ≤ K := by positivity
  set M := M₁ + M₂ + M₃ + M₄ with hM
  have l₁ : M₁ ≤ M := by linarith
  have l₂ : M₂ ≤ M := by linarith
  have l₃ : M₃ ≤ M := by linarith
  have l₄ : M₄ ≤ M := by linarith
  refine ⟨M, by positivity, c / 2, by positivity, ?_⟩
  filter_upwards [e₁, e₂, e₃, e₄, self_mem_nhdsWithin, eventually_le (show 0 < c / 2 / (K + 1) by positivity),
    unif_small' fun t ht => eventually_all.2 fun c => eventually_all.2 fun c' => hw.G_real c c' t ht,
    unif_small' fun t ht => eventually_all.2 fun c => eventually_all.2 fun c' => hw.G_symm c c' t ht,
    unif_small' hw.ν_inv] with ε e₁ e₂ e₃ e₄ hε hεc hr hs hν
  have hε : 0 < ε := hε
  have hKε : K * ε ≤ c / 2 := by
    rw [le_div_iff₀ (by positivity)] at hεc; nlinarith
  have νr : ∀ t ∈ Icc 0 T, ∀ u, ‖u‖ ≤ ε → IsReal (w.ν (t, u)) := fun t ht u hu =>
    isReal_of_ev h.gt1 fun x => by
      have a1 := hν t ht u hu x
      have a2 := congrArg conj a1
      rw [map_mul, conj_ev h.gt1 (hr t ht u hu none none), map_neg, map_one, ← a1] at a2
      exact mul_left_cancel₀ (fun h0 => by rw [h0, zero_mul] at a1; norm_num at a1) a2
  have Xr : ∀ i, ∀ t ∈ Icc 0 T, ∀ u, ‖u‖ ≤ ε → IsReal (w.X h i (t, u)) := fun i t ht u hu =>
    isReal_ml h (νr t ht u hu) (hr t ht u hu _ _)
  have bA : ∀ {f : ℝ × St d E (κ + 1) κ → H d (E →L[ℂ] E) κ} {N : ℝ}, N ≤ M → 0 ≤ N →
      (∀ t ∈ Icc 0 T, ∀ u, ‖u‖ ≤ ε → ‖f (t, u)‖ ≤ N ∧ HasFDerivAt f (fderiv ℝ f (t, u)) (t, u) ∧
        ‖fderiv ℝ f (t, u)‖ ≤ N) → ∀ t ∈ Icc 0 T, ∀ y y', ‖y‖ ≤ ε → ‖y'‖ ≤ ε →
        ‖f (t, y) - f (t, y')‖ ≤ M * ‖y - y'‖ := fun hN hN0 hf t ht y y' hy hy' =>
    (lip_of_fderiv hN0 (fun u hu => (hf t ht u hu).2) hy hy').trans (by gcongr)
  exact
    { T_nonneg := hT, M_nonneg := by positivity, c₀_pos := by positivity, ε_pos := hε
      g_real := fun i j t ht u hu n => by
        have a1 := isReal_ml h (νr t ht u hu) (hr t ht u hu (some i) (some j)) n
        have a2 := isReal_ml h (Xr i t ht u hu) (Xr j t ht u hu) n
        show H.coef (w.g h i j (t, u)) (-n) = conj (H.coef (w.g h i j (t, u)) n)
        rw [Wave.g, coef_add, coef_add, a1, a2, map_add]
      g_symm := fun i j t ht u hu => by
        show w.g h i j (t, u) = w.g h j i (t, u)
        rw [Wave.g, Wave.g, hs t ht u hu (some i) (some j), ml_comm h.alg (w.X h i (t, u))]
      g_bd := fun i j t ht u hu => (e₁ (i, j) t ht u hu).1.trans l₁
      g_deriv := fun i j t ht u hu => ⟨(e₁ (i, j) t ht u hu).2.1.hasFDerivWithinAt,
        (e₁ (i, j) t ht u hu).2.2.trans l₁⟩
      g_coer := fun t ht u hu q => by
        have a1 := coercive_of_pointwise h.gt1 h0 (hell t ht) q
        have a2 := form_perturb (E := E) (f := fun i j => w.g h i j (t, u) - w.g h i j (t, 0)) h0
          (show 0 ≤ M₁ * ε by positivity) (fun i j => by
            refine (lip_of_fderiv hM₁ (fun u hu => (e₁ (i, j) t ht u hu).2) hu
              (by rw [norm_zero]; exact hε.le)).trans ?_
            rw [sub_zero]; gcongr) q
        have a3 : ∑ i, ∑ j, (inner ℂ (sm h0 (w.g h i j (t, u)) (q j)) (q i)).re
            = ∑ i, ∑ j, (inner ℂ (sm h0 (w.g h i j (t, 0)) (q j)) (q i)).re
              + ∑ i, ∑ j, (inner ℂ (sm h0 (w.g h i j (t, u) - w.g h i j (t, 0)) (q j)) (q i)).re := by
          simp only [← Finset.sum_add_distrib, ← Complex.add_re, ← inner_add_left, map_sub,
            _root_.sub_apply, add_sub_cancel]
        have a4 : 0 ≤ ∑ i, ‖q i‖ ^ 2 := by positivity
        have a5 : Fintype.card d * (PC d (κ + 1) 0 0 * (M₁ * ε)) = K * ε := by rw [hK]; ring
        rw [a5] at a2
        show c / 2 * _ ≤ ∑ i, ∑ j, (inner ℂ (sm h0 (w.g h i j (t, u)) (q j)) (q i)).re
        rw [a3]
        nlinarith [mul_le_mul_of_nonneg_right hKε a4]
      X_real := Xr
      X_bd := fun i t ht u hu => (e₂ i t ht u hu).1.trans l₂
      X_deriv := fun i t ht u hu => ⟨(e₂ i t ht u hu).2.1.hasFDerivWithinAt, (e₂ i t ht u hu).2.2.trans l₂⟩
      a_bd := fun i t ht y hy => (e₃ (some i) t ht y hy).1.trans l₃
      a_lip := fun i => bA l₃ hM₃ (e₃ (some i))
      b_bd := fun t ht y hy => (e₃ none t ht y hy).1.trans l₃
      b_lip := bA l₃ hM₃ (e₃ none)
      e_bd := fun t ht y hy => (e₄ () t ht y hy).1.trans l₄
      e_lip := bA l₄ hM₄ (e₄ ()) }

/-- `∂_c w` for a state `w = (U, ∂_tU)`. -/
noncomputable def St.d1 {a b : ℝ} (hab : b + 1 ≤ a) (c : Option d) : St d E a b →L[ℂ] H d E b :=
  c.elim (WithLp.sndL 2 ℂ (H d E a) (H d E b)) fun i => (D i hab).comp (WithLp.fstL 2 ℂ (H d E a) (H d E b))

/-- **`Coef.op` is the original system.** `z = ∂_t²U` solves `z = op(t,y) U` if and only if
`∑ G^{cd} ∂_c∂_dU + ∑ a_c ∂_cU + e U = 0`, with coefficients at `(t, y)`. -/
theorem Wave.op_eq (w : Wave d E κ) (t : ℝ) (y : St d E (κ + 1) κ) (W : St d E (κ + 2) (κ + 1)) (z : H d E κ)
    (hs : ∀ i, w.G none (some i) (t, y.fst) = w.G (some i) none (t, y.fst))
    (hν : ∀ x, ev h.gt1 (w.G none none (t, y.fst)) x * ev h.gt1 (w.ν (t, y.fst)) x = -1) :
    z = (w.coef h).op h t y W ↔ ∀ x,
      ev h.gt1 (w.G none none (t, y.fst)) x • ev h.gt z x
      + ∑ i, ev h.gt1 (w.G none (some i) (t, y.fst)) x • ev h.gt (D i le_rfl W.snd) x
      + ∑ i, ev h.gt1 (w.G (some i) none (t, y.fst)) x • ev h.gt (D i le_rfl W.snd) x
      + ∑ i, ∑ j, ev h.gt1 (w.G (some i) (some j) (t, y.fst)) x •
          ev h.gt (D i le_rfl (D j (by linarith) W.fst : H d E (κ + 1))) x
      + ∑ i, ev h.gt (w.a (some i) (t, y)) x (ev h.gt (D i (by linarith) W.fst) x)
      + ev h.gt (w.a none (t, y)) x (ev h.gt (emb (by linarith) W.snd) x)
      + ev h.gt (w.e (t, y)) x (ev h.gt (emb (by linarith) W.fst) x) = 0 := by
  have key : ∀ x, ev h.gt ((w.coef h).op h t y W) x = ev h.gt1 (w.ν (t, y.fst)) x •
      (∑ i, ev h.gt1 (w.G none (some i) (t, y.fst)) x • ev h.gt (D i le_rfl W.snd) x
      + ∑ i, ev h.gt1 (w.G (some i) none (t, y.fst)) x • ev h.gt (D i le_rfl W.snd) x
      + ∑ i, ∑ j, ev h.gt1 (w.G (some i) (some j) (t, y.fst)) x •
          ev h.gt (D i le_rfl (D j (by linarith) W.fst : H d E (κ + 1))) x
      + ∑ i, ev h.gt (w.a (some i) (t, y)) x (ev h.gt (D i (by linarith) W.fst) x)
      + ev h.gt (w.a none (t, y)) x (ev h.gt (emb (by linarith) W.snd) x)
      + ev h.gt (w.e (t, y)) x (ev h.gt (emb (by linarith) W.fst) x)) := fun x => by
    have lo : ∀ (f : ℝ × St d E (κ + 1) κ → H d (E →L[ℂ] E) κ) (v : H d E κ),
        ev h.gt (mul (matM E) (h.pa h.nn le_rfl) (w.lo h f (t, y)) v) x
          = ev h.gt1 (w.ν (t, y.fst)) x • (ev h.gt (f (t, y)) x (ev h.gt v x)) := fun f v => by
      rw [ev_mul _ _ h.gt h.gt h.gt, Wave.lo, ev_mul _ _ h.gt1 h.gt h.gt]; rfl
    show ev h.gt (top h _ _ W + low h _ _ _ W) x = _
    rw [top, low]
    simp only [map_add, map_sum, ContinuousMap.add_apply, ContinuousMap.sum_apply, Wave.coef, lo,
      ev_sm h.gt h.gt1, map_sub, ContinuousMap.sub_apply, Wave.g, ev_ml h, Wave.X, ← hs, smul_add, Finset.smul_sum,
      add_sub_cancel_right, add_smul, Finset.sum_add_distrib, mul_smul]
    abel
  constructor
  · rintro rfl x
    rw [key, smul_smul, hν]
    module
  · intro H
    refine ev_inj h.gt fun x => ?_
    rw [key]
    have := H x
    set a := ev h.gt1 (w.G none none (t, y.fst)) x
    set n := ev h.gt1 (w.ν (t, y.fst)) x
    rw [add_assoc, add_assoc, add_assoc, add_assoc, add_assoc, add_eq_zero_iff_neg_eq] at this
    simp only [add_assoc]
    rw [← this, smul_neg, smul_smul, mul_comm, hν, neg_one_smul, neg_neg]

end
end Sobolev

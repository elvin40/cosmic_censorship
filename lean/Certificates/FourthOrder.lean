import Certificates.ByParts
import Certificates.OneField

/-! # From one cone to the fourth-order functional `W₄` (W4_PROOF.md Sections 2.4, 3.3 and 5)

`g` is the function of W4_PROOF.md (2.4) in the variable `x = 1/(1−v) ∈ [1,∞)`.
The cone `a` carries the profile `t ↦ g(a+t)`. -/

open MeasureTheory Set Filter Topology intervalIntegral

namespace Certificates

/-- The class of functions `g`; it contains the functions that come from `C¹` data `h`. -/
structure Admissible (g : ℝ → ℝ) (C : ℝ) : Prop where
  cont : Continuous g
  bound : ∀ x, 1 ≤ x → |g x| ≤ C / x ^ 2

/-- The profile on the cone `a`. -/
def cone (g : ℝ → ℝ) (a t : ℝ) : ℝ := g (a + t)

/-- `K₂ = ∫₁^∞ E(a) da`, with `E(a) = ∫_a^∞ g²`. -/
noncomputable def K₂ (g : ℝ → ℝ) : ℝ := ∫ a in Ioi (1 : ℝ), E (cone g a)

/-- `∫₁^∞ E(a)² da`. -/
noncomputable def EE (g : ℝ → ℝ) : ℝ := ∫ a in Ioi (1 : ℝ), E (cone g a) ^ 2

/-- The fourth-order functional, W4_PROOF.md (2.6). -/
noncomputable def W₄ (g : ℝ → ℝ) : ℝ :=
  (∫ a in Ioi (1 : ℝ), ∫ d in Ioi (0 : ℝ), source (cone g a) a d) - K₂ g ^ 2 / 2

/-! ## A uniform bound for the rate -/

theorem rate_bound (C μ a : ℝ) : ∃ k, 0 ≤ k ∧ ∀ γ, Profile γ C → ∀ d, 0 < d →
    |rate γ μ a d| ≤ k * (1 / (1 + d) ^ 2) := by
  obtain ⟨k, hk0, hk⟩ := box_bound (Ψ := rateNear μ a) (by unfold rateNear; fun_prop) (1 + C + C ^ 2)
  obtain ⟨k', hk0', hk'⟩ := box_bound (Ψ := rateFar μ a) (by unfold rateFar; fun_prop) (1 + C + C ^ 2)
  refine ⟨4 * k + 4 * k', by positivity, fun γ h d hd => ?_⟩
  have hn := hd.ne'
  have hC := h.C_nonneg
  have hC2 := sq_nonneg C
  rw [mul_one_div, le_div_iff₀ (by positivity)]
  rcases le_total d 1 with h1 | h1
  · obtain ⟨a1, a2, a3, a4, a5, a6⟩ := h.near hd
    have a7 := h.tail_abs hd
    have a8 : |d| ≤ 1 := by rwa [abs_of_pos hd]
    have := hk ![d, J γ d / d, B γ d / d ^ 2, P γ d / d, tail γ d, N γ d / d ^ 3, S₀ γ d / d ^ 3,
      S₁ γ d / d ^ 2] (fun i => by
        fin_cases i
        · exact a8.trans (by linarith)
        · exact a1.trans (by linarith)
        · exact a2.trans (by linarith)
        · exact a3.trans (by linarith)
        · exact a7.trans (by linarith)
        · exact a4.trans (by linarith)
        · exact a5.trans (by linarith)
        · exact a6.trans (by linarith))
    have e : rate γ μ a d = rateNear μ a ![d, J γ d / d, B γ d / d ^ 2, P γ d / d, tail γ d,
        N γ d / d ^ 3, S₀ γ d / d ^ 3, S₁ γ d / d ^ 2] := by
      simp only [rateNear, rate, Matrix.cons_val]; field_simp; ring
    rw [← e] at this
    calc |rate γ μ a d| * (1 + d) ^ 2 ≤ k * (1 + 1) ^ 2 := by gcongr
      _ ≤ _ := by linarith
  · obtain ⟨a1, a2, a3⟩ := h.far hd
    have a4 := h.tail_sq hd
    have a5 := h.J_le hd.le
    have a6 := h.S₀_le hd.le
    have a7 := h.S₁_le hd.le
    have a8 : |d⁻¹| ≤ 1 := by rw [abs_of_pos (by positivity)]; exact inv_le_one_of_one_le₀ h1
    have := hk' ![d⁻¹, J γ d, B γ d / d, P γ d, d ^ 2 * tail γ d, N γ d / d, S₀ γ d, S₁ γ d]
      (fun i => by
        fin_cases i
        · exact a8.trans (by linarith)
        · exact a5.trans (by linarith)
        · exact a1.trans (by linarith)
        · exact a2.trans (by linarith)
        · exact a4.trans (by linarith)
        · exact a3.trans (by linarith)
        · exact a6.trans (by linarith)
        · exact a7.trans (by linarith))
    have e : d ^ 2 * rate γ μ a d = rateFar μ a ![d⁻¹, J γ d, B γ d / d, P γ d, d ^ 2 * tail γ d,
        N γ d / d, S₀ γ d, S₁ γ d] := by
      simp only [rateFar, rate, Matrix.cons_val]; field_simp
    rw [← e, abs_mul, abs_of_pos (by positivity : 0 < d ^ 2)] at this
    calc |rate γ μ a d| * (1 + d) ^ 2 ≤ |rate γ μ a d| * (d + d) ^ 2 := by gcongr
      _ = 4 * (d ^ 2 * |rate γ μ a d|) := by ring
      _ ≤ _ := by linarith

/-! ## Scaling: the cone `a` is a rescaled cone with vertex `1` -/

/-- The rescaled profile. -/
def scaled (g : ℝ → ℝ) (a s : ℝ) : ℝ := a ^ 2 * g (a + a * s)

section scaling
variable {γ η : ℝ → ℝ} {a c : ℝ} (ha : 0 < a) (e : ∀ s, γ (a * s) = c * η s)
include ha e

omit ha e in
theorem scale_int {f φ : ℝ → ℝ} {k : ℝ} (hf : ∀ s, f (a * s) = k * φ s) (s : ℝ) :
    ∫ t in (0 : ℝ)..a * s, f t = k * a * ∫ t in (0 : ℝ)..s, φ t := by
  have := intervalIntegral.smul_integral_comp_mul_left (a := 0) (b := s) f a
  rw [mul_zero] at this
  rw [← this]
  simp only [hf, intervalIntegral.integral_const_mul, smul_eq_mul]; ring

omit e in
theorem scale_Ioi {f φ : ℝ → ℝ} {k : ℝ} (hf : ∀ s, 0 < s → f (a * s) = k * φ s) :
    ∫ t in Ioi (0 : ℝ), f t = k * a * ∫ t in Ioi (0 : ℝ), φ t := by
  have := integral_comp_mul_left_Ioi f 0 ha
  rw [mul_zero, setIntegral_congr_fun measurableSet_Ioi (fun s (hs : 0 < s) => hf s hs),
    MeasureTheory.integral_const_mul, smul_eq_mul] at this
  field_simp at this ⊢
  linarith

theorem rate_scale (μ : ℝ) {s : ℝ} (hs : 0 < s) :
    rate γ μ a (a * s) = c ^ 4 * a ^ 2 * rate η μ 1 s := by
  have hJ : ∀ s, J γ (a * s) = c * a * J η s := scale_int e
  have hB : B γ (a * s) = c * a * a * B η s := scale_int hJ s
  have hN : N γ (a * s) = (c * a) ^ 2 * a * N η s :=
    scale_int (fun s => by rw [hJ, mul_pow]) s
  have h0 : S₀ γ (a * s) = a ^ 2 * c ^ 2 * a * S₀ η s :=
    scale_int (fun s => by rw [e]; ring) s
  have h1 : S₁ γ (a * s) = a * c ^ 2 * a * S₁ η s :=
    scale_int (fun s => by rw [e]; ring) s
  have hG : G γ (a * s) = c ^ 2 * a * G η s := scale_int (fun s => by rw [e]; ring) s
  have hE : E γ = c ^ 2 * a * E η := scale_Ioi ha (fun s _ => by rw [e]; ring)
  have hn := ha.ne'
  have hn' := hs.ne'
  unfold rate tail P
  rw [hJ, hB, hN, h0, h1, hG, hE]
  field_simp

theorem Phi_scale (μ : ℝ) : Phi γ μ a = c ^ 4 * a ^ 3 * Phi η μ 1 := by
  have hE : E γ = c ^ 2 * a * E η := scale_Ioi ha (fun s _ => by rw [e]; ring)
  have hr := scale_Ioi ha (f := rate γ μ a) (φ := rate η μ 1) fun s hs => rate_scale ha e μ hs
  unfold Phi
  rw [hE, hr]; ring

end scaling

variable {g : ℝ → ℝ} {C : ℝ}

theorem Admissible.C_nonneg (h : Admissible g C) : 0 ≤ C := by
  simpa using (abs_nonneg _).trans (h.bound 1 le_rfl)

theorem Admissible.profile (h : Admissible g C) {a : ℝ} (ha : 1 ≤ a) : Profile (cone g a) C where
  cont := h.cont.comp (continuous_const.add continuous_id)
  bound t ht := (h.bound (a + t) (by linarith)).trans (by
    have := h.C_nonneg; gcongr)

theorem Admissible.scaled (h : Admissible g C) {a : ℝ} (ha : 1 ≤ a) : Profile (scaled g a) C where
  cont := continuous_const.mul (h.cont.comp (by fun_prop))
  bound t ht := by
    have hp : 0 < a := by linarith
    have := h.bound (a + a * t) (by nlinarith)
    unfold Certificates.scaled
    rw [abs_mul, abs_of_nonneg (sq_nonneg a)]
    calc _ ≤ a ^ 2 * (C / (a + a * t) ^ 2) := by gcongr
      _ = _ := by rw [show a + a * t = a * (1 + t) by ring]; field_simp

theorem scaled_cont (h : Admissible g C) : Continuous (fun p : ℝ × ℝ => scaled g p.1 p.2) := by
  unfold scaled; exact (continuous_fst.pow 2).mul (h.cont.comp (by fun_prop))

/-- For each `d > 0`, the scaled rate depends continuously on the cone. -/
theorem rate_cont (h : Admissible g C) (μ : ℝ) {d : ℝ} (hd : 0 < d) :
    ContinuousOn (fun a => rate (scaled g a) μ 1 d) (Ioi 1) := by
  have prim : ∀ {f : ℝ → ℝ → ℝ}, Continuous (fun p : ℝ × ℝ => f p.1 p.2) →
      Continuous fun p : ℝ × ℝ => ∫ t in (0 : ℝ)..p.2, f p.1 t := fun hf =>
    continuous_parametric_primitive_of_continuous hf
  have at' : ∀ {f : ℝ × ℝ → ℝ}, Continuous f → ContinuousOn (fun a => f (a, d)) (Ioi 1) := fun hf =>
    (hf.comp (by fun_prop : Continuous fun a : ℝ => (a, d))).continuousOn
  have s := scaled_cont h
  have cJ : Continuous fun p : ℝ × ℝ => J (scaled g p.1) p.2 := prim s
  have j := at' cJ
  have b := at' (prim (f := fun a d => J (scaled g a) d) cJ)
  have n := at' (prim (f := fun a d => J (scaled g a) d ^ 2) (cJ.pow 2))
  have s0 := at' (prim (f := fun a d => d ^ 2 * scaled g a d ^ 2) ((continuous_snd.pow 2).mul (s.pow 2)))
  have s1 := at' (prim (f := fun a d => d * scaled g a d ^ 2) (continuous_snd.mul (s.pow 2)))
  have g' := at' (prim (f := fun a d => scaled g a d ^ 2) (s.pow 2))
  have cE : ContinuousOn (fun a => E (scaled g a)) (Ioi 1) := by
    refine continuousOn_of_dominated (bound := fun t => C ^ 2 * (1 / (1 + t) ^ 2)) ?_ ?_
      (weight_integrable.const_mul _) ?_
    · intro a ha
      exact ((h.scaled (le_of_lt ha)).cont.pow 2).aestronglyMeasurable
    · intro a ha
      exact (ae_restrict_iff' measurableSet_Ioi).2 (Eventually.of_forall fun t ht =>
        (h.scaled (le_of_lt ha)).dom0 (le_of_lt ht))
    · exact Eventually.of_forall fun t =>
        ((s.pow 2).comp (by fun_prop : Continuous fun a : ℝ => (a, t))).continuousOn
  have hd1 := hd.ne'
  have c : ∀ x : ℝ, ContinuousOn (fun _ : ℝ => x) (Ioi 1) := fun _ => continuousOn_const
  have q := (j.fun_pow 2).div_const d
  have p := g'.fun_sub q
  have t := cE.fun_sub g'
  have l := t.fun_add q
  exact ((((((p.fun_mul (s0.fun_add ((c (2 * 1)).fun_mul s1))).div_const (d ^ 2)).fun_add
    (l.fun_mul (n.div_const (d ^ 2)))).fun_sub ((l.fun_pow 2).div_const 2)).fun_add
    ((c (3 / 2 - μ)).fun_mul (t.fun_pow 2))).fun_sub
    (((((c (2 * 1)).fun_mul p).fun_mul j).fun_mul b).div_const (d ^ 3))).fun_add
    (((c (1 ^ 2)).fun_mul (p.fun_pow 2)).div_const (d ^ 2))

/-- `Φ_μ` is integrable over the cones. -/
theorem Phi_integrable (h : Admissible g C) (μ : ℝ) :
    IntegrableOn (fun a => Phi (cone g a) μ a) (Ioi 1) := by
  obtain ⟨k, hk0, hk⟩ := rate_bound C μ 1
  have cr : ContinuousOn (fun a => ∫ d in Ioi (0 : ℝ), rate (scaled g a) μ 1 d) (Ioi 1) := by
    refine continuousOn_of_dominated (bound := fun t => k * (1 / (1 + t) ^ 2)) ?_ ?_
      (weight_integrable.const_mul _) ?_
    · intro a ha
      exact ((h.scaled (le_of_lt ha)).rate_continuousOn μ 1).aestronglyMeasurable measurableSet_Ioi
    · intro a ha
      exact (ae_restrict_iff' measurableSet_Ioi).2 (Eventually.of_forall fun t ht =>
        hk _ (h.scaled (le_of_lt ha)) t ht)
    · exact (ae_restrict_iff' measurableSet_Ioi).2 (Eventually.of_forall fun t ht => rate_cont h μ ht)
  have br : ∀ a, 1 < a → |∫ d in Ioi (0 : ℝ), rate (scaled g a) μ 1 d| ≤ k := fun a ha => by
    have hp := h.scaled ha.le
    refine (MeasureTheory.abs_integral_le_integral_abs).trans ((setIntegral_mono_on (hp.rate_integrable μ 1).abs
      (weight_integrable.const_mul k) measurableSet_Ioi fun t ht => hk _ hp t ht).trans_eq ?_)
    rw [MeasureTheory.integral_const_mul, weight_integral, mul_one]
  have key : ∀ a, 1 < a → Phi (cone g a) μ a
      = μ * a * E (cone g a) ^ 2 + a⁻¹ ^ 5 * ∫ d in Ioi (0 : ℝ), rate (scaled g a) μ 1 d := fun a ha => by
    have hp : 0 < a := by linarith
    have e : ∀ s, cone g a (a * s) = (a ^ 2)⁻¹ * scaled g a s := fun s => by
      unfold cone scaled; field_simp
    unfold Phi
    rw [scale_Ioi hp (f := rate (cone g a) μ a) (φ := rate (scaled g a) μ 1)
      fun s hs => rate_scale hp e μ hs]
    field_simp
  have cE : ContinuousOn (fun a => E (cone g a)) (Ioi 1) := by
    refine continuousOn_of_dominated (bound := fun t => C ^ 2 * (1 / (1 + t) ^ 2)) ?_ ?_
      (weight_integrable.const_mul _) ?_
    · intro a ha
      exact ((h.profile (le_of_lt ha)).cont.pow 2).aestronglyMeasurable
    · intro a ha
      exact (ae_restrict_iff' measurableSet_Ioi).2 (Eventually.of_forall fun t ht =>
        (h.profile (le_of_lt ha)).dom0 (le_of_lt ht))
    · exact Eventually.of_forall fun t =>
        ((h.cont.comp (by fun_prop : Continuous fun a : ℝ => a + t)).pow 2).continuousOn
  have bE : ∀ a, 1 < a → |E (cone g a)| ≤ C ^ 2 * a⁻¹ ^ 3 := fun a ha => by
    have hp : 0 < a := by linarith
    have e : ∀ s, 0 < s → cone g a (a * s) ^ 2 = (a ^ 4)⁻¹ * scaled g a s ^ 2 := fun s _ => by
      unfold cone scaled; field_simp
    have := scale_Ioi hp (f := fun t => cone g a t ^ 2) (φ := fun t => scaled g a t ^ 2) e
    rw [abs_of_nonneg E_nonneg]
    calc E (cone g a) = (a ^ 4)⁻¹ * a * E (scaled g a) := this
      _ = a⁻¹ ^ 3 * E (scaled g a) := by field_simp
      _ ≤ a⁻¹ ^ 3 * C ^ 2 := by gcongr; exact (h.scaled ha.le).E_le
      _ = _ := by ring
  have hc : ContinuousOn (fun a => μ * a * E (cone g a) ^ 2
      + a⁻¹ ^ 5 * ∫ d in Ioi (0 : ℝ), rate (scaled g a) μ 1 d) (Ioi 1) :=
    ((continuousOn_const.mul continuousOn_id).mul (cE.pow 2)).add
      (((continuousOn_id.inv₀ fun a (ha : (1 : ℝ) < a) => (ne_of_gt (lt_trans one_pos ha) : a ≠ (0 : ℝ))).pow 5).mul cr)
  have hw : IntegrableOn (fun d : ℝ => (|μ| * (C ^ 2) ^ 2 + k) * d ^ (-2 : ℝ)) (Ioi 1) :=
    (integrableOn_Ioi_rpow_of_lt (by norm_num) zero_lt_one).const_mul _
  refine IntegrableOn.congr_fun ?_ (fun a ha => (key a ha).symm) measurableSet_Ioi
  refine hw.mono' (hc.aestronglyMeasurable measurableSet_Ioi)
    ((ae_restrict_iff' measurableSet_Ioi).2 (Eventually.of_forall fun a (ha : 1 < a) => ?_))
  have hp : 0 < a := by linarith
  have hi : a⁻¹ ≤ 1 := inv_le_one_of_one_le₀ ha.le
  have hi0 : 0 < a⁻¹ := by positivity
  rw [Real.rpow_neg hp.le, show a ^ (2 : ℝ) = a ^ 2 by norm_cast, Real.norm_eq_abs]
  have t1 : |μ * a * E (cone g a) ^ 2| ≤ |μ| * (C ^ 2) ^ 2 * (a ^ 2)⁻¹ := by
    rw [abs_mul, abs_mul, abs_pow, abs_of_pos hp]
    calc |μ| * a * |E (cone g a)| ^ 2 ≤ |μ| * a * (C ^ 2 * a⁻¹ ^ 3) ^ 2 := by
          have := bE a ha; gcongr
      _ = |μ| * (C ^ 2) ^ 2 * (a⁻¹ ^ 3 * (a ^ 2)⁻¹) := by field_simp
      _ ≤ |μ| * (C ^ 2) ^ 2 * (1 * (a ^ 2)⁻¹) := by
          gcongr; exact pow_le_one₀ hi0.le hi
      _ = _ := by ring
  have t2 : |a⁻¹ ^ 5 * ∫ d in Ioi (0 : ℝ), rate (scaled g a) μ 1 d| ≤ k * (a ^ 2)⁻¹ := by
    rw [abs_mul, abs_of_pos (by positivity : 0 < a⁻¹ ^ 5)]
    calc _ ≤ a⁻¹ ^ 5 * k := by have := br a ha; gcongr
      _ = a⁻¹ ^ 3 * ((a ^ 2)⁻¹ * k) := by field_simp
      _ ≤ 1 * ((a ^ 2)⁻¹ * k) := by gcongr; exact pow_le_one₀ hi0.le hi
      _ = _ := by ring
  exact (abs_add_le _ _).trans (by linarith)

/-! ## Sums over the cones -/

/-- Shift of variables. -/
theorem shift_Ioi (f : ℝ → ℝ) (c d : ℝ) : ∫ t in Ioi d, f (c + t) = ∫ x in Ioi (c + d), f x := by
  have := (measurePreserving_add_left volume c).setIntegral_preimage_emb
    (measurableEmbedding_addLeft c) f (Ioi (c + d))
  simpa using this

theorem shift_integrable {f : ℝ → ℝ} (h : IntegrableOn f (Ioi 1)) :
    IntegrableOn (fun d => f (1 + d)) (Ioi 0) := by
  have := ((measurePreserving_add_left volume (1 : ℝ)).integrableOn_comp_preimage
    (measurableEmbedding_addLeft 1) (f := f) (s := Ioi 1)).2 h
  simpa [Function.comp_def] using this

theorem unshift_integrable {f : ℝ → ℝ} (h : IntegrableOn (fun d => f (1 + d)) (Ioi 0)) :
    IntegrableOn f (Ioi 1) := by
  refine ((measurePreserving_add_left volume (1 : ℝ)).integrableOn_comp_preimage
    (measurableEmbedding_addLeft 1) (f := f) (s := Ioi 1)).1 ?_
  simpa [Function.comp_def] using h

/-- `E` on the cone `1 + d` is the tail on the cone `1`. -/
theorem E_cone (h : Admissible g C) {d : ℝ} (hd : 0 ≤ d) : E (cone g (1 + d)) = tail (cone g 1) d := by
  rw [(h.profile le_rfl).tail_eq hd]
  unfold E cone
  rw [shift_Ioi (fun x => g x ^ 2) 1 d, shift_Ioi (fun x => g x ^ 2) (1 + d) 0, add_zero]

/-- The energy of the later cones is itself a profile. -/
theorem tail_profile {γ : ℝ → ℝ} (h : Profile γ C) : Profile (fun d => tail γ (max d 0)) (4 * C ^ 2) where
  cont := h.tail_continuousOn.comp (continuous_id.max continuous_const)
  bound t ht := by
    rw [max_eq_left ht, le_div_iff₀ (by positivity)]
    rcases ht.eq_or_lt with rfl | ht
    · have : tail γ 0 = E γ := by simp [tail, G]
      rw [this, abs_of_nonneg E_nonneg]; have := h.E_le; have := sq_nonneg C; linarith
    · have a1 := h.tail_abs ht
      have a2 := h.tail_sq ht
      rw [abs_mul, abs_of_nonneg (sq_nonneg t)] at a2
      nlinarith [abs_nonneg (tail γ t), mul_nonneg (abs_nonneg (tail γ t)) (sq_nonneg (t - 1))]

/-- `∫ f(d) (∫_d^∞ f) dd = (∫ f)²/2`. -/
theorem square_of_tail {f : ℝ → ℝ} {k : ℝ} (hf : Profile f k) :
    IntegrableOn (fun d => f d * ∫ t in Ioi d, f t) (Ioi 0) ∧
    ∫ d in Ioi (0 : ℝ), f d * ∫ t in Ioi d, f t = (∫ t in Ioi (0 : ℝ), f t) ^ 2 / 2 := by
  have hi : IntegrableOn f (Ioi 0) := dom_integrable hf.cont fun t ht => by
    simpa [div_eq_mul_inv] using hf.bound t ht
  set F := ∫ t in Ioi (0 : ℝ), f t with hF
  have e : ∀ d, 0 ≤ d → ∫ t in Ioi d, f t = F - J f d := fun d hd => by
    unfold J
    rw [integral_of_le hd, hF, eq_sub_iff_add_eq', ← setIntegral_union (Ioc_disjoint_Ioi le_rfl)
      measurableSet_Ioi (hi.mono_set fun _ h => h.1) (hi.mono_set (Ioi_subset_Ioi hd)),
      Ioc_union_Ioi_eq_Ioi hd]
  have eq : EqOn (fun d => f d * (F - J f d)) (fun d => f d * ∫ t in Ioi d, f t) (Ioi 0) :=
    fun d hd => by simp only [e d (le_of_lt hd)]
  have cJ := J_cont hf.cont
  have c : Continuous fun d => f d * (F - J f d) := hf.cont.mul (continuous_const.sub cJ)
  have i : IntegrableOn (fun d => f d * (F - J f d)) (Ioi 0) := by
    refine dom_integrable c (k := k * (|F| + k)) fun t ht => ?_
    rw [abs_mul]
    have h1 := hf.bound t ht
    have h2 : |F - J f t| ≤ |F| + k := (abs_sub _ _).trans (by have := hf.J_le ht; linarith)
    calc _ ≤ k / (1 + t) ^ 2 * (|F| + k) := by
          have := hf.C_nonneg; gcongr
      _ = _ := by ring
  refine ⟨i.congr_fun eq measurableSet_Ioi, ?_⟩
  rw [← setIntegral_congr_fun measurableSet_Ioi eq]
  have tJ : Tendsto (J f) atTop (𝓝 F) := intervalIntegral_tendsto_integral_Ioi 0 hi tendsto_id
  have := integral_eq (V := fun d => -(F - J f d) ^ 2 / 2) c.continuousOn i (fun d _ =>
    (((((J_deriv hf.cont d).const_sub F).fun_pow 2).fun_neg).div_const 2).congr_deriv
      (by push_cast; ring)) (l₀ := -F ^ 2 / 2) (l₁ := 0) ?_ ?_
  · rw [this]; ring
  · have := (((continuous_const.sub cJ).pow 2).neg.div_const 2 : Continuous
      fun d => -(F - J f d) ^ 2 / 2).tendsto 0
    refine (this.mono_left nhdsWithin_le_nhds).trans_eq ?_
    simp [J, ← hF]
  · simpa using (((tendsto_const_nhds (x := F)).sub tJ).pow 2).neg.div_const 2

/-- The energy `E` on the cone `1 + d`. -/
noncomputable def T (g : ℝ → ℝ) (d : ℝ) : ℝ := tail (cone g 1) (max d 0)

theorem T_profile (h : Admissible g C) : Profile (T g) (4 * C ^ 2) := tail_profile (h.profile le_rfl)

theorem T_eq (h : Admissible g C) {d : ℝ} (hd : 0 < d) : E (cone g (1 + d)) = T g d := by
  rw [E_cone h hd.le, T, max_eq_left hd.le]

theorem T_tail (h : Admissible g C) {d t : ℝ} (hd : 0 < d) (ht : 0 < t) :
    tail (cone g (1 + d)) t = T g (d + t) := by
  rw [(h.profile (by linarith : (1 : ℝ) ≤ 1 + d)).tail_eq ht.le, T,
    max_eq_left (by linarith : 0 ≤ d + t), (h.profile le_rfl).tail_eq (by linarith)]
  unfold cone
  rw [shift_Ioi (fun x => g x ^ 2) 1 (d + t), shift_Ioi (fun x => g x ^ 2) (1 + d) t, add_assoc]

theorem T_K (h : Admissible g C) {d : ℝ} (hd : 0 < d) :
    K (cone g (1 + d)) = ∫ t in Ioi d, T g t := by
  rw [← (h.profile (by linarith : (1 : ℝ) ≤ 1 + d)).integral_tail,
    setIntegral_congr_fun measurableSet_Ioi (fun t (ht : 0 < t) => T_tail h hd ht),
    shift_Ioi (T g) d 0, add_zero]

theorem T_sq (h : Admissible g C) {d : ℝ} (hd : 0 < d) :
    ∫ t in Ioi (0 : ℝ), tail (cone g (1 + d)) t ^ 2 = tail (T g) d := by
  have e : ∀ t, 0 < t → tail (cone g (1 + d)) t ^ 2 = T g (d + t) ^ 2 := fun t ht => by
    rw [T_tail h hd ht]
  rw [(T_profile h).tail_eq hd.le, setIntegral_congr_fun measurableSet_Ioi
    (fun t (ht : 0 < t) => e t ht), shift_Ioi (fun t => T g t ^ 2) d 0, add_zero]

/-- An integral over the cones `a > 1`, with `a = 1 + d`. -/
theorem sum_cones (f : ℝ → ℝ) : ∫ a in Ioi (1 : ℝ), f a = ∫ d in Ioi (0 : ℝ), f (1 + d) := by
  rw [shift_Ioi f 1 0, add_zero]

theorem K₂_eq (h : Admissible g C) : K₂ g = ∫ t in Ioi (0 : ℝ), T g t := by
  unfold K₂
  rw [sum_cones]
  exact setIntegral_congr_fun measurableSet_Ioi (fun d (hd : 0 < d) => T_eq h hd)

/-- `∫ E 𝒦 = K₂²/2`. -/
theorem EK_eq (h : Admissible g C) : IntegrableOn (fun a => E (cone g a) * K (cone g a)) (Ioi 1) ∧
    ∫ a in Ioi (1 : ℝ), E (cone g a) * K (cone g a) = K₂ g ^ 2 / 2 := by
  obtain ⟨i, s⟩ := square_of_tail (T_profile h)
  have e : EqOn (fun d => T g d * ∫ t in Ioi d, T g t)
      (fun d => E (cone g (1 + d)) * K (cone g (1 + d))) (Ioi 0) := fun d hd => by
    simp only [T_eq h hd, T_K h hd]
  refine ⟨unshift_integrable (f := fun a => E (cone g a) * K (cone g a)) (i.congr_fun e measurableSet_Ioi), ?_⟩
  rw [sum_cones (fun a => E (cone g a) * K (cone g a)), ← setIntegral_congr_fun measurableSet_Ioi e, s,
    K₂_eq h]

/-- **Exchange of cones**, W4_PROOF.md (3.4) with general weight `μ`:
`W₄ = (3/2 − μ) ∫ E² + ∫ Φ_μ`. -/
theorem W₄_eq (h : Admissible g C) (μ : ℝ) :
    W₄ g = (3 / 2 - μ) * EE g + ∫ a in Ioi (1 : ℝ), Phi (cone g a) μ a := by
  have pT := T_profile h
  obtain ⟨iEK, sEK⟩ := square_of_tail pT
  have iPhi : IntegrableOn (fun d => Phi (cone g (1 + d)) μ (1 + d)) (Ioi 0) :=
    shift_integrable (f := fun a => Phi (cone g a) μ a) (Phi_integrable h μ)
  have iT2 := pT.tail_integrable
  have i0 := pT.int0
  have i1 := pT.int1
  -- the inner integral on one cone
  have inner : ∀ d, d ∈ Ioi (0 : ℝ) → ∫ t in Ioi (0 : ℝ), source (cone g (1 + d)) (1 + d) t
      = T g d * (∫ t in Ioi d, T g t) + Phi (cone g (1 + d)) μ (1 + d)
        + (3 / 2 - μ) * (T g d ^ 2 + d * T g d ^ 2 - tail (T g) d) := fun d hd => by
    have hd : 0 < d := hd
    have hp := h.profile (by linarith : (1 : ℝ) ≤ 1 + d)
    have it : IntegrableOn (fun t => tail (cone g (1 + d)) t ^ 2) (Ioi 0) := by
      refine ((tail_profile hp).int0).congr_fun (fun t ht => ?_) measurableSet_Ioi
      have ht : 0 < t := ht
      simp only [max_eq_left ht.le]
    have sp : ∫ t in Ioi (0 : ℝ), rate (cone g (1 + d)) μ (1 + d) t
        = (∫ t in Ioi (0 : ℝ), rate (cone g (1 + d)) (3 / 2) (1 + d) t) + (3 / 2 - μ) * tail (T g) d := by
      rw [← T_sq h hd, ← MeasureTheory.integral_const_mul,
        ← integral_add (hp.rate_integrable _ _) (it.const_mul _)]
      congr 1; ext t; unfold rate; ring
    rw [hp.by_parts, T_K h hd, T_eq h hd]
    unfold Phi
    rw [sp, T_eq h hd]; ring
  have hEE : EE g = ∫ t in Ioi (0 : ℝ), T g t ^ 2 := by
    unfold EE
    rw [sum_cones (fun a => E (cone g a) ^ 2)]
    exact setIntegral_congr_fun measurableSet_Ioi (fun d (hd : 0 < d) => by simp only [T_eq h hd])
  unfold W₄
  rw [sum_cones (fun a => ∫ d in Ioi (0 : ℝ), source (cone g a) a d),
    setIntegral_congr_fun measurableSet_Ioi inner, sum_cones (fun a => Phi (cone g a) μ a), K₂_eq h, hEE]
  have a1 := integral_add (iEK.add iPhi) (((i0.add i1).sub iT2).const_mul (3 / 2 - μ))
  have a2 := integral_add iEK iPhi
  have a3 := integral_sub (i0.add i1) iT2
  have a4 := integral_add i0 i1
  simp only [Pi.add_apply, Pi.sub_apply] at a1 a2 a3 a4
  rw [a1, a2, MeasureTheory.integral_const_mul, a3, a4, sEK, pT.integral_tail]
  unfold K
  ring

/-- General lower bound from a one-cone inequality with constant `κ`. -/
theorem W₄_ge (h : Admissible g C) {μ κ : ℝ}
    (H : ∀ a, 1 < a → κ * E (cone g a) * K (cone g a) ≤ Phi (cone g a) μ a) :
    κ / 2 * K₂ g ^ 2 + (3 / 2 - μ) * EE g ≤ W₄ g := by
  obtain ⟨i, s⟩ := EK_eq h
  have := setIntegral_mono_on (i.const_mul κ) (Phi_integrable h μ) measurableSet_Ioi
    fun a ha => by simpa [mul_assoc] using H a ha
  rw [MeasureTheory.integral_const_mul, s] at this
  rw [W₄_eq h μ]; linarith

theorem EE_nonneg : 0 ≤ EE g := setIntegral_nonneg measurableSet_Ioi fun _ _ => sq_nonneg _

/-- W4_PROOF.md Theorem B with its remainder term. -/
theorem W₄_lower (h : Admissible g C) : 3 / 20 * K₂ g ^ 2 + (3 / 2 - 362 / 519) * EE g ≤ W₄ g := by
  have := W₄_ge h (μ := 362 / 519) (κ := 3 / 10) fun a ha => by
    have hp : 0 < a := by linarith
    have := OneField.one_cone (h.profile ha.le) hp
    simpa using this
  linarith

/-- **Theorem B** (W4_PROOF.md 5.3): `W₄ ≥ (3/20) K₂²`. -/
theorem theorem_B (h : Admissible g C) : 3 / 20 * K₂ g ^ 2 ≤ W₄ g := by
  have := W₄_lower h; have := EE_nonneg (g := g); nlinarith

/-- **RAYMEAN.md Theorem 1**: `W₄ + K₂²/2 − S ≥ (13/20) K₂² + (157/519) ∫E²`, where `S = ½ ∫E²`. -/
theorem raymean_theorem_1 (h : Admissible g C) :
    13 / 20 * K₂ g ^ 2 + 157 / 519 * EE g ≤ W₄ g + K₂ g ^ 2 / 2 - EE g / 2 := by
  have := W₄_lower h; linarith

end Certificates

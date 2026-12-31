import Flrw.PerturbedGowdyTorus

/-! # A family of timelike curves for metrics whose light cones depend on `t` and `θ` only

`ConeBd 𝔥 T C L r`: for `0 < t ≤ T` the light cones of `𝔥` are `θ'² + Σ (rⱼ xⱼ')² < 1`, with `rⱼ(t,θ) ≥ t/C`, and a
change of `θ` by at most `6t` changes `rⱼ` by the relative amount `L t^{-1/2} |Δθ|`. No horizon condition for the
other coordinates is made. This holds for polarized Gowdy metrics at each angle, also if the velocity is `±1`.

`fam b₁ b₂ … u ε` = `(1-u) b₁ᵉ + u b₂ᵉ`. Here `bᵉ` is `b` with its velocity in space multiplied by `1 - ε k(t)`,
`k(t) = 8 L t^{1/4}`. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

/-- See the text above. Coordinates: `z 0 = t`, `z 1 = θ`. -/
structure ConeBd (𝔥 : Met 3) (T C L : ℝ) (r : Fin 3 → ℝ → ℝ → ℝ) : Prop where
  C_nonneg : 0 ≤ C
  L_pos : 0 < L
  T_pos : 0 < T
  T_le : T ≤ 1
  small : L * T ^ (1 / 2 : ℝ) ≤ 1 / 2
  fut : ∀ z v : V 3, 0 < z 0 → z 0 ≤ T →
    (FutAt 𝔥 z v ↔ 0 < v 0 ∧ ∑ j : Fin 3, (r j (z 0) (z 1) * v j.succ) ^ 2 < v 0 ^ 2)
  r_zero : ∀ t θ, r 0 t θ = 1
  speed : ∀ t θ j, 0 < t → t ≤ T → t ≤ C * r j t θ
  r_pos : ∀ t θ j, 0 < r j t θ
  var : ∀ t θ θ' j, 0 < t → t ≤ T → |θ' - θ| ≤ 6 * t → r j t θ' ≤ (1 + L * t ^ (-(1 / 2) : ℝ) * |θ' - θ|) * r j t θ

namespace ConeBd

variable {𝔥 : Met 3} {T C L : ℝ} {r : Fin 3 → ℝ → ℝ → ℝ} (K : ConeBd 𝔥 T C L r)
include K

theorem abs_le_of {z v : V 3} (h0 : 0 < z 0) (hT : z 0 ≤ T) (hv : FutAt 𝔥 z v) (j : Fin 3) :
    r j (z 0) (z 1) * |v j.succ| ≤ v 0 := by
  obtain ⟨h1, h2⟩ := (K.fut z v h0 hT).1 hv
  have h3 := Finset.single_le_sum (f := fun j : Fin 3 => (r j (z 0) (z 1) * v j.succ) ^ 2)
    (fun _ _ => sq_nonneg _) (Finset.mem_univ j)
  have := abs_le_of_sq_le_sq (h3.trans h2.le) h1.le
  rwa [abs_mul, abs_of_pos (K.r_pos _ _ _)] at this

theorem speed_zero {z v : V 3} (h0 : 0 < z 0) (hT : z 0 ≤ T) (hv : FutAt 𝔥 z v) : |v 1| ≤ v 0 := by
  have := K.abs_le_of h0 hT hv 0
  rwa [K.r_zero, one_mul] at this

theorem speed_le {z v : V 3} (h0 : 0 < z 0) (hT : z 0 ≤ T) (hv : FutAt 𝔥 z v) (j : Fin 3) :
    |v j.succ| ≤ C / z 0 * v 0 := by
  have h1 := K.abs_le_of h0 hT hv j
  have h2 := K.speed (z 0) (z 1) j h0 hT
  rw [div_mul_eq_mul_div, le_div_iff₀ h0]
  calc |v j.succ| * z 0 ≤ |v j.succ| * (C * r j (z 0) (z 1)) := mul_le_mul_of_nonneg_left h2 (abs_nonneg _)
    _ = C * (r j (z 0) (z 1) * |v j.succ|) := by ring
    _ ≤ C * v 0 := mul_le_mul_of_nonneg_left h1 K.C_nonneg

/-- **Sum of two contracted velocities.** `a` is timelike at `(t,θ₁)`, `b` at `(t,θ₂)`, with the same time component. -/
theorem combine {t θ θ₁ θ₂ w u m : ℝ} {a b : Fin 3 → ℝ} (h0 : 0 < t) (hT : t ≤ T)
    (ha : ∑ j, (r j t θ₁ * a j) ^ 2 < w ^ 2) (hb : ∑ j, (r j t θ₂ * b j) ^ 2 < w ^ 2) (hu0 : 0 ≤ u) (hu1 : u ≤ 1)
    (hm1 : m ≤ 1) (h1 : u < 1 → |θ - θ₁| ≤ 6 * t ∧ L * t ^ (-(1 / 2) : ℝ) * |θ - θ₁| ≤ m)
    (h2 : 0 < u → |θ - θ₂| ≤ 6 * t ∧ L * t ^ (-(1 / 2) : ℝ) * |θ - θ₂| ≤ m) :
    ∑ j, (r j t θ * ((1 - m) * ((1 - u) * a j + u * b j))) ^ 2 < w ^ 2 := by
  have one : ∀ {θ₁ : ℝ} {a : Fin 3 → ℝ}, |θ - θ₁| ≤ 6 * t → L * t ^ (-(1 / 2) : ℝ) * |θ - θ₁| ≤ m →
      ∑ j, (r j t θ₁ * a j) ^ 2 < w ^ 2 → ∑ j, (r j t θ * ((1 - m) * a j)) ^ 2 < w ^ 2 := by
    intro θ₁ a c1 c2 c3
    refine (Finset.sum_le_sum fun j _ => ?_).trans_lt c3
    have hr := K.r_pos t θ₁ j
    have hr' := K.r_pos t θ j
    have h3 := K.var t θ₁ θ j h0 hT c1
    have h4 : r j t θ * (1 - m) ≤ r j t θ₁ := by
      have h5 : r j t θ ≤ (1 + m) * r j t θ₁ := h3.trans (mul_le_mul_of_nonneg_right (by linarith) hr.le)
      have h6 := mul_le_mul_of_nonneg_right h5 (sub_nonneg.2 hm1)
      nlinarith [mul_nonneg (sq_nonneg m) hr.le]
    have h7 : 0 ≤ r j t θ * (1 - m) := mul_nonneg hr'.le (sub_nonneg.2 hm1)
    have e : (r j t θ * ((1 - m) * a j)) ^ 2 = (r j t θ * (1 - m)) ^ 2 * a j ^ 2 := by ring
    rw [e, mul_pow (r j t θ₁)]
    exact mul_le_mul_of_nonneg_right (pow_le_pow_left₀ h7 h4 2) (sq_nonneg _)
  have conv : ∑ j, (r j t θ * ((1 - m) * ((1 - u) * a j + u * b j))) ^ 2 ≤
      (1 - u) * ∑ j, (r j t θ * ((1 - m) * a j)) ^ 2 + u * ∑ j, (r j t θ * ((1 - m) * b j)) ^ 2 := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_le_sum fun j _ => ?_
    nlinarith [mul_nonneg (mul_nonneg hu0 (sub_nonneg.2 hu1))
      (sq_nonneg (r j t θ * ((1 - m) * a j) - r j t θ * ((1 - m) * b j)))]
  refine conv.trans_lt ?_
  rcases hu1.eq_or_lt with h | h
  · subst h
    have := one (h2 one_pos).1 (h2 one_pos).2 hb
    linarith
  · have h3 := one (h1 h).1 (h1 h).2 ha
    rcases hu0.eq_or_lt with h' | h'
    · subst h'; linarith
    · have h4 := one (h2 h').1 (h2 h').2 hb
      nlinarith

end ConeBd

/-- **Integrated speed bound**, general form. -/
theorem dx_gen {n : ℕ} {S : Set (V n)} {𝔥 : Met n} {φ φ' : ℝ → ℝ} (j : Fin n) (hd : ∀ z ∈ S, HasDerivAt φ (φ' (z 0)) (z 0))
    (hc : ∀ z ∈ S, ContDiffAt ℝ 1 φ (z 0)) (hs : ∀ z ∈ S, ∀ v, FutAt 𝔥 z v → |v j.succ| ≤ φ' (z 0) * v 0)
    {γ : ℝ → V n} {x y : V n} (h : TL 𝔥 S γ x y) : |y j.succ - x j.succ| ≤ φ (y 0) - φ (x 0) := by
  let π : Fin (n + 1) → V n →L[ℝ] ℝ := fun i => ContinuousLinearMap.proj (R := ℝ) (φ := fun _ => ℝ) i
  have key : ∀ ε : ℝ, |ε| ≤ 1 → 0 ≤ (φ (y 0) + ε * y j.succ) - (φ (x 0) + ε * x j.succ) := by
    intro ε hε
    have hF : ∀ z ∈ S, HasFDerivAt (fun z : V n => φ (π 0 z) + ε * π j.succ z) (φ' (z 0) • π 0 + ε • π j.succ) z :=
      fun z hz => (HasDerivAt.comp_hasFDerivAt (f := π 0) z (hd z hz) (π 0).hasFDerivAt).add
        ((π j.succ).hasFDerivAt.const_mul ε)
    have := h.length_le (Ω := fun _ => 0) (F := fun z : V n => φ (π 0 z) + ε * π j.succ z)
      (fun t ht => (ContDiffAt.comp (g := φ) (f := π 0) _ (hc _ (h.mem t ht)) (π 0).contDiff.contDiffAt).add
          (contDiffAt_const.mul (π j.succ).contDiff.contDiffAt))
      (fun _ _ => le_rfl) (fun t ht v hv => by
        rw [(hF _ (h.mem t ht)).fderiv, zero_mul]
        change 0 ≤ φ' (γ t 0) * v 0 + ε * v j.succ
        have h1 := hs _ (h.mem t ht) v hv
        have h2 : |ε * v j.succ| ≤ |v j.succ| := by
          rw [abs_mul]; exact mul_le_of_le_one_left (abs_nonneg _) hε
        linarith [(abs_le.1 (h2.trans h1)).1])
    have e : length 𝔥 (fun _ => 0) γ = 0 := by simp [length]
    rw [e] at this; exact this
  have h1 := key 1 (by simp)
  have h2 := key (-1) (by simp)
  rw [abs_le]; constructor <;> linarith

/-! ## The contraction -/

/-- `∫₀ˢ k'(σ) f(σ) dσ` with a continuous extension of the integrand. -/
noncomputable def prim (g : ℝ → ℝ) (s : ℝ) : ℝ := ∫ σ in (0 : ℝ)..s, IccExtend zero_le_one ((Icc (0 : ℝ) 1).domRestrict g) σ

theorem prim_spec {g : ℝ → ℝ} (hg : ContinuousOn g (Icc 0 1)) : ContDiff ℝ 1 (prim g) ∧ prim g 0 = 0 ∧
    ∀ s ∈ Icc (0 : ℝ) 1, HasDerivAt (prim g) (g s) s := by
  have hc : Continuous (IccExtend zero_le_one ((Icc (0 : ℝ) 1).domRestrict g)) := hg.domRestrict.Icc_extend'
  have hd : ∀ s, HasDerivAt (prim g) (IccExtend zero_le_one ((Icc (0 : ℝ) 1).domRestrict g) s) s := fun s =>
    hc.integral_hasStrictDerivAt 0 s |>.hasDerivAt
  refine ⟨contDiff_one_iff_deriv.2 ⟨fun s => (hd s).differentiableAt, ?_⟩, by simp [prim], fun s hs => ?_⟩
  · rwa [show deriv (prim g) = _ from funext fun s => (hd s).deriv]
  · have := hd s
    rwa [IccExtend_of_mem _ _ hs] at this

/-- `D(s) = ∫₀ˢ k(σ) f'(σ) dσ`, after partial integration. -/
noncomputable def contr (k k' f : ℝ → ℝ) (s : ℝ) : ℝ := k s * f s - prim (fun σ => k' σ * f σ) s - k 0 * f 0

theorem contr_zero {k k' f : ℝ → ℝ} : contr k k' f 0 = 0 := by simp [contr, prim]

theorem contr_contOn {k k' f : ℝ → ℝ} (hk : ContinuousOn k (Icc 0 1)) (hk' : ContinuousOn k' (Icc 0 1))
    (hf : ContinuousOn f (Icc 0 1)) : ContinuousOn (contr k k' f) (Icc 0 1) :=
  ((hk.mul hf).sub (prim_spec (hk'.mul hf)).1.continuous.continuousOn).sub continuousOn_const

theorem contr_hasDeriv {k k' f : ℝ → ℝ} (hk' : ContinuousOn k' (Icc 0 1)) (hf : ContinuousOn f (Icc 0 1)) {s f' : ℝ}
    (hs : s ∈ Icc (0 : ℝ) 1) {A : Set ℝ} (hk : HasDerivAt k (k' s) s) (hd : HasDerivWithinAt f f' A s) :
    HasDerivWithinAt (contr k k' f) (k s * f') A s := by
  have := ((hk.hasDerivWithinAt.mul hd).sub ((prim_spec (hk'.mul hf)).2.2 s hs).hasDerivWithinAt).sub_const (k 0 * f 0)
  refine this.congr_deriv ?_
  change k' s * f s + k s * f' - k' s * f s = _
  ring

/-- Right derivatives of timelike curves. -/
theorem TL_right {n : ℕ} {𝔥 : Met n} {S : Set (V n)} {γ : ℝ → V n} {x y : V n} (h : TL 𝔥 S γ x y) {t : ℝ}
    (ht : t ∈ Ico (0 : ℝ) 1) : ∃ v, FutAt 𝔥 (γ t) v ∧ HasDerivWithinAt γ v (Ici t) t := by
  obtain ⟨v, hv, hl⟩ := h.right t ht
  refine ⟨v, hv, ?_⟩
  have hne : v ≠ 0 := by rintro rfl; simpa using hv.1
  have hdiff : ∀ᶠ τ in 𝓝[>] t, DifferentiableAt ℝ γ τ := by
    filter_upwards [hl.eventually_ne hne] with τ hτ
    by_contra h5; exact hτ (deriv_zero_of_not_differentiableAt h5)
  refine hasDerivWithinAt_Ici_of_tendsto_deriv (s := {τ | DifferentiableAt ℝ γ τ} ∩ Ioi t)
    (fun τ hτ => hτ.1.differentiableWithinAt) ?_ (inter_mem hdiff self_mem_nhdsWithin) hl
  exact ((h.tendsto_right ht).mono_right nhdsWithin_le_nhds).mono_left (nhdsWithin_mono _ inter_subset_right)

/-- Bound of `contr` for a component of a timelike curve. -/
theorem contr_le {n : ℕ} {𝔥 : Met n} {S : Set (V n)} {γ : ℝ → V n} {x y : V n} (h : TL 𝔥 S γ x y) {k k' : ℝ → ℝ}
    (hk : ∀ s ∈ Icc (0 : ℝ) 1, HasDerivAt k (k' s) s) (hk' : ContinuousOn k' (Icc 0 1)) (i : Fin (n + 1)) {Φ Φ' : ℝ → ℝ}
    (hΦ : ∀ s ∈ Icc (0 : ℝ) 1, HasDerivAt Φ (Φ' s) s) (hle : ∀ s ∈ Ico (0 : ℝ) 1, ∀ v, FutAt 𝔥 (γ s) v →
      HasDerivWithinAt γ v (Ici s) s → |k s * v i| ≤ Φ' s) {s : ℝ} (hs : s ∈ Icc (0 : ℝ) 1) :
    |contr k k' (fun σ => γ σ i) s| ≤ Φ s - Φ 0 := by
  have hf : ContinuousOn (fun σ => γ σ i) (Icc 0 1) := (continuous_apply i).comp_continuousOn h.cont
  have hkc : ContinuousOn k (Icc 0 1) := fun s hs => (hk s hs).continuousAt.continuousWithinAt
  have hΦc : ContinuousOn Φ (Icc 0 1) := fun s hs => (hΦ s hs).continuousAt.continuousWithinAt
  choose! v hv hvd using fun s (hs : s ∈ Ico (0 : ℝ) 1) => TL_right h hs
  refine image_norm_le_of_norm_deriv_right_le_deriv_boundary' (f := contr k k' fun σ => γ σ i) (f' := fun s => k s * v s i)
    (B := fun s => Φ s - Φ 0) (B' := Φ') (contr_contOn hkc hk' hf) (fun s hs => ?_) (by simp [contr_zero])
    (hΦc.sub continuousOn_const) (fun s hs => ?_) (fun s hs => ?_) hs
  · exact contr_hasDeriv hk' hf (Ico_subset_Icc_self hs) (hk s (Ico_subset_Icc_self hs)) ((hasDerivWithinAt_pi.1 (hvd s hs)) i)
  · exact ((hΦ s (Ico_subset_Icc_self hs)).sub_const _).hasDerivWithinAt
  · exact hle s hs _ (hv s hs) (hvd s hs)

/-! ## The family -/

/-- `8 L (t₀ + ℓ s)^{1/4}`: the contraction rate at the time `t = t₀ + ℓ s`. -/
noncomputable def rate (L t₀ ℓ s : ℝ) : ℝ := 8 * L * (t₀ + ℓ * s) ^ (1 / 4 : ℝ)

/-- The derivative of `rate`. -/
noncomputable def rate' (L t₀ ℓ s : ℝ) : ℝ := 8 * L * (ℓ * (1 / 4) * (t₀ + ℓ * s) ^ (1 / 4 - 1 : ℝ))

theorem time_pos {t₀ ℓ s : ℝ} (h0 : 0 < t₀) (hℓ : 0 < ℓ) (hs : 0 ≤ s) : 0 < t₀ + ℓ * s := by positivity

theorem hasDerivAt_time_rpow {t₀ ℓ s : ℝ} (h0 : 0 < t₀) (hℓ : 0 < ℓ) (hs : 0 ≤ s) (q : ℝ) :
    HasDerivAt (fun s : ℝ => (t₀ + ℓ * s) ^ q) (ℓ * q * (t₀ + ℓ * s) ^ (q - 1)) s := by
  have h1 : HasDerivAt (fun s : ℝ => t₀ + ℓ * s) ℓ s := by simpa using ((hasDerivAt_id s).const_mul ℓ).const_add t₀
  exact h1.rpow_const (Or.inl (time_pos h0 hℓ hs).ne')

theorem hasDerivAt_rate {L t₀ ℓ s : ℝ} (h0 : 0 < t₀) (hℓ : 0 < ℓ) (hs : 0 ≤ s) :
    HasDerivAt (rate L t₀ ℓ) (rate' L t₀ ℓ s) s := (hasDerivAt_time_rpow h0 hℓ hs _).const_mul _

theorem contOn_rate' {L t₀ ℓ : ℝ} (h0 : 0 < t₀) (hℓ : 0 < ℓ) : ContinuousOn (rate' L t₀ ℓ) (Icc 0 1) := fun s hs =>
  (((hasDerivAt_time_rpow h0 hℓ hs.1 _).continuousAt.const_mul _).const_mul _).continuousWithinAt

/-- The displacement removed from the component `j` of `b` by the contraction. -/
noncomputable def disp (L t₀ ℓ : ℝ) (b : ℝ → V 3) (j : Fin 3) (s : ℝ) : ℝ :=
  contr (rate L t₀ ℓ) (rate' L t₀ ℓ) (fun σ => b σ j.succ) s

/-- See the text at the top. The second curve is moved to the start point of the first curve. -/
noncomputable def fam (L t₀ ℓ : ℝ) (b₁ b₂ : ℝ → V 3) (u ε s : ℝ) : V 3 := vc (t₀ + ℓ * s) fun j =>
  (1 - u) * (b₁ s j.succ - ε * disp L t₀ ℓ b₁ j s) +
    u * (b₂ s j.succ - (b₂ 0 j.succ - b₁ 0 j.succ) - ε * disp L t₀ ℓ b₂ j s)

section fam

variable {𝔥 : Met 3} {S : Set (V 3)} {L t₀ ℓ : ℝ} {b b₁ b₂ : ℝ → V 3} {x y A A' P P' : V 3}

theorem disp_contOn (h0 : 0 < t₀) (hℓ : 0 < ℓ) (h : TL 𝔥 S b x y) (j : Fin 3) :
    ContinuousOn (disp L t₀ ℓ b j) (Icc 0 1) :=
  contr_contOn (fun _ hs => (hasDerivAt_rate h0 hℓ hs.1).continuousAt.continuousWithinAt) (contOn_rate' h0 hℓ)
    ((continuous_apply _).comp_continuousOn h.cont)

theorem fam_contOn (h0 : 0 < t₀) (hℓ : 0 < ℓ) (h₁ : TL 𝔥 S b₁ A P) (h₂ : TL 𝔥 S b₂ A' P') :
    ContinuousOn (fun q : ℝ × ℝ × ℝ => fam L t₀ ℓ b₁ b₂ q.1 q.2.1 q.2.2) (univ ×ˢ univ ×ˢ Icc 0 1) := by
  have key : ∀ {f : ℝ → ℝ}, ContinuousOn f (Icc 0 1) →
      ContinuousOn (fun q : ℝ × ℝ × ℝ => f q.2.2) (univ ×ˢ univ ×ˢ Icc 0 1) := fun hf =>
    hf.comp (by fun_prop) fun q hq => hq.2.2
  refine continuousOn_pi.2 fun i => Fin.cases ?_ (fun j => ?_) i
  · change ContinuousOn (fun q : ℝ × ℝ × ℝ => t₀ + ℓ * q.2.2) _; fun_prop
  · have c1 := key ((continuous_apply j.succ).comp_continuousOn h₁.cont)
    have c2 := key ((continuous_apply j.succ).comp_continuousOn h₂.cont)
    have c3 := key (disp_contOn (L := L) h0 hℓ h₁ j)
    have c4 := key (disp_contOn (L := L) h0 hℓ h₂ j)
    have a1 : ContinuousOn (fun q : ℝ × ℝ × ℝ => q.1) (univ ×ˢ univ ×ˢ Icc (0 : ℝ) 1) := by fun_prop
    have a2 : ContinuousOn (fun q : ℝ × ℝ × ℝ => q.2.1) (univ ×ˢ univ ×ˢ Icc (0 : ℝ) 1) := by fun_prop
    exact ((continuousOn_const.sub a1).mul (c1.sub (a2.mul c3))).add
      (a1.mul ((c2.sub continuousOn_const).sub (a2.mul c4)))

theorem fam_src (hA : A 0 = t₀) (h₁ : TL 𝔥 S b₁ A P) (u ε : ℝ) : fam L t₀ ℓ b₁ b₂ u ε 0 = A := by
  funext i
  refine Fin.cases ?_ (fun j => ?_) i
  · simp [fam, hA]
  · simp only [fam, vc_succ, disp, contr_zero, h₁.src]; ring

set_option maxHeartbeats 1000000 in
/-- **The curves of the family are timelike**, if the contraction rate is at least the relative change of the cones. -/
theorem fam_tl {T C c : ℝ} {r : Fin 3 → ℝ → ℝ → ℝ} (K : ConeBd 𝔥 T C L r) (hc : c ≤ T) (h0 : 0 < t₀) (hℓ : 0 < ℓ)
    (h₁ : TL 𝔥 (tslab 3 (Ioo 0 c)) b₁ A P) (h₂ : TL 𝔥 (tslab 3 (Ioo 0 c)) b₂ A' P')
    (e₁ : ∀ s ∈ Icc (0 : ℝ) 1, b₁ s 0 = t₀ + ℓ * s) (e₂ : ∀ s ∈ Icc (0 : ℝ) 1, b₂ s 0 = t₀ + ℓ * s)
    {u ε : ℝ} (hu0 : 0 ≤ u) (hu1 : u ≤ 1) (hε1 : ∀ s ∈ Icc (0 : ℝ) 1, ε * rate L t₀ ℓ s ≤ 1)
    (c₁ : u < 1 → ∀ s ∈ Icc (0 : ℝ) 1, |fam L t₀ ℓ b₁ b₂ u ε s 1 - b₁ s 1| ≤ 6 * (t₀ + ℓ * s) ∧
      L * (t₀ + ℓ * s) ^ (-(1 / 2) : ℝ) * |fam L t₀ ℓ b₁ b₂ u ε s 1 - b₁ s 1| ≤ ε * rate L t₀ ℓ s)
    (c₂ : 0 < u → ∀ s ∈ Icc (0 : ℝ) 1, |fam L t₀ ℓ b₁ b₂ u ε s 1 - b₂ s 1| ≤ 6 * (t₀ + ℓ * s) ∧
      L * (t₀ + ℓ * s) ^ (-(1 / 2) : ℝ) * |fam L t₀ ℓ b₁ b₂ u ε s 1 - b₂ s 1| ≤ ε * rate L t₀ ℓ s) :
    TL 𝔥 (tslab 3 (Ioo 0 c)) (fam L t₀ ℓ b₁ b₂ u ε) A (fam L t₀ ℓ b₁ b₂ u ε 1) := by
  set G := fam L t₀ ℓ b₁ b₂ u ε with hG
  have hA : A 0 = t₀ := by rw [← h₁.src, e₁ 0 (by simp)]; ring
  have hGt : ∀ s, G s 0 = t₀ + ℓ * s := fun s => rfl
  have hmem : ∀ s ∈ Icc (0 : ℝ) 1, G s ∈ tslab 3 (Ioo 0 c) := fun s hs => by
    have := h₁.mem s hs
    change G s 0 ∈ Ioo 0 c
    rw [hGt, ← e₁ s hs]; exact this
  -- the velocity
  let Vel : ℝ → V 3 → V 3 → V 3 := fun s a a' => vc ℓ fun j =>
    (1 - ε * rate L t₀ ℓ s) * ((1 - u) * a j.succ + u * a' j.succ)
  have hVc : ∀ s ∈ Icc (0 : ℝ) 1, ∀ {l : Filter ℝ} {f g : ℝ → V 3} {a a' : V 3}, l ≤ 𝓝 s → Tendsto f l (𝓝 a) →
      Tendsto g l (𝓝 a') → Tendsto (fun σ => Vel σ (f σ) (g σ)) l (𝓝 (Vel s a a')) := by
    intro s hs l f g a a' hl hf hg
    refine tendsto_pi_nhds.2 fun i => Fin.cases tendsto_const_nhds (fun j => ?_) i
    have h1 := ((hasDerivAt_rate (L := L) h0 hℓ hs.1).continuousAt.tendsto.mono_left hl)
    exact ((h1.const_mul ε).const_sub 1).mul (((tendsto_pi_nhds.1 hf j.succ).const_mul _).add
      ((tendsto_pi_nhds.1 hg j.succ).const_mul _))
  have hder : ∀ s ∈ Ioo (0 : ℝ) 1, ∀ {a a' : V 3}, HasDerivAt b₁ a s → HasDerivAt b₂ a' s →
      HasDerivAt G (Vel s a a') s := by
    intro s hs a a' ha ha'
    have hsI := Ioo_subset_Icc_self hs
    refine hasDerivAt_pi.2 fun i => Fin.cases ?_ (fun j => ?_) i
    · change HasDerivAt (fun s => t₀ + ℓ * s) ℓ s
      simpa using ((hasDerivAt_id s).const_mul ℓ).const_add t₀
    · have d1 := hasDerivAt_pi.1 ha j.succ
      have d2 := hasDerivAt_pi.1 ha' j.succ
      have D : ∀ {S' : Set (V 3)} {b : ℝ → V 3} {x y a : V 3}, TL 𝔥 S' b x y → HasDerivAt (fun s => b s j.succ) (a j.succ) s →
          HasDerivAt (disp L t₀ ℓ b j) (rate L t₀ ℓ s * a j.succ) s := fun h d =>
        hasDerivWithinAt_univ.1 (contr_hasDeriv (contOn_rate' h0 hℓ) ((continuous_apply j.succ).comp_continuousOn h.cont) hsI
          (hasDerivAt_rate h0 hℓ hs.1.le) d.hasDerivWithinAt)
      have := ((d1.sub ((D h₁ d1).const_mul ε)).const_mul (1 - u)).add
        (((d2.sub_const (b₂ 0 j.succ - b₁ 0 j.succ)).sub ((D h₂ d2).const_mul ε)).const_mul u)
      refine this.congr_deriv ?_
      simp only [Vel, vc_succ]; ring
  have hfut : ∀ s ∈ Icc (0 : ℝ) 1, ∀ {a a' : V 3}, a 0 = ℓ → a' 0 = ℓ → FutAt 𝔥 (b₁ s) a → FutAt 𝔥 (b₂ s) a' →
      FutAt 𝔥 (G s) (Vel s a a') := by
    intro s hs a a' ha ha' hf hf'
    have ht := time_pos h0 hℓ hs.1
    have htT : t₀ + ℓ * s ≤ T := by
      have : b₁ s 0 < c := (h₁.mem s hs).2
      rw [e₁ s hs] at this; exact this.le.trans hc
    have f1 := ((K.fut _ _ (by rw [e₁ s hs]; exact ht) (by rw [e₁ s hs]; exact htT)).1 hf).2
    have f2 := ((K.fut _ _ (by rw [e₂ s hs]; exact ht) (by rw [e₂ s hs]; exact htT)).1 hf').2
    rw [e₁ s hs, ha] at f1
    rw [e₂ s hs, ha'] at f2
    refine (K.fut _ _ (by rw [hGt]; exact ht) (by rw [hGt]; exact htT)).2 ⟨hℓ, ?_⟩
    rw [hGt]
    exact K.combine ht htT f1 f2 hu0 hu1 (hε1 s hs) (fun h => c₁ h s hs) fun h => c₂ h s hs
  -- the time components of the one-sided velocities
  have side : ∀ {b : ℝ → V 3} {x y : V 3}, TL 𝔥 (tslab 3 (Ioo 0 c)) b x y → (∀ s ∈ Icc (0 : ℝ) 1, b s 0 = t₀ + ℓ * s) →
      ∀ s ∈ Icc (0 : ℝ) 1, ∀ {l : Filter ℝ} [l.NeBot] {v : V 3}, Ioo (0 : ℝ) 1 ∈ l → FutAt 𝔥 (b s) v →
      Tendsto (deriv b) l (𝓝 v) → v 0 = ℓ ∧ ∀ᶠ σ in l, HasDerivAt b (deriv b σ) σ := by
    intro b x y h e s hs l _ v hl hv hd
    have hne : v ≠ 0 := by rintro rfl; simpa using hv.1
    have h1 : ∀ᶠ σ in l, HasDerivAt b (deriv b σ) σ := by
      filter_upwards [hd.eventually_ne hne] with τ hτ
      by_contra h5
      exact hτ (deriv_zero_of_not_differentiableAt fun h6 => h5 h6.hasDerivAt)
    refine ⟨tendsto_nhds_unique (tendsto_pi_nhds.1 hd 0) (tendsto_const_nhds.congr' ?_), h1⟩
    filter_upwards [h1, hl] with σ h2 h3
    have h4 : HasDerivAt (fun s => t₀ + ℓ * s) ℓ σ := by simpa using ((hasDerivAt_id σ).const_mul ℓ).const_add t₀
    have h5 : (fun s => b s 0) =ᶠ[𝓝 σ] fun s => t₀ + ℓ * s := by
      filter_upwards [Ioo_mem_nhds h3.1 h3.2] with s hs using e s (Ioo_subset_Icc_self hs)
    exact (h4.congr_of_eventuallyEq h5).unique (hasDerivAt_pi.1 h2 0)
  have oneside : ∀ s ∈ Icc (0 : ℝ) 1, ∀ {l : Filter ℝ} [l.NeBot], l ≤ 𝓝 s → Ioo (0 : ℝ) 1 ∈ l → ∀ {v v' : V 3},
      FutAt 𝔥 (b₁ s) v → Tendsto (deriv b₁) l (𝓝 v) → FutAt 𝔥 (b₂ s) v' → Tendsto (deriv b₂) l (𝓝 v') →
      ∃ w, FutAt 𝔥 (G s) w ∧ Tendsto (deriv G) l (𝓝 w) := by
    intro s hs l _ hl hI v v' hv hd hv' hd'
    obtain ⟨a1, a2⟩ := side h₁ e₁ s hs hI hv hd
    obtain ⟨a3, a4⟩ := side h₂ e₂ s hs hI hv' hd'
    refine ⟨Vel s v v', hfut s hs a1 a3 hv hv', (hVc s hs hl hd hd').congr' ?_⟩
    filter_upwards [a2, a4, hI] with σ h5 h6 h7 using (hder σ h7 h5 h6).deriv.symm
  refine ⟨?_, fam_src hA h₁ u ε, rfl, hmem, ?_, fun s hs => ?_, fun s hs => ?_⟩
  · exact (fam_contOn (L := L) h0 hℓ h₁ h₂).comp (f := fun s : ℝ => (u, ε, s)) (by fun_prop) fun s hs => ⟨trivial, trivial, hs⟩
  · obtain ⟨S₁, hS₁, d₁⟩ := h₁.pw
    obtain ⟨S₂, hS₂, d₂⟩ := h₂.pw
    refine ⟨S₁ ∪ S₂, hS₁.union hS₂, fun s hs hsS => ?_⟩
    have d1 := d₁ s hs fun h => hsS (.inl h)
    have d2 := d₂ s hs fun h => hsS (.inr h)
    have hk : ContDiffAt ℝ 1 (rate L t₀ ℓ) s :=
      contDiffAt_const.mul ((contDiffAt_const.add (contDiffAt_const.mul contDiffAt_id)).rpow_const_of_ne
        (time_pos h0 hℓ hs.1.le).ne')
    have D : ∀ {S' : Set (V 3)} {b : ℝ → V 3} {x y : V 3}, TL 𝔥 S' b x y → ContDiffAt ℝ 1 b s → ∀ j : Fin 3,
        ContDiffAt ℝ 1 (disp L t₀ ℓ b j) s := fun h d j =>
      ((hk.mul (contDiffAt_pi.1 d j.succ)).sub (prim_spec ((contOn_rate' h0 hℓ).mul
        ((continuous_apply j.succ).comp_continuousOn h.cont))).1.contDiffAt).sub contDiffAt_const
    refine contDiffAt_pi.2 fun i => Fin.cases ?_ (fun j => ?_) i
    · change ContDiffAt ℝ 1 (fun s => t₀ + ℓ * s) s; fun_prop
    · exact (contDiffAt_const.mul ((contDiffAt_pi.1 d1 j.succ).sub (contDiffAt_const.mul (D h₁ d1 j)))).add
        (contDiffAt_const.mul (((contDiffAt_pi.1 d2 j.succ).sub contDiffAt_const).sub (contDiffAt_const.mul (D h₂ d2 j))))
  · obtain ⟨v, hv, hd⟩ := h₁.right s hs
    obtain ⟨v', hv', hd'⟩ := h₂.right s hs
    refine oneside s (Ico_subset_Icc_self hs) nhdsWithin_le_nhds ?_ hv hd hv' hd'
    filter_upwards [Ioo_mem_nhdsGT hs.2] with σ h using ⟨hs.1.trans_lt h.1, h.2⟩
  · obtain ⟨v, hv, hd⟩ := h₁.left s hs
    obtain ⟨v', hv', hd'⟩ := h₂.left s hs
    refine oneside s (Ioc_subset_Icc_self hs) nhdsWithin_le_nhds ?_ hv hd hv' hd'
    filter_upwards [Ioo_mem_nhdsLT hs.1] with σ h using ⟨h.1, h.2.trans_le hs.2⟩

end fam

end Flrw.Gen

import Flrw.KasnerCausal

/-! # Separations near a geodesic with large momentum

For `-dt² + Σ t^{2pᵢ} dxᵢ²` and momenta `κ ω` with `κ → ∞`, the separation between two points near
the geodesic, multiplied by `κ`, has an explicit limit (`null_limit`). This is the separation of the
plane wave that approximates the metric near a null geodesic. The upper bound comes from the calibration
with momentum `λ(κω + b)`, the lower bound from an explicit curve. -/

open Set Filter Topology Rigidity MeasureTheory

namespace Flrw.Gen

variable {n : ℕ}

/-- `Σ ωᵢ bᵢ s^{-2pᵢ}`. -/
noncomputable def crs (p ω b : Fin n → ℝ) (s : ℝ) : ℝ := ∑ i, ω i * b i * s ^ (-(2 * p i))

/-- Affine length along the null geodesic with direction `ω`. -/
noncomputable def aff (p ω : Fin n → ℝ) (s₀ s₁ : ℝ) : ℝ := ∫ s in s₀..s₁, 1 / √(ksq p ω s)

/-- The transverse velocity for the transverse momentum `b`. -/
noncomputable def trv (p ω b : Fin n → ℝ) (i : Fin n) (s : ℝ) : ℝ :=
  (b i / √(ksq p ω s) - ω i * crs p ω b s / √(ksq p ω s) ^ 3) * s ^ (-(2 * p i))

/-- Velocity of the geodesic with momentum `k`. -/
noncomputable def vel (p k : Fin n → ℝ) (s : ℝ) (i : Fin n) : ℝ := k i * s ^ (-(2 * p i)) / En p k s

theorem ksq_pos {p ω : Fin n → ℝ} (hω : ω ≠ 0) {s : ℝ} (hs : 0 < s) : 0 < ksq p ω s := by
  obtain ⟨i, hi⟩ := Function.ne_iff.1 hω
  exact Finset.sum_pos' (fun _ _ => mul_nonneg (sq_nonneg _) (Real.rpow_nonneg hs.le _))
    ⟨i, Finset.mem_univ i, mul_pos (pow_pos (abs_pos.2 hi) 2 |>.trans_eq (sq_abs _)) (Real.rpow_pos_of_pos hs _)⟩

theorem crs_continuousOn (p ω b : Fin n → ℝ) : ContinuousOn (crs p ω b) (Ioi 0) :=
  continuousOn_finsetSum _ fun _ _ => continuousOn_const.mul
    (continuousOn_id.rpow_const fun _ hs => Or.inl (ne_of_gt hs))

theorem aff_continuousOn {p ω : Fin n → ℝ} (hω : ω ≠ 0) :
    ContinuousOn (fun s => 1 / √(ksq p ω s)) (Ioi 0) :=
  continuousOn_const.div (ksq_continuousOn p ω).sqrt fun _ hs => (Real.sqrt_pos.2 (ksq_pos hω hs)).ne'

theorem trv_continuousOn {p ω : Fin n → ℝ} (hω : ω ≠ 0) (b : Fin n → ℝ) (i : Fin n) :
    ContinuousOn (trv p ω b i) (Ioi 0) := by
  have h1 := (ksq_continuousOn p ω).sqrt
  have h2 : ∀ s ∈ Ioi (0 : ℝ), √(ksq p ω s) ≠ 0 := fun s hs => (Real.sqrt_pos.2 (ksq_pos hω hs)).ne'
  exact ((continuousOn_const.div h1 h2).sub ((continuousOn_const.mul (crs_continuousOn p ω b)).div
    (h1.pow 3) fun s hs => pow_ne_zero 3 (h2 s hs))).mul
    (continuousOn_id.rpow_const fun _ hs => Or.inl (ne_of_gt hs))

theorem vel_continuousOn (p k : Fin n → ℝ) (i : Fin n) : ContinuousOn (fun s => vel p k s i) (Ioi 0) :=
  (continuousOn_const.mul (continuousOn_id.rpow_const fun _ hs => Or.inl (ne_of_gt hs))).div
    (En_continuousOn p k) fun _ hs => (one_pos.trans_le (one_le_En (le_of_lt hs) k)).ne'

theorem Icc_sub_Ioi {s₀ s₁ : ℝ} (h0 : 0 < s₀) : Icc s₀ s₁ ⊆ Ioi 0 := fun _ hs => h0.trans_le hs.1

theorem intble {f : ℝ → ℝ} (hf : ContinuousOn f (Ioi 0)) {s₀ s₁ : ℝ} (h0 : 0 < s₀) (h1 : s₀ ≤ s₁) :
    IntervalIntegrable f volume s₀ s₁ :=
  (hf.mono (by rw [uIcc_of_le h1]; exact Icc_sub_Ioi h0)).intervalIntegrable

/-- Integrals of functions that converge locally uniformly. -/
theorem tendsto_int {ι : Type*} {l : Filter ι} {F : ι → ℝ → ℝ} {F₀ : ℝ → ℝ} {s₀ s₁ : ℝ} (h1 : s₀ ≤ s₁)
    (hF₀ : ContinuousOn F₀ (Icc s₀ s₁)) (hF : ∀ᶠ j in l, ContinuousOn (F j) (Icc s₀ s₁))
    (h : ∀ s ∈ Icc s₀ s₁, Tendsto (fun q : ι × ℝ => F q.1 q.2) (l ×ˢ 𝓝 s) (𝓝 (F₀ s))) :
    Tendsto (fun j => ∫ s in s₀..s₁, F j s) l (𝓝 (∫ s in s₀..s₁, F₀ s)) := by
  rw [Metric.tendsto_nhds]
  intro ε hε
  have hd : 0 < s₁ - s₀ + 1 := by linarith
  have key : ∀ᶠ j in l, ∀ s ∈ Icc s₀ s₁, |F j s - F₀ s| < ε / (s₁ - s₀ + 1) := by
    have := eventually_forall (l := l) (isCompact_Icc (a := s₀) (b := s₁))
      (P := fun j s => s ∈ Icc s₀ s₁ → |F j s - F₀ s| < ε / (s₁ - s₀ + 1)) fun s hs => by
        have hη : 0 < ε / (s₁ - s₀ + 1) / 2 := by positivity
        have a1 := Metric.tendsto_nhds.1 (h s hs) _ hη
        have a2 := Metric.tendsto_nhds.1 (hF₀ s hs) _ hη
        rw [eventually_nhdsWithin_iff] at a2
        have a3 := (tendsto_snd (f := l) (g := 𝓝 s)).eventually a2
        filter_upwards [a1, a3] with q h1 h2 h3
        have h2 := h2 h3
        rw [Real.dist_eq] at h1 h2
        have := abs_sub_le (F q.1 q.2) (F₀ s) (F₀ q.2)
        rw [abs_sub_comm (F₀ s)] at this
        linarith
    exact this.mono fun j hj s hs => hj s hs hs
  filter_upwards [key, hF] with j hj hjc
  have i1 : IntervalIntegrable (F j) volume s₀ s₁ := (by rwa [uIcc_of_le h1] : ContinuousOn _ (uIcc _ _)).intervalIntegrable
  have i2 : IntervalIntegrable F₀ volume s₀ s₁ := (by rwa [uIcc_of_le h1] : ContinuousOn _ (uIcc _ _)).intervalIntegrable
  rw [Real.dist_eq, ← intervalIntegral.integral_sub i1 i2, ← Real.norm_eq_abs]
  have := intervalIntegral.norm_integral_le_of_norm_le_const (f := fun s => F j s - F₀ s) (a := s₀) (b := s₁)
    (C := ε / (s₁ - s₀ + 1)) fun s hs => by
      rw [uIoc_of_le h1] at hs; exact (hj s (Ioc_subset_Icc_self hs)).le
  refine this.trans_lt ?_
  rw [abs_of_nonneg (by linarith), div_mul_eq_mul_div, div_lt_iff₀ hd]; nlinarith

/-! ## Algebra at one time -/

section algebra
variable {p : Fin n → ℝ} {s : ℝ}

theorem ksq_smul_add (c ε : ℝ) (ω b : Fin n → ℝ) : ksq p (fun i => c * (ω i + ε * b i)) s =
    c ^ 2 * (ksq p ω s + 2 * ε * crs p ω b s + ε ^ 2 * ksq p b s) := by
  simp only [ksq, crs, Finset.mul_sum, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun i _ => by ring

theorem sum_mul_vel (k k' : Fin n → ℝ) : ∑ i, k' i * vel p k s i = crs p k k' s / En p k s := by
  simp only [vel, crs, Finset.sum_div]
  exact Finset.sum_congr rfl fun i _ => by ring

theorem crs_self (k : Fin n → ℝ) : crs p k k s = ksq p k s := by simp only [crs, ksq, sq]

theorem energy_sub (hs : 0 < s) (k : Fin n → ℝ) : En p k s - ∑ i, k i * vel p k s i = 1 / En p k s := by
  have h1 := one_le_En (p := p) hs.le k
  rw [sum_mul_vel, crs_self]
  have := En_sq (p := p) hs.le k
  field_simp; linarith

/-- The Lorentz factor of a velocity near that of the momentum `k`. -/
theorem one_sub_nsq (hs : 0 < s) (k c : Fin n → ℝ) : 1 - nsq p s (fun i => vel p k s i + c i) =
    1 / En p k s ^ 2 - 2 * (∑ i, k i * c i) / En p k s - nsq p s c := by
  have h1 := one_le_En (p := p) hs.le k
  have h2 := En_sq (p := p) hs.le k
  have e : nsq p s (fun i => vel p k s i + c i) =
      ksq p k s / En p k s ^ 2 + 2 * (∑ i, k i * c i) / En p k s + nsq p s c := by
    simp only [nsq, ksq, vel, Finset.sum_div, Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    have h3 := Real.rpow_pos_of_pos hs (2 * p i)
    rw [Real.rpow_neg hs.le]
    field_simp
    ring
  rw [e]
  have : ksq p k s = En p k s ^ 2 - 1 := by linarith
  rw [this]; field_simp; ring

end algebra

/-! ## The limit -/

section limit
variable {ι : Type*} {l : Filter ι} {p : Fin n → ℝ} {κ : ι → ℝ} {ω : ι → Fin n → ℝ} {ω₀ : Fin n → ℝ}

theorem tdiv {m : Filter ι} {f g : ι → ℝ} {a b : ℝ} (hf : Tendsto f m (𝓝 a)) (hg : Tendsto g m (𝓝 b))
    (hb : b ≠ 0) : Tendsto (fun j => f j / g j) m (𝓝 (a / b)) := hf.div hg hb

theorem crs_tendsto {m : Filter ι} {S : ι → ℝ} {s : ℝ} (hs : 0 < s) (hS : Tendsto S m (𝓝 s))
    {a b : ι → Fin n → ℝ} {a₀ b₀ : Fin n → ℝ} (ha : ∀ i, Tendsto (fun j => a j i) m (𝓝 (a₀ i)))
    (hb : ∀ i, Tendsto (fun j => b j i) m (𝓝 (b₀ i))) :
    Tendsto (fun j => crs p (a j) (b j) (S j)) m (𝓝 (crs p a₀ b₀ s)) :=
  tendsto_finsetSum _ fun i _ => ((ha i).mul (hb i)).mul (hS.rpow_const (Or.inl hs.ne'))

/-- **Null limit.** Points `P = (s₀,x)` and `Q = (s₁, x + ∫ v + y/κ)`, `v` the velocity for the momentum
`κω`, `ω·y = 0`. If `y → ∫ (transverse velocity for b)`, then `κ d(P,Q) → √(A (A - b·y))` with
`A = ∫ ds/√(Σ ωᵢ² s^{-2pᵢ})`. -/
theorem null_limit (hp : ∀ i, p i < 1) (hκ : Tendsto κ l atTop)
    (hω : ∀ i, Tendsto (fun j => ω j i) l (𝓝 (ω₀ i))) (hω₀ : ω₀ ≠ 0) {y : ι → Fin n → ℝ}
    {y₀ b : Fin n → ℝ} (hy : ∀ i, Tendsto (fun j => y j i) l (𝓝 (y₀ i)))
    (hωy : ∀ᶠ j in l, ∑ i, ω j i * y j i = 0) {s₀ s₁ : ℝ} (h0 : 0 < s₀) (h1 : s₀ < s₁)
    (hb : ∀ i, ∫ s in s₀..s₁, trv p ω₀ b i s = y₀ i)
    (hpos : ∑ i, b i * y₀ i < aff p ω₀ s₀ s₁) (x : ι → Fin n → ℝ) :
    (∀ᶠ j in l, ∃ γ, TL (kas p) (pos n) γ (vc s₀ (x j)) (vc s₁ fun i => x j i +
      ((∫ s in s₀..s₁, vel p (fun i => κ j * ω j i) s i) + y j i / κ j))) ∧
    Tendsto (fun j => κ j * tsep (kas p) (pos n) (vc s₀ (x j)) (vc s₁ fun i => x j i +
      ((∫ s in s₀..s₁, vel p (fun i => κ j * ω j i) s i) + y j i / κ j))) l
      (𝓝 √(aff p ω₀ s₀ s₁ * (aff p ω₀ s₀ s₁ - ∑ i, b i * y₀ i))) := by
  have hle := h1.le
  have hd : 0 < s₁ - s₀ := sub_pos.2 h1
  have pI : ∀ s ∈ Icc s₀ s₁, 0 < s := fun s hs => h0.trans_le hs.1
  set A := aff p ω₀ s₀ s₁ with hA
  set a := ∑ i, b i * y₀ i with ha
  have hβ : ∀ s, 0 < s → 0 < √(ksq p ω₀ s) := fun s hs => Real.sqrt_pos.2 (ksq_pos hω₀ hs)
  have hA0 : 0 < A := intervalIntegral.intervalIntegral_pos_of_pos_on
    (intble (aff_continuousOn hω₀) h0 hle) (fun s hs => one_div_pos.2 (hβ s (h0.trans hs.1))) h1
  have hAa : 0 < A - a := sub_pos.2 hpos
  -- the factor `L` (called `λ` in the report)
  let L := √(A / (A - a))
  have hL : 0 < L := Real.sqrt_pos.2 (div_pos hA0 hAa)
  have hL2 : L ^ 2 * (A - a) = A := by
    rw [Real.sq_sqrt (div_pos hA0 hAa).le]; field_simp
  have hlim : √(A * (A - a)) = A / L := by
    rw [eq_div_iff hL.ne']
    have : √(A * (A - a)) = (A - a) * L := by
      rw [show A * (A - a) = ((A - a) * L) ^ 2 by rw [mul_pow, sq (A - a)]; linear_combination -(A - a) * hL2]
      exact Real.sqrt_sq (mul_pos hAa hL).le
    rw [this]; linear_combination hL2
  rw [hlim]
  let k : ι → Fin n → ℝ := fun j i => κ j * ω j i
  let k' : ι → Fin n → ℝ := fun j i => L * κ j * (ω j i + (κ j)⁻¹ * b i)
  let Δ : ι → Fin n → ℝ := fun j i => (∫ s in s₀..s₁, vel p (k j) s i) + y j i / κ j
  have hκ0 : ∀ᶠ j in l, 0 < κ j := hκ.eventually_gt_atTop 0
  -- quantities at one time, and their limits
  let e : ι → ℝ → ℝ := fun j s => √((κ j)⁻¹ ^ 2 + ksq p (ω j) s)
  let e' : ι → ℝ → ℝ := fun j s =>
    √((κ j)⁻¹ ^ 2 + L ^ 2 * (ksq p (ω j) s + 2 * (κ j)⁻¹ * crs p (ω j) b s + (κ j)⁻¹ ^ 2 * ksq p b s))
  have tε : ∀ s : ℝ, Tendsto (fun q : ι × ℝ => (κ q.1)⁻¹) (l ×ˢ 𝓝 s) (𝓝 0) := fun s =>
    (tendsto_inv_atTop_zero.comp hκ).comp tendsto_fst
  have tω : ∀ (s : ℝ) i, Tendsto (fun q : ι × ℝ => ω q.1 i) (l ×ˢ 𝓝 s) (𝓝 (ω₀ i)) := fun s i =>
    (hω i).comp tendsto_fst
  have tB : ∀ s, 0 < s → Tendsto (fun q : ι × ℝ => ksq p (ω q.1) q.2) (l ×ˢ 𝓝 s) (𝓝 (ksq p ω₀ s)) :=
    fun s hs => by
      simp only [← crs_self]; exact crs_tendsto hs tendsto_snd (tω s) (tω s)
  have tC : ∀ s, 0 < s → Tendsto (fun q : ι × ℝ => crs p (ω q.1) b q.2) (l ×ˢ 𝓝 s) (𝓝 (crs p ω₀ b s)) :=
    fun s hs => crs_tendsto hs tendsto_snd (tω s) fun _ => tendsto_const_nhds
  have tD : ∀ s, 0 < s → Tendsto (fun q : ι × ℝ => ksq p b q.2) (l ×ˢ 𝓝 s) (𝓝 (ksq p b s)) :=
    fun s hs => by
      simp only [← crs_self]
      exact crs_tendsto (a := fun _ => b) (b := fun _ => b) hs tendsto_snd (fun _ => tendsto_const_nhds)
        fun _ => tendsto_const_nhds
  have te : ∀ s, 0 < s → Tendsto (fun q : ι × ℝ => e q.1 q.2) (l ×ˢ 𝓝 s) (𝓝 √(ksq p ω₀ s)) :=
    fun s hs => by
      have := (((tε s).pow 2).add (tB s hs)).sqrt
      rwa [show (0 : ℝ) ^ 2 + ksq p ω₀ s = ksq p ω₀ s by ring] at this
  have te' : ∀ s, 0 < s → Tendsto (fun q : ι × ℝ => e' q.1 q.2) (l ×ˢ 𝓝 s) (𝓝 (L * √(ksq p ω₀ s))) :=
    fun s hs => by
      have := (((tε s).pow 2).add ((((tB s hs).add (((tε s).const_mul 2).mul (tC s hs))).add
        (((tε s).pow 2).mul (tD s hs))).const_mul (L ^ 2))).sqrt
      have e1 : √(0 ^ 2 + L ^ 2 * (ksq p ω₀ s + 2 * 0 * crs p ω₀ b s + 0 ^ 2 * ksq p b s)) =
          L * √(ksq p ω₀ s) := by
        rw [show (0 : ℝ) ^ 2 + L ^ 2 * (ksq p ω₀ s + 2 * 0 * crs p ω₀ b s + 0 ^ 2 * ksq p b s) =
          L ^ 2 * ksq p ω₀ s by ring, Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq hL.le]
      rwa [e1] at this
  have He : ∀ j s, 0 < κ j → 0 < s → En p (k j) s = κ j * e j s := fun j s hj hs => by
    have := ksq_smul_add (p := p) (s := s) (κ j) 0 (ω j) b
    simp only [zero_mul, add_zero, mul_zero, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow] at this
    simp only [En, e, k]
    rw [this, show 1 + κ j ^ 2 * ksq p (ω j) s = κ j ^ 2 * ((κ j)⁻¹ ^ 2 + ksq p (ω j) s) by field_simp,
      Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq hj.le]
  have He' : ∀ j s, 0 < κ j → 0 < s → En p (k' j) s = κ j * e' j s := fun j s hj hs => by
    simp only [En, e', k']
    rw [ksq_smul_add, show 1 + (L * κ j) ^ 2 * (ksq p (ω j) s + 2 * (κ j)⁻¹ * crs p (ω j) b s +
      (κ j)⁻¹ ^ 2 * ksq p b s) = κ j ^ 2 * ((κ j)⁻¹ ^ 2 + L ^ 2 * (ksq p (ω j) s +
      2 * (κ j)⁻¹ * crs p (ω j) b s + (κ j)⁻¹ ^ 2 * ksq p b s)) by field_simp,
      Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq hj.le]
  -- `κ ∫ 1/E'`
  have T3 : Tendsto (fun j => ∫ s in s₀..s₁, κ j * (1 / En p (k' j) s)) l (𝓝 (A / L)) := by
    have e1 : A / L = ∫ s in s₀..s₁, 1 / (L * √(ksq p ω₀ s)) := by
      rw [hA, aff, div_eq_inv_mul, ← intervalIntegral.integral_const_mul]
      congr 1; funext s; rw [one_div, one_div, mul_inv]
    rw [e1]
    refine tendsto_int hle ?_ (.of_forall fun j => ?_) fun s hs => ?_
    · exact continuousOn_const.div (continuousOn_const.mul ((ksq_continuousOn p ω₀).sqrt.mono (Icc_sub_Ioi h0)))
        fun s hs => (mul_pos hL (hβ s (pI s hs))).ne'
    · exact continuousOn_const.mul (continuousOn_const.div ((En_continuousOn p _).mono (Icc_sub_Ioi h0))
        fun s hs => (one_pos.trans_le (one_le_En (pI s hs).le _)).ne')
    · have hs := pI s hs
      refine (tdiv (tendsto_const_nhds (x := (1 : ℝ))) (te' s hs) (mul_pos hL (hβ s hs)).ne').congr' ?_
      filter_upwards [tendsto_fst.eventually hκ0, tendsto_snd.eventually (lt_mem_nhds hs)] with q h2 h3
      rw [He' _ _ h2 h3]; field_simp
  -- `κ (v - v')`
  have T2 : ∀ i, Tendsto (fun j => ∫ s in s₀..s₁, κ j * (vel p (k j) s i - vel p (k' j) s i)) l
      (𝓝 (-y₀ i)) := by
    intro i
    rw [← hb i, ← intervalIntegral.integral_neg]
    refine tendsto_int hle ((trv_continuousOn hω₀ b i).neg.mono (Icc_sub_Ioi h0)) (.of_forall fun j => ?_)
      fun s hs => ?_
    · exact continuousOn_const.mul (((vel_continuousOn p _ i).sub (vel_continuousOn p _ i)).mono (Icc_sub_Ioi h0))
    · have hs := pI s hs
      have hβs := hβ s hs
      have hL' := mul_pos hL hβs
      have tw : Tendsto (fun q : ι × ℝ => q.2 ^ (-(2 * p i))) (l ×ˢ 𝓝 s) (𝓝 (s ^ (-(2 * p i)))) :=
        tendsto_snd.rpow_const (Or.inl hs.ne')
      have t1 := (tdiv ((tω s i).mul ((tε s).add ((((tC s hs).const_mul 2).add ((tε s).mul (tD s hs))).sub
        (tε s) |>.const_mul (L ^ 2)))) ((te' s hs).add ((te s hs).const_mul L))
        (by positivity)).sub ((te s hs).const_mul (L * b i))
      have t2 := tdiv (tw.mul t1) ((te s hs).mul (te' s hs)) (by positivity)
      have e1 : s ^ (-(2 * p i)) * (ω₀ i * (0 + L ^ 2 * (2 * crs p ω₀ b s + 0 * ksq p b s - 0)) /
          (L * √(ksq p ω₀ s) + L * √(ksq p ω₀ s)) - L * b i * √(ksq p ω₀ s)) /
          (√(ksq p ω₀ s) * (L * √(ksq p ω₀ s))) = -trv p ω₀ b i s := by
        rw [trv]; field_simp; ring
      rw [e1] at t2
      refine t2.congr' ?_
      filter_upwards [tendsto_fst.eventually hκ0, tendsto_snd.eventually (lt_mem_nhds hs),
        (te s hs).eventually (lt_mem_nhds hβs), (te' s hs).eventually (lt_mem_nhds hL')] with q h2 h3 h4 h5
      have q1 := He _ _ h2 h3
      have q2 := He' _ _ h2 h3
      simp only [vel, q1, q2]
      have r1 : e q.1 q.2 ^ 2 = (κ q.1)⁻¹ ^ 2 + ksq p (ω q.1) q.2 :=
        Real.sq_sqrt (by have := ksq_nonneg (p := p) h3.le (ω q.1); positivity)
      have r2 : e' q.1 q.2 ^ 2 = (κ q.1)⁻¹ ^ 2 + L ^ 2 * (ksq p (ω q.1) q.2 +
          2 * (κ q.1)⁻¹ * crs p (ω q.1) b q.2 + (κ q.1)⁻¹ ^ 2 * ksq p b q.2) :=
        Real.sq_sqrt (Real.sqrt_pos.1 h5).le
      have r3 : (e' q.1 q.2 - L * e q.1 q.2) * (e' q.1 q.2 + L * e q.1 q.2) = (κ q.1)⁻¹ *
          ((κ q.1)⁻¹ + L ^ 2 * (2 * crs p (ω q.1) b q.2 + (κ q.1)⁻¹ * ksq p b q.2 - (κ q.1)⁻¹)) := by
        linear_combination r2 - L ^ 2 * r1
      set E := e q.1 q.2
      set E' := e' q.1 q.2
      have h6 : 0 < E' + L * E := by positivity
      have r4 : (κ q.1)⁻¹ + L ^ 2 * (2 * crs p (ω q.1) b q.2 + (κ q.1)⁻¹ * ksq p b q.2 - (κ q.1)⁻¹) =
          κ q.1 * ((E' - L * E) * (E' + L * E)) := by rw [r3]; field_simp
      rw [r4]
      simp only [k, k']
      field_simp
      ring
  -- the calibration
  let Φ : ι → ℝ := fun j => (∫ s in s₀..s₁, En p (k' j) s) - ∑ i, k' j i * Δ j i
  have hsum : ∀ j, ∑ i, k' j i * Δ j i = (∫ s in s₀..s₁, ∑ i, k' j i * vel p (k j) s i) +
      ∑ i, k' j i * (y j i / κ j) := fun j => by
    rw [intervalIntegral.integral_finsetSum fun i _ => (intble (vel_continuousOn p _ i) h0 hle).const_mul _,
      ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [intervalIntegral.integral_const_mul]; simp only [Δ]; ring
  have hsv : ∀ (_ : ι) (q q' : Fin n → ℝ), ContinuousOn (fun s => ∑ i, q i * vel p q' s i) (Ioi 0) := fun j q q' =>
    continuousOn_finsetSum _ fun i _ => continuousOn_const.mul (vel_continuousOn p _ i)
  have T1 : Tendsto (fun j => κ j * Φ j) l (𝓝 (A / L)) := by
    have t1 : Tendsto (fun j => ∫ s in s₀..s₁, κ j * (En p (k' j) s - ∑ i, k' j i * vel p (k j) s i)) l
        (𝓝 (∫ s in s₀..s₁, ((1 / (2 * L) + L / 2) * (1 / √(ksq p ω₀ s)) + L / 2 * ∑ i, b i * trv p ω₀ b i s))) := by
      refine tendsto_int hle ?_ (.of_forall fun j => ?_) fun s hs => ?_
      · exact ((continuousOn_const.mul (aff_continuousOn hω₀)).add (continuousOn_const.mul
          (continuousOn_finsetSum _ fun i _ => continuousOn_const.mul (trv_continuousOn hω₀ b i)))).mono
          (Icc_sub_Ioi h0)
      · exact continuousOn_const.mul (((En_continuousOn p _).sub (hsv j _ _)).mono (Icc_sub_Ioi h0))
      · have hs := pI s hs
        have hβs := hβ s hs
        have hL' := mul_pos hL hβs
        have hB := ksq_pos (p := p) hω₀ hs
        have hB2 : √(ksq p ω₀ s) ^ 2 = ksq p ω₀ s := Real.sq_sqrt hB.le
        have tX := ((tB s hs).add ((tε s).mul (tC s hs))).const_mul L
        have tN := (((tε s).pow 2).add (tB s hs)).add ((((((tB s hs).add (((tε s).const_mul 2).mul
          (tC s hs))).add (((tε s).pow 2).mul (tD s hs))).add ((tB s hs).mul (tD s hs))).sub
          ((tC s hs).pow 2)).const_mul (L ^ 2))
        have hden : 0 < √(ksq p ω₀ s) * (√(ksq p ω₀ s) * (L * √(ksq p ω₀ s)) + L * (ksq p ω₀ s + 0 * crs p ω₀ b s)) := by
          rw [zero_mul, add_zero]; positivity
        have tden := (te s hs).mul (((te s hs).mul (te' s hs)).add tX)
        have t2 := tdiv tN tden hden.ne'
        have e1 : (0 ^ 2 + ksq p ω₀ s + L ^ 2 * (ksq p ω₀ s + 2 * 0 * crs p ω₀ b s + 0 ^ 2 * ksq p b s +
            ksq p ω₀ s * ksq p b s - crs p ω₀ b s ^ 2)) / (√(ksq p ω₀ s) * (√(ksq p ω₀ s) *
            (L * √(ksq p ω₀ s)) + L * (ksq p ω₀ s + 0 * crs p ω₀ b s))) =
            (1 / (2 * L) + L / 2) * (1 / √(ksq p ω₀ s)) + L / 2 * ∑ i, b i * trv p ω₀ b i s := by
          have e2 : ∑ i, b i * trv p ω₀ b i s = ksq p b s / √(ksq p ω₀ s) -
              crs p ω₀ b s ^ 2 / √(ksq p ω₀ s) ^ 3 := by
            have a1 : ksq p b s / √(ksq p ω₀ s) = ∑ i, b i ^ 2 * s ^ (-(2 * p i)) / √(ksq p ω₀ s) := by
              rw [ksq, Finset.sum_div]
            have a2 : crs p ω₀ b s ^ 2 / √(ksq p ω₀ s) ^ 3 = ∑ i, ω₀ i * b i * s ^ (-(2 * p i)) *
                (crs p ω₀ b s / √(ksq p ω₀ s) ^ 3) := by
              rw [← Finset.sum_mul, ← crs]; ring
            rw [a1, a2, ← Finset.sum_sub_distrib]
            refine Finset.sum_congr rfl fun i _ => ?_
            rw [trv]; ring
          rw [e2]
          generalize √(ksq p ω₀ s) = β at hβs hB2 ⊢
          rw [← hB2]
          field_simp
          ring
        rw [e1] at t2
        refine t2.congr' ?_
        filter_upwards [tendsto_fst.eventually hκ0, tendsto_snd.eventually (lt_mem_nhds hs),
          (te s hs).eventually (lt_mem_nhds hβs), (te' s hs).eventually (lt_mem_nhds hL'),
          tden.eventually (lt_mem_nhds hden)] with q h2 h3 h4 h5 h6
        have q1 := He _ _ h2 h3
        have q2 := He' _ _ h2 h3
        have r1 : e q.1 q.2 ^ 2 = (κ q.1)⁻¹ ^ 2 + ksq p (ω q.1) q.2 :=
          Real.sq_sqrt (by have := ksq_nonneg (p := p) h3.le (ω q.1); positivity)
        have r2 : e' q.1 q.2 ^ 2 = (κ q.1)⁻¹ ^ 2 + L ^ 2 * (ksq p (ω q.1) q.2 +
            2 * (κ q.1)⁻¹ * crs p (ω q.1) b q.2 + (κ q.1)⁻¹ ^ 2 * ksq p b q.2) :=
          Real.sq_sqrt (Real.sqrt_pos.1 h5).le
        have r3 : crs p (k q.1) (k' q.1) q.2 = L * κ q.1 * κ q.1 *
            (ksq p (ω q.1) q.2 + (κ q.1)⁻¹ * crs p (ω q.1) b q.2) := by
          simp only [crs, ksq, k, k', Finset.mul_sum, ← Finset.sum_add_distrib]
          exact Finset.sum_congr rfl fun i _ => by ring
        rw [sum_mul_vel, r3, q1, q2]
        set E := e q.1 q.2
        set E' := e' q.1 q.2
        set X := L * (ksq p (ω q.1) q.2 + (κ q.1)⁻¹ * crs p (ω q.1) b q.2) with hX
        have h7 : 0 < E * E' + X := (mul_pos_iff_of_pos_left h4).1 h6
        have r4 : (κ q.1)⁻¹ ^ 2 + ksq p (ω q.1) q.2 + L ^ 2 * (ksq p (ω q.1) q.2 +
            2 * (κ q.1)⁻¹ * crs p (ω q.1) b q.2 + (κ q.1)⁻¹ ^ 2 * ksq p b q.2 +
            ksq p (ω q.1) q.2 * ksq p b q.2 - crs p (ω q.1) b q.2 ^ 2) =
            κ q.1 ^ 2 * ((E * E' - X) * (E * E' + X)) := by
          have r5 : (E * E' - X) * (E * E' + X) = E ^ 2 * E' ^ 2 - X ^ 2 := by ring
          rw [r5, r1, r2, hX]; field_simp; ring
        rw [r4]
        have e3 : L * κ q.1 * κ q.1 * (ksq p (ω q.1) q.2 + (κ q.1)⁻¹ * crs p (ω q.1) b q.2) =
            κ q.1 * κ q.1 * X := by rw [hX]; ring
        rw [e3]
        field_simp
    have t2 : Tendsto (fun j => L * ∑ i, b i * y j i) l (𝓝 (L * a)) :=
      (tendsto_finsetSum _ fun i _ => (hy i).const_mul (b i)).const_mul L
    have e1 : (∫ s in s₀..s₁, ((1 / (2 * L) + L / 2) * (1 / √(ksq p ω₀ s)) +
        L / 2 * ∑ i, b i * trv p ω₀ b i s)) - L * a = A / L := by
      have i1 := (intble (aff_continuousOn (p := p) hω₀) h0 hle).const_mul (1 / (2 * L) + L / 2)
      have i2 : ∀ i ∈ Finset.univ, IntervalIntegrable (fun s => b i * trv p ω₀ b i s) volume s₀ s₁ :=
        fun i _ => (intble (trv_continuousOn hω₀ b i) h0 hle).const_mul _
      have i3 : IntervalIntegrable (fun s => ∑ i, b i * trv p ω₀ b i s) volume s₀ s₁ :=
        intble (continuousOn_finsetSum _ fun i _ => continuousOn_const.mul (trv_continuousOn hω₀ b i)) h0 hle
      rw [intervalIntegral.integral_add i1 (i3.const_mul _), intervalIntegral.integral_const_mul,
        intervalIntegral.integral_const_mul, intervalIntegral.integral_finsetSum i2]
      simp only [intervalIntegral.integral_const_mul, hb]
      rw [← ha, show (∫ s in s₀..s₁, 1 / √(ksq p ω₀ s)) = A from rfl]
      field_simp
      linear_combination hL2
    rw [← e1]
    refine (t1.sub t2).congr' ?_
    filter_upwards [hκ0, hωy] with j hj hjy
    have i1 := intble (En_continuousOn p (k' j)) h0 hle
    have i2 := intble (hsv j (k' j) (k j)) h0 hle
    rw [intervalIntegral.integral_const_mul, intervalIntegral.integral_sub i1 i2]
    simp only [Φ]; rw [hsum]
    have : ∑ i, k' j i * (y j i / κ j) = (κ j)⁻¹ * (L * ∑ i, b i * y j i) := by
      have e2 : ∀ i, k' j i * (y j i / κ j) = L * (ω j i * y j i) + (κ j)⁻¹ * (L * (b i * y j i)) := fun i => by
        simp only [k']; field_simp
      simp only [e2, Finset.sum_add_distrib, ← Finset.mul_sum, hjy]; ring
    rw [this]; field_simp; ring
  -- the correction of the velocity
  let err : ι → Fin n → ℝ := fun j i => Δ j i - ∫ s in s₀..s₁, vel p (k' j) s i
  have E1 : ∀ i, Tendsto (fun j => κ j * err j i) l (𝓝 0) := fun i => by
    have := (T2 i).add (hy i)
    rw [neg_add_cancel] at this
    refine this.congr' ?_
    filter_upwards [hκ0] with j hj
    rw [intervalIntegral.integral_const_mul, intervalIntegral.integral_sub
      (intble (vel_continuousOn p _ i) h0 hle) (intble (vel_continuousOn p _ i) h0 hle)]
    simp only [err, Δ]; field_simp; ring
  have E2 : Tendsto (fun j => κ j * ∑ i, k' j i * err j i) l (𝓝 0) := by
    have := T3.sub T1
    rw [sub_self] at this
    refine this.congr fun j => ?_
    have e1 : ∑ i, k' j i * err j i = ∑ i, k' j i * Δ j i - ∫ s in s₀..s₁, ∑ i, k' j i * vel p (k' j) s i := by
      rw [intervalIntegral.integral_finsetSum fun i _ => (intble (vel_continuousOn p _ i) h0 hle).const_mul _,
        ← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [intervalIntegral.integral_const_mul]; simp only [err]; ring
    have e2 : ∫ s in s₀..s₁, 1 / En p (k' j) s = (∫ s in s₀..s₁, En p (k' j) s) -
        ∫ s in s₀..s₁, ∑ i, k' j i * vel p (k' j) s i := by
      rw [← intervalIntegral.integral_sub (intble (En_continuousOn p _) h0 hle) (intble (hsv j _ _) h0 hle)]
      refine intervalIntegral.integral_congr fun s hs => ?_
      rw [uIcc_of_le hle] at hs
      exact (energy_sub (pI s hs) _).symm
    rw [intervalIntegral.integral_const_mul, e1, e2]; simp only [Φ]; ring
  let u : ι → ℝ → Fin n → ℝ := fun j s i => vel p (k' j) s i + err j i / (s₁ - s₀)
  have hu : ∀ j i, ContinuousOn (fun s => u j s i) (Ioi 0) := fun j i =>
    (vel_continuousOn p _ i).add continuousOn_const
  have hut : ∀ j i, ∫ s in s₀..s₁, u j s i = Δ j i := fun j i => by
    rw [intervalIntegral.integral_add (intble (vel_continuousOn p _ i) h0 hle) intervalIntegrable_const,
      intervalIntegral.integral_const, smul_eq_mul, mul_div_cancel₀ _ hd.ne']
    simp only [err]; ring
  have TN : ∀ s, 0 < s → Tendsto (fun q : ι × ℝ => κ q.1 ^ 2 * (1 - nsq p q.2 (u q.1 q.2))) (l ×ˢ 𝓝 s)
      (𝓝 ((1 / (L * √(ksq p ω₀ s))) ^ 2)) := by
    intro s hs
    have hL' := mul_pos hL (hβ s hs)
    have t1 := tdiv (tendsto_const_nhds (x := (1 : ℝ))) (te' s hs) hL'.ne'
    have t2 : Tendsto (fun q : ι × ℝ => κ q.1 * ∑ i, k' q.1 i * err q.1 i) (l ×ˢ 𝓝 s) (𝓝 0) :=
      E2.comp tendsto_fst
    have t3 : Tendsto (fun q : ι × ℝ => ∑ i, q.2 ^ (2 * p i) * ((κ q.1 * err q.1 i) / (s₁ - s₀)) ^ 2)
        (l ×ˢ 𝓝 s) (𝓝 (∑ i, s ^ (2 * p i) * (0 / (s₁ - s₀)) ^ 2)) :=
      tendsto_finsetSum _ fun i _ => (tendsto_snd.rpow_const (Or.inl hs.ne')).mul
        ((((E1 i).comp tendsto_fst).div_const _).pow 2)
    have t4 := ((t1.pow 2).sub (((t2.const_mul (2 / (s₁ - s₀))).mul t1))).sub t3
    have e1 : (1 / (L * √(ksq p ω₀ s))) ^ 2 - 2 / (s₁ - s₀) * 0 * (1 / (L * √(ksq p ω₀ s))) -
        ∑ i, s ^ (2 * p i) * (0 / (s₁ - s₀)) ^ 2 = (1 / (L * √(ksq p ω₀ s))) ^ 2 := by simp
    rw [e1] at t4
    refine t4.congr' ?_
    filter_upwards [tendsto_fst.eventually hκ0, tendsto_snd.eventually (lt_mem_nhds hs),
      (te' s hs).eventually (lt_mem_nhds hL')] with q h2 h3 h5
    simp only [u]
    rw [one_sub_nsq h3, He' _ _ h2 h3]
    have e2 : ∑ i, k' q.1 i * (err q.1 i / (s₁ - s₀)) = (∑ i, k' q.1 i * err q.1 i) / (s₁ - s₀) := by
      rw [Finset.sum_div]; exact Finset.sum_congr rfl fun i _ => by ring
    have e3 : ∑ i, q.2 ^ (2 * p i) * ((κ q.1 * err q.1 i) / (s₁ - s₀)) ^ 2 =
        κ q.1 ^ 2 * nsq p q.2 fun i => err q.1 i / (s₁ - s₀) := by
      rw [nsq, Finset.mul_sum]; exact Finset.sum_congr rfl fun i _ => by ring
    rw [e2, e3]; field_simp
  have hev : ∀ᶠ j in l, ∀ s ∈ Icc s₀ s₁, nsq p s (u j s) < 1 := by
    have := eventually_forall (l := l) (isCompact_Icc (a := s₀) (b := s₁))
      (P := fun j s => 0 < κ j ^ 2 * (1 - nsq p s (u j s))) fun s hs =>
        (TN s (pI s hs)).eventually (lt_mem_nhds (by have := mul_pos hL (hβ s (pI s hs)); positivity))
    filter_upwards [this, hκ0] with j hj hj0 s hs
    have := (mul_pos_iff_of_pos_left (pow_pos hj0 2)).1 (hj s hs)
    linarith
  have hcurve : ∀ᶠ j in l, ∃ γ, TL (kas p) (pos n) γ (vc s₀ (x j)) (vc s₁ fun i => x j i + Δ j i) ∧
      length (kas p) (fun _ => 1) γ = ∫ s in s₀..s₁, √(1 - nsq p s (u j s)) := by
    filter_upwards [hev] with j hj
    obtain ⟨γ, h2, h3⟩ := graph h0 h1 (x j) (hu j) hj
    simp only [hut] at h2
    exact ⟨γ, h2, h3⟩
  have T4 : Tendsto (fun j => ∫ s in s₀..s₁, κ j * √(1 - nsq p s (u j s))) l (𝓝 (A / L)) := by
    have e1 : A / L = ∫ s in s₀..s₁, 1 / (L * √(ksq p ω₀ s)) := by
      rw [hA, aff, div_eq_inv_mul, ← intervalIntegral.integral_const_mul]
      congr 1; funext s; rw [one_div, one_div, mul_inv]
    rw [e1]
    refine tendsto_int hle ?_ (.of_forall fun j => ?_) fun s hs => ?_
    · exact continuousOn_const.div (continuousOn_const.mul ((ksq_continuousOn p ω₀).sqrt.mono (Icc_sub_Ioi h0)))
        fun s hs => (mul_pos hL (hβ s (pI s hs))).ne'
    · refine continuousOn_const.mul (ContinuousOn.sqrt ?_)
      exact (continuousOn_const.sub (continuousOn_finsetSum _ fun i _ =>
        (continuousOn_id.rpow_const fun _ hs => Or.inl (ne_of_gt hs)).mul ((hu j i).pow 2))).mono (Icc_sub_Ioi h0)
    · have hs := pI s hs
      have hL' := mul_pos hL (hβ s hs)
      have := (TN s hs).sqrt
      rw [Real.sqrt_sq (one_div_pos.2 hL').le] at this
      refine this.congr' ?_
      filter_upwards [tendsto_fst.eventually hκ0] with q h2
      rw [Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq h2.le]
  refine ⟨hcurve.mono fun j ⟨γ, hγ, _⟩ => ⟨γ, hγ⟩, ?_⟩
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' T4 T1 ?_ ?_
  · filter_upwards [hcurve, hκ0] with j ⟨γ, hγ, hl⟩ hj
    rw [intervalIntegral.integral_const_mul, ← hl]
    exact mul_le_mul_of_nonneg_left (kas_le_tsep hp hγ) hj.le
  · filter_upwards [hcurve, hκ0] with j ⟨γ, hγ, _⟩ hj
    refine mul_le_mul_of_nonneg_left ((kas_tsep_le hp (k' j) ⟨γ, hγ⟩).trans (le_of_eq ?_)) hj.le
    have i0 := En_integrable hp (k' j) s₀ h0
    simp only [Sk, vc_zero, vc_succ, Φ]
    rw [← intervalIntegral.integral_add_adjacent_intervals i0 (intble (En_continuousOn p _) h0 hle)]
    simp only [mul_add, Finset.sum_add_distrib]; ring

end limit

end Flrw.Gen

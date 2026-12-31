import Flrw.PlaneWave

/-! # Homothety, geodesics from the big bang, and momenta for `-dt² + Σ t^{2pᵢ} dxᵢ²` -/

open Set Filter Topology Rigidity MeasureTheory

namespace Flrw.Gen

variable {n : ℕ} {p : Fin n → ℝ}

/-- Chronological relation of `-dt² + Σ t^{2pᵢ} dxᵢ²`. -/
def Chr (p : Fin n → ℝ) (x y : V n) : Prop := ∃ γ, TL (kas p) (pos n) γ x y

theorem Chr.trans {x y z : V n} (h : Chr p x y) (h' : Chr p y z) : Chr p x z := by
  obtain ⟨γ, hγ⟩ := h; obtain ⟨γ', hγ'⟩ := h'
  obtain ⟨β, hβ, _⟩ := hγ.trans hγ'
  exact ⟨β, hβ⟩

theorem Chr.pos_right {x y : V n} (h : Chr p x y) : y ∈ pos n := by
  obtain ⟨γ, hγ⟩ := h; exact hγ.tgt ▸ hγ.mem 1 (by simp)

/-! ## Homothety -/

/-- `(t,x) ↦ (T t, aᵢ + T^{1-pᵢ} xᵢ)`. -/
noncomputable def hm (p : Fin n → ℝ) (T : ℝ) (a : Fin n → ℝ) (z : V n) : V n :=
  vc (T * z 0) fun i => a i + T ^ (1 - p i) * z i.succ

/-- The translation part of the inverse. -/
noncomputable def ainv (p : Fin n → ℝ) (T : ℝ) (a : Fin n → ℝ) : Fin n → ℝ := fun i => -(T⁻¹ ^ (1 - p i) * a i)

theorem hm_inv {T : ℝ} (hT : 0 < T) (a : Fin n → ℝ) (z : V n) :
    hm p T⁻¹ (ainv p T a) (hm p T a z) = z := by
  funext i
  refine Fin.cases ?_ (fun i => ?_) i
  · simp only [hm, vc_zero]; field_simp
  · simp only [hm, vc_succ, ainv]
    have : T⁻¹ ^ (1 - p i) * T ^ (1 - p i) = 1 := by
      rw [← Real.mul_rpow (inv_pos.2 hT).le hT.le, inv_mul_cancel₀ hT.ne', Real.one_rpow]
    linear_combination z i.succ * this

theorem hm_inv' {T : ℝ} (hT : 0 < T) (a : Fin n → ℝ) (z : V n) :
    hm p T a (hm p T⁻¹ (ainv p T a) z) = z := by
  funext i
  refine Fin.cases ?_ (fun i => ?_) i
  · simp only [hm, vc_zero]; field_simp
  · simp only [hm, vc_succ, ainv]
    have : T⁻¹ ^ (1 - p i) * T ^ (1 - p i) = 1 := by
      rw [← Real.mul_rpow (inv_pos.2 hT).le hT.le, inv_mul_cancel₀ hT.ne', Real.one_rpow]
    linear_combination (z i.succ - a i) * this

theorem hm_good {T : ℝ} (hT : 0 < T) (a : Fin n → ℝ) {z : V n} (hz : z ∈ pos n) :
    ContDiffAt ℝ 1 (hm p T a) z ∧ hm p T a z ∈ pos n ∧ ∀ v, FutAt (kas p) z v →
      FutAt (kas p) (hm p T a z) (fderiv ℝ (hm p T a) z v) ∧
      (1 : ℝ) * √(-kas p (hm p T a z) (fderiv ℝ (hm p T a) z v) (fderiv ℝ (hm p T a) z v)) =
        T * (1 * √(-kas p z v v)) := by
  have hz0 : 0 < z 0 := hz
  let π : Fin (n + 1) → V n →L[ℝ] ℝ := fun i => ContinuousLinearMap.proj (R := ℝ) (φ := fun _ => ℝ) i
  let c : Fin (n + 1) → ℝ := Fin.cons T fun i => T ^ (1 - p i)
  let A : V n →L[ℝ] V n := ContinuousLinearMap.pi fun i => c i • π i
  have hA : hm p T a = fun z => vc 0 a + A z := by
    funext z i
    refine Fin.cases ?_ (fun i => ?_) i
    · simp [hm, A, c, π]
    · simp [hm, A, c, π]
  have hd : fderiv ℝ (hm p T a) z = A := by rw [hA]; exact (A.hasFDerivAt.const_add _).fderiv
  have e0 : ∀ v, A v 0 = T * v 0 := fun v => by simp [A, c, π]
  have es : ∀ v (i : Fin n), A v i.succ = T ^ (1 - p i) * v i.succ := fun v i => by simp [A, c, π]
  have hk : ∀ v, kas p (hm p T a z) (A v) (A v) = T ^ 2 * kas p z v v := fun v => by
    rw [kas_self, kas_self, e0, nsq, nsq, mul_add, Finset.mul_sum]
    congr 1
    · ring
    · refine Finset.sum_congr rfl fun i _ => ?_
      rw [es]
      have h1 : (hm p T a z) 0 = T * z 0 := rfl
      have h2 : T ^ (2 * p i) * (T ^ (1 - p i)) ^ 2 = T ^ 2 := by
        rw [← Real.rpow_natCast (T ^ (1 - p i)), ← Real.rpow_mul hT.le, ← Real.rpow_add hT,
          ← Real.rpow_natCast T]
        congr 1; push_cast; ring
      rw [h1, Real.mul_rpow hT.le hz0.le]
      linear_combination z 0 ^ (2 * p i) * v i.succ ^ 2 * h2
  refine ⟨?_, mul_pos hT hz0, fun v hv => ?_⟩
  · rw [hA]; exact contDiffAt_const.add A.contDiff.contDiffAt
  · rw [hd, FutAt, hk, e0]
    refine ⟨⟨mul_pos hT hv.1, mul_neg_of_pos_of_neg (by positivity) hv.2⟩, ?_⟩
    rw [← mul_neg, Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq hT.le]; ring

theorem Chr.hm {T : ℝ} (hT : 0 < T) (a : Fin n → ℝ) {x y : V n} (h : Chr p x y) :
    Chr p (hm p T a x) (hm p T a y) := by
  obtain ⟨γ, hγ⟩ := h
  exact ⟨_, hγ.map (fun t ht => (hm_good hT a (hγ.mem t ht)).1) (fun t ht => (hm_good hT a (hγ.mem t ht)).2.1)
    fun t ht v hv => ((hm_good hT a (hγ.mem t ht)).2.2 v hv).1⟩

theorem tsep_hm (hp : ∀ i, p i < 1) {T : ℝ} (hT : 0 < T) (a : Fin n → ℝ) (x y : V n) :
    tsep (kas p) (pos n) (hm p T a x) (hm p T a y) = T * tsep (kas p) (pos n) x y := by
  have hT' := inv_pos.2 hT
  exact (sep_transport (g := kas p) (g' := kas p) (U := pos n) (U' := pos n) (R := pos n) (R' := pos n)
    (Ω := fun _ => 1) (Ω' := fun _ => 1) (φ := hm p T a) (ψ := hm p T⁻¹ (ainv p T a)) (x := x) (y := y) hT
    (fun γ hγ => kas_length_le hp 0 hγ) (fun γ hγ => hγ.mem) (fun γ hγ => hγ.mem)
    (fun z hz => hm_good hT a hz) (fun z hz => hm_good hT' _ hz) (hm_inv hT a x) (hm_inv hT a y)
    (fun _ _ => zero_le_one)).2

theorem hm_continuous (T : ℝ) (a : Fin n → ℝ) : Continuous (hm p T a) := by
  refine continuous_pi fun i => ?_
  refine Fin.cases ?_ (fun i => ?_) i
  · exact continuous_const.mul (continuous_apply 0)
  · exact continuous_const.add (continuous_const.mul (continuous_apply i.succ))

/-! ## Geodesics -/

theorem vel_nsq {s : ℝ} (hs : 0 < s) (k : Fin n → ℝ) : 1 - nsq p s (vel p k s) = (1 / En p k s) ^ 2 := by
  have := one_sub_nsq (p := p) hs k 0
  simp only [Pi.zero_apply, add_zero, mul_zero, Finset.sum_const_zero, zero_div, sub_zero] at this
  rw [show nsq p s 0 = 0 by simp [nsq], sub_zero] at this
  rw [this]; ring

theorem abs_vel_le {s : ℝ} (hs : 0 < s) (k : Fin n → ℝ) (i : Fin n) : |vel p k s i| ≤ s ^ (-p i) := by
  have h1 := one_le_En (p := p) hs.le k
  have h2 : 0 < En p k s := by linarith
  have h3 := Real.rpow_pos_of_pos hs (-p i)
  have e : s ^ (-(2 * p i)) = s ^ (-p i) * s ^ (-p i) := by rw [← Real.rpow_add hs]; congr 1; ring
  rw [vel, abs_div, abs_of_pos h2, div_le_iff₀ h2, abs_mul, e, abs_of_pos (mul_pos h3 h3)]
  have h4 : |k i| * s ^ (-p i) ≤ En p k s := by
    refine Real.le_sqrt_of_sq_le ?_
    have : k i ^ 2 * s ^ (-(2 * p i)) ≤ ksq p k s :=
      Finset.single_le_sum (f := fun i => k i ^ 2 * s ^ (-(2 * p i)))
        (fun _ _ => mul_nonneg (sq_nonneg _) (Real.rpow_nonneg hs.le _)) (Finset.mem_univ i)
    rw [mul_pow, sq_abs, sq (s ^ (-p i)), ← e]; linarith
  nlinarith

/-- The geodesic with momentum `k` through `(t₀,x)`. -/
noncomputable def geo (p k : Fin n → ℝ) (t₀ : ℝ) (x : Fin n → ℝ) (t : ℝ) : V n :=
  vc t fun i => x i + ∫ s in t₀..t, vel p k s i

theorem geo_spec (hp : ∀ i, p i < 1) (k : Fin n → ℝ) {t₀ : ℝ} (h0 : 0 < t₀) (x : Fin n → ℝ) {t t' : ℝ}
    (ht : 0 < t) (htt : t < t') : Chr p (geo p k t₀ x t) (geo p k t₀ x t') ∧
      tsep (kas p) (pos n) (geo p k t₀ x t) (geo p k t₀ x t') = ∫ s in t..t', 1 / En p k s := by
  have ii : ∀ i {a b : ℝ}, 0 < a → 0 < b → IntervalIntegrable (fun s => vel p k s i) volume a b :=
    fun i {a b} ha hb => ((vel_continuousOn p k i).mono fun s (hs : s ∈ uIcc a b) =>
      (lt_min ha hb).trans_le hs.1).intervalIntegrable
  obtain ⟨γ, hγ, hl⟩ := graph (p := p) ht htt (fun i => x i + ∫ s in t₀..t, vel p k s i)
    (u := fun s i => vel p k s i) (vel_continuousOn p k) fun s hs => by
      have h1 := vel_nsq (p := p) (ht.trans_le hs.1) k
      have h2 : 0 < 1 / En p k s := one_div_pos.2 (one_pos.trans_le (one_le_En (ht.trans_le hs.1).le k))
      have := pow_pos h2 2
      linarith
  have e : (vc t' fun i => (x i + ∫ s in t₀..t, vel p k s i) + ∫ s in t..t', vel p k s i) = geo p k t₀ x t' := by
    rw [geo]; congr 1; funext i
    rw [add_assoc, intervalIntegral.integral_add_adjacent_intervals (ii i h0 ht) (ii i ht (ht.trans htt))]
  rw [e] at hγ
  change TL (kas p) (pos n) γ (geo p k t₀ x t) (geo p k t₀ x t') at hγ
  have hl' : length (kas p) (fun _ => 1) γ = ∫ s in t..t', 1 / En p k s := by
    rw [hl]
    refine intervalIntegral.integral_congr fun s hs => ?_
    rw [uIcc_of_le htt.le] at hs
    have hs0 := ht.trans_le hs.1
    change √(1 - nsq p s (vel p k s)) = _
    rw [vel_nsq hs0, Real.sqrt_sq (one_div_pos.2 (one_pos.trans_le (one_le_En hs0.le k))).le]
  refine ⟨⟨γ, hγ⟩, le_antisymm ?_ (hl' ▸ kas_le_tsep hp hγ)⟩
  refine (kas_tsep_le hp k ⟨γ, hγ⟩).trans (le_of_eq ?_)
  rw [← e]
  simp only [Sk, geo, vc_zero, vc_succ, mul_add, Finset.sum_add_distrib]
  rw [← intervalIntegral.integral_add_adjacent_intervals (En_integrable hp k t ht)
    (intble (En_continuousOn p k) ht htt.le)]
  have e2 : ∫ s in t..t', 1 / En p k s = (∫ s in t..t', En p k s) - ∑ i, k i * ∫ s in t..t', vel p k s i := by
    simp only [← intervalIntegral.integral_const_mul]
    rw [← intervalIntegral.integral_finsetSum fun i _ => (ii i ht (ht.trans htt)).const_mul _,
      ← intervalIntegral.integral_sub (intble (En_continuousOn p k) ht htt.le) (g := fun s => ∑ i, k i * vel p k s i)
        (intble (continuousOn_finsetSum _ fun i _ => continuousOn_const.mul (vel_continuousOn p k i)) ht htt.le)]
    refine intervalIntegral.integral_congr fun s hs => ?_
    rw [uIcc_of_le htt.le] at hs
    exact (energy_sub (ht.trans_le hs.1) k).symm
  rw [e2]; ring

/-! ## Perturbed geodesics -/

theorem vel_add_continuousAt {q : (Fin n → ℝ) × ((Fin n → ℝ) × ℝ)} (hq : 0 < q.2.2) :
    ContinuousAt (fun q : (Fin n → ℝ) × ((Fin n → ℝ) × ℝ) =>
      nsq p q.2.2 fun i => vel p q.2.1 q.2.2 i + q.1 i) q := by
  have hs : ∀ c : ℝ, ContinuousAt (fun q : (Fin n → ℝ) × ((Fin n → ℝ) × ℝ) => q.2.2 ^ c) q := fun c =>
    (continuous_snd.comp continuous_snd).continuousAt.rpow_const (Or.inl hq.ne')
  have hk : ∀ i, ContinuousAt (fun q : (Fin n → ℝ) × ((Fin n → ℝ) × ℝ) => q.2.1 i) q := fun i =>
    ((continuous_apply i).comp (continuous_fst.comp continuous_snd)).continuousAt
  have hc : ∀ i, ContinuousAt (fun q : (Fin n → ℝ) × ((Fin n → ℝ) × ℝ) => q.1 i) q := fun i =>
    ((continuous_apply i).comp continuous_fst).continuousAt
  have hE : ContinuousAt (fun q : (Fin n → ℝ) × ((Fin n → ℝ) × ℝ) => En p q.2.1 q.2.2) q :=
    (continuousAt_const.add (tendsto_finsetSum _ fun i _ => ((hk i).pow 2).mul (hs _))).sqrt
  exact tendsto_finsetSum _ fun i _ => (hs _).mul ((((hk i).mul (hs _)).div hE
    (one_pos.trans_le (one_le_En hq.le _)).ne').add (hc i) |>.pow 2)

/-- A small constant change of the velocity of a geodesic keeps it timelike, uniformly for bounded
momenta. -/
theorem vel_perturb {s₀ s₁ : ℝ} (h0 : 0 < s₀) (K : ℝ) : ∃ δ > 0, ∀ c : Fin n → ℝ, (∀ i, |c i| ≤ δ) →
    ∀ k : Fin n → ℝ, (∀ i, |k i| ≤ K) → ∀ s ∈ Icc s₀ s₁, nsq p s (fun i => vel p k s i + c i) < 1 := by
  have hK : IsCompact ((Metric.closedBall (0 : Fin n → ℝ) |K|) ×ˢ Icc s₀ s₁) :=
    (isCompact_closedBall _ _).prod isCompact_Icc
  have := eventually_forall (l := 𝓝 (0 : Fin n → ℝ)) hK
    (P := fun c q => nsq p q.2 (fun i => vel p q.1 q.2 i + c i) < 1) fun q hq => by
      have hq0 : 0 < q.2 := h0.trans_le hq.2.1
      have h1 := vel_add_continuousAt (p := p) (q := ((0 : Fin n → ℝ), q)) hq0
      have h2 : nsq p q.2 (fun i => vel p q.1 q.2 i + (0 : Fin n → ℝ) i) < 1 := by
        simp only [Pi.zero_apply, add_zero]
        have h3 := vel_nsq (p := p) hq0 q.1
        have h4 : 0 < 1 / En p q.1 q.2 := one_div_pos.2 (one_pos.trans_le (one_le_En hq0.le _))
        have := pow_pos h4 2
        change nsq p q.2 (vel p q.1 q.2) < 1
        linarith
      rw [← nhds_prod_eq]
      exact h1.eventually (gt_mem_nhds h2)
  obtain ⟨δ, hδ, h⟩ := Metric.eventually_nhds_iff.1 this
  refine ⟨δ / 2, half_pos hδ, fun c hc k hk s hs => ?_⟩
  refine h (y := c) ?_ (k, s) ⟨?_, hs⟩
  · rw [dist_zero_right]
    exact ((pi_norm_le_iff_of_nonneg (half_pos hδ).le).2 fun i => by simpa using hc i).trans_lt (by linarith)
  · rw [mem_closedBall_zero_iff]
    exact (pi_norm_le_iff_of_nonneg (abs_nonneg _)).2 fun i => (hk i).trans (le_abs_self K)

/-- Points near a geodesic are reached from its earlier points. -/
theorem chr_near {k : Fin n → ℝ} {s₀ s₁ : ℝ} (h0 : 0 < s₀) (h1 : s₀ < s₁) {c : Fin n → ℝ}
    (hc : ∀ s ∈ Icc s₀ s₁, nsq p s (fun i => vel p k s i + c i) < 1) (x y : Fin n → ℝ)
    (hy : ∀ i, y i = x i + (∫ s in s₀..s₁, vel p k s i) + c i * (s₁ - s₀)) : Chr p (vc s₀ x) (vc s₁ y) := by
  obtain ⟨γ, hγ, _⟩ := graph (p := p) h0 h1 x (u := fun s i => vel p k s i + c i)
    (fun i => (vel_continuousOn p k i).add continuousOn_const) hc
  refine ⟨γ, ?_⟩
  convert hγ using 2
  funext i
  rw [hy, intervalIntegral.integral_add (intble (vel_continuousOn p k i) h0 h1.le) intervalIntegrable_const,
    intervalIntegral.integral_const, smul_eq_mul]
  ring

/-! ## The big bang -/

theorem vel_integrable (hp : ∀ i, p i < 1) (k : Fin n → ℝ) (i : Fin n) {t : ℝ} (ht : 0 < t) :
    IntervalIntegrable (fun s => vel p k s i) volume 0 t := by
  refine (rpow_neg_integrable hp i t).mono_fun ?_ ?_
  · rw [uIoc_of_le ht.le]
    exact ((vel_continuousOn p k i).mono fun s (hs : s ∈ Ioc 0 t) => hs.1).aestronglyMeasurable measurableSet_Ioc
  · rw [uIoc_of_le ht.le]
    filter_upwards [ae_restrict_mem measurableSet_Ioc] with s hs
    rw [Real.norm_eq_abs, Real.norm_of_nonneg (Real.rpow_nonneg hs.1.le _)]
    exact abs_vel_le hs.1 k i

/-- The geodesic from `(0,0)` with momentum `k`. -/
noncomputable def geo0 (p k : Fin n → ℝ) (t : ℝ) : V n := vc t fun i => ∫ s in (0 : ℝ)..t, vel p k s i

theorem geo0_eq (hp : ∀ i, p i < 1) (k : Fin n → ℝ) {t₀ t : ℝ} (h0 : 0 < t₀) (ht : 0 < t) :
    geo0 p k t = geo p k t₀ (fun i => ∫ s in (0 : ℝ)..t₀, vel p k s i) t := by
  rw [geo, geo0]; congr 1; funext i
  rw [intervalIntegral.integral_add_adjacent_intervals (vel_integrable hp k i h0)
    ((vel_integrable hp k i h0).symm.trans (vel_integrable hp k i ht))]

theorem geo0_chr (hp : ∀ i, p i < 1) (k : Fin n → ℝ) {t t' : ℝ} (ht : 0 < t) (htt : t < t') :
    Chr p (geo0 p k t) (geo0 p k t') := by
  rw [geo0_eq hp k ht ht, geo0_eq hp k ht (ht.trans htt)]
  exact (geo_spec hp k ht _ ht htt).1

theorem prim_tendsto_zero {f : ℝ → ℝ} (hf : IntervalIntegrable f volume 0 1) {τ : ℝ → ℝ}
    (hτ : Tendsto τ (𝓝[>] 0) (𝓝 0)) (hτ0 : ∀ᶠ s in 𝓝[>] (0 : ℝ), 0 < τ s) :
    Tendsto (fun s => ∫ x in (0 : ℝ)..τ s, f x) (𝓝[>] 0) (𝓝 0) := by
  have h1 := intervalIntegral.continuousOn_primitive_interval' (a := 0) hf (by simp)
  have h2 := (h1 0 (by simp)).tendsto
  simp only [intervalIntegral.integral_same] at h2
  refine h2.comp (tendsto_nhdsWithin_iff.2 ⟨hτ, ?_⟩)
  filter_upwards [hτ0, hτ.eventually (gt_mem_nhds one_pos)] with s h3 h4
  rw [uIcc_of_le zero_le_one]; exact ⟨h3.le, h4.le⟩

/-- A curve that comes from the big bang point `0` reaches each geodesic from `0`. -/
theorem apex_chr (hp : ∀ i, p i < 1) {τ : ℝ → V n} (hτ : Tendsto τ (𝓝[>] 0) (𝓝 0))
    (hτ0 : ∀ᶠ s in 𝓝[>] (0 : ℝ), 0 < τ s 0) (k : Fin n → ℝ) {t : ℝ} (ht : 0 < t) :
    ∀ᶠ s in 𝓝[>] (0 : ℝ), Chr p (τ s) (geo0 p k t) := by
  have ht2 : 0 < t / 2 := half_pos ht
  obtain ⟨δ, hδ, hδk⟩ := vel_perturb (p := p) (s₁ := t) ht2 ‖k‖
  have h1 := tendsto_pi_nhds.1 hτ
  have h2 : ∀ i : Fin n, Tendsto (fun s => ((∫ x in (0 : ℝ)..τ s 0, vel p k x i) - τ s i.succ) / (t / 2))
      (𝓝[>] 0) (𝓝 0) := fun i => by
    have := ((prim_tendsto_zero (vel_integrable hp k i one_pos) (h1 0) hτ0).sub (h1 i.succ)).div_const (t / 2)
    simpa using this
  have h3 : ∀ᶠ s in 𝓝[>] (0 : ℝ), ∀ i : Fin n,
      |((∫ x in (0 : ℝ)..τ s 0, vel p k x i) - τ s i.succ) / (t / 2)| ≤ δ := eventually_all.2 fun i => by
    filter_upwards [(h2 i).eventually (Metric.closedBall_mem_nhds 0 hδ)] with s hs
    have hs : dist _ (0 : ℝ) ≤ δ := hs
    rwa [Real.dist_eq, sub_zero] at hs
  filter_upwards [h3, hτ0, (h1 0).eventually (gt_mem_nhds ht2)] with s h4 h5 h6
  have ii : ∀ i {a b : ℝ}, 0 < a → 0 < b → IntervalIntegrable (fun s => vel p k s i) volume a b :=
    fun i {a b} ha hb => (vel_integrable hp k i ha).symm.trans (vel_integrable hp k i hb)
  have a1 : Chr p (τ s) (geo p k (τ s 0) (fun i => τ s i.succ) (t / 2)) := by
    have := (geo_spec hp k h5 (fun i => τ s i.succ) h5 h6).1
    rwa [show geo p k (τ s 0) (fun i => τ s i.succ) (τ s 0) = τ s by
      rw [geo]; simp only [intervalIntegral.integral_same, add_zero]; exact vc_eta _] at this
  refine a1.trans ?_
  refine chr_near (k := k) ht2 (by linarith) (hδk _ h4 k (norm_le_pi_norm k)) _ _ fun i => ?_
  rw [← intervalIntegral.integral_add_adjacent_intervals (vel_integrable hp k i ht2) (ii i ht2 ht),
    ← intervalIntegral.integral_add_adjacent_intervals (vel_integrable hp k i h5) (ii i h5 ht2)]
  have : t - t / 2 = t / 2 := by ring
  rw [this, div_mul_cancel₀ _ ht2.ne']; ring

/-! ## The momentum of a point -/

theorem Sk_mono (hp : ∀ i, p i < 1) (k : Fin n → ℝ) {x y : V n} (h : Chr p x y) : Sk p k x ≤ Sk p k y := by
  obtain ⟨γ, hγ⟩ := h
  linarith [kas_length_le hp k hγ, length_nonneg (𝔥 := kas p) γ]

/-- The functions that calibrate are not negative on curves from the big bang point `0`. -/
theorem Sk_nonneg (hp : ∀ i, p i < 1) (k : Fin n → ℝ) {τ : ℝ → V n} (hτ : Tendsto τ (𝓝[>] 0) (𝓝 0))
    {x : V n} (hx : ∀ᶠ s in 𝓝[>] (0 : ℝ), Chr p (τ s) x) (hτ0 : ∀ᶠ s in 𝓝[>] (0 : ℝ), 0 < τ s 0) :
    0 ≤ Sk p k x := by
  have h1 := tendsto_pi_nhds.1 hτ
  have h2 : Tendsto (fun s => Sk p k (τ s)) (𝓝[>] 0) (𝓝 0) := by
    have := (prim_tendsto_zero (En_integrable hp k 1 one_pos) (h1 0) hτ0).sub
      (tendsto_finsetSum Finset.univ fun i _ => (h1 (Fin.succ i)).const_mul (k i))
    simp only [mul_zero, Pi.zero_apply, Finset.sum_const_zero, sub_zero] at this
    exact this
  exact le_of_tendsto h2 (hx.mono fun s hs => Sk_mono hp k hs)

theorem En_sub_le {s : ℝ} (hs : 0 < s) (k h : Fin n → ℝ) :
    En p (k + h) s - En p k s ≤ ∑ i, h i * vel p (k + h) s i := by
  have h1 := energy_sub (p := p) hs (k + h)
  have h2 := vel_nsq (p := p) hs (k + h)
  have h3 : 0 < 1 / En p (k + h) s := one_div_pos.2 (one_pos.trans_le (one_le_En hs.le _))
  have h4 := sqrt_le_energy (p := p) hs k (vel p (k + h) s) one_pos (by have := pow_pos h3 2; linarith)
  rw [one_pow, h2, Real.sqrt_sq h3.le, mul_one] at h4
  have h5 : ∑ i, (k + h) i * vel p (k + h) s i = ∑ i, k i * vel p (k + h) s i + ∑ i, h i * vel p (k + h) s i := by
    rw [← Finset.sum_add_distrib]; exact Finset.sum_congr rfl fun i _ => by rw [Pi.add_apply]; ring
  linarith

/-- **Each point in the future of the big bang point `0` is on a geodesic from `0`.** The momentum
minimizes the calibrating function. -/
theorem exists_momentum (hp0 : ∀ i, 0 < p i) (hp : ∀ i, p i < 1) {τ : ℝ → V n}
    (hτ : Tendsto τ (𝓝[>] 0) (𝓝 0)) {r₀ : ℝ} (hr₀ : 0 < r₀)
    (hch : ∀ s s' : ℝ, 0 < s → s < s' → s' < r₀ → Chr p (τ s) (τ s')) {X : Fin n → ℝ}
    (hP : ∀ s ∈ Ioo 0 r₀, Chr p (τ s) (vc 1 X)) :
    ∃ k : Fin n → ℝ, ∀ i, X i = ∫ s in (0 : ℝ)..1, vel p k s i := by
  have hτpos : ∀ s ∈ Ioo 0 r₀, 0 < τ s 0 := fun s hs =>
    (hch (s / 2) s (by linarith [hs.1]) (by linarith [hs.1]) hs.2).pos_right
  have hτ0 : ∀ᶠ s in 𝓝[>] (0 : ℝ), 0 < τ s 0 := by
    filter_upwards [Ioo_mem_nhdsGT hr₀] with s hs using hτpos s hs
  let Φ : (Fin n → ℝ) → ℝ := fun k => Sk p k (vc 1 X)
  -- coercivity
  obtain ⟨θ, hθ, hco⟩ : ∃ θ > 0, ∀ k : Fin n → ℝ, θ * √(∑ i, k i ^ 2) ≤ Φ k := by
    have hs : r₀ / 2 ∈ Ioo 0 r₀ := ⟨by linarith, by linarith⟩
    obtain ⟨γ, hγ⟩ := hP _ hs
    obtain ⟨θ, hθ, hγθ⟩ := hγ.slack (kas_continuousOn p)
    have hlt : τ (r₀ / 2) 0 < 1 := hγ.time_lt
    refine ⟨θ / 2 * (1 - τ (r₀ / 2) 0), by have := hθ.1; have := sub_pos.2 hlt; positivity, fun k => ?_⟩
    set K := √(∑ i, k i ^ 2) with hK
    have hK0 : 0 ≤ K := Real.sqrt_nonneg _
    let π : Fin (n + 1) → V n →L[ℝ] ℝ := fun i => ContinuousLinearMap.proj (R := ℝ) (φ := fun _ => ℝ) i
    let L : V n →L[ℝ] ℝ := ∑ i : Fin n, k i • π i.succ
    have hL : ∀ z, L z = ∑ i, k i * z i.succ := fun z => by
      simp only [L, _root_.sum_apply]; rfl
    have hd := prim_hasDerivAt (En_continuousOn p k) le_rfl (En_integrable hp k)
    have key := hγθ.length_le (Ω := fun _ => 0)
      (F := fun z => ((∫ s in (0 : ℝ)..π 0 z, En p k s) - L z) - ((θ / 2 * K) • π 0) z)
      (fun t ht => ((ContDiffAt.comp (g := fun t => ∫ s in (0 : ℝ)..t, En p k s) (f := π 0) _
        (c1_of_deriv hd (En_continuousOn p k) (hγ.mem t ht)) (π 0).contDiff.contDiffAt).sub
        L.contDiff.contDiffAt).sub ((θ / 2 * K) • π 0).contDiff.contDiffAt)
      (fun _ _ => le_rfl) (fun t ht v hv => by
        have h0 : 0 < γ t 0 := hγ.mem t ht
        have h01 : γ t 0 ≤ 1 := by
          rcases ht.2.eq_or_lt with h | h
          · rw [h, hγ.tgt]; exact le_rfl
          · have := (hγ.sub ht.1 h le_rfl).time_lt
            rw [hγ.tgt] at this; exact this.le
        have h1 : HasFDerivAt (fun z : V n => ((∫ s in (0 : ℝ)..π 0 z, En p k s) - L z) - ((θ / 2 * K) • π 0) z)
            ((En p k (γ t 0) • π 0 - L) - (θ / 2 * K) • π 0) (γ t) :=
          ((HasDerivAt.comp_hasFDerivAt (f := π 0) (γ t) (hd _ h0) (π 0).hasFDerivAt).sub L.hasFDerivAt).sub
            ((θ / 2 * K) • π 0).hasFDerivAt
        rw [h1.fderiv, zero_mul]
        change 0 ≤ (En p k (γ t 0) * v 0 - L v) - (θ / 2 * K) * v 0
        rw [hL]
        have hv2 := hv.2
        rw [narrow_apply, kas_self] at hv2
        have hv0 := hv.1
        set s := γ t 0
        have a1 := dot_sq_le (p := p) h0 k fun i => v i.succ
        have a2 : ∑ i, k i ^ 2 ≤ ksq p k s := Finset.sum_le_sum fun i _ =>
          le_mul_of_one_le_right (sq_nonneg _) (Real.one_le_rpow_of_pos_of_le_one_of_nonpos h0 h01
            (by linarith [hp0 i]))
        have a3 := ksq_nonneg (p := p) h0.le k
        have a4 : √(ksq p k s) ≤ En p k s := Real.sqrt_le_sqrt (by linarith)
        have a5 : K ≤ √(ksq p k s) := Real.sqrt_le_sqrt a2
        have a6 : ∑ i, k i * v i.succ ≤ √(ksq p k s) * ((1 - θ / 2) * v 0) := by
          have hθ1 : 0 < 1 - θ / 2 := by linarith [hθ.2]
          refine (abs_le_of_sq_le_sq' ?_ (by positivity)).2
          calc (∑ i, k i * v i.succ) ^ 2 ≤ ksq p k s * nsq p s fun i => v i.succ := a1
            _ ≤ ksq p k s * ((1 - θ / 2) * v 0) ^ 2 := by
                gcongr; nlinarith [sq_nonneg (θ * v 0)]
            _ = _ := by rw [mul_pow (√_), Real.sq_sqrt a3]
        have a7 := mul_le_mul_of_nonneg_right a4 hv0.le
        have a8 := mul_le_mul_of_nonneg_right a5 (mul_nonneg (half_pos hθ.1).le hv0.le)
        nlinarith)
    have h2 := Sk_nonneg hp k hτ (x := τ (r₀ / 2)) (by
      filter_upwards [Ioo_mem_nhdsGT hs.1] with s h3 using hch s _ h3.1 h3.2 hs.2) hτ0
    have e0 : length (narrow (kas p) θ) (fun _ => 0) γ = 0 := by simp [length]
    rw [e0] at key
    have e1 : ∀ z : V n, (∫ s in (0 : ℝ)..π 0 z, En p k s) - L z = Sk p k z := fun z => by rw [hL]; rfl
    simp only [e1] at key
    change 0 ≤ (Sk p k (vc 1 X) - θ / 2 * K * 1) - (Sk p k (τ (r₀ / 2)) - θ / 2 * K * τ (r₀ / 2) 0) at key
    simp only [Φ]; nlinarith
  -- continuity
  have hΦc : Continuous Φ := by
    refine Continuous.sub (f := fun k => ∫ s in (0 : ℝ)..(vc 1 X : V n) 0, En p k s)
      (g := fun k : Fin n → ℝ => ∑ i, k i * (vc 1 X : V n) i.succ) ?_ (by fun_prop)
    refine continuous_iff_continuousAt.2 fun k => ?_
    refine intervalIntegral.continuousAt_of_dominated_interval
      (bound := fun s => 1 + ∑ i, (|k i| + 1) * s ^ (-p i)) (.of_forall fun k' => ?_) ?_ ?_ ?_
    · rw [vc_zero, uIoc_of_le zero_le_one]
      exact ((En_continuousOn p k').mono fun s (hs : s ∈ Ioc 0 1) => hs.1).aestronglyMeasurable measurableSet_Ioc
    · have h1 : ∀ᶠ k' in 𝓝 k, ∀ i, |k' i| ≤ |k i| + 1 := eventually_all.2 fun i =>
        ((continuous_apply i).abs.continuousAt.eventually (gt_mem_nhds (lt_add_one _))).mono fun _ h => h.le
      filter_upwards [h1] with k' hk'
      refine .of_forall fun s hs => ?_
      rw [vc_zero, uIoc_of_le zero_le_one] at hs
      have h2 := one_le_En (p := p) hs.1.le k'
      rw [Real.norm_of_nonneg (by linarith)]
      refine (En_le hs.1 k').trans (add_le_add le_rfl (Finset.sum_le_sum fun i _ =>
        mul_le_mul_of_nonneg_right (hk' i) (Real.rpow_nonneg hs.1.le _)))
    · refine intervalIntegrable_const.add ?_
      simpa only [Finset.sum_fn] using IntervalIntegrable.sum Finset.univ
        fun i _ => (rpow_neg_integrable hp i _).const_mul (|k i| + 1)
    · refine .of_forall fun s hs => ?_
      have : Continuous fun k : Fin n → ℝ => En p k s := by unfold En ksq; fun_prop
      exact this.continuousAt
  -- the minimum
  obtain ⟨k, hk⟩ : ∃ k, ∀ k', Φ k ≤ Φ k' := by
    refine hΦc.exists_forall_le' 0 ?_
    have h1 : Tendsto (fun k : Fin n → ℝ => θ * ‖k‖) (cocompact _) atTop :=
      (tendsto_norm_cocompact_atTop).const_mul_atTop hθ
    filter_upwards [h1.eventually_ge_atTop (Φ 0)] with k' hk'
    refine hk'.trans (le_trans ?_ (hco k'))
    gcongr
    refine (pi_norm_le_iff_of_nonneg (Real.sqrt_nonneg _)).2 fun i => Real.abs_le_sqrt ?_
    exact Finset.single_le_sum (f := fun i => k' i ^ 2) (fun _ _ => sq_nonneg _) (Finset.mem_univ i)
  refine ⟨k, ?_⟩
  -- the first variation
  let Y : (Fin n → ℝ) → Fin n → ℝ := fun k' i => ∫ s in (0 : ℝ)..1, vel p k' s i
  have hvar : ∀ h : Fin n → ℝ, 0 ≤ ∑ i, h i * (Y (k + h) i - X i) := fun h => by
    have h1 := hk (k + h)
    have h2 : (∫ s in (0 : ℝ)..1, En p (k + h) s) - (∫ s in (0 : ℝ)..1, En p k s) ≤ ∑ i, h i * Y (k + h) i := by
      simp only [Y, ← intervalIntegral.integral_const_mul]
      rw [← intervalIntegral.integral_finsetSum fun i _ => (vel_integrable hp _ i one_pos).const_mul _,
        ← intervalIntegral.integral_sub (En_integrable hp _ 1 one_pos) (En_integrable hp _ 1 one_pos)]
      refine intervalIntegral.integral_mono_on_of_le_Ioo zero_le_one
        ((En_integrable hp _ 1 one_pos).sub (En_integrable hp _ 1 one_pos)) ?_ fun s hs => En_sub_le hs.1 k h
      simpa only [Finset.sum_fn] using IntervalIntegrable.sum Finset.univ
        fun i _ => (vel_integrable hp (k + h) i one_pos).const_mul (h i)
    simp only [Φ, Sk, vc_zero, vc_succ, Pi.add_apply, add_mul, Finset.sum_add_distrib] at h1
    simp only [mul_sub, Finset.sum_sub_distrib]
    linarith
  have hYc : ∀ i, ContinuousAt (fun k' => Y k' i) k := fun i => by
    refine intervalIntegral.continuousAt_of_dominated_interval (bound := fun s => s ^ (-p i))
      (.of_forall fun k' => ?_) (.of_forall fun k' => .of_forall fun s hs => ?_) (rpow_neg_integrable hp i 1) ?_
    · rw [uIoc_of_le zero_le_one]
      exact ((vel_continuousOn p k' i).mono fun s (hs : s ∈ Ioc 0 1) => hs.1).aestronglyMeasurable measurableSet_Ioc
    · rw [uIoc_of_le zero_le_one] at hs; exact abs_vel_le hs.1 k' i
    · refine .of_forall fun s hs => ?_
      rw [uIoc_of_le zero_le_one] at hs
      have h1 : Continuous fun k : Fin n → ℝ => En p k s := by unfold En ksq; fun_prop
      exact (((continuous_apply i).mul continuous_const).continuousAt).div h1.continuousAt
        (one_pos.trans_le (one_le_En hs.1.le _)).ne'
  have hdir : ∀ h : Fin n → ℝ, 0 ≤ ∑ i, h i * (Y k i - X i) := fun h => by
    have t1 : Tendsto (fun e : ℝ => k + e • h) (𝓝[>] 0) (𝓝 k) := by
      have : Continuous fun e : ℝ => k + e • h := by fun_prop
      simpa using (this.tendsto 0).mono_left (nhdsWithin_le_nhds (s := Ioi 0))
    have t2 : Tendsto (fun e : ℝ => ∑ i, h i * (Y (k + e • h) i - X i)) (𝓝[>] 0)
        (𝓝 (∑ i, h i * (Y k i - X i))) :=
      tendsto_finsetSum _ fun i _ => (((hYc i).tendsto.comp t1).sub_const _).const_mul _
    refine ge_of_tendsto t2 ?_
    filter_upwards [self_mem_nhdsWithin] with e he
    have he : 0 < e := he
    have h1 := hvar (e • h)
    simp only [Pi.smul_apply, smul_eq_mul, mul_assoc, ← Finset.mul_sum] at h1
    exact (mul_nonneg_iff_of_pos_left he).1 h1
  intro i
  have h1 := hdir (fun i => X i - Y k i)
  have h2 : ∑ i, (Y k i - X i) ^ 2 ≤ 0 := by
    have : ∑ i, (X i - Y k i) * (Y k i - X i) = -∑ i, (Y k i - X i) ^ 2 := by
      rw [← Finset.sum_neg_distrib]; exact Finset.sum_congr rfl fun i _ => by ring
    linarith
  have h3 := (Finset.sum_eq_zero_iff_of_nonneg fun i _ => sq_nonneg _).1
    (le_antisymm h2 (Finset.sum_nonneg fun i _ => sq_nonneg _)) i (Finset.mem_univ i)
  have := pow_eq_zero_iff two_ne_zero |>.1 h3
  linarith

/-- The value of the calibrating function at the end of its geodesic. -/
theorem Sk_geo0 (hp : ∀ i, p i < 1) (k : Fin n → ℝ) :
    Sk p k (geo0 p k 1) = ∫ s in (0 : ℝ)..1, 1 / En p k s := by
  have i2 : IntervalIntegrable (fun s => ∑ i, k i * vel p k s i) volume 0 1 := by
    simpa only [Finset.sum_fn] using IntervalIntegrable.sum Finset.univ
      fun i _ => (vel_integrable hp k i one_pos).const_mul (k i)
  simp only [Sk, geo0, vc_zero, vc_succ, ← intervalIntegral.integral_const_mul]
  rw [← intervalIntegral.integral_finsetSum fun i _ => (vel_integrable hp k i one_pos).const_mul _,
    ← intervalIntegral.integral_sub (En_integrable hp k 1 one_pos) i2]
  exact intervalIntegral.integral_congr_Ioo_of_le zero_le_one fun s hs => energy_sub hs.1 k

end Flrw.Gen

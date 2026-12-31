import Flrw.KasnerPast

/-! # The causal facts (H-a) for `-dt² + Σ t^{2pᵢ} dxᵢ²` with `-1 < pᵢ < 1`

`causal_kas` needs `0 < pᵢ`: it moves a curve to earlier times, and this keeps the curve timelike only if
all scale factors increase. Here the curve is contracted in the space directions by a factor `1 - ε`
instead. The end point is corrected in a first part of the curve. The new length is at least
`√ε (T - T₁)`, and `ε` can be of size `T^{-(1-pᵢ)}`. So the length is unbounded if `pᵢ > -1`. -/

open Set Filter Topology Rigidity MeasureTheory

namespace Flrw.Gen

variable {n : ℕ} {p : Fin n → ℝ}

theorem Chr.pos_left {x y : V n} (h : Chr p x y) : x ∈ pos n := by
  obtain ⟨γ, hγ⟩ := h; exact hγ.src ▸ hγ.mem 0 (by simp)

/-- Translations in space are isometries. -/
theorem Chr.add {x y : V n} (h : Chr p x y) (w : Fin n → ℝ) : Chr p (x + vc 0 w) (y + vc 0 w) := by
  have e : ∀ z : V n, Flrw.Gen.hm p 1 w z = z + vc 0 w := fun z => by
    funext i
    refine Fin.cases ?_ (fun i => ?_) i
    · simp [Flrw.Gen.hm]
    · simp [Flrw.Gen.hm, add_comm]
  have := h.hm one_pos w
  rwa [e, e] at this

theorem nsq_add_le {s : ℝ} (hs : 0 < s) (u w : Fin n → ℝ) {e : ℝ} (he : 0 < e) :
    nsq p s (fun i => u i + w i) ≤ (1 + e) * nsq p s u + (1 + 1 / e) * nsq p s w := by
  simp only [nsq, Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun i _ => ?_
  have h1 := Real.rpow_nonneg hs.le (2 * p i)
  have h2 : (u i + w i) ^ 2 ≤ (1 + e) * u i ^ 2 + (1 + 1 / e) * w i ^ 2 := by
    have : (1 + e) * u i ^ 2 + (1 + 1 / e) * w i ^ 2 - (u i + w i) ^ 2 = (e * u i - w i) ^ 2 / e := by
      field_simp; ring
    have : 0 ≤ (e * u i - w i) ^ 2 / e := by positivity
    linarith
  calc _ ≤ s ^ (2 * p i) * ((1 + e) * u i ^ 2 + (1 + 1 / e) * w i ^ 2) := mul_le_mul_of_nonneg_left h2 h1
    _ = _ := by ring

/-- The chronological future is open in the space directions. -/
theorem Chr.near {x y : V n} (h : Chr p x y) :
    ∃ η > 0, ∀ w : Fin n → ℝ, (∀ i, |w i| ≤ η) → Chr p x (y + vc 0 w) := by
  have hx : 0 < x 0 := h.pos_left
  have hy : 0 < y 0 := h.pos_right
  obtain ⟨γ, hγ⟩ := h
  obtain ⟨c, hc, c0, _, _⟩ := hγ.reparam
  obtain ⟨θ, hθ, hcθ⟩ := hc.slack (kas_continuousOn p)
  have hL := sub_pos.2 hc.time_lt
  obtain ⟨cr, cl⟩ := hcθ.time_comp c0
  set L := y 0 - x 0 with hLd
  have hθ0 := hθ.1
  let K := ∑ i, (x 0 ^ (2 * p i) + y 0 ^ (2 * p i))
  have hK : 0 ≤ K := Finset.sum_nonneg fun i _ => by positivity
  have hb : ∀ s ∈ Icc (x 0) (y 0), ∀ i, s ^ (2 * p i) ≤ x 0 ^ (2 * p i) + y 0 ^ (2 * p i) := fun s hs i => by
    have hs0 := hx.trans_le hs.1
    have a1 := Real.rpow_nonneg hx.le (2 * p i)
    have a2 := Real.rpow_nonneg hy.le (2 * p i)
    rcases le_total 0 (2 * p i) with h | h
    · linarith [Real.rpow_le_rpow hs0.le hs.2 h]
    · linarith [Real.rpow_le_rpow_of_nonpos hx hs.1 h]
  obtain ⟨η, hη1, hη⟩ : ∃ η : ℝ, (1 + 1 / θ) * (η ^ 2 * K) < θ ^ 2 * L ^ 2 ∧ 0 < η := by
    have : Continuous fun η : ℝ => (1 + 1 / θ) * (η ^ 2 * K) := by fun_prop
    exact ((((this.tendsto 0).mono_left nhdsWithin_le_nhds).eventually
      (gt_mem_nhds (by simp; positivity))).and (self_mem_nhdsWithin (s := Ioi (0 : ℝ)))).exists
  refine ⟨η, hη, fun w hw => ?_⟩
  have ct : ∀ t : ℝ, (c t + t • (vc 0 w : V n)) 0 = c t 0 := fun t => by simp
  have cI : ∀ t ∈ Icc (0 : ℝ) 1, c t 0 ∈ Icc (x 0) (y 0) := fun t ht => by
    rw [c0 t ht]; constructor <;> nlinarith [ht.1, ht.2]
  have hf : ∀ t ∈ Icc (0 : ℝ) 1, ∀ v, FutAt (narrow (kas p) θ) (c t) v → v 0 = L →
      FutAt (kas p) (c t + t • (vc 0 w : V n)) (v + vc 0 w) := by
    intro t ht v hv hv0
    have h2 := hv.2
    rw [narrow_apply, kas_self, hv0] at h2
    have hs := cI t ht
    have hs0 := hx.trans_le hs.1
    rw [futAt_kas, ct]
    have e1 : (v + vc 0 w : V n) 0 = L := by simp [hv0]
    rw [e1]
    refine ⟨hL, ?_⟩
    have h3 := nsq_add_le (p := p) hs0 (fun i => v i.succ) w hθ0
    have h4 : nsq p (c t 0) w ≤ η ^ 2 * K := by
      rw [nsq, Finset.mul_sum]
      refine Finset.sum_le_sum fun i _ => ?_
      rw [mul_comm]
      refine mul_le_mul ?_ (hb _ hs i) (Real.rpow_nonneg hs0.le _) (sq_nonneg _)
      rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) (hw i) 2
    have h5 : (1 + 1 / θ) * nsq p (c t 0) w ≤ (1 + 1 / θ) * (η ^ 2 * K) :=
      mul_le_mul_of_nonneg_left h4 (by positivity)
    have h6 : (1 + θ) * nsq p (c t 0) (fun i => v i.succ) ≤ (1 + θ) * ((1 - θ) * L ^ 2) :=
      mul_le_mul_of_nonneg_left (by linarith) (by linarith)
    have e3 : (1 + θ) * ((1 - θ) * L ^ 2) + θ ^ 2 * L ^ 2 = L ^ 2 := by ring
    change nsq p (c t 0) (fun i => v i.succ + w i) < L ^ 2
    linarith
  exact ⟨_, hcθ.add_linear (𝔥' := kas p) (M' := pos n) (vc 0 w)
    (fun t ht => by change 0 < (c t + t • (vc 0 w : V n)) 0; rw [ct]; exact hx.trans_le (cI t ht).1)
    (fun t ht v hv hl => by
      obtain ⟨u, _, hu, hul⟩ := cr t ht
      exact hf t (Ico_subset_Icc_self ht) v hv (by rw [tendsto_nhds_unique hl hul, hu]))
    (fun t ht v hv hl => by
      obtain ⟨u, _, hu, hul⟩ := cl t ht
      exact hf t (Ioc_subset_Icc_self ht) v hv (by rw [tendsto_nhds_unique hl hul, hu]))⟩

theorem vc_neg_add (w : Fin n → ℝ) (y : V n) : y + vc 0 (-w) + vc 0 w = y := by
  funext i; refine Fin.cases ?_ (fun i => ?_) i <;> simp

/-- The same for the past. -/
theorem Chr.near_left {x y : V n} (h : Chr p x y) :
    ∃ η > 0, ∀ w : Fin n → ℝ, (∀ i, |w i| ≤ η) → Chr p (x + vc 0 w) y := by
  obtain ⟨η, hη, h1⟩ := h.near
  refine ⟨η, hη, fun w hw => ?_⟩
  have := (h1 (-w) fun i => by simpa using hw i).add w
  rwa [vc_neg_add] at this

/-- **Contraction in space.** The map `(t,x) ↦ (t, b + (1-ε) x)` takes timelike curves to timelike curves
of length at least `√ε Δt`. -/
theorem contracted {γ : ℝ → V n} {x y : V n} (h : TL (kas p) (pos n) γ x y) (b : Fin n → ℝ) {ε : ℝ}
    (h0 : 0 < ε) (h1 : ε < 1) : ∃ β, TL (kas p) (pos n) β (vc (x 0) fun i => b i + (1 - ε) * x i.succ)
      (vc (y 0) fun i => b i + (1 - ε) * y i.succ) ∧ √ε * (y 0 - x 0) ≤ length (kas p) (fun _ => 1) β := by
  let π : Fin (n + 1) → V n →L[ℝ] ℝ := fun i => ContinuousLinearMap.proj (R := ℝ) (φ := fun _ => ℝ) i
  let c : Fin (n + 1) → ℝ := Fin.cons 1 fun _ => 1 - ε
  let A : V n →L[ℝ] V n := ContinuousLinearMap.pi fun i => c i • π i
  let φ : V n → V n := fun z => vc 0 b + A z
  have hφ : ∀ z, φ z = vc (z 0) fun i => b i + (1 - ε) * z i.succ := fun z => by
    funext i; refine Fin.cases ?_ (fun i => ?_) i <;> simp [φ, A, c, π]
  have hd : ∀ z, fderiv ℝ φ z = A := fun z => (A.hasFDerivAt.const_add _).fderiv
  have e0 : ∀ v, A v 0 = v 0 := fun v => by simp [A, c, π]
  have es : ∀ v (i : Fin n), A v i.succ = (1 - ε) * v i.succ := fun v i => by simp [A, c, π]
  have hs : ∀ z, ContDiffAt ℝ 1 φ z := fun z => contDiffAt_const.add A.contDiff.contDiffAt
  have hm : ∀ t ∈ Icc (0 : ℝ) 1, φ (γ t) ∈ pos n := fun t ht => by
    change 0 < φ (γ t) 0; rw [hφ]; exact h.mem t ht
  have hv : ∀ t ∈ Icc (0 : ℝ) 1, ∀ v, FutAt (kas p) (γ t) v →
      FutAt (narrow (kas p) ε) (φ (γ t)) (A v) := fun t ht v hv => by
    obtain ⟨a1, a2⟩ := futAt_kas.1 hv
    refine ⟨by rw [e0]; exact a1, ?_⟩
    have e2 : nsq p (γ t 0) (fun i => A v i.succ) = (1 - ε) ^ 2 * nsq p (γ t 0) fun i => v i.succ := by
      rw [nsq, nsq, Finset.mul_sum]; exact Finset.sum_congr rfl fun i _ => by rw [es]; ring
    rw [narrow_apply, kas_self, e0, hφ, vc_zero, e2]
    have : (1 - ε) ^ 2 * nsq p (γ t 0) (fun i => v i.succ) < (1 - ε) ^ 2 * v 0 ^ 2 :=
      mul_lt_mul_of_pos_left a2 (by have := sub_pos.2 h1; positivity)
    have : (1 - ε) ^ 2 * v 0 ^ 2 + ε * v 0 ^ 2 = v 0 ^ 2 - ε * (1 - ε) * v 0 ^ 2 := by ring
    have : 0 ≤ ε * (1 - ε) * v 0 ^ 2 := by have := sub_pos.2 h1; positivity
    linarith
  have k1 : TL (narrow (kas p) ε) (pos n) (φ ∘ γ) (φ x) (φ y) :=
    h.map (fun t _ => hs _) hm fun t ht v hv' => by rw [hd]; exact hv t ht v hv'
  have k2 : TL (kas p) (pos n) (φ ∘ γ) (φ x) (φ y) :=
    h.map (fun t _ => hs _) hm fun t ht v hv' => by
      rw [hd]; obtain ⟨a1, a2⟩ := hv t ht v hv'
      rw [narrow_apply] at a2
      exact ⟨a1, by nlinarith [mul_nonneg h0.le (sq_nonneg (A v 0))]⟩
  rw [← hφ, ← hφ]
  refine ⟨φ ∘ γ, k2, ?_⟩
  have := k1.le_length k2 (kas_continuousOn p) (F := fun z => (√ε • π 0) z)
    (fun t _ => (√ε • π 0).contDiff.contDiffAt) fun t ht v hv => by
      rw [(√ε • π 0).fderiv]
      have a2 := hv.2
      rw [narrow_apply] at a2
      change √ε * v 0 ≤ _
      refine Real.le_sqrt_of_sq_le ?_
      rw [mul_pow, Real.sq_sqrt h0.le]; linarith
  refine le_trans (le_of_eq ?_) this
  change _ = √ε * φ y 0 - √ε * φ x 0
  rw [hφ, hφ]; simp only [vc_zero]; ring

/-- **(H-a) for exponents in `(-1,1)`.** The exponents can be negative or zero. -/
theorem causal_kas_gen (h0 : ∀ i, -1 < p i) (h1 : ∀ i, p i < 1) : Causal (pos n) (kas p) where
  spacelike z hz w hw := by
    rw [kas_self, hw]; have := nsq_nonneg (p := p) hz fun i => w i.succ; linarith
  homotopy := by
    intro α β P Q hα hβ
    obtain ⟨a, ha, a0, aα, _⟩ := hα.reparam
    obtain ⟨b, hb, b0, _, bβ⟩ := hβ.reparam
    refine ⟨fun u t => (1 - u) • a t + u • b t, fun u hu =>
      kas_combo ha hb (fun t ht => by rw [a0 t ht, b0 t ht]) hu, ?_, fun t ht => ?_, fun t ht => ?_⟩
    · have t2 := ha.cont.comp (continuousOn_snd (s := Icc (0 : ℝ) 1 ×ˢ Icc (0 : ℝ) 1)) fun q hq => hq.2
      have t3 := hb.cont.comp (continuousOn_snd (s := Icc (0 : ℝ) 1 ×ˢ Icc (0 : ℝ) 1)) fun q hq => hq.2
      exact ((continuousOn_const.sub continuousOn_fst).smul t2).add (continuousOn_fst.smul t3)
    · simpa using aα t ht
    · simpa using bβ t ht
  complete := by
    intro γ hγ
    have hch : ∀ s t : ℝ, 0 < s → s < t → t < 1 → Chr p (γ s) (γ t) :=
      fun s t a b c => ⟨_, hγ s t a.le b c⟩
    have hpos : ∀ t ∈ Ioo (0 : ℝ) 1, 0 < γ t 0 := fun t ht =>
      (hch (t / 2) t (by linarith [ht.1]) (by linarith [ht.1]) ht.2).pos_right
    by_cases hb : ∃ B, ∀ t ∈ Ioo (0 : ℝ) 1, γ t 0 ≤ B
    · left
      obtain ⟨B, hB⟩ := hb
      obtain ⟨L, hL⟩ := kas_limit h1 hch hB
      refine ⟨L, ?_, hL⟩
      have half : (1 / 2 : ℝ) ∈ Ioo (0 : ℝ) 1 := ⟨by norm_num, by norm_num⟩
      refine (hpos _ half).trans_le (ge_of_tendsto (tendsto_pi_nhds.1 hL 0) ?_)
      filter_upwards [Ioo_mem_nhdsLT half.2] with t ht
      obtain ⟨c, hc⟩ := hch _ t half.1 ht.1 ht.2
      exact hc.time_lt.le
    · right
      push Not at hb
      intro s₀ hs₀ C
      obtain ⟨s₁, hs₁, hs₁'⟩ := exists_between hs₀.2
      have hs₁0 : 0 < s₁ := hs₀.1.trans hs₁
      obtain ⟨q, hq, hq1, hqp⟩ := exists_exponent (p := fun i => 1 + p i) fun i => by linarith [h0 i]
      obtain ⟨η, hη, hnear⟩ := (hch s₀ s₁ hs₀.1 hs₁ hs₁').near
      let D := ∑ i, 1 / (1 - p i) + 1
      have hDi : ∀ i, 0 ≤ 1 / (1 - p i) := fun i => by have := sub_pos.2 (h1 i); positivity
      have hD : 0 < D := by have := Finset.sum_nonneg fun i (_ : i ∈ Finset.univ) => hDi i; positivity
      have hD' : ∀ i, 1 / (1 - p i) ≤ D := fun i => by
        have := Finset.single_le_sum (f := fun i => 1 / (1 - p i)) (fun i _ => hDi i) (Finset.mem_univ i)
        simp only [D]; linarith
      let κ := min (η / D) (1 / 2)
      have hκ : 0 < κ := lt_min (by positivity) (by norm_num)
      -- the time of the end point
      have hgr : Tendsto (fun T : ℝ => √κ / 2 * T ^ (q / 4)) atTop atTop :=
        (tendsto_rpow_atTop (by positivity)).const_mul_atTop (by positivity)
      obtain ⟨T₀, hT₀⟩ := eventually_atTop.1 (hgr.eventually_gt_atTop C)
      obtain ⟨t, ht, htB⟩ := hb (max (2 * γ s₁ 0) (max T₀ 1))
      have b1 := (le_max_left _ _).trans_lt htB
      have b2 := ((le_max_left _ _).trans (le_max_right _ _)).trans_lt htB
      have b3 := ((le_max_right _ _).trans (le_max_right _ _)).trans_lt htB
      have hp1 := hpos s₁ ⟨hs₁0, hs₁'⟩
      have hs₁t : s₁ < t := by
        by_contra h
        rcases (not_lt.1 h).eq_or_lt with h | h
        · rw [h] at b1; linarith
        · obtain ⟨c', hc'⟩ := hch t s₁ ht.1 h hs₁'
          linarith [hc'.time_lt]
      set T := γ t 0
      have hT : 0 < T := by linarith
      let ε := κ * T ^ (-(2 - q / 2))
      have hTe : T ^ (-(2 - q / 2)) ≤ 1 := Real.rpow_le_one_of_one_le_of_nonpos b3.le (by linarith)
      have hε : 0 < ε := mul_pos hκ (Real.rpow_pos_of_pos hT _)
      have hε1 : ε < 1 := by
        have := mul_le_mul (min_le_right (η / D) (1 / 2)) hTe (Real.rpow_nonneg hT.le _) (by norm_num)
        change κ * _ < 1; linarith
      have hst := hγ s₁ t hs₁0.le hs₁t ht.2
      obtain ⟨β, hβ, hβl⟩ := contracted hst (fun i => ε * γ t i.succ) hε hε1
      have e2 : (vc (γ t 0) fun i => ε * γ t i.succ + (1 - ε) * γ t i.succ) = γ t := by
        rw [← vc_eta (γ t)]; congr 1; funext i; simp only [vc_succ]; ring
      have e1 : (vc (γ s₁ 0) fun i => ε * γ t i.succ + (1 - ε) * γ s₁ i.succ) =
          γ s₁ + vc 0 fun i => ε * (γ t i.succ - γ s₁ i.succ) := by
        funext i; refine Fin.cases ?_ (fun i => ?_) i
        · simp
        · simp only [vc_succ, Pi.add_apply]; ring
      rw [e1, e2] at hβ
      obtain ⟨α, hα⟩ := hnear (fun i => ε * (γ t i.succ - γ s₁ i.succ)) fun i => by
        have a1 := kas_dx_le h1 hst i
        have a2 := ctime_pos (h1 i) hp1
        have a3 : ctime (p i) T ≤ D * T ^ (2 - q / 2) := by
          rw [ctime, div_eq_mul_one_div, mul_comm]
          refine mul_le_mul (hD' i) (Real.rpow_le_rpow_of_exponent_le b3.le (by linarith [hqp i]))
            (Real.rpow_nonneg hT.le _) hD.le
        rw [abs_mul, abs_of_pos hε]
        calc ε * |γ t i.succ - γ s₁ i.succ| ≤ ε * (D * T ^ (2 - q / 2)) :=
              mul_le_mul_of_nonneg_left (by linarith) hε.le
          _ = κ * D * (T ^ (-(2 - q / 2)) * T ^ (2 - q / 2)) := by simp only [ε]; ring
          _ = κ * D := by rw [← Real.rpow_add hT]; simp
          _ ≤ η := by rw [← le_div_iff₀ hD]; exact min_le_left _ _
      obtain ⟨β', hβ', l⟩ := hα.trans_length (kas_continuousOn p) hβ
      refine ⟨t, ⟨hs₁.trans hs₁t, ht.2⟩, β', hβ', ?_⟩
      have n1 := length_nonneg (𝔥 := kas p) α
      have e3 : √ε * T = √κ * T ^ (q / 4) := by
        have : √(T ^ (-(2 - q / 2))) = T ^ (q / 4 - 1) := by
          rw [Real.sqrt_eq_rpow, ← Real.rpow_mul hT.le]; congr 1; ring
        rw [Real.sqrt_mul hκ.le, this, mul_assoc]
        nth_rw 2 [← Real.rpow_one T]
        rw [← Real.rpow_add hT]; congr 2; ring
      have h5 := hT₀ T b2.le
      have h6 : √ε * (T / 2) ≤ √ε * (T - γ s₁ 0) := mul_le_mul_of_nonneg_left (by linarith) (Real.sqrt_nonneg _)
      rw [l]; linarith

end Flrw.Gen

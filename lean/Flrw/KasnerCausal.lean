import Flrw.CurveTools

/-! # The causal facts (H-a) for `-dt² + Σ t^{2pᵢ} dxᵢ²`, `0 < pᵢ < 1`

The light cones depend on the direction, so there are no conformal coordinates as for FLRW. The
homotopy is linear in `x` after both curves are parametrized by `t`. Completeness: a curve is moved to
earlier times by a constant; since all scale factors increase, its velocity becomes smaller. -/

open Set Filter Topology Rigidity MeasureTheory

namespace Flrw.Gen

variable {n : ℕ} {p : Fin n → ℝ}

set_option maxSynthPendingDepth 4 in
theorem kas_continuousOn (p : Fin n → ℝ) : ContinuousOn (kas p) (pos n) := by
  have h1 : ∀ i, ContinuousOn (fun z : V n => z 0 ^ (2 * p i)) (pos n) := fun i =>
    (continuous_apply (0 : Fin (n + 1))).continuousOn.rpow_const fun z hz => Or.inl (ne_of_gt hz)
  exact continuousOn_const.add (continuousOn_finsetSum _ fun i _ => (h1 i).smul continuousOn_const)

theorem nsq_mono {s t : ℝ} (hp : ∀ i, 0 ≤ p i) (hs : 0 ≤ s) (hst : s ≤ t) (u : Fin n → ℝ) :
    nsq p s u ≤ nsq p t u := Finset.sum_le_sum fun i _ =>
  mul_le_mul_of_nonneg_right (Real.rpow_le_rpow hs hst (by linarith [hp i])) (sq_nonneg _)

/-! ## Homotopy -/

theorem nsq_combo {s : ℝ} (hs : 0 < s) {v w : Fin n → ℝ} {a b : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hv : nsq p s v < a ^ 2) (hw : nsq p s w < b ^ 2) {u : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) :
    nsq p s (fun i => (1 - u) * v i + u * w i) < ((1 - u) * a + u * b) ^ 2 := by
  set B := ∑ i, s ^ (2 * p i) * v i * w i with hB
  have e1 : ksq p (fun i => s ^ (2 * p i) * v i) s = nsq p s v := Finset.sum_congr rfl fun i _ => by
    have := Real.rpow_pos_of_pos hs (2 * p i)
    rw [Real.rpow_neg hs.le]; field_simp
  have h1 := dot_sq_le (p := p) hs (fun i => s ^ (2 * p i) * v i) w
  rw [e1, ← hB] at h1
  have e2 : nsq p s (fun i => (1 - u) * v i + u * w i) =
      (1 - u) ^ 2 * nsq p s v + 2 * (u * (1 - u)) * B + u ^ 2 * nsq p s w := by
    simp only [nsq, hB, Finset.mul_sum, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  have h2 : B < a * b := by
    refine (abs_lt_of_sq_lt_sq' ?_ (by positivity)).2
    have n1 := nsq_nonneg (p := p) hs v
    calc B ^ 2 ≤ _ := h1
      _ ≤ nsq p s v * b ^ 2 := mul_le_mul_of_nonneg_left hw.le n1
      _ < _ := by rw [mul_pow]; exact mul_lt_mul_of_pos_right hv (by positivity)
  rw [e2]
  have u1 : 0 ≤ u := hu.1
  have u2 : 0 ≤ 1 - u := by linarith [hu.2]
  have h3 := mul_le_mul_of_nonneg_left h2.le (show 0 ≤ 2 * (u * (1 - u)) by positivity)
  rcases u1.eq_or_lt with h | h
  · rw [← h]; simpa using hv
  · have := mul_lt_mul_of_pos_left hw (pow_pos h 2)
    have := mul_le_mul_of_nonneg_left hv.le (sq_nonneg (1 - u))
    nlinarith

theorem futAt_combo {z z' z'' v w : V n} (hz : 0 < z 0) (hv : FutAt (kas p) z v)
    (hw : FutAt (kas p) z' w) (e : z' 0 = z 0) (e' : z'' 0 = z 0) {u : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) :
    FutAt (kas p) z'' ((1 - u) • v + u • w) := by
  rw [futAt_kas] at *
  rw [e] at hw
  rw [e']
  have h := nsq_combo hz hv.1 hw.1 hv.2 hw.2 hu
  refine ⟨?_, h⟩
  change 0 < (1 - u) * v 0 + u * w 0
  have h1 : 0 ≤ (1 - u) * v 0 := mul_nonneg (by linarith [hu.2]) hv.1.le
  have h2 : 0 ≤ u * w 0 := mul_nonneg hu.1 hw.1.le
  refine lt_of_le_of_ne (add_nonneg h1 h2) fun h3 => ?_
  rw [← h3] at h
  exact absurd h (not_lt.2 (by simpa using nsq_nonneg hz _))

theorem deriv_combo {a b : ℝ → V n} {l : Filter ℝ} {v w : V n} (hv : 0 < v 0) (hw : 0 < w 0)
    (h : Tendsto (deriv a) l (𝓝 v)) (h' : Tendsto (deriv b) l (𝓝 w)) (u u' : ℝ) :
    Tendsto (deriv fun t => u' • a t + u • b t) l (𝓝 (u' • v + u • w)) := by
  have ed : ∀ {a : ℝ → V n} {v : V n}, 0 < v 0 → Tendsto (deriv a) l (𝓝 v) →
      ∀ᶠ s in l, DifferentiableAt ℝ a s := fun {a v} hv h => by
    have h0 : v ≠ 0 := by rintro rfl; simp at hv
    filter_upwards [h.eventually_ne h0] with s hs
    by_contra h5; exact hs (deriv_zero_of_not_differentiableAt h5)
  refine ((h.const_smul u').add (h'.const_smul u)).congr' ?_
  filter_upwards [ed hv h, ed hw h'] with s h1 h2
  exact ((h1.hasDerivAt.const_smul u').add (h2.hasDerivAt.const_smul u)).deriv.symm

theorem kas_combo {a b : ℝ → V n} {P Q : V n} (ha : TL (kas p) (pos n) a P Q)
    (hb : TL (kas p) (pos n) b P Q) (hab : ∀ t ∈ Icc (0 : ℝ) 1, b t 0 = a t 0) {u : ℝ}
    (hu : u ∈ Icc (0 : ℝ) 1) : TL (kas p) (pos n) (fun t => (1 - u) • a t + u • b t) P Q := by
  have h0 : ∀ t ∈ Icc (0 : ℝ) 1, ((1 - u) • a t + u • b t) 0 = a t 0 := fun t ht => by
    change (1 - u) * a t 0 + u * b t 0 = _; rw [hab t ht]; ring
  refine ⟨(ha.cont.const_smul (1 - u)).add (hb.cont.const_smul u), ?_, ?_, fun t ht => ?_, ?_, ?_, ?_⟩
  · simp only [ha.src, hb.src]; module
  · simp only [ha.tgt, hb.tgt]; module
  · change 0 < ((1 - u) • a t + u • b t) 0; rw [h0 t ht]; exact ha.mem t ht
  · obtain ⟨S, hS, hd⟩ := ha.pw
    obtain ⟨S', hS', hd'⟩ := hb.pw
    refine ⟨S ∪ S', hS.union hS', fun t ht hts => ?_⟩
    rw [mem_union, not_or] at hts
    exact ((hd t ht hts.1).const_smul (1 - u)).add ((hd' t ht hts.2).const_smul u)
  · intro t ht
    have ht' := Ico_subset_Icc_self ht
    obtain ⟨v, hv, hl⟩ := ha.right t ht
    obtain ⟨w, hw, hl'⟩ := hb.right t ht
    exact ⟨_, futAt_combo (ha.mem t ht') hv hw (hab t ht') (h0 t ht') hu, deriv_combo hv.1 hw.1 hl hl' _ _⟩
  · intro t ht
    have ht' := Ioc_subset_Icc_self ht
    obtain ⟨v, hv, hl⟩ := ha.left t ht
    obtain ⟨w, hw, hl'⟩ := hb.left t ht
    exact ⟨_, futAt_combo (ha.mem t ht') hv hw (hab t ht') (h0 t ht') hu, deriv_combo hv.1 hw.1 hl hl' _ _⟩

/-! ## Limits of monotone families -/

/-- The coordinate velocity is integrable: `|Δxᵢ| ≤ Δ(t^{1-pᵢ}/(1-pᵢ))`. -/
theorem kas_dx_le (hp : ∀ i, p i < 1) {γ : ℝ → V n} {x y : V n} (h : TL (kas p) (pos n) γ x y)
    (i : Fin n) : |y i.succ - x i.succ| ≤ ctime (p i) (y 0) - ctime (p i) (x 0) := by
  let π : Fin (n + 1) → V n →L[ℝ] ℝ := fun i => ContinuousLinearMap.proj (R := ℝ) (φ := fun _ => ℝ) i
  have key : ∀ ε : ℝ, |ε| ≤ 1 → 0 ≤ (ctime (p i) (y 0) + ε * y i.succ) - (ctime (p i) (x 0) + ε * x i.succ) := by
    intro ε hε
    have hF : ∀ z : V n, 0 < z 0 → HasFDerivAt (fun z : V n => ctime (p i) (π 0 z) + ε * π i.succ z)
        (z 0 ^ (-p i) • π 0 + ε • π i.succ) z := fun z hz =>
      (HasDerivAt.comp_hasFDerivAt (f := π 0) z (hasDerivAt_ctime (hp i) hz) (π 0).hasFDerivAt).add
        ((π i.succ).hasFDerivAt.const_mul ε)
    have := h.length_le (Ω := fun _ => 0) (F := fun z : V n => ctime (p i) (π 0 z) + ε * π i.succ z)
      (fun t ht => (ContDiffAt.comp (g := ctime (p i)) (f := π 0) _ (contDiffAt_ctime (h.mem t ht))
        (π 0).contDiff.contDiffAt).add (contDiffAt_const.mul (π i.succ).contDiff.contDiffAt))
      (fun _ _ => le_rfl) (fun t ht v hv => by
        have h0 : 0 < γ t 0 := h.mem t ht
        rw [(hF _ h0).fderiv, zero_mul]
        change 0 ≤ γ t 0 ^ (-p i) * v 0 + ε * v i.succ
        obtain ⟨h2, h3⟩ := futAt_kas.1 hv
        have h4 : γ t 0 ^ (2 * p i) * v i.succ ^ 2 ≤ nsq p (γ t 0) fun i => v i.succ :=
          Finset.single_le_sum (f := fun i => γ t 0 ^ (2 * p i) * v i.succ ^ 2)
            (fun _ _ => mul_nonneg (Real.rpow_nonneg h0.le _) (sq_nonneg _)) (Finset.mem_univ i)
        have h5 := Real.rpow_pos_of_pos h0 (p i)
        have e2 : γ t 0 ^ (2 * p i) = (γ t 0 ^ p i) ^ 2 := by
          rw [← Real.rpow_natCast, ← Real.rpow_mul h0.le]; congr 1; push_cast; ring
        have h6 : |γ t 0 ^ p i * v i.succ| ≤ v 0 :=
          abs_le_of_sq_le_sq (by rw [mul_pow, ← e2]; linarith) h2.le
        rw [Real.rpow_neg h0.le]
        have h7 : |ε * v i.succ| ≤ (γ t 0 ^ p i)⁻¹ * v 0 := by
          rw [abs_mul, ← div_eq_inv_mul, le_div_iff₀ h5]
          rw [abs_mul, abs_of_pos h5] at h6
          calc |ε| * |v i.succ| * γ t 0 ^ p i ≤ 1 * |v i.succ| * γ t 0 ^ p i := by gcongr
            _ ≤ v 0 := by linarith
        linarith [(abs_le.1 h7).1])
    have e : length (kas p) (fun _ => 0) γ = 0 := by simp [length]
    rw [e] at this; exact this
  have h1 := key 1 (by simp)
  have h2 := key (-1) (by simp)
  rw [abs_le]; constructor <;> linarith

/-- An auxiliary map for which chronological pairs have causal differences. -/
noncomputable def Psi (p : Fin n → ℝ) (z : V n) : V n :=
  vc (∑ i, ctime (p i) (z 0)) fun i => z i.succ

theorem Psi_cfut (hp : ∀ i, p i < 1) {x y : V n} (h : ∃ γ, TL (kas p) (pos n) γ x y) :
    CFut (Psi p y - Psi p x) := by
  obtain ⟨γ, hγ⟩ := h
  have h1 := kas_dx_le hp hγ
  have h0 : ∀ i, 0 ≤ ctime (p i) (y 0) - ctime (p i) (x 0) := fun i => (abs_nonneg _).trans (h1 i)
  have e : (Psi p y - Psi p x) 0 = ∑ i, (ctime (p i) (y 0) - ctime (p i) (x 0)) := by
    simp [Psi, Finset.sum_sub_distrib]
  refine ⟨by rw [e]; exact Finset.sum_nonneg fun i _ => h0 i, ?_⟩
  rw [η_eq, e, ← sq]
  have h2 : sdot (Psi p y - Psi p x) (Psi p y - Psi p x) ≤
      ∑ i, (ctime (p i) (y 0) - ctime (p i) (x 0)) ^ 2 := by
    refine Finset.sum_le_sum fun i _ => ?_
    rw [← sq]
    exact sq_le_sq' (by simpa [Psi] using (abs_le.1 (h1 i)).1) (by simpa [Psi] using (abs_le.1 (h1 i)).2)
  have h3 := Finset.sum_sq_le_sq_sum_of_nonneg (s := Finset.univ) fun i _ => h0 i
  linarith

theorem vc_cfut {a : ℝ} (ha : 0 ≤ a) : CFut (vc a 0 : V n) := by
  refine ⟨ha, ?_⟩; rw [η_eq]; simp [sdot]; positivity

/-- A chronological family with bounded time converges. -/
theorem kas_limit (hp : ∀ i, p i < 1) {f : ℝ → V n}
    (hf : ∀ s t : ℝ, 0 < s → s < t → t < 1 → ∃ γ, TL (kas p) (pos n) γ (f s) (f t)) {B : ℝ}
    (hB : ∀ t ∈ Ioo (0 : ℝ) 1, f t 0 ≤ B) : ∃ L, Tendsto f (𝓝[<] 1) (𝓝 L) := by
  have hm : ∀ t ∈ Ioo (0 : ℝ) 1, 0 < f t 0 := fun t ht => by
    obtain ⟨γ, hγ⟩ := hf (t / 2) t (by linarith [ht.1]) (by linarith [ht.1]) ht.2
    exact hγ.tgt ▸ hγ.mem 1 (by simp)
  obtain ⟨L, hL⟩ := exists_limit (f := fun t => Psi p (f t)) (fun s hs t ht hst => by
    rcases hst.eq_or_lt with rfl | hst
    · rw [sub_self]; exact CFut.zero
    · exact Psi_cfut hp (hf s t hs.1 hst ht.2)) (B := ∑ i, ctime (p i) B) (fun t ht =>
      Finset.sum_le_sum fun i _ => div_le_div_of_nonneg_right
        (Real.rpow_le_rpow (hm t ht).le (hB t ht) (by linarith [hp i])) (by linarith [hp i]))
  obtain ⟨T, hT⟩ := exists_limit (f := fun t => (vc (f t 0) 0 : V n)) (fun s hs t ht hst => by
    rcases hst.eq_or_lt with rfl | hst
    · rw [sub_self]; exact CFut.zero
    · obtain ⟨γ, hγ⟩ := hf s t hs.1 hst ht.2
      have := hγ.time_lt
      convert vc_cfut (n := n) (sub_pos.2 this).le using 1
      funext i; refine Fin.cases rfl (fun i => ?_) i
      simp) hB
  refine ⟨vc (T 0) fun i => L i.succ, tendsto_pi_nhds.2 fun i => ?_⟩
  refine Fin.cases ?_ (fun i => ?_) i
  · exact tendsto_pi_nhds.1 hT 0
  · exact tendsto_pi_nhds.1 hL i.succ

/-- The same toward the past. -/
theorem kas_limit_past (hp : ∀ i, p i < 1) {f : ℝ → V n} {r₀ : ℝ} (hr₀ : 0 < r₀)
    (hf : ∀ s t : ℝ, 0 < s → s < t → t < r₀ → ∃ γ, TL (kas p) (pos n) γ (f s) (f t)) :
    ∃ L, Tendsto f (𝓝[>] 0) (𝓝 L) := by
  have hm : ∀ t ∈ Ioo 0 r₀, 0 < f t 0 := fun t ht => by
    obtain ⟨γ, hγ⟩ := hf (t / 2) t (by linarith [ht.1]) (by linarith [ht.1]) ht.2
    exact hγ.tgt ▸ hγ.mem 1 (by simp)
  have rev : ∀ F : V n → V n, (∀ x y, (∃ γ, TL (kas p) (pos n) γ x y) → CFut (F y - F x)) →
      (∀ x : V n, 0 < x 0 → 0 ≤ F x 0) → ∃ L, Tendsto (fun s => F (f s)) (𝓝[>] 0) (𝓝 L) := by
    intro F h1 h2
    have hin : ∀ t ∈ Ioo (0 : ℝ) 1, r₀ * (1 - t) ∈ Ioo 0 r₀ := fun t ht =>
      ⟨mul_pos hr₀ (by linarith [ht.2]), by nlinarith [ht.1]⟩
    obtain ⟨L, hL⟩ := exists_limit (f := fun t => -F (f (r₀ * (1 - t)))) (B := 0)
      (fun s hs t ht hst => by
        rcases hst.eq_or_lt with rfl | hst
        · rw [sub_self]; exact CFut.zero
        · rw [neg_sub_neg]
          exact h1 _ _ (hf _ _ (hin t ht).1 (by nlinarith) (hin s hs).2))
      (fun t ht => by
        have := h2 _ (hm _ (hin t ht)); simp only [Pi.neg_apply]; linarith)
    refine ⟨-L, ?_⟩
    have h3 : Tendsto (fun s : ℝ => 1 - s / r₀) (𝓝[>] 0) (𝓝[<] 1) := by
      refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
      · have : Continuous fun s : ℝ => 1 - s / r₀ := by fun_prop
        simpa using (this.tendsto 0).mono_left nhdsWithin_le_nhds
      · filter_upwards [self_mem_nhdsWithin] with s hs
        have : 0 < s / r₀ := div_pos hs hr₀
        change 1 - s / r₀ < 1; linarith
    refine (hL.comp h3).neg.congr fun s => ?_
    simp only [Function.comp, neg_neg]
    rw [sub_sub_cancel, mul_div_cancel₀ _ hr₀.ne']
  obtain ⟨L, hL⟩ := rev (Psi p) (fun x y h => Psi_cfut hp h) fun x hx => by
    change 0 ≤ ∑ i, ctime (p i) (x 0)
    exact Finset.sum_nonneg fun i _ => (ctime_pos (hp i) hx).le
  obtain ⟨T, hT⟩ := rev (fun x => vc (x 0) 0) (fun x y ⟨γ, hγ⟩ => by
    convert vc_cfut (n := n) (sub_pos.2 hγ.time_lt).le using 1
    funext i; refine Fin.cases rfl (fun i => ?_) i
    simp) fun x hx => hx.le
  refine ⟨vc (T 0) fun i => L i.succ, tendsto_pi_nhds.2 fun i => ?_⟩
  refine Fin.cases ?_ (fun i => ?_) i
  · exact tendsto_pi_nhds.1 hT 0
  · exact tendsto_pi_nhds.1 hL i.succ

/-! ## Completeness -/

/-- A curve plus a linear motion. -/
theorem _root_.Flrw.TL.add_linear {𝔥 𝔥' : Met n} {M M' : Set (V n)} {γ : ℝ → V n} {x y : V n}
    (h : TL 𝔥 M γ x y) (w : V n) (hm : ∀ t ∈ Icc (0 : ℝ) 1, γ t + t • w ∈ M')
    (hr : ∀ t ∈ Ico (0 : ℝ) 1, ∀ v, FutAt 𝔥 (γ t) v → Tendsto (deriv γ) (𝓝[>] t) (𝓝 v) →
      FutAt 𝔥' (γ t + t • w) (v + w))
    (hl : ∀ t ∈ Ioc (0 : ℝ) 1, ∀ v, FutAt 𝔥 (γ t) v → Tendsto (deriv γ) (𝓝[<] t) (𝓝 v) →
      FutAt 𝔥' (γ t + t • w) (v + w)) : TL 𝔥' M' (fun t => γ t + t • w) x (y + w) := by
  have hd : ∀ {l : Filter ℝ} {v : V n}, 0 < v 0 → Tendsto (deriv γ) l (𝓝 v) →
      Tendsto (deriv fun t => γ t + t • w) l (𝓝 (v + w)) := fun {l v} hv hl => by
    have h0 : v ≠ 0 := by rintro rfl; simp at hv
    refine (hl.add_const w).congr' ?_
    filter_upwards [hl.eventually_ne h0] with s hs
    have h1 : DifferentiableAt ℝ γ s := by
      by_contra h5; exact hs (deriv_zero_of_not_differentiableAt h5)
    have h2 : HasDerivAt (fun t : ℝ => t • w) w s := by simpa using (hasDerivAt_id s).smul_const w
    exact (h1.hasDerivAt.add h2).deriv.symm
  refine ⟨h.cont.add (by fun_prop), by simp [h.src], by simp [h.tgt], hm, ?_, fun t ht => ?_, fun t ht => ?_⟩
  · obtain ⟨S, hS, hs⟩ := h.pw
    exact ⟨S, hS, fun t ht hts => (hs t ht hts).add (by fun_prop)⟩
  · obtain ⟨v, hv, hl'⟩ := h.right t ht
    exact ⟨_, hr t ht v hv hl', hd hv.1 hl'⟩
  · obtain ⟨v, hv, hl'⟩ := h.left t ht
    exact ⟨_, hl t ht v hv hl', hd hv.1 hl'⟩

theorem exists_exponent (hp : ∀ i, 0 < p i) : ∃ q : ℝ, 0 < q ∧ q ≤ 1 ∧ ∀ i, q ≤ 2 * p i := by
  obtain ⟨B, hB⟩ := Finset.exists_le (Finset.univ.image fun i => (2 * p i)⁻¹)
  have h1 : 0 < max 1 B := lt_max_of_lt_left one_pos
  refine ⟨(max 1 B)⁻¹, inv_pos.2 h1, inv_le_one_of_one_le₀ (le_max_left _ _), fun i => ?_⟩
  have h2 := hB _ (Finset.mem_image_of_mem _ (Finset.mem_univ i))
  exact inv_le_of_inv_le₀ (by linarith [hp i]) (h2.trans (le_max_right _ _))

/-- **Curves moved to earlier times become long.** -/
theorem shifted_length (hp : ∀ i, 0 < p i) {q : ℝ} (hq : 0 < q) (hq1 : q ≤ 1) (hqp : ∀ i, q ≤ 2 * p i)
    {γ : ℝ → V n} {x y : V n} (h : TL (kas p) (pos n) γ x y) {D : ℝ} (hD : 0 < D) (hDx : D < x 0) :
    ∃ β, TL (kas p) (pos n) β (x - D • e0) (y - D • e0) ∧
      2 * √(q * D) * (√(y 0) - √(x 0)) ≤ length (kas p) (fun _ => 1) β := by
  let φ : V n → V n := fun z => z - D • e0
  have hφ : ∀ z v, fderiv ℝ φ z v = v := fun z v => by
    rw [show fderiv ℝ φ z = _ from ((hasFDerivAt_id z).sub_const (D • e0)).fderiv]; rfl
  have hφs : ∀ z, ContDiffAt ℝ 1 φ z := fun z => contDiffAt_id.sub contDiffAt_const
  have φ0 : ∀ z, φ z 0 = z 0 - D := fun z => by simp [φ, e0]
  have hge : ∀ t ∈ Icc (0 : ℝ) 1, x 0 ≤ γ t 0 := fun t ht => by
    rcases ht.1.eq_or_lt with h0 | h0
    · rw [← h0, h.src]
    · have := (h.sub le_rfl h0 ht.2).time_lt
      rw [h.src] at this; exact this.le
  have hin : ∀ t ∈ Icc (0 : ℝ) 1, φ (γ t) ∈ pos n := fun t ht => by
    change 0 < φ (γ t) 0; rw [φ0]; linarith [hge t ht]
  let g : Met n := fun z => kas p (z + D • e0)
  have hg : TL g (pos n) (φ ∘ γ) (φ x) (φ y) := h.map (fun t _ => hφs _) hin fun t ht v hv => by
    rw [hφ]; change FutAt (kas p) (φ (γ t) + D • e0) v
    simpa only [φ, sub_add_cancel] using hv
  have hk : TL (kas p) (pos n) (φ ∘ γ) (φ x) (φ y) := h.map (fun t _ => hφs _) hin fun t ht v hv => by
    rw [hφ]
    rw [futAt_kas] at hv ⊢
    refine ⟨hv.1, (nsq_mono (fun i => (hp i).le) (hin t ht).le ?_ _).trans_lt hv.2⟩
    rw [φ0]; linarith
  refine ⟨φ ∘ γ, hk, ?_⟩
  let π : V n →L[ℝ] ℝ := ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin (n + 1) => ℝ) 0
  have hF : ∀ z : V n, 0 < z 0 → HasFDerivAt (fun z : V n => 2 * √(q * D) * √(π z + D))
      ((2 * √(q * D) * (1 / (2 * √(z 0 + D)))) • π) z := fun z hz => by
    have h1 : HasDerivAt (fun t : ℝ => 2 * √(q * D) * √(t + D)) (2 * √(q * D) * (1 / (2 * √(z 0 + D)))) (z 0) :=
      (((hasDerivAt_id (z 0)).add_const D).sqrt (by simp only [id]; linarith)).const_mul _
    exact HasDerivAt.comp_hasFDerivAt (f := π) z h1 π.hasFDerivAt
  have key := hg.le_length hk (kas_continuousOn p) (F := fun z : V n => 2 * √(q * D) * √(π z + D))
    (fun t ht => by
      have : 0 < (φ ∘ γ) t 0 := hin t ht
      exact contDiffAt_const.mul (((π.contDiff.contDiffAt).add contDiffAt_const).sqrt
        (by change (φ ∘ γ) t 0 + D ≠ 0; linarith)))
    (fun t ht v hv => by
      have hz : 0 < (φ ∘ γ) t 0 := hin t ht
      set z := (φ ∘ γ) t
      rw [(hF z hz).fderiv]
      have hv' := futAt_kas.1 (show FutAt (kas p) (z + D • e0) v from hv)
      have e1 : (z + D • e0 : V n) 0 = z 0 + D := by simp [e0]
      rw [e1] at hv'
      set T := z 0 + D with hT
      have hT0 : 0 < T := by linarith
      have h1 : nsq p (z 0) (fun i => v i.succ) ≤ (z 0 / T) ^ q * nsq p T fun i => v i.succ := by
        rw [nsq, nsq, Finset.mul_sum]
        refine Finset.sum_le_sum fun i _ => ?_
        have h2 : z 0 ^ (2 * p i) = (z 0 / T) ^ (2 * p i) * T ^ (2 * p i) := by
          rw [← Real.mul_rpow (div_pos hz hT0).le hT0.le, div_mul_cancel₀ _ hT0.ne']
        have h3 : (z 0 / T) ^ (2 * p i) ≤ (z 0 / T) ^ q :=
          Real.rpow_le_rpow_of_exponent_ge (div_pos hz hT0) ((div_le_one hT0).2 (by linarith)) (hqp i)
        rw [h2, ← mul_assoc]
        gcongr
      have h4 : (z 0 / T) ^ q ≤ 1 - q * D / T := by
        have := _root_.rpow_one_add_le_one_add_mul_self (s := -(D / T)) (p := q)
          (by have := (div_le_one hT0).2 (show D ≤ T by linarith); linarith) hq.le hq1
        have e2 : 1 + -(D / T) = z 0 / T := by rw [hT]; field_simp; ring
        rw [e2] at this
        refine this.trans (le_of_eq (by ring))
      have h5 : 0 ≤ (z 0 / T) ^ q := Real.rpow_nonneg (div_pos hz hT0).le _
      have h6 : q * D / T * v 0 ^ 2 ≤ -kas p z v v := by
        rw [kas_self]
        have a1 := mul_le_mul_of_nonneg_left hv'.2.le h5
        have a2 := mul_le_mul_of_nonneg_right h4 (sq_nonneg (v 0))
        nlinarith
      refine le_trans (le_of_eq ?_) (Real.sqrt_le_sqrt h6)
      change 2 * √(q * D) * (1 / (2 * √T)) * v 0 = _
      rw [Real.sqrt_mul (show 0 ≤ q * D / T by positivity), Real.sqrt_sq hv'.1.le,
        Real.sqrt_div (show 0 ≤ q * D by positivity)]
      field_simp)
  have e3 : ∀ z : V n, π (φ z) + D = z 0 := fun z => by change φ z 0 + D = _; rw [φ0]; ring
  simp only [e3] at key
  rw [mul_sub]; exact key

/-- A vertical segment. -/
theorem kas_vert {z : V n} (hz : 0 < z 0) {D : ℝ} (hD : 0 < D) :
    ∃ γ, TL (kas p) (pos n) γ z (z + D • e0) := by
  have e : (z + D • e0) - z = D • (e0 : V n) := by abel
  refine ⟨_, TL.seg (fun t ht => ?_) fun t ht => ?_⟩
  · have := mul_nonneg ht.1 hD.le
    rw [e]; change 0 < z 0 + t * (D * (e0 : V n) 0)
    have : (e0 : V n) 0 = 1 := by simp [e0]
    rw [this]; linarith
  · rw [e, futAt_kas]
    have h0 : ∀ i : Fin n, (D • (e0 : V n)) i.succ = 0 := fun i => by simp [e0]
    have h1 : (D • (e0 : V n)) 0 = D := by simp [e0]
    simp only [h0, h1]
    exact ⟨hD, by simp only [nsq]; simp; positivity⟩

/-- **(H-a) for the anisotropic metrics.** -/
theorem causal_kas (h0 : ∀ i, 0 < p i) (h1 : ∀ i, p i < 1) : Causal (pos n) (kas p) where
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
    have hch : ∀ s t : ℝ, 0 < s → s < t → t < 1 → ∃ c, TL (kas p) (pos n) c (γ s) (γ t) :=
      fun s t a b c => ⟨_, hγ s t a.le b c⟩
    have hpos : ∀ t ∈ Ioo (0 : ℝ) 1, 0 < γ t 0 := fun t ht => by
      obtain ⟨c, hc⟩ := hch (t / 2) t (by linarith [ht.1]) (by linarith [ht.1]) ht.2
      exact hc.tgt ▸ hc.mem 1 (by simp)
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
      obtain ⟨q, hq, hq1, hqp⟩ := exists_exponent h0
      -- the first part, moved gradually to earlier times
      obtain ⟨c, hc, c0, _, _⟩ := (hγ s₀ s₁ hs₀.1.le hs₁ hs₁').reparam
      obtain ⟨θ, hθ, hcθ⟩ := hc.slack (kas_continuousOn p)
      have hT0 := hpos s₀ hs₀
      have hL := sub_pos.2 hc.time_lt
      set L := γ s₁ 0 - γ s₀ 0 with hLdef
      obtain ⟨cr, cl⟩ := hcθ.time_comp c0
      let D := min (θ * L / 2) (γ s₀ 0 / 2)
      have hθ0 := hθ.1
      have hD : 0 < D := lt_min (by positivity) (by positivity)
      have hD1 : D ≤ θ * L / 2 := min_le_left _ _
      have hD2 : D ≤ γ s₀ 0 / 2 := min_le_right _ _
      have hDL : D < L := by nlinarith [hθ.2]
      have w0 : (-(D • (e0 : V n))) 0 = -D := by simp [e0]
      have ws : ∀ i : Fin n, (-(D • (e0 : V n))) i.succ = 0 := fun i => by simp [e0]
      have ct : ∀ t ∈ Icc (0 : ℝ) 1, 0 < (c t + t • -(D • (e0 : V n))) 0 ∧
          (c t + t • -(D • (e0 : V n))) 0 ≤ c t 0 := fun t ht => by
        have e : (c t + t • -(D • (e0 : V n))) 0 = c t 0 - t * D := by
          change c t 0 + t * (-(D • (e0 : V n))) 0 = _; rw [w0]; ring
        have a1 := mul_nonneg ht.1 hD.le
        have a2 : t * D ≤ D := by nlinarith [ht.2]
        have a3 := mul_nonneg ht.1 hL.le
        rw [e, c0 t ht]; constructor <;> nlinarith
      have hf : ∀ t ∈ Icc (0 : ℝ) 1, ∀ v, FutAt (narrow (kas p) θ) (c t) v → v 0 = L →
          FutAt (kas p) (c t + t • -(D • (e0 : V n))) (v + -(D • (e0 : V n))) := by
        intro t ht v hv hv0
        have h2 := hv.2
        rw [narrow_apply, kas_self, hv0] at h2
        rw [futAt_kas]
        have e1 : (v + -(D • (e0 : V n))) 0 = L - D := by rw [Pi.add_apply, w0, hv0]; ring
        have e2 : (fun i : Fin n => (v + -(D • (e0 : V n))) i.succ) = fun i => v i.succ := by
          funext i; rw [Pi.add_apply, ws, add_zero]
        rw [e1, e2]
        refine ⟨by linarith, (nsq_mono (fun i => (h0 i).le) (ct t ht).1.le (ct t ht).2 _).trans_lt ?_⟩
        have h3 : (1 - θ) * L ^ 2 ≤ (L - D) ^ 2 := by nlinarith [mul_pos hθ0 hL]
        nlinarith
      have hA := hcθ.add_linear (𝔥' := kas p) (M' := pos n) (-(D • (e0 : V n)))
        (fun t ht => (ct t ht).1)
        (fun t ht v hv hl => by
          obtain ⟨w, _, hw, hwl⟩ := cr t ht
          exact hf t (Ico_subset_Icc_self ht) v hv (by rw [tendsto_nhds_unique hl hwl, hw]))
        (fun t ht v hv hl => by
          obtain ⟨w, _, hw, hwl⟩ := cl t ht
          exact hf t (Ioc_subset_Icc_self ht) v hv (by rw [tendsto_nhds_unique hl hwl, hw]))
      rw [← sub_eq_add_neg] at hA
      -- the second part, moved by a constant
      have hqD : 0 < 2 * √(q * D) := by positivity
      obtain ⟨t, ht, htB⟩ := hb (max (γ s₁ 0) ((|C| / (2 * √(q * D)) + √(γ s₁ 0)) ^ 2))
      have hs₁t : s₁ < t := by
        by_contra h
        rcases (not_lt.1 h).eq_or_lt with h | h
        · rw [h] at htB; exact absurd (le_max_left _ _) (not_le.2 htB)
        · obtain ⟨c', hc'⟩ := hch t s₁ ht.1 h hs₁'
          exact absurd ((le_max_left _ _).trans_lt htB) (not_lt.2 hc'.time_lt.le)
      obtain ⟨β, hβ, hβl⟩ := shifted_length h0 hq hq1 hqp (hγ s₁ t (hs₀.1.trans hs₁).le hs₁t ht.2) hD
        (by linarith [hc.time_lt])
      have hz : 0 < (γ t - D • (e0 : V n)) 0 := hβ.tgt ▸ hβ.mem 1 (by simp)
      obtain ⟨δ, hδ⟩ := kas_vert (p := p) hz hD
      rw [sub_add_cancel] at hδ
      obtain ⟨β₁, hβ₁, l1⟩ := hA.trans_length (kas_continuousOn p) hβ
      obtain ⟨β₂, hβ₂, l2⟩ := hβ₁.trans_length (kas_continuousOn p) hδ
      refine ⟨t, ⟨hs₁.trans hs₁t, ht.2⟩, β₂, hβ₂, ?_⟩
      have n1 := length_nonneg (𝔥 := kas p) fun t => c t + t • -(D • (e0 : V n))
      have n2 := length_nonneg (𝔥 := kas p) δ
      have h5 : |C| / (2 * √(q * D)) + √(γ s₁ 0) < √(γ t 0) :=
        Real.lt_sqrt_of_sq_lt ((le_max_right _ _).trans_lt htB)
      have h6 : |C| < 2 * √(q * D) * (√(γ t 0) - √(γ s₁ 0)) := by
        rw [← div_lt_iff₀' hqD]; linarith
      have := le_abs_self C
      rw [l2, l1]; linarith

end Flrw.Gen

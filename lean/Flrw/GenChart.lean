import Flrw.Future

/-! # Continuous extensions of a general metric `𝔥` on a subset `M` of `ℝ^(1+n)`

Same definitions and proofs as in `Flrw/Extension.lean`, with `(M, 𝔥)` in place of
`(pos n, flrw p)`. Coordinate `0` is a time function of `𝔥` (`Causal.spacelike`). -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

variable {n : ℕ} {M : Set (V n)} {𝔥 : Met n}

/-- A chart domain `U` with a continuous Lorentzian metric `g`, and the part `W` of `U` that belongs
to `(M,𝔥)`, with coordinates `ψ` on `W`. The fields are those of `Flrw.ExtChart`. -/
structure ExtChart (M : Set (V n)) (𝔥 : Met n) where
  U : Set (V n)
  isOpen_U : IsOpen U
  g : Met n
  cont : ContinuousOn g U
  lorentz : ∀ z ∈ U, LorentzAt g z
  W : Set (V n)
  isOpen_W : IsOpen W
  W_sub : W ⊆ U
  ψ : V n → V n
  smooth : ∀ z ∈ W, ContDiffAt ℝ 1 ψ z
  maps : ∀ z ∈ W, ψ z ∈ M
  inj : InjOn ψ W
  /-- `ψ` is an isometry: `g = ψ^* 𝔥` on `W`. -/
  isometry : ∀ z ∈ W, ∀ u v, 𝔥 (ψ z) (fderiv ℝ ψ z u) (fderiv ℝ ψ z v) = g z u v
  /-- `W` is all of `M ∩ U` (see `Flrw.ExtChart.closed`). -/
  closed : ∀ (x : ℕ → V n) (z P : V n), (∀ k, x k ∈ W) → Tendsto x atTop (𝓝 z) → z ∈ U →
    P ∈ M → Tendsto (fun k => ψ (x k)) atTop (𝓝 P) → z ∈ W

/-- **A continuous extension of `(M,𝔥)`, local form**: an `ExtChart` with a boundary point `q` of `M`
in the chart. -/
structure LocalExtension (M : Set (V n)) (𝔥 : Met n) extends ExtChart M 𝔥 where
  q : V n
  q_mem : q ∈ U
  q_closure : q ∈ closure W
  q_not_mem : q ∉ W

/-- **(H-a) The causal facts on `(M,𝔥)`** that the proof uses. -/
structure Causal (M : Set (V n)) (𝔥 : Met n) : Prop where
  /-- Vectors without time component are not timelike: `t = z 0` is a time function. -/
  spacelike : ∀ z ∈ M, ∀ w : V n, w 0 = 0 → 0 ≤ 𝔥 z w w
  /-- Two timelike curves of `M` with common endpoints are homotopic with fixed endpoints through
  timelike curves of `M`, up to reparametrization of the first and the last curve. -/
  homotopy : ∀ {α β : ℝ → V n} {P Q : V n}, TL 𝔥 M α P Q → TL 𝔥 M β P Q → ∃ H : ℝ → ℝ → V n,
    (∀ u ∈ Icc (0 : ℝ) 1, TL 𝔥 M (H u) P Q) ∧
    ContinuousOn (fun q : ℝ × ℝ => H q.1 q.2) (Icc 0 1 ×ˢ Icc 0 1) ∧
    (∀ t ∈ Icc (0 : ℝ) 1, H 0 t ∈ α '' Icc 0 1) ∧ ∀ t ∈ Icc (0 : ℝ) 1, β t ∈ H 1 '' Icc 0 1
  /-- Weak future completeness: a future directed timelike curve on `[0,1)` has a limit in `M`, or
  the separation from each of its points to its later points is unbounded. -/
  complete : ∀ γ : ℝ → V n, (∀ s t : ℝ, 0 ≤ s → s < t → t < 1 →
      TL 𝔥 M (fun τ => γ (s + (t - s) * τ)) (γ s) (γ t)) →
    (∃ P ∈ M, Tendsto γ (𝓝[<] 1) (𝓝 P)) ∨
    ∀ s ∈ Ioo (0 : ℝ) 1, ∀ C : ℝ, ∃ t ∈ Ioo s 1, ∃ β, TL 𝔥 M β (γ s) (γ t) ∧
      C < length 𝔥 (fun _ => 1) β

/-! ## The inverse of the coordinates -/

namespace ExtChart

variable (E : ExtChart M 𝔥)

/-- The inverse of `ψ`. -/
noncomputable def χ : V n → V n := Function.invFunOn E.ψ E.W

variable {E}

theorem χ_ψ {z : V n} (hz : z ∈ E.W) : E.χ (E.ψ z) = z := E.inj.leftInvOn_invFunOn hz

theorem fderiv_inj {z : V n} (hz : z ∈ E.W) : Function.Injective (fderiv ℝ E.ψ z) := by
  rw [injective_iff_map_eq_zero]
  intro u hu
  obtain ⟨A, hA⟩ := E.lorentz z (E.W_sub hz)
  have h1 : A.symm u = 0 := η_nondeg fun y => by
    rw [← hA, ContinuousLinearEquiv.apply_symm_apply, ← E.isometry z hz, hu]; simp
  simpa using h1

theorem exists_equiv {z : V n} (hz : z ∈ E.W) :
    ∃ f : V n ≃L[ℝ] V n, HasFDerivAt E.ψ (f : V n →L[ℝ] V n) z := by
  let f := (LinearEquiv.ofInjectiveEndo (fderiv ℝ E.ψ z : V n →ₗ[ℝ] V n)
    (fderiv_inj hz)).toContinuousLinearEquiv
  refine ⟨f, ?_⟩
  have h := ((E.smooth z hz).differentiableAt (by norm_num)).hasFDerivAt
  have e : (f : V n →L[ℝ] V n) = fderiv ℝ E.ψ z := by ext v; rfl
  rwa [e]

/-- Inverse function theorem: `ψ(W)` is a neighborhood of `ψ z`, `χ` is `C¹` there, and the
derivatives are inverse to each other. -/
theorem χ_good {z : V n} (hz : z ∈ E.W) : E.ψ '' E.W ∈ 𝓝 (E.ψ z) ∧ ContDiffAt ℝ 1 E.χ (E.ψ z) ∧
    ∀ v, fderiv ℝ E.ψ z (fderiv ℝ E.χ (E.ψ z) v) = v := by
  obtain ⟨f, hf⟩ := exists_equiv hz
  have hs := E.smooth z hz
  have hst : HasStrictFDerivAt E.ψ (f : V n →L[ℝ] V n) z :=
    hs.hasStrictFDerivAt hf (by norm_num)
  have hi : E.ψ '' E.W ∈ 𝓝 (E.ψ z) := by
    rw [← hst.map_nhds_eq_of_equiv]; exact image_mem_map (E.isOpen_W.mem_nhds hz)
  have hl := hs.to_localInverse hf (by norm_num)
  have h1 : ∀ᶠ y in 𝓝 (E.ψ z), hs.localInverse hf (by norm_num) y ∈ E.W :=
    hl.continuousAt.eventually_mem
      (by rw [show hs.localInverse hf (by norm_num) (E.ψ z) = z from hst.localInverse_apply_image]
          exact E.isOpen_W.mem_nhds hz)
  have h2 : ∀ᶠ y in 𝓝 (E.ψ z), E.ψ (hs.localInverse hf (by norm_num) y) = y :=
    hst.eventually_right_inverse
  have hc : ContDiffAt ℝ 1 E.χ (E.ψ z) := hl.congr_of_eventuallyEq (by
    filter_upwards [h1, h2] with y h1 h2
    conv_lhs => rw [← h2]
    exact χ_ψ h1)
  refine ⟨hi, hc, fun v => ?_⟩
  have h3 : E.ψ ∘ E.χ =ᶠ[𝓝 (E.ψ z)] (id : V n → V n) := by
    filter_upwards [hi] with y ⟨w, hw, hy⟩
    rw [Function.comp, ← hy, χ_ψ hw]; rfl
  have h4 := h3.fderiv_eq (𝕜 := ℝ)
  have h5 : HasFDerivAt E.ψ (fderiv ℝ E.ψ z) (E.χ (E.ψ z)) := by
    rw [χ_ψ hz]; exact (hs.differentiableAt (by norm_num)).hasFDerivAt
  have h6 := h5.comp (E.ψ z) (hc.differentiableAt (by norm_num)).hasFDerivAt
  rw [h6.fderiv, fderiv_id] at h4
  exact congrArg (fun L : V n →L[ℝ] V n => L v) h4

theorem isOpen_image : IsOpen (E.ψ '' E.W) :=
  isOpen_iff_mem_nhds.2 (by rintro _ ⟨z, hz, rfl⟩; exact (χ_good hz).1)

theorem χ_mem {P : V n} (hP : P ∈ E.ψ '' E.W) : E.χ P ∈ E.W ∧ E.ψ (E.χ P) = P := by
  obtain ⟨z, hz, rfl⟩ := hP; rw [χ_ψ hz]; exact ⟨hz, rfl⟩

theorem symm {z : V n} (hz : z ∈ E.W) (u v : V n) : 𝔥 (E.ψ z) u v = 𝔥 (E.ψ z) v u := by
  have := (χ_good hz).2.2
  rw [← this u, ← this v, E.isometry z hz, E.isometry z hz, (E.lorentz z (E.W_sub hz)).symm]

end ExtChart

/-! ## Oriented charts -/

/-- An `ExtChart` with `g` close to `m₀`, such that `ψ` takes future timelike vectors (`v 0 > 0`) to
future timelike vectors (`dt > 0`). -/
structure OChart (M : Set (V n)) (𝔥 : Met n) extends ExtChart M 𝔥 where
  near : ∀ z ∈ U, Near g (1 / 2) z
  orient : ∀ z ∈ W, ∀ v, FutAt g z v → 0 < fderiv ℝ ψ z v 0

namespace OChart

variable {E : OChart M 𝔥}

theorem push_vec {z v : V n} (hz : z ∈ E.W) (hv : FutAt E.g z v) :
    FutAt 𝔥 (E.ψ z) (fderiv ℝ E.ψ z v) :=
  ⟨E.orient z hz v hv, by rw [E.isometry z hz]; exact hv.2⟩

theorem pull_vec {z v : V n} (hz : z ∈ E.W) (hv : FutAt 𝔥 (E.ψ z) v) :
    FutAt E.g z (fderiv ℝ E.χ (E.ψ z) v) ∧
      E.g z (fderiv ℝ E.χ (E.ψ z) v) (fderiv ℝ E.χ (E.ψ z) v) = 𝔥 (E.ψ z) v v := by
  have h1 := (ExtChart.χ_good hz).2.2 v
  set w := fderiv ℝ E.χ (E.ψ z) v
  have h2 : E.g z w w = 𝔥 (E.ψ z) v v := by rw [← E.isometry z hz, h1]
  refine ⟨⟨?_, by rw [h2]; exact hv.2⟩, h2⟩
  by_contra h3
  rcases (not_lt.1 h3).eq_or_lt with h4 | h4
  · have := (E.near z (E.W_sub hz)).spacelike w h4
    rw [h2] at this; exact absurd hv.2 (not_lt.2 this)
  · have := E.orient z hz (-w) ⟨by simpa using h4, by simpa [h2] using hv.2⟩
    rw [map_neg, h1] at this
    have h5 := hv.1
    simp only [Pi.neg_apply] at this; linarith

/-- Timelike curves in `W`, in the coordinates of `M`. -/
theorem push {γ : ℝ → V n} {x y : V n} (hγ : TL E.g E.W γ x y) :
    TL 𝔥 M (E.ψ ∘ γ) (E.ψ x) (E.ψ y) :=
  hγ.map (fun t ht => E.smooth _ (hγ.mem t ht)) (fun t ht => E.maps _ (hγ.mem t ht))
    fun t ht _ hv => push_vec (hγ.mem t ht) hv

/-- Timelike curves of `(M,𝔥)` in `ψ(W)`, in the chart, with their length. -/
theorem pull {β : ℝ → V n} {P Q : V n} (h : TL 𝔥 M β P Q)
    (hW : ∀ t ∈ Icc (0 : ℝ) 1, β t ∈ E.ψ '' E.W) :
    TL E.g E.W (E.χ ∘ β) (E.χ P) (E.χ Q) ∧
      length E.g (fun _ => 1) (E.χ ∘ β) = length 𝔥 (fun _ => 1) β := by
  have key : ∀ t ∈ Icc (0 : ℝ) 1, ContDiffAt ℝ 1 E.χ (β t) ∧ E.χ (β t) ∈ E.W ∧
      ∀ v, FutAt 𝔥 (β t) v → FutAt E.g (E.χ (β t)) (fderiv ℝ E.χ (β t) v) ∧
        E.g (E.χ (β t)) (fderiv ℝ E.χ (β t) v) (fderiv ℝ E.χ (β t) v) = 𝔥 (β t) v v := by
    intro t ht
    obtain ⟨z, hz, e⟩ := hW t ht
    rw [← e, ExtChart.χ_ψ hz]
    exact ⟨(ExtChart.χ_good hz).2.1, hz, fun v hv => pull_vec hz hv⟩
  refine ⟨h.map (fun t ht => (key t ht).1) (fun t ht => (key t ht).2.1)
    fun t ht v hv => ((key t ht).2.2 v hv).1, ?_⟩
  rw [h.length_map (Ω := fun _ => 1) (ρ := 1) (fun t ht => (key t ht).1)
    (fun t ht v hv => by simp only [((key t ht).2.2 v hv).2, one_mul]), one_mul]

/-- **Localization (Lemma 1)** around any point `c`. -/
theorem curve_small {c : V n} {r : ℝ} {x y : V n} (hx : ‖x - c‖ ≤ 2 * r) (hy : ‖y - c‖ ≤ 2 * r)
    {γ : ℝ → V n} (h : TL E.g E.U γ x y) {t : ℝ} (ht : t ∈ Icc (0 : ℝ) 1) : ‖γ t - c‖ ≤ 10 * r := by
  have hs := h.scale (ε := 1 / 2) (by norm_num) le_rfl fun t ht => E.near _ (h.mem t ht)
  have h1 := hs.after ht
  have h2 := hs.before ht
  simp only [Function.comp, ← map_sub] at h1 h2
  obtain ⟨_, b1⟩ := norm_le_of_cfut h1
  obtain ⟨a2, _⟩ := norm_le_of_cfut h2
  have h3 := (abs_le.1 ((norm_le_pi_norm (x - c) 0).trans hx)).1
  have h4 := (abs_le.1 ((norm_le_pi_norm (y - c) 0).trans hy)).2
  simp only [Pi.sub_apply] at b1 a2 h3 h4
  have h5 : γ t - c = (x - c) + (γ t - x) := by abel
  rw [h5]
  exact (norm_add_le _ _).trans (by linarith)

/-- **Lemma 2.** Let `x`, `y` be close to `c` and joined by a timelike curve in `W`. Then every
timelike curve of `(M,𝔥)` from `x` to `y` stays in the chart. -/
theorem homotopy (hC : Causal M 𝔥) {c : V n} {r : ℝ} (hr : Metric.closedBall c (10 * r) ⊆ E.U)
    {x y : V n} (hx : ‖x - c‖ ≤ 2 * r) (hy : ‖y - c‖ ≤ 2 * r) {α β : ℝ → V n}
    (hα : TL E.g E.W α x y) (hβ : TL 𝔥 M β (E.ψ x) (E.ψ y)) :
    ∀ t ∈ Icc (0 : ℝ) 1, β t ∈ E.ψ '' E.W := by
  have hxW : x ∈ E.W := hα.src ▸ hα.mem 0 (by simp)
  have hyW : y ∈ E.W := hα.tgt ▸ hα.mem 1 (by simp)
  obtain ⟨H, hH, hcont, h0, h1⟩ := hC.homotopy (push hα) hβ
  let S : Set ℝ := {u | u ∈ Icc (0 : ℝ) 1 → ∀ t ∈ Icc (0 : ℝ) 1, H u t ∈ E.ψ '' E.W}
  have hS0 : (0 : ℝ) ∈ S := fun _ t ht => by
    obtain ⟨τ, hτ, e⟩ := h0 t ht
    rw [← e]; exact mem_image_of_mem _ (hα.mem τ hτ)
  have hopen : ∀ u ∈ S ∩ Ico (0 : ℝ) 1, S ∈ 𝓝[>] u := by
    rintro u ⟨huS, hu⟩
    have hu' := Ico_subset_Icc_self hu
    refine mem_nhdsWithin_of_mem_nhds ?_
    have := isCompact_Icc.eventually_forall_of_forall_eventually (K := Icc (0 : ℝ) 1) (x₀ := u)
      (P := fun u t => (u, t) ∈ Icc (0 : ℝ) 1 ×ˢ Icc (0 : ℝ) 1 → H u t ∈ E.ψ '' E.W) (fun t ht => by
        have c3 := (hcont (u, t) ⟨hu', ht⟩).eventually_mem
          (ExtChart.isOpen_image.mem_nhds (huS hu' t ht))
        exact eventually_nhdsWithin_iff.1 c3)
    filter_upwards [this] with u' hu' hu2 t ht using hu' t ht ⟨hu2, ht⟩
  have hclosed : IsClosed (S ∩ Icc 0 1) := by
    refine IsSeqClosed.isClosed fun u u₀ hu hlim => ?_
    have hu₀ : u₀ ∈ Icc (0 : ℝ) 1 := isClosed_Icc.mem_of_tendsto hlim (.of_forall fun k => (hu k).2)
    refine ⟨fun _ t ht => ?_, hu₀⟩
    have hP : H u₀ t ∈ M := (hH u₀ hu₀).mem t ht
    have hc : Tendsto (fun k => H (u k) t) atTop (𝓝 (H u₀ t)) :=
      (hcont (u₀, t) ⟨hu₀, ht⟩).tendsto.comp (tendsto_nhdsWithin_iff.2
        ⟨hlim.prodMk_nhds tendsto_const_nhds, .of_forall fun k => ⟨(hu k).2, ht⟩⟩)
    have hz : ∀ k, E.χ (H (u k) t) ∈ Metric.closedBall c (10 * r) := fun k => by
      have h2 := (pull (hH _ (hu k).2) ((hu k).1 (hu k).2)).1
      rw [ExtChart.χ_ψ hxW, ExtChart.χ_ψ hyW] at h2
      have h3 := curve_small hx hy (h2.mono fun t ht => E.W_sub (h2.mem t ht)) ht
      rwa [mem_closedBall_iff_norm]
    obtain ⟨Z, hZ, φ, hφ, hZl⟩ := (isCompact_closedBall c (10 * r)).tendsto_subseq hz
    have hw := fun k => E.χ_mem ((hu (φ k)).1 (hu (φ k)).2 t ht)
    have hl2 := hc.comp hφ.tendsto_atTop
    have hZW : Z ∈ E.W := E.closed _ Z _ (fun k => (hw k).1) hZl (hr hZ) hP
      (hl2.congr fun k => (hw k).2.symm)
    exact ⟨Z, hZW, tendsto_nhds_unique
      ((E.smooth Z hZW).continuousAt.tendsto.comp hZl) (hl2.congr fun k => (hw k).2.symm)⟩
  have hall := hclosed.Icc_subset_of_forall_mem_nhdsWithin hS0 hopen (right_mem_Icc.2 zero_le_one)
  intro t ht
  obtain ⟨τ, hτ, e⟩ := h1 t ht
  rw [← e]
  exact hall (right_mem_Icc.2 zero_le_one) τ hτ

/-- **Lemma 3 (no future boundary).** -/
theorem no_future_exit (hC : Causal M 𝔥) {γ : ℝ → V n} {x y : V n}
    (hγ : TL E.g E.U γ x y) (hW : ∀ t ∈ Ico (0 : ℝ) 1, γ t ∈ E.W) : y ∈ E.W := by
  have hsub : ∀ s t : ℝ, 0 ≤ s → s < t → t < 1 →
      TL E.g E.W (fun τ => γ (s + (t - s) * τ)) (γ s) (γ t) := fun s t hs hst ht =>
    (hγ.sub hs hst ht.le).mono fun τ hτ =>
      hW _ ⟨by nlinarith [hτ.1, hτ.2], by nlinarith [hτ.1, hτ.2]⟩
  have hyU : y ∈ E.U := hγ.tgt ▸ hγ.mem 1 (by simp)
  have hγ1 : Tendsto γ (𝓝[<] 1) (𝓝 y) := by
    have := (hγ.cont 1 (by simp)).tendsto
    rw [hγ.tgt] at this
    rw [← nhdsWithin_Ioo_eq_nhdsLT zero_lt_one]
    exact this.mono_left (nhdsWithin_mono _ Ioo_subset_Icc_self)
  rcases hC.complete (fun t => E.ψ (γ t)) (fun s t hs hst ht => push (hsub s t hs hst ht)) with
    ⟨P, hP, hl⟩ | hb
  · obtain ⟨u, _, hu, hul⟩ := exists_seq_strictMono_tendsto' (zero_lt_one (α := ℝ))
    have hul1 : Tendsto u atTop (𝓝[<] 1) :=
      tendsto_nhdsWithin_iff.2 ⟨hul, .of_forall fun k => (hu k).2⟩
    exact E.closed (fun k => γ (u k)) y P (fun k => hW _ (Ioo_subset_Ico_self (hu k)))
      (hγ1.comp hul1) hyU hP (hl.comp hul1)
  · exfalso
    obtain ⟨R, hR, hRU⟩ := Metric.isOpen_iff.1 E.isOpen_U y hyU
    obtain ⟨r, hr, hrU⟩ : ∃ r > 0, Metric.closedBall y (10 * r) ⊆ E.U :=
      ⟨R / 20, by positivity, (Metric.closedBall_subset_ball (by linarith)).trans hRU⟩
    have hnear := hγ1.eventually_mem (Metric.closedBall_mem_nhds y (by positivity : 0 < 2 * r))
    obtain ⟨a, ha, haI⟩ := (mem_nhdsLT_iff_exists_Ioo_subset' zero_lt_one).1 hnear
    have hm : max a 0 < 1 := max_lt ha zero_lt_one
    obtain ⟨s, hs, hs1⟩ := exists_between hm
    have hs0 : 0 < s := (le_max_right _ _).trans_lt hs
    have hball : ∀ t, s ≤ t → t < 1 → ‖γ t - y‖ ≤ 2 * r := fun t h2 h3 =>
      mem_closedBall_iff_norm.1 (haI ⟨(le_max_left _ _).trans_lt (hs.trans_le h2), h3⟩)
    obtain ⟨C, hC'⟩ := exists_d0_bound (γ s) y (2 * r)
    obtain ⟨t, ht, β, hβ, hl⟩ := hb s ⟨hs0, hs1⟩ C
    have hin := homotopy hC hrU (hball s le_rfl hs1) (hball t ht.1.le ht.2)
      (hsub s t hs0.le ht.1 ht.2) hβ
    obtain ⟨hp, hpl⟩ := pull hβ hin
    rw [ExtChart.χ_ψ (hW s ⟨hs0.le, hs1⟩), ExtChart.χ_ψ (hW t ⟨(hs0.trans ht.1).le, ht.2⟩)] at hp
    have hup := hp.length_le_scale (ε := 1 / 2) (by norm_num) le_rfl
      fun t ht => E.near _ (E.W_sub (hp.mem t ht))
    have := hup.trans (hC' _ (mem_closedBall_iff_norm.2 (hball t ht.1.le ht.2)))
    rw [hpl] at this
    linarith

/-- **Lemma 4(a), first exit.** A future directed timelike curve of the chart that starts in `W`
stays in `W`. -/
theorem stay (hC : Causal M 𝔥) {γ : ℝ → V n} {x y : V n} (hγ : TL E.g E.U γ x y)
    (hx : x ∈ E.W) : ∀ t ∈ Icc (0 : ℝ) 1, γ t ∈ E.W := by
  by_contra h
  push Not at h
  obtain ⟨t, ht, htW⟩ := h
  let S : Set ℝ := Icc 0 1 ∩ γ ⁻¹' E.Wᶜ
  have hS : IsClosed S := hγ.cont.preimage_isClosed_of_isClosed isClosed_Icc E.isOpen_W.isClosed_compl
  have hSc : IsCompact S := isCompact_Icc.of_isClosed_subset hS inter_subset_left
  obtain ⟨⟨hs, hsW⟩, hmin⟩ := hSc.isLeast_sInf ⟨t, ht, htW⟩
  set s := sInf S
  have hs0 : 0 < s := lt_of_le_of_ne hs.1 fun h => hsW (by rw [← h, hγ.src]; exact hx)
  refine hsW (no_future_exit hC (hγ.sub le_rfl hs0 hs.2) fun τ hτ => ?_)
  by_contra h2
  have := hmin ⟨⟨by nlinarith [hτ.1], by nlinarith [hτ.1, hτ.2, hs.2]⟩, h2⟩
  nlinarith [hτ.2]

end OChart

end Flrw.Gen

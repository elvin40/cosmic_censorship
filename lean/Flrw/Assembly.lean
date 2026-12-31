import Flrw.NoIsometry
import Flrw.Model
import Flrw.Chart

/-! # Assembly: flat FLRW `a = t^p`, `0 < p < 1`, `n ≥ 2`, has no continuous extension

The facts of Lorentzian geometry that are **assumed** are the fields of `BoundaryChart` and the
hypotheses `F1`, `F2`, `F3` of `flrw_inextendible`. Everything else is proved. Names of lemmas and
section numbers refer to `feedback/VOLUME_BLIND.md`; `R1` refers to
`feedback/REVIEW_VOLUME_BLIND.md`. -/

open Set Filter Topology Rigidity

namespace Flrw

/-- The past of `P` inside the future of `(0,x₀)` in FLRW: `{η > |x - x₀|} ∩ I⁻(P)`. -/
def pastOf {n : ℕ} (p : ℝ) (x₀ : Fin n → ℝ) (P : V n) : Set (V n) :=
  horizon p x₀ ∩ {z | ∃ γ, TL (flrw p) (pos n) γ z P}

/-- **The geometric facts at a past boundary point `q` of a continuous extension.**
`U ⊆ ℝ^(1+n)` is the domain of a chart with `q = 0`, `g` is the extended metric in this chart,
`W = M ∩ U` (the component that contains the end of the curve that defines `q`), and `ψ` gives the
FLRW coordinates `(t,x)` on `W`. -/
structure BoundaryChart (n : ℕ) (p : ℝ) where
  U : Set (V n)
  g : Met n
  /-- Lemma 1 (existence of the chart): `g` is continuous, `g(q) = m₀`, `g` is close to `m₀`. -/
  chart : NearMinkowski g U
  W : Set (V n)
  ψ : V n → V n
  χ : V n → V n
  /-- `M` is isometrically embedded: `ψ` is `C¹`, has the inverse `χ`, and respects the metrics and
  the time orientations. -/
  isom : ∀ z ∈ W, ContDiffAt ℝ 1 ψ z ∧ ψ z ∈ pos n ∧ χ (ψ z) = z ∧ ∀ v, FutAt g z v →
    0 < fderiv ℝ ψ z v 0 ∧ flrw p (ψ z) (fderiv ℝ ψ z v) (fderiv ℝ ψ z v) = g z v v
  /-- The same for the inverse. -/
  isom_inv : ∀ z ∈ W, ContDiffAt ℝ 1 χ (ψ z) ∧ ∀ v, FutAt (flrw p) (ψ z) v →
    0 < fderiv ℝ χ (ψ z) v 0 ∧ g z (fderiv ℝ χ (ψ z) v) (fderiv ℝ χ (ψ z) v) = flrw p (ψ z) v v
  W_sub : W ⊆ U
  x₀ : Fin n → ℝ
  r₀ : ℝ
  r₀_pos : 0 < r₀
  /-- Lemma 4(a) (first exit, from `∂⁺M = ∅`): `I⁺(q,U) ⊆ M`, and timelike curves in `U` that start
  in the diamond stay in `M`. -/
  first_exit : ∀ r ∈ Ioo 0 r₀, ∀ X ∈ dia g U (r • e0), X ∈ W ∧
    ∀ Y γ, TL g U γ X Y → ∀ t ∈ Icc (0 : ℝ) 1, γ t ∈ W
  /-- Lemma 2 with repair R1 (timelike homotopy): FLRW timelike curves between two points of the
  diamond stay in the chart. -/
  homotopy : ∀ r ∈ Ioo 0 r₀, ∀ X ∈ dia g U (r • e0), ∀ Y ∈ dia g U (r • e0), ∀ γ,
    TL (flrw p) (pos n) γ (ψ X) (ψ Y) → ∀ t ∈ Icc (0 : ℝ) 1, γ t ∈ ψ '' W
  /-- Lemma 4(c): `P_r = r e₀` is in the future of `(0,x₀)`. -/
  vertex : ∀ r ∈ Ioo 0 r₀, ψ (r • e0) ∈ horizon p x₀
  /-- Lemma 4(d): `I⁺(q,U) ∩ I⁻(P_r,U) = {η > |x-x₀|} ∩ I⁻_M(P_r)`. -/
  diamond : ∀ r ∈ Ioo 0 r₀, ψ '' dia g U (r • e0) = pastOf p x₀ (ψ (r • e0))

variable {n : ℕ} {p : ℝ}

/-- The separations of the chart and of FLRW agree on the diamond (formula (2), before the
rescaling). This is a consequence of `first_exit`, `homotopy`, and the isometry. -/
theorem BoundaryChart.sep_eq (B : BoundaryChart n p) {r : ℝ} (hr : r ∈ Ioo 0 B.r₀) {X Y : V n}
    (hX : X ∈ dia B.g B.U (r • e0)) (hY : Y ∈ dia B.g B.U (r • e0)) :
    sep (flrw p) (pos n) (fun _ => 1) (B.ψ X) (B.ψ Y) = sep B.g B.U (fun _ => 1) X Y := by
  have hXW := B.first_exit r hr X hX
  have hYW := B.first_exit r hr Y hY
  have := sep_transport (g := B.g) (g' := flrw p) (U := B.U) (U' := pos n) (R := B.W)
    (R' := B.ψ '' B.W) (Ω := fun _ => 1) (Ω' := fun _ => 1) (φ := B.ψ) (ψ := B.χ) (x := X) (y := Y)
    (B := d0 (scale (1 / 2) X) (scale (1 / 2) Y)) one_pos
    (fun γ hγ => hγ.length_le_scale (by norm_num) le_rfl fun t ht => B.chart.near _ (hγ.mem t ht))
    (fun γ hγ => hXW.2 Y γ hγ) (B.homotopy r hr X hX Y hY)
    (fun z hz => by
      obtain ⟨a1, a2, _, a4⟩ := B.isom z hz
      refine ⟨a1, a2, fun v hv => ?_⟩
      obtain ⟨b1, b2⟩ := a4 v hv
      exact ⟨⟨b1, by rw [b2]; exact hv.2⟩, by rw [b2]; ring⟩)
    (by
      rintro _ ⟨z, hz, rfl⟩
      obtain ⟨_, _, a3, _⟩ := B.isom z hz
      obtain ⟨a1, a4⟩ := B.isom_inv z hz
      refine ⟨a1, by rw [a3]; exact B.W_sub hz, fun v hv => ?_⟩
      obtain ⟨b1, b2⟩ := a4 v hv
      rw [a3]
      exact ⟨⟨b1, by rw [b2]; exact hv.2⟩, by rw [b2]; ring⟩)
    (B.isom X hXW.1).2.2.1 (B.isom Y hYW.1).2.2.1 (fun _ _ => zero_le_one)
  rw [this.2, one_mul]

/-- One rescaled diamond: the map `F_r` of 2.5 and formula (2). -/
theorem BoundaryChart.rescaled (B : BoundaryChart n p) (h0 : 0 < p) (h1 : p < 1) {r : ℝ}
    (hr : r ∈ Ioo 0 B.r₀) : ∃ ξ ∈ Xi n, ∃ μ : ℝ, 0 < μ ∧ ∃ F : V n → V n,
      BijOn F {X | r • X ∈ dia B.g B.U (r • e0)} (Rigidity.diamond n) ∧
      ∀ X, r • X ∈ dia B.g B.U (r • e0) → ∀ Y, r • Y ∈ dia B.g B.U (r • e0) →
        r⁻¹ * sep B.g B.U (fun _ => 1) (r • X) (r • Y) = μ * delta (cexp p) ξ (F X) (F Y) := by
  classical
  obtain ⟨ξ, hξ, ρ, hρ, Θ, hΘ, hsep⟩ := flrw_sep h1 h0 (B.vertex r hr)
  have hr0 : 0 < r := hr.1
  have him := B.diamond r hr
  have hinj : InjOn B.ψ (dia B.g B.U (r • e0)) := fun X hX Y hY h => by
    rw [← (B.isom X (B.first_exit r hr X hX).1).2.2.1, h,
      (B.isom Y (B.first_exit r hr Y hY).1).2.2.1]
  have hmap : ∀ X, r • X ∈ dia B.g B.U (r • e0) → B.ψ (r • X) ∈ pastOf p B.x₀ (B.ψ (r • e0)) :=
    fun X hX => him ▸ mem_image_of_mem _ hX
  have hex : ∀ X, ∃ Z, r • X ∈ dia B.g B.U (r • e0) → Z ∈ Rigidity.diamond n ∧ Θ Z = B.ψ (r • X) := by
    intro X
    by_cases hX : r • X ∈ dia B.g B.U (r • e0)
    · obtain ⟨Z, hZ, hZX⟩ := hΘ.surjOn (hmap X hX); exact ⟨Z, fun _ => ⟨hZ, hZX⟩⟩
    · exact ⟨0, fun h => absurd h hX⟩
  choose F hF using hex
  refine ⟨ξ, hξ, r⁻¹ * ρ, by positivity, F, ⟨fun X hX => (hF X hX).1, ?_, ?_⟩, ?_⟩
  · intro X hX Y hY hXY
    have h2 : B.ψ (r • X) = B.ψ (r • Y) := by rw [← (hF X hX).2, ← (hF Y hY).2, hXY]
    exact smul_right_injective _ hr0.ne' (hinj hX hY h2)
  · intro Z hZ
    have h2 : Θ Z ∈ B.ψ '' dia B.g B.U (r • e0) := by rw [him]; exact hΘ.mapsTo hZ
    obtain ⟨X, hX, hXZ⟩ := h2
    have e : r • (r⁻¹ • X) = X := by rw [smul_smul, mul_inv_cancel₀ hr0.ne', one_smul]
    have hX' : r • (r⁻¹ • X) ∈ dia B.g B.U (r • e0) := by rw [e]; exact hX
    refine ⟨r⁻¹ • X, hX', hΘ.injOn (hF _ hX').1 hZ ?_⟩
    rw [(hF _ hX').2, e, hXZ]
  · intro X hX Y hY
    rw [← B.sep_eq hr hX hY, ← (hF X hX).2, ← (hF Y hY).2, hsep _ (hF X hX).1 _ (hF Y hY).1]
    ring

/-- **Proposition 6 for FLRW** (every `n`). A past boundary point gives `ξ`, `μ > 0`, and a bijection
`f : J → J` with `d₀(X,Y) = μ δ_ξ(f X, f Y)`. -/
theorem limit_of_chart (B : BoundaryChart n p) (h0 : 0 < p) (h1 : p < 1) :
    ∃ ξ ∈ Xi n, ∃ μ : ℝ, 0 < μ ∧ ∃ f : V n → V n, BijOn f (Rigidity.diamond n) (Rigidity.diamond n) ∧
      ∀ X ∈ Rigidity.diamond n, ∀ Y ∈ Rigidity.diamond n, d0 X Y = μ * delta (cexp p) ξ (f X) (f Y) := by
  classical
  have hm : 0 < cexp p := div_pos h0 (by linarith)
  have hex : ∀ r, ∃ (ξ : V n) (μ : ℝ) (F : V n → V n), r ∈ Ioo 0 B.r₀ → ξ ∈ Xi n ∧ 0 < μ ∧
      BijOn F {X | r • X ∈ dia B.g B.U (r • e0)} (Rigidity.diamond n) ∧
      ∀ X, r • X ∈ dia B.g B.U (r • e0) → ∀ Y, r • Y ∈ dia B.g B.U (r • e0) →
        r⁻¹ * sep B.g B.U (fun _ => 1) (r • X) (r • Y) = μ * delta (cexp p) ξ (F X) (F Y) := by
    intro r
    by_cases hr : r ∈ Ioo 0 B.r₀
    · obtain ⟨ξ, a, μ, b, F, c, d⟩ := B.rescaled h0 h1 hr
      exact ⟨ξ, μ, F, fun _ => ⟨a, b, c, d⟩⟩
    · exact ⟨0, 0, id, fun h => absurd h hr⟩
  choose ξ μ F hall using hex
  let D : ℝ → Set (V n) := fun r => {X | r • X ∈ dia B.g B.U (r • e0)}
  let 𝒰 : Ultrafilter ℝ := Ultrafilter.of (𝓝[>] (0 : ℝ))
  have hU : (𝒰 : Filter ℝ) ≤ 𝓝[>] 0 := Ultrafilter.of_le _
  have hr : ∀ᶠ r in (𝒰 : Filter ℝ), r ∈ Ioo 0 B.r₀ :=
    Eventually.filter_mono hU (Ioo_mem_nhdsGT B.r₀_pos)
  obtain ⟨ξ₀, hξ₀, hξl⟩ := exists_lim (𝒰 := 𝒰) isCompact_Xi ξ (hr.mono fun r h => (hall r h).1)
  have hconv := B.chart.contConv
  -- two fixed points
  have m1 : (1 / 4 : ℝ) • (e0 : V n) ∈ Rigidity.diamond n := smul_e0_mem (by norm_num) (by norm_num)
  have m3 : (3 / 4 : ℝ) • (e0 : V n) ∈ Rigidity.diamond n := smul_e0_mem (by norm_num) (by norm_num)
  have e13 : (3 / 4 : ℝ) • (e0 : V n) - (1 / 4 : ℝ) • e0 = (1 / 2 : ℝ) • e0 := by module
  have hle : len (e0 : V n) = 1 := by rw [len, η_e0]; simp
  have f13 : Fut ((3 / 4 : ℝ) • (e0 : V n) - (1 / 4 : ℝ) • e0) := by
    rw [e13]; exact fut_e0.smul (by norm_num)
  have l13 : len ((3 / 4 : ℝ) • (e0 : V n) - (1 / 4 : ℝ) • e0) = 1 / 2 := by
    rw [e13, len_smul _ (by norm_num), hle, mul_one]
  have ball : ∀ X ∈ Rigidity.diamond n, X ∈ Metric.closedBall (0 : V n) 2 := by
    intro X hX
    have a1 := norm_sq_le X
    have a2 := hX.1.2
    have a3 := hX.2.1
    have a4 := hX.1.1
    rw [η_eq] at a2
    simp [e0] at a3
    rw [mem_closedBall_zero_iff]
    exact (abs_le_of_sq_le_sq' (by nlinarith) zero_le_two).2
  have d_le_one : ∀ X ∈ cdia n, ∀ Y ∈ cdia n, d0 X Y ≤ 1 := by
    intro X hX Y hY
    by_cases h : Fut (Y - X)
    · rw [d0_of_fut h]
      have h5 : (Y - X) 0 ≤ 1 := by
        have a := hY.2.1; have b := hX.1.1
        simp [e0] at a ⊢; linarith
      have h6 : len (Y - X) ≤ √1 := Real.sqrt_le_sqrt (by
        rw [η_eq]; nlinarith [sdot_self_nonneg (Y - X), h.1])
      simpa using h6
    · rw [d0_eq_zero h]; exact zero_le_one
  -- bounds for the scale factors
  let b : ℝ := 10 * (4 : ℝ) ^ cexp p
  have hμ : ∀ᶠ r in (𝒰 : Filter ℝ), μ r ∈ Icc (1 / 4) b := by
    have low : ∀ᶠ r in (𝒰 : Filter ℝ), 1 / 4 < r⁻¹ * sep B.g B.U (fun _ => 1)
        (r • (1 / 4 : ℝ) • (e0 : V n)) (r • (3 / 4 : ℝ) • (e0 : V n)) := by
      have t := (hconv _ (ball _ m1) _ (ball _ m3)).comp
        (tendsto_id.prodMk ((tendsto_const_nhdsWithin (ball _ m1)).prodMk
          (tendsto_const_nhdsWithin (ball _ m3))))
      rw [d0_of_fut f13, l13] at t
      exact (t.eventually (lt_mem_nhds (show (1 : ℝ) / 4 < 1 / 2 by norm_num))).filter_mono hU
    filter_upwards [hr, low, (B.chart.mem_dia m1).filter_mono hU, (B.chart.mem_dia m3).filter_mono hU,
      (B.chart.eventually_sandwich (ε := 1 / 2) (by norm_num) le_rfl).filter_mono hU]
      with r hr hlow h1 h3 ⟨hr0, hsw⟩
    obtain ⟨a1, a2, a3, a4⟩ := hall r hr
    constructor
    · rw [a4 _ h1 _ h3] at hlow
      have h5 := (delta_le_d0 hm.le a1 (diamond_sub (a3.mapsTo h1)) (diamond_sub (a3.mapsTo h3))).trans
        (d_le_one _ (diamond_sub (a3.mapsTo h1)) _ (diamond_sub (a3.mapsTo h3)))
      nlinarith
    · obtain ⟨X, hX, hX1⟩ := a3.surjOn m1
      obtain ⟨Y, hY, hY1⟩ := a3.surjOn m3
      have h5 := a4 X hX Y hY
      rw [hX1, hY1] at h5
      have nX := B.chart.dia_bdd hr0 hX
      have nY := B.chart.dia_bdd hr0 hY
      have h6 := (hsw X Y nX nY).2.2.2
      have h7 : d0 (scale (1 / 2) X) (scale (1 / 2) Y) ≤ 4 * √(3 / 2) := by
        by_cases h : Fut (scale (1 / 2) Y - scale (1 / 2) X)
        · rw [d0_of_fut h]
          rw [← map_sub] at h ⊢
          have h8 : (Y - X) 0 ≤ 4 := by
            have a := (abs_le.1 ((norm_le_pi_norm Y 0).trans nY)).2
            have b := (abs_le.1 ((norm_le_pi_norm X 0).trans nX)).1
            simp only [Pi.sub_apply]; linarith
          have h9 : scale (1 / 2) (Y - X) 0 ≤ 4 * √(3 / 2) := by
            rw [scale_zero, show (1 : ℝ) + 1 / 2 = 3 / 2 by norm_num, mul_comm]
            exact mul_le_mul_of_nonneg_right h8 (Real.sqrt_nonneg _)
          refine le_trans ?_ h9
          refine Real.sqrt_le_iff.2 ⟨h.1.le, ?_⟩
          rw [η_eq]; nlinarith [sdot_self_nonneg (scale (1 / 2) (Y - X))]
        · rw [d0_eq_zero h]; positivity
      have h8 : √(3 / 2 : ℝ) ≤ 5 / 4 := Real.sqrt_le_iff.2 ⟨by norm_num, by norm_num⟩
      -- lower bound for the model separation
      have h9 : ((1 : ℝ) / 4) ^ cexp p * (1 / 2) ≤
          delta (cexp p) (ξ r) ((1 / 4 : ℝ) • e0) ((3 / 4 : ℝ) • e0) := by
        have := le_delta hm.le a1 (diamond_sub m1) (diamond_sub m3) (w := (1 / 4 : ℝ) ^ cexp p) f13
          (fun t ht => by
            refine Real.rpow_le_rpow (by norm_num) (le_max_of_le_left ?_) hm.le
            rw [map_add, map_smul, e13, map_smul, map_smul, lin_e0 a1]
            simp only [smul_eq_mul]; linarith [ht.1])
        rwa [l13] at this
      have h10 : ((1 : ℝ) / 4) ^ cexp p * (4 : ℝ) ^ cexp p = 1 := by
        rw [← Real.mul_rpow (by norm_num) (by norm_num)]; norm_num
      have h11 := Real.rpow_pos_of_pos (show (0 : ℝ) < 4 by norm_num) (cexp p)
      have h12 : μ r * (((1 : ℝ) / 4) ^ cexp p * (1 / 2)) ≤ 5 := by
        have := mul_le_mul_of_nonneg_left h9 a2.le
        linarith
      have h13 := mul_le_mul_of_nonneg_right h12 h11.le
      have h14 : μ r * (((1 : ℝ) / 4) ^ cexp p * (1 / 2)) * (4 : ℝ) ^ cexp p =
          μ r / 2 * (((1 : ℝ) / 4) ^ cexp p * (4 : ℝ) ^ cexp p) := by ring
      rw [h14, h10] at h13
      simp only [b]; linarith
  obtain ⟨μ₀, hμ₀, f, hf, hd⟩ := limit_isometry (l := (𝒰 : Filter ℝ)) (KX := Metric.closedBall 0 2)
    (CX := cdia n) (JX := Rigidity.diamond n) (KZ := cdia n) (CZ := cdia n) (JZ := Rigidity.diamond n)
    (D := D) (E := fun _ => Rigidity.diamond n) (F := F) (μ := μ) (a := 1 / 4) (b := b)
    (isCompact_closedBall _ _) isCompact_cdia
    (fun X hX => by
      have a1 := norm_sq_le X
      have a2 := hX.1.2
      have a3 := hX.2.1
      have a4 := hX.1.1
      rw [η_eq] at a2
      simp [e0] at a3
      rw [mem_closedBall_zero_iff]
      exact (abs_le_of_sq_le_sq' (by nlinarith) zero_le_two).2)
    subset_rfl (by norm_num)
    (fun X hX Y hY => (hconv X hX Y hY).mono_left (prod_mono hU le_rfl))
    (contConv_delta hm.le hξ₀ hξl (hr.mono fun r h => (hall r h).1))
    (hr.mono fun r h X hX => by
      rw [mem_closedBall_zero_iff]; exact B.chart.dia_bdd h.1 hX)
    (.of_forall fun _ => diamond_sub)
    (fun X hX => B.chart.limit_mem fun W hW => (hX W hW).filter_mono hU)
    (fun z hz => by
      have : z ∈ closure (cdia n) := mem_closure_iff_nhds.2 fun W hW => by
        obtain ⟨_, y, h1, h2⟩ := (hz W hW).exists
        exact ⟨y, h2, diamond_sub h1⟩
      rwa [isClosed_cdia.closure_eq] at this)
    (fun X hX => (B.chart.mem_dia hX).filter_mono hU) (fun z hz => .of_forall fun _ => hz)
    (hr.mono fun r h => (hall r h).2.2.1) hμ
    (hr.mono fun r h X hX Y hY => (hall r h).2.2.2 X hX Y hY) core_flat (core_delta hm.le hξ₀)
  exact ⟨ξ₀, hξ₀, μ₀, by linarith [hμ₀.1], f, hf, hd⟩

/-- **No past boundary point.** For `n ≥ 2` and `0 < p < 1` the geometric facts in `BoundaryChart`
contradict each other. -/
theorem no_boundary_chart (hn : 2 ≤ n) (h0 : 0 < p) (h1 : p < 1) : IsEmpty (BoundaryChart n p) := by
  refine ⟨fun B => ?_⟩
  obtain ⟨ξ, hξ, μ, hμ, h⟩ := limit_of_chart B h0 h1
  exact no_isometry (div_pos h0 (by linarith)) hξ hn hμ h

/-- **Theorem A, conditional form.** `Extension` stands for "a continuous extension of `(M,g)`
exists", `Past` and `Future` for "its past (future) timelike boundary is not empty".
* `F1`: the timelike boundary of an extension is not empty (Sbierski, arXiv:2312.07443, Lemma 1.8).
* `F2`: `∂⁺M = ∅` (Lemma 3; Galloway–Ling–Sbierski, arXiv:1704.00353, Theorem 3.6).
* `F3`: a past boundary point has the chart of `BoundaryChart` (Lemmas 1, 2, 4, and R1).

The three propositions carry no geometry in Lean; only `BoundaryChart` does. -/
theorem flrw_inextendible (hn : 2 ≤ n) (h0 : 0 < p) (h1 : p < 1) {Extension Past Future : Prop}
    (F1 : Extension → Past ∨ Future) (F2 : ¬ Future) (F3 : Past → Nonempty (BoundaryChart n p)) :
    ¬ Extension := fun h =>
  (F1 h).elim (fun hp => (F3 hp).elim (no_boundary_chart hn h0 h1).false) F2

end Flrw

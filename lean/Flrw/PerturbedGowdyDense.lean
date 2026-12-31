import Flrw.PerturbedGowdyCone

/-! # Polarized Gowdy metrics on `T³`, velocities `±1` permitted

`no_big_bang_point_gowdy_torus_dense`: the asymptotic bounds `GowdyAsym` hold uniformly in `θ`, and the angles with
`v ≠ ±1` are dense. Then no continuous extension contains a limit of points with `t → 0`. At an angle with `v = ±1`
no direction expands toward `t = 0`. The proof uses the boundary points over nearby angles in the same chart
(`SCorner.exists_angle`), and `no_past_point_gowdy` there. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

/-! ## From one cylinder to a strip -/

/-- `0 < t ≤ T`, `|θ - θ₁| < ρ`, all `x, y`. -/
def strip (θ₁ T ρ : ℝ) : Set (V 3) := {z | 0 < z 0 ∧ z 0 ≤ T ∧ |z 1 - θ₁| < ρ}

/-- For a metric that depends on `t` and `θ` only, the bounds on a cylinder give bounds on the strip. -/
theorem kasnerOn_strip {𝔥 : Met 3} (hi : ∀ z z' : V 3, z 0 = z' 0 → z 1 = z' 1 → 𝔥 z = 𝔥 z') {x₀ : Fin 3 → ℝ} {T ρ : ℝ}
    (hρ : 0 < ρ) (K : KasnerOn (cyl x₀ T ρ) 𝔥) : Nonempty (KasnerOn (strip (x₀ 0) T ρ) 𝔥) := by
  let π : V 3 → V 3 := fun z => vc (z 0) ![z 1, x₀ 1, x₀ 2]
  have p0 : ∀ z, π z 0 = z 0 := fun z => rfl
  have p1 : ∀ z, π z 1 = z 1 := fun z => rfl
  have hπ : ∀ z, 𝔥 (π z) = 𝔥 z := fun z => hi _ _ (p0 z) (p1 z)
  have hm : ∀ z ∈ strip (x₀ 0) T ρ, π z ∈ cyl x₀ T ρ := fun z hz => by
    refine ⟨hz.1, hz.2.1, fun j => ?_⟩
    fin_cases j
    · exact hz.2.2
    · change |x₀ 1 - x₀ 1| < ρ; simpa using hρ
    · change |x₀ 2 - x₀ 2| < ρ; simpa using hρ
  have fu : ∀ z v, FutAt 𝔥 (π z) v ↔ FutAt 𝔥 z v := fun z v => by rw [FutAt, FutAt, hπ]
  exact ⟨{ K with
    speed := fun z hz v hv j => by
      have := K.speed _ (hm z hz) v ((fu z v).2 hv) j
      rwa [p0] at this
    cones := fun z hz z' hz' e θ h0 h1 hs v hv => by
      refine (fu z' _).1 (K.cones _ (hm z hz) _ (hm z' hz') (by rw [p0, p0, e]) θ h0 h1 (le_trans ?_ hs) v ((fu z v).2 hv))
      refine mul_le_mul_of_nonneg_left (Finset.sum_le_sum fun j _ => ?_) K.L_nonneg
      rw [p0]
      refine mul_le_mul_of_nonneg_left ?_ (Real.rpow_nonneg hz.1.le _)
      fin_cases j
      · exact le_rfl
      · change |x₀ 1 - x₀ 1| ≤ _; rw [sub_self, abs_zero]; exact abs_nonneg _
      · change |x₀ 2 - x₀ 2| ≤ _; rw [sub_self, abs_zero]; exact abs_nonneg _
    expand := fun z hz w => by
      have := K.expand _ (hm z hz) w
      rwa [hπ, p0] at this }⟩

/-- **A boundary point over a set of angles that is dense is excluded.** `hK`: Kasner-like bounds at the angles of `D`. -/
theorem no_corner_of_dense {𝔥 : Met 3} {T C L c : ℝ} {r : Fin 3 → ℝ → ℝ → ℝ} (K : ConeBd 𝔥 T C L r) (hc : c ≤ T)
    (hi : ∀ z z' : V 3, z 0 = z' 0 → z 1 = z' 1 → 𝔥 z = 𝔥 z') {D : Set ℝ} (hD : Dense D)
    (hK : ∀ x₀ : Fin 3 → ℝ, x₀ 0 ∈ D → KasnerNear (tslab 3 (Ioo 0 c)) 𝔥 x₀) {F : OChart (tslab 3 (Ioo 0 c)) 𝔥} {R : ℝ}
    (H : SCorner F R) (ht : Tendsto (fun z => F.ψ z 0) (𝓝[F.W] 0) (𝓝 0)) : False := by
  obtain ⟨θ₁, hθ₁, z, hz, hzW, ρ, hρ, hW, hz0, hz1⟩ := H.exists_angle K hc ht hD
  obtain ⟨T₁, hT₁, ρ₁, hρ₁, _, ⟨K₁⟩⟩ := hK (fun _ => θ₁) hθ₁
  obtain ⟨K₂⟩ := kasnerOn_strip hi hρ₁ K₁
  have hS0 : tslab 3 (Ioo 0 c) ⊆ pos 3 := fun z hz => hz.1
  -- the vertical line is in the strip near its end
  have ev : ∀ᶠ v in 𝓝[>] (0 : ℝ), z + v • (e0 : V 3) ∈ F.W ∧ F.ψ (z + v • e0) ∈ strip θ₁ T₁ ρ₁ := by
    have h1 : ∀ᶠ v in 𝓝[>] (0 : ℝ), |F.ψ (z + v • e0) 1 - θ₁| < ρ₁ :=
      (hz1.sub_const θ₁).abs.eventually (gt_mem_nhds (by rw [sub_self, abs_zero]; exact hρ₁))
    filter_upwards [Ioo_mem_nhdsGT hρ, hz0.eventually (gt_mem_nhds hT₁), h1] with v a1 a2 a3
    have := hW v a1.1 a1.2.le
    exact ⟨this, (F.maps _ this).1, a2.le, a3⟩
  obtain ⟨ρ₂, hρ₂, hev⟩ := (mem_nhdsGT_iff_exists_Ioo_subset' (zero_lt_one (α := ℝ))).1 ev
  obtain ⟨Q, hQ⟩ := K₂.limit_past (fun z hz => hz.1) hρ₂ (f := fun v => F.ψ (z + v • e0)) fun s t h1 h2 h3 => by
    have m1 := (hev ⟨h1, h2.trans h3⟩).1
    have m2 := (hev ⟨h1.trans h2, h3⟩).1
    have e : z + t • (e0 : V 3) - (z + s • e0) = (t - s) • e0 := by module
    have hst : 0 < t - s := sub_pos.2 h2
    have hs := H.seg_tl (F.W_sub m1) (F.W_sub m2) (by rw [e, smul_e0_zero]; exact hst) (by
      rw [e, smul_e0_zero, sdot_e0, mul_zero]; exact pow_pos hst 2)
    refine ⟨_, (OChart.push (hs.mono (H.stay hs m1))).mono fun u hu => ?_⟩
    have e2 : z + s • (e0 : V 3) + u • (z + t • (e0 : V 3) - (z + s • e0)) = z + (s + u * (t - s)) • e0 := by module
    change F.ψ (z + s • (e0 : V 3) + u • (z + t • (e0 : V 3) - (z + s • e0))) ∈ _
    rw [e2]
    exact (hev ⟨by nlinarith [hu.1], by nlinarith [hu.2]⟩).2
  have hQ0 : Q 0 = 0 := tendsto_nhds_unique (tendsto_pi_nhds.1 hQ 0) hz0
  have hQ1 : Q 1 = θ₁ := tendsto_nhds_unique (tendsto_pi_nhds.1 hQ 1) hz1
  have eQ := vc_eta Q
  rw [hQ0] at eQ
  have hup : Tendsto (fun v : ℝ => z + v • (e0 : V 3)) (𝓝[>] 0) (𝓝[F.W] z) :=
    tendsto_nhdsWithin_iff.2 ⟨tendsto_up z, ev.mono fun v hv => hv.1⟩
  refine no_past_point hS0 (hK (fun j => Q j.succ) (show Q 1 ∈ D by rw [hQ1]; exact hθ₁)) F.toExtChart z
    ⟨hz, hzW, ?_, ?_⟩
  · -- the time tends to `0` at `z`
    rw [tendsto_iff_seq_tendsto]
    intro y hy
    obtain ⟨hy1, hy2⟩ := tendsto_nhdsWithin_iff.1 hy
    obtain ⟨N, hN⟩ := eventually_atTop.1 hy2
    rw [← tendsto_add_atTop_iff_nat N]
    refine tendsto_order.2 ⟨fun a ha => .of_forall fun k => ha.trans (F.maps _ (hN _ (Nat.le_add_left _ _))).1, fun a ha => ?_⟩
    obtain ⟨w, hw, hw'⟩ := ((hz0.eventually (gt_mem_nhds ha)).and ev).exists
    obtain ⟨w', hw1, hw2⟩ := ((hz0.eventually (gt_mem_nhds ha)).and (Ioo_mem_nhdsGT hρ)).exists
    refine (H.near_step (x := fun k => y (k + N)) (fun k => hN _ (Nat.le_add_left _ _))
      (hy1.comp (tendsto_add_atTop_nat N)) hw2.1 (F.W_sub (hW w' hw2.1 hw2.2.le))).mono fun k hk => ?_
    exact (SCorner.push_rel hk.2).time_lt.trans hw1
  · rw [eQ]
    exact MapClusterPt.of_comp hup hQ.mapClusterPt

/-! ## The torus -/

/-- **Torus form.** `𝔥` depends on `t` and `θ` only, is periodic, has the cone bounds, and Kasner-like bounds at the angles
of a dense set. Then no continuous extension of `(0,∞) × T³` contains a limit of points with `t → 0`. -/
theorem no_big_bang_point_torus_dense {𝔥 : Met 3} {T C L : ℝ} {r : Fin 3 → ℝ → ℝ → ℝ} (K : ConeBd 𝔥 T C L r)
    (hi : ∀ z z' : V 3, z 0 = z' 0 → z 1 = z' 1 → 𝔥 z = 𝔥 z') {D : Set ℝ} (hD : Dense D)
    (hK : ∀ x₀ : Fin 3 → ℝ, x₀ 0 ∈ D → KasnerNear (pos 3) 𝔥 x₀) {Λ : Fin 3 → ℝ} (hΛ : ∀ j, 0 < Λ j)
    (hper : ∀ k z, 𝔥 (z + lat Λ k) = 𝔥 z) (hs : ∀ z ∈ tslab 3 (Ioi 0), ∀ w : V 3, w 0 = 0 → 0 ≤ 𝔥 z w w)
    (E : TorusChart Λ (Ioi 0) 𝔥) {q : V 3} (hq : q ∈ E.U) (hqW : q ∉ E.W) :
    ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ (E.φ z).1 < ε := by
  intro hfr
  have hT := K.T_pos
  obtain ⟨E', δ, hδ, h0U, h0W, ht, hax⟩ := E.exists_lifted hΛ hper hs subset_rfl hT (c := T) (fun t ht => ht.1) hq hqW hfr
  have hK' : ∀ x₀ : Fin 3 → ℝ, x₀ 0 ∈ D → KasnerNear (tslab 3 (Ioo 0 T)) 𝔥 x₀ := fun x₀ hx₀ => by
    obtain ⟨T₁, hT₁, ρ, hρ, _, ⟨K₁⟩⟩ := hK x₀ hx₀
    have hsub : cyl x₀ (min T₁ (T / 2)) ρ ⊆ cyl x₀ T₁ ρ := cyl_mono (min_le_left _ _) fun j => by simp
    exact ⟨min T₁ (T / 2), lt_min hT₁ (by linarith), ρ, hρ,
      fun z hz => ⟨hz.1, (hz.2.1.trans (min_le_right _ _)).trans_lt (by linarith)⟩, ⟨K₁.mono hsub⟩⟩
  -- a neighborhood in which the time is small
  have hin := eventually_nhdsWithin_iff.1 (ht.eventually (gt_mem_nhds (half_pos hT)))
  obtain ⟨O, hO, hOo, h0O⟩ := mem_nhds_iff.1 (inter_mem hin (E'.isOpen_U.mem_nhds h0U))
  have hWe : E'.W ∩ O ∩ E'.ψ ⁻¹' tslab 3 (Ioo 0 T) = E'.W ∩ O := inter_eq_left.2 fun z hz => E'.maps z hz.1
  let E₂ : ExtChart (tslab 3 (Ioo 0 T)) 𝔥 := E'.restrict subset_rfl hOo (fun z hz => (hO hz).2)
    (by rw [hWe]; exact E'.isOpen_W.inter hOo)
  have hnh : 𝓝[E₂.W] (0 : V 3) = 𝓝[E'.W] 0 := by
    rw [show E₂.W = E'.W ∩ O from hWe, nhdsWithin_inter_of_mem' (mem_nhdsWithin_of_mem_nhds (hOo.mem_nhds h0O))]
  have hne : (𝓝[E₂.W] (0 : V 3)).NeBot := by
    rw [hnh]
    have : Tendsto (fun v : ℝ => v • (e0 : V 3)) (𝓝[>] 0) (𝓝[E'.W] 0) := by
      refine tendsto_nhdsWithin_iff.2 ⟨by simpa using tendsto_up (0 : V 3), ?_⟩
      filter_upwards [Ioo_mem_nhdsGT hδ] with v hv using (hax v hv).1
    exact this.neBot
  obtain ⟨F, R, Φ, hcor, hΦ, hψ, hΦW, _⟩ := E₂.exists_corner (fun z (hz : z 0 ∈ Ioo 0 T) => hs z hz.1) (q := 0) h0O (fun h => h0W h.1.1)
    (P := univ) (Frequently.of_forall fun _ => mem_univ _)
  have hB : ∀ X ∈ F.W, F.ψ X 0 ≤ T / 2 := fun X hX => by
    have := hΦW X hX
    rw [hψ]; exact le_of_lt ((hO this.1.2).1 this.1.1)
  have hstay : F.Stay := stay_of_cone K le_rfl (by linarith) hB
  exact no_corner_of_dense K le_rfl hi hD hK' { hcor with stay := hstay }
    (((ht.comp (hnh ▸ hΦ))).congr fun X => by rw [hψ]; rfl)

/-- **Polarized Gowdy metrics on `T³`, velocities `±1` permitted.** `P` and `λ` have period `Λ₀` in `θ`; the orbits have
periods `Λ₁`, `Λ₂`. The bounds `GowdyAsym` hold with the same constants at all angles. The angles with `v ≠ ±1` are dense.
Then in a continuous extension of `(0,∞) × T³` no point outside `(0,∞) × T³` is a limit of points with `t → 0`. -/
theorem no_big_bang_point_gowdy_torus_dense {P lam : ℝ → ℝ → ℝ} {v : ℝ → ℝ} {Λ : Fin 3 → ℝ} (hΛ : ∀ j, 0 < Λ j)
    (hP : ∀ t θ, P t (θ + Λ 0) = P t θ) (hlam : ∀ t θ, lam t (θ + Λ 0) = lam t θ) {T ρ B k : ℝ} (hT : 0 < T) (hρ : 0 < ρ)
    (hB : 0 ≤ B) (hk : 0 ≤ k) (h : ∀ θ₀, GowdyAsym P lam θ₀ T ρ B k v) (hv : Dense {θ | v θ ≠ 1 ∧ v θ ≠ -1})
    (E : TorusChart Λ (Ioi 0) (gowdy P lam)) {q : V 3} (hq : q ∈ E.U) (hqW : q ∉ E.W) :
    ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ (E.φ z).1 < ε := by
  obtain ⟨T', _, L, K⟩ := coneBd_gowdy hT hρ hB hk h
  have hi : ∀ z z' : V 3, z 0 = z' 0 → z 1 = z' 1 → gowdy P lam z = gowdy P lam z' := fun z z' e0 e1 => by
    simp only [gowdy, dmet, Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons, e0, e1]
  refine no_big_bang_point_torus_dense K hi hv (fun x₀ hx₀ => kasnerNear_gowdy hT hρ hB hk (h _) hx₀.1 hx₀.2) hΛ
    (fun k z => ?_) (fun z _ w hw => ?_) E hq hqW
  · have e0 : (z + lat Λ k) 0 = z 0 := by rw [Pi.add_apply, lat, vc_zero, add_zero]
    have e1 : (z + lat Λ k) 1 = z 1 + k 0 * Λ 0 := rfl
    have p1 : P (z 0) (z 1 + k 0 * Λ 0) = P (z 0) (z 1) := (show Function.Periodic (P (z 0)) (Λ 0) from hP _).int_mul _ _
    have p2 : lam (z 0) (z 1 + k 0 * Λ 0) = lam (z 0) (z 1) :=
      (show Function.Periodic (lam (z 0)) (Λ 0) from hlam _).int_mul _ _
    simp only [gowdy, dmet, Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons, e0, e1, p1, p2]
  · rw [gowdy, dmet_self, hw, mul_zero]
    have := Finset.sum_nonneg fun (j : Fin 3) (_ : j ∈ Finset.univ) => sq_nonneg
      ((![fun z : V 3 => z 0 ^ (-(1 / 4) : ℝ) * Real.exp (-(lam (z 0) (z 1) / 4)),
        fun z => z 0 ^ (1 / 2 : ℝ) * Real.exp (P (z 0) (z 1) / 2),
        fun z => z 0 ^ (1 / 2 : ℝ) * Real.exp (-(P (z 0) (z 1) / 2))] j) z * w j.succ)
    linarith

end Flrw.Gen

import KerrW1s.Geom

/-!
# Consistency check: a flat holonomy datum

The hypotheses `Params.Admissible` and `HolonomyDatum.Valid` are satisfiable together: flat
Minkowski space with the identity chart gives an instance with a nonempty good set and nonzero
measures. So `lemma_3_2` is not vacuous. The instance is trivial as geometry (zero Christoffel
array, zero curvature); it only shows that the listed hypotheses do not contradict each other.
-/

namespace KerrW1s

open MeasureTheory Set InnerProductSpace

/-- The basis vector `e_0` of `ℝ^4`. -/
noncomputable def e0 : E4 := EuclideanSpace.single 0 1

/-- The Minkowski matrix `diag(-1,1,1,1)` as an operator: `η v = v - 2 ⟪e_0, v⟫ e_0`. -/
noncomputable def eta : Op := 1 - (2:ℝ) • (innerSL ℝ e0).smulRight e0

theorem eta_apply (v : E4) : eta v = v - (2 * ⟪e0, v⟫_ℝ) • e0 := by
  simp [eta, smul_smul]

theorem inner_e0_e0 : ⟪e0, e0⟫_ℝ = 1 := by simp [e0]

theorem eta_symm (v w : E4) : ⟪v, eta w⟫_ℝ = ⟪eta v, w⟫_ℝ := by
  rw [eta_apply, eta_apply, inner_sub_right, inner_sub_left, real_inner_smul_right,
    real_inner_smul_left, real_inner_comm e0 v]
  ring

theorem eta_eta (v : E4) : eta (eta v) = v := by
  rw [eta_apply, eta_apply, inner_sub_right, real_inner_smul_right, inner_e0_e0]
  module

theorem eta_unit : ⟪e0, eta e0⟫_ℝ = -1 := by
  rw [eta_apply, inner_sub_right, real_inner_smul_right, inner_e0_e0]; norm_num

theorem eta_norm : ‖eta‖ ≤ 3 := by
  refine ContinuousLinearMap.opNorm_le_bound _ (by norm_num) fun v => ?_
  rw [eta_apply]
  have h1 : ‖e0‖ = 1 := by simp [e0]
  have h2 : |⟪e0, v⟫_ℝ| ≤ ‖v‖ := by
    have := abs_real_inner_le_norm e0 v
    rwa [h1, one_mul] at this
  calc ‖v - (2 * ⟪e0, v⟫_ℝ) • e0‖ ≤ ‖v‖ + ‖(2 * ⟪e0, v⟫_ℝ) • e0‖ := norm_sub_le _ _
    _ = ‖v‖ + 2 * |⟪e0, v⟫_ℝ| := by
        rw [norm_smul, h1, mul_one, Real.norm_eq_abs, abs_mul, abs_two]
    _ ≤ 3 * ‖v‖ := by linarith

theorem eta_lorentzian : IsLorentzian eta := by
  refine ⟨(WithLp.linearEquiv 2 ℝ (Fin 4 → ℝ)).toLinearMap, fun v w => ?_⟩
  rw [eta_apply, inner_sub_right, real_inner_smul_right]
  simp [e0, mink, PiLp.inner_apply, Fin.sum_univ_four]
  ring

/-- `K` for the example parameters. -/
noncomputable def exK : ℝ := 2 * C1 3 3 + 1

/-- Example parameters: `s = 2`, `N = 3`, `B = C0 = 3`, `r = R = Q = 1`. -/
noncomputable def exParams : Params where
  s := 2
  n := 2
  Bn := 3
  C0 := 3
  Q := 1
  r := 1
  q0 := 1
  l := 1 / (48 * Real.sqrt 2 * exK ^ 2)
  R := 1
  C2 := 0
  C3 := 0

theorem exParams_K : exParams.K = exK := by
  simp [Params.K, Params.C1, Params.B, exParams, exK]

theorem exK_ge : 3 ≤ exK := by
  have := one_le_C1 (C0 := 3) (B := 3) (by norm_num) (by norm_num)
  unfold exK; linarith

theorem exParams_admissible : exParams.Admissible := by
  have hK := exK_ge
  have hK0 : exK ≠ 0 := by linarith
  have hs2 : (0:ℝ) < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)
  have hN : (exParams.N : ℝ) = 3 := by simp [Params.N, exParams]
  have hl : exParams.l = 1 / (48 * Real.sqrt 2 * exK ^ 2) := rfl
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · simp [exParams]
  · simp [exParams]
  · simp [exParams]
  · simp [exParams]
  · simp [exParams]
  · simp [exParams]
  · rw [hl]; positivity
  · simp [exParams]
  · simp [exParams]
  · simp [exParams]
  · rw [exParams_K, hN, hl]
    have : exParams.r = 1 := rfl
    have : exParams.R = 1 := rfl
    simp only [*]
    field_simp
    norm_num
  · rw [exParams_K, hN, hl]
    have hr : exParams.r = 1 := rfl
    have hB : exParams.B = 3 := by simp [Params.B, exParams]
    rw [hr, hB]
    have e : 4 * Real.sqrt 2 * exK * 3 * (1 / (48 * Real.sqrt 2 * exK ^ 2)) * 1 = 1 / (4 * exK) := by
      field_simp; ring
    rw [e, div_lt_div_iff₀ (by positivity) (by norm_num)]
    linarith

/-- The flat datum: one parameter point, Minkowski metric, identity chart, zero Christoffel
array, trivial transport and holonomy, zero curvature. -/
noncomputable def flatDatum : HolonomyDatum exParams where
  Ω := Unit
  ν := Measure.dirac ()
  Pg := univ
  Nul := ∅
  μ := volume
  chart := fun _ => ⟨0, by simp [exParams]⟩
  Γn := fun _ _ => 0
  G := fun _ => eta
  Ginv := fun _ => eta
  gt := fun _ => eta
  gtinv := fun _ => eta
  M0 := fun _ => 1
  U := fun _ => e0
  M := fun _ _ _ _ => 1
  A := fun _ _ _ _ => 0
  Gc := fun _ _ _ _ => 0
  P := fun _ _ _ _ => 1
  y := fun _ _ _ _ => 0
  f := fun _ _ _ _ => 0
  Hol := fun _ _ _ => 1
  curv := fun _ _ => 0
  D := fun _ _ _ => 0

theorem flatDatum_valid : flatDatum.Valid := by
  have hstop : ∀ X j, flatDatum.stopped X j = fun _ _ => 0 := by
    intro X j; funext ω t
    unfold HolonomyDatum.stopped
    split_ifs
    · exact ENNReal.ofReal_zero
    · rfl
  have hderiv : ∀ (k : ℕ) (S : Set ℝ) (x : ℝ), k ≠ 0 →
      iteratedDerivWithin k (fun _ : ℝ => (1 : Op)) S x = 0 := by
    intro k S x hk
    obtain ⟨m, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hk
    rw [iteratedDerivWithin_succ']
    simp
  refine
    { meas_Pg := MeasurableSet.univ
      meas_stopped := fun X j => by rw [hstop]; exact measurable_const
      meas_piece := fun X j t _ c => by
        change @MeasurableSet Unit _ _
        exact MeasurableSet.of_discrete
      null_Nul := measure_empty
      Γn_nonneg := fun c y => le_rfl
      Γn_Ls := fun c => by
        have h0 : ∀ y, ENNReal.ofReal (flatDatum.Γn c y) ^ exParams.s = 0 := fun y => by
          show ENNReal.ofReal 0 ^ (2:ℝ) = 0
          simp
        simp [h0]
      change_of_variables := fun X j c t ht => by
        have h0 : ∀ ω, ENNReal.ofReal (flatDatum.Γn c (flatDatum.y ω X j t)) ^ exParams.s = 0 :=
          fun ω => by
            show ENNReal.ofReal 0 ^ (2:ℝ) = 0
            simp
        simp [h0]
      G_symm := fun ω _ v w => eta_symm v w
      gt_symm := fun ω _ v w => eta_symm v w
      G_inv := fun ω _ v => ⟨eta_eta v, eta_eta v⟩
      gt_inv := fun ω _ v => eta_eta v
      gram := fun ω _ v w => by simp [flatDatum]
      U_unit := fun ω _ => eta_unit
      lorentz := fun ω _ => eta_lorentzian
      bound_C0 := fun ω _ => ⟨eta_norm, eta_norm, by simp [flatDatum, e0, exParams]⟩
      bound_B := fun ω _ => by
        have hB : exParams.B = 3 := by simp [Params.B, exParams]
        rw [hB]
        exact ⟨eta_norm, eta_norm, by simp [flatDatum, e0]⟩
      M_zero := fun ω _ X j => rfl
      M_cont := fun ω _ X j => continuousOn_const
      y_cont := fun ω _ X j => continuousOn_const
      loop_ode := fun ω _ X j t ht _ =>
        { eqM := by simp [flatDatum]
          eqy := by simp [flatDatum]
          bdA := fun u _ => by
            simp only [flatDatum, norm_zero]
            have : exParams.C2 = 0 := rfl
            rw [this]; simp
          bdf := fun u _ => by
            simp only [flatDatum, norm_zero]
            have h1 : (0:ℝ) ≤ exParams.l := by
              show (0:ℝ) ≤ 1 / (48 * Real.sqrt 2 * exK ^ 2); positivity
            have h2 : (0:ℝ) ≤ exParams.r := by show (0:ℝ) ≤ 1; norm_num
            positivity
          bdG := Filter.Eventually.of_forall fun u _ => by simp [flatDatum]
          γ_nonneg := fun u _ => le_rfl }
      transport := fun ω _ X j _ => ⟨continuousOn_const, fun t _ => by simp [flatDatum]⟩
      hol_closed := fun ω _ X j _ Minv h => by
        simp only [flatDatum] at h ⊢
        rw [mul_one] at h
        rw [h]; simp
      hol_zero := fun ω _ X => rfl
      hol_smooth := fun ω _ X => contDiffOn_const
      hol_deriv := fun ω _ X x _ => by
        simp only [flatDatum]
        rw [hderiv _ _ _ (Nat.succ_ne_zero _)]
        simp [exParams]
      curv_ident := fun ω _ X => by
        simp only [HolonomyDatum.C₂, flatDatum]
        rw [hderiv _ _ _ (by norm_num)]
        simp
      polar := fun ω _ => by simp [flatDatum] }

/-- `lemma_3_2` applies to the flat datum. -/
example : ∃ Z : Set flatDatum.Ω, Z ⊆ flatDatum.Pg ∧ MeasurableSet Z ∧
    flatDatum.ν Z ≤ ENNReal.ofReal exParams.measBound ∧
    ∀ ω ∈ flatDatum.Pg \ Z, ∀ a b, |flatDatum.D ω a b| ≤ exParams.curvBound :=
  lemma_3_2 exParams exParams_admissible flatDatum flatDatum_valid

/-- The constant Minkowski metric as a metric field. -/
noncomputable def etaField : MetricField := fun _ => Matrix.of fun i j => ⟪eb i, eta (eb j)⟫_ℝ

/-- The flat geometric datum: `flatDatum` with zero connection and trivial edge transports. -/
noncomputable def flatGeom : GeomDatum exParams where
  toHolonomyDatum := flatDatum
  gF := fun _ => etaField
  Acon := fun _ _ => 0
  A0 := fun _ => 0
  A1 := fun _ => 0
  G1 := fun _ _ => 0
  G2 := fun _ _ _ => 0
  Pfr := fun _ _ _ _ _ => 1
  Gce := fun _ _ _ _ _ => 0

theorem flatGeom_valid : flatGeom.GeomValid := by
  have hRm : ∀ ω w z a b, flatGeom.Rm ω w z a b = 0 := by
    intro ω w z a b
    simp [GeomDatum.Rm, flatGeom, curvOp]
  have hchr : ∀ i c j, christoffel etaField i c j = fun _ => 0 := by
    intro i c j; funext y; exact christoffel_const _ i c j y
  have htr : ∀ (lam : ℝ) (p v : E4),
      IsTransport (edgeCoeff (fun _ : E4 => (0 : E4 →L[ℝ] Op)) lam p v) (fun _ => (1 : Op)) :=
    fun lam p v => ⟨continuousOn_const, fun t _ => by simp [edgeCoeff]⟩
  refine
    { core := flatDatum_valid.toValidCore
      Gce_cont := fun ω _ X j e => continuousOn_const
      Aedge_cont := fun ω _ X j e => by
        have : flatGeom.Aedge ω X j e = fun _ => 0 := by
          funext u
          show (0 : E4 →L[ℝ] Op) _ = 0
          rfl
        rw [this]; exact continuousOn_const
      edge_M := fun ω _ X j _ e u _ => by
        simp [GeomDatum.Aedge, edgeCoeff, flatGeom, flatDatum]
      edge_P := fun ω _ X j _ e u _ => by simp [flatGeom, flatDatum]
      M_closed := fun ω _ X j _ => rfl
      D_def := fun ω _ A B => by rw [hRm]; simp [flatGeom, flatDatum]
      curv_def := fun ω _ X => by rw [hRm]; simp [flatGeom, flatDatum]
      conn := fun ω _ => ⟨1, 0, one_pos, le_rfl, continuousOn_const, fun h _ => by
        simp [flatGeom]⟩
      transp0 := fun ω _ X lam _ => htr lam _ _
      transp1 := fun ω _ X lam _ => htr lam _ _
      transp2 := fun ω _ X lam _ => htr lam _ _
      transp3 := fun ω _ X lam _ => htr lam _ _
      hol_def := fun ω _ X lam _ => by simp [flatGeom, flatDatum]
      torsion0 := fun ω _ a b => by simp [flatGeom]
      torsion1 := fun ω _ c a b => by simp [flatGeom]
      compat0 := fun ω _ a v w => by simp [flatGeom]
      compat1 := fun ω _ b a v w => by simp [flatGeom]
      G2_symm := fun ω _ a b v w => rfl
      G_def := fun ω _ i j => rfl
      A0_def := fun ω _ i c j => by
        show ⟪eb i, (0 : Op) (eb j)⟫_ℝ = christoffel etaField i c j 0
        rw [hchr]; simp
      A1_def := fun ω _ i k c j => by
        show ⟪eb i, (0 : Op) (eb j)⟫_ℝ = pd k (christoffel etaField i c j) 0
        rw [hchr]; simp [pd] }

/-- `lemma_3_2_geom` applies to the flat geometric datum. -/
example : ∃ Z : Set flatGeom.Ω, Z ⊆ flatGeom.Pg ∧ MeasurableSet Z ∧
    flatGeom.ν Z ≤ ENNReal.ofReal exParams.measBound ∧
    ∀ ω ∈ flatGeom.Pg \ Z, ∀ a b, |flatGeom.D ω a b| ≤ exParams.curvBound :=
  lemma_3_2_geom exParams exParams_admissible flatGeom flatGeom_valid

end KerrW1s

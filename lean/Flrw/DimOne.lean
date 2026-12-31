import Flrw.NoExtension

/-! # `n = 1`: flat FLRW has a continuous extension, for each `0 < p < 1`

The extension of Section 1.3 of `feedback/REVIEW_VOLUME_BLIND.md`, in the coordinates
`S = 2 t^{p+1}/(p+1)`, `v = x + t^{1-p}/(1-p)`: the metric is `-dS dv + t^{2p} dv²`, with
`t^{2p} = ((p+1) S₊/2)^{2p/(p+1)}`, continuous and Lorentzian on `ℝ²`. So `LocalExtension` and
`BoundaryChart` are not empty definitions, and `2 ≤ n` is necessary in `no_local_extension`. -/

open Set Filter Topology Rigidity

namespace Flrw

namespace DimOne

variable (p : ℝ)

/-- `t^{2p}` as a function of `S`, continued by `0` to `S ≤ 0`. -/
noncomputable def θ (S : ℝ) : ℝ := ((p + 1) / 2 * max S 0) ^ (2 * p / (p + 1))

/-- `t` as a function of `S`. -/
noncomputable def τ (S : ℝ) : ℝ := ((p + 1) / 2 * S) ^ (1 / (p + 1))

/-- The coordinate forms. -/
noncomputable def d (i : Fin 2) : V 1 →L[ℝ] ℝ :=
  ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin 2 => ℝ) i

theorem d_apply (i : Fin 2) (v : V 1) : d i v = v i := rfl

/-- The metric `-dS dv + θ(S) dv²`. -/
noncomputable def g : Met 1 := fun z =>
  (-(1 / 2 : ℝ)) • ((d 0).smulRight (d 1) + (d 1).smulRight (d 0)) + θ p (z 0) • (d 1).smulRight (d 1)

theorem g_apply (z u v : V 1) :
    g p z u v = -(1 / 2) * (u 0 * v 1 + u 1 * v 0) + θ p (z 0) * (u 1 * v 1) := rfl

/-- The basis in which `-dS dv + θ dv²` is the Minkowski form. -/
noncomputable def basis (θ : ℝ) : V 1 ≃L[ℝ] V 1 :=
  (LinearEquiv.ofLinearMap
    ({ toFun := fun u => ![u 0 - u 1 + θ * (u 0 + u 1), u 0 + u 1]
       map_add' := fun x y => by ext i; fin_cases i <;> simp <;> ring
       map_smul' := fun c x => by ext i; fin_cases i <;> simp <;> ring } : V 1 →ₗ[ℝ] V 1)
    ({ toFun := fun a => ![(a 1 + (a 0 - θ * a 1)) / 2, (a 1 - (a 0 - θ * a 1)) / 2]
       map_add' := fun x y => by ext i; fin_cases i <;> simp <;> ring
       map_smul' := fun c x => by ext i; fin_cases i <;> simp <;> ring } : V 1 →ₗ[ℝ] V 1)
    (by ext i j; fin_cases i <;> fin_cases j <;> simp <;> ring)
    (by ext i j; fin_cases i <;> fin_cases j <;> simp)).toContinuousLinearEquiv

theorem basis_zero (θ : ℝ) (u : V 1) : basis θ u 0 = u 0 - u 1 + θ * (u 0 + u 1) := rfl
theorem basis_one (θ : ℝ) (u : V 1) : basis θ u 1 = u 0 + u 1 := rfl

/-- The FLRW coordinates `(t, x)`. -/
noncomputable def ψ (z : V 1) : V 1 :=
  τ p (z 0) • Pi.single 0 1 + (z 1 - ctime p (τ p (z 0))) • Pi.single 1 1

theorem ψ_zero (z : V 1) : ψ p z 0 = τ p (z 0) := by simp [ψ]
theorem ψ_one (z : V 1) : ψ p z 1 = z 1 - ctime p (τ p (z 0)) := by simp [ψ]

variable {p}

theorem τ_pos (h0 : 0 < p) {S : ℝ} (hS : 0 < S) : 0 < τ p S :=
  Real.rpow_pos_of_pos (by positivity) _

theorem τ_rpow (h0 : 0 < p) {S : ℝ} (hS : 0 < S) : τ p S ^ (2 * p) = θ p S := by
  rw [τ, θ, max_eq_left hS.le, ← Real.rpow_mul (by positivity)]; congr 1; ring

theorem hasDerivAt_τ (h0 : 0 < p) {S : ℝ} (hS : 0 < S) :
    HasDerivAt (τ p) (1 / 2 * τ p S ^ (-p)) S := by
  have h2 : (0 : ℝ) < (p + 1) / 2 * S := by positivity
  have h3 := ((hasDerivAt_id S).const_mul ((p + 1) / 2)).rpow_const (p := 1 / (p + 1)) (Or.inl h2.ne')
  refine h3.congr_deriv ?_
  simp only [id]
  rw [τ, ← Real.rpow_mul h2.le,
    show 1 / (p + 1) - 1 = 1 / (p + 1) * -p by field_simp; ring]
  field_simp

theorem hasFDerivAt_ψ (h0 : 0 < p) (h1 : p < 1) {z : V 1} (hz : 0 < z 0) (u : V 1) :
    fderiv ℝ (ψ p) z u 0 = 1 / 2 * τ p (z 0) ^ (-p) * u 0 ∧
    fderiv ℝ (ψ p) z u 1 = u 1 - τ p (z 0) ^ (-p) * (1 / 2 * τ p (z 0) ^ (-p) * u 0) := by
  have a0 : HasFDerivAt (fun z : V 1 => z 0) (d 0) z := (d 0).hasFDerivAt
  have a1 : HasFDerivAt (fun z : V 1 => z 1) (d 1) z := (d 1).hasFDerivAt
  have b1 := HasDerivAt.comp_hasFDerivAt (f := fun z : V 1 => z 0) z (hasDerivAt_τ h0 hz) a0
  have b2 := HasDerivAt.comp_hasFDerivAt (f := fun z : V 1 => τ p (z 0)) z
    (hasDerivAt_ctime h1 (τ_pos h0 hz)) b1
  have b3 := (b1.smul_const (Pi.single 0 1 : V 1)).add ((a1.sub b2).smul_const (Pi.single 1 1 : V 1))
  rw [show fderiv ℝ (ψ p) z = _ from b3.fderiv]
  constructor <;> simp [d_apply]

theorem contDiffAt_ψ (h0 : 0 < p) {z : V 1} (hz : 0 < z 0) : ContDiffAt ℝ 1 (ψ p) z := by
  have a0 : ContDiffAt ℝ 1 (fun z : V 1 => z 0) z := (d 0).contDiff.contDiffAt
  have a1 : ContDiffAt ℝ 1 (fun z : V 1 => z 1) z := (d 1).contDiff.contDiffAt
  have b1 : ContDiffAt ℝ 1 (fun z : V 1 => τ p (z 0)) z :=
    (contDiffAt_const.mul a0).rpow_const_of_ne (by positivity)
  have b2 : ContDiffAt ℝ 1 (fun z : V 1 => ctime p (τ p (z 0))) z :=
    ContDiffAt.comp (f := fun z : V 1 => τ p (z 0)) z (contDiffAt_ctime (τ_pos h0 hz)) b1
  exact (b1.smul contDiffAt_const).add ((a1.sub b2).smul contDiffAt_const)

theorem continuous_τ (h0 : 0 < p) : Continuous (τ p) :=
  (continuous_const.mul continuous_id).rpow_const fun _ => Or.inr (by positivity)

theorem continuous_θ (h0 : 0 < p) : Continuous (θ p) :=
  (continuous_const.mul (continuous_id.max continuous_const)).rpow_const
    fun _ => Or.inr (by positivity)

theorem continuous_affine {E : Type*} [AddCommGroup E] [TopologicalSpace E] [ContinuousAdd E]
    [Module ℝ E] [ContinuousSMul ℝ E] (B C : E) {f : V 1 → ℝ} (hf : Continuous f) :
    Continuous fun z => B + f z • C := continuous_const.add (hf.smul continuous_const)

theorem continuous_g (h0 : 0 < p) : Continuous (g p) := by
  have h1 : Continuous fun z : V 1 => θ p (z 0) := (continuous_θ h0).comp (continuous_apply 0)
  have h2 := continuous_affine ((-(1 / 2 : ℝ)) • ((d 0).smulRight (d 1) + (d 1).smulRight (d 0)))
    ((d 1).smulRight (d 1)) h1
  exact h2

theorem zero_mem_closure : (0 : V 1) ∈ closure {z : V 1 | 0 < z 0} := by
  have h : Tendsto (fun t : ℝ => t • (e0 : V 1)) (𝓝[>] 0) (𝓝 0) := tendsto_smul_zero e0
  refine mem_closure_of_tendsto h ?_
  filter_upwards [self_mem_nhdsWithin] with s hs
  have : 0 < s := hs
  simpa [e0] using this

theorem isometry_ψ (h0 : 0 < p) (h1 : p < 1) {z : V 1} (hz : 0 < z 0) (u v : V 1) :
    flrw p (ψ p z) (fderiv ℝ (ψ p) z u) (fderiv ℝ (ψ p) z v) = g p z u v := by
  have hz' : 0 < z 0 := hz
  obtain ⟨u0, u1⟩ := hasFDerivAt_ψ h0 h1 hz' u
  obtain ⟨v0, v1⟩ := hasFDerivAt_ψ h0 h1 hz' v
  have ht := τ_pos h0 hz'
  have hq := Real.rpow_pos_of_pos ht p
  have e2 : τ p (z 0) ^ (2 * p) = (τ p (z 0) ^ p) ^ 2 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul ht.le]; congr 1; push_cast; ring
  have e3 : τ p (z 0) ^ (-p) = (τ p (z 0) ^ p)⁻¹ := Real.rpow_neg ht.le _
  rw [flrw_apply, g_apply, ← τ_rpow h0 hz', ψ_zero, e2]
  simp only [sdot, Finset.univ_unique, Finset.sum_singleton]
  change -(fderiv ℝ (ψ p) z u 0 * fderiv ℝ (ψ p) z v 0) + (τ p (z 0) ^ p) ^ 2 *
    (fderiv ℝ (ψ p) z u 1 * fderiv ℝ (ψ p) z v 1) = _
  rw [u0, u1, v0, v1, e3]
  field_simp; ring

/-- **The continuous extension of flat FLRW with one space dimension.** The boundary point is
`(S,v) = (0,0)`. -/
noncomputable def ext (h0 : 0 < p) (h1 : p < 1) : LocalExtension 1 p where
  U := univ
  isOpen_U := isOpen_univ
  g := g p
  cont := by
    exact (continuous_g h0).continuousOn
  lorentz := fun z _ => ⟨basis (θ p (z 0)), fun u v => by
    rw [g_apply, basis_zero, basis_zero, basis_one, basis_one, η_apply]
    simp; ring⟩
  W := {z | 0 < z 0}
  isOpen_W := isOpen_lt continuous_const (continuous_apply 0)
  W_sub := subset_univ _
  ψ := ψ p
  smooth := fun z hz => contDiffAt_ψ h0 hz
  maps := fun z hz => by change 0 < ψ p z 0; rw [ψ_zero]; exact τ_pos h0 hz
  inj := fun z hz w hw h => by
    have hz' : 0 < z 0 := hz
    have hw' : 0 < w 0 := hw
    have e0 := congrFun h 0
    have e1 := congrFun h 1
    rw [ψ_zero, ψ_zero] at e0
    rw [ψ_one, ψ_one, e0] at e1
    have e2 := (Real.rpow_left_inj (by positivity) (by positivity)
      (by positivity : 1 / (p + 1) ≠ 0)).1 e0
    funext i
    fin_cases i
    · exact mul_left_cancel₀ (by positivity : (p + 1) / 2 ≠ 0) e2
    · exact sub_left_injective e1
  isometry := fun z hz u v => isometry_ψ h0 h1 hz u v
  closed := fun x z P hx hl _ hP hlP => by
    have l1 := tendsto_pi_nhds.1 hl 0
    have hz : 0 ≤ z 0 := ge_of_tendsto' l1 fun k => le_of_lt (hx k)
    refine lt_of_le_of_ne hz fun h => ?_
    have l2 := ((continuous_τ h0).tendsto (z 0)).comp l1
    have l3 := tendsto_pi_nhds.1 hlP 0
    have e := tendsto_nhds_unique l3 (l2.congr fun k => (ψ_zero p (x k)).symm)
    rw [← h, τ, mul_zero, Real.zero_rpow (by positivity)] at e
    exact absurd hP (by rw [pos, mem_ofPred_eq, e]; exact lt_irrefl _)
  q := 0
  q_mem := mem_univ _
  q_closure := zero_mem_closure
  q_not_mem := by simp

end DimOne

/-- For `n = 1` a continuous extension exists. -/
theorem local_extension_dim_one {p : ℝ} (h0 : 0 < p) (h1 : p < 1) :
    Nonempty (LocalExtension 1 p) := ⟨DimOne.ext h0 h1⟩

/-- For `n = 1` the structure `BoundaryChart` has an instance. -/
theorem boundary_chart_dim_one {p : ℝ} (h0 : 0 < p) (h1 : p < 1) : Nonempty (BoundaryChart 1 p) :=
  (DimOne.ext h0 h1).boundaryChart h0 h1

end Flrw

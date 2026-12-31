import Flrw.VacuumSlice

/-! # The flat Kasner solution `-dt² + t² dx² + …` has a continuous extension

In the coordinates `z⁰ = t cosh x`, `z¹ = t sinh x` the metric is the Minkowski metric on `|z¹| < z⁰`. The extension
is Minkowski space, with the boundary point `0`. So the hypothesis "not flat" is necessary in
`no_local_extension_kasner_vacuum`, and `LocalExtension` is not an empty definition for these metrics. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

namespace Milne

variable {n : ℕ} (i₀ : Fin n)

/-- The coordinate forms. -/
noncomputable def d (i : Fin (n + 1)) : V n →L[ℝ] ℝ :=
  ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin (n + 1) => ℝ) i

theorem d_apply (i : Fin (n + 1)) (v : V n) : d i v = v i := rfl

/-- The wedge `|z¹| < z⁰`. -/
def W : Set (V n) := {z | 0 < z 0 + z i₀.succ ∧ 0 < z 0 - z i₀.succ}

/-- The coordinate `x = artanh (z¹/z⁰)`, and the other coordinates. -/
noncomputable def X (j : Fin n) (z : V n) : ℝ :=
  if j = i₀ then (Real.log (z 0 + z i₀.succ) - Real.log (z 0 - z i₀.succ)) / 2 else z j.succ

/-- The Kasner coordinates `(t,x)`. -/
noncomputable def ψ (z : V n) : V n := vc √((z 0 + z i₀.succ) * (z 0 - z i₀.succ)) fun j => X i₀ j z

variable {i₀}

theorem isOpen_W : IsOpen (W i₀) := by
  have h1 : Continuous fun z : V n => z 0 + z i₀.succ := by fun_prop
  have h2 : Continuous fun z : V n => z 0 - z i₀.succ := by fun_prop
  have h3 : IsOpen {z : V n | 0 < z 0 + z i₀.succ} := isOpen_lt continuous_const h1
  have h4 : IsOpen {z : V n | 0 < z 0 - z i₀.succ} := isOpen_lt continuous_const h2
  exact h3.inter h4

theorem contDiffAt_ψ {z : V n} (hz : z ∈ W i₀) : ContDiffAt ℝ 1 (ψ i₀) z := by
  have a0 : ∀ i, ContDiffAt ℝ 1 (fun z : V n => z i) z := fun i => (d i).contDiff.contDiffAt
  have b1 := (a0 0).add (a0 i₀.succ)
  have b2 := (a0 0).sub (a0 i₀.succ)
  refine contDiffAt_pi.2 fun i => Fin.cases ?_ (fun j => ?_) i
  · exact (b1.mul b2).sqrt (mul_pos hz.1 hz.2).ne'
  · by_cases h : j = i₀
    · have : ContDiffAt ℝ 1 (fun z : V n => (Real.log (z 0 + z i₀.succ) - Real.log (z 0 - z i₀.succ)) / 2) z :=
        ((b1.log hz.1.ne').sub (b2.log hz.2.ne')).div_const 2
      refine this.congr_of_eventuallyEq (.of_forall fun z => ?_)
      change X i₀ j z = _; rw [X, ite_eq_left h]
    · refine (a0 j.succ).congr_of_eventuallyEq (.of_forall fun z => ?_)
      change X i₀ j z = _; rw [X, ite_eq_right h]

/-- The derivatives of the Kasner coordinates. -/
theorem fderiv_ψ {z : V n} (hz : z ∈ W i₀) (u : V n) :
    fderiv ℝ (ψ i₀) z u 0 = ((z 0 + z i₀.succ) * (u 0 - u i₀.succ) + (z 0 - z i₀.succ) * (u 0 + u i₀.succ)) /
      (2 * √((z 0 + z i₀.succ) * (z 0 - z i₀.succ))) ∧
    fderiv ℝ (ψ i₀) z u i₀.succ =
      ((u 0 + u i₀.succ) / (z 0 + z i₀.succ) - (u 0 - u i₀.succ) / (z 0 - z i₀.succ)) / 2 ∧
    ∀ j, j ≠ i₀ → fderiv ℝ (ψ i₀) z u j.succ = u j.succ := by
  have a0 : ∀ i, HasFDerivAt (fun z : V n => z i) (d i) z := fun i => (d i).hasFDerivAt
  have b1 := (a0 0).add (a0 i₀.succ)
  have b2 := (a0 0).sub (a0 i₀.succ)
  have hD := ((contDiffAt_ψ hz).differentiableAt (by norm_num)).hasFDerivAt
  have hc : ∀ i, HasFDerivAt (fun z => ψ i₀ z i) ((d i).comp (fderiv ℝ (ψ i₀) z)) z := fun i =>
    (d i).hasFDerivAt.comp z hD
  have hu : ∀ i (L : V n →L[ℝ] ℝ), HasFDerivAt (fun z => ψ i₀ z i) L z → fderiv ℝ (ψ i₀) z u i = L u :=
    fun i L hL => congrArg (fun L : V n →L[ℝ] ℝ => L u) ((hc i).unique hL)
  refine ⟨?_, ?_, fun j hj => ?_⟩
  · rw [hu 0 _ ((b1.mul b2).sqrt (mul_pos hz.1 hz.2).ne')]
    change 1 / (2 * √((z 0 + z i₀.succ) * (z 0 - z i₀.succ))) *
      ((z 0 + z i₀.succ) * (u 0 - u i₀.succ) + (z 0 - z i₀.succ) * (u 0 + u i₀.succ)) = _
    ring
  · have h1 := ((b1.log hz.1.ne').sub (b2.log hz.2.ne')).mul_const (2 : ℝ)⁻¹
    rw [hu i₀.succ _ (h1.congr_of_eventuallyEq (.of_forall fun z => by
      change X i₀ i₀ z = _; rw [X, ite_eq_left rfl]; rfl))]
    change (2 : ℝ)⁻¹ * ((z 0 + z i₀.succ)⁻¹ * (u 0 + u i₀.succ) - (z 0 - z i₀.succ)⁻¹ * (u 0 - u i₀.succ)) = _
    ring
  · exact hu j.succ (d j.succ) ((a0 j.succ).congr_of_eventuallyEq (.of_forall fun z => by
      change X i₀ j z = _; rw [X, ite_eq_right hj]))

theorem isometry {z : V n} (hz : z ∈ W i₀) (u v : V n) :
    kas (Pi.single i₀ 1) (ψ i₀ z) (fderiv ℝ (ψ i₀) z u) (fderiv ℝ (ψ i₀) z v) = η u v := by
  obtain ⟨u0, u1, u2⟩ := fderiv_ψ hz u
  obtain ⟨v0, v1, v2⟩ := fderiv_ψ hz v
  obtain ⟨hA, hB⟩ := hz
  have ht : ψ i₀ z 0 = √((z 0 + z i₀.succ) * (z 0 - z i₀.succ)) := rfl
  have hs := Real.sqrt_pos.2 (mul_pos hA hB)
  have hs2 := Real.sq_sqrt (mul_pos hA hB).le
  rw [kas_apply, η_apply, ← sub_eq_zero]
  have e : ∑ j : Fin n, ψ i₀ z 0 ^ (2 * (Pi.single i₀ 1 : Fin n → ℝ) j) *
      (fderiv ℝ (ψ i₀) z u j.succ * fderiv ℝ (ψ i₀) z v j.succ) - ∑ j : Fin n, u j.succ * v j.succ =
      ψ i₀ z 0 ^ 2 * (fderiv ℝ (ψ i₀) z u i₀.succ * fderiv ℝ (ψ i₀) z v i₀.succ) - u i₀.succ * v i₀.succ := by
    rw [← Finset.sum_sub_distrib, Finset.sum_eq_single i₀ (fun j _ hj => by
      rw [u2 j hj, v2 j hj, Pi.single_eq_of_ne hj, mul_zero, Real.rpow_zero, one_mul, sub_self]) (by simp)]
    rw [Pi.single_eq_same, mul_one, Real.rpow_two]
  rw [u1, v1, ht, hs2] at e
  rw [ht, u0, v0]
  have e2 : ∀ a b c d : ℝ, a + b - (c + d) = a - c + (b - d) := fun a b c d => by ring
  rw [e2, e]
  generalize √((z 0 + z i₀.succ) * (z 0 - z i₀.succ)) = s at hs hs2
  have e3 : ∀ a b : ℝ, a / (2 * s) * (b / (2 * s)) = a * b / (4 * ((z 0 + z i₀.succ) * (z 0 - z i₀.succ))) :=
    fun a b => by rw [← hs2]; field_simp; ring
  rw [e3]
  have hA' := hA.ne'
  have hB' := hB.ne'
  field_simp
  ring

theorem injOn : InjOn (ψ i₀) (W i₀) := by
  intro z hz w hw h
  have h0 : √((z 0 + z i₀.succ) * (z 0 - z i₀.succ)) = √((w 0 + w i₀.succ) * (w 0 - w i₀.succ)) := congrFun h 0
  have h1 : ∀ j, X i₀ j z = X i₀ j w := fun j => congrFun h j.succ
  have h2 := h1 i₀
  rw [X, X, ite_eq_left rfl, ite_eq_left rfl] at h2
  have h3 := congrArg Real.log ((Real.sqrt_inj (mul_pos hz.1 hz.2).le (mul_pos hw.1 hw.2).le).1 h0)
  rw [Real.log_mul hz.1.ne' hz.2.ne', Real.log_mul hw.1.ne' hw.2.ne'] at h3
  have h4 := Real.log_injOn_pos (mem_Ioi.2 hz.1) (mem_Ioi.2 hw.1) (by linarith)
  have h5 := Real.log_injOn_pos (mem_Ioi.2 hz.2) (mem_Ioi.2 hw.2) (by linarith)
  funext i
  refine Fin.cases (by linarith) (fun j => ?_) i
  by_cases hj : j = i₀
  · subst hj; linarith
  · have := h1 j; rwa [X, X, ite_eq_right hj, ite_eq_right hj] at this

/-- **Minkowski space as an extension of the flat Kasner solution.** -/
noncomputable def ext (i₀ : Fin n) : LocalExtension (pos n) (kas (Pi.single i₀ 1)) where
  U := univ
  isOpen_U := isOpen_univ
  g := fun _ => ηL
  cont := continuousOn_const
  lorentz := fun _ _ => ⟨ContinuousLinearEquiv.refl ℝ _, fun _ _ => rfl⟩
  W := W i₀
  isOpen_W := isOpen_W
  W_sub := subset_univ _
  ψ := ψ i₀
  smooth := fun _ hz => contDiffAt_ψ hz
  maps := fun _ hz => Real.sqrt_pos.2 (mul_pos hz.1 hz.2)
  inj := injOn
  isometry := fun _ hz u v => isometry hz u v
  closed := fun x z P hx hl _ hP hlP => by
    have l0 := tendsto_pi_nhds.1 hl
    have a1 := (l0 0).add (l0 i₀.succ)
    have a2 := (l0 0).sub (l0 i₀.succ)
    have b1 : 0 ≤ z 0 + z i₀.succ := ge_of_tendsto' a1 fun k => (hx k).1.le
    have b2 : 0 ≤ z 0 - z i₀.succ := ge_of_tendsto' a2 fun k => (hx k).2.le
    have e : P 0 = √((z 0 + z i₀.succ) * (z 0 - z i₀.succ)) :=
      tendsto_nhds_unique (tendsto_pi_nhds.1 hlP 0) (a1.mul a2).sqrt
    have hP0 : 0 < P 0 := hP
    have h := Real.sqrt_pos.1 (e ▸ hP0)
    exact ⟨b1.lt_of_ne' (left_ne_zero_of_mul h.ne'), b2.lt_of_ne' (right_ne_zero_of_mul h.ne')⟩
  q := 0
  q_mem := mem_univ _
  q_closure := by
    have h : Tendsto (fun t : ℝ => t • (e0 : V n)) (𝓝[>] 0) (𝓝 0) := tendsto_smul_zero e0
    refine mem_closure_of_tendsto h ?_
    filter_upwards [self_mem_nhdsWithin] with s hs
    have hs : 0 < s := hs
    have h1 : (s • (e0 : V n)) i₀.succ = 0 := by simp [e0]
    exact ⟨by rw [h1, smul_e0_zero, add_zero]; exact hs, by rw [h1, smul_e0_zero, sub_zero]; exact hs⟩
  q_not_mem := fun h => by simpa using h.1

end Milne

variable {n : ℕ} {p : Fin n → ℝ}

/-- The flat Kasner solutions have a continuous extension. -/
theorem local_extension_kasner_flat (i₀ : Fin n) : Nonempty (LocalExtension (pos n) (kas (Pi.single i₀ 1))) :=
  ⟨Milne.ext i₀⟩

/-- **Vacuum Kasner solutions: a continuous extension exists exactly in the flat case.** -/
theorem kasner_extension_iff (h1 : ∑ i, p i = 1) (h2 : ∑ i, p i ^ 2 = 1) :
    Nonempty (LocalExtension (pos n) (kas p)) ↔ ∃ i, p = Pi.single i 1 := by
  refine ⟨fun h => ?_, fun ⟨i, hi⟩ => hi ▸ local_extension_kasner_flat i⟩
  by_contra hcon
  push Not at hcon
  exact no_local_extension_kasner_vacuum h1 h2 hcon h

/-- The case `(-1/3, 2/3, 2/3)`, the model of the Schwarzschild singularity. -/
theorem no_local_extension_kasner_schwarzschild :
    ¬ Nonempty (LocalExtension (pos 3) (kas ![-1 / 3, 2 / 3, 2 / 3])) := by
  refine no_local_extension_kasner_vacuum ?_ ?_ fun i h => ?_
  · simp [Fin.sum_univ_three]; norm_num
  · simp [Fin.sum_univ_three]; norm_num
  · have := congrFun h i
    rw [Pi.single_eq_same] at this
    fin_cases i <;> norm_num at this

end Flrw.Gen

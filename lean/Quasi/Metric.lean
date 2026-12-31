import Quasi.Wave

/-! # The inverse metric as a `C¹` map of the algebra `H^{κ+1}`

A matrix `m` of functions acts on vectors of functions (`matOp`). The bounded operators on a Banach space
are a complete normed algebra, and inversion is smooth there. So `m ↦ m⁻¹` is smooth, and no Neumann
series is needed. The entries of the inverse are `minv`. -/

namespace Sobolev
open H Set Filter Topology
open scoped ComplexConjugate

variable {d : Type*} [Fintype d] [DecidableEq d] {κ T : ℝ} {n : Type*} [Fintype n] [DecidableEq n]

/-- Vectors of functions in `H^{κ+1}`. -/
abbrev VV (d n : Type*) [Fintype d] (κ : ℝ) : Type _ := n → H d ℂ (κ + 1)

/-- `f ↦ f E_{cc'}` as an operator. -/
noncomputable def elt (h : Lev d κ) (c c' : n) : H d ℂ (κ + 1) →L[ℂ] (VV d n κ →L[ℂ] VV d n κ) :=
  (ContinuousLinearMap.compL ℂ (VV d n κ) (H d ℂ (κ + 1)) (VV d n κ) (ContinuousLinearMap.single ℂ (fun _ : n => H d ℂ (κ + 1)) c)).comp
    (((ContinuousLinearMap.compL ℂ (VV d n κ) (H d ℂ (κ + 1)) (H d ℂ (κ + 1))).flip
      (ContinuousLinearMap.proj c')).comp (sm (E := ℂ) h.alg))

lemma elt_apply (h : Lev d κ) (c c' : n) (f : H d ℂ (κ + 1)) (v : VV d n κ) :
    elt h c c' f v = Pi.single c (ml h.alg f (v c')) := rfl

/-- Multiplication by a matrix of functions. -/
noncomputable def matOp (h : Lev d κ) (m : n → n → H d ℂ (κ + 1)) : VV d n κ →L[ℂ] VV d n κ :=
  ∑ c, ∑ c', elt h c c' (m c c')

lemma matOp_apply (h : Lev d κ) (m : n → n → H d ℂ (κ + 1)) (v : VV d n κ) (c : n) :
    matOp h m v c = ∑ c', ml h.alg (m c c') (v c') := by
  simp only [matOp, FunLike.coe_sum, Finset.sum_apply, elt_apply]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun c' _ => by simp [Pi.single_apply]

/-- The values of a matrix of functions. -/
noncomputable def evM (h : Lev d κ) (m : n → n → H d ℂ (κ + 1)) (x : UnitAddTorus d) : Matrix n n ℂ :=
  Matrix.of fun c c' => ev h.gt1 (m c c') x

lemma evM_apply (h : Lev d κ) (m : n → n → H d ℂ (κ + 1)) (x : UnitAddTorus d) (c c' : n) :
    evM h m x c c' = ev h.gt1 (m c c') x := rfl

lemma ev_matOp (h : Lev d κ) (m : n → n → H d ℂ (κ + 1)) (v : VV d n κ) (c : n) (x : UnitAddTorus d) :
    ev h.gt1 (matOp h m v c) x = (evM h m x).mulVec (fun c' => ev h.gt1 (v c') x) c := by
  rw [matOp_apply, map_sum, ContinuousMap.sum_apply]
  exact Finset.sum_congr rfl fun c' _ => ev_ml h _ _ x

lemma matOp_mul_eq_one (h : Lev d κ) {m m' : n → n → H d ℂ (κ + 1)}
    (hm : ∀ x, evM h m x * evM h m' x = 1) : matOp h m * matOp h m' = 1 := by
  refine ContinuousLinearMap.ext fun v => funext fun c => ev_inj h.gt1 fun x => ?_
  show ev h.gt1 (matOp h m (matOp h m' v) c) x = ev h.gt1 (v c) x
  rw [ev_matOp]
  simp only [ev_matOp]
  rw [show (fun c' => (evM h m' x).mulVec (fun c' => ev h.gt1 (v c') x) c')
    = (evM h m' x).mulVec (fun c' => ev h.gt1 (v c') x) from rfl, Matrix.mulVec_mulVec, hm,
    Matrix.one_mulVec]

lemma isUnit_matOp (h : Lev d κ) {m m' : n → n → H d ℂ (κ + 1)}
    (hm : ∀ x, evM h m x * evM h m' x = 1) : IsUnit (matOp h m) :=
  ⟨⟨matOp h m, matOp h m', matOp_mul_eq_one h hm,
    matOp_mul_eq_one h fun x => mul_eq_one_comm.1 (hm x)⟩, rfl⟩

/-- The entries of the inverse matrix. -/
noncomputable def minv (h : Lev d κ) (m : n → n → H d ℂ (κ + 1)) (c c' : n) : H d ℂ (κ + 1) :=
  Ring.inverse (matOp h m) (Pi.single c' (cst (κ + 1) 1)) c

lemma evM_minv (h : Lev d κ) {m : n → n → H d ℂ (κ + 1)} (hm : IsUnit (matOp h m)) (x : UnitAddTorus d) :
    evM h m x * evM h (minv h m) x = 1 := by
  ext c c'
  have h1 : matOp h m (Ring.inverse (matOp h m) (Pi.single c' (cst (κ + 1) 1))) = Pi.single c' (cst (κ + 1) 1) :=
    congrArg (fun A : VV d n κ →L[ℂ] VV d n κ => A (Pi.single c' (cst (κ + 1) 1))) (Ring.mul_inverse_cancel _ hm)
  have h2 := ev_matOp h m (Ring.inverse (matOp h m) (Pi.single c' (cst (κ + 1) 1))) c x
  rw [h1] at h2
  refine h2.symm.trans ?_
  rw [Matrix.one_apply, Pi.single_apply]
  split_ifs
  · exact ev_cst _ _ _
  · rw [map_zero]; rfl

lemma evM_minv' (h : Lev d κ) {m : n → n → H d ℂ (κ + 1)} (hm : IsUnit (matOp h m)) (x : UnitAddTorus d) :
    evM h (minv h m) x = (evM h m x)⁻¹ := (Matrix.inv_eq_right_inv (evM_minv h hm x)).symm

lemma minv_symm (h : Lev d κ) {m : n → n → H d ℂ (κ + 1)} (hm : IsUnit (matOp h m))
    (hs : ∀ c c', m c c' = m c' c) (c c' : n) : minv h m c c' = minv h m c' c := by
  refine ev_inj h.gt1 fun x => ?_
  have h1 : (evM h m x).transpose = evM h m x := by
    ext a b; rw [Matrix.transpose_apply, evM_apply, evM_apply, hs]
  rw [← evM_apply h, ← evM_apply h, evM_minv' h hm, ← Matrix.transpose_apply (evM h m x)⁻¹ c c',
    Matrix.transpose_nonsing_inv, h1]

lemma minv_real (h : Lev d κ) {m : n → n → H d ℂ (κ + 1)} (hm : IsUnit (matOp h m))
    (hs : ∀ c c', m c c' = m c' c) (hr : ∀ c c', IsReal (m c c')) (c c' : n) : IsReal (minv h m c c') := by
  refine isReal_of_ev h.gt1 fun x => ?_
  have h1 : (evM h m x).conjTranspose = evM h m x := by
    ext a b
    rw [Matrix.conjTranspose_apply, evM_apply, evM_apply, hs]
    exact conj_ev h.gt1 (hr a b) x
  have h2 := Matrix.conjTranspose_nonsing_inv (evM h m x)
  rw [h1, ← evM_minv' h hm] at h2
  have h3 := congrFun (congrFun h2 c) c'
  rw [Matrix.conjTranspose_apply, evM_apply, evM_apply, minv_symm h hm hs] at h3
  exact h3

/-- The inverse of a function without zeros, as an element of `H^{κ+1}`. -/
noncomputable def finv (h : Lev d κ) (f : H d ℂ (κ + 1)) : H d ℂ (κ + 1) :=
  minv h (n := Unit) (fun _ _ => f) () ()

lemma ev_finv (h : Lev d κ) {f : H d ℂ (κ + 1)} (hf : IsUnit (matOp h (n := Unit) fun _ _ => f))
    (x : UnitAddTorus d) : ev h.gt1 f x * ev h.gt1 (finv h f) x = 1 := by
  have := congrFun (congrFun (evM_minv h hf x) ()) ()
  simpa [Matrix.mul_apply, evM_apply, finv] using this

section
variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]

lemma matOp_adm (h : Lev d κ) {m : n → n → ℝ × V → H d ℂ (κ + 1)} (hm : ∀ c c', Adm T (m c c')) :
    Adm T fun p => matOp h fun c c' => m c c' p :=
  Adm.sum fun c => Adm.sum fun c' => (hm c c').clmC (elt h c c')

/-- **The inverse is `C¹` near the background.** -/
theorem minv_adm (h : Lev d κ) {m : n → n → ℝ × V → H d ℂ (κ + 1)} (hm : ∀ c c', Adm T (m c c'))
    (hu : ∀ t ∈ Icc 0 T, IsUnit (matOp h fun c c' => m c c' (t, 0))) (c c' : n) :
    Adm T fun p => minv h (fun c c' => m c c' p) c c' := by
  have h1 : Adm T fun p => Ring.inverse (matOp h fun c c' => m c c' p) := fun t ht => by
    obtain ⟨U, hU⟩ := hu t ht
    have h2 := contDiffAt_ringInverse ℝ (n := 1) U
    rw [hU] at h2
    exact ContDiffAt.comp (t, (0 : V)) h2 (matOp_adm h hm t ht)
  exact h1.clmC ((ContinuousLinearMap.proj c').comp
    (ContinuousLinearMap.apply ℂ (VV d n κ) (Pi.single c' (cst (κ + 1) 1)))) |> fun _ =>
    h1.clmC ((ContinuousLinearMap.proj (R := ℂ) (φ := fun _ : n => H d ℂ (κ + 1)) c).comp
      (ContinuousLinearMap.apply ℂ (VV d n κ) (Pi.single c' (cst (κ + 1) 1))))

lemma isUnit_near (h : Lev d κ) {m : n → n → ℝ × V → H d ℂ (κ + 1)} (hm : ∀ c c', Adm T (m c c'))
    {t : ℝ} (ht : t ∈ Icc 0 T) (hu : IsUnit (matOp h fun c c' => m c c' (t, 0))) :
    ∀ᶠ p in 𝓝 (t, (0 : V)), IsUnit (matOp h fun c c' => m c c' p) :=
  (matOp_adm h hm t ht).continuousAt.eventually (Units.isOpen.mem_nhds hu)

end
end Sobolev

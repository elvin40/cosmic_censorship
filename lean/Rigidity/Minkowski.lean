import Mathlib

/-! # Minkowski space, and linear maps that preserve the length of timelike vectors

`V n` is `ℝ^(1+n)`. Coordinate `0` is time. The case of the source is `n = 3`. -/

open Set Filter Topology

namespace Rigidity

/-- Minkowski space of dimension `1 + n` as a real vector space. -/
abbrev V (n : ℕ) := Fin (n + 1) → ℝ

/-- The Lorentz bilinear form, signature `(-,+,…,+)`. -/
noncomputable def η {n : ℕ} : LinearMap.BilinForm ℝ (V n) :=
  LinearMap.mk₂ ℝ (fun x y => -(x 0 * y 0) + ∑ i : Fin n, x i.succ * y i.succ)
    (by intro a b c; simp only [Pi.add_apply, add_mul, Finset.sum_add_distrib]; ring)
    (by intro r a b; simp only [Pi.smul_apply, smul_eq_mul, mul_assoc, ← Finset.mul_sum]; ring)
    (by intro a b c; simp only [Pi.add_apply, mul_add, Finset.sum_add_distrib]; ring)
    (by intro r a b
        simp only [Pi.smul_apply, smul_eq_mul, mul_left_comm _ r, ← Finset.mul_sum]; ring)

variable {n : ℕ}

theorem η_apply (x y : V n) : η x y = -(x 0 * y 0) + ∑ i : Fin n, x i.succ * y i.succ := rfl

theorem η_symm (x y : V n) : η x y = η y x := by simp [η_apply, mul_comm]

/-- Timelike vectors. -/
def Timelike (v : V n) : Prop := η v v < 0

/-- Future timelike vectors. -/
def Fut (v : V n) : Prop := 0 < v 0 ∧ η v v < 0

/-- Lorentz length (proper time) `√(-η(v,v))`. It is zero if `v` is not timelike. -/
noncomputable def len (v : V n) : ℝ := √(-η v v)

/-- The time axis unit vector `e₀`. -/
def e0 : V n := Pi.single 0 1

theorem η_e0 : η (e0 : V n) e0 = -1 := by simp [η_apply, e0]

theorem continuous_η : Continuous fun p : V n × V n => η p.1 p.2 := by
  simp only [η_apply]; fun_prop

theorem _root_.Continuous.eta {X : Type*} [TopologicalSpace X] {f g : X → V n}
    (hf : Continuous f) (hg : Continuous g) : Continuous fun x => η (f x) (g x) :=
  continuous_η.comp (hf.prodMk hg)

theorem isOpen_fut {X : Type*} [TopologicalSpace X] {f : X → V n} (hf : Continuous f) :
    IsOpen {x | Fut (f x)} := by
  have h0 : Continuous fun x => f x 0 := (continuous_apply 0).comp hf
  have h1 : IsOpen {x | 0 < f x 0} := isOpen_lt continuous_const h0
  have h2 : IsOpen {x | η (f x) (f x) < 0} := isOpen_lt (hf.eta hf) continuous_const
  exact h1.inter h2

theorem fut_e0 : Fut (e0 : V n) := ⟨by simp [e0], by rw [η_e0]; norm_num⟩

theorem Fut.smul {v : V n} (h : Fut v) {t : ℝ} (ht : 0 < t) : Fut (t • v) := by
  refine ⟨by simpa using mul_pos ht h.1, ?_⟩
  simp only [map_smul, LinearMap.smul_apply, smul_eq_mul]
  nlinarith [mul_pos ht ht, h.2, mul_pos (mul_pos ht ht) (neg_pos.2 h.2)]

theorem Fut.len_pos {v : V n} (h : Fut v) : 0 < len v := Real.sqrt_pos.2 (by linarith [h.2])

theorem len_smul (v : V n) {t : ℝ} (ht : 0 ≤ t) : len (t • v) = t * len v := by
  have : -η (t • v) (t • v) = t ^ 2 * (-η v v) := by
    simp only [map_smul, LinearMap.smul_apply, smul_eq_mul]; ring
  rw [len, this, Real.sqrt_mul (sq_nonneg t), Real.sqrt_sq ht, len]

/-- If a timelike vector has the same length as `w`, both have the same square. -/
theorem sq_eq_of_sqrt_eq {a b : ℝ} (hb : b < 0) (h : √(-a) = √(-b)) : a = b := by
  have h1 : 0 < √(-a) := h ▸ Real.sqrt_pos.2 (by linarith)
  have h2 := (Real.sqrt_inj (Real.sqrt_pos.1 h1).le (by linarith)).1 h
  linarith

/-- The Lorentz form is nondegenerate. -/
theorem η_nondeg {x : V n} (h : ∀ y, η x y = 0) : x = 0 := by
  funext j
  refine Fin.cases ?_ (fun i => ?_) j
  · simpa [η_apply, Pi.single_apply] using h (Pi.single 0 1)
  · simpa [η_apply, Pi.single_apply, Fin.succ_ne_zero, (Fin.succ_ne_zero _).symm]
      using h (Pi.single i.succ 1)

/-- A linear map is a Lorentz map if it preserves the bilinear form. -/
def IsLorentz (A : V n →ₗ[ℝ] V n) : Prop := ∀ x y, η (A x) (A y) = η x y

theorem IsLorentz.injective {A : V n →ₗ[ℝ] V n} (h : IsLorentz A) : Function.Injective A := by
  rw [injective_iff_map_eq_zero]
  intro x hx
  exact η_nondeg fun y => by rw [← h, hx]; simp

theorem IsLorentz.surjective {A : V n →ₗ[ℝ] V n} (h : IsLorentz A) : Function.Surjective A :=
  LinearMap.surjective_of_injective h.injective

/-- **Polarization on an open set.** A symmetric bilinear form whose quadratic form vanishes on a
dense subset of a nonempty open set is zero. -/
theorem bilin_eq_zero {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (B : LinearMap.BilinForm ℝ E) (hs : ∀ x y, B x y = B y x)
    (hc : Continuous fun x => B x x) {S U : Set E} (hU : IsOpen U) (hne : U.Nonempty)
    (hd : U ⊆ closure S) (h : ∀ v ∈ S ∩ U, B v v = 0) (x y : E) : B x y = 0 := by
  have hU0 : ∀ v ∈ U, B v v = 0 := by
    intro v hv
    have : v ∈ closure (S ∩ U) := by
      rw [inter_comm]; exact hU.inter_closure ⟨hv, hd hv⟩
    exact closure_minimal (fun w hw => h w hw) (isClosed_eq hc continuous_const) this
  obtain ⟨u, hu⟩ := hne
  have hq : ∀ w, B w w = 0 := by
    intro w
    have hcont : Continuous fun t : ℝ => (u + t • w, u - t • w) := by fun_prop
    have hev : ∀ᶠ t in 𝓝 (0 : ℝ), u + t • w ∈ U ∧ u - t • w ∈ U :=
      hcont.continuousAt.eventually ((hU.prod hU).mem_nhds (by simp [hu]))
    obtain ⟨t, ⟨h1, h2⟩, ht⟩ := ((hev.filter_mono nhdsWithin_le_nhds).and
      (self_mem_nhdsWithin : ∀ᶠ t in 𝓝[≠] (0 : ℝ), t ≠ 0)).exists
    have e0 := hU0 u hu
    have e1 := hU0 _ h1
    have e2 := hU0 _ h2
    simp only [map_add, map_sub, map_smul, LinearMap.add_apply, LinearMap.sub_apply,
      LinearMap.smul_apply, smul_eq_mul] at e1 e2
    have : t * t * B w w = 0 := by linarith
    exact (mul_eq_zero.1 this).resolve_left (mul_ne_zero ht ht)
  have h3 := hq (x + y)
  simp only [map_add, LinearMap.add_apply, hq x, hq y, hs y x] at h3
  linarith

/-- **Linear maps.** A linear map that preserves the Lorentz length on a dense subset `S` of a
nonempty open set `U` of timelike vectors preserves the Lorentz form. -/
theorem lorentz_of_linear (A : V n →ₗ[ℝ] V n) {S U : Set (V n)} (hU : IsOpen U)
    (hne : U.Nonempty) (hT : ∀ v ∈ U, Timelike v) (hd : U ⊆ closure S)
    (h : ∀ v ∈ S ∩ U, len (A v) = len v) : IsLorentz A := by
  intro x y
  have hA : Continuous A := A.continuous_of_finiteDimensional
  have := bilin_eq_zero (η.compl₁₂ A A - η) (fun x y => by simp [η_symm (A x), η_symm x])
    ((hA.eta hA).sub (continuous_id.eta continuous_id)) hU hne hd
    (fun v hv => by
      have := sq_eq_of_sqrt_eq (hT v hv.2) (h v hv)
      simp [this]) x y
  simpa [sub_eq_zero] using this

/-- The set of future timelike vectors is a nonempty open cone. So the special case `U` = this
cone, `S` = everything, reads: a linear map that preserves the length of every future timelike
vector is a Lorentz map. -/
theorem lorentz_of_linear_cone (A : V n →ₗ[ℝ] V n) (h : ∀ v, Fut v → len (A v) = len v) :
    IsLorentz A :=
  lorentz_of_linear A (S := {v | Fut v}) (U := {v | Fut v}) (isOpen_fut continuous_id)
    ⟨e0, fut_e0⟩ (fun _ hv => hv.2) subset_closure fun v hv => h v hv.1

/-- **Continuous additive maps.** The same with "additive and continuous" for "linear". -/
theorem lorentz_of_continuous_additive (f : V n →+ V n) (hf : Continuous f) {S U : Set (V n)}
    (hU : IsOpen U) (hne : U.Nonempty) (hT : ∀ v ∈ U, Timelike v) (hd : U ⊆ closure S)
    (h : ∀ v ∈ S ∩ U, len (f v) = len v) :
    ∃ A : V n →ₗ[ℝ] V n, IsLorentz A ∧ ∀ v, f v = A v :=
  ⟨(f.toRealLinearMap hf).toLinearMap, lorentz_of_linear _ hU hne hT hd h, fun _ => rfl⟩

end Rigidity

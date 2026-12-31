import Rigidity.Example

/-! # The cone of Minkowski space, and Lorentz maps between two timelike directions

`η`, `Fut`, `len`, `e0`, `IsLorentz` are those of `Rigidity`. -/

open Set Filter Topology Rigidity

namespace Flrw

variable {n : ℕ}

/-- Future causal vectors, zero included. -/
def CFut (z : V n) : Prop := 0 ≤ z 0 ∧ η z z ≤ 0

/-- Spatial part of the form. -/
def sdot (x y : V n) : ℝ := ∑ i : Fin n, x i.succ * y i.succ

theorem η_eq (x y : V n) : η x y = -(x 0 * y 0) + sdot x y := rfl

theorem sdot_self_nonneg (x : V n) : 0 ≤ sdot x x :=
  Finset.sum_nonneg fun _ _ => mul_self_nonneg _

theorem sdot_sq_le (x y : V n) : sdot x y ^ 2 ≤ sdot x x * sdot y y := by
  have := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun i : Fin n => x i.succ) (fun i => y i.succ)
  simpa [sdot, sq] using this

theorem _root_.Rigidity.Fut.cfut {v : V n} (h : Fut v) : CFut v := ⟨h.1.le, h.2.le⟩

theorem CFut.zero : CFut (0 : V n) := by simp [CFut]

theorem CFut.pos {u : V n} (h : CFut u) (h0 : u ≠ 0) : 0 < u 0 := by
  refine lt_of_le_of_ne h.1 fun h1 => h0 ?_
  have h2 := h.2
  rw [η_eq, ← h1] at h2
  have h3 : sdot u u = 0 := le_antisymm (by linarith) (sdot_self_nonneg u)
  have h4 := (Finset.sum_eq_zero_iff_of_nonneg fun i _ => mul_self_nonneg _).1 h3
  funext i
  refine Fin.cases h1.symm (fun j => ?_) i
  simpa using h4 j (Finset.mem_univ _)

theorem CFut.sdot_le {u v : V n} (hu : CFut u) (hv : CFut v) : sdot u v ≤ u 0 * v 0 := by
  have h1 := sdot_sq_le u v
  have h2 := hu.2; have h3 := hv.2
  rw [η_eq] at h2 h3
  have h4 : sdot u u * sdot v v ≤ (u 0 * u 0) * (v 0 * v 0) :=
    mul_le_mul (by linarith) (by linarith) (sdot_self_nonneg v) (mul_self_nonneg _)
  exact (abs_le_of_sq_le_sq' (by nlinarith) (mul_nonneg hu.1 hv.1)).2

theorem CFut.η_nonpos {u v : V n} (hu : CFut u) (hv : CFut v) : η u v ≤ 0 := by
  rw [η_eq]; linarith [hu.sdot_le hv]

theorem η_neg {v u : V n} (hv : Fut v) (hu : CFut u) (h0 : u ≠ 0) : η v u < 0 := by
  have hp := hu.pos h0
  have h1 := sdot_sq_le v u
  have h2 := hv.2; have h3 := hu.2
  rw [η_eq] at h2 h3 ⊢
  have h4 : sdot v v * sdot u u ≤ sdot v v * (u 0 * u 0) :=
    mul_le_mul_of_nonneg_left (by linarith) (sdot_self_nonneg v)
  have h5 : sdot v v * (u 0 * u 0) < (v 0 * v 0) * (u 0 * u 0) :=
    mul_lt_mul_of_pos_right (by linarith) (by positivity)
  have := (abs_lt_of_sq_lt_sq' (a := sdot v u) (b := v 0 * u 0) (by nlinarith)
    (mul_pos hv.1 hp).le).2
  linarith

theorem CFut.add {u v : V n} (hu : CFut u) (hv : CFut v) : CFut (u + v) := by
  refine ⟨by simpa using add_nonneg hu.1 hv.1, ?_⟩
  simp only [map_add, LinearMap.add_apply, η_symm v u]
  linarith [hu.2, hv.2, hu.η_nonpos hv]

theorem fut_add {u v : V n} (hu : Fut u) (hv : CFut v) : Fut (u + v) := by
  refine ⟨by simpa using add_pos_of_pos_of_nonneg hu.1 hv.1, ?_⟩
  simp only [map_add, LinearMap.add_apply, η_symm v u]
  linarith [hu.2, hv.2, hu.cfut.η_nonpos hv]

theorem CFut.smul {v : V n} (h : CFut v) {t : ℝ} (ht : 0 ≤ t) : CFut (t • v) := by
  refine ⟨by simpa using mul_nonneg ht h.1, ?_⟩
  simp only [map_smul, LinearMap.smul_apply, smul_eq_mul]
  nlinarith [mul_nonneg ht ht, h.2, mul_nonneg (mul_nonneg ht ht) (neg_nonneg.2 h.2)]

/-- A timelike vector on the future side of one causal vector is future. -/
theorem fut_of_neg {y u : V n} (hy : η y y < 0) (hu : CFut u) (h : η y u < 0) : Fut y := by
  refine ⟨?_, hy⟩
  by_contra h0
  push Not at h0
  have h1 : CFut (-y) := ⟨by simpa using h0, by simpa using hy.le⟩
  have := h1.η_nonpos hu
  simp only [map_neg, LinearMap.neg_apply] at this
  linarith

theorem len_sq {v : V n} (h : η v v ≤ 0) : len v ^ 2 = -η v v := Real.sq_sqrt (by linarith)

/-- **Reverse Cauchy–Schwarz inequality.** -/
theorem len_mul_le {u v : V n} (hu : CFut u) (hv : CFut v) : len u * len v ≤ -η u v := by
  have h1 := len_sq hu.2
  have h2 := len_sq hv.2
  refine abs_le_of_sq_le_sq' ?_ (by linarith [hu.η_nonpos hv]) |>.2
  rw [mul_pow, h1, h2]
  have h3 := sdot_sq_le u v
  have h4 := hu.2; have h5 := hv.2; have h6 := hu.sdot_le hv
  rw [η_eq] at *
  rw [η_eq] at *
  rw [η_eq]
  -- Aczél's inequality
  have a := sdot_self_nonneg u; have b := sdot_self_nonneg v
  have hr0 := Real.sqrt_nonneg (sdot u u * sdot v v)
  have hr := Real.sq_sqrt (mul_nonneg a b)
  set r := √(sdot u u * sdot v v)
  have hsr : sdot u v ≤ r := (abs_le_of_sq_le_sq' (by rw [hr]; exact h3) hr0).2
  have hp := mul_nonneg hu.1 hv.1
  have hr1 : r ≤ u 0 * v 0 := (abs_le_of_sq_le_sq' (by
    rw [hr, mul_pow, sq, sq]
    exact mul_le_mul (by linarith) (by linarith) b (mul_self_nonneg _)) hp).2
  have h7 : 2 * (u 0 * v 0 * r) ≤ u 0 ^ 2 * sdot v v + v 0 ^ 2 * sdot u u := by
    have h9 := sq_nonneg (u 0 ^ 2 * sdot v v - v 0 ^ 2 * sdot u u)
    refine (abs_le_of_sq_le_sq' ?_ (by positivity)).2
    calc (2 * (u 0 * v 0 * r)) ^ 2 = 4 * (u 0 * v 0) ^ 2 * r ^ 2 := by ring
      _ ≤ _ := by rw [hr]; nlinarith
  have h10 : (u 0 * v 0 - r) ^ 2 ≤ (u 0 * v 0 - sdot u v) ^ 2 :=
    pow_le_pow_left₀ (by linarith) (by linarith) 2
  nlinarith

/-- A vector orthogonal to a nonzero causal vector is not timelike. -/
theorem nonneg_of_orth {y ξ : V n} (hξ : CFut ξ) (h0 : ξ ≠ 0) (h : η y ξ = 0) : 0 ≤ η y y := by
  by_contra hy
  push Not at hy
  rcases lt_trichotomy (y 0) 0 with h1 | h1 | h1
  · have := η_neg (v := -y) ⟨by simpa using h1, by simpa using hy⟩ hξ h0
    simp [h] at this
  · rw [η_eq, h1] at hy; linarith [sdot_self_nonneg y]
  · linarith [η_neg ⟨h1, hy⟩ hξ h0]

theorem CFut.antisymm {z : V n} (h : CFut z) (h' : CFut (-z)) : z = 0 := by
  by_contra h0
  have := h.pos h0
  have := h'.1
  simp only [Pi.neg_apply] at this
  linarith

theorem isClosed_cfut : IsClosed {z : V n | CFut z} :=
  (isClosed_le continuous_const (continuous_apply 0)).inter
    (isClosed_le (continuous_id.eta continuous_id) continuous_const)

theorem cfut_e0 : CFut (e0 : V n) := fut_e0.cfut
theorem e0_ne : (e0 : V n) ≠ 0 := fun h => by simpa [e0] using congrFun h 0

/-! ## The Lorentz map that takes one timelike direction to another -/

/-- Unit vector in the direction of `u`. -/
noncomputable def unit (u : V n) : V n := (len u)⁻¹ • u

theorem fut_unit {u : V n} (h : Fut u) : Fut (unit u) := h.smul (inv_pos.2 h.len_pos)

theorem η_unit {u : V n} (h : Fut u) : η (unit u) (unit u) = -1 := by
  have h1 := h.len_pos
  have h2 := len_sq h.2.le
  simp only [Flrw.unit, map_smul, LinearMap.smul_apply, smul_eq_mul]
  have : η u u = -len u ^ 2 := by linarith
  rw [this]; field_simp

/-- The product of two reflections that takes the unit vector `a` to the unit vector `b`. -/
noncomputable def rot (a b x : V n) : V n :=
  x + (η x (a + b) / (1 - η a b)) • (a + b) - (2 * η x a) • b

/-- `rot` as a linear map. -/
noncomputable def rotL (a b : V n) : V n →ₗ[ℝ] V n where
  toFun := rot a b
  map_add' x y := by simp only [rot, map_add, LinearMap.add_apply]; module
  map_smul' c x := by simp only [rot, map_smul, LinearMap.smul_apply, smul_eq_mul, RingHom.id_apply]
                      module

theorem rot_isLorentz {a b : V n} (ha : η a a = -1) (hb : η b b = -1) (h : η a b < 0) (x y : V n) :
    η (rot a b x) (rot a b y) = η x y := by
  have h1 : 1 - η a b ≠ 0 := by linarith
  simp only [rot, map_add, map_sub, map_smul, LinearMap.add_apply, LinearMap.sub_apply,
    LinearMap.smul_apply, smul_eq_mul, ha, hb, η_symm b a, η_symm a y, η_symm b y]
  field_simp
  ring

theorem rot_self {a b : V n} (ha : η a a = -1) (h : η a b < 0) : rot a b a = b := by
  have h1 : 1 - η a b ≠ 0 := by linarith
  have h2 : η a (a + b) / (1 - η a b) = -1 := by
    rw [map_add, ha]; field_simp; ring
  rw [rot, h2, ha]; module

theorem rot_rot {a b : V n} (ha : η a a = -1) (hb : η b b = -1) (h : η a b < 0) (x : V n) :
    rot b a (rot a b x) = x := by
  have h1 : 1 - η a b ≠ 0 := by linarith
  have e1 : η (rot a b x) b = η x a := by
    simp only [rot, map_add, map_sub, map_smul, LinearMap.add_apply, LinearMap.sub_apply,
      LinearMap.smul_apply, smul_eq_mul, hb]
    field_simp; ring
  have e2 : η (rot a b x) (b + a) = -η x (a + b) + 2 * (1 - η a b) * η x a := by
    simp only [rot, map_add, map_sub, map_smul, LinearMap.add_apply, LinearMap.sub_apply,
      LinearMap.smul_apply, smul_eq_mul, hb, ha, η_symm b a]
    field_simp; ring
  rw [rot, e1, e2, η_symm b a, add_comm b a]
  have e3 : (-η x (a + b) + 2 * (1 - η a b) * η x a) / (1 - η a b) =
      -(η x (a + b) / (1 - η a b)) + 2 * η x a := by field_simp
  rw [e3, rot]; module

theorem rot_fut {a b : V n} (ha : η a a = -1) (hb : η b b = -1) (haf : CFut a) (hbf : CFut b)
    (h : η a b < 0) {x : V n} (hx : Fut x) : Fut (rot a b x) := by
  refine fut_of_neg (u := b) (by rw [rot_isLorentz ha hb h]; exact hx.2) hbf ?_
  have h0 : a ≠ 0 := by rintro rfl; simp at ha
  calc η (rot a b x) b = η (rot a b x) (rot a b a) := by rw [rot_self ha h]
    _ = η x a := rot_isLorentz ha hb h _ _
    _ < 0 := η_neg hx haf h0

/-- The conformal linear map that takes `u` to `v`. -/
noncomputable def conf (u v : V n) : V n →ₗ[ℝ] V n := (len v / len u) • rotL (unit u) (unit v)

theorem conf_apply (u v x : V n) : conf u v x = (len v / len u) • rot (unit u) (unit v) x := rfl

section
variable {u v : V n} (hu : Fut u) (hv : Fut v)
include hu hv

theorem unit_neg : η (unit u) (unit v) < 0 :=
  η_neg (fut_unit hu) (fut_unit hv).cfut fun h => by have := (fut_unit hv).1; simp [h] at this

theorem conf_self : conf u v u = v := by
  have h1 := hu.len_pos; have h2 := hv.len_pos
  have e : u = len u • unit u := by rw [Flrw.unit, smul_smul, mul_inv_cancel₀ h1.ne', one_smul]
  have e' : v = len v • unit v := by rw [Flrw.unit, smul_smul, mul_inv_cancel₀ h2.ne', one_smul]
  have e2 : conf u v u = len u • conf u v (unit u) := by rw [← map_smul, ← e]
  rw [e2, conf_apply, rot_self (η_unit hu) (unit_neg hu hv), smul_smul, mul_div_cancel₀ _ h1.ne',
    ← e']

theorem conf_fut {x : V n} (hx : Fut x) : Fut (conf u v x) :=
  (rot_fut (η_unit hu) (η_unit hv) (fut_unit hu).cfut (fut_unit hv).cfut (unit_neg hu hv) hx).smul
    (div_pos hv.len_pos hu.len_pos)

theorem conf_η (x y : V n) : η (conf u v x) (conf u v y) = (len v / len u) ^ 2 * η x y := by
  simp only [conf_apply, map_smul, LinearMap.smul_apply, smul_eq_mul,
    rot_isLorentz (η_unit hu) (η_unit hv) (unit_neg hu hv)]
  ring

theorem conf_len (x : V n) : len (conf u v x) = len v / len u * len x := by
  have : len (rot (unit u) (unit v) x) = len x := by
    rw [len, len, rot_isLorentz (η_unit hu) (η_unit hv) (unit_neg hu hv)]
  rw [conf_apply, len_smul _ (div_pos hv.len_pos hu.len_pos).le, this]

theorem conf_conf (x : V n) : conf v u (conf u v x) = x := by
  have h1 := hu.len_pos; have h2 := hv.len_pos
  rw [conf_apply u v, map_smul, conf_apply v u,
    rot_rot (η_unit hu) (η_unit hv) (unit_neg hu hv), smul_smul]
  have : len v / len u * (len u / len v) = 1 := by field_simp
  rw [this, one_smul]

end

theorem continuous_len : Continuous (len : V n → ℝ) :=
  (continuous_id.eta continuous_id).neg.sqrt

theorem tendsto_eta {α : Type*} {l : Filter α} {p q : α → V n} {a b : V n}
    (hp : Tendsto p l (𝓝 a)) (hq : Tendsto q l (𝓝 b)) :
    Tendsto (fun t => η (p t) (q t)) l (𝓝 (η a b)) := by
  have h := continuous_η.tendsto (a, b)
  have h2 := hp.prodMk_nhds hq
  have h3 := h.comp h2
  exact h3

/-- `(u,v,x) ↦ conf u v x` is continuous at timelike `u`, `v`. -/
theorem tendsto_conf {α : Type*} {l : Filter α} {f g h : α → V n} {u v x : V n} (hu : Fut u)
    (hv : Fut v) (hf : Tendsto f l (𝓝 u)) (hg : Tendsto g l (𝓝 v)) (hh : Tendsto h l (𝓝 x)) :
    Tendsto (fun a => conf (f a) (g a) (h a)) l (𝓝 (conf u v x)) := by
  have lf := (continuous_len.tendsto u).comp hf
  have lg := (continuous_len.tendsto v).comp hg
  have c1 : Tendsto (fun a => unit (f a)) l (𝓝 (unit u)) := (lf.inv₀ hu.len_pos.ne').smul hf
  have c2 : Tendsto (fun a => unit (g a)) l (𝓝 (unit v)) := (lg.inv₀ hv.len_pos.ne').smul hg
  have c3 := c1.add c2
  have t2 := tendsto_eta hh c3
  have t3 := (tendsto_const_nhds (x := (1 : ℝ))).sub (tendsto_eta c1 c2)
  have h3 : 1 - η (unit u) (unit v) ≠ 0 := by linarith [unit_neg hu hv]
  have t4 := (tendsto_eta hh c1).const_mul 2
  have t1 : Tendsto (fun a => len (g a) / len (f a)) l (𝓝 (len v / len u)) :=
    lg.div lf hu.len_pos.ne'
  simp only [conf_apply, rot]
  exact t1.smul ((hh.add ((t2.div t3 h3).smul c3)).sub (t4.smul c2))

theorem conf_refl {u : V n} (hu : Fut u) (x : V n) : conf u u x = x := by
  have h1 := η_unit hu
  have e : (1 : ℝ) - η (unit u) (unit u) = 2 := by rw [h1]; norm_num
  rw [conf_apply, div_self hu.len_pos.ne', one_smul, rot, e, map_add]
  module

end Flrw

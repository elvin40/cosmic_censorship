import Rigidity.Minkowski
import Rigidity.KasnerAlgebra

/-! # The Kasner metric: curvature from the definition, null geodesics, and the tidal test

Christoffel symbols and curvature are defined for any metric in coordinates on `ℝ⁴`. The curvature
of the Kasner metric is computed from these definitions. No curvature formula is assumed. -/

open Set Filter Topology

namespace Rigidity

/-- Partial derivative in coordinate direction `i`. -/
noncomputable def pd (i : Fin 4) (f : V 3 → ℝ) (x : V 3) : ℝ := lineDeriv ℝ f x (Pi.single i 1)

/-- Christoffel symbols `Γ^k_{ij}`. -/
noncomputable def christoffel (g : V 3 → Matrix (Fin 4) (Fin 4) ℝ) (k i j : Fin 4) (x : V 3) : ℝ :=
  1 / 2 * ∑ l, (g x)⁻¹ k l *
    (pd i (fun y => g y j l) x + pd j (fun y => g y i l) x - pd l (fun y => g y i j) x)

/-- Curvature: `Riem(∂ᵢ,∂ⱼ)∂ₗ = ∑ₖ R^k_{lij} ∂ₖ`, `Riem(X,Y) = [∇_X,∇_Y] - ∇_[X,Y]`. -/
noncomputable def riemann (g : V 3 → Matrix (Fin 4) (Fin 4) ℝ) (k l i j : Fin 4) (x : V 3) : ℝ :=
  pd i (christoffel g k j l) x - pd j (christoffel g k i l) x +
    ∑ m, (christoffel g k i m x * christoffel g m j l x -
      christoffel g k j m x * christoffel g m i l x)

/-- `R(X,Y,X,Y) = g(Riem(X,Y)Y, X)`, the convention of Section 46 (positive on round spheres). -/
noncomputable def curv (g : V 3 → Matrix (Fin 4) (Fin 4) ℝ) (x X Y : V 3) : ℝ :=
  ∑ a, ∑ k, g x a k * X a * ∑ l, ∑ i, ∑ j, riemann g k l i j x * X i * Y j * Y l

/-- The inner product `g_x(X,Y)`. -/
noncomputable def ip (g : V 3 → Matrix (Fin 4) (Fin 4) ℝ) (x X Y : V 3) : ℝ :=
  ∑ i, ∑ j, g x i j * X i * Y j

/-- The exponents with the value `0` for the time direction. -/
def ex (p : Fin 3 → ℝ) : Fin 4 → ℝ := ![0, p 0, p 1, p 2]

/-- The Kasner metric `-dT² + ∑ T^(2pᵢ) dxᵢ²`, `T = x 0`. -/
noncomputable def kasner (p : Fin 3 → ℝ) (x : V 3) : Matrix (Fin 4) (Fin 4) ℝ :=
  Matrix.diagonal ![-1, x 0 ^ (2 * p 0), x 0 ^ (2 * p 1), x 0 ^ (2 * p 2)]

theorem pd_comp_time (i : Fin 4) {φ : ℝ → ℝ} {φ' : ℝ} {x : V 3} (h : HasDerivAt φ φ' (x 0)) :
    pd i (fun y => φ (y 0)) x = if i = 0 then φ' else 0 := by
  unfold pd lineDeriv
  by_cases hi : i = 0
  · subst hi
    have h1 : HasDerivAt (fun t : ℝ => x 0 + t) 1 0 := (hasDerivAt_id' 0).const_add _
    have h2 := (show HasDerivAt φ φ' (x 0 + 0) by simpa using h).comp 0 h1
    simpa [Function.comp_def] using h2.deriv
  · simp [hi, eq_comm]

theorem pd_congr {i : Fin 4} {f g : V 3 → ℝ} {x : V 3} (h : f =ᶠ[𝓝 x] g) : pd i f x = pd i g x :=
  h.lineDeriv_eq

theorem hasDerivAt_pow' (q : ℝ) {t : ℝ} (ht : 0 < t) :
    HasDerivAt (fun t : ℝ => t ^ q) (q * (t ^ q / t)) t := by
  have := Real.hasDerivAt_rpow_const (p := q) (Or.inl ht.ne')
  rwa [Real.rpow_sub_one ht.ne'] at this

/-- The Christoffel symbols of the Kasner metric at time `t`. -/
noncomputable def Kchr (p : Fin 3 → ℝ) (k i j : Fin 4) (t : ℝ) : ℝ :=
  if k = 0 then (if i = j then ex p i * (t ^ (2 * ex p i) / t) else 0)
  else if (i = 0 ∧ j = k) ∨ (j = 0 ∧ i = k) then ex p k / t else 0

theorem pd_kasner (p : Fin 3 → ℝ) (i a b : Fin 4) {x : V 3} (hx : 0 < x 0) :
    pd i (fun y => kasner p y a b) x =
      if i = 0 ∧ a = b then 2 * ex p a * (x 0 ^ (2 * ex p a) / x 0) else 0 := by
  by_cases hab : a = b
  · subst hab
    have : ∀ y : V 3, kasner p y a a = (if a = 0 then -1 else (fun t : ℝ => t ^ (2 * ex p a)) (y 0)) := by
      intro y; fin_cases a <;> simp [kasner, ex]
    simp only [this]
    by_cases ha : a = 0
    · subst ha
      simp [pd, lineDeriv, ex]
    · simp only [ha, ite_false]
      rw [pd_comp_time i (hasDerivAt_pow' (2 * ex p a) hx)]
      simp
  · have : ∀ y : V 3, kasner p y a b = 0 := fun y => Matrix.diagonal_apply_ne _ hab
    simp [this, pd, lineDeriv, hab]

theorem kasner_inv (p : Fin 3 → ℝ) {x : V 3} (hx : 0 < x 0) :
    (kasner p x)⁻¹ = Matrix.diagonal
      ![-1, (x 0 ^ (2 * p 0))⁻¹, (x 0 ^ (2 * p 1))⁻¹, (x 0 ^ (2 * p 2))⁻¹] := by
  have h : ∀ q : ℝ, x 0 ^ q ≠ 0 := fun q => (Real.rpow_pos_of_pos hx q).ne'
  refine Matrix.inv_eq_right_inv ?_
  rw [kasner, Matrix.diagonal_mul_diagonal, ← Matrix.diagonal_one]
  congr 1
  funext i
  fin_cases i <;> simp [h]

theorem christoffel_kasner (p : Fin 3 → ℝ) (k i j : Fin 4) {x : V 3} (hx : 0 < x 0) :
    christoffel (kasner p) k i j x = Kchr p k i j (x 0) := by
  have h : ∀ q : ℝ, x 0 ^ q ≠ 0 := fun q => (Real.rpow_pos_of_pos hx q).ne'
  have hx' := hx.ne'
  simp only [christoffel, pd_kasner p _ _ _ hx, kasner_inv p hx, Matrix.diagonal_apply,
    ite_mul, zero_mul, Finset.sum_ite_eq, Finset.mem_univ, ite_true, Kchr]
  fin_cases k <;> fin_cases i <;> fin_cases j <;> simp [ex] <;> field_simp [h]

/-- The time derivative of `Kchr`. -/
noncomputable def Kchr' (p : Fin 3 → ℝ) (k i j : Fin 4) (t : ℝ) : ℝ :=
  if k = 0 then (if i = j then ex p i * (2 * ex p i - 1) * (t ^ (2 * ex p i) / t ^ 2) else 0)
  else if (i = 0 ∧ j = k) ∨ (j = 0 ∧ i = k) then -ex p k / t ^ 2 else 0

theorem hasDerivAt_Kchr (p : Fin 3 → ℝ) (k i j : Fin 4) {t : ℝ} (ht : 0 < t) :
    HasDerivAt (Kchr p k i j) (Kchr' p k i j t) t := by
  unfold Kchr Kchr'
  have h0 := ht.ne'
  split_ifs
  · refine (((hasDerivAt_pow' (2 * ex p i) ht).div (hasDerivAt_id' t) h0).const_mul
      (ex p i)).congr_deriv ?_
    field_simp
  · exact hasDerivAt_const _ _
  · refine ((hasDerivAt_const t (ex p k)).div (hasDerivAt_id' t) h0).congr_deriv ?_
    ring
  · exact hasDerivAt_const _ _

theorem pd_christoffel (p : Fin 3 → ℝ) (l k i j : Fin 4) {x : V 3} (hx : 0 < x 0) :
    pd l (christoffel (kasner p) k i j) x = if l = 0 then Kchr' p k i j (x 0) else 0 := by
  rw [← pd_comp_time l (hasDerivAt_Kchr p k i j hx)]
  refine pd_congr ?_
  filter_upwards [(isOpen_lt continuous_const (continuous_apply (0 : Fin 4))).mem_nhds
    (show x ∈ {y : V 3 | (0 : ℝ) < y 0} from hx)] with y hy using christoffel_kasner p k i j hy

/-- The sectional factors: `-pᵢ(1-pᵢ)/T²` for time-space planes and `pᵢpⱼ/T²` for spatial planes. -/
noncomputable def sec (p : Fin 3 → ℝ) (k l : Fin 4) (t : ℝ) : ℝ :=
  if k = l then 0 else if k = 0 then -(ex p l * (1 - ex p l)) / t ^ 2
  else if l = 0 then -(ex p k * (1 - ex p k)) / t ^ 2 else ex p k * ex p l / t ^ 2

/-- **All curvature components of the Kasner metric**, for any real exponents. -/
theorem riemann_kasner (p : Fin 3 → ℝ) (k l i j : Fin 4) {x : V 3} (hx : 0 < x 0) :
    riemann (kasner p) k l i j x =
      ((if k = i ∧ l = j then 1 else 0) - (if k = j ∧ l = i then 1 else 0)) *
        (sec p k l (x 0) * kasner p x l l) := by
  have hx' := hx.ne'
  simp only [riemann, pd_christoffel p _ _ _ _ hx, christoffel_kasner p _ _ _ hx,
    Fin.sum_univ_four]
  generalize hT : x 0 = t at *
  fin_cases k <;> fin_cases l <;> fin_cases i <;> fin_cases j <;>
    simp [Kchr, Kchr', sec, kasner, ex, hT] <;> field_simp <;> ring

/-- **The Kasner metric is a vacuum metric** under the Kasner relations: `Ric = 0`. This checks the
definitions above. -/
theorem kasner_ricci {p : Fin 3 → ℝ} (h : IsKasner p) (l j : Fin 4) {x : V 3} (hx : 0 < x 0) :
    ∑ k, riemann (kasner p) k l k j x = 0 := by
  have hx' := hx.ne'
  have h1 := h.1
  have h2 := h.pairs
  have e0 : p 0 = 1 - p 1 - p 2 := by linarith
  rw [e0] at h2
  simp only [riemann_kasner p _ _ _ _ hx, Fin.sum_univ_four]
  generalize hT : x 0 = t at *
  fin_cases l <;> fin_cases j <;> simp [sec, kasner, ex, hT, e0] <;> field_simp <;>
    first | ring1 | linear_combination 2 * h2

/-- **The tidal form of the Kasner metric.** For vectors with components `(L₀, T^(-pᵢ) Lᵢ)` and
`(E₀, T^(-pᵢ) Eᵢ)`, that is, with components `L`, `E` in the orthonormal frame,
`T² R(L,E,L,E) = tidal p L E`. -/
theorem curv_kasner (p : Fin 3 → ℝ) {x : V 3} (hx : 0 < x 0) (X Y : V 3) :
    x 0 ^ 2 * curv (kasner p) x X Y =
      tidal p (X 0) (fun i => x 0 ^ p i * X i.succ) (Y 0) (fun i => x 0 ^ p i * Y i.succ) := by
  have hx' := hx.ne'
  have hsq : ∀ q : ℝ, x 0 ^ (2 * q) = (x 0 ^ q) ^ 2 := fun q => by
    rw [mul_comm, Real.rpow_mul hx.le]; norm_cast
  have key : ∀ a k, kasner p x a k * X a * ∑ l, ∑ i, ∑ j,
      riemann (kasner p) k l i j x * X i * Y j * Y l =
      if a = k then ∑ l, sec p a l (x 0) * kasner p x a a * kasner p x l l *
        (X a * X a * Y l * Y l - X a * Y a * X l * Y l) else 0 := by
    intro a k
    by_cases hak : a = k
    · subst hak
      rw [ite_eq_left rfl, Finset.mul_sum]
      refine Finset.sum_congr rfl fun l _ => ?_
      simp only [riemann_kasner p _ _ _ _ hx, sub_mul, ite_mul, one_mul, zero_mul,
        Finset.sum_sub_distrib, ite_and, Finset.sum_ite_eq, Finset.mem_univ, ite_true]
      have hin : ∀ i, (∑ j, if a = i then if l = j then
          sec p a l (x 0) * kasner p x l l * X i * Y j * Y l else 0 else 0) =
          if a = i then sec p a l (x 0) * kasner p x l l * X i * Y l * Y l else 0 := by
        intro i; split_ifs <;> simp
      simp only [hin, Finset.sum_ite_eq, Finset.mem_univ, ite_true]
      ring
    · simp [hak, kasner]
  unfold curv
  simp only [key, Finset.sum_ite_eq, Finset.mem_univ, ite_true]
  simp only [Fin.sum_univ_four, sec, kasner, tidal, ex, Matrix.diagonal_apply_eq,
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val, hsq, Fin.succ_zero_eq_one,
    Fin.succ_one_eq_two, show (Fin.succ 2 : Fin 4) = 3 from rfl]
  simp
  field_simp
  ring

theorem ip_kasner (p : Fin 3 → ℝ) {x : V 3} (hx : 0 < x 0) (X Y : V 3) :
    ip (kasner p) x X Y = -(X 0 * Y 0) + ((x 0 ^ p 0 * X 1) * (x 0 ^ p 0 * Y 1) +
      (x 0 ^ p 1 * X 2) * (x 0 ^ p 1 * Y 2) + (x 0 ^ p 2 * X 3) * (x 0 ^ p 2 * Y 3)) := by
  have hsq : ∀ q : ℝ, x 0 ^ (2 * q) = (x 0 ^ q) ^ 2 := fun q => by
    rw [mul_comm, Real.rpow_mul hx.le]; norm_cast
  simp only [ip, kasner, Matrix.diagonal_apply, ite_mul, zero_mul, Finset.sum_ite_eq,
    Finset.mem_univ, ite_true, Fin.sum_univ_four, Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.cons_val, hsq]
  ring

/-- A geodesic on the parameter interval `(a,b)`: position `γ`, velocity `w`, in the region `T > 0`. -/
structure IsGeodesicOn (g : V 3 → Matrix (Fin 4) (Fin 4) ℝ) (γ w : ℝ → V 3) (a b : ℝ) : Prop where
  pos : ∀ s ∈ Ioo a b, 0 < γ s 0
  vel : ∀ s ∈ Ioo a b, ∀ k, HasDerivAt (fun s => γ s k) (w s k) s
  acc : ∀ s ∈ Ioo a b, ∀ k, HasDerivAt (fun s => w s k)
    (-∑ i, ∑ j, christoffel g k i j (γ s) * w s i * w s j) s

/-- The momenta `T^(2pᵢ) dxᵢ/ds` are constant along a geodesic. -/
theorem momentum_const {p : Fin 3 → ℝ} {γ w : ℝ → V 3} {a b : ℝ}
    (h : IsGeodesicOn (kasner p) γ w a b) (i : Fin 3) :
    ∀ s ∈ Ioo a b, ∀ t ∈ Ioo a b,
      γ s 0 ^ (2 * p i) * w s i.succ = γ t 0 ^ (2 * p i) * w t i.succ := by
  have hd : ∀ s ∈ Ioo a b, HasDerivAt (fun s => γ s 0 ^ (2 * p i) * w s i.succ) 0 s := by
    intro s hs
    have hT := h.pos s hs
    have h1 := (hasDerivAt_pow' (2 * p i) hT).comp s (h.vel s hs 0)
    refine (h1.mul (h.acc s hs i.succ)).congr_deriv ?_
    have hT' := hT.ne'
    simp only [christoffel_kasner p _ _ _ hT, Function.comp_def]
    fin_cases i <;> simp [Fin.sum_univ_four, Kchr, ex] <;> field_simp <;> ring
  intro s hs t ht
  exact isOpen_Ioo.is_const_of_deriv_eq_zero isPreconnected_Ioo
    (fun s hs => (hd s hs).differentiableAt.differentiableWithinAt)
    (fun s hs => (hd s hs).deriv) hs ht

/-- **Kasner step of Section 49.** Let the Kasner exponents be pairwise distinct. On no segment of a
nonconstant null geodesic does `R(L,E,L,E) = 0` hold for the tangent `L` and all `E ⊥ L`. -/
theorem kasner_no_tidal_free_null_segment {p : Fin 3 → ℝ} (hp : IsKasner p)
    (hd : Function.Injective p) {γ w : ℝ → V 3} {a b : ℝ} (hab : a < b)
    (hg : IsGeodesicOn (kasner p) γ w a b)
    (hnull : ∀ s ∈ Ioo a b, ip (kasner p) (γ s) (w s) (w s) = 0)
    (hne : ∀ s ∈ Ioo a b, w s ≠ 0) :
    ¬ ∀ s ∈ Ioo a b, ∀ E, ip (kasner p) (γ s) (w s) E = 0 →
      curv (kasner p) (γ s) (w s) E = 0 := by
  intro hz
  obtain ⟨m, hm⟩ := nonempty_Ioo.2 hab
  let c : Fin 3 → ℝ := fun i => γ m 0 ^ (2 * p i) * w m i.succ
  -- frame components
  have hfr : ∀ s ∈ Ioo a b, ∀ i, γ s 0 ^ p i * w s i.succ = c i * γ s 0 ^ (-p i) := by
    intro s hs i
    have hT := hg.pos s hs
    show _ = γ m 0 ^ (2 * p i) * w m i.succ * _
    rw [← momentum_const hg i s hs m hm, two_mul, Real.rpow_add hT, Real.rpow_neg hT.le]
    have := (Real.rpow_pos_of_pos hT (p i)).ne'
    field_simp
  have hn : ∀ s ∈ Ioo a b, w s 0 ^ 2 = (c 0 * γ s 0 ^ (-p 0)) ^ 2 + (c 1 * γ s 0 ^ (-p 1)) ^ 2 +
      (c 2 * γ s 0 ^ (-p 2)) ^ 2 := by
    intro s hs
    have h1 := hnull s hs
    rw [ip_kasner p (hg.pos s hs)] at h1
    have f0 := hfr s hs 0
    have f1 := hfr s hs 1
    have f2 := hfr s hs 2
    simp only [Fin.succ_zero_eq_one, Fin.succ_one_eq_two,
      show (Fin.succ 2 : Fin 4) = 3 from rfl] at f0 f1 f2
    rw [← f0, ← f1, ← f2]
    linarith
  have hw0 : ∀ s ∈ Ioo a b, w s 0 ≠ 0 := by
    intro s hs h0
    refine hne s hs (funext fun k => Fin.cases h0 (fun i => ?_) k)
    have h1 := hn s hs
    rw [h0] at h1
    have a0 := sq_nonneg (c 0 * γ s 0 ^ (-p 0))
    have a1 := sq_nonneg (c 1 * γ s 0 ^ (-p 1))
    have a2 := sq_nonneg (c 2 * γ s 0 ^ (-p 2))
    have : (c i * γ s 0 ^ (-p i)) ^ 2 = 0 := by
      fin_cases i <;> simp only [Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk] <;> linarith
    rw [← hfr s hs i] at this
    exact (mul_eq_zero.1 (pow_eq_zero_iff two_ne_zero |>.1 this)).resolve_left
      (Real.rpow_pos_of_pos (hg.pos s hs) _).ne'
  have hc : c ≠ 0 := by
    intro h0
    have h1 := hn m hm
    simp [h0] at h1
    exact hw0 m hm h1
  -- the null condition holds at each time in the algebraic form
  have hTZ : ∀ s ∈ Ioo a b, TidalZero p (w s 0) fun i => c i * γ s 0 ^ (-p i) := by
    intro s hs E₀ E hE
    have hT := hg.pos s hs
    have hu : ∀ i, γ s 0 ^ p i * (γ s 0 ^ (-p i) * E i) = E i := fun i => by
      rw [← mul_assoc, ← Real.rpow_add hT, add_neg_cancel, Real.rpow_zero, one_mul]
    let Y : V 3 := Fin.cons E₀ fun i => γ s 0 ^ (-p i) * E i
    have h1 := hz s hs Y (by
      rw [ip_kasner p hT]
      have f0 := hfr s hs 0
      have f1 := hfr s hs 1
      have f2 := hfr s hs 2
      have u0 := hu 0
      have u1 := hu 1
      have u2 := hu 2
      simp only [Fin.succ_zero_eq_one, Fin.succ_one_eq_two,
        show (Fin.succ 2 : Fin 4) = 3 from rfl] at f0 f1 f2
      rw [f0, f1, f2, show Y 1 = γ s 0 ^ (-p 0) * E 0 from rfl,
        show Y 2 = γ s 0 ^ (-p 1) * E 1 from rfl, show Y 3 = γ s 0 ^ (-p 2) * E 2 from rfl,
        u0, u1, u2]
      exact hE)
    have h2 := curv_kasner p hT (w s) Y
    rw [h1, mul_zero] at h2
    rw [h2]
    congr 1
    · exact funext fun i => (hfr s hs i).symm
    · exact funext fun i => (hu i).symm
  -- two different times
  obtain ⟨m', hm'⟩ := nonempty_Ioo.2 hm.2
  have hm'' : m' ∈ Ioo a b := ⟨hm.1.trans hm'.1, hm'.2⟩
  refine tidalZero_at_most_once hp hd hc (hg.pos m hm) (hg.pos m' hm'') ?_ (hn m hm) (hn m' hm'')
    (hTZ m hm) (hTZ m' hm'')
  intro he
  have hsub : ∀ s ∈ Icc m m', s ∈ Ioo a b := fun s hs =>
    ⟨hm.1.trans_le hs.1, hs.2.trans_lt hm'.2⟩
  obtain ⟨s, hs, h0⟩ := exists_hasDerivAt_eq_zero hm'.1
    (fun s hs => (hg.vel s (hsub s hs) 0).continuousAt.continuousWithinAt) he
    (fun s hs => hg.vel s (hsub s (Ioo_subset_Icc_self hs)) 0)
  exact hw0 s (hsub s (Ioo_subset_Icc_self hs)) h0

end Rigidity

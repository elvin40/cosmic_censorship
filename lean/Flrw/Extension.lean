import Flrw.Paths
import Flrw.Chart
import Flrw.Model

/-! # Continuous extensions of flat FLRW in one chart

`LocalExtension n p` is the local form of "a `C⁰` extension of `(M, -dt² + t^{2p}|dx|²)`,
`M = (0,∞) × ℝⁿ`". No manifold library is used.

**From a manifold to this structure (proved in `Flrw/Manifold.lean`).** Let `ι : M → M̃` be an isometric embedding
onto a proper open subset of a connected Hausdorff manifold `M̃` with a continuous Lorentzian metric.
Since `M̃` is connected, `ι(M)` has a boundary point `q`. Take a chart of `M̃` at `q` with image
`U ⊆ ℝ^(1+n)`. Put `W` = image of `ι(M)` in this chart, `ψ = ι⁻¹` in this chart. `closed` holds
because limits in the Hausdorff space `M̃` are unique: if `ι(m_k) → z` and `m_k → P` in `M`, then
`z = ι(P)`. -/

open Set Filter Topology Rigidity

namespace Flrw

variable {n : ℕ} {p : ℝ}

/-- `g` is Lorentzian at `z`: in a suitable basis it is the Minkowski form. -/
def LorentzAt (g : Met n) (z : V n) : Prop :=
  ∃ A : V n ≃L[ℝ] V n, ∀ u v, g z (A u) (A v) = η u v

/-- A chart domain `U` with a continuous Lorentzian metric `g`, and the part `W` of `U` that belongs
to FLRW, with FLRW coordinates `ψ = (t,x)` on `W`. No condition on time orientation is made. -/
structure ExtChart (n : ℕ) (p : ℝ) where
  /-- Domain of the chart. -/
  U : Set (V n)
  isOpen_U : IsOpen U
  /-- The metric of the extension in the chart. -/
  g : Met n
  cont : ContinuousOn g U
  lorentz : ∀ z ∈ U, LorentzAt g z
  /-- The part of the chart that belongs to FLRW. -/
  W : Set (V n)
  isOpen_W : IsOpen W
  W_sub : W ⊆ U
  /-- The FLRW coordinates on `W`. -/
  ψ : V n → V n
  smooth : ∀ z ∈ W, ContDiffAt ℝ 1 ψ z
  maps : ∀ z ∈ W, ψ z ∈ pos n
  inj : InjOn ψ W
  /-- `ψ` is an isometry: `g = ψ^* (flrw p)` on `W`. -/
  isometry : ∀ z ∈ W, ∀ u v, flrw p (ψ z) (fderiv ℝ ψ z u) (fderiv ℝ ψ z v) = g z u v
  /-- `W` is all of `M ∩ U`: if points of `W` converge to a point `z` of the chart, and their FLRW
  coordinates converge to a point `P` of `M`, then `z` is in `W`. So a point of `U \ W` is not a
  point of `M`. -/
  closed : ∀ (x : ℕ → V n) (z P : V n), (∀ k, x k ∈ W) → Tendsto x atTop (𝓝 z) → z ∈ U →
    P ∈ pos n → Tendsto (fun k => ψ (x k)) atTop (𝓝 P) → z ∈ W

/-- **A continuous extension of flat FLRW `a(t) = t^p`, local form**: an `ExtChart` with a boundary
point `q` of `M` in the chart. -/
structure LocalExtension (n : ℕ) (p : ℝ) extends ExtChart n p where
  /-- The boundary point. -/
  q : V n
  q_mem : q ∈ U
  q_closure : q ∈ closure W
  q_not_mem : q ∉ W

/-! ## Algebra of one tangent space -/

/-- For a symmetric form that is `≥ 0` on vectors without time component: the product of two timelike
vectors has the sign opposite to the product of the time components. -/
theorem time_sign {B : V n →L[ℝ] V n →L[ℝ] ℝ} (hs : ∀ u v, B u v = B v u)
    (h0 : ∀ w : V n, w 0 = 0 → 0 ≤ B w w) {a b : V n} (ha : B a a < 0) (hb : B b b < 0)
    (ha0 : 0 < a 0) : b 0 * B a b < 0 := by
  have hb0 : b 0 ≠ 0 := fun h => absurd (h0 b h) (not_le.2 hb)
  have h1 := h0 (b 0 • a - a 0 • b) (by simp; ring)
  have e : B (b 0 • a - a 0 • b) (b 0 • a - a 0 • b) =
      b 0 ^ 2 * B a a - 2 * a 0 * (b 0 * B a b) + a 0 ^ 2 * B b b := by
    simp only [map_sub, map_smul, sub_apply, smul_apply,
      smul_eq_mul, hs b a]; ring
  rw [e] at h1
  have h2 := mul_pos (pow_pos ha0 2) (neg_pos.2 hb)
  have h3 : 0 ≤ b 0 ^ 2 * -B a a := mul_nonneg (sq_nonneg _) (by linarith)
  by_contra h4
  push Not at h4
  nlinarith [mul_nonneg ha0.le h4]

theorem Near.spacelike {g : Met n} {z : V n} (h : Near g (1 / 2) z) (w : V n) (hw : w 0 = 0) :
    0 ≤ g z w w := by
  have h1 := (abs_le.1 (h w)).1
  rw [η_eq, hw] at h1
  linarith [sdot_self_nonneg w]

theorem flrw_symm (z u v : V n) : flrw p z u v = flrw p z v u := by
  simp only [flrw_apply, sdot, mul_comm]

theorem flrw_spacelike {z : V n} (hz : z ∈ pos n) (w : V n) (hw : w 0 = 0) :
    0 ≤ flrw p z w w := by
  rw [flrw_apply, hw]
  have := mul_nonneg (Real.rpow_nonneg (le_of_lt hz) (2 * p)) (sdot_self_nonneg w)
  linarith

theorem LorentzAt.symm {g : Met n} {z : V n} (h : LorentzAt g z) (u v : V n) :
    g z u v = g z v u := by
  obtain ⟨A, hA⟩ := h
  have := hA (A.symm u) (A.symm v)
  have h2 := hA (A.symm v) (A.symm u)
  simp only [ContinuousLinearEquiv.apply_symm_apply] at this h2
  rw [this, h2, η_symm]

/-! ## The inverse of the coordinates -/

namespace ExtChart

variable (E : ExtChart n p)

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

end ExtChart

/-! ## Oriented charts -/

/-- An `ExtChart` with `g` close to `m₀`, such that `ψ` takes future timelike vectors (`v 0 > 0`) to
future timelike vectors (`dt > 0`). -/
structure OChart (n : ℕ) (p : ℝ) extends ExtChart n p where
  near : ∀ z ∈ U, Near g (1 / 2) z
  orient : ∀ z ∈ W, ∀ v, FutAt g z v → 0 < fderiv ℝ ψ z v 0

namespace OChart

variable {E : OChart n p}

theorem push_vec {z v : V n} (hz : z ∈ E.W) (hv : FutAt E.g z v) :
    FutAt (flrw p) (E.ψ z) (fderiv ℝ E.ψ z v) :=
  ⟨E.orient z hz v hv, by rw [E.isometry z hz]; exact hv.2⟩

theorem pull_vec {z v : V n} (hz : z ∈ E.W) (hv : FutAt (flrw p) (E.ψ z) v) :
    FutAt E.g z (fderiv ℝ E.χ (E.ψ z) v) ∧
      E.g z (fderiv ℝ E.χ (E.ψ z) v) (fderiv ℝ E.χ (E.ψ z) v) = flrw p (E.ψ z) v v := by
  have h1 := (ExtChart.χ_good hz).2.2 v
  set w := fderiv ℝ E.χ (E.ψ z) v
  have h2 : E.g z w w = flrw p (E.ψ z) v v := by rw [← E.isometry z hz, h1]
  refine ⟨⟨?_, by rw [h2]; exact hv.2⟩, h2⟩
  by_contra h3
  rcases (not_lt.1 h3).eq_or_lt with h4 | h4
  · have := (E.near z (E.W_sub hz)).spacelike w h4
    rw [h2] at this; exact absurd hv.2 (not_lt.2 this)
  · have := E.orient z hz (-w) ⟨by simpa using h4, by simpa [h2] using hv.2⟩
    rw [map_neg, h1] at this
    have h5 := hv.1
    simp only [Pi.neg_apply] at this; linarith

/-- Timelike curves in `W`, in FLRW coordinates. -/
theorem push {γ : ℝ → V n} {x y : V n} (h : TL E.g E.W γ x y) :
    TL (flrw p) (pos n) (E.ψ ∘ γ) (E.ψ x) (E.ψ y) :=
  h.map (fun t ht => E.smooth _ (h.mem t ht)) (fun t ht => E.maps _ (h.mem t ht))
    fun t ht _ hv => push_vec (h.mem t ht) hv

/-- FLRW timelike curves in `ψ(W)`, in the chart, with their length. -/
theorem pull {β : ℝ → V n} {P Q : V n} (h : TL (flrw p) (pos n) β P Q)
    (hW : ∀ t ∈ Icc (0 : ℝ) 1, β t ∈ E.ψ '' E.W) :
    TL E.g E.W (E.χ ∘ β) (E.χ P) (E.χ Q) ∧
      length E.g (fun _ => 1) (E.χ ∘ β) = length (flrw p) (fun _ => 1) β := by
  have key : ∀ t ∈ Icc (0 : ℝ) 1, ContDiffAt ℝ 1 E.χ (β t) ∧ E.χ (β t) ∈ E.W ∧
      ∀ v, FutAt (flrw p) (β t) v → FutAt E.g (E.χ (β t)) (fderiv ℝ E.χ (β t) v) ∧
        E.g (E.χ (β t)) (fderiv ℝ E.χ (β t) v) (fderiv ℝ E.χ (β t) v) = flrw p (β t) v v := by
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

end OChart

end Flrw

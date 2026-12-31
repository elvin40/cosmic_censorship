import Flrw.PerturbedRegion

/-! # Charts of an extension of a quotient `(0,T) × Tⁿ`, and their lift to `(0,T) × ℝⁿ`

`TorusChart P I 𝔥`: a chart of an extension of the quotient of `(tslab I, 𝔥)` by the lattice of the periods `Pⱼ`.
The coordinates take values in `ℝ × Π AddCircle (Pⱼ)`. The isometry is expressed by local lifts to `ℝ^(1+n)`.
`exists_real_lift` and `lift_locally` are the lifting facts. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

variable {n : ℕ}

/-- The torus `Π ℝ/Pⱼℤ`. -/
abbrev Torus (P : Fin n → ℝ) : Type := (j : Fin n) → AddCircle (P j)

/-- The covering map `ℝ^(1+n) → ℝ × Tⁿ`. -/
def cov (P : Fin n → ℝ) (z : V n) : ℝ × Torus P := (z 0, fun j => ((z j.succ : ℝ) : AddCircle (P j)))

/-- The lattice vector `(0, kⱼ Pⱼ)`. -/
def lat (P : Fin n → ℝ) (k : Fin n → ℤ) : V n := vc 0 fun j => k j * P j

/-- Points with time in `I`. -/
def tslab (n : ℕ) (I : Set ℝ) : Set (V n) := {z | z 0 ∈ I}

/-- **A chart of an extension of `(I × Tⁿ, 𝔥)`**, `𝔥` periodic. The fields correspond to those of `ExtChart`. -/
structure TorusChart (P : Fin n → ℝ) (I : Set ℝ) (𝔥 : Met n) where
  /-- Domain of the chart. -/
  U : Set (V n)
  isOpen_U : IsOpen U
  /-- The metric of the extension. -/
  g : Met n
  cont : ContinuousOn g U
  lorentz : ∀ z ∈ U, LorentzAt g z
  /-- The part of the chart that belongs to `I × Tⁿ`. -/
  W : Set (V n)
  isOpen_W : IsOpen W
  W_sub : W ⊆ U
  /-- The coordinates on `W`, with values in `ℝ × Tⁿ`. -/
  φ : V n → ℝ × Torus P
  maps : ∀ z ∈ W, (φ z).1 ∈ I
  inj : InjOn φ W
  /-- Near each point of `W` the map `φ` has a `C¹` lift to `ℝ^(1+n)`, which is an isometry at this point. -/
  lift : ∀ z ∈ W, ∃ ψ : V n → V n, ContDiffAt ℝ 1 ψ z ∧ (∀ᶠ y in 𝓝 z, cov P (ψ y) = φ y) ∧
    ∀ u v, 𝔥 (ψ z) (fderiv ℝ ψ z u) (fderiv ℝ ψ z v) = g z u v
  /-- `W` is all of `(I × Tⁿ) ∩ U` (see `Flrw.ExtChart.closed`). -/
  closed : ∀ (x : ℕ → V n) (z : V n) (Q : ℝ × Torus P), (∀ k, x k ∈ W) → Tendsto x atTop (𝓝 z) → z ∈ U →
    Q.1 ∈ I → Tendsto (fun k => φ (x k)) atTop (𝓝 Q) → z ∈ W

/-! ## Lifting -/

/-- A continuous map from a contractible open set to a circle has a continuous real lift. -/
theorem exists_real_lift {p : ℝ} {D : Set (V n)} (hD : IsOpen D) (hc : ContractibleSpace ↥D) {φ : V n → AddCircle p}
    (hφ : ContinuousOn φ D) : ∃ ψ : V n → ℝ, ContinuousOn ψ D ∧ ∀ z ∈ D, (ψ z : AddCircle p) = φ z := by
  have := hD.locallyPathConnectedSpace
  obtain ⟨a₀⟩ : Nonempty ↥D := inferInstance
  obtain ⟨e, he⟩ := QuotientAddGroup.mk_surjective (φ a₀)
  obtain ⟨F, ⟨_, hF⟩, _⟩ := (AddCircle.isCoveringMap_coe p).existsUnique_continuousMap_lifts
    ⟨D.domRestrict φ, hφ.domRestrict⟩ a₀ e he
  classical
  refine ⟨fun z => if h : z ∈ D then F ⟨z, h⟩ else 0, ?_, fun z hz => ?_⟩
  · rw [continuousOn_iff_continuous_domRestrict]
    exact F.continuous.congr fun z => by simp [Set.domRestrict]
  · simp only [hz, dite_true]; exact congrFun hF ⟨z, hz⟩

/-- Two continuous real functions with the same values in the circle differ locally by a constant multiple of the
period. -/
theorem lift_locally {p : ℝ} (hp : 0 < p) {f f' : V n → ℝ} {z : V n} (hf : ContinuousAt f z) (hf' : ContinuousAt f' z)
    (h : ∀ᶠ y in 𝓝 z, (f y : AddCircle p) = f' y) : ∃ m : ℤ, ∀ᶠ y in 𝓝 z, f y = f' y + m * p := by
  have key : ∀ y, (f y : AddCircle p) = f' y → ∃ m : ℤ, f y = f' y + m * p := fun y hy => by
    obtain ⟨m, hm⟩ := (AddCircle.coe_eq_zero_iff p).1 (show ((f y - f' y : ℝ) : AddCircle p) = 0 by
      rw [AddCircle.coe_sub, hy, sub_self])
    exact ⟨m, by rw [zsmul_eq_mul] at hm; linarith⟩
  obtain ⟨m, hm⟩ := key z h.self_of_nhds
  refine ⟨m, ?_⟩
  have h1 : ∀ᶠ y in 𝓝 z, |(f y - f' y) - (f z - f' z)| < p := by
    have := ((hf.sub hf').tendsto.sub_const (f z - f' z)).abs
    simp only [Pi.sub_apply, sub_self, abs_zero] at this
    exact this.eventually (gt_mem_nhds hp)
  filter_upwards [h, h1] with y hy hy1
  obtain ⟨m', hm'⟩ := key y hy
  have e : (f y - f' y) - (f z - f' z) = ((m' - m : ℤ) : ℝ) * p := by push_cast; rw [hm', hm]; ring
  rw [e, abs_mul, abs_of_pos hp] at hy1
  have h2 : |((m' - m : ℤ) : ℝ)| < 1 := by
    by_contra h3
    have := mul_le_mul_of_nonneg_right (not_lt.1 h3) hp.le
    linarith
  have h3 : m' = m := by
    have : |m' - m| < 1 := by exact_mod_cast h2
    have := Int.abs_lt_one_iff.1 this
    linarith
  rw [hm', h3]

/-- Convergence in the circle: after the addition of multiples of the period the real numbers are close. -/
theorem close_of_tendsto {p x : ℝ} {r : ℕ → ℝ} (h : Tendsto (fun k => (r k : AddCircle p)) atTop (𝓝 (x : AddCircle p)))
    {ε : ℝ} (hε : 0 < ε) : ∀ᶠ k in atTop, ∃ m : ℤ, |r k + m * p - x| < ε := by
  have h1 : (fun y : ℝ => (y : AddCircle p)) '' Metric.ball x ε ∈ 𝓝 (x : AddCircle p) :=
    (QuotientAddGroup.isOpenMap_coe (N := AddSubgroup.zmultiples p)).image_mem_nhds (Metric.ball_mem_nhds x hε)
  filter_upwards [h.eventually h1] with k hk
  obtain ⟨y, hy, e⟩ := hk
  obtain ⟨m, hm⟩ := (AddCircle.coe_eq_zero_iff p).1 (show ((y - r k : ℝ) : AddCircle p) = 0 by
    rw [AddCircle.coe_sub, sub_eq_zero]; exact e)
  refine ⟨m, ?_⟩
  rw [zsmul_eq_mul] at hm
  have : r k + m * p = y := by linarith
  rw [this]; exact hy

theorem cov_continuous (P : Fin n → ℝ) : Continuous (cov P) :=
  (continuous_apply 0).prodMk (continuous_pi fun j => (AddCircle.continuous_mk' (P j)).comp (continuous_apply j.succ))

/-- **Global lift of the coordinates over a contractible open set.** The lift is `C¹` and has the local form of the
given lifts, up to a lattice vector. -/
theorem exists_lift {P : Fin n → ℝ} (hP : ∀ j, 0 < P j) {D : Set (V n)} (hD : IsOpen D) (hc : ContractibleSpace ↥D)
    {φ : V n → ℝ × Torus P} (hl : ∀ z ∈ D, ∃ ψ : V n → V n, ContDiffAt ℝ 1 ψ z ∧ ∀ᶠ y in 𝓝 z, cov P (ψ y) = φ y) :
    ∃ Ψ : V n → V n, (∀ z ∈ D, cov P (Ψ z) = φ z) ∧ ∀ z ∈ D, ∀ ψ : V n → V n, ContinuousAt ψ z →
      (∀ᶠ y in 𝓝 z, cov P (ψ y) = φ y) → ∃ k, ∀ᶠ y in 𝓝 z, Ψ y = ψ y + lat P k := by
  have hφ : ContinuousOn φ D := fun z hz => by
    obtain ⟨ψ, h1, h2⟩ := hl z hz
    exact (((cov_continuous P).continuousAt.comp h1.continuousAt).congr h2).continuousWithinAt
  choose f hf hfφ using fun j : Fin n => exists_real_lift (p := P j) hD hc (φ := fun z => (φ z).2 j)
    ((continuous_apply j).comp_continuousOn (continuous_snd.comp_continuousOn hφ))
  refine ⟨fun z => vc (φ z).1 fun j => f j z, fun z hz => ?_, fun z hz ψ hψ hev => ?_⟩
  · exact Prod.ext rfl (funext fun j => hfφ j z hz)
  · have h1 : ∀ j : Fin n, ∃ m : ℤ, ∀ᶠ y in 𝓝 z, f j y = ψ y j.succ + m * P j := fun j => by
      refine lift_locally (hP j) ((hf j).continuousAt (hD.mem_nhds hz))
        ((continuous_apply j.succ).continuousAt.comp hψ) ?_
      filter_upwards [hev, hD.mem_nhds hz] with y a b
      rw [hfφ j y b, ← a]; rfl
    choose k hk using h1
    refine ⟨k, ?_⟩
    filter_upwards [hev, eventually_all.2 hk] with y a b
    funext i
    refine Fin.cases ?_ (fun j => ?_) i
    · change (φ y).1 = ψ y 0 + 0; rw [← a, add_zero]; rfl
    · exact b j

end Flrw.Gen

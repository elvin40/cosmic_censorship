import Rigidity.Limit
import Rigidity.KasnerCurvature

/-! # The curvature of the limiting metric vanishes on the central segment -/

open Set Filter Topology

namespace Rigidity

/-- The component matrix of a field of bilinear maps. -/
noncomputable def comps (G : V 3 → V 3 →L[ℝ] V 3 →L[ℝ] ℝ) (x : V 3) : Matrix (Fin 4) (Fin 4) ℝ :=
  fun i j => G x (Pi.single i 1) (Pi.single j 1)

theorem pd_eq_zero_of_const {f : V 3 → ℝ} {x : V 3} {c : ℝ} (h : ∀ᶠ y in 𝓝 x, f y = c)
    (i : Fin 4) : pd i f x = 0 := by
  rw [pd_congr (g := fun _ => c) h]; simp [pd, lineDeriv]

/-- A metric that is constant near `x` has zero curvature at `x`. -/
theorem riemann_eq_zero_of_const {g : V 3 → Matrix (Fin 4) (Fin 4) ℝ} {x : V 3}
    {M : Matrix (Fin 4) (Fin 4) ℝ} (h : ∀ᶠ y in 𝓝 x, g y = M) (k l i j : Fin 4) :
    riemann g k l i j x = 0 := by
  have hc : ∀ a b c, ∀ᶠ y in 𝓝 x, christoffel g a b c y = 0 := by
    intro a b c
    filter_upwards [h.eventually_nhds] with y hy
    have : ∀ m p q, pd m (fun z => g z p q) y = 0 := fun m p q =>
      pd_eq_zero_of_const (c := M p q) (hy.mono fun z hz => by rw [hz]) m
    simp [christoffel, this]
  simp [riemann, pd_eq_zero_of_const (hc _ _ _), (hc _ _ _).self_of_nhds]

/-- **Flatness on the open central segment** (Section 48.4 and the first step of 49.2): the full
curvature tensor of the limiting metric vanishes at `t e₀`, `0 < t < 1`. -/
theorem LimitData.riemann_zero {σ : V 3 → V 3 → ℝ} {G : V 3 → V 3 →L[ℝ] V 3 →L[ℝ] ℝ}
    {Ω K : Set (V 3)} {F : V 3 → V 3} (H : LimitData σ G Ω K F) {t : ℝ} (h0 : 0 < t) (h1 : t < 1)
    (k l i j : Fin 4) : riemann (comps G) k l i j (t • e0) = 0 := by
  obtain ⟨A, hA, hAe, hflat⟩ := H.flat
  have hU : IsOpen (A '' diamond 3) :=
    (A.isOpenMap_of_finiteDimensional hA.surjective) _ isOpen_diamond
  have hx : t • (e0 : V 3) ∈ A '' diamond 3 := ⟨t • e0, smul_e0_mem h0 h1, by rw [map_smul, hAe]⟩
  refine riemann_eq_zero_of_const (M := fun i j => η (Pi.single i 1) (Pi.single j 1)) ?_ k l i j
  filter_upwards [hU.mem_nhds hx] with y hy
  obtain ⟨z, hz, rfl⟩ := hy
  funext a b
  exact (hflat z hz).2 _ _

end Rigidity

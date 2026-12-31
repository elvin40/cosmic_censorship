import Spectral.Slice
import Interior.Chart

/-! # The estimate for an affine action `A g v = L g v + s g` from smoothness in `g` -/

namespace Assemble
open Spectral Interior Filter Topology Metric

variable {Y Γ : Type*} [NormedAddCommGroup Y] [NormedSpace ℝ Y]
  [NormedAddCommGroup Γ] [NormedSpace ℝ Γ]

/-- `L g` is Lipschitz in `g` near 0, as an operator for the seminorm `p`. -/
def OpLip (L : Γ → Y →ₗ[ℝ] Y) (p : Seminorm ℝ Y) : Prop :=
  ∃ K ≥ 0, ∃ δ > 0, ∀ g g', ‖g‖ ≤ δ → ‖g'‖ ≤ δ → ∀ w, p (L g w - L g' w) ≤ K * ‖g - g'‖ * p w

lemma act_affine {A : Γ → Y → Y} {L : Γ → Y →ₗ[ℝ] Y} {s : Γ → Y} (hA : ∀ g v, A g v = L g v + s g)
    (h0 : ∀ v, A 0 v = v) (hs : ContDiffAt ℝ 2 s 0) {p : Seminorm ℝ Y} (hp : ∀ u, p u ≤ ‖u‖)
    (hL : OpLip L p) :
    ∃ K ≥ 0, ∃ δ > 0, ∀ C ≥ K, ∀ ε ≤ δ, ActEst A (fderiv ℝ s 0 : Γ →ₗ[ℝ] Y) C ε p := by
  obtain ⟨K, hK, δ, hδ, hL⟩ := hL
  obtain ⟨Ks, hKs, δs, hδs, hs⟩ := c2_bound hs
  have s0 : s 0 = 0 := by have := h0 0; rwa [hA, map_zero, zero_add] at this
  have L0 : ∀ w, L 0 w = w := fun w => by have := h0 w; rwa [hA, s0, add_zero] at this
  refine ⟨K + Ks, by positivity, min δ δs, lt_min hδ hδs,
    fun C hC ε hε g g' v v' hg hg' _ _ => ?_⟩
  have hg1 := hg.trans (hε.trans (min_le_left _ _))
  have hg1' := hg'.trans (hε.trans (min_le_left _ _))
  have e : A g v - A g' v' - (v - v') - (fderiv ℝ s 0 : Γ →ₗ[ℝ] Y) (g - g')
      = (L g (v - v') - L 0 (v - v')) + (L g v' - L g' v')
        + (s g - s g' - fderiv ℝ s 0 (g - g')) := by
    rw [L0, hA, hA]
    simp only [map_sub, ContinuousLinearMap.coe_coe]
    abel
  rw [e]
  have a1 := hL g 0 hg1 (by simpa using hδ.le) (v - v')
  rw [sub_zero] at a1
  have a2 := (hL g g' hg1 hg1' v').trans (mul_le_mul_of_nonneg_left (hp v') (by positivity))
  have a3 := (hp _).trans (hs g g' (hg.trans (hε.trans (min_le_right _ _)))
    (hg'.trans (hε.trans (min_le_right _ _))))
  refine (map_add_le_add p _ _).trans ((add_le_add ((map_add_le_add p _ _).trans
    (add_le_add a1 a2)) a3).trans ?_)
  have hd : 0 ≤ p (v - v') := apply_nonneg _ _
  set N := ‖g‖ + ‖g'‖ + ‖v‖ + ‖v'‖ with hN
  set M := p (v - v') + ‖g - g'‖ with hM
  have n1 : ‖g‖ ≤ N := by rw [hN]; linarith [norm_nonneg g', norm_nonneg v, norm_nonneg v']
  have n2 : ‖v'‖ ≤ N := by rw [hN]; linarith [norm_nonneg g', norm_nonneg v, norm_nonneg g]
  have n3 : ‖g‖ + ‖g'‖ ≤ N := by rw [hN]; linarith [norm_nonneg v, norm_nonneg v']
  have hN0 : 0 ≤ N := (norm_nonneg g).trans n1
  have hM0 : 0 ≤ M := by positivity
  have b1 : K * ‖g‖ * p (v - v') ≤ K * N * p (v - v') := by gcongr
  have b2 : K * ‖g - g'‖ * ‖v'‖ ≤ K * N * ‖g - g'‖ := by
    rw [mul_right_comm]; gcongr
  have b3 : Ks * (‖g‖ + ‖g'‖) * ‖g - g'‖ ≤ Ks * N * M := by
    gcongr; rw [hM]; linarith
  calc _ ≤ K * N * p (v - v') + K * N * ‖g - g'‖ + Ks * N * M := by gcongr
    _ = (K + Ks) * N * M := by rw [hM]; ring
    _ ≤ C * N * M := by gcongr

end Assemble

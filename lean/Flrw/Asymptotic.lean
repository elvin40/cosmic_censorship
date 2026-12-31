import Flrw.KasnerClass
import Flrw.DimOne

/-! # Metrics that are asymptotic to anisotropic models at each past end

`AsymptoticallyKasner M 𝔥 σ` is the hypothesis that a stability theorem for a big bang must supply at the
end `σ`. The exponents can depend on the end, so they can depend on the point `x₀` of the big bang. The
comparison uses only time separations, with an error `o(r)` that is uniform on the diamond of size `r`.
No comparison of metric components is made, because relative errors of components are multiplied by the
square of the boost between the end and the coordinates (2.12 of `feedback/VOLUME_BLIND.md`). -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

variable {n : ℕ} {M M₀ : Set (V n)} {𝔥 𝔥₀ : Met n}

/-- **Almost isometric diamonds.** For small `r` the map `J r` takes the diamond of `(M₀,𝔥₀)` at `σ₀(r)`
into the diamond of `(M,𝔥)` at `σ(r)`, and it changes the separations by `o(r)`, uniformly. It can miss
points of the second diamond, and no continuity is assumed. -/
structure AlmostIsometric (M₀ : Set (V n)) (𝔥₀ : Met n) (σ₀ : ℝ → V n) (M : Set (V n)) (𝔥 : Met n)
    (σ : ℝ → V n) (J : ℝ → V n → V n) : Prop where
  maps : ∀ᶠ r in 𝓝[>] (0 : ℝ), ∀ A ∈ endDia M₀ 𝔥₀ σ₀ r, J r A ∈ endDia M 𝔥 σ r
  close : ∀ ε > 0, ∀ᶠ r in 𝓝[>] (0 : ℝ), ∀ A ∈ endDia M₀ 𝔥₀ σ₀ r, ∀ B ∈ endDia M₀ 𝔥₀ σ₀ r,
    |tsep 𝔥 M (J r A) (J r B) - tsep 𝔥₀ M₀ A B| ≤ ε * r

/-- (H-b) passes from the model to each almost isometric end. -/
theorem AlmostIsometric.obstructed {σ₀ σ : ℝ → V n} {J : ℝ → V n → V n}
    (hJ : AlmostIsometric M₀ 𝔥₀ σ₀ M 𝔥 σ J) (h : Obstructed M₀ 𝔥₀ σ₀) : Obstructed M 𝔥 σ := by
  obtain ⟨Z, l, G, ρ, c, δ, hl, hl0, hc, hρ, hG, hδ, hno⟩ := h
  have hpos : ∀ᶠ r in l, 0 < r := hl0 self_mem_nhdsWithin
  refine ⟨Z, l, fun r z => J r (G r z), ρ, c, δ, hl, hl0, hc, hρ, fun z => ?_, fun z w => ?_, hno⟩
  · filter_upwards [hG z, hl0 hJ.maps] with r h1 h2 using h2 _ h1
  · have h1 : Tendsto (fun r => (ρ r)⁻¹ * tsep 𝔥 M (J r (G r z)) (J r (G r w)) -
        (ρ r)⁻¹ * tsep 𝔥₀ M₀ (G r z) (G r w)) l (𝓝 0) := by
      rw [Metric.tendsto_nhds]
      intro ε hε
      filter_upwards [hρ, hpos, hG z, hG w, hl0 (hJ.close (c * ε / 2) (by positivity))] with r h1 h2 h3 h4 h5
      have h6 := h5 _ h3 _ h4
      have h7 : 0 < ρ r := (mul_pos hc h2).trans_le h1
      rw [Real.dist_eq, sub_zero, ← mul_sub, abs_mul, abs_of_pos (inv_pos.2 h7), ← div_eq_inv_mul,
        div_lt_iff₀ h7]
      nlinarith
    simpa using h1.add (hδ z w)

/-- **(H-b) in the form of an asymptotic statement.** Near the end `σ` the diamonds of `(M,𝔥)` contain
almost isometric copies of the diamonds of an anisotropic model with exponents in `(0,1)`. -/
def AsymptoticallyKasner (M : Set (V n)) (𝔥 : Met n) (σ : ℝ → V n) : Prop :=
  ∃ (p : Fin n → ℝ) (σ₀ : ℝ → V n) (J : ℝ → V n → V n), (∀ i, 0 < p i ∧ p i < 1) ∧
    PastEnd (pos n) (kas p) σ₀ ∧ AlmostIsometric (pos n) (kas p) σ₀ M 𝔥 σ J

/-- **The theorem for asymptotically anisotropic metrics.** Let `n ≥ 2`, let `(M,𝔥)` have the causal facts
(H-a), and let each past end be asymptotic to a model `-dt² + Σ t^{2pᵢ} dxᵢ²` with exponents in `(0,1)`,
which can depend on the end. Then `(M,𝔥)` has no continuous extension. -/
theorem no_local_extension_of_asymptotics (hn : 2 ≤ n) (hC : Causal M 𝔥)
    (h : ∀ σ, PastEnd M 𝔥 σ → AsymptoticallyKasner M 𝔥 σ) : ¬ Nonempty (LocalExtension M 𝔥) :=
  no_local_extension hC fun σ hσ => by
    obtain ⟨p, σ₀, J, hp, h1, h2⟩ := h σ hσ
    exact h2.obstructed (obstructed_kas hn (fun i => (hp i).1) (fun i => (hp i).2) h1)

/-- Consistency: the models themselves satisfy the hypothesis. -/
theorem asymptoticallyKasner_self {p : Fin n → ℝ} (hp : ∀ i, 0 < p i ∧ p i < 1) {σ : ℝ → V n}
    (hσ : PastEnd (pos n) (kas p) σ) : AsymptoticallyKasner (pos n) (kas p) σ :=
  ⟨p, σ, fun _ => id, hp, hσ, .of_forall fun _ _ h => h, fun ε hε => by
    filter_upwards [self_mem_nhdsWithin] with r hr A _ B _
    simp only [id, sub_self, abs_zero]; exact (mul_pos hε hr).le⟩

/-- **(H-b) cannot be omitted.** For `n = 1` flat FLRW has the causal facts and a continuous extension, so it
has a past end that is not obstructed. -/
theorem not_obstructed_dim_one {q : ℝ} (h0 : 0 < q) (h1 : q < 1) :
    ∃ σ, PastEnd (pos 1) (flrw q) σ ∧ ¬ Obstructed (pos 1) (flrw q) σ := by
  obtain ⟨E⟩ := local_extension_dim_one h0 h1
  exact LocalExtension.exists_end (causal_flrw h0 h1) { E with }

end Flrw.Gen

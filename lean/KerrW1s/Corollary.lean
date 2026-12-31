import KerrW1s.Geom
import KerrW1s.Rates

/-!
# Corollary 3.3 of VERIFY.md for the parameters of Lemma 3.2

For a family `r → 0+` with fixed `s, N, B, C0, q0, C2, C3`, a slowly growing jet bound `Q(r)`,
`l = r^δ'` and `R = r^(-1/s-δ)`: the conditions of `lemma_3_2` hold for small `r`, the measure
bound (3.2) tends to zero, and the curvature bound (3.3) is `o(r^a)`.
-/

namespace KerrW1s

open Filter Topology Set

/-- The parameters of Corollary 3.3 at the scale `r`. -/
noncomputable def famParams (s : ℝ) (n Bn : ℕ) (C0 q0 C2 C3 δ δ' : ℝ) (Q : ℝ → ℝ) (r : ℝ) :
    Params where
  s := s
  n := n
  Bn := Bn
  C0 := C0
  Q := Q r
  r := r
  q0 := q0
  l := r ^ δ'
  R := r ^ (-1 / s - δ)
  C2 := C2
  C3 := C3

/-- **Corollary 3.3 (rates).**

Hypotheses: `s > 1`; `N = n + 1 ≥ 3`; `B, C0 ≥ 1`; `q0, C2 ≥ 0`; `ω = 1 - 1/s`;
`δ, δ' > 0` with `δ + δ' < ω - a`; `(N - 2) δ' > a`; `a ≥ 0`; `Q` has slow growth
(`Q(r) ≤ C_ε r^(-ε)` for every `ε > 0`).

Conclusions, as `r → 0+`:
1. the parameters are admissible for `lemma_3_2` for all small `r` ((S1), (S2), (S3) hold);
2. the right side of (3.2) tends to zero;
3. the right side of (3.3) divided by `r^a` tends to zero. -/
theorem corollary_3_3 {s : ℝ} {n Bn : ℕ} {C0 q0 C2 C3 a δ δ' : ℝ} {Q : ℝ → ℝ}
    (hs : 1 < s) (hn : 2 ≤ n) (hBn : 1 ≤ Bn) (hC0 : 1 ≤ C0) (hq0 : 0 ≤ q0) (hC2 : 0 ≤ C2)
    (ha : 0 ≤ a) (hδ : 0 < δ) (hδ' : 0 < δ') (h1 : δ + δ' < (1 - 1 / s) - a)
    (h2 : a < (((n + 1 : ℕ) : ℝ) - 2) * δ') (hQ : SlowGrowth Q) :
    (∀ᶠ r in 𝓝[>] (0:ℝ), (famParams s n Bn C0 q0 C2 C3 δ δ' Q r).Admissible) ∧
    Tendsto (fun r => (famParams s n Bn C0 q0 C2 C3 δ δ' Q r).measBound) (𝓝[>] 0) (𝓝 0) ∧
    Tendsto (fun r => (famParams s n Bn C0 q0 C2 C3 δ δ' Q r).curvBound / r ^ a)
      (𝓝[>] 0) (𝓝 0) := by
  have hs0 : 0 < s := by linarith
  have hδω : δ < 1 - 1 / s := by linarith
  -- the constants that do not depend on `r`
  set p0 := famParams s n Bn C0 q0 C2 C3 δ δ' Q 1 with hp0
  have hB : 0 < p0.B := by
    have : (1:ℝ) ≤ p0.B := by simp only [Params.B, hp0, famParams]; exact_mod_cast hBn
    linarith
  obtain ⟨hev, hmeas⟩ := conditions_eventually (Q := Q) hs0 hδ hδ' hδω hQ 0
    (4 * C2 * p0.K * p0.N) (4 * Real.sqrt 2 * p0.K ^ 2 * p0.N) (4 * Real.sqrt 2 * p0.K * p0.N)
    (ρ0 := 1) (d := 1 / (2 * p0.B)) one_pos (by positivity)
  refine ⟨?_, ?_, ?_⟩
  · filter_upwards [hev, self_mem_nhdsWithin] with r hr hrpos
    have hrpos' : (0:ℝ) < r := hrpos
    obtain ⟨-, hS1, hS2, hS3⟩ := hr
    refine ⟨hs.le, hn, hC0, hBn, hrpos', hq0, Real.rpow_pos_of_pos hrpos' _,
      Real.rpow_pos_of_pos hrpos' _, hC2, ?_, ?_, ?_⟩
    · show 4 * C2 * p0.K * p0.N * r ^ δ' * Q r ^ 2 ≤ 1 / 2
      calc 4 * C2 * p0.K * p0.N * r ^ δ' * Q r ^ 2
          = 4 * C2 * p0.K * p0.N * (r ^ δ' * Q r ^ 2) := by ring
        _ ≤ 1 / 2 := hS1
    · show 4 * Real.sqrt 2 * p0.K ^ 2 * p0.N * r ^ δ' * r * r ^ (-1 / s - δ) ≤ 1 / 2
      calc 4 * Real.sqrt 2 * p0.K ^ 2 * p0.N * r ^ δ' * r * r ^ (-1 / s - δ)
          = 4 * Real.sqrt 2 * p0.K ^ 2 * p0.N * (r ^ δ' * r * r ^ (-1 / s - δ)) := by ring
        _ ≤ 1 / 2 := hS2
    · show 4 * Real.sqrt 2 * p0.K * p0.N * r ^ δ' * r < 1 / (2 * p0.B)
      calc 4 * Real.sqrt 2 * p0.K * p0.N * r ^ δ' * r
          = 4 * Real.sqrt 2 * p0.K * p0.N * (r ^ δ' * r) := by ring
        _ < 1 / (2 * p0.B) := hS3
  · have := hmeas.const_mul (12 * ((p0.N : ℝ) - 1) * q0 * C0 ^ 2 * p0.B ^ (3 + s))
    rw [mul_zero] at this
    refine this.congr fun r => ?_
    show _ = 12 * ((p0.N : ℝ) - 1) * q0 * C0 ^ 2 * p0.B ^ (3 + s) * r⁻¹ * (r ^ (-1 / s - δ)) ^ (-s)
    ring
  · have hN2 : 2 ≤ p0.N := by show 2 ≤ n + 1; omega
    have h2' : a < ((p0.N : ℝ) - 2) * δ' := h2
    have := corollary_rate (N := p0.N) (Q := Q) hs0 hN2 h1 h2' hQ
      (3 / 2 * Real.sqrt 2 * C0 * p0.vN * (8 * Real.sqrt 2 * p0.C1 ^ 2 * p0.K * p0.N))
      (3 / 2 * Real.sqrt 2 * C0 * p0.vN * (C3 * (p0.N : ℝ) ^ p0.N))
    refine this.congr fun r => ?_
    congr 1
    show _ = 3 / 2 * Real.sqrt 2 * C0 * p0.vN *
      (8 * Real.sqrt 2 * p0.C1 ^ 2 * p0.K * p0.N * r * r ^ (-1 / s - δ) / r ^ δ'
        + C3 * (p0.N : ℝ) ^ p0.N * Q r ^ (2 * p0.N) * (r ^ δ') ^ (p0.N - 2))
    ring

/-- **Corollary 3.3 with the uniform choice.** For every `s > 1`, with `ω = 1 - 1/s`,
`a = δ = δ' = ω/4` and `N = 4` (so only five derivatives of `G` are used): the parameters are
admissible for small `r`, the measure bound tends to zero, and the curvature bound is
`o(r^(ω/4))`. In the statement `ω/4` is written `(1 - 1/s)/4`. -/
theorem corollary_3_3_uniform {s : ℝ} {Bn : ℕ} {C0 q0 C2 C3 : ℝ} {Q : ℝ → ℝ}
    (hs : 1 < s) (hBn : 1 ≤ Bn) (hC0 : 1 ≤ C0) (hq0 : 0 ≤ q0) (hC2 : 0 ≤ C2)
    (hQ : SlowGrowth Q) :
    (∀ᶠ r in 𝓝[>] (0:ℝ),
      (famParams s 3 Bn C0 q0 C2 C3 ((1 - 1 / s) / 4) ((1 - 1 / s) / 4) Q r).Admissible) ∧
    Tendsto (fun r =>
      (famParams s 3 Bn C0 q0 C2 C3 ((1 - 1 / s) / 4) ((1 - 1 / s) / 4) Q r).measBound)
      (𝓝[>] 0) (𝓝 0) ∧
    Tendsto (fun r =>
      (famParams s 3 Bn C0 q0 C2 C3 ((1 - 1 / s) / 4) ((1 - 1 / s) / 4) Q r).curvBound
        / r ^ ((1 - 1 / s) / 4)) (𝓝[>] 0) (𝓝 0) := by
  obtain ⟨ha, -, hδ, -, h1, -, -, -, -, -⟩ := uniform_choice hs
  have h2 : (1 - 1 / s) / 4 < (((3 + 1 : ℕ) : ℝ) - 2) * ((1 - 1 / s) / 4) := by
    push_cast; linarith
  exact corollary_3_3 hs (by norm_num) hBn hC0 hq0 hC2 ha.le hδ hδ h1 h2 hQ

/-- **Lemma 3.2 for a family of parameters.** If the parameters `p r` are admissible for small
`r` and the right side of (3.3) is `o(r^a)`, then for every `ε > 0` and all small `r`, every
valid datum `d` at scale `r` has a measurable set `Z ⊆ P_g` with the measure bound (3.2) and
`|D| ≤ ε r^a` on `P_g \ Z`. The threshold for `r` does not depend on the datum. -/
theorem lemma_3_2_family (p : ℝ → Params) {a : ℝ}
    (hadm : ∀ᶠ r in 𝓝[>] (0:ℝ), (p r).Admissible)
    (hcurv : Tendsto (fun r => (p r).curvBound / r ^ a) (𝓝[>] 0) (𝓝 0)) :
    ∀ ε : ℝ, 0 < ε → ∀ᶠ r in 𝓝[>] (0:ℝ), ∀ d : HolonomyDatum (p r), d.Valid →
      ∃ Z : Set d.Ω, Z ⊆ d.Pg ∧ MeasurableSet Z ∧
        d.ν Z ≤ ENNReal.ofReal (p r).measBound ∧
        ∀ ω ∈ d.Pg \ Z, ∀ i j, |d.D ω i j| ≤ ε * r ^ a := by
  intro ε hε
  filter_upwards [hadm, hcurv.eventually (Iio_mem_nhds hε), self_mem_nhdsWithin]
    with r h1 h2 hr d hd
  have hr' : (0:ℝ) < r := hr
  obtain ⟨Z, hZ1, hZ2, hZ3, hZ4⟩ := lemma_3_2 (p r) h1 d hd
  refine ⟨Z, hZ1, hZ2, hZ3, fun ω hω i j => (hZ4 ω hω i j).trans ?_⟩
  have h3 : (p r).curvBound / r ^ a < ε := h2
  rw [div_lt_iff₀ (Real.rpow_pos_of_pos hr' a)] at h3
  exact h3.le

/-- **Corollary 3.3, combined with Lemma 3.2, uniform choice.** Fix `s > 1`, `B, C0 ≥ 1`,
`q0, C2 ≥ 0`, `C3`, and a slowly growing `Q`. Put `ω = 1 - 1/s` and
`p r = famParams s 3 Bn C0 q0 C2 C3 (ω/4) (ω/4) Q r` (`N = 4`, `l = r^(ω/4)`,
`R = r^(-1/s-ω/4)`). Then the right side of (3.2) tends to zero as `r → 0+`, and for every
`ε > 0` and all small `r`, every valid datum at scale `r` has a measurable `Z ⊆ P_g` with
`ν(Z) ≤` (3.2) and `|D| ≤ ε r^(ω/4)` on `P_g \ Z`. The threshold for `r` depends on
`s, B, C0, q0, C2, C3, Q, ε` and not on the datum. -/
theorem corollary_3_3_combined {s : ℝ} {Bn : ℕ} {C0 q0 C2 C3 : ℝ} {Q : ℝ → ℝ}
    (hs : 1 < s) (hBn : 1 ≤ Bn) (hC0 : 1 ≤ C0) (hq0 : 0 ≤ q0) (hC2 : 0 ≤ C2)
    (hQ : SlowGrowth Q) :
    Tendsto (fun r =>
      (famParams s 3 Bn C0 q0 C2 C3 ((1 - 1 / s) / 4) ((1 - 1 / s) / 4) Q r).measBound)
      (𝓝[>] 0) (𝓝 0) ∧
    ∀ ε : ℝ, 0 < ε → ∀ᶠ r in 𝓝[>] (0:ℝ),
      ∀ d : HolonomyDatum
        (famParams s 3 Bn C0 q0 C2 C3 ((1 - 1 / s) / 4) ((1 - 1 / s) / 4) Q r), d.Valid →
      ∃ Z : Set d.Ω, Z ⊆ d.Pg ∧ MeasurableSet Z ∧
        d.ν Z ≤ ENNReal.ofReal
          (famParams s 3 Bn C0 q0 C2 C3 ((1 - 1 / s) / 4) ((1 - 1 / s) / 4) Q r).measBound ∧
        ∀ ω ∈ d.Pg \ Z, ∀ i j, |d.D ω i j| ≤ ε * r ^ ((1 - 1 / s) / 4) := by
  obtain ⟨h1, h2, h3⟩ := corollary_3_3_uniform (C3 := C3) hs hBn hC0 hq0 hC2 hQ
  exact ⟨h2, lemma_3_2_family _ h1 h3⟩

/-- **Corollary 3.3 for geometric data.** The statement of `corollary_3_3_combined` for a
`GeomDatum` with `GeomValid`. Here `D` is the curvature of the frame connection
(`GeomDatum.D_eq_riemann`: the formula `DcompFrame` built from `christoffel` and `riemann`),
and the holonomy is the product of the edge transports. -/
theorem corollary_3_3_combined_geom {s : ℝ} {Bn : ℕ} {C0 q0 C2 C3 : ℝ} {Q : ℝ → ℝ}
    (hs : 1 < s) (hBn : 1 ≤ Bn) (hC0 : 1 ≤ C0) (hq0 : 0 ≤ q0) (hC2 : 0 ≤ C2)
    (hQ : SlowGrowth Q) :
    Tendsto (fun r =>
      (famParams s 3 Bn C0 q0 C2 C3 ((1 - 1 / s) / 4) ((1 - 1 / s) / 4) Q r).measBound)
      (𝓝[>] 0) (𝓝 0) ∧
    ∀ ε : ℝ, 0 < ε → ∀ᶠ r in 𝓝[>] (0:ℝ),
      ∀ d : GeomDatum
        (famParams s 3 Bn C0 q0 C2 C3 ((1 - 1 / s) / 4) ((1 - 1 / s) / 4) Q r), d.GeomValid →
      ∃ Z : Set d.Ω, Z ⊆ d.Pg ∧ MeasurableSet Z ∧
        d.ν Z ≤ ENNReal.ofReal
          (famParams s 3 Bn C0 q0 C2 C3 ((1 - 1 / s) / 4) ((1 - 1 / s) / 4) Q r).measBound ∧
        ∀ ω ∈ d.Pg \ Z, ∀ i j, |d.D ω i j| ≤ ε * r ^ ((1 - 1 / s) / 4) := by
  obtain ⟨h1, h2, -⟩ := corollary_3_3_uniform (C3 := C3) hs hBn hC0 hq0 hC2 hQ
  obtain ⟨-, h⟩ := corollary_3_3_combined (C3 := C3) hs hBn hC0 hq0 hC2 hQ
  refine ⟨h2, fun ε hε => ?_⟩
  filter_upwards [h ε hε, h1] with r hr hadm d hd
  exact hr d.toHolonomyDatum (GeomDatum.valid hadm hd)

end KerrW1s

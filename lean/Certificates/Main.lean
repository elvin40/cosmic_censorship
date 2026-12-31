import Certificates.Existence
import Certificates.Target

/-! # Main theorems on solutions

The only hypotheses are that the data are `C¹` and that the amplitude is small, with explicit bounds.
`L` is any Lipschitz constant of the data on `[0,1]`. -/

open MeasureTheory Set Filter Topology intervalIntegral

namespace Certificates

/-- Data `L`-Lipschitz on `[0,1]`: the amplitudes `|s| < 1/(400000 (L+1))` are covered. -/
noncomputable def eps (L : ℝ) : ℝ := 1 / (400000 * (L + 1))

variable {h : ℝ → ℝ} {L : ℝ}

theorem eps_eq (L : ℝ) : eps L = sEx Unit L := by
  unfold eps sEx; rw [Fintype.card_unit]; congr 1; push_cast; ring

/-- **Existence and uniqueness for small data.** Let `h` be `C¹` with Lipschitz constant `L` on `[0,1]`, and
`|s| < 1/(400000 (L+1))`. Then a regular solution with data `s·h` exists on the whole triangle, and every
regular solution with these data has the same `K` and `h`. -/
theorem solution_exists_unique (hh : ContDiff ℝ 1 h) (D : Data h L) {s : ℝ} (hs : |s| < eps L) :
    ∃ K H hv r th, BondiSolution (fun v => s * h v) K H hv r th ∧
      ∀ K' H' hv' r' th', BondiSolution (fun v => s * h v) K' H' hv' r' th' →
        ∀ y v, 0 ≤ y → y ≤ v → v ≤ 1 → K' y v = K y v ∧ H' y v = H y v := by
  rw [eps_eq] at hs
  obtain ⟨K, H, hv, S⟩ := system_exists (h := fun _ : Unit => h) (fun _ => hh) (fun _ => D) D.L_nonneg hs
  have S1 : BondiSystem (fun _ : Unit => fun v => s * h v) K (fun _ => H ()) (fun _ => hv ()) := S
  refine ⟨K, H (), hv (), _, _, S1.solution, fun K' H' hv' r' th' S' y v h0 hyv h1 => ?_⟩
  have := system_unique (h := fun _ : Unit => h) (fun _ => D) D.L_nonneg hs S'.system S (y, v) ⟨h0, hyv, h1⟩
  exact ⟨this.1, this.2 ()⟩

/-- **Fourth-order positivity.** Let `h` be `C¹`. For `|s| < 1/(400000 (L+1))` the solutions with data
`s·h` exist, and `1 − e^{−K(1,1)} = s² K₂ + s⁴ W + O(s⁶)` with `W ≥ (3/20) K₂²`. -/
theorem positivity (hh : ContDiff ℝ 1 h) (D : Data h L) :
    ∃ K H hv r th : ℝ → ℝ → ℝ → ℝ,
      (∀ s, |s| < eps L → BondiSolution (fun v => s * h v) (K s) (H s) (hv s) (r s) (th s)) ∧
      ∃ W, 3 / 20 * K2data h ^ 2 ≤ W ∧
        (fun s => 1 - Real.exp (-K s 1 1) - (s ^ 2 * K2data h + s ^ 4 * W)) =O[𝓝 0] fun s => s ^ 6 := by
  have e0 : 0 < eps L := by have := D.L_nonneg; unfold eps; positivity
  have ex : ∀ s, ∃ q : (ℝ → ℝ → ℝ) × (ℝ → ℝ → ℝ) × (ℝ → ℝ → ℝ) × (ℝ → ℝ → ℝ) × (ℝ → ℝ → ℝ),
      |s| < eps L → BondiSolution (fun v => s * h v) q.1 q.2.1 q.2.2.1 q.2.2.2.1 q.2.2.2.2 := fun s => by
    by_cases hs : |s| < eps L
    · obtain ⟨K, H, hv, r, th, S, -⟩ := solution_exists_unique hh D hs
      exact ⟨(K, H, hv, r, th), fun _ => S⟩
    · exact ⟨default, fun h => absurd h hs⟩
  choose q hq using ex
  exact ⟨fun s => (q s).1, fun s => (q s).2.1, fun s => (q s).2.2.1, fun s => (q s).2.2.2.1,
    fun s => (q s).2.2.2.2, hq, fourth_order_positivity hh e0 hq⟩

/-- **Inequality form.** For small nonzero amplitudes the blueshift exceeds the quadratic law. -/
theorem above_quadratic (hh : ContDiff ℝ 1 h) (hK : 0 < K2data h) {K H hv r th : ℝ → ℝ → ℝ → ℝ} {ε : ℝ}
    (hε : 0 < ε) (sol : ∀ s, |s| < ε → BondiSolution (fun v => s * h v) (K s) (H s) (hv s) (r s) (th s)) :
    ∃ δ > 0, ∀ s, 0 < |s| → |s| < δ →
      s ^ 2 * K2data h + 1 / 10 * (s ^ 2 * K2data h) ^ 2 < 1 - Real.exp (-K s 1 1) := by
  obtain ⟨W, hW, hO⟩ := fourth_order_positivity hh hε sol
  obtain ⟨c, hc⟩ := hO.bound
  obtain ⟨δ, d0, hδ⟩ := Metric.eventually_nhds_iff.1 hc
  set k := K2data h
  set m := min δ (min 1 (k ^ 2 / (20 * (|c| + 1)))) with hm
  have m0 : 0 < m := by positivity
  refine ⟨m, m0, fun s s0 hs => ?_⟩
  have a1 := hδ (show dist s 0 < δ by rw [Real.dist_eq, sub_zero]; exact hs.trans_le (min_le_left _ _))
  have a2 : |s| ≤ 1 := (hs.trans_le ((min_le_right _ _).trans (min_le_left _ _))).le
  have a3 : |s| < k ^ 2 / (20 * (|c| + 1)) := hs.trans_le ((min_le_right _ _).trans (min_le_right _ _))
  rw [Real.norm_eq_abs, norm_pow, Real.norm_eq_abs] at a1
  have s4 : 0 < s ^ 4 := by have := pow_pos s0 4; rwa [← abs_pow, abs_of_nonneg (by positivity)] at this
  have e4 : |s| ^ 4 = s ^ 4 := by rw [← abs_pow, abs_of_pos s4]
  have b : c * |s| ^ 6 < 1 / 20 * k ^ 2 * s ^ 4 := by
    rw [lt_div_iff₀ (by positivity)] at a3
    have q1 : |c| * |s| < 1 / 20 * k ^ 2 := by nlinarith [abs_nonneg c]
    calc c * |s| ^ 6 ≤ |c| * |s| ^ 6 := by gcongr; exact le_abs_self c
      _ = |c| * |s| * |s| * |s| ^ 4 := by ring
      _ ≤ |c| * |s| * 1 * |s| ^ 4 := by gcongr
      _ < 1 / 20 * k ^ 2 * s ^ 4 := by rw [mul_one, e4]; gcongr
  have a4 := (abs_le.1 a1).1
  have w : 3 / 20 * k ^ 2 * s ^ 4 ≤ s ^ 4 * W := by nlinarith
  nlinarith

/-! ## Two fields -/

theorem scale_mean (f : ℝ → ℝ) (c u w : ℝ) : mean (fun v => c * f v) u w = c * mean f u w := by
  unfold mean; rw [intervalIntegral.integral_const_mul, mul_div_assoc]

theorem scale_sq (f : ℝ → ℝ) (c u w a : ℝ) :
    ∫ t in u..w, (c * f t - c * a) ^ 2 = c ^ 2 * ∫ t in u..w, (f t - a) ^ 2 := by
  rw [← intervalIntegral.integral_const_mul]; congr 1; ext t; ring

theorem scale_P₀ (f : ℝ → ℝ) (c u : ℝ) : P₀ (fun v => c * f v) u = c ^ 2 * P₀ f u := by
  unfold P₀; simp only [scale_mean]; exact scale_sq f c u 1 _

theorem scale_K2 (f : ℝ → ℝ) (c : ℝ) : K2data (fun v => c * f v) = c ^ 2 * K2data f := by
  unfold K2data; rw [← MeasureTheory.integral_const_mul]
  congr 1; ext u; rw [scale_P₀]; ring

theorem scale_q (f : ℝ → ℝ) (c u w : ℝ) : q (fun v => c * f v) u w = c ^ 2 * q f u w := by
  unfold q; simp only [scale_mean]; rw [scale_sq, mul_div_assoc]

theorem scale_K4P (f g : ℝ → ℝ) (a b : ℝ) :
    K4P (fun v => a * f v) (fun v => b * g v) = a ^ 2 * b ^ 2 * K4P f g := by
  have e1 : ∀ y w, k₂ (fun v => a * f v) y w = a ^ 2 * k₂ f y w := fun y w => by
    unfold k₂; simp only [scale_q, intervalIntegral.integral_const_mul]
  have e2 : ∀ y w, h3P (fun v => a * f v) (fun v => b * g v) y w = a ^ 2 * b * h3P f g y w := fun y w => by
    unfold h3P; rw [← intervalIntegral.integral_const_mul]
    congr 1; ext u; rw [scale_q, scale_mean]; ring
  have e3 : ∀ y z, ∫ z' in y..z, (a * f z' - a * mean f y z') ^ 2 / (z' - y)
      = a ^ 2 * ∫ z' in y..z, (f z' - mean f y z') ^ 2 / (z' - y) := fun y z => by
    rw [← intervalIntegral.integral_const_mul]; congr 1; ext t; ring
  unfold K4P
  rw [← MeasureTheory.integral_const_mul]
  congr 1; ext y
  unfold kP
  simp only [e1, e2, scale_P₀, scale_mean, e3]
  have i1 : ∫ z in y..1, a ^ 2 * k₂ f y z = a ^ 2 * ∫ z in y..1, k₂ f y z :=
    intervalIntegral.integral_const_mul _ _
  have i2 : ∫ z in y..1, (2 * (b * g z - b * mean g y 1) * (a ^ 2 * b * h3P f g y z)
      - (b * g z - b * mean g y 1) ^ 2 * (a ^ 2 * k₂ f y z))
      = a ^ 2 * b ^ 2 * ∫ z in y..1, (2 * (g z - mean g y 1) * h3P f g y z - (g z - mean g y 1) ^ 2 * k₂ f y z) := by
    rw [← intervalIntegral.integral_const_mul]; congr 1; ext t; ring
  have i3 : ∫ z in y..1, (b * g z - b * mean g y z) ^ 2 * (a ^ 2 * ∫ z' in y..z, (f z' - mean f y z') ^ 2 / (z' - y))
      = a ^ 2 * b ^ 2 * ∫ z in y..1, (g z - mean g y z) ^ 2 * ∫ z' in y..z, (f z' - mean f y z') ^ 2 / (z' - y) := by
    rw [← intervalIntegral.integral_const_mul]; congr 1; ext t; ring
  rw [i1, i2, i3]; ring

/-- The data `(αf, βg)`. -/
def pair (f g : ℝ → ℝ) (α β : ℝ) : Fin 2 → ℝ → ℝ := ![fun v => α * f v, fun v => β * g v]

variable {f g : ℝ → ℝ}

theorem pair_c1 (hf : ContDiff ℝ 1 f) (hg : ContDiff ℝ 1 g) (α β : ℝ) : ∀ i, ContDiff ℝ 1 (pair f g α β i) := by
  intro i; fin_cases i
  · exact contDiff_const.mul hf
  · exact contDiff_const.mul hg

theorem pair_data (Df : Data f L) (Dg : Data g L) (α β : ℝ) :
    ∀ i, Data (pair f g α β i) ((|α| + |β|) * L) := by
  have hL := Df.L_nonneg
  have key : ∀ {f : ℝ → ℝ} {c : ℝ}, Data f L → |c| ≤ |α| + |β| → Data (fun v => c * f v) ((|α| + |β|) * L) :=
    fun {f c} D hc => ⟨continuous_const.mul D.cont, fun s hs t ht => by
      rw [← mul_sub, abs_mul, mul_assoc]; have := D.lip s hs t ht; gcongr⟩
  intro i; fin_cases i
  · exact key Df (by linarith [abs_nonneg β])
  · exact key Dg (by linarith [abs_nonneg α])

/-- The fourth-order coefficient of `K` for two fields. -/
theorem pair_K4 (Df : Data f L) (Dg : Data g L) (α β : ℝ) :
    (∑ i, K2data (pair f g α β i)) = α ^ 2 * K2data f + β ^ 2 * K2data g ∧
    (∑ i, ∑ j, K4P (pair f g α β i) (pair f g α β j)) = α ^ 4 * (W₄ (toG f) + K2data f ^ 2 / 2)
      + α ^ 2 * β ^ 2 * (TwoField.E₁ (toG f) (toG g) + K2data f * K2data g)
      + β ^ 4 * (W₄ (toG g) + K2data g ^ 2 / 2) := by
  have r1 := reduction Df
  have r2 := reduction Dg
  have r3 := reduction₂ Df Dg
  constructor
  · simp only [Fin.sum_univ_two, pair, Matrix.cons_val_zero, Matrix.cons_val_one, scale_K2]
  · simp only [Fin.sum_univ_two, pair, Matrix.cons_val_zero, Matrix.cons_val_one, scale_K4P]
    simp only [K4P_self]
    rw [← r1, ← r2, ← r3]; ring

/-- **Two fields.** For `C¹` data `s·(αf, βg)` of two independent fields and small `s` a solution exists,
and `1 − e^{−K(1,1)} = s² (α²K₂(f) + β²K₂(g)) + s⁴ (α⁴ W₄(f) + α²β² E₁(f,g) + β⁴ W₄(g)) + O(s⁶)`,
with `E₁(f,g) ≥ (1/30) K₂(f) K₂(g)`. So `E₁` is the coefficient of `α²β²`. -/
theorem two_fields (hf : ContDiff ℝ 1 f) (hg : ContDiff ℝ 1 g) (Df : Data f L) (Dg : Data g L) (α β : ℝ) :
    ∃ (K : ℝ → ℝ → ℝ → ℝ) (H hv : ℝ → Fin 2 → ℝ → ℝ → ℝ),
      (∀ s, |s| < sEx (Fin 2) ((|α| + |β|) * L) →
        BondiSystem (fun i v => s * pair f g α β i v) (K s) (H s) (hv s)) ∧
      (fun s => 1 - Real.exp (-K s 1 1) - (s ^ 2 * (α ^ 2 * K2data f + β ^ 2 * K2data g)
        + s ^ 4 * (α ^ 4 * W₄ (toG f) + α ^ 2 * β ^ 2 * TwoField.E₁ (toG f) (toG g) + β ^ 4 * W₄ (toG g))))
          =O[𝓝 0] (fun s => s ^ 6) ∧
      1 / 30 * (K2data f * K2data g) ≤ TwoField.E₁ (toG f) (toG g) := by
  have D := pair_data Df Dg α β
  have hL : 0 ≤ (|α| + |β|) * L := by have := Df.L_nonneg; positivity
  have e0 : 0 < sEx (Fin 2) ((|α| + |β|) * L) := by unfold sEx; positivity
  have ex : ∀ s, ∃ q : (ℝ → ℝ → ℝ) × (Fin 2 → ℝ → ℝ → ℝ) × (Fin 2 → ℝ → ℝ → ℝ),
      |s| < sEx (Fin 2) ((|α| + |β|) * L) → BondiSystem (fun i v => s * pair f g α β i v) q.1 q.2.1 q.2.2 :=
    fun s => by
      by_cases hs : |s| < sEx (Fin 2) ((|α| + |β|) * L)
      · obtain ⟨K, H, hv, S⟩ := system_exists (pair_c1 hf hg α β) D hL hs
        exact ⟨(K, H, hv), fun _ => S⟩
      · exact ⟨default, fun h => absurd h hs⟩
  choose q hq using ex
  refine ⟨fun s => (q s).1, fun s => (q s).2.1, fun s => (q s).2.2, hq, ?_, ?_⟩
  · have := exp_step (expansion_system hL D e0 hq)
    obtain ⟨p2, p4⟩ := pair_K4 Df Dg α β
    rw [p2, p4] at this
    refine this.congr_left fun s => by ring
  · rw [K2data_eq Df, K2data_eq Dg]
    exact TwoField.theorem_C Df.admissible Dg.admissible

#print axioms solution_exists_unique
#print axioms positivity
#print axioms above_quadratic
#print axioms two_fields

end Certificates

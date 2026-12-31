/- Examples: non-vacuity, a gap in Lemma 1 of SHARP2.md, and sharpness (NOLIMIT.md 4.6). -/
import Countable.Echoing

open Filter Set Real
open scoped Topology

namespace Countable1

/-! ### The hypotheses of Theorem 1 can hold -/

/-- A non-monotone echoing profile with `ρ = 1/2`, `β = 1`. -/
noncomputable def prof (η : ℝ) : ℝ := -log η + 2 * sin (2 * π * log η / log 2)

theorem hypotheses_nonvacuous :
    Line {1} (fun _ => 1) (fun y _ => prof (1 - y)) ∧
      Echoing {1} (fun _ => 1) (fun y _ => prof (1 - y)) (1 / 2) 1 (fun _ => prof) := by
  have h2 : log 2 ≠ 0 := (log_pos one_lt_two).ne'
  refine ⟨⟨by simp, by simp, fun _ _ B => ?_, ?_⟩, ⟨fun _ _ => ?_, ?_, ?_, ?_⟩⟩
  · set η := min (1 / 2 : ℝ) (exp (-(B + 3))) with hη
    have hη0 : 0 < η := lt_min (by norm_num) (exp_pos _)
    have : log η ≤ -(B + 3) := by
      have := log_le_log hη0 (min_le_right _ _ : η ≤ exp (-(B + 3)))
      rwa [log_exp] at this
    refine ⟨1 - η, by linarith [min_le_left (1 / 2 : ℝ) (exp (-(B + 3)))], by linarith, ?_⟩
    simp only [sub_sub_cancel, prof]
    linarith [neg_one_le_sin (2 * π * log η / log 2)]
  · rintro s rfl s' rfl h; exact absurd h (lt_irrefl _)
  · refine ContinuousOn.add ?_ (continuousOn_const.mul (continuous_sin.comp_continuousOn ?_))
    · exact (continuousOn_log.mono fun x hx => by simpa using (mem_Ioi.1 hx).ne').neg
    · exact (continuousOn_const.mul (continuousOn_log.mono
        fun x hx => by simpa using (mem_Ioi.1 hx).ne')).div_const _
  · intro _ _ η hη
    have e : log (1 / 2 * η) = log η - log 2 := by
      rw [one_div, log_mul (by norm_num) hη.ne', log_inv]; ring
    simp only [prof, e, one_div_one_div, one_mul]
    rw [show 2 * π * (log η - log 2) / log 2 = 2 * π * log η / log 2 - 2 * π by field_simp,
      sin_sub_two_pi]
    ring
  · intro _ _
    refine ⟨1, 2 ^ (1 / 4 : ℝ), one_pos, one_lt_rpow one_lt_two (by norm_num), ?_⟩
    have e : 2 * π * ((1 / 4) * log 2) / log 2 = π / 2 := by field_simp; ring
    simp only [prof, log_one, mul_zero, zero_div, sin_zero, neg_zero, add_zero,
      log_rpow two_pos, e, sin_pi_div_two]
    have := log_two_lt_d9
    linarith
  · intro _ _
    simp

/-! ### (X) and (E_c) do not give right continuity of `v_*` -/

/-- SHARP2.md Lemma 1 claims right continuity under (X), (E_c). It needs one more input. -/
theorem not_right_continuous :
    ∃ (V : ℝ → ℝ) (K : ℝ → ℝ → ℝ), Line (Ioi 0) V K ∧ ¬ ContinuousWithinAt V (Ioi 1) 1 := by
  set V : ℝ → ℝ := fun s => if s ≤ 1 then 1 / s else 1 / (2 * s) with hV
  have Vpos : ∀ s, 0 < s → 0 < V s := by
    intro s hs; simp only [hV]; split <;> positivity
  have q1 : ∀ s y, 0 < s → 0 ≤ y → y < V s → 0 < 1 - (y / V s) ^ 2 := by
    intro s y hs hy0 hy
    have : y / V s < 1 := (div_lt_one (Vpos s hs)).2 hy
    have : 0 ≤ y / V s := div_nonneg hy0 (Vpos s hs).le
    nlinarith
  refine ⟨V, fun y s => -log (1 - (y / V s) ^ 2), ⟨fun s hs => hs, Vpos, ?_, ?_⟩, ?_⟩
  · intro s hs B
    set d : ℝ := min (1 / 2) (exp (-(B + 1))) with hd
    have hd0 : 0 < d := lt_min (by norm_num) (exp_pos _)
    have hd1 : d ≤ 1 / 2 := min_le_left _ _
    have hV0 := Vpos s hs
    have hy : V s * (1 - d) < V s := by nlinarith
    have hy0 : 0 ≤ V s * (1 - d) := mul_nonneg hV0.le (by linarith)
    refine ⟨_, hy0, hy, ?_⟩
    have hq := q1 s _ hs hy0 hy
    rw [mul_div_cancel_left₀ _ hV0.ne'] at hq ⊢
    have h2 : 1 - (1 - d) ^ 2 ≤ 2 * d := by nlinarith
    have h3 := log_le_log hq h2
    have h4 : log d ≤ -(B + 1) := by
      have := log_le_log hd0 (min_le_right _ _ : d ≤ exp (-(B + 1)))
      rwa [log_exp] at this
    rw [log_mul two_ne_zero hd0.ne'] at h3
    linarith [log_two_lt_d9]
  · intro s hs s' hs' hlt y hy0 hy hy'
    replace hs : 0 < s := hs
    replace hs' : 0 < s' := hs'
    rw [neg_neg, neg_neg, exp_log (q1 s y hs hy0 hy), exp_log (q1 s' y hs' hy0 hy'),
      sub_sub_cancel, sub_sub_cancel]
    have key : ∀ t, 0 < t → (y / V t) ^ 2 / t ^ 2 = if t ≤ 1 then y ^ 2 else 4 * y ^ 2 := by
      intro t ht
      simp only [hV]; split <;> field_simp
      ring
    rw [key s hs, key s' hs']
    split <;> split <;> nlinarith [sq_nonneg y]
  · intro hc
    have h1 : Tendsto V (𝓝[>] 1) (𝓝 (1 / 2)) := by
      have : Tendsto (fun s : ℝ => 1 / (2 * s)) (𝓝[>] 1) (𝓝 (1 / (2 * 1))) :=
        tendsto_nhdsWithin_of_tendsto_nhds
          (tendsto_const_nhds.div (tendsto_id.const_mul _) (by norm_num))
      rw [mul_one] at this
      refine this.congr' (eventually_mem_nhdsWithin.mono fun s (hs : 1 < s) => ?_)
      simp [hV, not_le.2 hs]
    have := tendsto_nhds_unique hc.tendsto h1
    simp [hV] at this

/-! ### Sharpness: order, gap, and non-monotone blueshift allow an interval of amplitudes -/

/-- Phase at the node `η = 2^j`. It depends on the ray `y`, not on `η`. -/
noncomputable def node (y : ℝ) (j : ℤ) : ℝ := sin (2 * π * (200 * y / 2 ^ j))

/-- Linear interpolation of the node values on the dyadic block `[2^j, 2^(j+1)]`. -/
noncomputable def piece (y : ℝ) (j : ℤ) (η : ℝ) : ℝ :=
  η * (node y j + (node y (j + 1) - node y j) * (η / 2 ^ j - 1))

/-- `L(η, y) = η (1 + w/20)`; `piece` is `η w`. -/
noncomputable def L (η y : ℝ) : ℝ := η + piece y (Int.log 2 η) η / 20

lemma node_le (y j) : |node y j| ≤ 1 := abs_sin_le_one _

lemma piece_next (y : ℝ) (j : ℤ) : piece y j (2 ^ (j + 1)) = piece y (j + 1) (2 ^ (j + 1)) := by
  have h : (2 : ℝ) ^ j ≠ 0 := zpow_ne_zero _ two_ne_zero
  have h' : (2 : ℝ) ^ (j + 1) ≠ 0 := zpow_ne_zero _ two_ne_zero
  have e : (2 : ℝ) ^ (j + 1) / 2 ^ j = 2 := by rw [zpow_add_one₀ two_ne_zero]; field_simp
  simp only [piece, e, div_self h']
  ring

lemma piece_lip (y : ℝ) (j : ℤ) {a b : ℝ} (ha : (2 : ℝ) ^ j ≤ a) (hab : a ≤ b)
    (hb : b ≤ 2 ^ (j + 1)) : |piece y j b - piece y j a| ≤ 5 * (b - a) := by
  have h : (0 : ℝ) < 2 ^ j := zpow_pos two_pos _
  rw [zpow_add_one₀ two_ne_zero] at hb
  set u := a / 2 ^ j with hu
  set v := b / 2 ^ j with hv
  have hu1 : 1 ≤ u := (one_le_div h).2 ha
  have huv : u ≤ v := div_le_div_of_nonneg_right hab h.le
  have hv2 : v ≤ 2 := (div_le_iff₀ h).2 (by linarith)
  set p := node y j
  set r := node y (j + 1)
  have e : piece y j b - piece y j a = (b - a) * (p + (r - p) * (u + v - 1)) := by
    have ea : a = u * 2 ^ j := by rw [hu]; field_simp
    have eb : b = v * 2 ^ j := by rw [hv]; field_simp
    simp only [piece, ← hu, ← hv, p, r]
    rw [ea, eb]; ring
  have hp := abs_le.1 (node_le y j)
  have hr := abs_le.1 (node_le y (j + 1))
  have : |p + (r - p) * (u + v - 1)| ≤ 5 := by
    have h1 : |(r - p) * (u + v - 1)| ≤ 2 * 3 := by
      rw [abs_mul]
      refine mul_le_mul ?_ ?_ (abs_nonneg _) two_pos.le
      · rw [abs_le]; constructor <;> linarith [hp.1, hp.2, hr.1, hr.2]
      · rw [abs_le]; constructor <;> linarith
    -- sharper: the value is a combination with weights `2 - u - v` and `u + v - 1`
    rw [show p + (r - p) * (u + v - 1) = p * (2 - (u + v)) + r * (u + v - 1) by ring]
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_mul]
    have w1 : |2 - (u + v)| ≤ 2 := by rw [abs_le]; constructor <;> linarith
    have w2 : |u + v - 1| ≤ 3 := by rw [abs_le]; constructor <;> linarith
    have := mul_le_mul (node_le y j) w1 (abs_nonneg _) zero_le_one
    have := mul_le_mul (node_le y (j + 1)) w2 (abs_nonneg _) zero_le_one
    linarith
  rw [e, abs_mul, abs_of_nonneg (by linarith : 0 ≤ b - a), mul_comm]
  exact mul_le_mul_of_nonneg_right this (by linarith)

lemma block (η : ℝ) (h : 0 < η) :
    (2 : ℝ) ^ Int.log 2 η ≤ η ∧ η < 2 ^ (Int.log 2 η + 1) := by
  have h1 := Int.zpow_log_le_self (b := 2) one_lt_two h
  have h2 := Int.lt_zpow_succ_log_self (b := 2) one_lt_two η
  exact ⟨by simpa using h1, by simpa using h2⟩

/-- `η w(η, y)` is Lipschitz in `η` on `(0, ∞)`, uniformly in `y`. -/
lemma lip (y : ℝ) {a b : ℝ} (ha : 0 < a) (hab : a ≤ b) :
    |piece y (Int.log 2 b) b - piece y (Int.log 2 a) a| ≤ 5 * (b - a) := by
  have hb : 0 < b := ha.trans_le hab
  have key : ∀ n : ℕ, ∀ a, 0 < a → a ≤ b → Int.log 2 b = Int.log 2 a + n →
      |piece y (Int.log 2 b) b - piece y (Int.log 2 a) a| ≤ 5 * (b - a) := by
    intro n
    induction n with
    | zero =>
      intro a ha hab e
      rw [Nat.cast_zero, add_zero] at e
      have A := block a ha
      have B := block b hb
      rw [e] at B ⊢
      exact piece_lip y _ A.1 hab B.2.le
    | succ n ih =>
      intro a ha hab e
      have A := block a ha
      set j := Int.log 2 a with hj
      set m : ℝ := 2 ^ (j + 1) with hm
      have hm0 : 0 < m := zpow_pos two_pos _
      have hlm : Int.log 2 m = j + 1 := Int.log_zpow (R := ℝ) one_lt_two (j + 1)
      have hmb : m ≤ b :=
        (zpow_le_zpow_right₀ one_le_two (by omega : j + 1 ≤ Int.log 2 b)).trans (block b hb).1
      have h1 := piece_lip y j A.1 A.2.le le_rfl
      have h2 := ih m hm0 hmb (by rw [hlm, e]; push_cast; ring)
      rw [hlm, ← piece_next, ← hm] at h2
      have := abs_sub_le (piece y (Int.log 2 b) b) (piece y j m) (piece y j a)
      linarith
  have hmono : Int.log 2 a ≤ Int.log 2 b := Int.log_mono_right ha hab
  exact key (Int.log 2 b - Int.log 2 a).toNat a ha hab (by omega)

lemma L_incr (y : ℝ) {a b : ℝ} (ha : 0 < a) (hab : a ≤ b) :
    3 / 4 * (b - a) ≤ L b y - L a y := by
  have := abs_le.1 (lip y ha hab)
  unfold L
  linarith [this.1]

lemma L_bounds (y : ℝ) {η : ℝ} (h : 0 < η) : 3 / 4 * η ≤ L η y ∧ L η y ≤ 5 / 4 * η := by
  have B := block η h
  have hj : (0 : ℝ) < 2 ^ Int.log 2 η := zpow_pos two_pos _
  have : |piece y (Int.log 2 η) η| ≤ 5 * η := by
    unfold piece
    set p := node y (Int.log 2 η)
    set r := node y (Int.log 2 η + 1)
    set u := η / 2 ^ Int.log 2 η with hu
    have hu1 : 1 ≤ u := (one_le_div hj).2 B.1
    have hu2 : u ≤ 2 := by
      have := B.2.le
      rw [zpow_add_one₀ two_ne_zero] at this
      exact (div_le_iff₀ hj).2 (by linarith)
    rw [abs_mul, abs_of_pos h, mul_comm 5]
    refine mul_le_mul_of_nonneg_left ?_ h.le
    rw [show p + (r - p) * (u - 1) = p * (2 - u) + r * (u - 1) by ring]
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_mul, abs_of_nonneg (by linarith : 0 ≤ 2 - u),
      abs_of_nonneg (by linarith : 0 ≤ u - 1)]
    have := mul_le_mul_of_nonneg_right (node_le y (Int.log 2 η)) (by linarith : 0 ≤ 2 - u)
    have := mul_le_mul_of_nonneg_right (node_le y (Int.log 2 η + 1)) (by linarith : 0 ≤ u - 1)
    linarith
  have := abs_le.1 this
  unfold L
  constructor <;> linarith [this.1, this.2]

/-- Labels `V(s) = 1/2 - 4 log s`, so `s |V'(s)| = 4`. -/
noncomputable def Vx (s : ℝ) : ℝ := 1 / 2 - 4 * log s

noncomputable def Kx (y s : ℝ) : ℝ := -log (L (Vx s - y) y)

lemma Vx_bounds {s : ℝ} (hs : s ∈ Icc (1 : ℝ) (11 / 10)) : 0 < Vx s ∧ Vx s ≤ 1 / 2 := by
  have h1 := log_nonneg hs.1
  have h2 := log_le_sub_one_of_pos (lt_of_lt_of_le one_pos hs.1)
  unfold Vx
  constructor <;> linarith [hs.2]

lemma exp_Kx {y s : ℝ} (hy : y < Vx s) : exp (-Kx y s) = L (Vx s - y) y := by
  have := (L_bounds y (sub_pos.2 hy)).1
  rw [Kx, neg_neg, exp_log (by linarith [sub_pos.2 hy])]

/-- **Sharpness.** (X) and (E_c) hold on a whole interval of amplitudes, with `K_c ≥ 0`. -/
theorem sharp_line : Line (Icc 1 (11 / 10)) Vx Kx := by
  refine ⟨fun s hs => lt_of_lt_of_le one_pos hs.1, fun s hs => (Vx_bounds hs).1, ?_, ?_⟩
  · intro s hs B
    have hV := (Vx_bounds hs).1
    set η := min (Vx s) (exp (-(B + 1))) with hη
    have hη0 : 0 < η := lt_min hV (exp_pos _)
    have hy : Vx s - η < Vx s := by linarith
    refine ⟨Vx s - η, by linarith [min_le_left (Vx s) (exp (-(B + 1)))], hy, ?_⟩
    have hL := L_bounds (Vx s - η) hη0
    have hlog := log_le_log (by linarith [hL.1]) hL.2
    rw [log_mul (by norm_num) hη0.ne'] at hlog
    have h54 : log (5 / 4) < 1 := by
      have := log_le_sub_one_of_pos (show (0 : ℝ) < 5 / 4 by norm_num); linarith
    have he : log η ≤ -(B + 1) := by
      have := log_le_log hη0 (min_le_right _ _ : η ≤ exp (-(B + 1)))
      rwa [log_exp] at this
    rw [Kx, sub_sub_cancel]
    linarith
  · intro s hs s' hs' hlt y hy0 hy hy'
    have h0 : 0 < s := lt_of_lt_of_le one_pos hs.1
    have h0' : 0 < s' := lt_of_lt_of_le one_pos hs'.1
    rw [exp_Kx hy, exp_Kx hy']
    set l := L (Vx s - y) y with hl
    set l' := L (Vx s' - y) y with hl'
    have hV : 4 * ((s' - s) / s') ≤ Vx s - Vx s' := by
      have h := log_le_sub_one_of_pos (div_pos h0 h0')
      rw [log_div h0.ne' h0'.ne'] at h
      have e : (s' - s) / s' = 1 - s / s' := by field_simp
      unfold Vx; rw [e]; linarith
    have hd0 : 0 ≤ (s' - s) / s' := div_nonneg (by linarith) h0'.le
    have hinc := L_incr y (sub_pos.2 hy') (by linarith : Vx s' - y ≤ Vx s - y)
    rw [← hl, ← hl'] at hinc
    have h3 : 3 * ((s' - s) / s') ≤ l - l' := by linarith
    have hl0 : 0 ≤ l := by
      have := (L_bounds y (sub_pos.2 hy)).1
      linarith [sub_pos.2 hy]
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    have h4 : (s' + s) * s' ≤ 3 * s ^ 2 := by
      have h5 : s' ≤ 11 / 10 * s := by linarith [hs.1, hs'.2]
      nlinarith [mul_le_mul_of_nonneg_left h5 h0'.le]
    have h6 : 3 * (s' - s) * s ^ 2 ≤ (l - l') * s ^ 2 * s' := by
      have := mul_le_mul_of_nonneg_right h3 (show 0 ≤ s ^ 2 * s' by positivity)
      have e : 3 * ((s' - s) / s') * (s ^ 2 * s') = 3 * (s' - s) * s ^ 2 := by field_simp
      rw [e] at this; linarith
    have h7 : (s' ^ 2 - s ^ 2) ≤ (l - l') * s ^ 2 := by
      have := mul_le_mul_of_nonneg_left h4 (show 0 ≤ s' - s by linarith)
      exact le_of_mul_le_mul_right (by nlinarith) h0'
    nlinarith [mul_nonneg hl0 (show 0 ≤ s' ^ 2 - s ^ 2 by nlinarith)]

theorem sharp_nonneg : ∀ s ∈ Icc (1 : ℝ) (11 / 10), ∀ y, 0 ≤ y → y < Vx s → 0 ≤ Kx y s := by
  intro s hs y hy0 hy
  have h := L_bounds y (sub_pos.2 hy)
  have := (Vx_bounds hs).2
  rw [Kx, neg_nonneg]
  exact log_nonpos (by linarith [h.1, sub_pos.2 hy]) (by linarith [h.2])

theorem sharp_uncountable : ¬ (Icc (1 : ℝ) (11 / 10)).Countable := fun h => by
  have := h.measure_zero MeasureTheory.volume
  rw [Real.volume_Icc, ENNReal.ofReal_eq_zero] at this
  norm_num at this

/-- **Non-monotone at every scale.** In each dyadic block below `V` the blueshift decreases
    between two rays `y₁ < y₂`. -/
theorem sharp_nonmonotone (s : ℝ) (j : ℤ) (_hj : (2 : ℝ) ^ (j + 1) ≤ Vx s) :
    ∃ y₁ y₂, Vx s - 2 ^ (j + 1) ≤ y₁ ∧ y₁ < y₂ ∧ y₂ < Vx s - 2 ^ j ∧ Kx y₂ s < Kx y₁ s := by
  set V := Vx s with hVdef
  set h : ℝ := 2 ^ j with hhdef
  have hh : 0 < h := zpow_pos two_pos _
  have e2 : (2 : ℝ) ^ (j + 1) = 2 * h := by rw [zpow_add_one₀ two_ne_zero, mul_comm]
  rw [e2] at ⊢
  set U : ℝ := 200 * V / (2 * h) with hU
  -- `t = η / 2^(j+1)`: phase 1/4 at `t₁`, phase -1/4 at `t₂ = t₁ + 1/400`
  set k : ℤ := ⌊U - 1 / 4 - 198⌋ with hk
  set X : ℝ := U - 1 / 4 - k with hX
  have hX1 : 198 ≤ X := by have := Int.floor_le (U - 1 / 4 - 198); rw [← hk] at this; linarith
  have hX2 : X < 199 := by
    have := Int.lt_floor_add_one (U - 1 / 4 - 198); rw [← hk] at this; linarith
  set η₁ : ℝ := 2 * h * (X / 200) with hη₁
  set η₂ : ℝ := 2 * h * ((X + 1 / 2) / 200) with hη₂
  have range : ∀ X', 198 ≤ X' → X' < 200 → h ≤ 2 * h * (X' / 200) ∧ 2 * h * (X' / 200) < 2 * h := by
    intro X' a b
    constructor <;> nlinarith
  have r1 := range X hX1 (by linarith)
  have r2 := range (X + 1 / 2) (by linarith) (by linarith)
  rw [← hη₁] at r1
  rw [← hη₂] at r2
  have h12 : η₁ < η₂ := by rw [hη₁, hη₂]; gcongr; linarith
  have hlog : ∀ η, h ≤ η → η < 2 * h → Int.log 2 η = j := by
    intro η a b
    have hη : 0 < η := hh.trans_le a
    have B := block η hη
    have l1 : j < Int.log 2 η + 1 := (zpow_lt_zpow_iff_right₀ one_lt_two).1 (a.trans_lt B.2)
    have l2 : Int.log 2 η < j + 1 :=
      (zpow_lt_zpow_iff_right₀ one_lt_two).1 (B.1.trans_lt (e2 ▸ b))
    omega
  have ph : ∀ X' : ℝ, 200 * (V - 2 * h * (X' / 200)) / (2 * h) = U - X' := by
    intro X'; rw [hU]; field_simp
  have n1 : node (V - η₁) (j + 1) = 1 := by
    rw [node, e2, hη₁, ph, show U - X = 1 / 4 + k by rw [hX]; ring,
      show 2 * π * (1 / 4 + (k : ℝ)) = π / 2 + k * (2 * π) by ring,
      sin_add_int_mul_two_pi, sin_pi_div_two]
  have n2 : node (V - η₂) (j + 1) = -1 := by
    rw [node, e2, hη₂, ph, show U - (X + 1 / 2) = -(1 / 4) + k by rw [hX]; ring,
      show 2 * π * (-(1 / 4) + (k : ℝ)) = -(π / 2) + k * (2 * π) by ring,
      sin_add_int_mul_two_pi, sin_neg, sin_pi_div_two]
  -- the weight of the other node is at most 1/50
  have val : ∀ X' : ℝ, 198 ≤ X' → X' < 200 → ∀ y,
      |piece y j (2 * h * (X' / 200)) - 2 * h * (X' / 200) * node y (j + 1)|
        ≤ 2 * h * (X' / 200) * (1 / 25) := by
    intro X' a b y
    have r := range X' a b
    set η := 2 * h * (X' / 200) with hη
    have hη0 : 0 < η := hh.trans_le r.1
    have eq : η / h = X' / 100 := by rw [hη]; field_simp; ring
    have : piece y j η - η * node y (j + 1) =
        η * ((node y (j + 1) - node y j) * (η / h - 2)) := by
      rw [piece, ← hhdef]; ring
    rw [this, abs_mul, abs_of_pos hη0, eq]
    refine mul_le_mul_of_nonneg_left ?_ hη0.le
    rw [abs_mul]
    have d : |node y (j + 1) - node y j| ≤ 2 := by
      have p := abs_le.1 (node_le y j)
      have q := abs_le.1 (node_le y (j + 1))
      rw [abs_le]; constructor <;> linarith [p.1, p.2, q.1, q.2]
    have w : |X' / 100 - 2| ≤ 1 / 50 := by rw [abs_le]; constructor <;> linarith
    have := mul_le_mul d w (abs_nonneg _) two_pos.le
    linarith
  have v1 := abs_le.1 (val X hX1 (by linarith) (V - η₁))
  have v2 := abs_le.1 (val (X + 1 / 2) (by linarith) (by linarith) (V - η₂))
  rw [← hη₁, n1] at v1
  rw [← hη₂, n2] at v2
  have key : L η₂ (V - η₂) < L η₁ (V - η₁) := by
    unfold L
    rw [hlog η₁ r1.1 r1.2, hlog η₂ r2.1 r2.2]
    have gap : η₂ - η₁ = h / 200 := by rw [hη₁, hη₂]; ring
    linarith [v1.1, v2.2, r1.1]
  have h1 : h < η₁ := by rw [hη₁]; nlinarith
  refine ⟨V - η₂, V - η₁, by linarith [r2.2], by linarith, by linarith, ?_⟩
  · have p1 : 0 < L η₂ (V - η₂) := by
      have := (L_bounds (V - η₂) (hh.trans_le r2.1)).1
      linarith [r2.1]
    simp only [Kx, ← hVdef, sub_sub_cancel]
    exact neg_lt_neg (log_lt_log p1 key)

end Countable1

import Certificates.SmallData

/-! # Uniform orders in the amplitude

`Ord S d n m f` means `|f(s,p)| ≤ c |s|ⁿ d(p)ᵐ` for all small `s` and all `p ∈ S`, with one constant `c`. -/

open MeasureTheory Set Filter Topology intervalIntegral

namespace Certificates

def Ord {ι : Type*} (S : Set ι) (d : ι → ℝ) (n m : ℕ) (f : ℝ → ι → ℝ) : Prop :=
  ∃ c δ : ℝ, 0 ≤ c ∧ 0 < δ ∧ ∀ s, |s| < δ → ∀ p ∈ S, |f s p| ≤ c * (|s| ^ n * d p ^ m)

namespace Ord
variable {ι : Type*} {S : Set ι} {d : ι → ℝ} {n m n' m' : ℕ} {f g : ℝ → ι → ℝ}

theorem congr' (hf : Ord S d n m f) {δ : ℝ} (hδ : 0 < δ)
    (h : ∀ s, |s| < δ → ∀ p ∈ S, g s p = f s p) : Ord S d n m g := by
  obtain ⟨c, δ', c0, d0, b⟩ := hf
  refine ⟨c, min δ δ', c0, lt_min hδ d0, fun s hs p hp => ?_⟩
  rw [h s (hs.trans_le (min_le_left _ _)) p hp]
  exact b s (hs.trans_le (min_le_right _ _)) p hp

theorem add (hf : Ord S d n m f) (hg : Ord S d n m g) : Ord S d n m fun s p => f s p + g s p := by
  obtain ⟨c, δ, c0, d0, b⟩ := hf
  obtain ⟨c', δ', c0', d0', b'⟩ := hg
  refine ⟨c + c', min δ δ', by positivity, lt_min d0 d0', fun s hs p hp => ?_⟩
  refine (abs_add_le _ _).trans ((add_le_add (b s (hs.trans_le (min_le_left _ _)) p hp)
    (b' s (hs.trans_le (min_le_right _ _)) p hp)).trans_eq (by ring))

theorem neg (hf : Ord S d n m f) : Ord S d n m fun s p => -f s p := by
  obtain ⟨c, δ, c0, d0, b⟩ := hf
  exact ⟨c, δ, c0, d0, fun s hs p hp => by rw [abs_neg]; exact b s hs p hp⟩

theorem sub (hf : Ord S d n m f) (hg : Ord S d n m g) : Ord S d n m fun s p => f s p - g s p :=
  (hf.add hg.neg).congr' one_pos fun s _ p _ => by ring

theorem mul (hf : Ord S d n m f) (hg : Ord S d n' m' g) :
    Ord S d (n + n') (m + m') fun s p => f s p * g s p := by
  obtain ⟨c, δ, c0, d0, b⟩ := hf
  obtain ⟨c', δ', c0', d0', b'⟩ := hg
  refine ⟨c * c', min δ δ', by positivity, lt_min d0 d0', fun s hs p hp => ?_⟩
  have x := b s (hs.trans_le (min_le_left _ _)) p hp
  rw [abs_mul]
  refine (mul_le_mul x (b' s (hs.trans_le (min_le_right _ _)) p hp) (abs_nonneg _)
    ((abs_nonneg _).trans x)).trans_eq (by rw [pow_add, pow_add]; ring)

theorem weaken (hd : ∀ p ∈ S, 0 < d p ∧ d p ≤ 1) (hf : Ord S d n m f) (hn : n' ≤ n) (hm : m' ≤ m) :
    Ord S d n' m' f := by
  obtain ⟨c, δ, c0, d0, b⟩ := hf
  refine ⟨c, min δ 1, c0, lt_min d0 one_pos, fun s hs p hp => (b s (hs.trans_le (min_le_left _ _)) p hp).trans ?_⟩
  have h1 : |s| ≤ 1 := (hs.trans_le (min_le_right _ _)).le
  have a := pow_le_pow_of_le_one (abs_nonneg s) h1 hn
  have b := pow_le_pow_of_le_one (hd p hp).1.le (hd p hp).2 hm
  have := (hd p hp).1
  gcongr

theorem smul (hf : Ord S d n m f) (c : ℝ) : Ord S d n m fun s p => c * f s p := by
  obtain ⟨c', δ, c0, d0, b⟩ := hf
  refine ⟨|c| * c', δ, by positivity, d0, fun s hs p hp => ?_⟩
  rw [abs_mul]
  exact (mul_le_mul_of_nonneg_left (b s hs p hp) (abs_nonneg c)).trans_eq (by ring)

theorem spow (hf : Ord S d n m f) (j : ℕ) : Ord S d (j + n) m fun s p => s ^ j * f s p := by
  obtain ⟨c, δ, c0, d0, b⟩ := hf
  refine ⟨c, δ, c0, d0, fun s hs p hp => ?_⟩
  rw [abs_mul, abs_pow]
  exact (mul_le_mul_of_nonneg_left (b s hs p hp) (by positivity)).trans_eq (by rw [pow_add]; ring)

/-- Functions without amplitude. -/
theorem flat {f : ι → ℝ} {c : ℝ} (c0 : 0 ≤ c) (h : ∀ p ∈ S, |f p| ≤ c * d p ^ m) :
    Ord S d 0 m fun _ p => f p :=
  ⟨c, 1, c0, one_pos, fun s _ p hp => by simpa using h p hp⟩

/-- Division by a quantity that is at least `d/b`. -/
theorem div_of (hd : ∀ p ∈ S, 0 < d p ∧ d p ≤ 1) (hf : Ord S d n (m + 1) f) {r : ℝ → ι → ℝ} {a δ : ℝ}
    (a0 : 0 < a) (hδ : 0 < δ) (hr : ∀ s, |s| < δ → ∀ p ∈ S, a * d p ≤ r s p) :
    Ord S d n m fun s p => f s p / r s p := by
  obtain ⟨c, δ', c0, d0, b⟩ := hf
  refine ⟨c / a, min δ δ', by positivity, lt_min hδ d0, fun s hs p hp => ?_⟩
  have x := hr s (hs.trans_le (min_le_left _ _)) p hp
  have y := b s (hs.trans_le (min_le_right _ _)) p hp
  have dp := (hd p hp).1
  have r0 : 0 < r s p := lt_of_lt_of_le (by positivity) x
  rw [abs_div, abs_of_pos r0, div_le_iff₀ r0]
  calc _ ≤ c * (|s| ^ n * d p ^ (m + 1)) := y
    _ = c / a * (|s| ^ n * d p ^ m) * (a * d p) := by rw [pow_succ]; field_simp
    _ ≤ _ := by gcongr

/-- Finite sums. -/
theorem sum {κ : Type*} (t : Finset κ) {f : κ → ℝ → ι → ℝ} (hf : ∀ i, Ord S d n m (f i))
    (hd : ∀ p ∈ S, 0 < d p ∧ d p ≤ 1) : Ord S d n m fun s p => ∑ i ∈ t, f i s p := by
  classical
  induction t using Finset.induction_on with
  | empty => exact ⟨0, 1, le_rfl, one_pos, fun s _ p hp => by simp⟩
  | insert a t ha ih => exact ((hf a).add ih).congr' one_pos fun s _ p _ => by rw [Finset.sum_insert ha]

/-- `e^x − 1` and `e^x − 1 − x`. -/
theorem exp_one (hd : ∀ p ∈ S, 0 < d p ∧ d p ≤ 1) (hf : Ord S d n m f) (hn : 1 ≤ n) :
    Ord S d n m (fun s p => Real.exp (f s p) - 1) ∧
      Ord S d (n + n) (m + m) (fun s p => Real.exp (f s p) - 1 - f s p) := by
  have h1 : ∃ δ, 0 < δ ∧ ∀ s, |s| < δ → ∀ p ∈ S, |f s p| ≤ 1 := by
    obtain ⟨c, δ, c0, d0, b⟩ := hf.weaken hd hn (Nat.zero_le m)
    refine ⟨min δ (1 / (c + 1)), lt_min d0 (by positivity), fun s hs p hp => ?_⟩
    refine (b s (hs.trans_le (min_le_left _ _)) p hp).trans ?_
    have : |s| ≤ 1 / (c + 1) := (hs.trans_le (min_le_right _ _)).le
    simp only [pow_one, pow_zero, mul_one]
    calc _ ≤ (c + 1) * (1 / (c + 1)) := by gcongr; linarith
      _ = 1 := by field_simp
  obtain ⟨δ₁, d1, b1⟩ := h1
  obtain ⟨c, δ, c0, d0, b⟩ := hf
  constructor
  · refine ⟨2 * c, min δ δ₁, by positivity, lt_min d0 d1, fun s hs p hp => ?_⟩
    refine (Real.abs_exp_sub_one_le (b1 s (hs.trans_le (min_le_right _ _)) p hp)).trans ?_
    have := b s (hs.trans_le (min_le_left _ _)) p hp; linarith
  · refine ⟨c * c, min δ δ₁, by positivity, lt_min d0 d1, fun s hs p hp => ?_⟩
    refine (Real.abs_exp_sub_one_sub_id_le (b1 s (hs.trans_le (min_le_right _ _)) p hp)).trans ?_
    have x := b s (hs.trans_le (min_le_left _ _)) p hp
    rw [← sq_abs]
    refine (pow_le_pow_left₀ (abs_nonneg _) x 2).trans_eq (by rw [pow_add, pow_add]; ring)

end Ord

/-! ## The two index sets -/

/-- Pairs `(y,v)` with `0 ≤ y < v ≤ 1`. -/
def Δ : Set (ℝ × ℝ) := {p | 0 ≤ p.1 ∧ p.1 < p.2 ∧ p.2 ≤ 1}
def dΔ (p : ℝ × ℝ) : ℝ := p.2 - p.1
/-- Triples `(y,v,w)` with `0 ≤ y < w ≤ v ≤ 1`. -/
def Δ₃ : Set (ℝ × ℝ × ℝ) := {p | 0 ≤ p.1 ∧ p.1 < p.2.2 ∧ p.2.2 ≤ p.2.1 ∧ p.2.1 ≤ 1}
def d₃ (p : ℝ × ℝ × ℝ) : ℝ := p.2.1 - p.1

abbrev O (n m : ℕ) (f : ℝ → ℝ × ℝ → ℝ) : Prop := Ord Δ dΔ n m f
abbrev O3 (n m : ℕ) (f : ℝ → ℝ × ℝ × ℝ → ℝ) : Prop := Ord Δ₃ d₃ n m f

theorem hΔ : ∀ p ∈ Δ, 0 < dΔ p ∧ dΔ p ≤ 1 := fun p hp => by
  unfold dΔ; exact ⟨by linarith [hp.2.1], by linarith [hp.1, hp.2.2]⟩
theorem hΔ₃ : ∀ p ∈ Δ₃, 0 < d₃ p ∧ d₃ p ≤ 1 := fun p hp => by
  unfold d₃; exact ⟨by linarith [hp.2.1, hp.2.2.1], by linarith [hp.1, hp.2.2.2]⟩

namespace Ord
variable {n m : ℕ}

theorem inner {f : ℝ → ℝ × ℝ → ℝ} (hf : O n m f) : O3 n m fun s q => f s (q.1, q.2.2) := by
  obtain ⟨c, δ, c0, d0, b⟩ := hf
  refine ⟨c, δ, c0, d0, fun s hs q hq => (b s hs (q.1, q.2.2) ⟨hq.1, hq.2.1, hq.2.2.1.trans hq.2.2.2⟩).trans ?_⟩
  have : dΔ (q.1, q.2.2) ≤ d₃ q := by unfold dΔ d₃; linarith [hq.2.2.1]
  have : 0 ≤ dΔ (q.1, q.2.2) := by unfold dΔ; linarith [hq.2.1]
  gcongr

theorem outer {f : ℝ → ℝ × ℝ → ℝ} (hf : O n m f) : O3 n m fun s q => f s (q.1, q.2.1) := by
  obtain ⟨c, δ, c0, d0, b⟩ := hf
  exact ⟨c, δ, c0, d0, fun s hs q hq =>
    b s hs (q.1, q.2.1) ⟨hq.1, hq.2.1.trans_le hq.2.2.1, hq.2.2.2⟩⟩

/-- Integration over the cone gains one power of the width. -/
theorem intw {f : ℝ → ℝ × ℝ × ℝ → ℝ} (hf : O3 n m f) :
    O n (m + 1) fun s p => ∫ w in p.1..p.2, f s (p.1, p.2, w) := by
  obtain ⟨c, δ, c0, d0, b⟩ := hf
  refine ⟨c, δ, c0, d0, fun s hs p hp => ?_⟩
  refine (sup_bd (k := c * (|s| ^ n * (p.2 - p.1) ^ m)) hp.2.1.le fun z hz hzv =>
    b s hs (p.1, p.2, z) ⟨hp.1, hz, hzv, hp.2.2⟩).trans_eq ?_
  unfold dΔ; ring

/-- Integration over the earlier cones. -/
theorem inty {f : ℝ → ℝ × ℝ → ℝ} (hf : O n 0 f) :
    O n 0 (fun s p => ∫ x in (0 : ℝ)..p.1, f s (x, p.2)) ∧
    O n 0 (fun s p => ∫ x in (0 : ℝ)..p.1, f s (x, p.1)) := by
  obtain ⟨c, δ, c0, d0, b⟩ := hf
  have key : ∀ s, |s| < δ → ∀ y v, 0 ≤ y → y ≤ v → v ≤ 1 →
      |∫ x in (0 : ℝ)..y, f s (x, v)| ≤ c * (|s| ^ n * 1) := fun s hs y v h0 hyv h1 => by
    rw [integral_of_le h0, integral_Ioc_eq_integral_Ioo]
    have := norm_setIntegral_le_of_norm_le_const (μ := volume) (s := Ioo 0 y) (C := c * (|s| ^ n * 1))
      (f := fun x => f s (x, v)) (by simp) fun x hx => by
        simpa using b s hs (x, v) ⟨hx.1.le, hx.2.trans_le hyv, h1⟩
    refine this.trans ?_
    simp only [measureReal_def, Real.volume_Ioo, sub_zero, ENNReal.toReal_ofReal h0]
    exact mul_le_of_le_one_right (by positivity) (hyv.trans h1)
  exact ⟨⟨c, δ, c0, d0, fun s hs p hp => by simpa using key s hs p.1 p.2 hp.1 hp.2.1.le hp.2.2⟩,
    ⟨c, δ, c0, d0, fun s hs p hp => by simpa using key s hs p.1 p.1 hp.1 le_rfl (hp.2.1.le.trans hp.2.2)⟩⟩

end Ord

/-! ## Bounded measurable functions on an interval -/

/-- Measurable, and bounded on `(y,v]`. -/
def BM (y v : ℝ) (f : ℝ → ℝ) : Prop := Measurable f ∧ ∃ c, 0 ≤ c ∧ ∀ w ∈ Ioc y v, |f w| ≤ c

namespace BM
variable {y v : ℝ} {f g : ℝ → ℝ}

theorem ii (hv : y ≤ v) (hf : BM y v f) : IntervalIntegrable f volume y v := by
  obtain ⟨m, c, -, b⟩ := hf
  rw [intervalIntegrable_iff_integrableOn_Ioc_of_le hv]
  exact (integrableOn_const (C := c) (by simp)).mono' m.aestronglyMeasurable
    ((ae_restrict_iff' measurableSet_Ioc).2 (Eventually.of_forall b))

theorem mul (hf : BM y v f) (hg : BM y v g) : BM y v fun w => f w * g w := by
  obtain ⟨m, c, c0, b⟩ := hf
  obtain ⟨m', c', c0', b'⟩ := hg
  exact ⟨m.mul m', c * c', by positivity, fun w hw => by
    rw [abs_mul]; exact mul_le_mul (b w hw) (b' w hw) (abs_nonneg _) c0⟩

theorem add (hf : BM y v f) (hg : BM y v g) : BM y v fun w => f w + g w := by
  obtain ⟨m, c, c0, b⟩ := hf
  obtain ⟨m', c', c0', b'⟩ := hg
  exact ⟨m.add m', c + c', by positivity, fun w hw => (abs_add_le _ _).trans (add_le_add (b w hw) (b' w hw))⟩

theorem const (c : ℝ) : BM y v fun _ => c := ⟨measurable_const, |c|, abs_nonneg _, fun _ _ => le_rfl⟩

theorem sub (hf : BM y v f) (hg : BM y v g) : BM y v fun w => f w - g w := by
  have := hf.add ((const (-1)).mul hg)
  refine ⟨hf.1.sub hg.1, ?_⟩
  obtain ⟨-, c, c0, b⟩ := this
  exact ⟨c, c0, fun w hw => by
    have := b w hw
    dsimp only at this ⊢
    rwa [show f w + -1 * g w = f w - g w by ring] at this⟩

theorem sq (hf : BM y v f) : BM y v fun w => f w ^ 2 := by
  have := hf.mul hf
  simpa only [pow_two] using this

theorem sum {κ : Type*} (t : Finset κ) {f : κ → ℝ → ℝ} (hf : ∀ i, BM y v (f i)) :
    BM y v fun w => ∑ i ∈ t, f i w := by
  classical
  induction t using Finset.induction_on with
  | empty => simpa using const (y := y) (v := v) 0
  | insert a t ha ih => simpa only [Finset.sum_insert ha] using (hf a).add ih

theorem of_cont (hf : Continuous f) : BM y v f := by
  obtain ⟨c, hc⟩ := (isCompact_Icc (a := y) (b := v)).exists_bound_of_continuousOn hf.continuousOn
  exact ⟨hf.measurable, |c|, abs_nonneg _, fun w hw => (hc w ⟨hw.1.le, hw.2⟩).trans (le_abs_self c)⟩

end BM

end Certificates

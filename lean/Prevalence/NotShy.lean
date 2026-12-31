/-
SMOOTHNOISE.md Proposition 2: a closed set that meets each line through 0 at most once and is
not shy. Done in `c₀(ℕ × ℕ)`, then transported to `c₀ × Y`.
-/
import Prevalence.Probe

open MeasureTheory Set Filter TopologicalSpace
open scoped Topology ZeroAtInfty

namespace Prevalence

abbrev c0 := C₀(ℕ × ℕ, ℝ)

noncomputable section

/-- `ε_n = 1/(n+8)` -/
def eps (n : ℕ) : ℝ := 1 / (n + 8)

lemma eps_pos (n) : 0 < eps n := by unfold eps; positivity
lemma eps_le (n) : eps n ≤ 1 / 8 := by
  unfold eps; gcongr; linarith [Nat.cast_nonneg (α := ℝ) n]

/-- The function `x(α) = Σ 2⁻ⁿ e_(n, α n)`. -/
def xfun (α : ℕ → ℕ) (p : ℕ × ℕ) : ℝ := if p.2 = α p.1 then (1/2) ^ p.1 else 0

lemma pow_half_tendsto : Tendsto (fun n : ℕ => (1/2 : ℝ) ^ n) atTop (𝓝 0) :=
  tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num)

def x (α : ℕ → ℕ) : c0 where
  toFun := xfun α
  continuous_toFun := continuous_of_discreteTopology
  zero_at_infty' := by
    rw [cocompact_eq_cofinite, Metric.tendsto_nhds]
    intro e he
    obtain ⟨N, hN⟩ := (pow_half_tendsto.eventually_lt_const he).exists
    rw [eventually_cofinite]
    refine ((finite_Iio N).image fun n => (n, α n)).subset fun p hp => ?_
    simp only [mem_setOf_eq, dist_zero_right, not_lt, xfun] at hp
    split_ifs at hp with h
    · refine ⟨p.1, ?_, Prod.ext rfl h.symm⟩
      by_contra hc
      rw [mem_Iio, not_lt] at hc
      rw [Real.norm_of_nonneg (by positivity)] at hp
      have := pow_le_pow_of_le_one (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num) hc
      linarith
    · simp at hp; linarith

@[simp] lemma x_apply (α p) : x α p = xfun α p := rfl

variable (d : ℕ → c0)

def Kset (α : ℕ → ℕ) : Set c0 :=
  {k | ∀ n, (∃ i ≤ α n, ‖k - d i‖ ≤ (1/2) ^ n) ∧ ∀ q, α n ≤ q → |k (n, q)| ≤ (1/2) ^ n * eps n}

def A0 : Set c0 := {z | ∃ α, z - x α ∈ Kset d α}

lemma eval_le (z : c0) (p) : |z p| ≤ ‖z‖ := by
  rw [← ZeroAtInftyContinuousMap.norm_toBCF_eq_norm]
  exact z.toBCF.norm_coe_le_norm p

lemma continuous_eval (p : ℕ × ℕ) : Continuous fun z : c0 => z p :=
  (LipschitzWith.of_dist_le_mul (K := 1) fun a b => by
    rw [Real.dist_eq, dist_eq_norm, NNReal.coe_one, one_mul]
    exact eval_le (a - b) p).continuous

lemma tendsto_row (z : c0) (n : ℕ) : Tendsto (fun q => z (n, q)) atTop (𝓝 0) := by
  have h := z.zero_at_infty'
  rw [cocompact_eq_cofinite] at h
  have i : Function.Injective fun q : ℕ => (n, q) := fun a b h => (Prod.mk.inj h).2
  have := h.comp i.tendsto_cofinite
  rwa [Nat.cofinite_eq_atTop] at this

/-- Every compact set lies in some `Kset`. -/
lemma compact_sub (hd : DenseRange d) {C : Set c0} (hC : IsCompact C) :
    ∃ α, C ⊆ Kset d α := by
  have key : ∀ n : ℕ, ∃ N, ∀ k ∈ C,
      (∃ i ≤ N, ‖k - d i‖ ≤ (1/2) ^ n) ∧ ∀ q, N ≤ q → |k (n, q)| ≤ (1/2) ^ n * eps n := by
    intro n
    have h1 : (0:ℝ) < (1/2) ^ n := by positivity
    obtain ⟨t, ht⟩ := hC.elim_finite_subcover (fun i => Metric.ball (d i) ((1/2) ^ n))
      (fun i => Metric.isOpen_ball) (fun k _ => by
        obtain ⟨i, hi⟩ := hd.exists_dist_lt k h1
        exact mem_iUnion.mpr ⟨i, hi⟩)
    set r := (1/2 : ℝ) ^ n * eps n
    have hr : 0 < r := mul_pos h1 (eps_pos n)
    obtain ⟨s, _, hsf, hs⟩ := Metric.finite_approx_of_totallyBounded hC.totallyBounded (r/2)
      (half_pos hr)
    have : ∀ᶠ q in atTop, ∀ y ∈ s, |y (n, q)| ≤ r / 2 := by
      rw [hsf.eventually_all]
      intro y _
      have := (tendsto_row y n).abs
      rw [abs_zero] at this
      exact this.eventually_le_const (half_pos hr)
    obtain ⟨Q, hQ⟩ := eventually_atTop.mp this
    refine ⟨max (t.sup id) Q, fun k hk => ⟨?_, fun q hq => ?_⟩⟩
    · obtain ⟨i, hi, hik⟩ := mem_iUnion₂.mp (ht hk)
      refine ⟨i, le_max_of_le_left (Finset.le_sup (f := id) hi), ?_⟩
      rw [← dist_eq_norm]; exact hik.le
    · obtain ⟨y, hy, hky⟩ := mem_iUnion₂.mp (hs hk)
      have h2 := hQ q (le_trans (le_max_right _ _) hq) y hy
      have h3 := eval_le (k - y) (n, q)
      rw [← dist_eq_norm] at h3
      have h4 : |k (n, q) - y (n, q)| ≤ r / 2 := h3.trans (Metric.mem_ball.mp hky).le
      have := abs_sub_abs_le_abs_sub (k (n, q)) (y (n, q))
      linarith
  choose N hN using key
  exact ⟨N, fun k hk n => hN n k hk⟩

lemma entry_at (α : ℕ → ℕ) (k : c0) (n : ℕ) : (x α + k) (n, α n) = (1/2) ^ n + k (n, α n) := by
  simp [xfun]

lemma A0_closed : IsClosed (A0 d) := by
  refine IsSeqClosed.isClosed fun z z' hz hlim => ?_
  choose α hα using hz
  set k := fun j => z j - x (α j) with hk
  have hzk : ∀ j, z j = x (α j) + k j := fun j => by simp [hk]
  have bdd : ∀ n, ∃ B, ∀ j, α j n ≤ B := by
    intro n
    have big : ∀ᶠ q in atTop, |z' (n, q)| < (1/2) ^ n / 4 := by
      have := (tendsto_row z' n).abs
      rw [abs_zero] at this
      exact this.eventually_lt_const (by positivity)
    obtain ⟨Q, hQ⟩ := eventually_atTop.mp big
    obtain ⟨J, hJ⟩ := Metric.tendsto_atTop.mp hlim ((1/2) ^ n / 4) (by positivity)
    have large : ∀ j ≥ J, α j n < Q := by
      intro j hj
      by_contra hc
      rw [not_lt] at hc
      have h1 := hQ (α j n) hc
      have h2 := eval_le (z j - z') (n, α j n)
      rw [← dist_eq_norm] at h2
      have h3 : |z j (n, α j n) - z' (n, α j n)| < (1/2) ^ n / 4 := h2.trans_lt (hJ j hj)
      have h4 := (hα j n).2 (α j n) le_rfl
      have h5 : z j (n, α j n) = (1/2) ^ n + k j (n, α j n) := by rw [hzk j, entry_at]
      have h6 : (0:ℝ) < (1/2) ^ n := by positivity
      have h7 := mul_le_mul_of_nonneg_left (eps_le n) h6.le
      have h8 : |k j (n, α j n)| ≤ (1/2) ^ n * eps n := h4
      rw [abs_lt] at h1 h3
      rw [abs_le] at h8
      linarith
    obtain ⟨B, hB⟩ := ((finite_Iio J).image fun j => α j n).bddAbove
    refine ⟨max B Q, fun j => ?_⟩
    rcases lt_or_ge j J with h | h
    · exact le_max_of_le_left (hB ⟨j, h, rfl⟩)
    · exact le_max_of_le_right (large j h).le
  choose B hB using bdd
  have hcpt : IsCompact (univ.pi fun n => Iic (B n)) :=
    isCompact_univ_pi fun n => (finite_Iic _).isCompact
  obtain ⟨a, _, φ, hφ, ha⟩ := hcpt.tendsto_subseq (fun j n _ => hB n j)
  have hev : ∀ n, ∀ᶠ j in atTop, α (φ j) n = a n := by
    intro n
    have := (tendsto_pi_nhds.mp ha) n
    rw [nhds_discrete, tendsto_pure] at this
    exact this
  have hx : Tendsto (fun j => x (α (φ j))) atTop (𝓝 (x a)) := by
    rw [Metric.tendsto_nhds]
    intro e he
    obtain ⟨N, hN⟩ := (pow_half_tendsto.eventually_lt_const (half_pos he)).exists
    have : ∀ᶠ j in atTop, ∀ n ∈ Iio N, α (φ j) n = a n :=
      (finite_Iio N).eventually_all.mpr fun n _ => hev n
    filter_upwards [this] with j hj
    refine lt_of_le_of_lt ?_ (half_lt_self he)
    rw [dist_eq_norm, ← ZeroAtInftyContinuousMap.norm_toBCF_eq_norm,
      BoundedContinuousFunction.norm_le (half_pos he).le]
    intro p
    change ‖xfun (α (φ j)) p - xfun a p‖ ≤ e / 2
    rcases lt_or_ge p.1 N with h | h
    · rw [show xfun (α (φ j)) p = xfun a p by simp [xfun, hj p.1 h], sub_self, norm_zero]
      exact (half_pos he).le
    · have h1 := pow_le_pow_of_le_one (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num) h
      have h2 : (0:ℝ) ≤ (1/2) ^ p.1 := by positivity
      rw [Real.norm_eq_abs, abs_le]
      unfold xfun
      constructor <;> split_ifs <;> linarith
  have hkl : Tendsto (fun j => k (φ j)) atTop (𝓝 (z' - x a)) :=
    (hlim.comp hφ.tendsto_atTop).sub hx
  refine ⟨a, fun n => ⟨?_, fun q hq => ?_⟩⟩
  · have hc : IsClosed (⋃ i ∈ Iic (a n), {w : c0 | ‖w - d i‖ ≤ (1/2) ^ n}) :=
      (finite_Iic _).isClosed_biUnion fun i _ =>
        isClosed_le (by fun_prop) continuous_const
    have := hc.mem_of_tendsto hkl (by
      filter_upwards [hev n] with j hj
      obtain ⟨i, hi, h⟩ := (hα (φ j) n).1
      exact mem_iUnion₂.mpr ⟨i, hj ▸ hi, h⟩)
    obtain ⟨i, hi, h⟩ := mem_iUnion₂.mp this
    exact ⟨i, hi, h⟩
  · refine le_of_tendsto ((continuous_eval (n, q)).abs.continuousAt.tendsto.comp hkl) ?_
    filter_upwards [hev n] with j hj
    exact (hα (φ j) n).2 q (hj ▸ hq)

lemma zero_notMem : (0 : c0) ∉ A0 d := by
  rintro ⟨α, h⟩
  have h1 := (h 0).2 (α 0) le_rfl
  have e : (0 - x α : c0) (0, α 0) = -1 := by simp [xfun]
  rw [e] at h1
  have := eps_le 0
  norm_num at h1
  linarith

/-- A line through 0 meets `A0` at most once. -/
lemma A0_line {z : c0} {c : ℝ} (hz : z ∈ A0 d) (hcz : c • z ∈ A0 d) : c = 1 := by
  obtain ⟨α, hα⟩ := hz
  obtain ⟨α', hα'⟩ := hcz
  set k := z - x α with hk
  set k' := c • z - x α' with hk'
  have e1 : z = x α + k := by simp [hk]
  have e2 : c • z = x α' + k' := by simp [hk']
  have v1 : ∀ p, z p = xfun α p + k p := fun p => by
    conv_lhs => rw [e1]
    rfl
  have v2 : ∀ p, c * z p = xfun α' p + k' p := fun p => by
    change (c • z) p = _
    rw [e2]; rfl
  have hpos : ∀ n : ℕ, (0:ℝ) < (1/2) ^ n := fun n => by positivity
  have small : Tendsto eps atTop (𝓝 0) := by
    have := (tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)).comp (tendsto_add_atTop_nat 7)
    refine this.congr fun n => ?_
    simp [eps]; ring
  have hc0 : c ≠ 0 := by
    rintro rfl
    rw [zero_smul] at e2
    exact zero_notMem d (e2 ▸ ⟨α', by simpa using hα'⟩ : (0:c0) ∈ A0 d)
  have hc : 0 < |c| := abs_pos.mpr hc0
  -- the two sequences agree for large `n`
  have agree : ∀ᶠ n in atTop, α n = α' n := by
    have b1 : ∀ᶠ n in atTop, eps n < 1 / (|c| + 2) :=
      small.eventually_lt_const (by positivity)
    have b2 : ∀ᶠ n in atTop, eps n < |c| / (|c| + 2) :=
      small.eventually_lt_const (by positivity)
    filter_upwards [b1, b2] with n h1 h2
    rw [lt_div_iff₀ (by positivity)] at h1 h2
    have he := eps_pos n
    by_contra hne
    rcases lt_or_gt_of_ne hne with h | h
    · have a1 := (hα n).2 (α' n) h.le
      have a2 := (hα' n).2 (α' n) le_rfl
      have z1 : z (n, α' n) = k (n, α' n) := by
        rw [v1]; simp [xfun, Ne.symm hne]
      have z2 := v2 (n, α' n)
      rw [show xfun α' (n, α' n) = (1/2)^n by simp [xfun], z1] at z2
      have m : |c * k (n, α' n)| ≤ |c| * ((1/2)^n * eps n) := by
        rw [abs_mul]; exact mul_le_mul_of_nonneg_left a1 (abs_nonneg c)
      rw [z2] at m
      have l := (abs_le.mp a2).1
      have := le_abs_self ((1/2:ℝ)^n + k' (n, α' n))
      have : (1/2:ℝ)^n * (1 - eps n) ≤ (1/2)^n * (|c| * eps n) := by nlinarith
      have := le_of_mul_le_mul_left this (hpos n)
      nlinarith
    · have a1 := (hα n).2 (α n) le_rfl
      have a2 := (hα' n).2 (α n) h.le
      have z1 : z (n, α n) = (1/2)^n + k (n, α n) := by
        rw [v1]; simp [xfun]
      have z2 := v2 (n, α n)
      rw [show xfun α' (n, α n) = 0 by simp [xfun, hne], z1, zero_add] at z2
      have m : |c| * |(1/2:ℝ)^n + k (n, α n)| ≤ (1/2)^n * eps n := by
        rw [← abs_mul, z2]; exact a2
      have l := (abs_le.mp a1).1
      have l2 : (1/2:ℝ)^n * (1 - eps n) ≤ |(1/2:ℝ)^n + k (n, α n)| :=
        le_trans (by nlinarith) (le_abs_self _)
      have : (1/2:ℝ)^n * (|c| * (1 - eps n)) ≤ (1/2)^n * eps n := by
        have := mul_le_mul_of_nonneg_left l2 (abs_nonneg c)
        nlinarith
      have := le_of_mul_le_mul_left this (hpos n)
      nlinarith
  -- hence `c = 1`
  have bound : ∀ᶠ n in atTop, |c - 1| ≤ (|c| + 1) * eps n := by
    filter_upwards [agree] with n hn
    have a1 := (hα n).2 (α n) le_rfl
    have a2 := (hα' n).2 (α n) hn.ge
    have z1 : z (n, α n) = (1/2)^n + k (n, α n) := by
      rw [v1]; simp [xfun]
    have z2 := v2 (n, α n)
    rw [show xfun α' (n, α n) = (1/2)^n by simp [xfun, hn], z1] at z2
    have e : (c - 1) * (1/2)^n = k' (n, α n) - c * k (n, α n) := by linear_combination z2
    have : |c - 1| * (1/2)^n ≤ ((|c| + 1) * eps n) * (1/2)^n := by
      rw [← abs_of_pos (hpos n), ← abs_mul, abs_of_pos (hpos n), e]
      refine (abs_sub _ _).trans ?_
      rw [abs_mul]
      have := mul_le_mul_of_nonneg_left a1 (abs_nonneg c)
      linear_combination a2 + this
    exact le_of_mul_le_mul_right this (hpos n)
  have : |c - 1| ≤ 0 := by
    have t := small.const_mul (|c| + 1)
    rw [mul_zero] at t
    exact ge_of_tendsto t bound
  have := abs_eq_zero.mp (le_antisymm this (abs_nonneg _))
  linarith

/-- No Borel probability measure makes all translates null, on any Polish space, for a set that
contains a translate of every compact set. -/
lemma not_shy_of_compact {X : Type*} [AddCommGroup X] [Module ℝ X] [TopologicalSpace X]
    [ContinuousAdd X] [ContinuousSMul ℝ X] [PolishSpace X] [MeasurableSpace X] [BorelSpace X]
    {A : Set X} (h : ∀ C : Set X, IsCompact C → ∃ v, ∀ y ∈ C, y + v ∈ A) : ¬ IsShy A := by
  rintro ⟨_, ν, hν, h0⟩
  letI := upgradeIsCompletelyMetrizable X
  have hne : ν univ ≠ 0 := by simp
  obtain ⟨C, _, hC, hpos⟩ := MeasurableSet.univ.exists_lt_isCompact_of_ne_top
    (μ := ν) (measure_ne_top _ _) (pos_iff_ne_zero.mpr hne)
  obtain ⟨v, hv⟩ := h C hC
  exact hpos.ne' (measure_mono_null (show C ⊆ (fun y => y + v) ⁻¹' A from hv) (h0 v))

def single (p : ℕ × ℕ) : c0 where
  toFun := Pi.single p 1
  continuous_toFun := continuous_of_discreteTopology
  zero_at_infty' := by
    rw [cocompact_eq_cofinite]
    refine tendsto_nhds_of_eventually_eq ?_
    rw [eventually_cofinite]
    refine (finite_singleton p).subset fun q hq => ?_
    by_contra h
    exact hq (Pi.single_eq_of_ne h _)

def evalAdd (q : ℕ × ℕ) : c0 →+ ℝ where
  toFun z := z q
  map_zero' := rfl
  map_add' _ _ := rfl

instance : SecondCountableTopology c0 := by
  have hs : closure (Submodule.span ℝ (range single) : Set c0) = univ := by
    refine eq_univ_of_forall fun z => Metric.mem_closure_iff.mpr fun e he => ?_
    have fin : {p : ℕ × ℕ | e / 2 ≤ |z p|}.Finite := by
      have h := z.zero_at_infty'
      rw [cocompact_eq_cofinite, Metric.tendsto_nhds] at h
      have := h (e / 2) (half_pos he)
      rw [eventually_cofinite] at this
      simpa [Real.dist_eq, not_lt] using this
    refine ⟨∑ p ∈ fin.toFinset, z p • single p,
      sum_mem fun p _ => Submodule.smul_mem _ _ (Submodule.subset_span ⟨p, rfl⟩), ?_⟩
    have ev : ∀ q, (∑ p ∈ fin.toFinset, z p • single p : c0) q
        = if q ∈ fin.toFinset then z q else 0 := by
      intro q
      refine (map_sum (evalAdd q) _ _).trans ?_
      change ∑ p ∈ fin.toFinset, z p * (Pi.single p (1:ℝ) : ℕ × ℕ → ℝ) q = _
      simp [Pi.single_apply]
    refine lt_of_le_of_lt ?_ (half_lt_self he)
    rw [dist_eq_norm, ← ZeroAtInftyContinuousMap.norm_toBCF_eq_norm,
      BoundedContinuousFunction.norm_le (half_pos he).le]
    intro q
    change ‖z q - (∑ p ∈ fin.toFinset, z p • single p : c0) q‖ ≤ e / 2
    rw [ev]
    split_ifs with h
    · simp [(half_pos he).le]
    · rw [Finite.mem_toFinset, mem_setOf_eq, not_le] at h
      simpa using h.le
  have : IsSeparable (univ : Set c0) := hs ▸ ((countable_range single).isSeparable.span).closure
  have := isSeparable_univ_iff.mp this
  exact UniformSpace.secondCountable_of_separable c0

instance : MeasurableSpace c0 := borel c0
instance : BorelSpace c0 := ⟨rfl⟩

/-- **Proposition 2 in `c₀ × V`** (for `Cⁿ`: Sobczyk gives `Cⁿ ≃ c₀ × V`). -/
theorem not_shy_line_once (V : Type*) [NormedAddCommGroup V] [NormedSpace ℝ V] [CompleteSpace V]
    [SecondCountableTopology V] [MeasurableSpace V] [BorelSpace V] :
    ∃ A : Set (c0 × V), IsClosed A ∧ ¬ IsShy A ∧ (0 : c0 × V) ∉ A ∧
      ∀ z : c0 × V, {t : ℝ | t • z ∈ A}.Subsingleton := by
  let d := denseSeq c0
  have hA : IsClosed (A0 d) := A0_closed d
  refine ⟨Prod.fst ⁻¹' A0 d, hA.preimage continuous_fst, not_shy_of_compact fun C hC => ?_,
    zero_notMem d, fun z t ht t' ht' => ?_⟩
  · obtain ⟨α, hα⟩ := compact_sub d (denseRange_denseSeq c0) (hC.image continuous_fst)
    refine ⟨(x α, 0), fun y hy => ⟨α, ?_⟩⟩
    change y.1 + x α - x α ∈ Kset d α
    rw [add_sub_cancel_right]
    exact hα ⟨y, hy, rfl⟩
  · have h1 : t • z.1 ∈ A0 d := ht
    have h2 : t' • z.1 ∈ A0 d := ht'
    have t0 : t ≠ 0 := by
      rintro rfl
      exact zero_notMem d (by simpa using h1)
    have : t' • z.1 = (t' / t) • (t • z.1) := by rw [smul_smul, div_mul_cancel₀ _ t0]
    rw [this] at h2
    exact ((div_eq_one_iff_eq t0).mp (A0_line d h1 h2)).symm

end
end Prevalence

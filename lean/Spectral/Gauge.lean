import Mathlib

/-! # Operators with a two-norm estimate

`QuasiCompact T a` means `‖T u‖ ≤ a ‖u‖ + p u`, where `p` is a compact gauge: every bounded sequence
has a subsequence that is Cauchy for `p`. Examples of `p`: `C ‖ι u‖` with `ι` a compact embedding,
and `‖K u‖` with `K` a compact operator. No inner product is used, and `T` need not be
"compact plus small". -/

namespace Spectral
open Set Filter Topology

variable {𝕜 E W : Type*} [NontriviallyNormedField 𝕜] [NormedAddCommGroup E] [NormedSpace 𝕜 E]
  [NormedAddCommGroup W] [NormedSpace 𝕜 W]

/-- Every bounded sequence has a subsequence that is Cauchy for `p`. -/
def CompactGauge (p : E → ℝ) : Prop :=
  ∀ u : ℕ → E, (∃ R, ∀ n, ‖u n‖ ≤ R) → ∃ φ : ℕ → ℕ, StrictMono φ ∧
    ∀ δ > 0, ∃ N, ∀ m ≥ N, ∀ n ≥ N, p (u (φ m) - u (φ n)) < δ

namespace CompactGauge
variable {p q : E → ℝ}

lemma zero : CompactGauge (fun _ : E => (0 : ℝ)) := fun _ _ =>
  ⟨id, strictMono_id, fun _ hδ => ⟨0, fun _ _ _ _ => hδ⟩⟩

lemma add (hp : CompactGauge p) (hq : CompactGauge q) : CompactGauge (fun u => p u + q u) := by
  rintro u ⟨R, hR⟩
  obtain ⟨φ, hφ, h1⟩ := hp u ⟨R, hR⟩
  obtain ⟨ψ, hψ, h2⟩ := hq (fun n => u (φ n)) ⟨R, fun n => hR _⟩
  refine ⟨φ ∘ ψ, hφ.comp hψ, fun δ hδ => ?_⟩
  obtain ⟨N, hN⟩ := h1 (δ / 2) (by positivity)
  obtain ⟨M, hM⟩ := h2 (δ / 2) (by positivity)
  refine ⟨max N M, fun m hm n hn => ?_⟩
  have e1 := hN (ψ m) (((le_max_left _ _).trans hm).trans (hψ.id_le m))
    (ψ n) (((le_max_left _ _).trans hn).trans (hψ.id_le n))
  have e2 := hM m ((le_max_right _ _).trans hm) n ((le_max_right _ _).trans hn)
  simp only [Function.comp_apply] at *
  linarith

lemma const_mul (hp : CompactGauge p) {c : ℝ} (hc : 0 ≤ c) : CompactGauge (fun u => c * p u) := by
  intro u hu
  obtain ⟨φ, hφ, h1⟩ := hp u hu
  refine ⟨φ, hφ, fun δ hδ => ?_⟩
  obtain ⟨N, hN⟩ := h1 (δ / (c + 1)) (by positivity)
  refine ⟨N, fun m hm n hn => ?_⟩
  calc c * p (u (φ m) - u (φ n)) ≤ c * (δ / (c + 1)) :=
        mul_le_mul_of_nonneg_left (hN m hm n hn).le hc
    _ < (c + 1) * (δ / (c + 1)) := by
        have : 0 < δ / (c + 1) := by positivity
        linarith
    _ = δ := by field_simp

/-- Composition with a bounded linear map. -/
lemma comp {F : Type*} [NormedAddCommGroup F] [NormedSpace 𝕜 F] (hp : CompactGauge p)
    (L : F →L[𝕜] E) : CompactGauge (fun u => p (L u)) := by
  rintro u ⟨R, hR⟩
  obtain ⟨φ, hφ, h1⟩ := hp (fun n => L (u n))
    ⟨‖L‖ * R, fun n => (L.le_opNorm _).trans (mul_le_mul_of_nonneg_left (hR n) (norm_nonneg _))⟩
  exact ⟨φ, hφ, fun δ hδ => by simpa only [map_sub] using h1 δ hδ⟩

/-- The norm after a compact operator is a compact gauge. -/
lemma of_isCompactOperator {K : E →L[𝕜] W} (hK : IsCompactOperator K) :
    CompactGauge (fun u => ‖K u‖) := by
  rintro u ⟨R, hR⟩
  obtain ⟨S, hS, hKS⟩ := hK.image_closedBall_subset_compact R
  obtain ⟨y, -, φ, hφ, hlim⟩ := hS.tendsto_subseq (x := fun n => K (u n)) fun n =>
    hKS ⟨u n, by simpa using hR n, rfl⟩
  refine ⟨φ, hφ, fun δ hδ => ?_⟩
  obtain ⟨N, hN⟩ := Metric.cauchySeq_iff.1 hlim.cauchySeq δ hδ
  refine ⟨N, fun m hm n hn => ?_⟩
  have := hN m hm n hn
  rwa [dist_eq_norm, Function.comp_apply, Function.comp_apply, ← map_sub] at this

end CompactGauge

/-- `‖T u‖ ≤ a ‖u‖ +` (compact gauge). -/
def QuasiCompact (T : E →L[𝕜] E) (a : ℝ) : Prop :=
  ∃ p : E → ℝ, CompactGauge p ∧ ∀ u, ‖T u‖ ≤ a * ‖u‖ + p u

namespace QuasiCompact
variable {T : E →L[𝕜] E} {a : ℝ}

/-- The form used in the application: a two-level estimate with a compact embedding `ι`. -/
lemma of_two_level {ι : E →L[𝕜] W} (hι : IsCompactOperator ι) {C : ℝ} (hC : 0 ≤ C)
    (h : ∀ u, ‖T u‖ ≤ a * ‖u‖ + C * ‖ι u‖) : QuasiCompact T a :=
  ⟨_, (CompactGauge.of_isCompactOperator hι).const_mul hC, h⟩

/-- Compact plus small. -/
lemma of_add {K L : E →L[𝕜] E} (hK : IsCompactOperator K) (h : T = K + L) (hL : ‖L‖ ≤ a) :
    QuasiCompact T a := ⟨_, CompactGauge.of_isCompactOperator hK, fun u => by
  rw [h, add_comm]; exact (norm_add_le _ _).trans (add_le_add (L.le_of_opNorm_le hL u) le_rfl)⟩

lemma pow (h : QuasiCompact T a) (ha : 0 ≤ a) (i : ℕ) : QuasiCompact (T ^ i) (a ^ i) := by
  induction i with
  | zero => exact ⟨_, CompactGauge.zero, fun u => by simp⟩
  | succ i ih =>
    obtain ⟨p, hp, h1⟩ := h
    obtain ⟨q, hq, h2⟩ := ih
    refine ⟨_, (hq.const_mul ha).add (hp.comp (T ^ i)), fun u => ?_⟩
    rw [pow_succ', pow_succ']
    have := mul_le_mul_of_nonneg_left (h2 u) ha
    calc ‖T ((T ^ i) u)‖ ≤ a * ‖(T ^ i) u‖ + p ((T ^ i) u) := h1 _
      _ ≤ _ := by linarith

/-- Images of a bounded sequence cannot be separated by more than `2a`. -/
lemma no_separated (h : QuasiCompact T a) (ha : 0 ≤ a) {c : ℝ} (hc : 2 * a < c) (f : ℕ → E)
    (hf : ∀ n, ‖f n‖ = 1) (hs : ∀ m n, m < n → c ≤ ‖T (f n) - T (f m)‖) : False := by
  obtain ⟨p, hp, h1⟩ := h
  obtain ⟨φ, hφ, h2⟩ := hp f ⟨1, fun n => (hf n).le⟩
  obtain ⟨N, hN⟩ := h2 (c - 2 * a) (by linarith)
  have e1 := hN (N + 1) (by omega) N le_rfl
  have e2 := hs _ _ (hφ (Nat.lt_succ_self N))
  rw [← map_sub] at e2
  have e3 := h1 (f (φ (N + 1)) - f (φ N))
  have e4 : ‖f (φ (N + 1)) - f (φ N)‖ ≤ 2 := (norm_sub_le _ _).trans (by rw [hf, hf]; norm_num)
  have e5 := mul_le_mul_of_nonneg_left e4 ha
  linarith

end QuasiCompact

/-- `T` is quasi-compact at radius `ρ`: one power `T^j` satisfies the estimate with constant `< ρ^j`.
This is the hypothesis of all theorems below. It implies that the essential spectral radius is
less than `ρ`, but this notion is not needed. -/
def QCAt (T : E →L[𝕜] E) (ρ : ℝ) : Prop :=
  0 < ρ ∧ ∃ j > 0, ∃ a ≥ 0, a < ρ ^ j ∧ QuasiCompact (T ^ j) a

namespace QCAt
variable {T : E →L[𝕜] E} {ρ : ℝ}

lemma mono (h : QCAt T ρ) {ρ' : ℝ} (hρ : ρ ≤ ρ') : QCAt T ρ' := by
  obtain ⟨h0, j, hj, a, ha, haρ, hq⟩ := h
  exact ⟨h0.trans_le hρ, j, hj, a, ha, haρ.trans_le (pow_le_pow_left₀ h0.le hρ j), hq⟩

/-- The condition is open in `ρ`. -/
lemma shrink (h : QCAt T ρ) : ∃ ρ' < ρ, QCAt T ρ' := by
  obtain ⟨h0, j, hj, a, ha, haρ, hq⟩ := h
  have h1 : ∀ᶠ s in 𝓝[<] ρ, a < s ^ j ∧ 0 < s :=
    (((continuous_pow j).tendsto ρ).eventually_const_lt haρ |>.and
      (eventually_gt_nhds h0)).filter_mono nhdsWithin_le_nhds
  obtain ⟨s, ⟨hs, hs0⟩, hsρ⟩ := (h1.and self_mem_nhdsWithin).exists
  exact ⟨s, hsρ, hs0, j, hj, a, ha, hs, hq⟩

/-- Passing to a higher power gains any fixed factor. -/
lemma four (h : QCAt T ρ) : ∃ j > 0, ∃ a ≥ 0, 4 * a < ρ ^ j ∧ QuasiCompact (T ^ j) a := by
  obtain ⟨h0, j, hj, a, ha, haρ, hq⟩ := h
  have hlim := (tendsto_pow_atTop_nhds_zero_of_lt_one (r := a / ρ ^ j) (by positivity)
    ((div_lt_one (by positivity)).2 haρ)).const_mul 4
  rw [mul_zero] at hlim
  obtain ⟨i, hi, hi0⟩ := ((hlim.eventually_lt_const one_pos).and (eventually_gt_atTop 0)).exists
  refine ⟨j * i, Nat.mul_pos hj hi0, a ^ i, by positivity, ?_, ?_⟩
  · rw [div_pow, mul_div_assoc', div_lt_one (by positivity)] at hi
    rwa [pow_mul]
  · rw [pow_mul]; exact hq.pow ha i

/-- The form in which the estimate comes in the application: `‖Tⁿu‖ ≤ a_n‖u‖ + C_n‖ιu‖` with
`a_n ≤ C qⁿ` and `q < ρ`. -/
lemma of_rate {ι : E →L[𝕜] W} (hι : IsCompactOperator ι) {a C : ℕ → ℝ} {q C₀ : ℝ} (hq : 0 < q)
    (hqρ : q < ρ) (hC : ∀ n, 0 ≤ C n) (haq : ∀ n, a n ≤ C₀ * q ^ n)
    (h : ∀ n u, ‖(T ^ n) u‖ ≤ a n * ‖u‖ + C n * ‖ι u‖) : QCAt T ρ := by
  have h0 := hq.trans hqρ
  have hlim := (tendsto_pow_atTop_nhds_zero_of_lt_one (r := q / ρ) (by positivity)
    ((div_lt_one h0).2 hqρ)).const_mul |C₀|
  rw [mul_zero] at hlim
  obtain ⟨n, hn, hn0⟩ := ((hlim.eventually_lt_const one_pos).and (eventually_gt_atTop 0)).exists
  refine ⟨h0, n, hn0, |C₀| * q ^ n, by positivity, ?_, QuasiCompact.of_two_level hι (hC n) fun u =>
    (h n u).trans (add_le_add (mul_le_mul_of_nonneg_right ((haq n).trans ?_) (norm_nonneg _)) le_rfl)⟩
  · rwa [div_pow, mul_div_assoc', div_lt_one (by positivity)] at hn
  · exact mul_le_mul_of_nonneg_right (le_abs_self _) (by positivity)

end QCAt
end Spectral

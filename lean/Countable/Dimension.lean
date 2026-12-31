/-
NOLIMIT.md Theorem 2 (entropy bound), abstract form. Topological entropy is not formalized:
its consequence (few classes of histories on [0,M]) is the hypothesis `cover`.
-/
import Countable.Echoing

open Filter Set Real MeasureTheory
open scoped Topology ENNReal NNReal

namespace Countable1

/-- Covering criterion: `≤ C e^{Ma}` sets of diameter `≤ C e^{-Mb}` give dimension `≤ a/b`. -/
theorem dimH_le_of_covers {E : Set ℝ} {a b C : ℝ} (ha : 0 ≤ a) (hb : 0 < b) (hC : 0 ≤ C)
    (h : ∀ᶠ M : ℕ in atTop, ∃ (ι : Type) (_ : Fintype ι) (t : ι → Set ℝ),
      E ⊆ ⋃ i, t i ∧ (∀ i, Metric.ediam (t i) ≤ ENNReal.ofReal (C * exp (-(M * b)))) ∧
      (Fintype.card ι : ℝ) ≤ C * exp (M * a)) :
    dimH E ≤ ENNReal.ofReal (a / b) := by
  obtain ⟨M₀, h⟩ := eventually_atTop.1 h
  choose ι inst t hcov hdiam hcard using fun m => h (M₀ + m) (Nat.le_add_right _ _)
  have key : ∀ d : ℝ≥0, a / b < d → dimH E ≤ d := by
    intro d hd
    apply dimH_le_of_hausdorffMeasure_ne_top
    have hd0 : (0 : ℝ) ≤ d := d.2
    have had : a ≤ b * d := by
      rw [div_lt_iff₀ hb] at hd; linarith
    set r : ℕ → ℝ≥0∞ := fun m => ENNReal.ofReal (C * exp (-((M₀ + m : ℕ) * b))) with hr
    have hr0 : Tendsto r atTop (𝓝 0) := by
      rw [← ENNReal.ofReal_zero, ← mul_zero C]
      refine ENNReal.tendsto_ofReal (Tendsto.const_mul _ (tendsto_exp_neg_atTop_nhds_zero.comp ?_))
      exact (tendsto_natCast_atTop_atTop.comp
        (tendsto_atTop_mono (fun m => Nat.le_add_left m M₀) tendsto_id)).atTop_mul_const hb
    have hH := Measure.hausdorffMeasure_le_liminf_sum (d : ℝ) E r hr0 t
      (Eventually.of_forall hdiam) (Eventually.of_forall hcov)
    refine ne_top_of_le_ne_top (ENNReal.ofReal_ne_top (r := C * C ^ (d : ℝ))) (hH.trans ?_)
    refine liminf_le_of_frequently_le' (Frequently.of_forall fun m => ?_)
    set M : ℝ := ((M₀ + m : ℕ) : ℝ) with hM
    have hM0 : 0 ≤ M := Nat.cast_nonneg _
    calc ∑ i, Metric.ediam (t m i) ^ (d : ℝ)
        ≤ ∑ _i : ι m, ENNReal.ofReal ((C * exp (-(M * b))) ^ (d : ℝ)) := by
          refine Finset.sum_le_sum fun i _ => ?_
          rw [← ENNReal.ofReal_rpow_of_nonneg (by positivity) hd0]
          exact ENNReal.rpow_le_rpow (hdiam m i) hd0
      _ = ENNReal.ofReal (Fintype.card (ι m) * (C * exp (-(M * b))) ^ (d : ℝ)) := by
          rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul,
            ENNReal.ofReal_mul (Nat.cast_nonneg _), ENNReal.ofReal_natCast]
      _ ≤ ENNReal.ofReal (C * C ^ (d : ℝ)) := by
          apply ENNReal.ofReal_le_ofReal
          rw [mul_rpow hC (exp_pos _).le, ← exp_mul]
          calc (Fintype.card (ι m) : ℝ) * (C ^ (d : ℝ) * exp (-(M * b) * d))
              ≤ (C * exp (M * a)) * (C ^ (d : ℝ) * exp (-(M * b) * d)) :=
                mul_le_mul_of_nonneg_right (hcard m) (by positivity)
            _ = C * C ^ (d : ℝ) * exp (M * a + -(M * b) * d) := by rw [exp_add]; ring
            _ ≤ C * C ^ (d : ℝ) * 1 := by
                refine mul_le_mul_of_nonneg_left (exp_le_one_iff.2 ?_) (by positivity)
                nlinarith [mul_le_mul_of_nonneg_left had hM0]
            _ = _ := mul_one _
  refine ENNReal.le_of_forall_pos_le_add fun ε hε _ => ?_
  have := key ((a / b).toNNReal + ε) (by
    rw [NNReal.coe_add, Real.coe_toNNReal _ (div_nonneg ha hb.le)]
    exact lt_add_of_pos_right _ hε)
  rwa [ENNReal.coe_add] at this

/-- The translate of a history: `(S_r G)(x) = G(x+r) - G(r)`. -/
def shift (r : ℝ) (G : C(ℝ, ℝ)) : C(ℝ, ℝ) := ⟨fun x => G (x + r) - G r, by fun_prop⟩

/-- NOLIMIT.md 4.3 Step 1: a compact invariant set without nondecreasing elements has a uniform
    window of decrease, also on a neighborhood `O`. -/
theorem uniform_decrease {Ω : Set C(ℝ, ℝ)} (hc : IsCompact Ω)
    (hinv : ∀ G ∈ Ω, ∀ r, shift r G ∈ Ω) (hmono : ∀ G ∈ Ω, ¬ Monotone G) :
    ∃ N : ℕ, ∃ O : Set C(ℝ, ℝ), IsOpen O ∧ Ω ⊆ O ∧ ∀ G ∈ O,
      ∃ η ∈ Icc (1 + 1 / ((N : ℝ) + 1)) (N + 2),
        G (-log (η - 1)) < G (-log η) - 1 / (N + 1) := by
  -- each element has one strict decrease
  have key : ∀ G ∈ Ω, ∃ η : ℝ, 1 < η ∧ G (-log (η - 1)) < G (-log η) := by
    intro G hG
    by_contra hcon
    push Not at hcon
    obtain ⟨H, hH, φ, hφ, hlim⟩ :=
      hc.tendsto_subseq (x := fun j : ℕ => shift (-log ((j : ℝ) + 1)) G) fun j => hinv G hG _
    refine hmono H hH fun p q hpq => ?_
    rcases hpq.eq_or_lt with rfl | hpq
    · rfl
    set x := exp (-p) with hx
    set x' := exp (-q) with hx'
    have hx'0 : 0 < x' := exp_pos _
    have hxx : x' < x := exp_lt_exp.2 (by linarith)
    set J : ℕ → ℝ := fun n => (φ n : ℝ) + 1 with hJ
    have hJ0 : ∀ n, 0 < J n := fun n => by positivity
    have hJt : Tendsto J atTop atTop :=
      tendsto_atTop_add_const_right _ _ (tendsto_natCast_atTop_atTop.comp hφ.tendsto_atTop)
    set i : ℕ → ℕ := fun n => ⌊(x - x') * J n⌋₊
    have hi : Tendsto (fun n => (i n : ℝ) / J n) atTop (𝓝 (x - x')) :=
      (tendsto_nat_floor_mul_div_atTop (by linarith)).comp hJt
    have harg : Tendsto (fun n => -log (x - i n / J n)) atTop (𝓝 q) := by
      have e : -log (x - (x - x')) = q := by rw [sub_sub_cancel, hx', log_exp, neg_neg]
      rw [← e]
      exact ((tendsto_const_nhds.sub hi).log (by rw [sub_sub_cancel]; exact hx'0.ne')).neg
    have hev := (ContinuousEval.continuous_eval.tendsto
      (H, q)).comp (hlim.prodMk_nhds harg)
    have hp : Tendsto (fun n => shift (-log (J n)) G p) atTop (𝓝 (H p)) :=
      ((ContinuousEval.continuous_eval.tendsto (H, p)).comp
        (hlim.prodMk_nhds tendsto_const_nhds)).congr fun n => by simp [hJ]
    have hev' : Tendsto (fun n => shift (-log (J n)) G (-log (x - i n / J n))) atTop (𝓝 (H q)) :=
      hev.congr fun _ => rfl
    refine le_of_tendsto_of_tendsto' hp hev' fun n => ?_
    -- `k(Jx - i) ≥ k(Jx)` by `i` unit steps
    have hin : (i n : ℝ) ≤ (x - x') * J n := Nat.floor_le (mul_nonneg (by linarith) (hJ0 n).le)
    have h0 : 0 < J n * x' := mul_pos (hJ0 n) hx'0
    have steps : ∀ m ≤ i n, G (-log (J n * x)) ≤ G (-log (J n * x - m)) := by
      intro m
      induction m with
      | zero => simp
      | succ m ih =>
        intro hm
        have hm' : ((m : ℝ) + 1) ≤ i n := by exact_mod_cast hm
        refine (ih (by omega)).trans ?_
        have := hcon (J n * x - m) (by nlinarith)
        rwa [show J n * x - ((m + 1 : ℕ) : ℝ) = J n * x - m - 1 by push_cast; ring]
    have hpos : 0 < x - i n / J n := by
      have : (i n : ℝ) / J n ≤ x - x' := (div_le_iff₀ (hJ0 n)).2 hin
      linarith
    have e1 : -log x + -log (J n) = -log (J n * x) := by
      rw [log_mul (hJ0 n).ne' (by positivity)]; ring
    have e2 : -log (x - i n / J n) + -log (J n) = -log (J n * x - i n) := by
      have : J n * x - i n = J n * (x - i n / J n) := by
        rw [mul_sub, mul_div_cancel₀ _ (hJ0 n).ne']
      rw [this, log_mul (hJ0 n).ne' hpos.ne']; ring
    have ep : -log x = p := by rw [hx, log_exp, neg_neg]
    change G (p + -log (J n)) - G (-log (J n))
      ≤ G (-log (x - i n / J n) + -log (J n)) - G (-log (J n))
    rw [e2, ← ep, e1]
    linarith [steps (i n) le_rfl]
  -- compactness
  let U : ℕ → Set C(ℝ, ℝ) := fun N => {G | ∃ η ∈ Icc (1 + 1 / ((N : ℝ) + 1)) (N + 2),
    G (-log (η - 1)) < G (-log η) - 1 / (N + 1)}
  have hmonoinv : ∀ M N : ℕ, M ≤ N → 1 / ((N : ℝ) + 1) ≤ 1 / (M + 1) := fun M N h =>
    one_div_le_one_div_of_le (by positivity) (by exact_mod_cast Nat.add_le_add_right h 1)
  have hU : Monotone U := by
    rintro M N h G ⟨η, hη, hlt⟩
    have h' : (M : ℝ) ≤ N := by exact_mod_cast h
    exact ⟨η, ⟨by linarith [hη.1, hmonoinv M N h], by linarith [hη.2]⟩,
      by linarith [hmonoinv M N h]⟩
  have hUo : ∀ N, IsOpen (U N) := by
    intro N
    have : U N = ⋃ η ∈ Icc (1 + 1 / ((N : ℝ) + 1)) (N + 2),
        {G : C(ℝ, ℝ) | G (-log (η - 1)) < G (-log η) - 1 / (N + 1)} := by
      ext G; simp [U]
    rw [this]
    exact isOpen_biUnion fun η _ => isOpen_lt (continuous_eval_const _)
      ((continuous_eval_const _).sub continuous_const)
  have hcov : Ω ⊆ ⋃ N, U N := by
    intro G hG
    obtain ⟨η, h1, h2⟩ := key G hG
    have hz := tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)
    obtain ⟨N, hN1, hN2, hN3⟩ := ((hz.eventually_lt_const (sub_pos.2 h1)).and
      ((hz.eventually_lt_const (sub_pos.2 h2)).and
        (tendsto_natCast_atTop_atTop.eventually_ge_atTop η))).exists
    exact mem_iUnion.2 ⟨N, η, ⟨by linarith, by linarith⟩, by linarith⟩
  obtain ⟨N, hN⟩ := hc.elim_directed_cover U hUo hcov hU.directed_le
  exact ⟨N, U N, hUo N, hN, fun G hG => hG⟩

/-- A second coordinate that varies by at most 3 on each fiber costs a factor of at most 7. -/
theorem ncard_range_pair {α β : Type*} (f : α → β) (g : α → ℤ) (hf : (range f).Finite)
    (h : ∀ x y, f x = f y → |g x - g y| ≤ 3) :
    (range fun x => (f x, g x)).Finite ∧
      (range fun x => (f x, g x)).ncard ≤ 7 * (range f).ncard := by
  classical
  have : Fintype (range f) := hf.fintype
  choose rep hrep using fun p : range f => p.2
  let F : Finset (β × ℤ) := Finset.univ.biUnion fun p : range f =>
    (Finset.Icc (g (rep p) - 3) (g (rep p) + 3)).image (Prod.mk p.1)
  have hsub : (range fun x => (f x, g x)) ⊆ F := by
    rintro _ ⟨x, rfl⟩
    simp only [F, Finset.coe_biUnion, Finset.coe_univ, mem_univ, iUnion_true, mem_iUnion,
      Finset.coe_image, mem_image, Finset.coe_Icc]
    refine ⟨⟨f x, mem_range_self x⟩, g x, ?_, rfl⟩
    have := abs_le.1 (h x _ (hrep ⟨f x, mem_range_self x⟩).symm)
    constructor <;> omega
  refine ⟨F.finite_toSet.subset hsub, (ncard_le_ncard hsub F.finite_toSet).trans ?_⟩
  rw [ncard_coe_finset, ncard_eq_toFinset_card', toFinset_card]
  refine Finset.card_biUnion_le.trans ?_
  rw [mul_comm, ← Finset.card_univ, ← smul_eq_mul]
  refine Finset.sum_le_card_nsmul _ _ _ fun p _ => Finset.card_image_le.trans ?_
  rw [Int.card_Icc]; omega

universe u in
/-- NOLIMIT.md 4.3 Step 3: the additive constant costs a factor `7^{M/b}`, not entropy. -/
theorem refine_classes {α : Type*} {ι : Type u} [Fintype ι] (κ : α → ι) (g : α → ℝ → ℝ) (M b : ℕ)
    (hM : 1 ≤ M) (hb : 1 ≤ b) {ε c B : ℝ} (hε : 0 ≤ ε) (hc : 0 < c) (hbε : b * ε ≤ c / 4)
    (hB : ∀ x, |g x 0| ≤ B)
    (hκ : ∀ x y, κ x = κ y → ∀ j < M, ∀ t ∈ Icc (j : ℝ) (j + 1),
      |(g x t - g x j) - (g y t - g y j)| ≤ ε) :
    ∃ (ι' : Type u) (_ : Fintype ι') (κ' : α → ι'),
      Fintype.card ι' ≤ Fintype.card ι * (⌊B / (c / 4)⌋ - ⌊-B / (c / 4)⌋ + 1).toNat * 7 ^ (M / b) ∧
      ∀ x y, κ' x = κ' y → ∀ t ∈ Icc (0 : ℝ) M, |g x t - g y t| ≤ c := by
  have hc4 : 0 < c / 4 := by positivity
  set r : α → ℕ → ℤ := fun x j => ⌊g x (j * b : ℕ) / (c / 4)⌋ with hr
  let R : ℕ → α → ι × List ℤ := fun J x => (κ x, (List.range (J + 1)).map (r x))
  -- drift of the difference along one group
  have drift : ∀ x y, κ x = κ y → ∀ i₀ i : ℕ, i₀ ≤ i → i ≤ M →
      |(g x i - g y i) - (g x i₀ - g y i₀)| ≤ (i - i₀ : ℕ) * ε := by
    intro x y h i₀ i hi
    induction i, hi using Nat.le_induction with
    | base => simp
    | succ i hi ih =>
      intro hiM
      have h1 := hκ x y h i (by omega) (i + 1) ⟨by linarith, le_rfl⟩
      have h2 := ih (by omega)
      rw [show i + 1 - i₀ = (i - i₀) + 1 by omega]
      push_cast
      rw [abs_le] at h1 h2 ⊢
      constructor <;> linarith [h1.1, h1.2, h2.1, h2.2]
  have near : ∀ x y, ∀ j, r x j = r y j → |g x (j * b : ℕ) - g y (j * b : ℕ)| ≤ c / 4 := by
    intro x y j h
    have := Int.abs_sub_lt_one_of_floor_eq_floor h
    rw [← sub_div, abs_div, abs_of_pos hc4, div_lt_one hc4] at this
    exact this.le
  have count : ∀ J ≤ M / b, (range (R J)).Finite ∧ (range (R J)).ncard ≤
      Fintype.card ι * (⌊B / (c / 4)⌋ - ⌊-B / (c / 4)⌋ + 1).toNat * 7 ^ J := by
    intro J
    induction J with
    | zero =>
      intro _
      have hsub : range (R 0) ⊆ (fun p : ι × ℤ => (p.1, [p.2])) ''
          (univ ×ˢ (Finset.Icc ⌊-B / (c / 4)⌋ ⌊B / (c / 4)⌋ : Set ℤ)) := by
        rintro _ ⟨x, rfl⟩
        refine ⟨(κ x, r x 0), ⟨mem_univ _, ?_⟩, by simp [R]⟩
        have h0 := abs_le.1 (hB x)
        simp only [Finset.coe_Icc, hr, zero_mul, Nat.cast_zero]
        exact ⟨Int.floor_le_floor (by gcongr; exact h0.1),
          Int.floor_le_floor (by gcongr; exact h0.2)⟩
      have hfin := (finite_univ (α := ι)).prod
        (Finset.Icc ⌊-B / (c / 4)⌋ ⌊B / (c / 4)⌋).finite_toSet
      refine ⟨(hfin.image _).subset hsub,
        (ncard_le_ncard hsub (hfin.image _)).trans ((ncard_image_le hfin).trans ?_)⟩
      rw [ncard_prod, ncard_univ, Nat.card_eq_fintype_card, ncard_coe_finset, Int.card_Icc,
        pow_zero, mul_one]
      exact le_of_eq (by congr 2; omega)
    | succ J ih =>
      intro hJ
      obtain ⟨hfin, hcard⟩ := ih (by omega)
      have hstep : ∀ x y, R J x = R J y → |r x (J + 1) - r y (J + 1)| ≤ 3 := by
        intro x y h
        obtain ⟨hk, hl⟩ := Prod.mk.inj h
        have hrJ : r x J = r y J := List.map_inj_left.1 hl J (List.mem_range.2 (by omega))
        have h1 := near x y J hrJ
        have hJM : (J + 1) * b ≤ M := (Nat.le_div_iff_mul_le hb).1 hJ
        have hmul : (J + 1) * b = J * b + b := by ring
        have h2 := drift x y hk (J * b) ((J + 1) * b) (by omega) hJM
        rw [show (J + 1) * b - J * b = b by omega] at h2
        have h3 : |g x ((J + 1) * b : ℕ) - g y ((J + 1) * b : ℕ)| ≤ 2 * (c / 4) := by
          rw [abs_le] at h1 h2 ⊢
          constructor <;> linarith [h1.1, h1.2, h2.1, h2.2]
        set u := g x ((J + 1) * b : ℕ) / (c / 4) with hu
        set v := g y ((J + 1) * b : ℕ) / (c / 4) with hv
        have huv : |u - v| ≤ 2 := by
          rw [hu, hv, ← sub_div, abs_div, abs_of_pos hc4, div_le_iff₀ hc4]; exact h3
        rw [abs_le] at huv ⊢
        have a1 : ⌊u⌋ ≤ ⌊v + (2 : ℤ)⌋ := Int.floor_le_floor (by push_cast; linarith [huv.2])
        have a2 : ⌊v⌋ ≤ ⌊u + (2 : ℤ)⌋ := Int.floor_le_floor (by push_cast; linarith [huv.1])
        rw [Int.floor_add_intCast] at a1 a2
        show -3 ≤ ⌊u⌋ - ⌊v⌋ ∧ ⌊u⌋ - ⌊v⌋ ≤ 3
        omega
      obtain ⟨hf2, hc2⟩ := ncard_range_pair (R J) (fun x => r x (J + 1)) hfin hstep
      have hsub : range (R (J + 1)) = (fun p : (ι × List ℤ) × ℤ => (p.1.1, p.1.2 ++ [p.2])) ''
          range (fun x => (R J x, r x (J + 1))) := by
        rw [← range_comp]; congr 1; funext x
        simp [R, List.range_succ (n := J + 1)]
      rw [hsub]
      refine ⟨hf2.image _, (ncard_image_le hf2).trans (hc2.trans ?_)⟩
      rw [pow_succ]
      calc 7 * (range (R J)).ncard ≤ 7 * _ := Nat.mul_le_mul_left 7 hcard
        _ = _ := by ring
  obtain ⟨hfin, hcard⟩ := count (M / b) le_rfl
  have : Fintype (range (R (M / b))) := hfin.fintype
  refine ⟨range (R (M / b)), this, rangeFactorization (R (M / b)), ?_, ?_⟩
  · rwa [← Nat.card_eq_fintype_card, Nat.card_coe_set_eq]
  intro x y h t ht
  obtain ⟨hk, hl⟩ := Prod.mk.inj (Subtype.ext_iff.1 h)
  set i := min ⌊t⌋₊ (M - 1) with hi
  set j := i / b with hj
  have hiM : i < M := by omega
  have hit : (i : ℝ) ≤ t := (Nat.cast_le.2 (min_le_left _ _)).trans (Nat.floor_le ht.1)
  have hti : t ≤ i + 1 := by
    rcases le_total ⌊t⌋₊ (M - 1) with h' | h'
    · rw [hi, min_eq_left h']; exact (Nat.lt_floor_add_one t).le
    · rw [hi, min_eq_right h']
      rw [Nat.cast_sub hM]; push_cast; linarith [ht.2]
  have hjJ : j ≤ M / b := Nat.div_le_div_right hiM.le
  have hrj : r x j = r y j := List.map_inj_left.1 hl j (List.mem_range.2 (by omega))
  have hjb : j * b ≤ i := Nat.div_mul_le_self i b
  have hlt : i - j * b < b := by
    have h1 := Nat.mod_add_div' i b
    have h2 := Nat.mod_lt i (show 0 < b by omega)
    rw [← hj] at h1
    omega
  have h1 := near x y j hrj
  have h2 := drift x y hk (j * b) i hjb hiM.le
  have h3 := hκ x y hk i hiM t ⟨hit, hti⟩
  have h4 : ((i - j * b : ℕ) : ℝ) * ε + ε ≤ c / 4 := by
    have : ((i - j * b : ℕ) : ℝ) + 1 ≤ b := by exact_mod_cast hlt
    nlinarith
  rw [abs_le] at h1 h2 h3 ⊢
  constructor <;> linarith [h1.1, h1.2, h2.1, h2.2, h3.1, h3.2]

/-- The history `g_s(ℓ) = K_c(V - e^{-ℓ}; s)` of NOLIMIT.md 4.1. -/
noncomputable def hist (V : ℝ → ℝ) (K : ℝ → ℝ → ℝ) (s ℓ : ℝ) : ℝ := K (V s - exp (-ℓ)) s

variable {S : Set ℝ} {V : ℝ → ℝ} {K : ℝ → ℝ → ℝ}

/-- NOLIMIT.md 4.3 Step 4: two labels in one class are not at a distance in the middle range. -/
theorem separation (h : Line S V K) {s s' : ℝ} (hs : s ∈ S) (hs' : s' ∈ S) (hlt : s < s')
    (hK : ∀ y, 0 ≤ y → y < V s → 0 ≤ K y s)
    {Q c : ℝ} (hQ : 1 < Q) (hc : 0 < c) {n M : ℕ} (hn : exp (-n) ≤ V s)
    (hw : ∀ τ, 0 < τ → τ ≤ exp (-n) → ∃ η ∈ Icc (1 + 1 / Q) Q,
      K (V s - τ * (η - 1)) s ≤ K (V s - τ * η) s - 2 * c)
    (hclose : ∀ ℓ ∈ Icc (n : ℝ) (n + M), |hist V K s ℓ - hist V K s' ℓ| ≤ c)
    (h1 : Q * exp (-(n + M)) ≤ V s - V s') (h2 : V s - V s' ≤ exp (-n) / Q) : False := by
  set τ := V s - V s' with hτdef
  have hQ0 : 0 < Q := by linarith
  have hτ : 0 < τ := sub_pos.2 (h.strictAntiOn hs hs' hlt)
  have h2' : τ * Q ≤ exp (-n) := (le_div_iff₀ hQ0).1 h2
  have hτn : τ ≤ exp (-n) := le_trans (le_mul_of_one_le_right hτ.le hQ.le) h2'
  obtain ⟨η, hη, hdec⟩ := hw τ hτ hτn
  have hη1 : 1 / Q ≤ η - 1 := by linarith [hη.1]
  have hη10 : 0 < η - 1 := lt_of_lt_of_le (by positivity) hη1
  have hρ : exp (-(n + M)) ≤ τ * (η - 1) := by
    have a : exp (-(n + M)) ≤ τ * (1 / Q) := by
      rw [mul_one_div, le_div_iff₀ hQ0]; linarith [h1, mul_comm Q (exp (-((n : ℝ) + M)))]
    exact a.trans (mul_le_mul_of_nonneg_left hη1 hτ.le)
  have hηn : τ * η ≤ exp (-n) := (mul_le_mul_of_nonneg_left hη.2 hτ.le).trans h2'
  have hsplit : τ * η = τ * (η - 1) + τ := by ring
  have hmem : ∀ d, exp (-(n + M)) ≤ d → d ≤ exp (-n) → -log d ∈ Icc (n : ℝ) (n + M) := by
    intro d a b
    have d0 : 0 < d := (exp_pos _).trans_le a
    have a' := log_le_log (exp_pos _) a
    have b' := log_le_log d0 b
    rw [log_exp] at a' b'
    constructor <;> linarith
  have e := hclose _ (hmem _ hρ (by linarith))
  have d0 : 0 < τ * (η - 1) := mul_pos hτ hη10
  simp only [hist, neg_neg, exp_log d0] at e
  set y := V s - τ * η with hy
  have ey : V s' - τ * (η - 1) = y := by rw [hy, hτdef]; ring
  rw [ey, abs_le] at e
  have hy0 : 0 ≤ y := by linarith
  have hys : y < V s := by linarith [mul_pos hτ (show 0 < η by linarith)]
  have hys' : y < V s' := by rw [← ey]; linarith
  have := h.K_le hs hs' hlt hy0 hys hys' (hK y hy0 hys)
  linarith [e.1]

/-- NOLIMIT.md 4.3 Step 5: close labels in one growth class give close amplitudes. -/
theorem amplitude_close (h : Line S V K) {s s' y : ℝ} (hs : s ∈ S) (hs' : s' ∈ S) (hlt : s < s')
    (hy0 : 0 ≤ y) (hy : y < V s) (hy' : y < V s') : s' - s ≤ s' * exp (-K y s) := by
  have h0 := h.s_pos s hs
  have h0' := h.s_pos s' hs'
  have h1 := h.order s hs s' hs' hlt y hy0 hy hy'
  have h2 : (1 - exp (-K y s')) / s' ^ 2 ≤ 1 / s' ^ 2 := by
    gcongr; linarith [exp_pos (-K y s')]
  have h3 := h1.trans h2
  rw [div_le_iff₀ (by positivity), one_div_mul_eq_div, ] at h3
  have h4 : (1 - exp (-K y s)) * s' ^ 2 ≤ s ^ 2 := by
    have := (le_div_iff₀ (pow_pos h0' 2)).1 h3
    exact this
  -- `(s' - s)/s' ≤ 1 - (s/s')²`
  have h5 : (s' - s) * s' ≤ s' ^ 2 - s ^ 2 := by nlinarith
  have h6 : (s' - s) * s' ≤ (s' * exp (-K y s)) * s' := by nlinarith
  exact le_of_mul_le_mul_right h6 h0'

/-- One countable piece `𝓔_n` of NOLIMIT.md 4.3 Step 2, with all its uniform constants. -/
structure Piece (S : Set ℝ) (V : ℝ → ℝ) (K : ℝ → ℝ → ℝ) (O : Set C(ℝ, ℝ)) (n : ℕ)
    (R Smax B h : ℝ) : Prop extends Line S V K where
  K_nonneg : ∀ s ∈ S, ∀ y, 0 ≤ y → y < V s → 0 ≤ K y s
  /-- (B), only continuity is used here. -/
  hist_cont : ∀ s ∈ S, Continuous (hist V K s)
  /-- the translates of the history are in the neighborhood of `Ω` after `n`. -/
  translates : ∀ s ∈ S, ∀ H : C(ℝ, ℝ), ⇑H = hist V K s → ∀ ℓ, (n : ℝ) ≤ ℓ → shift ℓ H ∈ O
  V_ge : ∀ s ∈ S, exp (-n) ≤ V s
  V_le : ∀ s ∈ S, V s ≤ R
  s_le : ∀ s ∈ S, s ≤ Smax
  start : ∀ s ∈ S, |hist V K s n| ≤ B
  /-- consequence of entropy `≤ h`: few classes of increments on unit blocks of `[n, n+M]`. -/
  cover : ∀ κ > 0, ∀ ε > 0, ∃ C : ℝ, ∀ᶠ M : ℕ in atTop,
    ∃ (ι : Type) (_ : Fintype ι) (cls : S → ι), (Fintype.card ι : ℝ) ≤ C * exp (M * (h + κ)) ∧
      ∀ x y : S, cls x = cls y → ∀ j < M, ∀ t ∈ Icc (j : ℝ) (j + 1),
        |(hist V K x (n + t) - hist V K x (n + j)) -
          (hist V K y (n + t) - hist V K y (n + j))| ≤ ε

/-- **NOLIMIT.md Theorem 2** for one piece. (Countably many pieces: `dimH_iUnion`.) -/
theorem entropy_bound {Ω : Set C(ℝ, ℝ)} (hc : IsCompact Ω)
    (hinv : ∀ G ∈ Ω, ∀ r, shift r G ∈ Ω) (hmono : ∀ G ∈ Ω, ¬ Monotone G) :
    ∃ O : Set C(ℝ, ℝ), IsOpen O ∧ Ω ⊆ O ∧
      ∀ (S : Set ℝ) (V : ℝ → ℝ) (K : ℝ → ℝ → ℝ) (n : ℕ) (R Smax B h : ℝ), 0 ≤ h →
      Piece S V K O n R Smax B h →
      dimH (V '' S) ≤ ENNReal.ofReal h ∧
      ∀ β C₀ : ℝ, 0 < β →
        (∀ s ∈ S, ∀ y, y < V s → V s - y ≤ exp (-n) → β * log (1 / (V s - y)) - C₀ ≤ K y s) →
        dimH S ≤ ENNReal.ofReal (h / β) := by
  obtain ⟨N, O, hO, hΩO, hdec⟩ := uniform_decrease hc hinv hmono
  refine ⟨O, hO, hΩO, fun S V K n R Smax B h hh P => ?_⟩
  set Q : ℝ := N + 2 with hQdef
  set c : ℝ := 1 / (2 * (N + 1)) with hcdef
  have hN : (0 : ℝ) ≤ N := Nat.cast_nonneg _
  have hQ : 1 < Q := by linarith
  have hQ0 : 0 < Q := by linarith
  have hc0 : 0 < c := by positivity
  have h2c : 2 * c = 1 / (N + 1) := by rw [hcdef]; field_simp
  set δ : ℝ := exp (-n) / Q with hδ
  have hδ0 : 0 < δ := by positivity
  -- the window of decrease at every scale
  have hw : ∀ s ∈ S, ∀ τ, 0 < τ → τ ≤ exp (-n) → ∃ η ∈ Icc (1 + 1 / Q) Q,
      K (V s - τ * (η - 1)) s ≤ K (V s - τ * η) s - 2 * c := by
    intro s hs τ hτ hτn
    have hℓ : (n : ℝ) ≤ -log τ := by
      have := log_le_log hτ hτn; rw [log_exp] at this; linarith
    obtain ⟨η, hη, hlt⟩ := hdec _
      (P.translates s hs ⟨_, P.hist_cont s hs⟩ rfl (-log τ) hℓ)
    have hη0 : 0 < η - 1 := by
      have : (0 : ℝ) < 1 / (N + 1) := by positivity
      linarith [hη.1]
    have e : ∀ u : ℝ, 0 < u → exp (-(-log u + -log τ)) = τ * u := by
      intro u hu
      rw [show -(-log u + -log τ) = log τ + log u by ring, exp_add, exp_log hτ, exp_log hu]
    have hQN : 1 / Q ≤ 1 / ((N : ℝ) + 1) := one_div_le_one_div_of_le (by positivity) (by linarith)
    refine ⟨η, ⟨by linarith [hη.1], hη.2⟩, ?_⟩
    simp only [shift, ContinuousMap.coe_mk, hist] at hlt
    rw [e _ hη0, e η (by linarith)] at hlt
    rw [h2c]; linarith
  -- the covers
  have main : ∀ κ > 0, ∃ C : ℝ, 0 ≤ C ∧ ∀ᶠ M : ℕ in atTop, ∃ (ι : Type) (_ : Fintype ι)
      (p : S → ι), (Fintype.card ι : ℝ) ≤ C * exp (M * (h + 2 * κ)) ∧
      ∀ x y : S, p x = p y → |V x - V y| < Q * exp (-(n + M)) := by
    intro κ hκ
    obtain ⟨b, hb⟩ := exists_nat_ge (log 7 / κ)
    have h7 : 0 < log 7 := log_pos (by norm_num)
    have hb1 : 1 ≤ b := by
      have : (0 : ℝ) < b := lt_of_lt_of_le (by positivity) hb
      exact_mod_cast this
    have hb0 : (0 : ℝ) < b := by exact_mod_cast hb1
    set ε : ℝ := c / (4 * b) with hεdef
    have hε : 0 < ε := by positivity
    obtain ⟨C, hC⟩ := P.cover κ hκ ε hε
    set A : ℕ := (⌊B / (c / 4)⌋ - ⌊-B / (c / 4)⌋ + 1).toNat with hA
    set F : Finset ℤ := Finset.Icc 0 ⌊R / δ⌋ with hF
    refine ⟨max C 0 * A * F.card, by positivity, ?_⟩
    filter_upwards [hC, eventually_ge_atTop 1] with M ⟨ι, _, cls, hcard, hcls⟩ hM
    obtain ⟨ι', _, κ', hcard', hclose⟩ := refine_classes (α := S) cls
      (fun x t => hist V K x (n + t)) M b hM hb1 hε.le hc0 (B := B)
      (by rw [hεdef]; exact le_of_eq (by field_simp))
      (fun x => by simpa using P.start x x.2) hcls
    have hfl : ∀ x : S, ⌊V x / δ⌋ ∈ F := by
      intro x
      have := P.V_pos x x.2
      rw [hF, Finset.mem_Icc]
      exact ⟨Int.floor_nonneg.2 (by positivity),
        Int.floor_le_floor (by gcongr; exact P.V_le x x.2)⟩
    refine ⟨ι' × F, inferInstance, fun x => (κ' x, ⟨_, hfl x⟩), ?_, ?_⟩
    · have h7M : ((7 : ℝ)) ^ (M / b) ≤ exp (M * κ) := by
        rw [← exp_log (show (0 : ℝ) < 7 by norm_num), ← exp_natCast_mul]
        apply exp_le_exp.2
        have : ((M / b : ℕ) : ℝ) ≤ M / b := Nat.cast_div_le
        calc ((M / b : ℕ) : ℝ) * log 7 ≤ M / b * log 7 := by gcongr
          _ ≤ M * κ := by
              rw [div_le_iff₀ hκ] at hb
              rw [div_mul_eq_mul_div, div_le_iff₀ hb0]
              nlinarith [mul_le_mul_of_nonneg_left hb (Nat.cast_nonneg (α := ℝ) M)]
      have hcard'' : (Fintype.card ι' : ℝ) ≤ Fintype.card ι * A * 7 ^ (M / b) := by
        exact_mod_cast hcard'
      have hι : (Fintype.card ι : ℝ) ≤ max C 0 * exp (M * (h + κ)) :=
        hcard.trans (mul_le_mul_of_nonneg_right (le_max_left _ _) (exp_pos _).le)
      rw [Fintype.card_prod, Fintype.card_coe]
      push_cast
      calc (Fintype.card ι' : ℝ) * F.card
          ≤ (max C 0 * exp (M * (h + κ))) * A * exp (M * κ) * F.card := by
            refine mul_le_mul_of_nonneg_right (hcard''.trans ?_) (Nat.cast_nonneg _)
            exact mul_le_mul (mul_le_mul_of_nonneg_right hι (Nat.cast_nonneg _)) h7M
              (by positivity) (by positivity)
        _ = max C 0 * A * F.card * exp (M * (h + 2 * κ)) := by
            rw [show (M : ℝ) * (h + 2 * κ) = M * (h + κ) + M * κ by ring, exp_add]; ring
    · intro x y e
      obtain ⟨e1, e2⟩ := Prod.mk.inj e
      have hfloor : |V x - V y| < δ := by
        have := Int.abs_sub_lt_one_of_floor_eq_floor (Subtype.ext_iff.1 e2)
        rwa [← sub_div, abs_div, abs_of_pos hδ0, div_lt_one hδ0] at this
      have one : ∀ x y : S, (x : ℝ) < y → κ' x = κ' y → |V x - V y| < δ →
          |V x - V y| < Q * exp (-(n + M)) := by
        intro x y hlt e1 hfloor
        have hpos : 0 < V x - V y := sub_pos.2 (P.toLine.strictAntiOn x.2 y.2 hlt)
        rw [abs_of_pos hpos] at hfloor ⊢
        by_contra hge
        refine separation P.toLine x.2 y.2 hlt (P.K_nonneg x x.2) hQ hc0 (P.V_ge x x.2)
          (hw x x.2) (fun ℓ hℓ => ?_) (not_lt.1 hge) hfloor.le
        have := hclose x y e1 (ℓ - n) ⟨by linarith [hℓ.1], by linarith [hℓ.2]⟩
        simpa using this
      rcases lt_trichotomy (x : ℝ) y with hlt | heq | hlt
      · exact one x y hlt e1 hfloor
      · rw [heq, sub_self, abs_zero]; positivity
      · rw [abs_sub_comm] at hfloor ⊢
        exact one y x hlt e1.symm hfloor
  have limit : ∀ (d : ℝ≥0∞) (β : ℝ), 0 < β →
      (∀ κ > 0, d ≤ ENNReal.ofReal ((h + 2 * κ) / β)) → d ≤ ENNReal.ofReal (h / β) := by
    intro d β hβ H
    refine ge_of_tendsto (x := 𝓝[>] (0 : ℝ)) ?_ (eventually_mem_nhdsWithin.mono H)
    refine ENNReal.tendsto_ofReal (tendsto_nhdsWithin_of_tendsto_nhds ?_)
    have : Continuous fun κ : ℝ => (h + 2 * κ) / β := by fun_prop
    simpa using this.tendsto 0
  have hρ : ∀ M : ℕ, Q * exp (-(n + M)) = Q * exp (-n) * exp (-M) := fun M => by
    rw [neg_add, exp_add]; ring
  constructor
  · rw [← div_one h]
    refine limit _ 1 one_pos fun κ hκ => ?_
    obtain ⟨C, hC0, hC⟩ := main κ hκ
    set D := max C (Q * exp (-n)) with hD
    refine dimH_le_of_covers (C := D) (by linarith) one_pos (hC0.trans (le_max_left _ _)) ?_
    filter_upwards [hC] with M ⟨ι, _, p, hcard, hclose⟩
    refine ⟨ι, inferInstance, fun i => V '' (Subtype.val '' (p ⁻¹' {i})), ?_, fun i => ?_,
      hcard.trans (mul_le_mul_of_nonneg_right (le_max_left _ _) (exp_pos _).le)⟩
    · rintro _ ⟨s, hs, rfl⟩
      exact mem_iUnion.2 ⟨p ⟨s, hs⟩, s, ⟨⟨s, hs⟩, rfl, rfl⟩, rfl⟩
    · refine Metric.ediam_le_of_forall_dist_le ?_
      rintro _ ⟨_, ⟨x, hx, rfl⟩, rfl⟩ _ ⟨_, ⟨y, hy, rfl⟩, rfl⟩
      rw [Real.dist_eq, mul_one]
      refine (hclose x y (hx.trans hy.symm)).le.trans ?_
      rw [hρ]
      exact mul_le_mul_of_nonneg_right (le_max_right _ _) (exp_pos _).le
  · intro β C₀ hβ hgrow
    refine limit _ β hβ fun κ hκ => ?_
    obtain ⟨C, hC0, hC⟩ := main κ hκ
    set Sm := max Smax 0 with hSm
    set E := Sm * exp C₀ * (2 * Q * exp (-n)) ^ β with hE
    set D := max C E with hD
    refine dimH_le_of_covers (C := D) (by linarith) hβ (hC0.trans (le_max_left _ _)) ?_
    have hsmall : ∀ᶠ M : ℕ in atTop, 2 * Q * exp (-M) ≤ 1 := by
      have : Tendsto (fun M : ℕ => 2 * Q * exp (-M)) atTop (𝓝 (2 * Q * 0)) :=
        (tendsto_exp_neg_atTop_nhds_zero.comp tendsto_natCast_atTop_atTop).const_mul _
      rw [mul_zero] at this
      exact this.eventually_le_const one_pos
    filter_upwards [hC, hsmall] with M ⟨ι, _, p, hcard, hclose⟩ hM
    set ρ := Q * exp (-(n + M)) with hρd
    have hρ0 : 0 < ρ := by positivity
    have h2ρ : 2 * ρ ≤ exp (-n) := by
      rw [hρd, hρ]
      nlinarith [mul_le_mul_of_nonneg_left hM (exp_pos (-n : ℝ)).le]
    refine ⟨ι, inferInstance, fun i => Subtype.val '' (p ⁻¹' {i}), ?_, fun i => ?_,
      hcard.trans (mul_le_mul_of_nonneg_right (le_max_left _ _) (exp_pos _).le)⟩
    · intro s hs
      exact mem_iUnion.2 ⟨p ⟨s, hs⟩, ⟨s, hs⟩, rfl, rfl⟩
    · refine Metric.ediam_le_of_forall_dist_le ?_
      have one : ∀ x y : S, (x : ℝ) < y → p x = p y → (y : ℝ) - x ≤ D * exp (-(M * β)) := by
        intro x y hlt e
        have hV := hclose x y e
        rw [abs_lt] at hV
        set z := V x - 2 * ρ with hz
        have hz0 : 0 ≤ z := by have := P.V_ge x x.2; linarith
        have hzx : z < V x := by linarith
        have hzy : z < V y := by linarith [hV.2]
        have e1 := amplitude_close P.toLine x.2 y.2 hlt hz0 hzx hzy
        have e2 := hgrow x x.2 z hzx (by linarith)
        rw [show V x - z = 2 * ρ by ring, one_div, log_inv] at e2
        have e3 : exp (-K z x) ≤ exp C₀ * (2 * ρ) ^ β := by
          rw [rpow_def_of_pos (by positivity), ← exp_add]
          apply exp_le_exp.2; linarith
        have e4 : (2 * ρ) ^ β = (2 * Q * exp (-n)) ^ β * exp (-(M * β)) := by
          rw [show 2 * ρ = (2 * Q * exp (-n)) * exp (-M) by rw [hρd, hρ]; ring,
            mul_rpow (by positivity) (exp_pos _).le, ← exp_mul, neg_mul]
        have hy0 := P.s_pos y y.2
        have hySm : (y : ℝ) ≤ Sm := (P.s_le y y.2).trans (le_max_left _ _)
        calc (y : ℝ) - x ≤ y * exp (-K z x) := e1
          _ ≤ Sm * (exp C₀ * (2 * ρ) ^ β) :=
              mul_le_mul hySm e3 (exp_pos _).le (le_max_right _ _)
          _ = E * exp (-(M * β)) := by rw [e4, hE]; ring
          _ ≤ D * exp (-(M * β)) := mul_le_mul_of_nonneg_right (le_max_right _ _) (exp_pos _).le
      rintro _ ⟨x, hx, rfl⟩ _ ⟨y, hy, rfl⟩
      have hD0 : 0 ≤ D * exp (-(M * β)) := mul_nonneg (hC0.trans (le_max_left _ _)) (exp_pos _).le
      rw [Real.dist_eq]
      rcases lt_trichotomy (x : ℝ) y with hlt | heq | hlt
      · rw [abs_sub_comm, abs_of_pos (sub_pos.2 hlt)]
        exact one x y hlt (hx.trans hy.symm)
      · rw [heq, sub_self, abs_zero]; exact hD0
      · rw [abs_of_pos (sub_pos.2 hlt)]
        exact one y x hlt (hy.trans hx.symm)

end Countable1

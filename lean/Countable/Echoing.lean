/-
Theorem 1 of feedback/SHARP2.md, abstract form.
`s` is the amplitude, `y` the cone label, `V s = v_*(s)` the first singular label,
`K y s = K_c(y; s)` the central blueshift. `S` is the set of amplitudes of the theorem.
-/
import Mathlib

open Filter Set Real
open scoped Topology

namespace Countable1

/-- The inputs (X) and (E_c) of SHARP2.md 2.2 on one line. -/
structure Line (S : Set ℝ) (V : ℝ → ℝ) (K : ℝ → ℝ → ℝ) : Prop where
  /-- 2.2: amplitudes `s·h` with `s > 0`. -/
  s_pos : ∀ s ∈ S, 0 < s
  /-- The first singular label is positive. -/
  V_pos : ∀ s ∈ S, 0 < V s
  /-- (X): the central blueshift is unbounded before the singular ray. -/
  blowup : ∀ s ∈ S, ∀ B : ℝ, ∃ y, 0 ≤ y ∧ y < V s ∧ B < K y s
  /-- (E_c): `(1 - exp(-K_c))/s²` is nondecreasing in `s` while the ray arrives. -/
  order : ∀ s ∈ S, ∀ s' ∈ S, s < s' → ∀ y, 0 ≤ y → y < V s → y < V s' →
    (1 - exp (-K y s)) / s ^ 2 ≤ (1 - exp (-K y s')) / s' ^ 2

/-- SHARP2.md 3.1 with the referee's condition (REVIEW_SIX.md 2.2). `k s` is the profile of `s`. -/
structure Echoing (S : Set ℝ) (V : ℝ → ℝ) (K : ℝ → ℝ → ℝ) (ρ β : ℝ) (k : ℝ → ℝ → ℝ) : Prop where
  /-- Profile continuity (C¹ is not needed). -/
  cont : ∀ s ∈ S, ContinuousOn (k s) (Ioi 0)
  /-- (3.1): `k(ρη) = k(η) + β log(1/ρ)`, the same `ρ, β` for all of `S`. -/
  period : ∀ s ∈ S, ∀ η, 0 < η → k s (ρ * η) = k s η + β * log (1 / ρ)
  /-- 3.1: the profile is not nonincreasing. -/
  nonmono : ∀ s ∈ S, ∃ η₁ η₂, 0 < η₁ ∧ η₁ < η₂ ∧ k s η₁ < k s η₂
  /-- "asymptotic": one fixed profile (constant and phase included) with error `o(1)`. -/
  asym : ∀ s ∈ S, Tendsto (fun η => K (V s - η) s - k s η) (𝓝[>] 0) (𝓝 0)

variable {S : Set ℝ} {V : ℝ → ℝ} {K : ℝ → ℝ → ℝ} {ρ β : ℝ} {k : ℝ → ℝ → ℝ}

/-- SHARP2.md Lemma 1, first half. -/
theorem Line.strictAntiOn (h : Line S V K) : StrictAntiOn V S := by
  intro s hs s' hs' hlt
  by_contra hV
  rw [not_lt] at hV
  have h0 := h.s_pos s hs
  have h0' := h.s_pos s' hs'
  have hd : 0 < 1 - s ^ 2 / s' ^ 2 := by
    have : s ^ 2 < s' ^ 2 := by nlinarith
    rw [sub_pos, div_lt_one (by positivity)]; exact this
  obtain ⟨y, hy0, hy, hK⟩ := h.blowup s hs (-log (1 - s ^ 2 / s' ^ 2))
  have h1 := h.order s hs s' hs' hlt y hy0 hy (hy.trans_le hV)
  have h2 : (1 - exp (-K y s')) / s' ^ 2 < 1 / s' ^ 2 := by
    gcongr; linarith [exp_pos (-K y s')]
  have h3 := h1.trans_lt h2
  rw [div_lt_iff₀ (by positivity)] at h3
  have h4 : 1 - s ^ 2 / s' ^ 2 < exp (-K y s) := by
    have e : 1 / s' ^ 2 * s ^ 2 = s ^ 2 / s' ^ 2 := by ring
    linarith
  have h5 := log_lt_log hd h4
  rw [log_exp] at h5
  linarith

/-- (E_c) gives the order of `K` only where `K ≥ 0`. -/
theorem Line.K_le (h : Line S V K) {s s' y : ℝ} (hs : s ∈ S) (hs' : s' ∈ S) (hlt : s < s')
    (hy0 : 0 ≤ y) (hy : y < V s) (hy' : y < V s') (hK : 0 ≤ K y s) : K y s ≤ K y s' := by
  have h0 := h.s_pos s hs
  have h1 := h.order s hs s' hs' hlt y hy0 hy hy'
  have hn : 0 ≤ 1 - exp (-K y s) := by
    have : exp (-K y s) ≤ 1 := exp_le_one_iff.2 (by linarith)
    linarith
  have h2 : (1 - exp (-K y s)) / s' ^ 2 ≤ (1 - exp (-K y s)) / s ^ 2 := by
    gcongr
  have h3 := h2.trans h1
  rw [div_le_div_iff_of_pos_right (pow_pos (h.s_pos s' hs') 2)] at h3
  have : exp (-K y s') ≤ exp (-K y s) := by linarith
  have := exp_le_exp.1 this
  linarith

/-- SHARP2.md (3.2): the window of decrease. `b` is the `τ₀` and `a` the `η₀` of the text. -/
theorem window {f : ℝ → ℝ} (hf : ContinuousOn f (Ioi 0)) (hρ : 0 < ρ) (hρ1 : ρ < 1)
    (hnm : ∃ η₁ η₂, 0 < η₁ ∧ η₁ < η₂ ∧ f η₁ < f η₂) :
    ∃ a b : ℚ, ∃ N : ℕ, 0 < (b : ℝ) ∧ (b : ℝ) < a ∧
      ∀ τ ∈ Icc (ρ * b) b, f (a - τ) ≤ f a - 4 * (1 / (N + 1)) := by
  obtain ⟨η₁, η₂, h1, h12, hlt⟩ := hnm
  have hf' : ContinuousOn f (Icc η₁ η₂) := hf.mono fun x hx => h1.trans_le hx.1
  obtain ⟨xm, hxm, hmax⟩ := isCompact_Icc.exists_isMaxOn (nonempty_Icc.2 h12.le) hf'
  have hA : IsCompact (Icc η₁ η₂ ∩ f ⁻¹' {f xm}) :=
    isCompact_Icc.of_isClosed_subset (hf'.preimage_isClosed_of_isClosed isClosed_Icc
      isClosed_singleton) inter_subset_left
  obtain ⟨x, ⟨hxI, hxv⟩, hleast⟩ := hA.exists_isLeast ⟨xm, hxm, rfl⟩
  replace hxv : f x = f xm := hxv
  have hx1 : η₁ < x := by
    refine lt_of_le_of_ne hxI.1 fun e => ?_
    have := hmax (show η₂ ∈ Icc η₁ η₂ from ⟨h12.le, le_rfl⟩)
    rw [e] at hlt
    exact absurd (hlt.trans_le this) (by rw [hxv]; exact lt_irrefl _)
  obtain ⟨b, hb0, hb⟩ := exists_rat_btwn (sub_pos.2 hx1)
  have hb0' : (0 : ℝ) < b := hb0
  have hρb : 0 < ρ * b := mul_pos hρ hb0'
  have hJ : ∀ τ ∈ Icc (ρ * b) b, x - τ ∈ Icc η₁ η₂ ∧ f (x - τ) < f x := by
    intro τ hτ
    have hτ0 : 0 < τ := hρb.trans_le hτ.1
    have hmem : x - τ ∈ Icc η₁ η₂ := ⟨by linarith [hτ.2], by linarith [hxI.2]⟩
    refine ⟨hmem, lt_of_le_of_ne (hxv ▸ hmax hmem) fun e => ?_⟩
    have := hleast ⟨hmem, show f (x - τ) = f xm from e.trans hxv⟩
    linarith
  -- a uniform margin on the compact window
  have hcJ : ContinuousOn (fun τ => f (x - τ)) (Icc (ρ * b) b) :=
    hf'.comp (by fun_prop) fun τ hτ => (hJ τ hτ).1
  obtain ⟨τm, hτm, hm⟩ := isCompact_Icc.exists_isMaxOn
    (nonempty_Icc.2 (by nlinarith : ρ * b ≤ b)) hcJ
  obtain ⟨N, hN⟩ := exists_nat_one_div_lt (show 0 < (f x - f (x - τm)) / 4 by
    linarith [(hJ τm hτm).2])
  have hev : ∀ᶠ a in 𝓝 x, ∀ τ ∈ Icc (ρ * b) b, f (a - τ) < f a - 4 * (1 / (N + 1)) := by
    refine isCompact_Icc.eventually_forall_of_forall_eventually fun τ hτ => ?_
    have hx0 : 0 < x := h1.trans hx1
    have hxτ : 0 < x - τ := h1.trans_le (hJ τ hτ).1.1
    have c1 : ContinuousAt (fun z : ℝ × ℝ => f (z.1 - z.2)) (x, τ) :=
      (hf.continuousAt (Ioi_mem_nhds hxτ)).comp_of_eq (by fun_prop) rfl
    have c2 : ContinuousAt (fun z : ℝ × ℝ => f z.1 - 4 * (1 / (N + 1))) (x, τ) :=
      ((hf.continuousAt (Ioi_mem_nhds hx0)).comp_of_eq continuousAt_fst rfl).sub
        continuousAt_const
    refine c1.eventually_lt c2 ?_
    have : f (x - τ) ≤ f (x - τm) := hm hτ
    dsimp only
    linarith
  have hev2 : ∀ᶠ a in 𝓝 x, (b : ℝ) < a := Ioi_mem_nhds (by linarith)
  obtain ⟨U, hU, hUo, hxU⟩ := _root_.eventually_nhds_iff.1 (hev.and hev2)
  obtain ⟨a, ha⟩ := Rat.denseRange_cast.exists_mem_open hUo ⟨x, hxU⟩
  exact ⟨a, b, N, hb0', (hU _ ha).2, fun τ hτ => ((hU _ ha).1 τ hτ).le⟩

/-- **SHARP2.md Theorem 1.** The amplitudes with an echoing, non-monotone central blueshift
    and fixed `ρ, β` are countable. -/
theorem countable_of_echoing (h : Line S V K) (he : Echoing S V K ρ β k)
    (hρ : 0 < ρ) (hρ1 : ρ < 1) (hβ : 0 < β) : S.Countable := by
  set T := β * log (1 / ρ) with hT
  have hTpos : 0 < T := mul_pos hβ (log_pos (by rw [lt_div_iff₀ hρ]; linarith))
  -- Step 1: the data of `s`; countably many classes
  let C : ℚ × ℚ × ℕ × ℕ × ℚ → Set ℝ := fun ⟨a, b, N, n, q⟩ =>
    {s | s ∈ S ∧ 0 < (b : ℝ) ∧ (b : ℝ) < a ∧
      (∀ τ ∈ Icc (ρ * b) b, k s (a - τ) ≤ k s a - 4 * (1 / (N + 1))) ∧
      |k s a - q| ≤ 1 / (N + 1) / 2 ∧
      (∀ η, 0 < η → η ≤ a * ρ ^ n → |K (V s - η) s - k s η| ≤ 1 / (N + 1) / 2) ∧
      a * ρ ^ n ≤ V s ∧ 0 ≤ k s a + n * T - 1 / (N + 1) / 2}
  have cover : S ⊆ ⋃ j, C j := by
    intro s hs
    obtain ⟨a, b, N, hb, hba, hw⟩ := window (he.cont s hs) hρ hρ1 (he.nonmono s hs)
    have ha : (0 : ℝ) < a := hb.trans hba
    have hc : (0 : ℝ) < 1 / (N + 1) / 2 := by positivity
    obtain ⟨q, hq1, hq2⟩ := exists_rat_btwn
      (show k s a - 1 / (N + 1) / 2 < k s a + 1 / (N + 1) / 2 by linarith)
    have has := Metric.tendsto_nhds.1 (he.asym s hs) _ hc
    obtain ⟨δ, hδ, hδ'⟩ := (nhdsGT_basis (0 : ℝ)).eventually_iff.1 has
    have hpow : Tendsto (fun n : ℕ => (a : ℝ) * ρ ^ n) atTop (𝓝 0) := by
      simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one hρ.le hρ1).const_mul (a : ℝ)
    have hbig : Tendsto (fun n : ℕ => k s a + n * T - 1 / (N + 1) / 2) atTop atTop :=
      tendsto_atTop_add_const_right _ _ (tendsto_atTop_add_const_left _ _
        (tendsto_natCast_atTop_atTop.atTop_mul_const hTpos))
    obtain ⟨n, hn1, hn2, hn3⟩ := ((hpow.eventually_lt_const hδ).and
      ((hpow.eventually_lt_const (h.V_pos s hs)).and (hbig.eventually_ge_atTop 0))).exists
    refine mem_iUnion.2 ⟨(a, b, N, n, q), hs, hb, hba, hw, ?_, ?_, hn2.le, hn3⟩
    · rw [abs_le]; constructor <;> linarith
    · intro η hη0 hη
      have := hδ' ⟨hη0, hη.trans_lt hn1⟩
      rw [Real.dist_eq, sub_zero] at this
      exact this.le
  -- Steps 2 and 3: the labels of one class are uniformly separated
  refine Set.Countable.mono cover (countable_iUnion fun ⟨a, b, N, n, q⟩ => ?_)
  by_cases hne : (C (a, b, N, n, q)).Nonempty
  swap
  · rw [not_nonempty_iff_eq_empty.1 hne]; exact countable_empty
  have hb : (0 : ℝ) < b := hne.some_mem.2.1
  set δ : ℝ := b * ρ ^ n with hδdef
  have hδ : 0 < δ := mul_pos hb (pow_pos hρ n)
  have sep : ∀ s ∈ C (a, b, N, n, q), ∀ s' ∈ C (a, b, N, n, q), s < s' → δ < V s - V s' := by
    rintro s ⟨hs, _, hba, _, hq, has, haV, hpos⟩ s' ⟨hs', _, _, hw, hq', has', _, _⟩ hlt
    have ha : (0 : ℝ) < a := hb.trans hba
    set τ := V s - V s' with hτdef
    have hτ : 0 < τ := sub_pos.2 (h.strictAntiOn hs hs' hlt)
    by_contra hcon
    rw [not_lt] at hcon
    obtain ⟨j, hj1, hj2⟩ := exists_nat_pow_near_of_lt_one (div_pos hτ hδ)
      ((div_le_one hδ).2 hcon) hρ hρ1
    set m := n + j with hm
    have hρm : 0 < ρ ^ m := pow_pos hρ m
    set t := τ / ρ ^ m with ht
    have hτt : τ = ρ ^ m * t := by rw [ht]; field_simp
    have htb : t ∈ Icc (ρ * b) b := by
      rw [lt_div_iff₀ hδ] at hj1
      rw [div_le_iff₀ hδ] at hj2
      constructor
      · rw [ht, le_div_iff₀ hρm]
        refine le_of_lt (lt_of_eq_of_lt ?_ hj1)
        rw [hδdef, hm, pow_add, pow_succ]; ring
      · rw [ht, div_le_iff₀ hρm]
        refine le_of_le_of_eq hj2 ?_
        rw [hδdef, hm, pow_add]; ring
    have hat : 0 < (a : ℝ) - t := by linarith [htb.2]
    have hle : ρ ^ m ≤ ρ ^ n := pow_le_pow_of_le_one hρ.le hρ1.le (by omega)
    have iter : ∀ r ∈ S, ∀ η, 0 < η → ∀ i : ℕ, k r (ρ ^ i * η) = k r η + i * T := by
      intro r hr η hη i
      induction i with
      | zero => simp
      | succ i ih =>
        rw [pow_succ', mul_assoc, he.period r hr _ (mul_pos (pow_pos hρ i) hη), ih, ← hT]
        push_cast; ring
    set y := V s - ρ ^ m * a with hy
    have hy0 : 0 ≤ y := by
      have : ρ ^ m * a ≤ a * ρ ^ n := by
        rw [mul_comm (a : ℝ)]; exact mul_le_mul_of_nonneg_right hle ha.le
      linarith
    have hys : y < V s := by have := mul_pos hρm ha; linarith
    have hyV' : V s' - y = ρ ^ m * (a - t) := by rw [hy, mul_sub, ← hτt, hτdef]; ring
    have hys' : y < V s' := by have := mul_pos hρm hat; linarith
    have e1 := has (ρ ^ m * a) (mul_pos hρm ha)
      (by rw [mul_comm (a : ℝ)]; exact mul_le_mul_of_nonneg_right hle ha.le)
    have e2 := has' (ρ ^ m * (a - t)) (mul_pos hρm hat)
      (by
        rw [mul_comm (a : ℝ)]
        exact mul_le_mul hle (by linarith [htb.1, mul_pos hρ hb]) hat.le (pow_pos hρ n).le)
    rw [← hy, iter s hs _ ha, abs_le] at e1
    rw [← hyV', sub_sub_cancel, hyV', iter s' hs' _ hat, abs_le] at e2
    have hmn : (n : ℝ) * T ≤ m * T :=
      mul_le_mul_of_nonneg_right (by exact_mod_cast (by omega : n ≤ m)) hTpos.le
    have hK0 : 0 ≤ K y s := by linarith [e1.1]
    have hord := h.K_le hs hs' hlt hy0 hys hys' hK0
    have hwin := hw t htb
    rw [abs_le] at hq hq'
    have hc : (0 : ℝ) < 1 / (N + 1) := by positivity
    linarith [e1.1, e2.2, hq.1, hq.2, hq'.1, hq'.2]
  have inj : InjOn (fun s => ⌊V s / δ⌋) (C (a, b, N, n, q)) := by
    have aux : ∀ s ∈ C (a, b, N, n, q), ∀ s' ∈ C (a, b, N, n, q), s < s' →
        ⌊V s' / δ⌋ < ⌊V s / δ⌋ := by
      intro s hs s' hs' hlt
      have := sep s hs s' hs' hlt
      have h1 : V s' / δ + 1 ≤ V s / δ := by
        rw [div_add_one hδ.ne', div_le_div_iff_of_pos_right hδ]; linarith
      have h2 := Int.floor_le_floor h1
      rw [Int.floor_add_one] at h2
      omega
    intro s hs s' hs' e
    rcases lt_trichotomy s s' with hlt | heq | hlt
    · exact absurd (aux s hs s' hs' hlt) (by simp_all)
    · exact heq
    · exact absurd (aux s' hs' s hs hlt) (by simp_all)
  exact (mapsTo_univ _ _).countable_of_injOn inj countable_univ

/-- Hypothesis (L) of SHARP2.md 5.1: countably many pairs `(ρ, β)` occur. -/
theorem countable_of_countably_many_pairs {P : Set (ℝ × ℝ)} (hP : P.Countable)
    (F : ℝ × ℝ → Set ℝ)
    (hF : ∀ p ∈ P, 0 < p.1 ∧ p.1 < 1 ∧ 0 < p.2 ∧
      Line (F p) V K ∧ ∃ k, Echoing (F p) V K p.1 p.2 k) :
    (⋃ p ∈ P, F p).Countable :=
  hP.biUnion fun p hp =>
    let ⟨h1, h2, h3, h4, _, h5⟩ := hF p hp
    countable_of_echoing h4 h5 h1 h2 h3

end Countable1

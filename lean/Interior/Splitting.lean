import Interior.Riesz

/-! # The spectral splitting (5.2) from two-level estimates (INTERIOR_PROOF.md 1.4 (D), 3.6, 5.2)

Everything is on real spaces. Main results: `Split.intertwine` (agreement of the projections on two
levels, on invariant subspaces, and uniqueness), `Split.eventually_52` ((5.2) for large `n`),
`exists_split` (existence and finite dimension, on a real Hilbert space). -/

namespace Interior
open Metric Set Filter Topology Module

namespace Split
variable {X X' : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]
  [NormedAddCommGroup X'] [NormedSpace ℝ X']
variable {T P : X →L[ℝ] X} {T' P' : X' →L[ℝ] X'} {ρ : ℝ}

lemma pow_comm (h : Split T ρ P) (m : ℕ) (x : X) : P ((T ^ m) x) = (T ^ m) (P x) := by
  induction m generalizing x with
  | zero => rfl
  | succ m ih => rw [pow_succ]; show P ((T ^ m) (T x)) = (T ^ m) (T (P x)); rw [ih, h.comm]

/-- If `B` is bounded and `B T = T' B`, then `B P = P' B`. Used for: the inclusion of `X^k` in
`X^{k-1}`; the inclusion of an invariant subspace `Z`; the identity (uniqueness of `P`). -/
theorem intertwine (h : Split T ρ P) (h' : Split T' ρ P') (B : X →L[ℝ] X')
    (hB : ∀ x, B (T x) = T' (B x)) (x : X) : B (P x) = P' (B x) := by
  obtain ⟨r₁, r₂, C, h1, h1ρ, hρ2, hC, hs, hu⟩ := h.rates
  obtain ⟨s₁, s₂, C', k1, k1ρ, kρ2, hC', hs', hu'⟩ := h'.rates
  have hBm : ∀ (m : ℕ) x, B ((T ^ m) x) = (T' ^ m) (B x) := fun m x => by
    induction m generalizing x with
    | zero => rfl
    | succ m ih =>
      rw [pow_succ, pow_succ]
      show B ((T ^ m) (T x)) = (T' ^ m) (T' (B x)); rw [ih, hB]
  have hρ : 0 < ρ := h1.trans h1ρ
  -- a vector whose norm is bounded by `K q^m` for all `m`, `q < 1`, is zero
  have squeeze : ∀ (y : X') (K a b : ℝ), 0 < a → a < b → (∀ m : ℕ, ‖y‖ ≤ K * (a / b) ^ m) → y = 0 :=
    fun y K a b ha hab hy => by
      have hlim := (tendsto_pow_atTop_nhds_zero_of_lt_one (div_nonneg ha.le (ha.trans hab).le)
        ((div_lt_one (ha.trans hab)).2 hab)).const_mul K
      rw [mul_zero] at hlim
      exact norm_le_zero_iff.1 (ge_of_tendsto' hlim hy)
  -- the unstable part of `x` goes to the unstable part
  have e1 : B (P x) - P' (B (P x)) = 0 := by
    refine squeeze _ (C' * ‖B‖ * C * ‖x‖) s₁ r₂ k1 (k1ρ.trans hρ2) fun m => ?_
    obtain ⟨V, -, hV, hVb⟩ := hu m
    have hr2 : 0 < r₂ := hρ.trans hρ2
    calc ‖B (P x) - P' (B (P x))‖ = ‖(T' ^ m) (B (V x) - P' (B (V x)))‖ := by
          rw [map_sub, ← h'.pow_comm, ← hBm, hV]
      _ ≤ C' * s₁ ^ m * ‖B (V x)‖ := hs' m _
      _ ≤ C' * s₁ ^ m * (‖B‖ * (C * (r₂ ^ m)⁻¹ * ‖x‖)) := by
          gcongr; exact (B.le_opNorm _).trans (by gcongr; exact hVb x)
      _ = _ := by rw [div_pow]; ring
  -- the stable part goes to the stable part
  have e2 : P' (B (x - P x)) = 0 := by
    refine squeeze _ (C' * ‖B‖ * C * ‖x‖) r₁ s₂ h1 (h1ρ.trans kρ2) fun m => ?_
    obtain ⟨V, hV, -, hVb⟩ := hu' m
    have hs2 : 0 < s₂ := hρ.trans kρ2
    calc ‖P' (B (x - P x))‖ = ‖V (B ((T ^ m) (x - P x)))‖ := by rw [hBm, hV]
      _ ≤ C' * (s₂ ^ m)⁻¹ * (‖B‖ * (C * r₁ ^ m * ‖x‖)) := by
          refine (hVb _).trans ?_
          gcongr; exact (B.le_opNorm _).trans (by gcongr; exact hs m x)
      _ = _ := by rw [div_pow]; ring
  rw [map_sub, map_sub, sub_eq_zero] at e2
  rw [sub_eq_zero] at e1
  rw [e1, ← e2]

/-- (5.2) for all large `n`: `r = ρⁿ`, `Σ = Tⁿ`. -/
theorem eventually_52 (h : Split T ρ P) : ∀ᶠ n : ℕ in atTop,
    (∀ x, ‖(T ^ n) (x - P x)‖ ≤ ρ ^ n / 4 * ‖x‖) ∧
    ∀ p, P p = p → 4 * ρ ^ n * ‖p‖ ≤ ‖(T ^ n) p‖ := by
  obtain ⟨r₁, r₂, C, h1, h1ρ, hρ2, hC, hs, hu⟩ := h.rates
  have hρ : 0 < ρ := h1.trans h1ρ
  have hr2 : 0 < r₂ := hρ.trans hρ2
  have small : ∀ a b : ℝ, 0 < a → a < b → ∀ᶠ n : ℕ in atTop, C * (a / b) ^ n < 1 / 4 :=
    fun a b ha hab => by
      have hlim := (tendsto_pow_atTop_nhds_zero_of_lt_one (div_nonneg ha.le (ha.trans hab).le)
        ((div_lt_one (ha.trans hab)).2 hab)).const_mul C
      rw [mul_zero] at hlim
      exact hlim.eventually_lt_const (by norm_num)
  filter_upwards [small r₁ ρ h1 h1ρ, small ρ r₂ hρ hρ2] with n e1 e2
  constructor
  · intro x
    refine (hs n x).trans (mul_le_mul_of_nonneg_right ?_ (norm_nonneg x))
    have : C * r₁ ^ n = C * (r₁ / ρ) ^ n * ρ ^ n := by rw [div_pow]; field_simp
    rw [this]
    have := mul_le_mul_of_nonneg_right e1.le (pow_pos hρ n).le
    linarith
  · intro p hp
    obtain ⟨V, hV, -, hVb⟩ := hu n
    have e3 := hVb ((T ^ n) p)
    rw [hV, hp] at e3
    have e4 : ρ ^ n * ‖p‖ ≤ C * (ρ / r₂) ^ n * ‖(T ^ n) p‖ := by
      calc _ ≤ ρ ^ n * (C * (r₂ ^ n)⁻¹ * ‖(T ^ n) p‖) := by gcongr
        _ = _ := by rw [div_pow]; ring
    have e5 := mul_le_mul_of_nonneg_right e2.le (norm_nonneg ((T ^ n) p))
    linarith

/-- The range of `P` is finite-dimensional if some power of `T` is compact plus small. -/
theorem finite [CompleteSpace X] (h : Split T ρ P) {n : ℕ} (hn : 0 < n) {K L : X →L[ℝ] X}
    (hK : IsCompactOperator K) (hKL : T ^ n = K + L) (hL : ‖L‖ < ρ ^ n) :
    FiniteDimensional ℝ P.range := by
  obtain ⟨r₁, r₂, C, h1, h1ρ, hρ2, hC, hs, hu⟩ := h.rates
  have hρ : 0 < ρ := h1.trans h1ρ
  have hr2 : 0 < r₂ := hρ.trans hρ2
  -- `(K+L)^j - L^j` is compact
  have hcomp : ∀ j : ℕ, IsCompactOperator (((K + L) ^ j - L ^ j : X →L[ℝ] X)) := by
    intro j
    induction j with
    | zero => simpa using! isCompactOperator_zero
    | succ j ih =>
      have e : (K + L) ^ (j + 1) - L ^ (j + 1)
          = (K + L) ^ j * K + ((K + L) ^ j - L ^ j) * L := by
        rw [pow_succ, pow_succ]; noncomm_ring
      rw [e]
      exact (hK.clm_comp ((K + L) ^ j)).add (ih.comp_clm L)
  have hq : ‖L‖ / r₂ ^ n < 1 := by
    rw [div_lt_one (by positivity)]
    exact hL.trans (pow_lt_pow_left₀ hρ2 hρ.le hn.ne')
  have hlim := (tendsto_pow_atTop_nhds_zero_of_lt_one (by positivity) hq).const_mul C
  rw [mul_zero] at hlim
  obtain ⟨j, hj⟩ := (hlim.eventually_lt_const (by norm_num : (0 : ℝ) < 1 / 2)).exists
  obtain ⟨V, hV, -, hVb⟩ := hu (n * j)
  set N : X →L[ℝ] X := V * L ^ j with hN
  have hNb : ‖N‖ < 1 := by
    refine lt_of_le_of_lt ?_ (hj.trans (by norm_num))
    refine ContinuousLinearMap.opNorm_le_bound _ (by positivity) fun x => ?_
    calc ‖V ((L ^ j) x)‖ ≤ C * (r₂ ^ (n * j))⁻¹ * (‖L‖ ^ j * ‖x‖) := by
          refine (hVb _).trans ?_
          gcongr
          rcases Nat.eq_zero_or_pos j with rfl | hj0
          · simp
          · exact (L ^ j).le_of_opNorm_le (norm_pow_le' L hj0) x
      _ = _ := by rw [div_pow, pow_mul]; ring
  have hPeq : (1 - N) * P = V * ((K + L) ^ j - L ^ j) * P := by
    have e1 : V * (K + L) ^ j = P := by
      ext x; rw [← hKL, ← pow_mul]; exact hV x
    have e2 : P * P = P := by ext x; exact h.idem x
    rw [mul_sub, e1, sub_mul, sub_mul, one_mul, e2]
  have hunit : IsUnit (1 - N) := isUnit_one_sub_of_norm_lt_one hNb
  have hPc : IsCompactOperator P := by
    have : P = Ring.inverse (1 - N) * (V * ((K + L) ^ j - L ^ j) * P) := by
      rw [← hPeq, ← mul_assoc, Ring.inverse_mul_cancel _ hunit, one_mul]
    rw [this]
    exact (((hcomp j).clm_comp V).comp_clm P).clm_comp _
  -- identity on the closed range is compact
  have hrange : ∀ x : P.range, P x = x := by
    rintro ⟨_, y, rfl⟩; exact h.idem y
  have hcl : IsClosed (P.range : Set X) := by
    have : (P.range : Set X) = {x | P x = x} := by
      ext x; exact ⟨fun hx => hrange ⟨x, hx⟩, fun hx => ⟨x, hx⟩⟩
    rw [this]; exact isClosed_eq P.continuous continuous_id
  have hid : IsCompactOperator (id : P.range → P.range) := by
    have := (hPc.comp_clm P.range.subtypeL).codRestrict (V := P.range) (fun x => ⟨x, rfl⟩) hcl
    refine cast (congrArg IsCompactOperator ?_) this
    funext x; exact Subtype.ext (hrange x)
  exact FiniteDimensional.of_isCompactOperator_id (𝕜 := ℝ) hid

end Split

/-! ## Existence on a complex space -/

section Existence
variable {X : Type*} [NormedAddCommGroup X] [NormedSpace ℂ X]

/-- If `p(T)v = 0`, `v ≠ 0`, `p ≠ 0`, then some root of `p` is an eigenvalue. -/
lemma exists_root_eigen (T : X →L[ℂ] X) : ∀ (d : ℕ) (p : Polynomial ℂ), p.natDegree = d → p ≠ 0 →
    ∀ v ≠ (0 : X), (Polynomial.aeval T p) v = 0 → ∃ μ, p.IsRoot μ ∧ ∃ w ≠ (0 : X), T w = μ • w := by
  intro d
  induction d with
  | zero =>
    intro p hd hp v hv h0
    rw [Polynomial.eq_C_of_natDegree_eq_zero hd, Polynomial.aeval_C] at h0
    have h1 : p.coeff 0 • v = 0 := by simpa [Algebra.algebraMap_eq_smul_one] using h0
    refine absurd h1 (smul_ne_zero (fun hc => hp ?_) hv)
    rw [Polynomial.eq_C_of_natDegree_eq_zero hd, hc, Polynomial.C_0]
  | succ d ih =>
    intro p hd hp v hv h0
    obtain ⟨μ, hμ⟩ := IsAlgClosed.exists_root p (by
      rw [Polynomial.degree_eq_natDegree hp, hd]; exact_mod_cast d.succ_ne_zero)
    obtain ⟨q, rfl⟩ := Polynomial.dvd_iff_isRoot.2 hμ
    have hq : q ≠ 0 := fun h => hp (by rw [h, mul_zero])
    by_cases hw : (Polynomial.aeval T q) v = 0
    · obtain ⟨ν, hν, hw'⟩ := ih q (by
        rw [Polynomial.natDegree_mul (Polynomial.X_sub_C_ne_zero μ) hq,
          Polynomial.natDegree_X_sub_C] at hd; omega) hq v hv hw
      exact ⟨ν, by rw [Polynomial.IsRoot, Polynomial.eval_mul, hν, mul_zero], hw'⟩
    · refine ⟨μ, hμ, _, hw, ?_⟩
      rw [map_mul, map_sub, Polynomial.aeval_X, Polynomial.aeval_C] at h0
      have h1 : T ((Polynomial.aeval T q) v) - μ • (Polynomial.aeval T q) v = 0 := by
        simpa [Algebra.algebraMap_eq_smul_one] using h0
      exact sub_eq_zero.1 h1

/-- If some power of `T` is compact plus small and `T` has no eigenvalue of modulus `ρ`, then the
circle `|z| = ρ` is in the resolvent set. -/
lemma circle_resolvent [CompleteSpace X] (T : X →L[ℂ] X) {ρ : ℝ} (hρ : 0 < ρ) {n : ℕ} (hn : 0 < n)
    {K L : X →L[ℂ] X} (hK : IsCompactOperator K) (hKL : T ^ n = K + L) (hL : ‖L‖ < ρ ^ n)
    (hne : ∀ (z : ℂ) (w : X), ‖z‖ = ρ → T w = z • w → w = 0) (z : ℂ) (hz : ‖z‖ = ρ) :
    z ∈ resolventSet ℂ T := by
  have hz0 : z ≠ 0 := norm_pos_iff.1 (hz ▸ hρ)
  set l := z ^ n with hl
  have hlL : IsUnit (algebraMap ℂ (X →L[ℂ] X) l - L) :=
    mem_resolventSet_of_norm_lt (by rw [hl, norm_pow, hz]; exact hL)
  set U := Ring.inverse (algebraMap ℂ (X →L[ℂ] X) l - L) with hU
  have hKU : IsCompactOperator (U * K) := hK.clm_comp U
  have hfac : algebraMap ℂ (X →L[ℂ] X) l - T ^ n
      = (algebraMap ℂ (X →L[ℂ] X) l - L) * (algebraMap ℂ (X →L[ℂ] X) 1 - U * K) := by
    rw [map_one, mul_sub, mul_one, ← mul_assoc, Ring.mul_inverse_cancel _ hlL, one_mul, hKL]; abel
  have hunit : IsUnit (algebraMap ℂ (X →L[ℂ] X) l - T ^ n) := by
    rcases hKU.hasEigenvalue_or_mem_resolventSet (one_ne_zero (α := ℂ)) with h | h
    · exfalso
      obtain ⟨v, hv⟩ := h.exists_hasEigenvector
      have h1 : (algebraMap ℂ (X →L[ℂ] X) 1 - U * K) v = 0 := by
        have : (U * K) v = (1 : ℂ) • v := hv.apply_eq_smul
        rw [map_one]; show v - (U * K) v = 0; rw [this, one_smul, sub_self]
      have h2 : (algebraMap ℂ (X →L[ℂ] X) l - T ^ n) v = 0 := by
        rw [hfac]; exact (congrArg (algebraMap ℂ (X →L[ℂ] X) l - L) h1).trans (map_zero _)
      have hp0 : (Polynomial.X ^ n - Polynomial.C l : Polynomial ℂ) ≠ 0 :=
        Polynomial.X_pow_sub_C_ne_zero hn l
      obtain ⟨μ, hμ, w, hw, hTw⟩ := exists_root_eigen T _ _ rfl hp0 v hv.2 (by
        rw [map_sub, map_pow, Polynomial.aeval_X, Polynomial.aeval_C, ← neg_sub]
        show -((algebraMap ℂ (X →L[ℂ] X) l - T ^ n) v) = 0
        rw [h2, neg_zero])
      refine hw (hne μ w ?_ hTw)
      have h3 : μ ^ n = z ^ n := by
        simpa [Polynomial.IsRoot, sub_eq_zero, hl] using hμ
      have h4 := congrArg norm h3
      rw [norm_pow, norm_pow, hz] at h4
      exact (pow_left_inj₀ (norm_nonneg μ) hρ.le hn.ne').1 h4
    · rw [hfac]; exact hlL.mul h
  have hcom : Commute (algebraMap ℂ (X →L[ℂ] X) z) T := Algebra.commutes z T
  have h1 := hcom.mul_geom_sum₂ n
  rw [← map_pow, ← hl] at h1
  have hc2 : Commute (algebraMap ℂ (X →L[ℂ] X) z - T)
      (∑ i ∈ Finset.range n, (algebraMap ℂ (X →L[ℂ] X) z) ^ i * T ^ (n - 1 - i)) :=
    h1.trans ((map_pow (algebraMap ℂ (X →L[ℂ] X)) z n ▸ hcom.geom_sum₂_mul n).symm)
  rw [← h1] at hunit
  exact (hc2.isUnit_mul_iff.1 hunit).1

theorem split_complex [CompleteSpace X] (T : X →L[ℂ] X) {ρ : ℝ} (hρ : 0 < ρ) {n : ℕ} (hn : 0 < n)
    {K L : X →L[ℂ] X} (hK : IsCompactOperator K) (hKL : T ^ n = K + L) (hL : ‖L‖ < ρ ^ n)
    (hne : ∀ (z : ℂ) (w : X), ‖z‖ = ρ → T w = z • w → w = 0) :
    ∃ P : X →L[ℂ] X, Split (T.restrictScalars ℝ) ρ (P.restrictScalars ℝ) := by
  obtain ⟨δ, hδ, hsub⟩ := (isCompact_sphere (0 : ℂ) ρ).exists_cthickening_subset_open
    (isOpen_resolventSet (𝕜 := ℂ) (a := T)) fun z hz => circle_resolvent T hρ hn hK hKL hL hne z (by simpa using hz)
  set d := min δ (ρ / 2) with hd
  have hd0 : 0 < d := by positivity
  have hdρ : d ≤ ρ / 2 := min_le_right _ _
  refine split_of_annulus T (ρ₁ := ρ - d) (ρ₂ := ρ + d) (by linarith) (by linarith) (by linarith)
    fun z h1 h2 => hsub (mem_cthickening_of_dist_le z ((ρ / ‖z‖ : ℝ) • z) δ _ ?_ ?_)
  · have hz : 0 < ‖z‖ := by linarith
    simp only [mem_sphere, dist_zero_right, norm_smul, Real.norm_eq_abs,
      abs_of_pos (div_pos hρ hz)]
    exact div_mul_cancel₀ _ hz.ne'
  · have hz : 0 < ‖z‖ := by linarith
    rw [dist_eq_norm]
    have e : z - (ρ / ‖z‖ : ℝ) • z = (1 - ρ / ‖z‖ : ℝ) • z := by rw [sub_smul, one_smul]
    rw [e, norm_smul, Real.norm_eq_abs, ← abs_of_pos hz, ← abs_mul, abs_of_pos hz, sub_mul, one_mul,
      div_mul_cancel₀ _ hz.ne']
    exact (abs_le.2 ⟨by linarith, by linarith⟩).trans (min_le_left _ _)

end Existence
end Interior

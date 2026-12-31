import Spectral.Discrete
import Interior.Splitting

/-! # The spectral projection for `|z| ≥ ρ`

`T` is a bounded operator on a complex Banach space with `QCAt T ρ`. The contour integral is taken
from `Interior/Riesz.lean` (`split_of_annulus`). New here: the annulus exists by discreteness of the
spectrum; the range is exactly the sum of the generalized eigenspaces; closed invariant subspaces are
preserved; the ranges on two levels agree. -/

namespace Spectral
open Set Filter Topology Module Interior

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]

/-- `T` has no eigenvalue with modulus in `[s, ρ)`. -/
def Gap (T : E →L[ℂ] E) (s ρ : ℝ) : Prop :=
  ∀ (z : ℂ) (x : E), s ≤ ‖z‖ → ‖z‖ < ρ → T x = z • x → x = 0

lemma pow_eigen {T : E →L[ℂ] E} {z : ℂ} {x : E} (h : T x = z • x) (m : ℕ) :
    (T ^ m) x = z ^ m • x := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [pow_succ]; show (T ^ m) (T x) = _
    rw [h, map_smul, ih, smul_smul, pow_succ']

lemma rs_pow (T : E →L[ℂ] E) (m : ℕ) (x : E) : ((T.restrictScalars ℝ) ^ m) x = (T ^ m) x := by
  induction m generalizing x with
  | zero => rfl
  | succ m ih => rw [pow_succ, pow_succ]; exact ih _

/-- A nonzero generalized eigenvector gives an eigenvector of the form `(T - z)^i u`. -/
lemma eigen_of_gen (T : E →L[ℂ] E) {z : ℂ} {u : E}
    (hu : u ∈ End.maxGenEigenspace (T : End ℂ E) z) (hu0 : u ≠ 0) :
    ∃ i : ℕ, ((T - z • 1) ^ i) u ≠ 0 ∧ T (((T - z • 1) ^ i) u) = z • ((T - z • 1) ^ i) u := by
  have hpow : ∀ (i : ℕ) x, (((T : End ℂ E) - z • (1 : End ℂ E)) ^ i) x = ((T - z • 1) ^ i) x := by
    intro i
    induction i with
    | zero => exact fun x => rfl
    | succ i ih => exact fun x => by rw [pow_succ, pow_succ]; exact ih _
  obtain ⟨k, hk⟩ := (End.mem_maxGenEigenspace _ _ _).1 hu
  rw [hpow] at hk
  have hex : ∃ i : ℕ, ((T - z • 1) ^ i) u = 0 := ⟨k, hk⟩
  classical
  have h0 : Nat.find hex ≠ 0 := fun h0 => hu0 (by
    have := Nat.find_spec hex; rw [h0] at this; simpa using this)
  obtain ⟨i, hi⟩ := Nat.exists_eq_succ_of_ne_zero h0
  refine ⟨i, Nat.find_min hex (m := i) (by omega), ?_⟩
  have := Nat.find_spec hex
  rw [hi, pow_succ'] at this
  exact sub_eq_zero.1 this

/-- Generalized eigenspaces of non-eigenvalues are zero, so a gap does not change `genSpace`. -/
lemma genSpace_eq_of_gap {T : E →L[ℂ] E} {s ρ : ℝ} (hs : s ≤ ρ) (hg : Gap T s ρ) :
    genSpace T s = genSpace T ρ := by
  refine le_antisymm (iSup₂_le fun z hz => ?_) (iSup₂_le fun z hz => maxGen_le_genSpace (hs.trans hz))
  rcases le_or_gt ρ ‖z‖ with h | h
  · exact maxGen_le_genSpace h
  · intro u hu
    by_cases hu0 : u = 0
    · rw [hu0]; exact Submodule.zero_mem _
    · obtain ⟨i, hi, hi'⟩ := eigen_of_gen T hu hu0
      exact absurd (hg z _ hz h hi') hi

/-- The restriction of `T` to an invariant subspace. -/
def res (T : E →L[ℂ] E) (Z : Submodule ℂ E) (hZ : ∀ x ∈ Z, T x ∈ Z) : Z →L[ℂ] Z :=
  (T.comp Z.subtypeL).codRestrict Z fun x => hZ x x.2

lemma res_pow (T : E →L[ℂ] E) (Z : Submodule ℂ E) (hZ : ∀ x ∈ Z, T x ∈ Z) (m : ℕ) (x : Z) :
    (((res T Z hZ ^ m) x : Z) : E) = (T ^ m) x := by
  induction m generalizing x with
  | zero => rfl
  | succ m ih => rw [pow_succ, pow_succ]; exact ih _

namespace QCAt
variable {T : E →L[ℂ] E} {ρ : ℝ}

/-- The estimate passes to invariant subspaces. -/
lemma res (h : QCAt T ρ) (Z : Submodule ℂ E) (hZ : ∀ x ∈ Z, T x ∈ Z) :
    QCAt (Spectral.res T Z hZ) ρ := by
  obtain ⟨h0, j, hj, a, ha, haρ, p, hp, hT⟩ := h
  refine ⟨h0, j, hj, a, ha, haρ, _, hp.comp Z.subtypeL, fun u => ?_⟩
  have := hT u
  rwa [← res_pow T Z hZ] at this

/-- Slightly below `ρ` there is a gap. -/
theorem eventually_gap (h : QCAt T ρ) : ∀ᶠ s in 𝓝[<] ρ, QCAt T s ∧ Gap T s ρ := by
  obtain ⟨ρ', hρ', h'⟩ := h.shrink
  set F : Set ℝ := (fun z : ℂ => ‖z‖) ''
    {z : ℂ | ρ' ≤ ‖z‖ ∧ End.HasEigenvalue (T : End ℂ E) z} \ {ρ} with hF
  have hFc : IsClosed (F ∩ Iio ρ) := ((h'.finite_eigenvalues.image _).subset
    (inter_subset_left.trans sdiff_subset)).isClosed
  obtain ⟨l, hl, hlF⟩ := exists_Ioc_subset_of_mem_nhds
    (hFc.isOpen_compl.mem_nhds (show ρ ∈ (F ∩ Iio ρ)ᶜ from fun hh => lt_irrefl ρ hh.2)) ⟨ρ', hρ'⟩
  filter_upwards [Ioo_mem_nhdsLT (max_lt hρ' hl)] with s hs
  have hs1 := (le_max_left _ _).trans_lt hs.1
  have hs2 := (le_max_right _ _).trans_lt hs.1
  refine ⟨h'.mono hs1.le, fun z x hz1 hz2 hTx => by_contra fun hx => ?_⟩
  exact hlF ⟨hs2.trans_le hz1, hz2.le⟩ ⟨⟨⟨z, ⟨hs1.le.trans hz1,
    End.hasEigenvalue_of_hasEigenvector (x := x) ⟨End.mem_eigenspace_iff.2 hTx, hx⟩⟩, rfl⟩,
    hz2.ne⟩, hz2⟩

/-- Splitting at a radius `ρ` without eigenvalues of modulus `ρ`. -/
theorem split [CompleteSpace E] (h : QCAt T ρ)
    (hne : ∀ (z : ℂ) (x : E), ‖z‖ = ρ → T x = z • x → x = 0) :
    ∃ P : E →L[ℂ] E, Split (T.restrictScalars ℝ) ρ (P.restrictScalars ℝ) := by
  obtain ⟨ρ', hρ', h'⟩ := h.shrink
  set F : Set ℝ := (fun z : ℂ => ‖z‖) '' {z ∈ spectrum ℂ T | ρ' ≤ ‖z‖} with hF
  have hFc : IsClosed F := (h'.finite_spectrum.image _).isClosed
  have hρF : ρ ∈ Fᶜ := by
    rintro ⟨z, ⟨hz, -⟩, hzρ⟩
    obtain ⟨x, hx, hTx⟩ := h.exists_eigenvector (z := z) hzρ.ge hz
    exact hx (hne z x hzρ hTx)
  obtain ⟨ε, hε, hεF⟩ := Metric.isOpen_iff.1 hFc.isOpen_compl ρ hρF
  set d := min (ε / 2) (ρ - ρ') with hd
  have hd0 : 0 < d := lt_min (by positivity) (sub_pos.2 hρ')
  have hd1 : d ≤ ε / 2 := min_le_left _ _
  have hd2 : d ≤ ρ - ρ' := min_le_right _ _
  have h0 := h'.1
  refine split_of_annulus T (ρ₁ := ρ - d) (ρ₂ := ρ + d) (by linarith) (by linarith) (by linarith)
    fun z h1 h2 => by_contra fun hz => ?_
  refine hεF (a := ‖z‖) ?_ ⟨z, ⟨hz, by linarith⟩, rfl⟩
  rw [Metric.mem_ball, Real.dist_eq, abs_lt]
  constructor <;> linarith

end QCAt

section Range
variable {T P : E →L[ℂ] E} {ρ : ℝ}

/-- The range of the projection is finite-dimensional. -/
lemma finite_range (h : QCAt T ρ) (hs : Split (T.restrictScalars ℝ) ρ (P.restrictScalars ℝ)) :
    FiniteDimensional ℂ P.range := by
  by_contra hcon
  obtain ⟨R, f, hR, hf1, hf2⟩ := exists_seq_norm_le_one_le_norm_sub (𝕜 := ℂ) (E := P.range) hcon
  obtain ⟨r₁, r₂, C, h1, h1ρ, hρ2, hC, -, hu⟩ := hs.rates
  obtain ⟨h0, j, hj, a, ha, haρ, hq⟩ := h
  have hr2 : 0 < r₂ := h0.trans hρ2
  have hlim := (tendsto_pow_atTop_nhds_zero_of_lt_one (r := a / r₂ ^ j) (by positivity)
    ((div_lt_one (by positivity)).2 (haρ.trans_le (pow_le_pow_left₀ h0.le hρ2.le j)))).const_mul
      (C * (2 * R))
  rw [mul_zero] at hlim
  obtain ⟨i, hi⟩ := (hlim.eventually_lt_const (one_half_pos (α := ℝ))).exists
  obtain ⟨p, hp, hT⟩ := hq.pow ha i
  rw [← pow_mul] at hT
  obtain ⟨V, hV, -, hVb⟩ := hu (j * i)
  obtain ⟨φ, hφ, h2⟩ := hp (fun n => (f n : E)) ⟨R, hf1⟩
  set c := C * (r₂ ^ (j * i))⁻¹ with hc
  have hc0 : 0 ≤ c := by positivity
  obtain ⟨N, hN⟩ := h2 (1 / (2 * (c + 1))) (by positivity)
  have e1 := hN (N + 1) (by omega) N le_rfl
  set x : P.range := f (φ (N + 1)) - f (φ N) with hx
  have e2 : 1 ≤ ‖(x : E)‖ := hf2 (hφ (Nat.lt_succ_self N)).ne'
  have e3 : ‖(x : E)‖ ≤ 2 * R := by
    have := norm_sub_le (f (φ (N + 1))) (f (φ N))
    have h3 := hf1 (φ (N + 1)); have h4 := hf1 (φ N)
    exact this.trans (by linarith)
  have hPx : P x = x := by obtain ⟨y, hy⟩ := x.2; rw [← hy]; exact hs.idem y
  have e4 : ‖(x : E)‖ ≤ c * ‖(T ^ (j * i)) x‖ := by
    have := hVb (((T.restrictScalars ℝ) ^ (j * i)) x)
    rw [hV, rs_pow] at this
    rwa [show (P.restrictScalars ℝ) (x : E) = x from hPx] at this
  have e5 : p (x : E) < 1 / (2 * (c + 1)) := e1
  have e6 : c * ‖(T ^ (j * i)) x‖ ≤ c * (a ^ i * (2 * R) + 1 / (2 * (c + 1))) := by
    refine mul_le_mul_of_nonneg_left ((hT x).trans (add_le_add ?_ e5.le)) hc0
    exact mul_le_mul_of_nonneg_left e3 (by positivity)
  have e7 : c * (a ^ i * (2 * R)) < 1 / 2 := by
    refine lt_of_eq_of_lt ?_ hi
    rw [hc, div_pow, pow_mul]; field_simp
  have e8 : c * (1 / (2 * (c + 1))) ≤ 1 / 2 := by
    rw [mul_one_div, div_le_div_iff₀ (by positivity) (by norm_num)]; linarith
  rw [mul_add] at e6
  linarith

lemma small_eigen {w : E} {z : ℂ} (hw : w ≠ 0) (hTw : T w = z • w)
    {K s : ℝ} (hs : 0 < s) (hsz : s < ‖z‖) (hb : ∀ m : ℕ, ‖(T ^ m) w‖ ≤ K * s ^ m) : False := by
  have hz : 0 < ‖z‖ := hs.trans hsz
  have hlim := (tendsto_pow_atTop_nhds_zero_of_lt_one (r := s / ‖z‖) (by positivity)
    ((div_lt_one hz).2 hsz)).const_mul K
  rw [mul_zero] at hlim
  refine hw (norm_le_zero_iff.1 (ge_of_tendsto' hlim fun m => ?_))
  have := hb m
  rw [pow_eigen hTw, norm_smul, norm_pow] at this
  rw [div_pow, mul_div_assoc', le_div_iff₀ (by positivity)]
  linarith

/-- **The range of the projection is the sum of the generalized eigenspaces with `|z| ≥ ρ`.** -/
theorem range_eq (h : QCAt T ρ) (hs : Split (T.restrictScalars ℝ) ρ (P.restrictScalars ℝ)) :
    P.range = genSpace T ρ := by
  have hfin := finite_range h hs
  obtain ⟨r₁, r₂, C, h1, h1ρ, hρ2, hC, hst, hu⟩ := hs.rates
  have hcomm : ∀ x, P (T x) = T (P x) := hs.comm
  apply le_antisymm
  · have hinv : ∀ x ∈ P.range, T x ∈ P.range := by
      rintro _ ⟨y, rfl⟩; exact ⟨T y, hcomm y⟩
    let A : End ℂ P.range := (T : E →ₗ[ℂ] E).restrict hinv
    have hle : ∀ μ, (End.maxGenEigenspace A μ).map P.range.subtype ≤ genSpace T ρ := fun μ => by
      rintro _ ⟨v, hv, rfl⟩
      have hAp : ∀ (i : ℕ) (x : P.range), (((A - μ • (1 : End ℂ P.range)) ^ i) x : E)
          = (((T : End ℂ E) - μ • (1 : End ℂ E)) ^ i) x := fun i => by
        induction i with
        | zero => exact fun x => rfl
        | succ i ih => exact fun x => by rw [pow_succ, pow_succ]; exact ih _
      obtain ⟨k, hk⟩ := (End.mem_maxGenEigenspace _ _ _).1 hv
      have hv' : (v : E) ∈ End.maxGenEigenspace (T : End ℂ E) μ :=
        (End.mem_maxGenEigenspace _ _ _).2 ⟨k, by rw [← hAp, hk]; rfl⟩
      by_cases hv0 : (v : E) = 0
      · show (v : E) ∈ _; rw [hv0]; exact Submodule.zero_mem _
      refine maxGen_le_genSpace (not_lt.1 fun hμ => ?_) hv'
      obtain ⟨i, hw0, hw⟩ := eigen_of_gen T hv' hv0
      set w := ((T - μ • 1) ^ i) (v : E) with hwdef
      have hPc : Commute P (T - μ • 1) :=
        (show Commute P T from ContinuousLinearMap.ext hcomm).sub_right
          ((Commute.one_right P).smul_right μ)
      have hPw : P w = w := by
        have e1 : P w = ((T - μ • 1) ^ i) (P v) :=
          congrArg (fun B : E →L[ℂ] E => B v) (hPc.pow_right i).eq
        have e2 : P (v : E) = v := by obtain ⟨y, hy⟩ := v.2; rw [← hy]; exact hs.idem y
        rw [e1, e2]
      have hr2 : 0 < r₂ := h.1.trans hρ2
      -- `‖w‖ ≤ C (|μ| / r₂)^m ‖w‖`
      have hb : ∀ m : ℕ, ‖w‖ ≤ C * ‖w‖ * (‖μ‖ / r₂) ^ m := fun m => by
        obtain ⟨V, hV, -, hVb⟩ := hu m
        have := hVb (((T.restrictScalars ℝ) ^ m) w)
        rw [hV, rs_pow, pow_eigen hw, norm_smul, norm_pow,
          show (P.restrictScalars ℝ) w = w from hPw] at this
        refine this.trans (le_of_eq ?_)
        rw [div_pow]; ring
      have hlim := (tendsto_pow_atTop_nhds_zero_of_lt_one (r := ‖μ‖ / r₂) (by positivity)
        ((div_lt_one hr2).2 (hμ.trans hρ2))).const_mul (C * ‖w‖)
      rw [mul_zero] at hlim
      exact hw0 (norm_le_zero_iff.1 (ge_of_tendsto' hlim hb))
    have htop := congrArg (Submodule.map P.range.subtype) (End.iSup_maxGenEigenspace_eq_top A)
    rw [Submodule.map_iSup, Submodule.map_top, Submodule.range_subtype] at htop
    rw [← htop]
    exact iSup_le hle
  · refine iSup₂_le fun z hz v hv => ?_
    have hQc : Commute (1 - P) (T - z • 1) :=
      ((Commute.one_left T).sub_left (show Commute P T from ContinuousLinearMap.ext hcomm)).sub_right
        ((Commute.one_right (1 - P)).smul_right z)
    by_cases hu0 : v - P v = 0
    · exact ⟨v, (sub_eq_zero.1 hu0).symm⟩
    exfalso
    have hu1 : v - P v ∈ End.maxGenEigenspace (T : End ℂ E) z := by
      refine sub_mem hv ?_
      exact End.mapsTo_maxGenEigenspace_of_comm (f := (T : End ℂ E)) (g := (P : End ℂ E))
        (LinearMap.ext fun x => (hcomm x).symm) z hv
    obtain ⟨i, hw0, hw⟩ := eigen_of_gen T hu1 hu0
    refine small_eigen (K := C * ‖((T - z • 1) ^ i) v‖) hw0 hw h1 (h1ρ.trans_le hz) fun m => ?_
    have e1 : ((T - z • 1) ^ i) (v - P v)
        = ((T - z • 1) ^ i) v - P (((T - z • 1) ^ i) v) :=
      (congrArg (fun B : E →L[ℂ] E => B v) (hQc.pow_right i).eq).symm
    have := hst m (((T - z • 1) ^ i) v)
    rw [rs_pow] at this
    rw [e1]
    exact this.trans (le_of_eq (by ring))

end Range

/-- **Main theorem (complex Banach space).** Suppose that one power of `T` satisfies the two-norm
estimate with constant less than `ρ^j`. No condition on eigenvalues of modulus `ρ` is needed.
There is a bounded projection `P` that commutes with `T`, with finite-dimensional range equal to the
sum of all generalized eigenspaces with `|z| ≥ ρ`; `‖Tⁿ(1 - P)‖ ≤ C qⁿ` with `q < ρ`; and `P` maps each
closed `T`-invariant subspace into itself. -/
theorem exists_spectral_projection [CompleteSpace E] {T : E →L[ℂ] E} {ρ : ℝ} (h : QCAt T ρ) :
    ∃ P : E →L[ℂ] E, P * P = P ∧ Commute P T ∧ P.range = genSpace T ρ ∧
      FiniteDimensional ℂ P.range ∧
      (∃ q C : ℝ, 0 < q ∧ q < ρ ∧ 0 ≤ C ∧ ∀ n : ℕ, ‖T ^ n * (1 - P)‖ ≤ C * q ^ n) ∧
      ∀ Z : Submodule ℂ E, IsClosed (Z : Set E) → (∀ x ∈ Z, T x ∈ Z) → ∀ x ∈ Z, P x ∈ Z := by
  obtain ⟨s, ⟨hq, hg⟩, hsρ⟩ := (h.eventually_gap.and self_mem_nhdsWithin).exists
  obtain ⟨P, hP⟩ := hq.split fun z x hz hx => hg z x hz.ge (hz.trans_lt hsρ) hx
  refine ⟨P, ContinuousLinearMap.ext hP.idem, ContinuousLinearMap.ext hP.comm,
    (range_eq hq hP).trans (genSpace_eq_of_gap (le_of_lt hsρ) hg), finite_range hq hP, ?_, ?_⟩
  · obtain ⟨r₁, r₂, C, h1, h1ρ, hρ2, hC, hst, hu⟩ := hP.rates
    refine ⟨r₁, C, h1, h1ρ.trans hsρ, hC, fun n => ?_⟩
    refine ContinuousLinearMap.opNorm_le_bound _ (by positivity) fun x => ?_
    have := hst n x
    rwa [rs_pow] at this
  · intro Z hZc hZ x hx
    have : CompleteSpace Z := hZc.completeSpace_coe
    obtain ⟨P', hP'⟩ := (hq.res Z hZ).split fun z y hz hy => Subtype.ext
      (hg z y hz.ge (hz.trans_lt hsρ) (congrArg Subtype.val hy))
    have := hP'.intertwine hP (Z.subtypeL.restrictScalars ℝ) (fun _ => rfl) ⟨x, hx⟩
    have e : ((P' ⟨x, hx⟩ : Z) : E) = P x := this
    rw [← e]; exact (P' ⟨x, hx⟩).2

/-- Ranges on two levels: if `B T = T' B`, `B` has dense range, and `B (ran P)` is closed, then
`ran P' = B (ran P)`. For real or complex spaces. -/
theorem range_of_dense {X X' : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]
    [NormedAddCommGroup X'] [NormedSpace ℝ X'] {T P : X →L[ℝ] X} {T' P' : X' →L[ℝ] X'} {ρ : ℝ}
    (h : Split T ρ P) (h' : Split T' ρ P') (B : X →L[ℝ] X') (hB : ∀ x, B (T x) = T' (B x))
    (hd : DenseRange B) (hcl : IsClosed (B '' Set.range P)) : Set.range P' = B '' Set.range P := by
  have hBP := h.intertwine h' B hB
  apply Subset.antisymm
  · rintro _ ⟨y, rfl⟩
    refine hcl.closure_subset (map_mem_closure P'.continuous (hd y) ?_)
    rintro _ ⟨x, rfl⟩
    exact ⟨P x, ⟨x, rfl⟩, hBP x⟩
  · rintro _ ⟨_, ⟨x, rfl⟩, rfl⟩; exact ⟨B x, (hBP x).symm⟩

/-- **Regularity of generalized eigenvectors.** `J : X^k → X^{k-1}` intertwines `T` and `T'` and has
dense range. If both levels satisfy the estimate at `ρ`, then the generalized eigenvectors with
`|z| ≥ ρ` on the lower level are exactly the images of those on the upper level. -/
theorem genSpace_levels {E' : Type*} [NormedAddCommGroup E'] [NormedSpace ℂ E'] [CompleteSpace E]
    [CompleteSpace E'] {T : E →L[ℂ] E} {T' : E' →L[ℂ] E'} {ρ : ℝ} (h : QCAt T ρ) (h' : QCAt T' ρ)
    (J : E →L[ℂ] E') (hJ : ∀ x, J (T x) = T' (J x)) (hd : DenseRange J) :
    genSpace T' ρ = (genSpace T ρ).map (J : E →ₗ[ℂ] E') := by
  obtain ⟨s, ⟨⟨hq, hg⟩, hq', hg'⟩, hsρ⟩ :=
    ((h.eventually_gap.and h'.eventually_gap).and self_mem_nhdsWithin).exists
  obtain ⟨P, hP⟩ := hq.split fun z x hz hx => hg z x hz.ge (hz.trans_lt hsρ) hx
  obtain ⟨P', hP'⟩ := hq'.split fun z x hz hx => hg' z x hz.ge (hz.trans_lt hsρ) hx
  have e := (range_eq hq hP).trans (genSpace_eq_of_gap (le_of_lt hsρ) hg)
  have e' := (range_eq hq' hP').trans (genSpace_eq_of_gap (le_of_lt hsρ) hg')
  have hfin := finite_range hq hP
  rw [← e, ← e']
  refine SetLike.coe_injective (range_of_dense hP hP' (J.restrictScalars ℝ) hJ hd ?_)
  exact Submodule.isClosed_of_finiteDimensional (P.range.map (J : E →ₗ[ℂ] E'))

end Spectral

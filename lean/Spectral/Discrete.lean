import Spectral.Gauge

/-! # Discrete spectrum outside the radius of quasi-compactness

`T` is a bounded operator on a complex Banach space with `QCAt T ρ`. Then
* each spectral value `z` with `|z| ≥ ρ` is an eigenvalue (`hasEigenvalue`);
* the sum of all generalized eigenspaces with `|z| ≥ ρ` is finite-dimensional (`finite_genSpace`);
* there are finitely many such `z` (`finite_spectrum`), and each is isolated (`isolated`).
The proofs use Riesz's lemma, as for compact operators. -/

namespace Spectral
open Set Filter Topology Module

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]

/-- `z^j - T^j = Q (z - T)` with `Q` a polynomial in `T`. -/
lemma pow_factor (T : E →L[ℂ] E) (z : ℂ) (j : ℕ) : ∃ Q : E →L[ℂ] E, Commute Q T ∧
    z ^ j • (1 : E →L[ℂ] E) - T ^ j = Q * (z • 1 - T) := by
  have hc : Commute (z • (1 : E →L[ℂ] E)) T := (Commute.one_left T).smul_left z
  refine ⟨∑ i ∈ Finset.range j, (z • (1 : E →L[ℂ] E)) ^ i * T ^ (j - 1 - i), ?_, ?_⟩
  · exact Commute.sum_left _ _ _ fun i _ => (hc.pow_left i).mul_left ((Commute.refl T).pow_left _)
  · rw [hc.geom_sum₂_mul, smul_pow, one_pow]

/-- Riesz's lemma for a closed proper subspace `F` of `G`. -/
lemma riesz_pair {F G : Submodule ℂ E} (hF : IsClosed (F : Set E)) (hFG : F < G) :
    ∃ x ∈ G, ‖x‖ = 1 ∧ ∀ y ∈ F, 1 / 2 ≤ ‖x - y‖ := by
  obtain ⟨x, hxG, hxF⟩ := exists_mem_notMem_of_lt hFG
  obtain ⟨y, -, hy1, hy2⟩ := riesz_lemma_of_lt_one (F := F.comap G.subtype)
    (hF.preimage continuous_subtypeVal) ⟨⟨x, hxG⟩, hxF⟩ (r := 1 / 2) (by norm_num)
  exact ⟨y, y.2, hy1, fun w hw => hy2 ⟨w, hFG.le hw⟩ hw⟩

namespace QCAt
variable {T : E →L[ℂ] E} {ρ : ℝ}

/-- `z - T` is bounded below if `z` is not an eigenvalue. -/
lemma antilipschitz [CompleteSpace E] (h : QCAt T ρ) {z : ℂ} (hz : ρ ≤ ‖z‖)
    (hne : ∀ x, T x = z • x → x = 0) : ∃ K, AntilipschitzWith K (z • 1 - T : E →L[ℂ] E) := by
  obtain ⟨h0, j, hj, a, ha, haρ, p, hp, hT⟩ := h
  obtain ⟨Q, -, hQ⟩ := pow_factor T z j
  set S : E →L[ℂ] E := z • 1 - T with hS
  have haz : a < ‖z‖ ^ j := haρ.trans_le (pow_le_pow_left₀ h0.le hz j)
  rw [antilipschitzWith_iff_exists_mul_le_norm]
  by_contra! hcon
  have hu : ∀ n : ℕ, ∃ x : E, ‖x‖ = 1 ∧ ‖S x‖ < 1 / ((n : ℝ) + 1) := fun n => by
    obtain ⟨x, hx⟩ := hcon (1 / ((n : ℝ) + 1)) (by positivity)
    have hx0 : x ≠ 0 := by rintro rfl; simp at hx
    refine ⟨((‖x‖⁻¹ : ℝ) : ℂ) • x, by simpa using norm_smul_inv_norm (𝕜 := ℂ) hx0, ?_⟩
    have hx1 : 0 < ‖x‖ := norm_pos_iff.2 hx0
    rw [map_smul, norm_smul, Complex.norm_real, norm_inv, norm_norm, inv_mul_lt_iff₀ hx1, mul_comm]
    exact hx
  choose u hu1 hu2 using hu
  obtain ⟨φ, hφ, hφp⟩ := hp u ⟨1, fun n => (hu1 n).le⟩
  have hSu : Tendsto (fun n => S (u (φ n))) atTop (𝓝 0) :=
    (squeeze_zero_norm (fun n => (hu2 n).le) tendsto_one_div_add_atTop_nhds_zero_nat).comp
      hφ.tendsto_atTop
  have hest : ∀ x, (‖z‖ ^ j - a) * ‖x‖ ≤ ‖Q‖ * ‖S x‖ + p x := fun x => by
    have e1 : z ^ j • x = Q (S x) + (T ^ j) x := by
      have := congrArg (fun A : E →L[ℂ] E => A x) hQ
      exact sub_eq_iff_eq_add.1 this
    have e2 : ‖z‖ ^ j * ‖x‖ ≤ ‖Q‖ * ‖S x‖ + (a * ‖x‖ + p x) := by
      rw [← norm_pow, ← norm_smul, e1]
      exact (norm_add_le _ _).trans (add_le_add (Q.le_opNorm _) (hT x))
    linarith
  have hcau : CauchySeq fun n => u (φ n) := by
    refine Metric.cauchySeq_iff.2 fun ε hε => ?_
    set c := ‖z‖ ^ j - a with hc
    have hc0 : 0 < c := sub_pos.2 haz
    obtain ⟨N, hN⟩ := hφp (c * ε / 2) (by positivity)
    have hS0 : Tendsto (fun n => ‖Q‖ * ‖S (u (φ n))‖) atTop (𝓝 0) := by
      simpa using hSu.norm.const_mul ‖Q‖
    obtain ⟨M, hM⟩ := eventually_atTop.1
      (hS0.eventually_lt_const (show (0 : ℝ) < c * ε / 4 by positivity))
    refine ⟨max N M, fun m hm n hn => ?_⟩
    have e1 := hN m ((le_max_left _ _).trans hm) n ((le_max_left _ _).trans hn)
    have e2 := hM m ((le_max_right _ _).trans hm)
    have e3 := hM n ((le_max_right _ _).trans hn)
    have e4 := hest (u (φ m) - u (φ n))
    have e5 : ‖Q‖ * ‖S (u (φ m) - u (φ n))‖ ≤ ‖Q‖ * ‖S (u (φ m))‖ + ‖Q‖ * ‖S (u (φ n))‖ := by
      rw [← mul_add, map_sub]; exact mul_le_mul_of_nonneg_left (norm_sub_le _ _) (norm_nonneg _)
    rw [dist_eq_norm]
    exact lt_of_mul_lt_mul_left (by linarith) hc0.le
  obtain ⟨x, hx⟩ := cauchySeq_tendsto_of_complete hcau
  have hx1 : ‖x‖ = 1 := tendsto_nhds_unique hx.norm (by simp [hu1])
  have hSx : S x = 0 := tendsto_nhds_unique ((S.continuous.tendsto x).comp hx) hSu
  have := hne x (sub_eq_zero.1 hSx).symm
  rw [this, norm_zero] at hx1
  exact zero_ne_one hx1

/-- **Each spectral value with `|z| ≥ ρ` is an eigenvalue.** -/
theorem exists_eigenvector [CompleteSpace E] (h : QCAt T ρ) {z : ℂ} (hz : ρ ≤ ‖z‖)
    (hs : z ∈ spectrum ℂ T) : ∃ x ≠ 0, T x = z • x := by
  by_contra! hcon
  replace hcon : ∀ x, T x = z • x → x = 0 := fun x hx => by_contra fun h0 => hcon x h0 hx
  obtain ⟨K, hK⟩ := h.antilipschitz hz hcon
  obtain ⟨j, hj, a, ha, haρ, hqc⟩ := h.four
  obtain ⟨Q, hQT, hQ⟩ := pow_factor T z j
  set S : E →L[ℂ] E := z • 1 - T with hS
  have hST : Commute S T := ((Commute.one_left T).smul_left z).sub_left (Commute.refl T)
  have hQS : Commute Q S := ((Commute.one_right Q).smul_right z).sub_right hQT
  have hcl := hK.isClosedEmbedding S.uniformContinuous
  have hsurj : ¬ Function.Surjective S := fun hsu => hs (by
    rw [spectrum.mem_resolventSet_iff, ContinuousLinearMap.isUnit_iff_bijective, Algebra.algebraMap_eq_smul_one]
    exact ⟨hK.injective, hsu⟩)
  let V : ℕ → Submodule ℂ E := fun n => (S ^ n).range
  have hVs : ∀ n, V (n + 1) ≤ V n := fun n => by
    rintro _ ⟨y, rfl⟩; exact ⟨S y, by rw [pow_succ]; rfl⟩
  have hVa : Antitone V := antitone_nat_of_succ_le (f := V) hVs
  have hVcl : ∀ n, IsClosed (V n : Set E) := fun n => by
    induction n with
    | zero =>
      have : (V 0 : Set E) = univ := eq_univ_of_forall fun x => ⟨x, by simp⟩
      rw [this]; exact isClosed_univ
    | succ n ih =>
      have : (V (n + 1) : Set E) = S '' (V n) := by
        ext x; constructor
        · rintro ⟨y, rfl⟩; exact ⟨(S ^ n) y, ⟨y, rfl⟩, by rw [pow_succ']; rfl⟩
        · rintro ⟨_, ⟨y, rfl⟩, rfl⟩; exact ⟨y, by rw [pow_succ']; rfl⟩
      rw [this]; exact hcl.isClosedMap _ ih
  have hinj : ∀ (n : ℕ) (x y : E), (S ^ n) x = (S ^ n) y → x = y := fun n => by
    induction n with
    | zero => exact fun x y hxy => by simpa using hxy
    | succ n ih => rw [pow_succ]; exact fun x y hxy => hK.injective (ih _ _ hxy)
  have hlt : ∀ n, V (n + 1) < V n := fun n => by
    refine lt_of_le_of_ne (hVs n) fun heq => hsurj fun x => ?_
    have : (S ^ n) x ∈ V (n + 1) := by rw [heq]; exact ⟨x, rfl⟩
    obtain ⟨y, hy⟩ := this
    exact ⟨y, hinj n _ _ (by rw [← hy]; rw [pow_succ]; rfl)⟩
  have hf : ∀ n, ∃ x ∈ V n, ‖x‖ = 1 ∧ ∀ y ∈ V (n + 1), 1 / 2 ≤ ‖x - y‖ := fun n =>
    riesz_pair (hVcl (n + 1)) (hlt n)
  choose f hfV hf1 hfd using hf
  have hTV : ∀ (A : E →L[ℂ] E), Commute A S → ∀ n, ∀ x ∈ V n, A x ∈ V n := by
    rintro A hA n _ ⟨y, rfl⟩
    exact ⟨A y, (congrArg (fun B : E →L[ℂ] E => B y) (hA.pow_right n).eq).symm⟩
  have hSV : ∀ n, ∀ x ∈ V n, S x ∈ V (n + 1) := by
    rintro n _ ⟨y, rfl⟩; exact ⟨y, by rw [pow_succ']; rfl⟩
  refine hqc.no_separated ha (c := ρ ^ j / 2) (by linarith) f hf1 fun m n hmn => ?_
  have hzj : ρ ^ j ≤ ‖z ^ j‖ := by rw [norm_pow]; exact pow_le_pow_left₀ h.1.le hz j
  have hz0 : z ^ j ≠ 0 := norm_pos_iff.1 ((pow_pos h.1 j).trans_le hzj)
  set w := Q (S (f m)) + (T ^ j) (f n) with hw
  have hwV : w ∈ V (m + 1) := add_mem (hTV Q hQS _ _ (hSV m _ (hfV m)))
    (hVa hmn (hTV (T ^ j) (hST.symm.pow_left j) n _ (hfV n)))
  have e1 : z ^ j • f m = Q (S (f m)) + (T ^ j) (f m) := by
    have := congrArg (fun A : E →L[ℂ] E => A (f m)) hQ
    exact sub_eq_iff_eq_add.1 this
  have e2 : (T ^ j) (f m) - (T ^ j) (f n) = z ^ j • (f m - (z ^ j)⁻¹ • w) := by
    rw [smul_sub, smul_inv_smul₀ hz0, e1, hw]; abel
  rw [norm_sub_rev, e2, norm_smul]
  have e3 := hfd m _ (Submodule.smul_mem _ (z ^ j)⁻¹ hwV)
  have := mul_le_mul hzj e3 (by norm_num) (norm_nonneg _)
  linarith

theorem hasEigenvalue [CompleteSpace E] (h : QCAt T ρ) {z : ℂ} (hz : ρ ≤ ‖z‖)
    (hs : z ∈ spectrum ℂ T) : End.HasEigenvalue (T : End ℂ E) z := by
  obtain ⟨x, hx, hTx⟩ := h.exists_eigenvector hz hs
  exact End.hasEigenvalue_of_hasEigenvector (x := x) ⟨End.mem_eigenspace_iff.2 hTx, hx⟩

end QCAt

/-- The sum of all generalized eigenspaces of `T` with `|z| ≥ ρ`. -/
def genSpace (T : E →L[ℂ] E) (ρ : ℝ) : Submodule ℂ E :=
  ⨆ z : ℂ, ⨆ _ : ρ ≤ ‖z‖, End.maxGenEigenspace (T : End ℂ E) z

lemma maxGen_le_genSpace {T : E →L[ℂ] E} {ρ : ℝ} {z : ℂ} (hz : ρ ≤ ‖z‖) :
    End.maxGenEigenspace (T : End ℂ E) z ≤ genSpace T ρ :=
  le_iSup₂_of_le z hz le_rfl

/-- One step: a finite-dimensional invariant subspace that does not contain a generalized eigenspace
can be enlarged by one dimension. -/
lemma enlarge (T : E →L[ℂ] E) (z : ℂ) (M : Submodule ℂ E)
    (hM : ¬ End.maxGenEigenspace (T : End ℂ E) z ≤ M) :
    ∃ w ∉ M, T w - z • w ∈ M := by
  obtain ⟨x, hx, hxM⟩ := not_le_iff_exists_mem_notMem.1 hM
  obtain ⟨k, hk⟩ := (End.mem_maxGenEigenspace _ _ _).1 hx
  have hex : ∃ i : ℕ, (((T : End ℂ E) - z • (1 : End ℂ E)) ^ i) x ∈ M := ⟨k, by rw [hk]; exact M.zero_mem⟩
  classical
  have h0 : Nat.find hex ≠ 0 := fun h0 => hxM (by
    have := Nat.find_spec hex; rw [h0] at this; simpa using this)
  obtain ⟨i, hi⟩ := Nat.exists_eq_succ_of_ne_zero h0
  refine ⟨_, Nat.find_min hex (m := i) (by omega), ?_⟩
  have := Nat.find_spec hex
  rw [hi, pow_succ'] at this
  exact this

namespace QCAt
variable {T : E →L[ℂ] E} {ρ : ℝ}

/-- **Finite algebraic multiplicity, for all `|z| ≥ ρ` together.** -/
theorem finite_genSpace (h : QCAt T ρ) : FiniteDimensional ℂ (genSpace T ρ) := by
  by_contra hcon
  let Good := {M : Submodule ℂ E // FiniteDimensional ℂ M ∧ ∀ x ∈ M, T x ∈ M}
  have step : ∀ M : Good, ∃ M' : Good, M.1 < M'.1 ∧ ∃ z : ℂ, ρ ≤ ‖z‖ ∧
      ∀ x ∈ M'.1, T x - z • x ∈ M.1 := by
    rintro ⟨M, hfd, hinv⟩
    have : ∃ z : ℂ, ρ ≤ ‖z‖ ∧ ¬ End.maxGenEigenspace (T : End ℂ E) z ≤ M := by
      by_contra! hall
      exact hcon (Submodule.finiteDimensional_of_le (iSup₂_le hall))
    obtain ⟨z, hz, hzM⟩ := this
    obtain ⟨w, hwM, hw⟩ := enlarge T z M hzM
    have key : ∀ x ∈ M ⊔ Submodule.span ℂ {w}, T x - z • x ∈ M := fun x hx => by
      obtain ⟨m, hm, v, hv, rfl⟩ := Submodule.mem_sup.1 hx
      obtain ⟨c, rfl⟩ := Submodule.mem_span_singleton.1 hv
      have : T (m + c • w) - z • (m + c • w) = (T m - z • m) + c • (T w - z • w) := by
        rw [map_add, map_smul]; module
      rw [this]
      exact add_mem (sub_mem (hinv m hm) (M.smul_mem z hm)) (M.smul_mem c hw)
    refine ⟨⟨M ⊔ Submodule.span ℂ {w}, inferInstance, fun x hx => ?_⟩, ?_, z, hz, key⟩
    · have := add_mem (Submodule.mem_sup_left (key x hx) : _ ∈ M ⊔ Submodule.span ℂ {w})
        (Submodule.smul_mem _ z hx)
      rwa [sub_add_cancel] at this
    · exact lt_of_le_of_ne le_sup_left fun heq => hwM (by
        rw [show M = M ⊔ Submodule.span ℂ {w} from heq]
        exact Submodule.mem_sup_right (Submodule.mem_span_singleton_self w))
  choose next hlt z hz hzM using step
  let M : ℕ → Good := fun n => Nat.rec ⟨⊥, inferInstance, by simp⟩ (fun _ N => next N) n
  have hMlt : ∀ n, (M n).1 < (M (n + 1)).1 := fun n => hlt (M n)
  have hMm : Monotone fun n => (M n).1 := monotone_nat_of_le_succ fun n => (hMlt n).le
  have hf : ∀ n, ∃ x ∈ (M (n + 1)).1, ‖x‖ = 1 ∧ ∀ y ∈ (M n).1, 1 / 2 ≤ ‖x - y‖ := fun n =>
    haveI := (M n).2.1
    riesz_pair (Submodule.isClosed_of_finiteDimensional (M n).1) (hMlt n)
  choose f hfM hf1 hfd using hf
  obtain ⟨j, hj, a, ha, haρ, hqc⟩ := h.four
  have hpow : ∀ (n i : ℕ), ∀ x ∈ (M n).1, (T ^ i) x ∈ (M n).1 := fun n i => by
    induction i with
    | zero => exact fun x hx => by simpa using hx
    | succ i ih => exact fun x hx => by rw [pow_succ']; exact (M n).2.2 _ (ih x hx)
  -- `z^j x - T^j x ∈ M_n` for `x ∈ M_{n+1}`
  have hdiff : ∀ (n i : ℕ), ∀ x ∈ (M (n + 1)).1, z (M n) ^ i • x - (T ^ i) x ∈ (M n).1 :=
    fun n i => by
      induction i with
      | zero => exact fun x _ => by simp
      | succ i ih =>
        intro x hx
        have e : z (M n) ^ (i + 1) • x - (T ^ (i + 1)) x
            = z (M n) • (z (M n) ^ i • x - (T ^ i) x)
              - (T ((T ^ i) x) - z (M n) • (T ^ i) x) := by
          rw [pow_succ' T]; show _ - T ((T ^ i) x) = _; rw [pow_succ']; module
        rw [e]
        exact sub_mem (Submodule.smul_mem _ _ (ih x hx)) (hzM (M n) _ (hpow (n + 1) i x hx))
  refine hqc.no_separated ha (c := ρ ^ j / 2) (by linarith) f hf1 fun m n hmn => ?_
  set l := z (M n) ^ j with hl
  have hzj : ρ ^ j ≤ ‖l‖ := by rw [hl, norm_pow]; exact pow_le_pow_left₀ h.1.le (hz _) j
  have hz0 : l ≠ 0 := norm_pos_iff.1 ((pow_pos h.1 j).trans_le hzj)
  set w := (l • f n - (T ^ j) (f n)) + (T ^ j) (f m) with hw
  have hwM : w ∈ (M n).1 := add_mem (hdiff n j _ (hfM n)) (hpow n j _ (hMm hmn (hfM m)))
  have e2 : (T ^ j) (f n) - (T ^ j) (f m) = l • (f n - l⁻¹ • w) := by
    rw [smul_sub, smul_inv_smul₀ hz0, hw]; abel
  rw [e2, norm_smul]
  have := mul_le_mul hzj (hfd n _ (Submodule.smul_mem _ l⁻¹ hwM)) (by norm_num) (norm_nonneg _)
  linarith

lemma genSpace_inv (T : E →L[ℂ] E) (ρ : ℝ) : ∀ x ∈ genSpace T ρ, T x ∈ genSpace T ρ := by
  have : genSpace T ρ ≤ (genSpace T ρ).comap (T : E →ₗ[ℂ] E) := iSup₂_le fun z hz x hx =>
    maxGen_le_genSpace hz (End.mapsTo_maxGenEigenspace_of_comm (Commute.refl (T : End ℂ E)) z hx)
  exact this

/-- Finitely many eigenvalues with `|z| ≥ ρ`. -/
theorem finite_eigenvalues (h : QCAt T ρ) :
    {z : ℂ | ρ ≤ ‖z‖ ∧ End.HasEigenvalue (T : End ℂ E) z}.Finite := by
  have := h.finite_genSpace
  refine (End.finite_hasEigenvalue ((T : E →ₗ[ℂ] E).restrict (genSpace_inv T ρ))).subset ?_
  rintro z ⟨hz, hev⟩
  obtain ⟨x, hx⟩ := hev.exists_hasEigenvector
  have hxG : x ∈ genSpace T ρ := maxGen_le_genSpace hz
    ((End.mem_maxGenEigenspace _ _ _).2 ⟨1, by
      rw [pow_one]; exact sub_eq_zero.2 hx.apply_eq_smul⟩)
  exact End.hasEigenvalue_of_hasEigenvector (x := ⟨x, hxG⟩)
    ⟨End.mem_eigenspace_iff.2 (Subtype.ext hx.apply_eq_smul), fun h0 => hx.2 (congrArg Subtype.val h0)⟩

/-- **Finitely many spectral values with `|z| ≥ ρ`.** -/
theorem finite_spectrum [CompleteSpace E] (h : QCAt T ρ) :
    {z ∈ spectrum ℂ T | ρ ≤ ‖z‖}.Finite :=
  h.finite_eigenvalues.subset fun _ hz => ⟨hz.2, h.hasEigenvalue hz.2 hz.1⟩

/-- **Each point `z` with `|z| ≥ ρ` has a punctured neighborhood in the resolvent set.** -/
theorem isolated [CompleteSpace E] (h : QCAt T ρ) {z : ℂ} (hz : ρ ≤ ‖z‖) :
    ∀ᶠ w in 𝓝[≠] z, w ∈ resolventSet ℂ T := by
  obtain ⟨ρ', hρ', h'⟩ := h.shrink
  have h1 : ∀ᶠ w in 𝓝[≠] z, ρ' < ‖w‖ :=
    ((continuous_norm.tendsto z).eventually_const_lt (hρ'.trans_le hz)).filter_mono nhdsWithin_le_nhds
  have h2 : ∀ᶠ w in 𝓝[≠] z, w ∉ {w ∈ spectrum ℂ T | ρ' ≤ ‖w‖} \ {z} := by
    have hc := (h'.finite_spectrum.subset (sdiff_subset (t := {z}))).isClosed
    exact (hc.isOpen_compl.eventually_mem (by simp)).filter_mono nhdsWithin_le_nhds
  filter_upwards [h1, h2, self_mem_nhdsWithin] with w hw1 hw2 hw3
  by_contra hw
  exact hw2 ⟨⟨hw, hw1.le⟩, hw3⟩

end QCAt
end Spectral

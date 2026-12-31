import Rigidity.Minkowski

/-! # Maps of a dense subset of a diamond that preserve timelike separations

No linearity and no continuity is assumed. `lorentz_of_dense` formalizes this step of Section 48.4 of
`astra/ROUND4_RIGIDITY.md`: "Polarization gives preservation of all pairings ... one Lorentz map `A`
works throughout". Its hypotheses are the conclusions of the step before it: `F` preserves the
Minkowski length of each point and of each ordered timelike difference. `Rigidity.Limit` derives them
from equality of lengths (48.3) in the limiting metric.

Not formalized: the passage from the rescaled charts to the map `F` and to (48.3), that is, the
boosted charts (48.2), the lift of the diamond, the extraction of the subsequence, and the two
comparisons of length. -/

open Set Filter Topology

namespace Rigidity

variable {n : ℕ}

/-- The open diamond between `0` and `e₀`. -/
def diamond (n : ℕ) : Set (V n) := {x | Fut x ∧ Fut (e0 - x)}

theorem isOpen_diamond : IsOpen (diamond n) :=
  (isOpen_fut continuous_id).inter (isOpen_fut (continuous_const.sub continuous_id))

theorem smul_e0_mem {t : ℝ} (h0 : 0 < t) (h1 : t < 1) : t • (e0 : V n) ∈ diamond n := by
  refine ⟨fut_e0.smul h0, ?_⟩
  have : (e0 : V n) - t • e0 = (1 - t) • e0 := by module
  rw [this]; exact fut_e0.smul (by linarith)

theorem tendsto_smul_zero (v : V n) : Tendsto (fun t : ℝ => t • v) (𝓝[>] 0) (𝓝 0) := by
  have : Continuous fun t : ℝ => t • v := by fun_prop
  simpa using (this.tendsto 0).mono_left nhdsWithin_le_nhds

/-- An ordered family of `n+1` anchor directions: `(i+1) e₀ + ½ eᵢ`, and `e₀` for `i = 0`. -/
noncomputable def anchor (i : Fin (n + 1)) : V n :=
  ((i : ℕ) + 1 : ℝ) • e0 + if i = 0 then 0 else (1 / 2 : ℝ) • Pi.single i 1

theorem anchor_zero (i : Fin (n + 1)) : anchor i 0 = (i : ℕ) + 1 := by
  by_cases h : i = 0 <;> simp [anchor, e0, h, eq_comm]

theorem anchor_succ (i : Fin (n + 1)) (j : Fin n) :
    anchor i j.succ = if i = j.succ then 1 / 2 else 0 := by
  by_cases h : i = 0
  · simp [anchor, e0, h, Fin.succ_ne_zero, (Fin.succ_ne_zero _).symm]
  · simp [anchor, e0, h, Fin.succ_ne_zero, Pi.single_apply, eq_comm]

theorem sum_ite_sq_le (i : Fin (n + 1)) (c : ℝ) :
    ∑ j : Fin n, (if i = j.succ then c else 0) ^ 2 ≤ c ^ 2 := by
  refine Fin.cases ?_ (fun k => ?_) i
  · simp [(Fin.succ_ne_zero _).symm, sq_nonneg]
  · simp [ite_pow, Fin.succ_inj]

theorem anchor_fut (i : Fin (n + 1)) : Fut (anchor i) := by
  have hi : (0 : ℝ) ≤ (i : ℕ) := by positivity
  refine ⟨by rw [anchor_zero]; positivity, ?_⟩
  have := sum_ite_sq_le i (1 / 2)
  simp only [η_apply, anchor_zero, anchor_succ, ← sq]
  nlinarith

theorem anchor_sub_fut {i j : Fin (n + 1)} (h : i < j) : Fut (anchor j - anchor i) := by
  have hi : ((i : ℕ) : ℝ) + 1 ≤ (j : ℕ) := by exact_mod_cast h
  refine ⟨by simp only [Pi.sub_apply, anchor_zero]; linarith, ?_⟩
  have h1 := sum_ite_sq_le i (1 / 2)
  have h2 := sum_ite_sq_le j (1 / 2)
  have h3 : ∑ k : Fin n, ((if j = k.succ then (1 / 2 : ℝ) else 0) -
      (if i = k.succ then 1 / 2 else 0)) ^ 2 ≤ (1 / 2) ^ 2 + (1 / 2) ^ 2 := by
    refine le_trans ?_ (add_le_add h2 h1)
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_le_sum fun k _ => ?_
    split_ifs <;> norm_num
  simp only [η_apply, Pi.sub_apply, anchor_zero, anchor_succ, ← sq]
  nlinarith

theorem anchor_li : LinearIndependent ℝ (anchor : Fin (n + 1) → V n) := by
  rw [Fintype.linearIndependent_iff]
  intro g hg
  have hs : ∀ j : Fin n, g j.succ = 0 := by
    intro j
    have := congrFun hg j.succ
    simpa [Finset.sum_apply, anchor_succ] using this
  have h0 : g 0 = 0 := by
    have := congrFun hg 0
    simpa [Finset.sum_apply, anchor_zero, Fin.sum_univ_succ, hs] using this
  exact fun i => Fin.cases h0 hs i

/-- **Anchors.** Before each point `x` of the diamond, a dense subset `S` contains `n+1` linearly
independent points that are ordered among themselves. -/
theorem exists_anchors {S : Set (V n)} (hd : diamond n ⊆ closure S) {x : V n} (hx : Fut x) :
    ∃ a : Fin (n + 1) → V n, (∀ i, a i ∈ S ∩ diamond n) ∧ LinearIndependent ℝ a ∧
      (∀ i, Fut (x - a i)) ∧ ∀ i j, i < j → Fut (a j - a i) := by
  let O : Set (Fin (n + 1) → V n) := {a | LinearIndependent ℝ a ∧ (∀ i, a i ∈ diamond n) ∧
      (∀ i, Fut (x - a i)) ∧ ∀ i j, i < j → Fut (a j - a i)}
  have hO : IsOpen O := by
    have h1 : IsOpen {a : Fin (n + 1) → V n | LinearIndependent ℝ a} :=
      isOpen_setOfPred_linearIndependent
    have h2 : IsOpen {a : Fin (n + 1) → V n | ∀ i, a i ∈ diamond n} := by
      simp only [ofPred_forall]
      exact isOpen_iInter_of_finite fun i => isOpen_diamond.preimage (continuous_apply i)
    have h3 : IsOpen {a : Fin (n + 1) → V n | ∀ i, Fut (x - a i)} := by
      simp only [ofPred_forall]
      exact isOpen_iInter_of_finite fun i =>
        isOpen_fut (continuous_const.sub (continuous_apply i))
    have h4 : IsOpen {a : Fin (n + 1) → V n | ∀ i j, i < j → Fut (a j - a i)} := by
      simp only [ofPred_forall]
      exact isOpen_iInter_of_finite fun i => isOpen_iInter_of_finite fun j =>
        isOpen_iInter_of_finite fun _ =>
          isOpen_fut ((continuous_apply j).sub (continuous_apply i))
    exact h1.inter (h2.inter (h3.inter h4))
  have hev : ∀ᶠ t in 𝓝[>] (0 : ℝ), ∀ i : Fin (n + 1),
      Fut (e0 - t • (anchor i : V n)) ∧ Fut (x - t • anchor i) := by
    refine eventually_all.2 fun i => ?_
    have h1 := (tendsto_smul_zero (anchor i : V n)).eventually
      ((isOpen_fut (continuous_const.sub continuous_id)).mem_nhds
        (show Fut ((e0 : V n) - id 0) by simpa using fut_e0))
    have h2 := (tendsto_smul_zero (anchor i : V n)).eventually
      ((isOpen_fut (continuous_const.sub continuous_id)).mem_nhds
        (show Fut (x - id 0) by simpa using hx))
    exact h1.and h2
  obtain ⟨t, ht, ht0⟩ := (hev.and self_mem_nhdsWithin).exists
  have ht0 : 0 < t := ht0
  let a : Fin (n + 1) → V n := fun i => t • anchor i
  have haO : a ∈ O := by
    refine ⟨?_, fun i => ⟨(anchor_fut i).smul ht0, (ht i).1⟩, fun i => (ht i).2, fun i j hij => ?_⟩
    · exact anchor_li.units_smul fun _ => Units.mk0 t ht0.ne'
    · have : a j - a i = t • (anchor j - anchor i) := (smul_sub _ _ _).symm
      rw [this]; exact (anchor_sub_fut hij).smul ht0
  have hcl : a ∈ closure (Set.pi univ fun _ : Fin (n + 1) => S) := by
    rw [closure_pi_set]; exact fun i _ => hd (haO.2.1 i)
  obtain ⟨b, hbO, hbS⟩ := mem_closure_iff.1 hcl O hO haO
  exact ⟨b, fun i => ⟨hbS i trivial, hbO.2.1 i⟩, hbO.1, hbO.2.2.1, hbO.2.2.2⟩

/-- **Local step.** A map that preserves the squares and the squares of the ordered timelike
differences agrees with one Lorentz map at all points of `S` after the anchors. -/
theorem local_lorentz {S : Set (V n)} (F : V n → V n)
    (h0 : ∀ a ∈ S, η (F a) (F a) = η a a)
    (h : ∀ a ∈ S, ∀ b ∈ S, Fut (b - a) → η (F b - F a) (F b - F a) = η (b - a) (b - a))
    (a : Fin (n + 1) → V n) (ha : ∀ i, a i ∈ S) (hli : LinearIndependent ℝ a)
    (hord : ∀ i j, i < j → Fut (a j - a i)) :
    ∃ A : V n →ₗ[ℝ] V n, IsLorentz A ∧ ∀ x ∈ S, (∀ i, Fut (x - a i)) → F x = A x := by
  have pol : ∀ a ∈ S, ∀ b ∈ S, Fut (b - a) → η (F b) (F a) = η b a := by
    intro a ha b hb hab
    have h1 := h a ha b hb hab
    simp only [map_sub, LinearMap.sub_apply, h0 a ha, h0 b hb, η_symm (F a) (F b),
      η_symm a b] at h1
    linarith
  let b : Module.Basis (Fin (n + 1)) ℝ (V n) :=
    basisOfLinearIndependentOfCardEqFinrank hli (by simp)
  have hb : ∀ i, b i = a i := fun i => by simp [b]
  let A : V n →ₗ[ℝ] V n := b.constr ℝ fun i => F (a i)
  have hA : ∀ i, A (a i) = F (a i) := fun i => by
    have := b.constr_basis ℝ (fun i => F (a i)) i
    rwa [hb] at this
  have hL : IsLorentz A := by
    have : (η : LinearMap.BilinForm ℝ (V n)).compl₁₂ A A = η := by
      refine b.ext fun i => b.ext fun j => ?_
      simp only [hb, LinearMap.compl₁₂_apply, hA]
      rcases lt_trichotomy i j with hij | rfl | hij
      · rw [η_symm, pol _ (ha i) _ (ha j) (hord i j hij), η_symm]
      · exact h0 _ (ha i)
      · exact pol _ (ha j) _ (ha i) (hord j i hij)
    intro x y
    exact LinearMap.congr_fun₂ this x y
  refine ⟨A, hL, fun x hx hxa => ?_⟩
  have key : (η (F x - A x)).comp A = 0 := by
    refine b.ext fun i => ?_
    simp only [hb, LinearMap.comp_apply, map_sub, LinearMap.sub_apply, LinearMap.zero_apply]
    rw [hL, hA, pol _ (ha i) _ hx (hxa i), sub_self]
  refine sub_eq_zero.1 (η_nondeg fun y => ?_)
  obtain ⟨z, rfl⟩ := hL.surjective y
  exact LinearMap.congr_fun key z

/-- **Rigidity theorem.** Let `S` be a dense subset of the open diamond between `0` and `e₀`. Let
`F` be any map on `S` that preserves the Lorentz length of each point of `S` (its separation from
`0`) and of each difference `b - a` that is future timelike. Then `F` is the restriction of one
linear Lorentz map. (Two linear maps that agree on `S` are equal: `eq_of_eqOn_dense`.) -/
theorem lorentz_of_dense {S : Set (V n)} (hSD : S ⊆ diamond n) (hd : diamond n ⊆ closure S)
    (F : V n → V n) (h0 : ∀ a ∈ S, len (F a) = len a)
    (h : ∀ a ∈ S, ∀ b ∈ S, Fut (b - a) → len (F b - F a) = len (b - a)) :
    ∃ A : V n →ₗ[ℝ] V n, IsLorentz A ∧ ∀ x ∈ S, F x = A x := by
  have h0' : ∀ a ∈ S, η (F a) (F a) = η a a := fun a ha =>
    sq_eq_of_sqrt_eq (hSD ha).1.2 (h0 a ha)
  have h' : ∀ a ∈ S, ∀ b ∈ S, Fut (b - a) → η (F b - F a) (F b - F a) = η (b - a) (b - a) :=
    fun a ha b hb hab => sq_eq_of_sqrt_eq hab.2 (h a ha b hb hab)
  obtain ⟨a, haS, hli, hxa, hord⟩ := exists_anchors hd (x := e0) fut_e0
  obtain ⟨A, hA, hAF⟩ := local_lorentz F h0' h' a (fun i => (haS i).1) hli hord
  refine ⟨A, hA, fun x hx => ?_⟩
  obtain ⟨a', haS', hli', hxa', hord'⟩ := exists_anchors hd (hSD hx).1
  obtain ⟨A', hA', hAF'⟩ := local_lorentz F h0' h' a' (fun i => (haS' i).1) hli' hord'
  -- both maps agree with `F` near `e₀`
  let W : Set (V n) := diamond n ∩ ({y | ∀ i, Fut (y - a i)} ∩ {y | ∀ i, Fut (y - a' i)})
  have hop : ∀ c : Fin (n + 1) → V n, IsOpen {y : V n | ∀ i, Fut (y - c i)} := fun c => by
    simp only [ofPred_forall]
    exact isOpen_iInter_of_finite fun i => isOpen_fut (continuous_id.sub continuous_const)
  have hW : IsOpen W := isOpen_diamond.inter ((hop a).inter (hop a'))
  have hWne : W.Nonempty := by
    have hc : Tendsto (fun t : ℝ => (1 - t) • (e0 : V n)) (𝓝[>] 0) (𝓝 e0) := by
      have : Continuous fun t : ℝ => (1 - t) • (e0 : V n) := by fun_prop
      simpa using (this.tendsto 0).mono_left nhdsWithin_le_nhds
    have h1 := hc.eventually (((hop a).inter (hop a')).mem_nhds
      ⟨hxa, fun i => (haS' i).2.2⟩)
    obtain ⟨t, ht, ht0, ht1⟩ := (h1.and (Ioo_mem_nhdsGT (zero_lt_one' ℝ))).exists
    exact ⟨_, smul_e0_mem (by linarith) (by linarith), ht⟩
  have hAA : ∀ y ∈ W, (A - A') y = 0 := by
    intro y hy
    have hcl : y ∈ closure (W ∩ S) := hW.inter_closure ⟨hy, hd hy.1⟩
    have hc : Continuous (A - A') := (A - A').continuous_of_finiteDimensional
    refine closure_minimal (t := {y | (A - A') y = 0}) ?_ (isClosed_eq hc continuous_const) hcl
    rintro z ⟨hz, hzS⟩
    simp [← hAF z hzS hz.2.1, ← hAF' z hzS hz.2.2]
  have : A - A' = 0 := by
    refine LinearMap.ker_eq_top.1 (Submodule.eq_top_of_nonempty_interior _ ?_)
    exact hWne.mono (interior_maximal (fun y hy => hAA y hy) hW)
  rw [hAF' x hx hxa', ← sub_eq_zero.1 this]

/-- The Lorentz map in `lorentz_of_dense` is unique. -/
theorem eq_of_eqOn_dense {S : Set (V n)} (hd : diamond n ⊆ closure S) (A A' : V n →ₗ[ℝ] V n)
    (h : ∀ x ∈ S, A x = A' x) : A = A' := by
  have hc : Continuous (A - A') := (A - A').continuous_of_finiteDimensional
  have h1 : diamond n ⊆ {y | (A - A') y = 0} := hd.trans
    (closure_minimal (fun z hz => by simp [h z hz]) (isClosed_eq hc continuous_const))
  refine sub_eq_zero.1 (LinearMap.ker_eq_top.1 (Submodule.eq_top_of_nonempty_interior _ ?_))
  exact Set.Nonempty.mono (interior_maximal h1 isOpen_diamond)
    ⟨_, smul_e0_mem (t := 1 / 2) (by norm_num) (by norm_num)⟩

/-- **Additive maps.** An additive map that preserves the length of every future timelike vector is
a linear Lorentz map. Continuity is not assumed. -/
theorem lorentz_of_additive (f : V n →+ V n) (h : ∀ v, Fut v → len (f v) = len v) :
    ∃ A : V n →ₗ[ℝ] V n, IsLorentz A ∧ ∀ v, f v = A v := by
  obtain ⟨A, hA, hfA⟩ := lorentz_of_dense (S := diamond n) subset_rfl subset_closure f
    (fun a ha => h a ha.1) (fun a _ b _ hab => by rw [← map_sub]; exact h _ hab)
  refine ⟨A, hA, fun v => ?_⟩
  let c : V n := (1 / 2 : ℝ) • e0
  have hc : c ∈ diamond n := smul_e0_mem (by norm_num) (by norm_num)
  have ht : Tendsto (fun N : ℕ => c + (1 / ((N : ℝ) + 1)) • v) atTop (𝓝 c) := by
    simpa using tendsto_const_nhds.add
      ((tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)).smul_const v)
  obtain ⟨N, hN⟩ := (ht.eventually (isOpen_diamond.mem_nhds hc)).exists
  have hv : v = (N + 1) • ((c + (1 / ((N : ℝ) + 1)) • v) - c) := by
    rw [add_sub_cancel_left, ← Nat.cast_smul_eq_nsmul ℝ, smul_smul]
    have : ((N : ℝ) + 1) ≠ 0 := by positivity
    push_cast
    rw [mul_one_div_cancel this, one_smul]
  rw [hv, map_nsmul, map_nsmul, map_sub, map_sub, hfA _ hN, hfA _ hc]

end Rigidity

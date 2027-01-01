import Horizon.Basic

/-!
# The observer argument

Source: `feedback/TRAPPED_COMPLETENESS.md`, Section 3.1 and Theorem 3.1, steps 1 to 4.
-/

open Set Filter Topology MeasureTheory
open scoped NNReal ENNReal

namespace Horizon

/-- The setting of [TC] 3.1. `Sph` is the sphere of directions with its round measure `σ`. -/
structure Observers (M Sph : Type*) [TopologicalSpace M] [MeasurableSpace Sph] (σ : Measure Sph)
    extends CausalSpace M where
  /-- Push-up property: `J` followed by `I` is `I`. -/
  I_of_J_I : ∀ {p q s}, J p q → I q s → I p s
  /-- A Cauchy surface is achronal. -/
  achronal : ∀ x ∈ Sig, ∀ z ∈ Sig, ¬ I x z
  /-- `Σ` is connected. -/
  Sig_conn : IsPreconnected Sig
  /-- Inverse advanced time `y`. -/
  y : M → ℝ
  /-- Retarded time `u`, used on `{y < y₀}`. -/
  u : M → ℝ
  /-- The far region is `{y < y₀}`. -/
  y₀ : ℝ
  y₀_pos : 0 < y₀
  y_pos : ∀ p ∈ toCausalSpace.D, 0 < y p
  y_cont : ContinuousOn y toCausalSpace.D
  /-- `y` does not increase along future causal curves. -/
  y_anti : ∀ {p q}, p ∈ toCausalSpace.D → J p q → y q ≤ y p
  /-- `u` is bounded below on `{a ≤ y < y₀}`. -/
  u_below : ∀ a > 0, ∃ B, ∀ p ∈ toCausalSpace.D, a ≤ y p → y p < y₀ → B ≤ u p
  /-- `obs ε x` is the future integral curve from `x ∈ Σ` of the timelike field that equals `T_ε = N + εX` on
  `{y ≤ y₀/2}`, in a parameter that runs over `[0, ∞)`. -/
  obs : ℝ → M → ℝ≥0 → M
  /-- `foot ε p` is the point where the integral curve through `p` meets `Σ`. For `ε = 0` the field is the null
  field `N` on `{y ≤ y₀/2}`. -/
  foot : ℝ → M → M
  obs_zero : ∀ ε ∈ Ioc (0 : ℝ) 1, ∀ x ∈ Sig, obs ε x 0 = x
  /-- The curves are timelike. -/
  obs_chron : ∀ ε ∈ Ioc (0 : ℝ) 1, ∀ x ∈ Sig, ∀ s t, s < t → I (obs ε x s) (obs ε x t)
  /-- Integral curves are continuous. -/
  obs_cont : ∀ ε ∈ Ioc (0 : ℝ) 1, ∀ x ∈ Sig, Continuous (obs ε x)
  /-- Continuous dependence of integral curves on the starting point. -/
  obs_cont_start : ∀ ε ∈ Ioc (0 : ℝ) 1, ∀ s, ContinuousOn (fun x => obs ε x s) Sig
  /-- An inextendible timelike curve meets the Cauchy surface `Σ` once. -/
  foot_obs : ∀ ε ∈ Ioc (0 : ℝ) 1, ∀ x ∈ Sig, ∀ s, foot ε (obs ε x s) = x
  foot_mem : ∀ ε ∈ Ioc (0 : ℝ) 1, ∀ p ∈ toCausalSpace.D, foot ε p ∈ Sig
  /-- The integral curves cover `J⁺(Σ)`. -/
  obs_foot : ∀ ε ∈ Ioc (0 : ℝ) 1, ∀ p ∈ toCausalSpace.D, ∃ s, obs ε (foot ε p) s = p
  /-- Continuous dependence on the point and on the parameter `ε`, up to the null field at `ε = 0`. -/
  foot_cont : ContinuousOn (fun x : ℝ × M => foot x.1 x.2) (Icc 0 1 ×ˢ toCausalSpace.D)
  /-- `C` is the ratio of the constants in `|X log y| ≤ C₁` and `Nu ≥ c`. -/
  C : ℝ
  C_nonneg : 0 ≤ C
  /-- Integral of the far-region inequalities `T_ε log y ≥ -εC₁` and `T_ε u ≥ c` along an integral curve. -/
  drift : ∀ ε ∈ Ioc (0 : ℝ) 1, ∀ x ∈ Sig, ∀ s t, s ≤ t → y (obs ε x s) ≤ y₀ / 2 →
    Real.log (y (obs ε x s)) - ε * C * (u (obs ε x t) - u (obs ε x s)) ≤ Real.log (y (obs ε x t))
  /-- The direction `Π p`. -/
  dir : M → Sph
  /-- `Π` is constant along the integral curves of `N`. -/
  dir_foot : ∀ p ∈ toCausalSpace.D, y p < y₀ / 2 → dir (foot 0 p) = dir p
  /-- `{y = a} ∩ Σ` is a sphere that `Π` maps onto the sphere of directions. -/
  dir_surj : ∀ a, 0 < a → a < y₀ / 2 → ∀ ω, ∃ x ∈ Sig, y x = a ∧ dir x = ω
  /-- The round sphere has nonzero area. -/
  σ_ne : σ univ ≠ 0
  /-- Area in the degenerate metric of `{y = a}`. -/
  area : ℝ → Set M → ℝ≥0∞
  c₀ : ℝ
  c₀_pos : 0 < c₀
  /-- The bound `g ≥ c₀ a⁻² Π*γ` on `{y = a}`, for areas. -/
  area_ge : ∀ a, 0 < a → a < y₀ / 2 → ∀ A ⊆ {p | p ∈ toCausalSpace.D ∧ y p = a},
    ENNReal.ofReal c₀ * σ (dir '' A) ≤ ENNReal.ofReal (a ^ 2) * area a A

namespace Observers

variable {M Sph : Type*} [TopologicalSpace M] [MeasurableSpace Sph] {σ : Measure Sph}
  (S : Observers M Sph σ)

/-- The hypotheses on `F` in [TC] 3.1: closed, nonempty, and a future set in `J⁺(Σ)`. -/
structure FutureSet (F : Set M) : Prop where
  closed : IsClosed F
  nonempty : F.Nonempty
  sub : F ⊆ S.D
  future : ∀ {p q}, p ∈ F → S.J p q → q ∈ F

/-- Condition (H1) for `y`: `H ∩ {y ≥ a}` is compact for every `a > 0`. -/
def H1 (F : Set M) : Prop := ∀ a > 0, IsCompact (frontier F ∩ {p | a ≤ S.y p})

/-- Condition (H2): `liminf a² Area(H ∩ {y = a}) = 0` as `a → 0`. -/
def H2 (F : Set M) : Prop :=
  liminf (fun a => ENNReal.ofReal (a ^ 2) * S.area a (frontier F ∩ {p | S.y p = a})) (𝓝[>] 0) = 0

/-- Finite last time in all directions: `u ≤ U` on `{y < y₀}`. -/
def LastTime (U : ℝ) : Prop := ∀ p ∈ S.D, S.y p < S.y₀ → S.u p ≤ U

variable {S}

lemma obs_mem {ε : ℝ} (hε : ε ∈ Ioc (0 : ℝ) 1) {x : M} (hx : x ∈ S.Sig) (s : ℝ≥0) :
    S.J x (S.obs ε x s) ∧ S.obs ε x s ∈ S.D := by
  have h : S.J x (S.obs ε x s) := by
    rcases eq_or_lt_of_le (zero_le : 0 ≤ s) with rfl | hs
    · rw [S.obs_zero ε hε x hx]; exact S.J_refl x
    · have := S.obs_chron ε hε x hx 0 s hs
      rw [S.obs_zero ε hε x hx] at this
      exact S.I_J this
  exact ⟨h, x, hx, h⟩

/-- Step 1 after the entrance into the far region. -/
lemma drift_bound {U B a ε : ℝ} (hU : S.LastTime U) (ha : 0 < a)
    (hB : ∀ p ∈ S.D, a ≤ S.y p → S.y p < S.y₀ → B ≤ S.u p) (hε : ε ∈ Ioc (0 : ℝ) 1) {x : M}
    (hx : x ∈ S.Sig) {s t : ℝ≥0} (hst : s ≤ t) (h1 : a ≤ S.y (S.obs ε x s))
    (h2 : S.y (S.obs ε x s) ≤ S.y₀ / 2) :
    a * Real.exp (-(ε * (S.C * |U - B|))) ≤ S.y (S.obs ε x t) := by
  have hy₀ := S.y₀_pos
  have hs := (obs_mem hε hx s).2
  have ht := (obs_mem hε hx t).2
  have hJ : S.J (S.obs ε x s) (S.obs ε x t) := by
    rcases eq_or_lt_of_le hst with rfl | h
    · exact S.J_refl _
    · exact S.I_J (S.obs_chron ε hε x hx s t h)
  have hut := hU _ ht (by linarith [S.y_anti hs hJ])
  have hus := hB _ hs h1 (by linarith)
  have hd := S.drift ε hε x hx s t hst h2
  have h3 : ε * S.C * (S.u (S.obs ε x t) - S.u (S.obs ε x s)) ≤ ε * (S.C * |U - B|) := by
    rw [mul_assoc]
    exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left
      ((by linarith : _ ≤ U - B).trans (le_abs_self _)) S.C_nonneg) hε.1.le
  have h4 := Real.log_le_log ha h1
  rw [← Real.exp_log (S.y_pos _ ht)]
  nth_rewrite 1 [← Real.exp_log ha]
  rw [← Real.exp_add]
  exact Real.exp_le_exp.2 (by linarith)

/-- **Step 1.** If `u ≤ U` on the far region, then `y` has a positive lower bound on all observers that start in
a compact part of `Σ`. -/
theorem step_one {U : ℝ} (hU : S.LastTime U) {ε : ℝ} (hε : ε ∈ Ioc (0 : ℝ) 1) {K : Set M}
    (hK : IsCompact K) (hKS : K ⊆ S.Sig) :
    ∃ m > 0, ∀ x ∈ K, ∀ t, m ≤ S.y (S.obs ε x t) := by
  have hy₀ := S.y₀_pos
  rcases K.eq_empty_or_nonempty with rfl | hne
  · exact ⟨1, one_pos, by simp⟩
  obtain ⟨x₀, hx₀, hmin⟩ := hK.exists_isMinOn hne
    (S.y_cont.mono (hKS.trans CausalSpace.Sig_subset_D))
  set b := min (S.y₀ / 2) (S.y x₀) with hb
  have hbpos : 0 < b := lt_min (by linarith) (S.y_pos _ (CausalSpace.Sig_subset_D (hKS hx₀)))
  obtain ⟨B, hB⟩ := S.u_below b hbpos
  have hexp : Real.exp (-(ε * (S.C * |U - B|))) ≤ 1 := Real.exp_le_one_iff.2
    (neg_nonpos.2 (mul_nonneg hε.1.le (mul_nonneg S.C_nonneg (abs_nonneg _))))
  refine ⟨b * Real.exp (-(ε * (S.C * |U - B|))), by positivity, fun x hx t => ?_⟩
  have hxS := hKS hx
  have h0 : S.obs ε x 0 = x := S.obs_zero ε hε x hxS
  have hbx : b ≤ S.y x := (min_le_right _ _).trans (hmin hx)
  rcases le_or_gt (S.y x) (S.y₀ / 2) with h | h
  · exact drift_bound hU hbpos hB hε hxS (zero_le : 0 ≤ t) (by rwa [h0]) (by rwa [h0])
  rcases le_or_gt (S.y₀ / 2) (S.y (S.obs ε x t)) with h' | h'
  · exact (mul_le_of_le_one_right hbpos.le hexp).trans ((min_le_left _ _).trans h')
  have hc : ContinuousOn (fun s => S.y (S.obs ε x s)) (Icc 0 t) :=
    S.y_cont.comp (S.obs_cont ε hε x hxS).continuousOn fun s _ => (obs_mem hε hxS s).2
  obtain ⟨s, hs, hse⟩ := intermediate_value_Icc' (zero_le : 0 ≤ t) hc
    (show S.y₀ / 2 ∈ Icc _ _ from ⟨h'.le, by rw [h0]; exact h.le⟩)
  exact drift_bound hU hbpos hB hε hxS hs.2 ((min_le_left _ _).trans hse.ge) hse.le

/-- The first point of an observer in `F` lies on the horizon. -/
lemma exists_first {F : Set M} (hF : S.FutureSet F) {ε : ℝ} (hε : ε ∈ Ioc (0 : ℝ) 1) {x : M}
    (hx : x ∈ S.Sig) (h : ∃ s, S.obs ε x s ∈ F) : ∃ s, S.obs ε x s ∈ frontier F := by
  have hcl : IsClosed {s | S.obs ε x s ∈ F} := hF.closed.preimage (S.obs_cont ε hε x hx)
  have hmem := hcl.csInf_mem h (OrderBot.bddBelow _)
  set s₀ := sInf {s | S.obs ε x s ∈ F}
  refine ⟨s₀, ?_⟩
  rw [hF.closed.frontier_eq]
  refine ⟨hmem, fun hint => ?_⟩
  rcases eq_or_lt_of_le (zero_le : 0 ≤ s₀) with h0 | h0
  · rw [← h0, S.obs_zero ε hε x hx] at hint
    obtain ⟨q, hq, hqx⟩ := mem_closure_iff.1 (S.mem_closure_past x) _ isOpen_interior hint
    obtain ⟨z, hz, hzq⟩ := hF.sub (interior_subset hq)
    exact S.achronal z hz x hx (S.I_of_J_I hzq hqx)
  · have h1 : ∀ᶠ s in 𝓝 s₀, S.obs ε x s ∈ interior F :=
      (S.obs_cont ε hε x hx).continuousAt.eventually (isOpen_interior.mem_nhds hint)
    obtain ⟨l, hl, hls⟩ := (mem_nhdsLE_iff_exists_Ioc_subset' h0).1 (mem_nhdsWithin_of_mem_nhds h1)
    obtain ⟨s, hs1, hs2⟩ := exists_between (show l < s₀ from hl)
    exact (notMem_of_lt_csInf hs2 (OrderBot.bddBelow _)) (show S.obs ε x s ∈ F from interior_subset (show S.obs ε x s ∈ interior F from hls ⟨hs1, hs2.le⟩))

/-- **Step 2.** If `u ≤ U` on the far region and (H1) holds, all observers enter `F`. -/
theorem all_enter [T2Space M] [LocallyCompactSpace M] {F : Set M} (hF : S.FutureSet F)
    (h1 : S.H1 F) {U : ℝ} (hU : S.LastTime U) {ε : ℝ} (hε : ε ∈ Ioc (0 : ℝ) 1) :
    ∀ x ∈ S.Sig, ∃ s, S.obs ε x s ∈ F := by
  have hopen : ∀ x ∈ S.Sig, (∃ s, S.obs ε x s ∈ F) →
      ∃ O, IsOpen O ∧ x ∈ O ∧ ∀ x' ∈ O ∩ S.Sig, ∃ s, S.obs ε x' s ∈ F := by
    rintro x hx ⟨s, hs⟩
    have h2 : S.obs ε x (s + 1) ∈ interior F := CausalSpace.chron_subset_interior hF.future hs
      (S.obs_chron ε hε x hx s (s + 1) (lt_add_one s))
    obtain ⟨O, hO, hxO, hsub⟩ := mem_nhdsWithin.1
      ((S.obs_cont_start ε hε (s + 1) x hx).eventually (isOpen_interior.mem_nhds h2))
    exact ⟨O, hO, hxO, fun x' hx' => ⟨s + 1, interior_subset (hsub hx')⟩⟩
  have hclosed : ∀ x ∈ S.Sig, (¬ ∃ s, S.obs ε x s ∈ F) →
      ∃ O, IsOpen O ∧ x ∈ O ∧ ∀ x' ∈ O ∩ S.Sig, ¬ ∃ s, S.obs ε x' s ∈ F := by
    intro x hx hn
    obtain ⟨N, hNc, hN⟩ := exists_compact_mem_nhds x
    obtain ⟨m, hm, hmy⟩ := step_one hU hε (hNc.inter_right S.Sig_closed) inter_subset_right
    have hsubD : frontier F ∩ {p | m ≤ S.y p} ⊆ S.D :=
      fun p hp => hF.sub (hF.closed.frontier_subset hp.1)
    have hfc : ContinuousOn (S.foot ε) S.D := S.foot_cont.comp
      (continuousOn_const.prodMk continuousOn_id) fun p hp => ⟨⟨hε.1.le, hε.2⟩, hp⟩
    have hT : IsClosed (S.foot ε '' (frontier F ∩ {p | m ≤ S.y p})) :=
      ((h1 m hm).image_of_continuousOn (hfc.mono hsubD)).isClosed
    refine ⟨interior N ∩ (S.foot ε '' (frontier F ∩ {p | m ≤ S.y p}))ᶜ,
      isOpen_interior.inter hT.isOpen_compl, ⟨mem_interior_iff_mem_nhds.2 hN, ?_⟩, ?_⟩
    · rintro ⟨p, hp, hpx⟩
      obtain ⟨s, hs⟩ := S.obs_foot ε hε p (hsubD hp)
      rw [hpx] at hs
      exact hn ⟨s, hs ▸ hF.closed.frontier_subset hp.1⟩
    · rintro x' ⟨⟨hN', hx'⟩, hS'⟩ hent
      obtain ⟨s, hs⟩ := exists_first hF hε hS' hent
      exact hx' ⟨_, ⟨hs, hmy x' ⟨interior_subset hN', hS'⟩ s⟩, S.foot_obs ε hε x' hS' s⟩
  by_contra hcon
  push Not at hcon
  obtain ⟨x₁, hx₁, hn₁⟩ := hcon
  obtain ⟨p, hp⟩ := hF.nonempty
  have hpD := hF.sub hp
  obtain ⟨s, hs⟩ := S.obs_foot ε hε p hpD
  set L := {x | ∃ s, S.obs ε x s ∈ F}
  obtain ⟨z, hz, ⟨O, ⟨-, hO⟩, hzO⟩, O', ⟨-, hO'⟩, hzO'⟩ := S.Sig_conn
    (⋃₀ {O | IsOpen O ∧ ∀ x' ∈ O ∩ S.Sig, x' ∈ L}) (⋃₀ {O | IsOpen O ∧ ∀ x' ∈ O ∩ S.Sig, x' ∉ L})
    (isOpen_sUnion fun _ h => h.1) (isOpen_sUnion fun _ h => h.1)
    (fun x hx => by
      by_cases h : x ∈ L
      · obtain ⟨O, a, b, c⟩ := hopen x hx h
        exact Or.inl ⟨O, ⟨a, c⟩, b⟩
      · obtain ⟨O, a, b, c⟩ := hclosed x hx h
        exact Or.inr ⟨O, ⟨a, c⟩, b⟩)
    (by
      have hfS := S.foot_mem ε hε p hpD
      obtain ⟨O, a, b, c⟩ := hopen _ hfS ⟨s, by rw [hs]; exact hp⟩
      exact ⟨_, hfS, O, ⟨a, c⟩, b⟩)
    (by
      obtain ⟨O, a, b, c⟩ := hclosed x₁ hx₁ (by rintro ⟨s, hs⟩; exact hn₁ s hs)
      exact ⟨_, hx₁, O, ⟨a, c⟩, b⟩)
  exact hO' z ⟨hzO', hz⟩ (hO z ⟨hzO, hz⟩)

/-- **Step 3.** Under the same hypotheses the incoming null curve from each `x ∈ Σ` with `y x = a < y₀/2` meets
`H ∩ {y = a}`. -/
theorem null_ray_meets [T2Space M] [LocallyCompactSpace M] {F : Set M} (hF : S.FutureSet F)
    (h1 : S.H1 F) {U : ℝ} (hU : S.LastTime U) {x : M} (hx : x ∈ S.Sig) (hxy : S.y x < S.y₀ / 2) :
    ∃ p ∈ frontier F, S.y p = S.y x ∧ S.foot 0 p = x := by
  have hxD : x ∈ S.D := CausalSpace.Sig_subset_D hx
  have ha := S.y_pos x hxD
  obtain ⟨B, hB⟩ := S.u_below _ ha
  set C' := S.C * |U - B|
  have hC' : 0 ≤ C' := mul_nonneg S.C_nonneg (abs_nonneg _)
  set Q := frontier F ∩ {p | S.y x * Real.exp (-C') ≤ S.y p}
  have hQ : IsCompact Q := h1 _ (by positivity)
  have hQD : Q ⊆ S.D := fun p hp => hF.sub (hF.closed.frontier_subset hp.1)
  have hIQ : IsCompact (Icc (0 : ℝ) 1 ×ˢ Q) := isCompact_Icc.prod hQ
  have hyc : ContinuousOn (fun q : ℝ × M => S.y q.2) (Icc (0 : ℝ) 1 ×ˢ Q) :=
    S.y_cont.comp continuousOn_snd fun q hq => hQD hq.2
  have hg : ContinuousOn (fun q : ℝ × M =>
      (S.foot q.1 q.2, S.y q.2 - S.y x * Real.exp (-(q.1 * C')), S.y q.2)) (Icc (0 : ℝ) 1 ×ˢ Q) :=
    (S.foot_cont.mono (prod_mono le_rfl hQD)).prodMk
      ((hyc.sub (by fun_prop)).prodMk hyc)
  have hG := hIQ.of_isClosed_subset (hg.preimage_isClosed_of_isClosed hIQ.isClosed
    (isClosed_singleton (x := x) |>.prod (isClosed_Ici (a := (0 : ℝ)) |>.prod
      (isClosed_Iic (a := S.y x))))) inter_subset_left
  have hP := (hG.image continuous_fst).isClosed
  have hsub : Ioc (0 : ℝ) 1 ⊆ Prod.fst '' ((Icc (0 : ℝ) 1 ×ˢ Q) ∩ (fun q : ℝ × M =>
      (S.foot q.1 q.2, S.y q.2 - S.y x * Real.exp (-(q.1 * C')), S.y q.2)) ⁻¹'
      ({x} ×ˢ (Ici (0 : ℝ) ×ˢ Iic (S.y x)))) := by
    intro ε hε
    obtain ⟨s, hs⟩ := exists_first hF hε hx (all_enter hF h1 hU hε x hx)
    have h0 := S.obs_zero ε hε x hx
    have hb := drift_bound hU ha hB hε hx (zero_le : 0 ≤ s) (by rw [h0]) (by rw [h0]; exact hxy.le)
    have hle : S.y x * Real.exp (-C') ≤ S.y x * Real.exp (-(ε * C')) :=
      mul_le_mul_of_nonneg_left (Real.exp_le_exp.2 (by nlinarith [hε.2])) ha.le
    exact ⟨(ε, S.obs ε x s), ⟨⟨⟨hε.1.le, hε.2⟩, hs, hle.trans hb⟩, S.foot_obs ε hε x hx s,
      sub_nonneg.2 hb, S.y_anti hxD (obs_mem hε hx s).1⟩, rfl⟩
  have h0 : (0 : ℝ) ∈ closure (Ioc (0 : ℝ) 1) := by
    rw [closure_Ioc zero_ne_one]; exact ⟨le_rfl, zero_le_one⟩
  obtain ⟨⟨ε, p⟩, ⟨⟨-, hp⟩, hf, hy1, hy2⟩, rfl⟩ := closure_minimal hsub hP h0
  refine ⟨p, hp.1, le_antisymm hy2 ?_, hf⟩
  simpa using hy1

/-- **Step 3, conclusion.** `Π` maps `H ∩ {y = a}` onto the sphere of directions. -/
theorem section_covers [T2Space M] [LocallyCompactSpace M] {F : Set M} (hF : S.FutureSet F)
    (h1 : S.H1 F) {U : ℝ} (hU : S.LastTime U) {a : ℝ} (ha : 0 < a) (ha' : a < S.y₀ / 2) :
    S.dir '' (frontier F ∩ {p | S.y p = a}) = univ := by
  refine eq_univ_of_forall fun ω => ?_
  obtain ⟨x, hx, rfl, rfl⟩ := S.dir_surj a ha ha' ω
  obtain ⟨p, hp, hpy, hpx⟩ := null_ray_meets hF h1 hU hx ha'
  refine ⟨p, ⟨hp, hpy⟩, ?_⟩
  rw [← S.dir_foot p (hF.sub (hF.closed.frontier_subset hp)) (hpy ▸ ha'), hpx]

/-- **[TC] Theorem 3.1.** If (H1) and (H2) hold for a nonempty closed future set `F`, then `u` is not bounded above
on the far region `{y < y₀}`. -/
theorem not_lastTime [T2Space M] [LocallyCompactSpace M] {F : Set M} (hF : S.FutureSet F)
    (h1 : S.H1 F) (h2 : S.H2 F) : ¬ ∃ U, S.LastTime U := by
  rintro ⟨U, hU⟩
  have hev : ∀ᶠ a in 𝓝[>] (0 : ℝ), ENNReal.ofReal S.c₀ * σ univ ≤
      ENNReal.ofReal (a ^ 2) * S.area a (frontier F ∩ {p | S.y p = a}) := by
    filter_upwards [Ioo_mem_nhdsGT (half_pos S.y₀_pos)] with a ha
    rw [← section_covers hF h1 hU ha.1 ha.2]
    exact S.area_ge a ha.1 ha.2 _ fun p hp => ⟨hF.sub (hF.closed.frontier_subset hp.1), hp.2⟩
  have := le_liminf_of_le (by isBoundedDefault) hev
  rw [H2] at h2
  rw [h2, nonpos_iff_eq_zero, mul_eq_zero] at this
  exact this.elim (fun h => absurd (ENNReal.ofReal_eq_zero.1 h) (not_le.2 S.c₀_pos)) S.σ_ne

end Observers

end Horizon

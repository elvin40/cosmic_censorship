import Flrw.PerturbedGowdy

/-! # The part of a chart above a big bang boundary point is contractible

`TimeRegion g R Ω τ`: `Ω` is an open part of the ball of radius `R` in a chart, with a time function `τ > 0`. The
only facts used are: timelike vectors have `dτ ≠ 0`, and a limit in the ball of points of `Ω` with `τ ≥ s > 0` is
in `Ω`. No coordinates of the spacetime are used, so this applies to quotients. `up` is the part in which the
time increases upward. Result: `up ∩ box` is contractible, so maps on it lift through coverings. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

variable {n : ℕ}

/-- See the text above. -/
structure TimeRegion (g : Met n) (R : ℝ) (Ω : Set (V n)) (τ : V n → ℝ) : Prop where
  isOpen : IsOpen Ω
  sub : Ω ⊆ Metric.ball 0 R
  smooth : ∀ X ∈ Ω, ContDiffAt ℝ 1 τ X
  near : ∀ X ∈ Metric.ball (0 : V n) R, Near g (1 / 2) X
  time_ne : ∀ X ∈ Ω, ∀ v, g X v v < 0 → fderiv ℝ τ X v ≠ 0
  closed : ∀ (x : ℕ → V n) (X : V n) (s : ℝ), 0 < s → (∀ k, x k ∈ Ω) → Tendsto x atTop (𝓝 X) →
    X ∈ Metric.ball (0 : V n) R → (∀ k, s ≤ τ (x k)) → X ∈ Ω
  pos : ∀ X ∈ Ω, 0 < τ X
  zero : (0 : V n) ∉ Ω

/-- A vector that is timelike for each metric that is `1/2`-close to the Minkowski metric. -/
def Strong (v : V n) : Prop := 0 < v 0 ∧ 3 * sdot v v < v 0 ^ 2

theorem Strong.timelike {g : Met n} {X v : V n} (hv : Strong v) (h : Near g (1 / 2) X) : g X v v < 0 := by
  have := (abs_le.1 (h v)).2
  rw [η_eq] at this; linarith [hv.2]

theorem Strong.smul_e0 {s : ℝ} (hs : 0 < s) : Strong (s • (e0 : V n)) := by
  refine ⟨by rw [smul_e0_zero]; exact hs, ?_⟩
  rw [sdot_e0, smul_e0_zero, mul_zero]; positivity

theorem strong_e0 : Strong (e0 : V n) := by simpa using Strong.smul_e0 (n := n) one_pos

theorem Strong.combo {v : V n} (hv : Strong v) {l : ℝ} (h0 : 0 ≤ l) (h1 : l ≤ 1) :
    Strong ((1 - l) • (e0 : V n) + l • v) := by
  have hv0 := hv.1
  have e1 : ((1 - l) • (e0 : V n) + l • v) 0 = (1 - l) + l * v 0 := by simp [e0]
  have e2 : sdot ((1 - l) • (e0 : V n) + l • v) ((1 - l) • (e0 : V n) + l • v) = l ^ 2 * sdot v v := by
    simp only [sdot, Finset.mul_sum]
    exact Finset.sum_congr rfl fun j _ => by simp [e0]; ring
  rw [Strong, e1, e2]
  have h2 : 0 ≤ l * v 0 := mul_nonneg h0 hv0.le
  have h3 : 0 < (1 - l) + l * v 0 := by
    rcases h1.eq_or_lt with h | h
    · rw [h]; linarith
    · linarith
  refine ⟨h3, ?_⟩
  rcases h0.eq_or_lt with h | h
  · rw [← h]; norm_num
  · have h4 : l ^ 2 * (3 * sdot v v) < l ^ 2 * v 0 ^ 2 := mul_lt_mul_of_pos_left hv.2 (by positivity)
    have h5 : 0 ≤ (1 - l) := by linarith
    nlinarith [mul_nonneg h5 h2]

namespace TimeRegion

variable {g : Met n} {R : ℝ} {Ω : Set (V n)} {τ : V n → ℝ} (H : TimeRegion g R Ω τ)
include H

omit H in
/-- The part of `Ω` in which the time increases upward. -/
def up (Ω : Set (V n)) (τ : V n → ℝ) : Set (V n) := {X | X ∈ Ω ∧ 0 < fderiv ℝ τ X e0}

/-- All strongly timelike vectors `v` have the same sign of `dτ(v)`. -/
theorem sign {X : V n} (hX : X ∈ Ω) {v : V n} (hv : Strong v) : 0 < fderiv ℝ τ X e0 ↔ 0 < fderiv ℝ τ X v := by
  set a := fderiv ℝ τ X e0 with ha
  set b := fderiv ℝ τ X v with hb
  have hn := H.near X (H.sub hX)
  have a0 : a ≠ 0 := H.time_ne X hX _ (strong_e0.timelike hn)
  have b0 : b ≠ 0 := H.time_ne X hX _ (hv.timelike hn)
  have key : a * b < 0 → False := fun h => by
    have hab : a - b ≠ 0 := fun h' => by
      have : a = b := by linarith
      rw [this] at h; nlinarith [sq_nonneg b]
    have hl : 0 ≤ a / (a - b) ∧ a / (a - b) ≤ 1 := by
      have e1 : a / (a - b) = a * (a - b) / (a - b) ^ 2 := by field_simp
      have h2 : 0 < (a - b) ^ 2 := by positivity
      constructor
      · rw [e1]; exact div_nonneg (by nlinarith [sq_nonneg a]) h2.le
      · rw [e1, div_le_one h2]; nlinarith [sq_nonneg b]
    refine H.time_ne X hX _ ((hv.combo hl.1 hl.2).timelike hn) ?_
    rw [map_add, map_smul, map_smul, ← ha, ← hb, smul_eq_mul, smul_eq_mul]
    field_simp; ring
  constructor <;> intro h <;> by_contra h' <;> refine key ?_
  · exact mul_neg_of_pos_of_neg h (lt_of_le_of_ne (not_lt.1 h') b0)
  · exact mul_neg_of_neg_of_pos (lt_of_le_of_ne (not_lt.1 h') a0) h

theorem continuousAt_d {X : V n} (hX : X ∈ Ω) (v : V n) : ContinuousAt (fun Y => fderiv ℝ τ Y v) X :=
  (((H.smooth X hX).fderiv_right (m := 0) (by norm_num)).continuousAt).clm_apply continuousAt_const

theorem isOpen_up : IsOpen (up Ω τ) := isOpen_iff_mem_nhds.2 fun X hX => by
  filter_upwards [H.isOpen.mem_nhds hX.1, (H.continuousAt_d hX.1 e0).eventually (lt_mem_nhds hX.2)] with Y a b
    using ⟨a, b⟩

/-- `up` is closed in the region `τ ≥ s`. -/
theorem up_closed {x : ℕ → V n} {X : V n} {s : ℝ} (hs : 0 < s) (hx : ∀ k, x k ∈ up Ω τ) (hl : Tendsto x atTop (𝓝 X))
    (hX : X ∈ Metric.ball (0 : V n) R) (ht : ∀ k, s ≤ τ (x k)) : X ∈ up Ω τ := by
  have h1 := H.closed x X s hs (fun k => (hx k).1) hl hX ht
  exact ⟨h1, lt_of_le_of_ne (ge_of_tendsto' ((H.continuousAt_d h1 e0).tendsto.comp hl) fun k => (hx k).2.le)
    (H.time_ne X h1 _ (strong_e0.timelike (H.near X hX))).symm⟩

/-- A strongly timelike segment that starts in `up` stays in `up`. -/
theorem push {X v : V n} (hX : X ∈ up Ω τ) (hv : Strong v) (hXv : X + v ∈ Metric.ball (0 : V n) R) : X + v ∈ up Ω τ := by
  have hc : Continuous fun s : ℝ => X + s • v := by fun_prop
  have hb : ∀ s ∈ Icc (0 : ℝ) 1, X + s • v ∈ Metric.ball (0 : V n) R := fun s hs => by
    have := (convex_ball (0 : V n) R).add_smul_sub_mem (H.sub hX.1) hXv hs
    rwa [add_sub_cancel_left] at this
  let Z : Set ℝ := {s | X + s • v ∈ up Ω τ ∧ τ X ≤ τ (X + s • v)}
  have h0 : (0 : ℝ) ∈ Z := by
    change X + (0 : ℝ) • v ∈ up Ω τ ∧ τ X ≤ τ (X + (0 : ℝ) • v)
    rw [zero_smul, add_zero]; exact ⟨hX, le_rfl⟩
  have hclosed : IsClosed (Z ∩ Icc 0 1) := by
    refine IsSeqClosed.isClosed fun u s hu hl => ?_
    have hs : s ∈ Icc (0 : ℝ) 1 := isClosed_Icc.mem_of_tendsto hl (.of_forall fun k => (hu k).2)
    have h1 := (hc.tendsto s).comp hl
    have h2 := H.up_closed (H.pos X hX.1) (fun k => (hu k).1.1) h1 (hb s hs) fun k => (hu k).1.2
    exact ⟨⟨h2, ge_of_tendsto' ((H.smooth _ h2.1).continuousAt.tendsto.comp h1) fun k => (hu k).1.2⟩, hs⟩
  have hopen : ∀ s ∈ Z ∩ Ico (0 : ℝ) 1, Z ∈ 𝓝[>] s := by
    rintro s ⟨⟨h1, h2⟩, hs⟩
    have hd : HasDerivAt (fun s : ℝ => τ (X + s • v)) (fderiv ℝ τ (X + s • v) v) s := by
      have h3 : HasDerivAt (fun s : ℝ => X + s • v) v s := by
        simpa using ((hasDerivAt_id s).smul_const v).const_add X
      exact ((H.smooth _ h1.1).differentiableAt (by norm_num)).hasFDerivAt.comp_hasDerivAt s h3
    have h4 := (H.sign h1.1 hv).1 h1.2
    have h5 : ∀ᶠ s' in 𝓝[>] s, 0 < slope (fun s : ℝ => τ (X + s • v)) s s' :=
      ((hasDerivAt_iff_tendsto_slope.1 hd).mono_left (nhdsWithin_mono _ fun _ h => ne_of_gt h)).eventually (lt_mem_nhds h4)
    filter_upwards [h5, self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds
      (hc.continuousAt.preimage_mem_nhds (H.isOpen_up.mem_nhds h1))] with s' a b c
    refine ⟨c, h2.trans ?_⟩
    rw [slope_def_field] at a
    have := (div_pos_iff_of_pos_right (sub_pos.2 (show s < s' from b))).1 a
    linarith
  have := hclosed.Icc_subset_of_forall_mem_nhdsWithin h0 hopen (right_mem_Icc.2 zero_le_one)
  have h1 : X + (1 : ℝ) • v ∈ up Ω τ := this.1
  rwa [one_smul] at h1

/-- Points above a boundary point `0` are in `up`. -/
theorem push_zero (hcl : (0 : V n) ∈ closure (up Ω τ)) {v : V n} (hv : Strong v) (hvR : v ∈ Metric.ball (0 : V n) R) :
    v ∈ up Ω τ := by
  obtain ⟨x, hx, hxl⟩ := mem_closure_iff_seq_limit.1 hcl
  have h1 : Tendsto (fun k => v - x k) atTop (𝓝 v) := by simpa using hxl.const_sub v
  have h2 := tendsto_pi_nhds.1 h1 0
  have h3 := (continuous_sdot.tendsto _).comp h1
  obtain ⟨k, h4, h5⟩ := (((h3.const_mul 3).eventually_lt (h2.pow 2) hv.2).and (h2.eventually (lt_mem_nhds hv.1))).exists
  have := H.push (hx k) ⟨h5, h4⟩ (by rwa [add_sub_cancel])
  rwa [add_sub_cancel] at this

/-- **`up ∩ box` is contractible**: move each point vertically to the height `19δ/10`, and then to the axis. -/
theorem contractible (hcl : (0 : V n) ∈ closure (up Ω τ)) {δ : ℝ} (hδ : 0 < δ) (hδR : 2 * δ < R) :
    ContractibleSpace ↥(up Ω τ ∩ box n δ) := by
  have hball : ∀ X ∈ box n δ, X ∈ Metric.ball (0 : V n) R := fun X hX =>
    mem_ball_zero_iff.2 ((cbox_norm hδ.le ⟨hX.1.le, hX.2.le⟩).trans_lt hδR)
  set h := 19 / 10 * δ with hh
  -- points at height at least `h`
  have top : ∀ X : V n, sdot X X < δ ^ 2 → h ≤ X 0 → X 0 < 2 * δ → X ∈ up Ω τ ∩ box n δ := fun X h1 h2 h3 => by
    have h4 : 0 < X 0 := lt_of_lt_of_le (by positivity) h2
    have hb : X ∈ box n δ := ⟨h1, by rwa [abs_of_pos h4]⟩
    exact ⟨H.push_zero hcl ⟨h4, by nlinarith⟩ (hball X hb), hb⟩
  let r₁ : ℝ × V n → V n := fun p => p.2 + (p.1 * (h - p.2 0)) • (e0 : V n)
  let r₂ : ℝ × V n → V n := fun p => h • (e0 : V n) + (1 - p.1) • (p.2 - p.2 0 • (e0 : V n))
  have c₁ : Continuous r₁ := by fun_prop
  have c₂ : Continuous r₂ := by fun_prop
  have m₁ : ∀ s ∈ Icc (0 : ℝ) 1, ∀ X ∈ up Ω τ ∩ box n δ, r₁ (s, X) ∈ up Ω τ ∩ box n δ := fun s hs X hX => by
    have e1 : r₁ (s, X) 0 = X 0 + s * (h - X 0) := up_zero _ _
    have e2 : sdot (r₁ (s, X)) (r₁ (s, X)) = sdot X X := up_sdot _ _
    have hX2 := abs_lt.1 hX.2.2
    rcases le_total h (X 0) with h1 | h1
    · exact top _ (by rw [e2]; exact hX.2.1) (by rw [e1]; nlinarith [hs.1, hs.2]) (by rw [e1]; nlinarith [hs.1, hs.2])
    · have hb : r₁ (s, X) ∈ box n δ := ⟨by rw [e2]; exact hX.2.1, by
        rw [e1, abs_lt]; constructor <;> nlinarith [hs.1, hs.2, hX2.1, hX2.2]⟩
      refine ⟨?_, hb⟩
      rcases (mul_nonneg hs.1 (sub_nonneg.2 h1)).eq_or_lt with h2 | h2
      · have : r₁ (s, X) = X := by change X + (s * (h - X 0)) • (e0 : V n) = X; rw [← h2, zero_smul, add_zero]
        rw [this]; exact hX.1
      · exact H.push hX.1 (Strong.smul_e0 h2) (hball _ hb)
  have m₂ : ∀ s ∈ Icc (0 : ℝ) 1, ∀ X ∈ up Ω τ ∩ box n δ, r₂ (s, X) ∈ up Ω τ ∩ box n δ := fun s hs X hX => by
    have e1 : r₂ (s, X) 0 = h := by simp [r₂, e0]
    have e2 : sdot (r₂ (s, X)) (r₂ (s, X)) = (1 - s) ^ 2 * sdot X X := by
      simp only [sdot, Finset.mul_sum]
      exact Finset.sum_congr rfl fun j _ => by simp [r₂, e0]; ring
    refine top _ ?_ e1.ge (by rw [e1]; linarith)
    rw [e2]
    have h1 : (1 - s) ^ 2 ≤ 1 := by nlinarith [hs.1, hs.2]
    exact (mul_le_of_le_one_left (sdot_self_nonneg X) h1).trans_lt hX.2.1
  have h0 : (0 : ℝ) ∈ Icc (0 : ℝ) 1 := by simp
  have h1 : (1 : ℝ) ∈ Icc (0 : ℝ) 1 := by simp
  have hP : h • (e0 : V n) ∈ up Ω τ ∩ box n δ :=
    top _ (by rw [sdot_e0]; positivity) (smul_e0_zero _).ge (by rw [smul_e0_zero]; linarith)
  let f₁ : C(↥(up Ω τ ∩ box n δ), ↥(up Ω τ ∩ box n δ)) :=
    ⟨fun X => ⟨r₁ (1, X), m₁ 1 h1 X X.2⟩, (c₁.comp (by fun_prop)).subtype_mk _⟩
  refine (contractible_iff_id_nullhomotopic _).2 ⟨⟨_, hP⟩, ?_⟩
  have H1 : (ContinuousMap.id ↥(up Ω τ ∩ box n δ)).Homotopic f₁ := ⟨{
    toFun := fun p => ⟨r₁ (p.1, p.2), m₁ _ p.1.2 _ p.2.2⟩
    continuous_toFun := (c₁.comp (by fun_prop)).subtype_mk _
    map_zero_left := fun X => Subtype.ext (by simp [r₁])
    map_one_left := fun X => Subtype.ext (by simp [f₁]) }⟩
  have H2 : f₁.Homotopic (ContinuousMap.const _ ⟨_, hP⟩) := ⟨{
    toFun := fun p => ⟨r₂ (p.1, p.2), m₂ _ p.1.2 _ p.2.2⟩
    continuous_toFun := (c₂.comp (by fun_prop)).subtype_mk _
    map_zero_left := fun X => Subtype.ext (by
      change h • (e0 : V n) + (1 - (0 : ℝ)) • ((X : V n) - (X : V n) 0 • (e0 : V n)) =
        (X : V n) + (1 * (h - (X : V n) 0)) • (e0 : V n)
      module)
    map_one_left := fun X => Subtype.ext (by simp [r₂]) }⟩
  exact H1.trans H2

/-- The time tends to `0` at the boundary point. -/
theorem time_lim : Tendsto τ (𝓝[Ω] 0) (𝓝 0) := by
  refine tendsto_order.2 ⟨fun a ha => ?_, fun a ha => ?_⟩
  · filter_upwards [self_mem_nhdsWithin] with X hX using ha.trans (H.pos X hX)
  · by_contra hcon
    have h1 : ∃ᶠ X in 𝓝[Ω] (0 : V n), a ≤ τ X :=
      (not_eventually.1 hcon).mono fun X h => not_lt.1 h
    have h2 := frequently_nhdsWithin_iff.1 h1
    obtain ⟨x, hx, hxl⟩ := mem_closure_iff_seq_limit.1
      (mem_closure_iff_frequently.2 h2 : (0 : V n) ∈ closure {X | a ≤ τ X ∧ X ∈ Ω})
    rcases le_or_gt R 0 with hR | hR
    · exact absurd (H.sub (hx 0).2) (by rw [Metric.ball_eq_empty.2 hR]; exact notMem_empty _)
    · exact H.zero (H.closed x 0 a ha (fun k => (hx k).2) hxl (Metric.mem_ball_self hR) fun k => (hx k).1)

end TimeRegion

end Flrw.Gen

import Flrw.GowdyNPRegion

/-! # Capture at a boundary point, with bounds on a region only

`PerturbedUnique.lean` and `PerturbedApex.lean` treat bounds on a cylinder `|x - x₀| < ρ`. At a true spike of a Gowdy metric the
light cones vary slowly only in the wedge `|θ - θ₀| < const · t`. Here the bounds hold on a set `S` that contains the points
over `x₀` (`Over`: at most one horizon radius from `x₀`), and the chart is a chart of an extension of a larger `(M,𝔥)`.
The metric `𝔥₁` of the bounds has the same timelike curves as `𝔥`.
ponytail: `bridge` and `end_unique` repeat the proofs of the cylinder case; derive the cylinder case from this file if these files are revised. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen.Reg

open KasnerOn (slide)

variable {n : ℕ} {M S : Set (V n)} {𝔥 𝔥₁ : Met n} {x₀ : Fin n → ℝ} {T : ℝ}

/-- `|xⱼ - x₀ⱼ|` is at most the horizon radius at this time. -/
def Over (K : KasnerOn S 𝔥₁) (x₀ : Fin n → ℝ) (z : V n) : Prop := ∀ j : Fin n, |z j.succ - x₀ j| ≤ K.rad j (z 0)

/-- `S` contains the points over `x₀` with time at most `T`. -/
structure Room (K : KasnerOn S 𝔥₁) (x₀ : Fin n → ℝ) (T : ℝ) (M : Set (V n)) (𝔥 : Met n) : Prop where
  pos : S ⊆ Flrw.pos n
  sub : S ⊆ M
  Mpos : M ⊆ Flrw.pos n
  fill : ∀ z : V n, 0 < z 0 → z 0 ≤ T → Over K x₀ z → z ∈ S
  le : ∀ z ∈ S, z 0 ≤ T
  small : ∀ z ∈ S, K.B * z 0 ^ K.e ≤ 1 / 2
  /-- `𝔥₁` and `𝔥` have the same timelike curves in `S`. -/
  cong : ∀ {γ : ℝ → V n} {x y : V n}, TL 𝔥₁ S γ x y ↔ TL 𝔥 S γ x y

theorem Room.over_slide {K : KasnerOn S 𝔥₁} (H₀ : Room K x₀ T M 𝔥) {x y z : V n} (hx : Over K x₀ x) (h0 : x 0 = y 0) (hy : z ∈ S)
    (hd : ∀ j : Fin n, |z j.succ - y j.succ| ≤ K.rad j (z 0) - K.rad j (y 0)) {θ : ℝ} (hθ0 : 0 ≤ θ) (hθ1 : θ < 1) :
    Over K x₀ (slide x y θ z) ∧ slide x y θ z ∈ S := by
  have h1 : Over K x₀ (slide x y θ z) := fun j => by
    have e : slide x y θ z j.succ - x₀ j = (x j.succ - x₀ j) + (1 - θ) * (z j.succ - y j.succ) := by
      simp only [slide, vc_succ]; ring
    have h2 : |(1 - θ) * (z j.succ - y j.succ)| ≤ |z j.succ - y j.succ| := by
      rw [abs_mul, abs_of_pos (by linarith)]; exact mul_le_of_le_one_left (abs_nonneg _) (by linarith)
    rw [e]
    have h3 := hx j
    have h4 := hd j
    rw [h0] at h3
    change _ ≤ K.rad j (z 0)
    linarith [abs_add_le (x j.succ - x₀ j) ((1 - θ) * (z j.succ - y j.succ))]
  exact ⟨h1, H₀.fill _ (H₀.pos hy) (H₀.le z hy) h1⟩

set_option maxHeartbeats 1000000 in
/-- **The family of curves.** `βX` runs from `A` to `P` in the chart. `βY` runs from `Y₀` to `Y₁`, and `Y₀` has the
same time as `A`. -/
theorem bridge {K : KasnerOn S 𝔥₁} (H₀ : Room K x₀ T M 𝔥) {F : OChart M 𝔥} {r : ℝ}
    (hr : Metric.closedBall (0 : V n) (10 * r) ⊆ F.U) {βX βY : ℝ → V n} {A P Y₀ Y₁ : V n}
    (hX : TL 𝔥₁ S βX A P) (tX : ∀ t ∈ Icc (0 : ℝ) 1, βX t 0 = A 0 + (P 0 - A 0) * t)
    (hY : TL 𝔥₁ S βY Y₀ Y₁) (tY : ∀ t ∈ Icc (0 : ℝ) 1, βY t 0 = Y₀ 0 + (Y₁ 0 - Y₀ 0) * t)
    (h0 : Y₀ 0 = A 0) (hlt : Y₁ 0 < P 0) (hA : Over K x₀ A) (hY₀ : Over K x₀ Y₀)
    (hXW : ∀ t ∈ Icc (0 : ℝ) 1, βX t ∈ F.ψ '' F.W) (hc : 4 * (K.B * Y₁ 0 ^ K.e) < 1) (hAr : ‖F.χ A‖ ≤ 2 * r)
    (hP : ∀ E : V n, (∀ i, |E i - P i| ≤ Fin.cases 0 (fun j => 2 * K.rad j (Y₁ 0) + 4 * (K.B * Y₁ 0 ^ K.e) * K.rad j (P 0)) i) →
      ‖F.χ E‖ ≤ 2 * r) :
    slide A Y₀ (K.off A Y₀) Y₁ ∈ F.ψ '' F.W ∧ ‖F.χ (slide A Y₀ (K.off A Y₀) Y₁)‖ ≤ 10 * r := by
  have hS := H₀.pos
  have hsm := H₀.small
  have hAS : A ∈ S := hX.src ▸ hX.mem 0 (by simp)
  have hY0S : Y₀ ∈ S := hY.src ▸ hY.mem 0 (by simp)
  have hA0 : 0 < A 0 := hS hAS
  have hAP : A 0 < P 0 := hX.time_lt
  have hAY : A 0 < Y₁ 0 := h0 ▸ hY.time_lt
  have hY10 : 0 < Y₁ 0 := hA0.trans hAY
  have hd : 0 < P 0 - A 0 := sub_pos.2 hAP
  have hB := K.B_nonneg
  -- two points over `x₀` with the same time
  have hoff : ∀ {x y : V n}, Over K x₀ x → Over K x₀ y → x 0 = y 0 → 0 < y 0 → y 0 ≤ Y₁ 0 →
      K.off x y ≤ 4 * (K.B * Y₁ 0 ^ K.e) := fun {x y} hx hy e hy0 hyY => by
    refine (K.off_le hy0 (D := 2) fun j => ?_).trans ?_
    · have h1 := hx j; have h2 := hy j
      rw [e] at h1
      have := abs_sub_le (x j.succ) (x₀ j) (y j.succ)
      rw [abs_sub_comm (x₀ j)] at this; linarith
    · have := mul_le_mul_of_nonneg_left (Real.rpow_le_rpow hy0.le hyY K.e_pos.le) hB
      linarith
  set θ₀ := K.off A Y₀ with hθ₀
  have hθ0 : 0 ≤ θ₀ := K.off_nonneg (hS hY0S)
  have hθ1 : θ₀ < 1 := (hoff hA hY₀ h0.symm (hS hY0S) (h0 ▸ hAY.le)).trans_lt hc
  -- the switching time in the parameter of `βX`
  let k := (Y₁ 0 - A 0) / (P 0 - A 0)
  have hk0 : 0 < k := div_pos (by linarith) hd
  have hk1 : k < 1 := (div_lt_one hd).2 (by linarith)
  have hku : ∀ u ∈ Icc (0 : ℝ) 1, k * u ∈ Ico (0 : ℝ) 1 := fun u hu =>
    ⟨mul_nonneg hk0.le hu.1, by nlinarith [hu.2]⟩
  have hktime : ∀ u ∈ Icc (0 : ℝ) 1, βX (k * u) 0 = βY u 0 := fun u hu => by
    rw [tX _ (Ico_subset_Icc_self (hku u hu)), tY u hu, h0]
    have : (P 0 - A 0) * k = Y₁ 0 - A 0 := mul_div_cancel₀ _ hd.ne'
    rw [← mul_assoc, this]
  have hYover : ∀ u ∈ Icc (0 : ℝ) 1, Over K x₀ (slide A Y₀ θ₀ (βY u)) ∧ slide A Y₀ θ₀ (βY u) ∈ S := fun u hu => by
    have := dx_sub K hS hY le_rfl hu.1 hu.2
    rw [hY.src] at this
    exact H₀.over_slide hA h0.symm (hY.mem u hu) this hθ0 hθ1
  have hXover : ∀ u ∈ Icc (0 : ℝ) 1, Over K x₀ (βX u) := fun u hu j => by
    have := dx_sub K hS hX le_rfl hu.1 hu.2 j
    rw [hX.src] at this
    have h2 := hA j
    linarith [abs_sub_le (βX u j.succ) (A j.succ) (x₀ j)]
  let Q : ℝ → V n := fun u => slide A Y₀ θ₀ (βY u)
  let θ : ℝ → ℝ := fun u => K.off (Q u) (βX (k * u))
  have hYle : ∀ u ∈ Icc (0 : ℝ) 1, βY u 0 ≤ Y₁ 0 := fun u hu => by
    rw [tY u hu, h0]; nlinarith [hu.2]
  have hθu : ∀ u ∈ Icc (0 : ℝ) 1, 0 ≤ θ u ∧ θ u ≤ 4 * (K.B * Y₁ 0 ^ K.e) := fun u hu => by
    have h1 := hku u hu
    have h2 := hS (hX.mem _ (Ico_subset_Icc_self h1))
    exact ⟨K.off_nonneg h2, hoff (hYover u hu).1 (hXover _ (Ico_subset_Icc_self h1)) (hktime u hu).symm h2
      ((hktime u hu).trans_le (hYle u hu))⟩
  have hw : ∀ u ∈ Icc (0 : ℝ) 1, ∀ s ∈ Icc (0 : ℝ) 1, k * u + (1 - k * u) * s ∈ Icc (k * u) 1 := fun u hu s hs => by
    have := hku u hu
    constructor <;> nlinarith [hs.1, hs.2, this.1, this.2]
  have hXu : ∀ u ∈ Icc (0 : ℝ) 1, ∀ w ∈ Icc (k * u) 1, slide (Q u) (βX (k * u)) (θ u) (βX w) ∈ S := fun u hu w hw => by
    have h1 := hku u hu
    exact (H₀.over_slide (hYover u hu).1 (hktime u hu).symm (hX.mem w ⟨h1.1.trans hw.1, hw.2⟩)
      (dx_sub K hS hX h1.1 hw.1 hw.2) (hθu u hu).1 ((hθu u hu).2.trans_lt hc)).2
  -- the family
  let m₁ : ℝ → ℝ := fun t => min (2 * t) 1
  let m₂ : ℝ → ℝ := fun t => max (2 * t - 1) 0
  have hm₁ : ∀ t ∈ Icc (0 : ℝ) 1, m₁ t ∈ Icc (0 : ℝ) 1 := fun t ht => ⟨le_min (by linarith [ht.1]) zero_le_one, min_le_right _ _⟩
  have hm₂ : ∀ t ∈ Icc (0 : ℝ) 1, m₂ t ∈ Icc (0 : ℝ) 1 := fun t ht => ⟨le_max_right _ _, max_le (by linarith [ht.2]) zero_le_one⟩
  let H : ℝ → ℝ → V n := fun u t => slide A Y₀ θ₀ (βY (u * m₁ t)) +
    vc (βX (k * u + (1 - k * u) * m₂ t) 0 - βX (k * u) 0) fun j =>
      (1 - θ u) * (βX (k * u + (1 - k * u) * m₂ t) j.succ - βX (k * u) j.succ)
  have hum : ∀ u ∈ Icc (0 : ℝ) 1, ∀ t ∈ Icc (0 : ℝ) 1, u * m₁ t ∈ Icc (0 : ℝ) 1 := fun u hu t ht =>
    ⟨mul_nonneg hu.1 (hm₁ t ht).1, mul_le_one_unit hu.2 (hm₁ t ht).1 (hm₁ t ht).2⟩
  have H1 : ∀ u t : ℝ, t ≤ 1 / 2 → H u t = slide A Y₀ θ₀ (βY (u * (2 * t))) := fun u t ht => by
    have e1 : m₁ t = 2 * t := min_eq_left (by linarith)
    have e2 : m₂ t = 0 := max_eq_right (by linarith)
    simp only [H]; rw [e1, e2, mul_zero, add_zero]
    funext i; refine Fin.cases ?_ (fun j => ?_) i <;> simp
  have H2 : ∀ u ∈ Icc (0 : ℝ) 1, ∀ t : ℝ, 1 / 2 ≤ t →
      H u t = slide (Q u) (βX (k * u)) (θ u) (βX (k * u + (1 - k * u) * (2 * t - 1))) := fun u hu t ht => by
    have e1 : m₁ t = 1 := min_eq_right (by linarith)
    have e2 : m₂ t = 2 * t - 1 := max_eq_left (by linarith)
    simp only [H]; rw [e1, e2, mul_one]
    funext i; refine Fin.cases ?_ (fun j => ?_) i
    · have := hktime u hu
      simp only [Pi.add_apply, slide, vc_zero]; linarith
    · simp only [Pi.add_apply, slide, vc_succ, Q]
  have HS : ∀ u ∈ Icc (0 : ℝ) 1, ∀ t ∈ Icc (0 : ℝ) 1, H u t ∈ S := fun u hu t ht => by
    rcases le_total t (1 / 2) with h1 | h1
    · rw [H1 u t h1]
      exact (hYover _ ⟨mul_nonneg hu.1 (by linarith [ht.1]), mul_le_one_unit hu.2 (by linarith [ht.1]) (by linarith)⟩).2
    · rw [H2 u hu t h1]
      exact hXu u hu _ (hw u hu _ ⟨by linarith, by linarith [ht.2]⟩)
  have Hc : ContinuousOn (fun q : ℝ × ℝ => H q.1 q.2) (Icc 0 1 ×ˢ Icc 0 1) := by
    have c1 : ContinuousOn (fun q : ℝ × ℝ => βY (q.1 * m₁ q.2)) (Icc 0 1 ×ˢ Icc 0 1) :=
      hY.cont.comp (by fun_prop) fun q hq => hum _ hq.1 _ hq.2
    have c2 : ContinuousOn (fun q : ℝ × ℝ => βY q.1) (Icc 0 1 ×ˢ Icc 0 1) :=
      hY.cont.comp (by fun_prop) fun q hq => hq.1
    have c3 : ContinuousOn (fun q : ℝ × ℝ => βX (k * q.1)) (Icc 0 1 ×ˢ Icc 0 1) :=
      hX.cont.comp (by fun_prop) fun q hq => Ico_subset_Icc_self (hku _ hq.1)
    have c4 : ContinuousOn (fun q : ℝ × ℝ => βX (k * q.1 + (1 - k * q.1) * m₂ q.2)) (Icc 0 1 ×ˢ Icc 0 1) :=
      hX.cont.comp (by fun_prop) fun q hq =>
        Icc_subset_Icc_left (hku _ hq.1).1 (hw _ hq.1 _ (hm₂ _ hq.2))
    have c1 := continuousOn_pi.1 c1
    have c2 := continuousOn_pi.1 c2
    have c3 := continuousOn_pi.1 c3
    have c4 := continuousOn_pi.1 c4
    have cθ : ContinuousOn (fun q : ℝ × ℝ => θ q.1) (Icc 0 1 ×ˢ Icc 0 1) := by
      have c5 : ContinuousOn (fun q : ℝ × ℝ => ∑ j : Fin n, βX (k * q.1) 0 ^ (K.a j + K.e - 1) *
          |Q q.1 j.succ - βX (k * q.1) j.succ|) (Icc 0 1 ×ˢ Icc 0 1) := by
        refine continuousOn_finsetSum _ fun j _ => ?_
        refine ((c3 0).rpow_const fun q hq => Or.inl ?_).mul
          ((continuousOn_const.add (continuousOn_const.mul ((c2 j.succ).sub continuousOn_const))).sub (c3 j.succ)).abs
        exact (hS (hX.mem _ (Ico_subset_Icc_self (hku _ hq.1)))).ne'
      exact continuousOn_const.mul (continuousOn_const.mul c5)
    refine continuousOn_pi.2 fun i => ?_
    refine Fin.cases ?_ (fun j => ?_) i
    · exact (c1 0).add ((c4 0).sub (c3 0))
    · exact (continuousOn_const.add (continuousOn_const.mul ((c1 j.succ).sub continuousOn_const))).add
        ((continuousOn_const.sub cθ).mul ((c4 j.succ).sub (c3 j.succ)))
  have H0 : ∀ t ∈ Icc (0 : ℝ) 1, ∃ s ∈ Icc (0 : ℝ) 1, H 0 t = βX s := fun t ht => by
    have eA : slide A Y₀ θ₀ Y₀ = A := by
      funext i; refine Fin.cases ?_ (fun j => ?_) i <;> simp [slide, h0]
    rcases le_total t (1 / 2) with h1 | h1
    · refine ⟨0, by simp, ?_⟩
      rw [H1 0 t h1, zero_mul, hY.src, hX.src, eA]
    · refine ⟨2 * t - 1, ⟨by linarith, by linarith [ht.2]⟩, ?_⟩
      have e1 : Q 0 = A := by simp only [Q]; rw [hY.src, eA]
      have e2 : θ 0 = 0 := by simp only [θ]; rw [e1, mul_zero, hX.src]; simp [KasnerOn.off]
      rw [H2 0 (by simp) t h1, e1, e2, mul_zero, hX.src]
      funext i; refine Fin.cases ?_ (fun j => ?_) i <;> simp [slide]
  -- each curve of the family is timelike from `A` to a point near `P`
  have Hb : ∀ u ∈ Icc (0 : ℝ) 1, (∀ t ∈ Icc (0 : ℝ) 1, H u t ∈ F.ψ '' F.W) →
      ∀ t ∈ Icc (0 : ℝ) 1, ‖F.χ (H u t) - 0‖ ≤ 10 * r := by
    intro u hu hin t ht
    obtain ⟨β, E, hβ, hE, hsub, hsup⟩ : ∃ β E, TL 𝔥₁ S β A E ∧ ‖F.χ E‖ ≤ 2 * r ∧
        (∀ t ∈ Icc (0 : ℝ) 1, ∃ s ∈ Icc (0 : ℝ) 1, H u t = β s) ∧ ∀ t ∈ Icc (0 : ℝ) 1, β t ∈ F.ψ '' F.W := by
      rcases hu.1.eq_or_lt with h1 | h1
      · refine ⟨βX, P, hX, hP P fun i => ?_, by rw [← h1]; exact H0, hXW⟩
        rw [sub_self, abs_zero]
        refine Fin.cases le_rfl (fun j => ?_) i
        have a1 := K.rad_nonneg j hY10.le
        have a2 := K.rad_nonneg j (hA0.trans hAP).le
        have a3 := mul_nonneg hB (Real.rpow_nonneg hY10.le K.e)
        change 0 ≤ 2 * K.rad j (Y₁ 0) + 4 * (K.B * Y₁ 0 ^ K.e) * K.rad j (P 0)
        positivity
      · have hku1 := hku u hu
        have t1 := hY.sub le_rfl h1 hu.2
        rw [hY.src] at t1
        have t1' := K.follow hS t1 h0.symm hθ₀.ge hθ1 hsm fun t ht => by
          refine (hYover _ ?_).2
          rw [sub_zero, zero_add]
          exact ⟨mul_nonneg hu.1 ht.1, mul_le_one_unit hu.2 ht.1 ht.2⟩
        have t2 := hX.sub hku1.1 hku1.2 le_rfl
        rw [hX.tgt] at t2
        have t2' := K.follow (x := Q u) (θ := θ u) hS t2 (hktime u hu).symm le_rfl ((hθu u hu).2.trans_lt hc) hsm
          fun t ht => hXu u hu _ (hw u hu t ht)
        obtain ⟨β, hβ, e1, e2⟩ := t1'.trans_eq t2'
        have eβ : ∀ t ∈ Icc (0 : ℝ) 1, β t = H u t := fun t _ => by
          rcases le_total t (1 / 2) with h2 | h2
          · rw [e1 t h2, H1 u t h2]; simp only [Function.comp]; congr 2; ring
          · rw [e2 t h2, H2 u hu t h2]; simp only [Function.comp]; congr 2; ring
        refine ⟨β, _, hβ, hP _ fun i => ?_, fun t ht => ⟨t, ht, (eβ t ht).symm⟩, fun t ht => by
          rw [eβ t ht]; exact hin t ht⟩
        refine Fin.cases (by simp [slide]) (fun j => ?_) i
        change _ ≤ 2 * K.rad j (Y₁ 0) + 4 * (K.B * Y₁ 0 ^ K.e) * K.rad j (P 0)
        have hku2 := Ico_subset_Icc_self hku1
        have b1 := (hYover u hu).1 j
        have b2 := hXover _ hku2 j
        have b3 := dx_sub K hS hX hku1.1 hku1.2.le le_rfl j
        rw [hX.tgt] at b3
        have b4 := K.rad_nonneg j (le_of_lt (hS (hX.mem _ hku2)))
        have b5 := K.rad_mono j (le_of_lt (hS (hX.mem _ hku2))) ((hktime u hu).trans_le (hYle u hu))
        change |Q u j.succ - x₀ j| ≤ K.rad j (βY u 0) at b1
        rw [← hktime u hu] at b1
        have e : slide (Q u) (βX (k * u)) (θ u) P j.succ - P j.succ = (Q u j.succ - x₀ j) - (βX (k * u) j.succ - x₀ j) -
            θ u * (P j.succ - βX (k * u) j.succ) := by simp only [slide, vc_succ]; ring
        have b6 : |θ u * (P j.succ - βX (k * u) j.succ)| ≤ 4 * (K.B * Y₁ 0 ^ K.e) * K.rad j (P 0) := by
          rw [abs_mul, abs_of_nonneg (hθu u hu).1]
          exact mul_le_mul (hθu u hu).2 (by linarith) (abs_nonneg _) ((hθu u hu).1.trans (hθu u hu).2)
        rw [e]
        have b7 := abs_sub (Q u j.succ - x₀ j - (βX (k * u) j.succ - x₀ j)) (θ u * (P j.succ - βX (k * u) j.succ))
        have b8 := abs_sub (Q u j.succ - x₀ j) (βX (k * u) j.succ - x₀ j)
        linarith
    obtain ⟨s, hs, e⟩ := hsub t ht
    have p1 := (OChart.pull ((H₀.cong.1 hβ).mono fun t ht => H₀.sub (hβ.mem t ht)) hsup).1
    rw [e]
    exact OChart.curve_small (c := 0) (by rw [sub_zero]; exact hAr) (by rw [sub_zero]; exact hE)
      (p1.mono fun t ht => F.W_sub (p1.mem t ht)) hs
  have hall := OChart.confine hr Hc (fun u hu t ht => H₀.sub (HS u hu t ht)) (fun t ht => by obtain ⟨s, hs, e⟩ := H0 t ht; rw [e]; exact hXW s hs) Hb
  have e1 : H 1 (1 / 2) = slide A Y₀ θ₀ Y₁ := by
    rw [H1 1 _ le_rfl, ← hY.tgt]; congr 2; norm_num
  have h1 : (1 / 2 : ℝ) ∈ Icc (0 : ℝ) 1 := by constructor <;> norm_num
  have h2 : (1 : ℝ) ∈ Icc (0 : ℝ) 1 := by simp
  rw [← e1]
  exact ⟨hall 1 h2 _ h1, by simpa using Hb 1 h2 (hall 1 h2) _ h1⟩

end Flrw.Gen.Reg

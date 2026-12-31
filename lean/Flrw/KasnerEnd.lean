import Flrw.KasnerPast

/-! # `-dt² + Σ t^{2pᵢ} dxᵢ²`, `0 < pᵢ < 1`, `n ≥ 2`, has no continuous extension

(H-b) for the anisotropic metrics. A past end is rescaled to the time interval `(0,1]`. If the momenta of
the end points stay bounded, a fixed open set of the metric itself is in the rescaled diamonds. If they
are unbounded, the rescaled diamonds contain the configurations of `Flrw/KasnerNull.lean` near a null
direction. In both cases four points have no isometric image in Minkowski space (`null_config`). -/

open Set Filter Topology Rigidity MeasureTheory

namespace Flrw.Gen

variable {n : ℕ} {p : Fin n → ℝ}

theorem bt_smul (ω : Fin n → ℝ) (t₀ t c : ℝ) (y : Fin n → ℝ) : bt p ω t₀ (c • y) t = c • bt p ω t₀ y t :=
  Matrix.mulVec_smul _ _ _

theorem qt_smul (ω : Fin n → ℝ) (t₀ t c : ℝ) (y : Fin n → ℝ) :
    qt p ω t₀ (c • y) t = c ^ 2 * qt p ω t₀ y t := by
  simp only [qt, bt_smul, Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => by ring

theorem geo_add (k : Fin n → ℝ) {t₀ t t' : ℝ} (h0 : 0 < t₀) (ht : 0 < t) (ht' : 0 < t') (x : Fin n → ℝ) :
    (vc t' fun i => (x i + ∫ s in t₀..t, vel p k s i) + ∫ s in t..t', vel p k s i) = geo p k t₀ x t' := by
  have ii : ∀ i {a b : ℝ}, 0 < a → 0 < b → IntervalIntegrable (fun s => vel p k s i) volume a b :=
    fun i {a b} ha hb => ((vel_continuousOn p k i).mono fun s (hs : s ∈ uIcc a b) =>
      (lt_min ha hb).trans_le hs.1).intervalIntegrable
  rw [geo]; congr 1; funext i
  rw [add_assoc, intervalIntegral.integral_add_adjacent_intervals (ii i h0 ht) (ii i ht ht')]

/-- **Four points that are not flat.** One point near a geodesic with momentum `κω`, `κ → ∞`, and three
points on it. The separations, multiplied by `κ`, have a limit without isometric image in Minkowski space.
Also the separations themselves have no such image for arbitrarily large `κ`. -/
theorem null_config (hp0 : ∀ i, 0 < p i) (hp : ∀ i, p i < 1) {ι : Type*} {l : Filter ι} [l.NeBot]
    {κ : ι → ℝ} (hκ : Tendsto κ l atTop) {ω : ι → Fin n → ℝ} {ω₀ : Fin n → ℝ}
    (hω : ∀ i, Tendsto (fun j => ω j i) l (𝓝 (ω₀ i))) (hω₀ : ω₀ ≠ 0) (x : ι → Fin n → ℝ)
    {y₀ : Fin n → ℝ} (hy₀ : y₀ ≠ 0) (hωy : ∑ i, ω₀ i * y₀ i = 0) {s' t₀ a c : ℝ} (hs' : 0 < s')
    (hst : s' < t₀) (hta : t₀ < a) (hac : a < c) :
    ∃ (G : ι → Fin 4 → V n) (z : ι → Fin n → ℝ) (tt : Fin 4 → ℝ) (δ : Fin 4 → Fin 4 → ℝ),
      (∀ i, Tendsto (fun j => z j i) l (𝓝 0)) ∧ (∀ j, G j 0 = vc t₀ fun i => x j i - z j i) ∧
      (∀ m, m ≠ 0 → tt m ∈ Ioo a c ∧ ∀ j, G j m = geo p (fun i => κ j * ω j i) t₀ (x j) (tt m)) ∧
      (∀ᶠ j in l, ∀ m, Chr p (geo p (fun i => κ j * ω j i) t₀ (x j) s') (G j m) ∧
        Chr p (G j m) (geo p (fun i => κ j * ω j i) t₀ (x j) c)) ∧
      (∀ m m', Tendsto (fun j => κ j * tsep (kas p) (pos n) (G j m) (G j m')) l (𝓝 (δ m m'))) ∧
      (¬ ∃ (g : Fin 4 → V n) (μ : ℝ), 0 < μ ∧ ∀ m m', d0 (g m) (g m') = μ * δ m m') ∧
      ¬ ∀ᶠ j in l, ∃ (g : Fin 4 → V n) (μ : ℝ), 0 < μ ∧
        ∀ m m', d0 (g m) (g m') = μ * tsep (kas p) (pos n) (G j m) (G j m') := by
  have h0 : 0 < t₀ := hs'.trans hst
  have ha0 := h0.trans hta
  -- the size of the transverse displacement
  obtain ⟨e, ⟨h1, h2⟩, he⟩ : ∃ e : ℝ, (e ^ 2 * qt p ω₀ t₀ y₀ a < aff p ω₀ t₀ a ∧
      e ^ 2 * qt p ω₀ s' (-y₀) t₀ < aff p ω₀ s' t₀) ∧ 0 < e := by
    have key : ∀ (Q A : ℝ), 0 < A → ∀ᶠ e : ℝ in 𝓝[>] 0, e ^ 2 * Q < A := fun Q A hA => by
      have : Continuous fun e : ℝ => e ^ 2 * Q := by fun_prop
      exact ((this.tendsto 0).mono_left nhdsWithin_le_nhds).eventually (gt_mem_nhds (by simpa using hA))
    exact (((key _ _ (aff_pos hω₀ h0 hta)).and (key _ _ (aff_pos hω₀ hs' hst))).and self_mem_nhdsWithin).exists
  rw [← qt_smul] at h1 h2
  set y₁ := e • y₀ with hy₁
  have hy₁0 : y₁ ≠ 0 := smul_ne_zero he.ne' hy₀
  have hωy₁ : ∑ i, ω₀ i * y₁ i = 0 := by
    have : ∑ i, ω₀ i * y₁ i = e * ∑ i, ω₀ i * y₀ i := by
      rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun i _ => by simp only [hy₁, Pi.smul_apply, smul_eq_mul]; ring
    rw [this, hωy, mul_zero]
  have hωy₁' : ∑ i, ω₀ i * (-y₁) i = 0 := by simp only [Pi.neg_apply, mul_neg, Finset.sum_neg_distrib, hωy₁, neg_zero]
  rw [smul_neg, ← hy₁] at h2
  obtain ⟨t₁, t₂, t₃, b1, b2, b3, b4, hne⟩ := plane_wave_not_flat (p := p) hω₀ h0 hωy₁ hp0 hp hy₁0 hta hac
  let A : ℝ → ℝ := aff p ω₀ t₀
  let q : ℝ → ℝ := qt p ω₀ t₀ y₁
  let D : ℝ → ℝ := fun t => √(A t * (A t - q t))
  have hAm : ∀ t t', t₀ ≤ t → t ≤ t' → A t' = A t + aff p ω₀ t t' := fun t t' h h' => aff_sub hω₀ h0 h h'
  have hAp : ∀ t, a < t → 0 < A t ∧ 0 < A t - q t := fun t ht => by
    have h3 := hAm a t hta.le ht.le
    have h4 : 0 < aff p ω₀ a t := aff_pos hω₀ ha0 ht
    have h5 : q t ≤ q a := qt_anti hω₀ h0 hωy₁ hta ht.le
    exact ⟨aff_pos hω₀ h0 (hta.trans ht), by linarith [show q a < A a from h1]⟩
  have hD : ∀ t, a < t → 0 < D t ∧ D t ^ 2 = A t * (A t - q t) := fun t ht => by
    have := mul_pos (hAp t ht).1 (hAp t ht).2
    exact ⟨Real.sqrt_pos.2 this, Real.sq_sqrt this.le⟩
  -- transverse displacements orthogonal to `ω j`
  let y : ι → Fin n → ℝ := fun j i => y₁ i - (∑ i, ω j i * y₁ i) / (∑ i, ω j i * ω j i) * ω j i
  have hωω : Tendsto (fun j => ∑ i, ω j i * ω j i) l (𝓝 (∑ i, ω₀ i * ω₀ i)) :=
    tendsto_finsetSum _ fun i _ => (hω i).mul (hω i)
  have hyl : ∀ i, Tendsto (fun j => y j i) l (𝓝 (y₁ i)) := fun i => by
    have h3 : Tendsto (fun j => ∑ i, ω j i * y₁ i) l (𝓝 0) := by
      rw [← hωy₁]; exact tendsto_finsetSum _ fun i _ => (hω i).mul_const _
    have := ((tdiv h3 hωω (dot_self_pos hω₀).ne').mul (hω i)).const_sub (y₁ i)
    simpa using this
  have hyo : ∀ᶠ j in l, ∑ i, ω j i * y j i = 0 := by
    filter_upwards [hωω.eventually (lt_mem_nhds (dot_self_pos hω₀))] with j hj
    have : ∑ i, ω j i * y j i = ∑ i, ω j i * y₁ i -
        (∑ i, ω j i * y₁ i) / (∑ i, ω j i * ω j i) * ∑ i, ω j i * ω j i := by
      rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl fun i _ => by simp only [y]; ring
    rw [this, div_mul_cancel₀ _ hj.ne', sub_self]
  let k : ι → Fin n → ℝ := fun j i => κ j * ω j i
  let z : ι → Fin n → ℝ := fun j i => y j i / κ j
  -- limits along the geodesic
  have L1 : ∀ t t', a < t → t < t' → Tendsto (fun j => κ j * tsep (kas p) (pos n) (geo p (k j) t₀ (x j) t)
      (geo p (k j) t₀ (x j) t')) l (𝓝 (A t' - A t)) := fun t t' h h' => by
    have t0 := ha0.trans h
    have := (null_limit (p := p) hp hκ hω hω₀ (y := fun _ => 0) (y₀ := 0) (b := 0)
      (fun i => tendsto_const_nhds) (.of_forall fun j => by simp) t0 h' (fun i => by simp [trv_eq])
      (by simpa using aff_pos hω₀ t0 h') fun j i => x j i + ∫ s in t₀..t, vel p (k j) s i).2
    have e1 : A t' - A t = √(aff p ω₀ t t' * (aff p ω₀ t t' - ∑ i, (0 : Fin n → ℝ) i * (0 : Fin n → ℝ) i)) := by
      simp only [Pi.zero_apply, mul_zero, Finset.sum_const_zero, sub_zero]
      rw [Real.sqrt_mul_self (aff_pos hω₀ t0 h').le, hAm t t' (hta.trans h).le h'.le]; ring
    rw [e1]
    refine this.congr fun j => ?_
    simp only [Pi.zero_apply, zero_div, add_zero]
    have e2 := geo_add (p := p) (k j) h0 t0 (t0.trans h') (x j)
    simp only [k] at e2 ⊢
    rw [e2]; rfl
  -- limits from the point off the geodesic
  have L2 := fun t (ht : a < t) => null_limit (p := p) hp hκ hω hω₀ hyl hyo h0 (hta.trans ht)
    (bt_spec hω₀ h0 hωy₁ (hta.trans ht)).2
    (by have := (hAp t ht).2; change q t < A t; linarith) fun j i => x j i - z j i
  have e3 : ∀ j t, (vc t fun i => x j i - z j i + ((∫ s in t₀..t, vel p (fun i => κ j * ω j i) s i) + y j i / κ j)) =
      geo p (k j) t₀ (x j) t := fun j t => by
    rw [geo]; congr 1; funext i; simp only [z, k]; ring
  simp only [e3] at L2
  -- the point off the geodesic is after earlier points of the geodesic
  have L3 := (null_limit (p := p) hp hκ hω hω₀ (y := fun j => -y j) (y₀ := -y₁) (fun i => (hyl i).neg)
    (hyo.mono fun j hj => by simp only [Pi.neg_apply, mul_neg, Finset.sum_neg_distrib, hj, neg_zero]) hs' hst
    (bt_spec hω₀ hs' hωy₁' hst).2 h2 fun j i => x j i + ∫ s in t₀..s', vel p (k j) s i).1
  let tt : Fin 4 → ℝ := ![t₀, t₁, t₂, t₃]
  let G : ι → Fin 4 → V n := fun j m => if m = 0 then vc t₀ fun i => x j i - z j i else geo p (k j) t₀ (x j) (tt m)
  let δ : Fin 4 → Fin 4 → ℝ := fun m m' => if m' ≤ m then 0 else if m = 0 then D (tt m') else A (tt m') - A (tt m)
  have htt : ∀ m, m ≠ 0 → tt m ∈ Ioo a c := fun m hm => by
    fin_cases m
    · exact absurd rfl hm
    · exact ⟨b1, by simp only [tt]; change t₁ < c; linarith⟩
    · exact ⟨by change a < t₂; linarith, by change t₂ < c; linarith⟩
    · exact ⟨by change a < t₃; linarith, b4⟩
  have hmono : StrictMono tt := by
    refine Fin.strictMono_iff_lt_succ.2 fun i => ?_
    fin_cases i
    · change t₀ < t₁; linarith
    · exact b2
    · exact b3
  have hG0 : ∀ j, G j 0 = vc t₀ fun i => x j i - z j i := fun j => by simp [G]
  have hGm : ∀ j m, m ≠ 0 → G j m = geo p (k j) t₀ (x j) (tt m) := fun j m hm => by simp [G, hm]
  have hGt : ∀ j m, G j m 0 = tt m := fun j m => by
    by_cases hm : m = 0
    · rw [hm, hG0]; rfl
    · rw [hGm j m hm]; rfl
  have hlim : ∀ m m', Tendsto (fun j => κ j * tsep (kas p) (pos n) (G j m) (G j m')) l (𝓝 (δ m m')) := by
    intro m m'
    by_cases h : m' ≤ m
    · have : ∀ j, κ j * tsep (kas p) (pos n) (G j m) (G j m') = 0 := fun j => by
        rw [tsep_eq_zero (by rw [hGt, hGt]; exact hmono.monotone h), mul_zero]
      simp only [this, δ, h, ite_true]; exact tendsto_const_nhds
    · have hm' : m' ≠ 0 := by rintro rfl; exact h (Fin.zero_le _)
      have hlt := not_le.1 h
      by_cases hm : m = 0
      · subst hm
        simp only [δ, h, ite_false, ite_true, hG0, hGm _ m' hm']
        exact (L2 _ (htt m' hm').1).2
      · simp only [δ, h, hm, ite_false, hGm _ m' hm', hGm _ m hm]
        exact L1 _ _ (htt m hm).1 (hmono hlt)
  have c1 := hD t₁ b1
  have c2 := hD t₂ (b1.trans b2)
  have c3 := hD t₃ (b1.trans (b2.trans b3))
  have A12 : A t₁ < A t₂ := by
    rw [hAm t₁ t₂ (hta.trans b1).le b2.le]; linarith [aff_pos (p := p) hω₀ (ha0.trans b1) b2]
  have A23 : A t₂ < A t₃ := by
    rw [hAm t₂ t₃ (by linarith) b3.le]; linarith [aff_pos (p := p) hω₀ (ha0.trans (b1.trans b2)) b3]
  refine ⟨G, z, tt, δ, fun i => ?_, hG0, fun m hm => ⟨htt m hm, fun j => hGm j m hm⟩, ?_, hlim, ?_, ?_⟩
  · have := (hyl i).mul (tendsto_inv_atTop_zero.comp hκ)
    rw [mul_zero] at this
    exact this
  · filter_upwards [L3, (L2 t₁ b1).1] with j h3 h4 m
    have e4 : (vc t₀ fun i => x j i + (∫ s in t₀..s', vel p (k j) s i) +
        ((∫ s in s'..t₀, vel p (fun i => κ j * ω j i) s i) + (-y j) i / κ j)) = G j 0 := by
      rw [hG0]; congr 1; funext i
      have : (∫ s in t₀..s', vel p (k j) s i) = -∫ s in s'..t₀, vel p (k j) s i :=
        intervalIntegral.integral_symm _ _
      rw [this]; simp only [z, k, Pi.neg_apply]; ring
    rw [e4] at h3
    have h5 : Chr p (geo p (k j) t₀ (x j) s') (G j 0) := h3
    have h6 : Chr p (G j 0) (geo p (k j) t₀ (x j) t₁) := by rw [hG0]; exact h4
    by_cases hm : m = 0
    · subst hm
      exact ⟨h5, h6.trans (geo_spec hp (k j) h0 (x j) (ha0.trans b1) (by linarith)).1⟩
    · rw [hGm j m hm]
      have h7 := htt m hm
      exact ⟨(geo_spec hp (k j) h0 (x j) hs' (by linarith [h7.1])).1,
        (geo_spec hp (k j) h0 (x j) (ha0.trans h7.1) h7.2).1⟩
  · rintro ⟨g, μ, hμ, hg⟩
    have := flat_identity (Z := g 0) (P₁ := g 1) (P₂ := g 2) (P₃ := g 3) hμ A12 A23 (hg 1 2) (hg 2 3) (hg 1 3)
      c1.1 c2.1 c3.1 (hg 0 1) (hg 0 2) (hg 0 3)
    rw [c1.2, c2.2, c3.2] at this
    exact hne (by change (A t₃ * q t₃ - A t₁ * q t₁) * (A t₂ - A t₁) = (A t₂ * q t₂ - A t₁ * q t₁) * (A t₃ - A t₁)
                  linear_combination -this)
  · intro hev
    let d : Fin 4 → Fin 4 → ι → ℝ := fun m m' j => κ j * tsep (kas p) (pos n) (G j m) (G j m')
    have l12 : Tendsto (d 1 2) l (𝓝 (A t₂ - A t₁)) := hlim 1 2
    have l13 : Tendsto (d 1 3) l (𝓝 (A t₃ - A t₁)) := hlim 1 3
    have l01 : Tendsto (d 0 1) l (𝓝 (D t₁)) := hlim 0 1
    have l02 : Tendsto (d 0 2) l (𝓝 (D t₂)) := hlim 0 2
    have l03 : Tendsto (d 0 3) l (𝓝 (D t₃)) := hlim 0 3
    have l23 : Tendsto (d 2 3) l (𝓝 (A t₃ - A t₂)) := hlim 2 3
    have key : ∀ᶠ j in l, (d 0 3 j ^ 2 - d 1 3 j ^ 2 - (d 0 1 j ^ 2 - 0 ^ 2)) * (d 1 2 j - 0) =
        (d 0 2 j ^ 2 - d 1 2 j ^ 2 - (d 0 1 j ^ 2 - 0 ^ 2)) * (d 1 3 j - 0) := by
      filter_upwards [hev, hκ.eventually_gt_atTop 0, l12.eventually (lt_mem_nhds (sub_pos.2 A12)),
        l23.eventually (lt_mem_nhds (sub_pos.2 A23)), l01.eventually (lt_mem_nhds c1.1),
        l02.eventually (lt_mem_nhds c2.1), l03.eventually (lt_mem_nhds c3.1)] with j ⟨g, μ, hμ, hg⟩ hj f1 f2 f3 f4 f5
      have hg' : ∀ m m', d0 (g m) (g m') = μ / κ j * d m m' j := fun m m' => by
        rw [hg]; simp only [d]; field_simp
      have s1 := (geo_spec hp (k j) h0 (x j) (ha0.trans b1) b2).2
      have s2 := (geo_spec hp (k j) h0 (x j) (ha0.trans (b1.trans b2)) b3).2
      have s3 := (geo_spec hp (k j) h0 (x j) (ha0.trans b1) (b2.trans b3)).2
      have ic : ContinuousOn (fun s => 1 / En p (k j) s) (Ioi 0) := continuousOn_const.div (En_continuousOn p _)
        fun s hs => (one_pos.trans_le (one_le_En (le_of_lt hs) _)).ne'
      have hadd : d 1 3 j = d 1 2 j + d 2 3 j := by
        simp only [d]
        rw [hGm j 1 (by decide), hGm j 2 (by decide), hGm j 3 (by decide)]
        change κ j * tsep _ _ (geo p (k j) t₀ (x j) t₁) (geo p (k j) t₀ (x j) t₃) =
          κ j * tsep _ _ (geo p (k j) t₀ (x j) t₁) (geo p (k j) t₀ (x j) t₂) +
          κ j * tsep _ _ (geo p (k j) t₀ (x j) t₂) (geo p (k j) t₀ (x j) t₃)
        rw [s1, s2, s3, ← intervalIntegral.integral_add_adjacent_intervals (intble ic (ha0.trans b1) b2.le)
          (intble ic (ha0.trans (b1.trans b2)) b3.le)]
        ring
      exact flat_identity (Z := g 0) (P₁ := g 1) (P₂ := g 2) (P₃ := g 3) (div_pos hμ hj) f1
        (by rw [hadd]; linarith) (by rw [hg', sub_zero]) (by rw [hg', hadd]; ring) (by rw [hg', sub_zero])
        f3 f4 f5 (hg' 0 1) (hg' 0 2) (hg' 0 3)
    have lim1 := ((l03.pow 2).sub (l13.pow 2)).sub ((l01.pow 2).sub_const (0 ^ 2)) |>.mul (l12.sub_const 0)
    have lim2 := ((l02.pow 2).sub (l12.pow 2)).sub ((l01.pow 2).sub_const (0 ^ 2)) |>.mul (l13.sub_const 0)
    have := tendsto_nhds_unique (lim1.congr' key) lim2
    rw [c1.2, c2.2, c3.2] at this
    exact hne (by change (A t₃ * q t₃ - A t₁ * q t₁) * (A t₂ - A t₁) = (A t₂ * q t₂ - A t₁ * q t₁) * (A t₃ - A t₁)
                  linear_combination -this)

/-- **(H-b) for the anisotropic metrics.** -/
theorem obstructed_kas (hn : 2 ≤ n) (hp0 : ∀ i, 0 < p i) (hp : ∀ i, p i < 1) {σ : ℝ → V n}
    (hσ : PastEnd (pos n) (kas p) σ) : Obstructed (pos n) (kas p) σ := by
  obtain ⟨r₀, hr₀, hcurve⟩ := hσ.curve
  have hch : ∀ s s' : ℝ, 0 < s → s < s' → s' < r₀ → Chr p (σ s) (σ s') := fun s s' a b c =>
    ⟨_, hcurve s s' a b c⟩
  have hσpos : ∀ s ∈ Ioo 0 r₀, 0 < σ s 0 := fun s hs =>
    (hch (s / 2) s (by linarith [hs.1]) (by linarith [hs.1]) hs.2).pos_right
  obtain ⟨L, hL⟩ := kas_limit_past hp hr₀ hch
  have hL0 : L 0 = 0 := by
    refine le_antisymm (not_lt.1 fun h => hσ.inext ⟨L, h, hL⟩) (ge_of_tendsto (tendsto_pi_nhds.1 hL 0) ?_)
    filter_upwards [Ioo_mem_nhdsGT hr₀] with s hs using (hσpos s hs).le
  let a : Fin n → ℝ := fun i => L i.succ
  let T : ℝ → ℝ := fun r => σ r 0
  let Θ : ℝ → V n → V n := fun r => hm p (T r) a
  let τ : ℝ → ℝ → V n := fun r s => hm p (T r)⁻¹ (ainv p (T r) a) (σ s)
  have hΘτ : ∀ r ∈ Ioo 0 r₀, ∀ s, Θ r (τ r s) = σ s := fun r hr s => hm_inv' (hσpos r hr) a _
  have hτl : ∀ r ∈ Ioo 0 r₀, Tendsto (τ r) (𝓝[>] 0) (𝓝 0) := fun r hr => by
    have h1 := ((hm_continuous (p := p) (T r)⁻¹ (ainv p (T r) a)).tendsto L).comp hL
    have e : hm p (T r)⁻¹ (ainv p (T r) a) L = 0 := by
      funext i
      refine Fin.cases ?_ (fun i => ?_) i
      · simp [hm, hL0]
      · simp [hm, ainv, a]
    rw [e] at h1; exact h1
  have hτch : ∀ r ∈ Ioo 0 r₀, ∀ s s' : ℝ, 0 < s → s < s' → s' < r₀ → Chr p (τ r s) (τ r s') :=
    fun r hr s s' a1 b1 c1 => (hch s s' a1 b1 c1).hm (inv_pos.2 (hσpos r hr)) _
  -- momenta of the end points
  have hex : ∀ r, ∃ k : Fin n → ℝ, r ∈ Ioo 0 r₀ → τ r r = geo0 p k 1 := fun r => by
    by_cases hr : r ∈ Ioo 0 r₀
    · have e0 : τ r r 0 = 1 := inv_mul_cancel₀ (hσpos r hr).ne'
      have e1 : τ r r = vc 1 fun i => τ r r i.succ := by rw [← e0]; exact (vc_eta _).symm
      obtain ⟨k, hk⟩ := exists_momentum hp0 hp (hτl r hr) hr.1
        (fun s s' a1 b1 c1 => hτch r hr s s' a1 b1 (c1.trans hr.2)) (X := fun i => τ r r i.succ)
        fun s hs => by rw [← e1]; exact hτch r hr s r hs.1 hs.2 hr.2
      exact ⟨k, fun _ => by rw [e1, geo0]; congr 1; funext i; exact hk i⟩
    · exact ⟨0, fun h => absurd h hr⟩
  choose k hk using hex
  have hτ0 : ∀ r ∈ Ioo 0 r₀, ∀ᶠ s in 𝓝[>] (0 : ℝ), 0 < τ r s 0 := fun r hr => by
    filter_upwards [Ioo_mem_nhdsGT hr₀] with s hs using
      (hτch r hr (s / 2) s (by linarith [hs.1]) (by linarith [hs.1]) hs.2).pos_right
  -- points of the rescaled diamond
  have hmem : ∀ r ∈ Ioo 0 r₀, ∀ A, (∀ᶠ s in 𝓝[>] (0 : ℝ), Chr p (τ r s) A) → Chr p A (geo0 p (k r) 1) →
      Θ r A ∈ endDia (pos n) (kas p) σ r := fun r hr A h1 h2 => by
    have hT := hσpos r hr
    obtain ⟨s, h3, hs⟩ := (h1.and (Ioo_mem_nhdsGT hr.1)).exists
    have h4 := h3.hm hT a
    have h5 := h2.hm hT a
    rw [show hm p (σ r 0) a (τ r s) = σ s from hΘτ r hr s] at h4
    rw [← hk r hr, show hm p (σ r 0) a (τ r r) = σ r from hΘτ r hr r] at h5
    exact ⟨⟨s, hs, h4⟩, h5⟩
  -- the scale
  have hscale : ∀ᶠ r in 𝓝[>] (0 : ℝ), ∀ k' : Fin n → ℝ, 1 / 4 * r ≤ T r * Sk p k' (geo0 p (k r) 1) := by
    have h2 := (hσ.unit (1 / 4) (3 / 4) (by norm_num) (by norm_num) (by norm_num)).eventually
      (lt_mem_nhds (show (1 : ℝ) / 4 < 3 / 4 - 1 / 4 by norm_num))
    filter_upwards [h2, Ioo_mem_nhdsGT hr₀] with r h2 hr k'
    have hT := hσpos r hr
    have r1 : 0 < r * (1 / 4) := by linarith [hr.1]
    have r2 : r * (1 / 4) < r * (3 / 4) := by linarith [hr.1]
    have r3 : r * (3 / 4) < r := by linarith [hr.1]
    have h3 := hτch r hr _ _ r1 r2 (r3.trans hr.2)
    have h4 : tsep (kas p) (pos n) (σ (r * (1 / 4))) (σ (r * (3 / 4))) =
        T r * tsep (kas p) (pos n) (τ r (r * (1 / 4))) (τ r (r * (3 / 4))) := by
      rw [← hΘτ r hr (r * (1 / 4)), ← hΘτ r hr (r * (3 / 4))]
      exact tsep_hm hp hT a _ _
    have h5 := kas_tsep_le hp k' h3
    have h6 := Sk_nonneg hp k' (hτl r hr) (x := τ r (r * (1 / 4))) (by
      filter_upwards [Ioo_mem_nhdsGT r1] with s hs using
        hτch r hr s _ hs.1 hs.2 ((r2.trans r3).trans hr.2)) (hτ0 r hr)
    have h7 := Sk_mono hp k' (hτch r hr _ r (r1.trans r2) r3 hr.2)
    rw [hk r hr] at h7
    rw [← div_eq_inv_mul, lt_div_iff₀ hr.1, h4] at h2
    refine h2.le.trans (mul_le_mul_of_nonneg_left (by linarith) (le_of_lt hT))
  let 𝒰 : Ultrafilter ℝ := Ultrafilter.of (𝓝[>] (0 : ℝ))
  have hU : (𝒰 : Filter ℝ) ≤ 𝓝[>] 0 := Ultrafilter.of_le _
  have hr : ∀ᶠ r in (𝒰 : Filter ℝ), r ∈ Ioo 0 r₀ := Eventually.filter_mono hU (Ioo_mem_nhdsGT hr₀)
  let N : ℝ → ℝ := fun r => √(∑ i, k r i ^ 2)
  have hNi : ∀ r i, |k r i| ≤ N r := fun r i => Real.abs_le_sqrt
    (Finset.single_le_sum (f := fun i => k r i ^ 2) (fun _ _ => sq_nonneg _) (Finset.mem_univ i))
  by_cases hb : ∃ K, ∀ᶠ r in (𝒰 : Filter ℝ), N r ≤ K
  · -- bounded momenta
    obtain ⟨K, hK⟩ := hb
    let x₁ : ℝ → Fin n → ℝ := fun r i => ∫ s in (0 : ℝ)..1 / 2, vel p (k r) s i
    have hx₁ : ∀ r i, |x₁ r i| ≤ ∫ s in (0 : ℝ)..1 / 2, s ^ (-p i) := fun r i => by
      rw [← Real.norm_eq_abs]
      refine intervalIntegral.norm_integral_le_of_norm_le (by norm_num) (.of_forall fun s hs => ?_)
        (rpow_neg_integrable hp i _)
      exact abs_vel_le hs.1 _ i
    obtain ⟨xs, _, hxs⟩ := exists_lim (𝒰 := 𝒰) (isCompact_univ_pi fun i : Fin n =>
      isCompact_Icc (a := -∫ s in (0 : ℝ)..1 / 2, s ^ (-p i)) (b := ∫ s in (0 : ℝ)..1 / 2, s ^ (-p i))) x₁
      (.of_forall fun r => fun i _ => abs_le.1 (hx₁ r i))
    obtain ⟨d, hd, hdk⟩ := vel_perturb (p := p) (s₀ := 1 / 4) (s₁ := 1) (by norm_num) K
    let e := min (d / 16) (1 / 4)
    have he : 0 < e := lt_min (by positivity) (by norm_num)
    have he1 : e ≤ d / 16 := min_le_left _ _
    have he2 : e ≤ 1 / 4 := min_le_right _ _
    -- velocities are at most `2` after `t = 1/2`
    have hvel : ∀ (k' : Fin n → ℝ) i t, t ∈ Icc (1 / 2 : ℝ) 1 → |∫ s in (1 / 2 : ℝ)..t, vel p k' s i| ≤ 2 * (t - 1 / 2) := by
      intro k' i t ht
      have := intervalIntegral.norm_integral_le_of_norm_le_const (f := fun s => vel p k' s i) (a := 1 / 2) (b := t)
        (C := 2) fun s hs => by
          rw [uIoc_of_le ht.1] at hs
          have hs0 : 0 < s := by linarith [hs.1]
          refine (abs_vel_le hs0 k' i).trans ?_
          calc s ^ (-p i) ≤ (1 / 2 : ℝ) ^ (-p i) :=
                Real.rpow_le_rpow_of_nonpos (by norm_num) hs.1.le (by linarith [hp0 i])
            _ ≤ (1 / 2 : ℝ) ^ (-1 : ℝ) := Real.rpow_le_rpow_of_exponent_ge (by norm_num) (by norm_num)
                (by linarith [hp i])
            _ = 2 := by rw [Real.rpow_neg_one]; norm_num
      rwa [abs_of_nonneg (by linarith [ht.1] : 0 ≤ t - 1 / 2), Real.norm_eq_abs] at this
    have hO : ∀ᶠ r in (𝒰 : Filter ℝ), ∀ t ∈ Icc (1 / 2 : ℝ) (1 / 2 + e), ∀ x : Fin n → ℝ, (∀ i, |x i - xs i| ≤ e) →
        (∀ᶠ s in 𝓝[>] (0 : ℝ), Chr p (τ r s) (vc t x)) ∧ Chr p (vc t x) (geo0 p (k r) 1) := by
      have hx : ∀ᶠ r in (𝒰 : Filter ℝ), ∀ i, |x₁ r i - xs i| ≤ e := eventually_all.2 fun i =>
        ((tendsto_pi_nhds.1 hxs i).eventually (Metric.closedBall_mem_nhds _ he)).mono fun r h => h
      filter_upwards [hr, hK, hx] with r hr hK hx t ht x hxt
      have t0 : 0 < t := by linarith [ht.1]
      have t1 : t ≤ 1 := by linarith [ht.2]
      have hkK : ∀ i, |k r i| ≤ K := fun i => (hNi r i).trans hK
      -- distance from the geodesic
      let ℓ : Fin n → ℝ := fun i => ∫ s in (0 : ℝ)..t, vel p (k r) s i
      have hℓ : ∀ i, |x i - ℓ i| ≤ 4 * e := fun i => by
        have e1 : ℓ i = x₁ r i + ∫ s in (1 / 2 : ℝ)..t, vel p (k r) s i :=
          (intervalIntegral.integral_add_adjacent_intervals (vel_integrable hp _ i (by norm_num))
            ((vel_integrable hp _ i (by norm_num)).symm.trans (vel_integrable hp _ i t0))).symm
        have b1 := abs_le.1 (hvel (k r) i t ⟨ht.1, t1⟩)
        have b2 := abs_le.1 (hx i)
        have b3 := abs_le.1 (hxt i)
        have b4 := ht.2
        rw [e1, abs_le]; constructor <;> linarith [b1.1, b1.2, b2.1, b2.2, b3.1, b3.2]
      have hq : ∀ {A B : ℝ}, |A| ≤ 4 * e → 1 / 4 ≤ B → |A / B| ≤ d := fun {A B} h1 h2 => by
        rw [abs_div, abs_of_pos (by linarith : 0 < B), div_le_iff₀ (by linarith)]
        nlinarith
      constructor
      · have h1 : Chr p (geo0 p (k r) (1 / 4)) (vc t x) := by
          refine chr_near (k := k r) (c := fun i => (x i - ℓ i) / (t - 1 / 4)) (by norm_num) (by linarith [ht.1])
            (fun s hs => hdk _ (fun i => hq (hℓ i) (by linarith [ht.1])) _ hkK s ⟨hs.1, hs.2.trans t1⟩) _ _ fun i => ?_
          rw [intervalIntegral.integral_add_adjacent_intervals (vel_integrable hp _ i (by norm_num))
            ((vel_integrable hp _ i (by norm_num)).symm.trans (vel_integrable hp _ i t0)),
            div_mul_cancel₀ _ (by linarith [ht.1] : t - 1 / 4 ≠ 0)]
          simp only [ℓ]; ring
        filter_upwards [apex_chr hp (hτl r hr) (hτ0 r hr) (k r) (t := 1 / 4) (by norm_num)] with s hs using hs.trans h1
      · have t2 : t < 1 := by linarith [ht.2]
        refine chr_near (k := k r) (c := fun i => (ℓ i - x i) / (1 - t)) t0 t2
          (fun s hs => hdk _ (fun i => hq (by rw [abs_sub_comm]; exact hℓ i) (by linarith [ht.2])) _ hkK s
            ⟨by linarith [ht.1, hs.1], hs.2⟩) _ _ fun i => ?_
        rw [← intervalIntegral.integral_add_adjacent_intervals (vel_integrable hp (k r) i t0)
          ((vel_integrable hp _ i t0).symm.trans (vel_integrable hp _ i one_pos)),
          div_mul_cancel₀ _ (by linarith : 1 - t ≠ 0)]
        simp only [ℓ]; ring
    -- a configuration in the fixed open set
    let i0 : Fin n := ⟨0, by omega⟩
    let i1 : Fin n := ⟨1, by omega⟩
    have hi : i0 ≠ i1 := by simp [i0, i1]
    obtain ⟨G, z, tt, δ, hz, hG0, hGm, _, _, _, hnot⟩ := null_config (p := p) hp0 hp (ι := ℕ) (l := atTop)
      (κ := fun j => (j : ℝ)) tendsto_natCast_atTop_atTop (ω := fun _ => Pi.single i0 1) (ω₀ := Pi.single i0 1)
      (fun _ => tendsto_const_nhds) (by simp) (fun _ => xs) (y₀ := Pi.single i1 1) (by simp)
      (by simp [Pi.single_apply, hi.symm]) (s' := 1 / 4) (t₀ := 1 / 2) (a := 1 / 2 + e / 4) (c := 1 / 2 + e / 2)
      (by norm_num) (by norm_num) (by linarith) (by linarith)
    have hz' : ∀ᶠ j in (atTop : Filter ℕ), ∀ i, |z j i| ≤ e := eventually_all.2 fun i => by
      filter_upwards [(hz i).eventually (Metric.closedBall_mem_nhds 0 he)] with j hj
      have hj : dist _ (0 : ℝ) ≤ e := hj
      rwa [Real.dist_eq, sub_zero] at hj
    obtain ⟨j, hj, hjz⟩ := ((not_eventually.1 hnot).and_eventually hz').exists
    have hW : ∀ m, ∃ t ∈ Icc (1 / 2 : ℝ) (1 / 2 + e), ∃ x : Fin n → ℝ, (∀ i, |x i - xs i| ≤ e) ∧ G j m = vc t x := by
      intro m
      by_cases hm : m = 0
      · subst hm
        exact ⟨1 / 2, ⟨le_rfl, by linarith⟩, _, fun i => by
          rw [show xs i - z j i - xs i = -z j i by ring, abs_neg]; exact hjz i, hG0 j⟩
      · obtain ⟨h1, h2⟩ := hGm m hm
        refine ⟨tt m, ⟨by linarith [h1.1], by linarith [h1.2]⟩, _, fun i => ?_, h2 j⟩
        have := hvel (fun i => (j : ℝ) * (Pi.single i0 1 : Fin n → ℝ) i) i (tt m)
          ⟨by linarith [h1.1], by linarith [h1.2]⟩
        rw [add_sub_cancel_left]
        exact this.trans (by linarith [h1.2])
    refine ⟨Fin 4, 𝒰, fun r m => Θ r (G j m), T, 1 / 4, fun m m' => tsep (kas p) (pos n) (G j m) (G j m'),
      inferInstance, hU, by norm_num, ?_, fun m => ?_, fun m m' => ?_, hj⟩
    · filter_upwards [hscale.filter_mono hU] with r h1
      have := h1 0
      have e1 : Sk p 0 (geo0 p (k r) 1) = 1 := by simp [Sk, En, ksq, geo0]
      rwa [e1, mul_one] at this
    · filter_upwards [hr, hO] with r hr h1
      obtain ⟨t, ht, x, hx, e1⟩ := hW m
      obtain ⟨h2, h3⟩ := h1 t ht x hx
      simp only [e1]
      exact hmem r hr _ h2 h3
    · refine tendsto_const_nhds.congr' ?_
      filter_upwards [hr] with r hr
      have hT := hσpos r hr
      rw [show tsep (kas p) (pos n) (Θ r (G j m)) (Θ r (G j m')) = _ from tsep_hm hp hT a _ _]
      change _ = (σ r 0)⁻¹ * (σ r 0 * _)
      rw [inv_mul_cancel_left₀ hT.ne']
  · -- unbounded momenta
    push Not at hb
    have hN : Tendsto N 𝒰 atTop := tendsto_atTop.2 fun K => (hb K).mono fun r h => h.le
    have hNp := hN.eventually_gt_atTop 0
    let ω : ℝ → Fin n → ℝ := fun r i => k r i / N r
    obtain ⟨ω₀, _, hωl⟩ := exists_lim (𝒰 := 𝒰) (isCompact_univ_pi fun _ : Fin n =>
      isCompact_Icc (a := (-1 : ℝ)) (b := 1)) ω (hNp.mono fun r h => fun i _ => abs_le.1 (by
        simp only [ω]; rw [abs_div, abs_of_pos h, div_le_one h]; exact hNi r i))
    have hωi := tendsto_pi_nhds.1 hωl
    have hω₀ : ω₀ ≠ 0 := by
      rintro rfl
      have h1 : Tendsto (fun r => ∑ i, ω r i ^ 2) 𝒰 (𝓝 0) := by
        have := tendsto_finsetSum Finset.univ fun i _ => (hωi i).pow 2
        simpa using this
      have h2 : ∀ᶠ r in (𝒰 : Filter ℝ), ∑ i, ω r i ^ 2 = 1 := by
        filter_upwards [hNp] with r h
        have e1 : N r ^ 2 = ∑ i, k r i ^ 2 := Real.sq_sqrt (Finset.sum_nonneg fun _ _ => sq_nonneg _)
        simp only [ω, div_pow, ← Finset.sum_div]
        rw [← e1, div_self (pow_pos h 2).ne']
      exact zero_ne_one (tendsto_nhds_unique (h1.congr' h2) tendsto_const_nhds)
    obtain ⟨y₀, hy₀, hωy⟩ : ∃ y₀ : Fin n → ℝ, y₀ ≠ 0 ∧ ∑ i, ω₀ i * y₀ i = 0 := by
      obtain ⟨v, v0, v1, v2⟩ := exists_orth hn (vc 0 ω₀)
      refine ⟨fun i => v i.succ, fun h => ?_, ?_⟩
      · have : v = 0 := by
          funext i; refine Fin.cases v0 (fun i => congrFun h i) i
        rw [this] at v2; simp at v2
      · rw [η_eq, v0, zero_mul, neg_zero, zero_add] at v1
        rw [← v1]; exact Finset.sum_congr rfl fun i _ => mul_comm _ _
    obtain ⟨G, z, tt, δ, _, _, _, hGc, hGl, hnot, _⟩ := null_config (p := p) hp0 hp (l := (𝒰 : Filter ℝ)) hN hωi hω₀
      (fun r i => ∫ s in (0 : ℝ)..1 / 4, vel p (k r) s i) hy₀ hωy (s' := 1 / 8) (t₀ := 1 / 4) (a := 1 / 2)
      (c := 3 / 4) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    refine ⟨Fin 4, 𝒰, fun r m => Θ r (G r m), fun r => T r / N r, 1 / 4, δ, inferInstance, hU, by norm_num, ?_,
      fun m => ?_, fun m m' => ?_, hnot⟩
    · filter_upwards [hr, hNp, hscale.filter_mono hU] with r hr h1 h2
      refine (h2 (k r)).trans ?_
      rw [Sk_geo0 hp, div_eq_mul_one_div]
      refine mul_le_mul_of_nonneg_left ?_ (le_of_lt (hσpos r hr))
      have hE : ∀ s ∈ Ioo (0 : ℝ) 1, 1 / En p (k r) s ≤ 1 / N r := fun s hs => by
        refine one_div_le_one_div_of_le h1 (Real.sqrt_le_sqrt ?_)
        have : ∑ i, k r i ^ 2 ≤ ksq p (k r) s := Finset.sum_le_sum fun i _ =>
          le_mul_of_one_le_right (sq_nonneg _) (Real.one_le_rpow_of_pos_of_le_one_of_nonpos hs.1 hs.2.le
            (by linarith [hp0 i]))
        linarith
      have hEi : IntervalIntegrable (fun s => 1 / En p (k r) s) volume 0 1 := by
        refine (intervalIntegrable_const (c := (1 : ℝ))).mono_fun ?_ ?_
        · rw [uIoc_of_le zero_le_one]
          exact ((continuousOn_const.div (En_continuousOn p (k r)) fun s hs =>
            (one_pos.trans_le (one_le_En (le_of_lt hs) _)).ne').mono
            fun s (hs : s ∈ Ioc 0 1) => hs.1).aestronglyMeasurable measurableSet_Ioc
        · rw [uIoc_of_le zero_le_one]
          filter_upwards [ae_restrict_mem measurableSet_Ioc] with s hs
          have h3 := one_le_En (p := p) hs.1.le (k r)
          rw [Real.norm_of_nonneg (one_div_nonneg.2 (by linarith)), norm_one]
          exact (div_le_one (by linarith)).2 h3
      have := intervalIntegral.integral_mono_on_of_le_Ioo zero_le_one hEi intervalIntegrable_const hE
      simpa using this
    · filter_upwards [hr, hNp, hGc] with r hr h1 h2
      obtain ⟨h3, h4⟩ := h2 m
      have ek : (fun i => N r * ω r i) = k r := by
        funext i; simp only [ω]; field_simp
      rw [ek] at h3 h4
      rw [← geo0_eq hp (k r) (by norm_num) (by norm_num)] at h3 h4
      refine hmem r hr _ ?_ (h4.trans (geo0_chr hp (k r) (by norm_num) (by norm_num)))
      filter_upwards [apex_chr hp (hτl r hr) (hτ0 r hr) (k r) (t := 1 / 8) (by norm_num)] with s hs using hs.trans h3
    · refine (hGl m m').congr' ?_
      filter_upwards [hr, hNp] with r hr h1
      have hT := hσpos r hr
      rw [show tsep (kas p) (pos n) (Θ r (G r m)) (Θ r (G r m')) = _ from tsep_hm hp hT a _ _]
      change _ = (σ r 0 / N r)⁻¹ * (σ r 0 * _)
      field_simp

/-- **The anisotropic metrics `-dt² + Σ t^{2pᵢ} dxᵢ²` on `t > 0`, with all `pᵢ` in `(0,1)`, in `n ≥ 2` space
dimensions, have no continuous extension.** The exponents are arbitrary; no field equation is assumed. For
`p` constant this is flat FLRW. -/
theorem no_local_extension_kas (hn : 2 ≤ n) (hp0 : ∀ i, 0 < p i) (hp : ∀ i, p i < 1) :
    ¬ Nonempty (LocalExtension (pos n) (kas p)) :=
  no_local_extension (causal_kas hp0 hp) fun _ hσ => obstructed_kas hn hp0 hp hσ

/-- For equal exponents the metric is flat FLRW. -/
theorem kas_const (q : ℝ) : (kas fun _ : Fin n => q) = flrw q := by
  funext z; ext u v
  rw [kas_apply, flrw_apply, sdot, Finset.mul_sum]

end Flrw.Gen

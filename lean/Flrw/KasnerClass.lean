import Flrw.KasnerEnd
import Flrw.ConformalClass

/-! # The metrics `b² (-dt² + Σ t^{2pᵢ} dxᵢ²)`, `b` continuous and positive up to `t = 0`

`obstructed_cmul`: the hypothesis (H-b) is stable under multiplication of the metric by a factor `b²`,
if `b` has a limit on the diamonds of each past end. `b` can depend on `t` and `x`. -/

open Set Filter Topology Rigidity MeasureTheory

namespace Flrw.Gen

variable {n : ℕ} {M : Set (V n)} {𝔥 : Met n}

/-- Two families whose ratio tends to `b₀`. -/
theorem ratio_lim {l : Filter ℝ} {u v : ℝ → ℝ} {b₀ K : ℝ} (hb₀ : 0 < b₀) (hu : ∀ᶠ r in l, 0 ≤ u r ∧ u r ≤ K)
    (h : ∀ ε ∈ Ioo 0 b₀, ∀ᶠ r in l, (b₀ - ε) * u r ≤ v r ∧ v r ≤ (b₀ + ε) * u r) :
    Tendsto (fun r => v r - b₀ * u r) l (𝓝 0) := by
  rw [Metric.tendsto_nhds]
  intro ε hε
  have hK : 0 < |K| + 1 := by positivity
  have hε' : min (ε / (|K| + 1)) b₀ / 2 ∈ Ioo 0 b₀ :=
    ⟨by positivity, by linarith [min_le_right (ε / (|K| + 1)) b₀]⟩
  filter_upwards [hu, h _ hε'] with r h1 h2
  set e := min (ε / (|K| + 1)) b₀ / 2
  have h3 : e * u r < ε := by
    have a1 : e < ε / (|K| + 1) := by
      have := min_le_left (ε / (|K| + 1)) b₀
      have : 0 < ε / (|K| + 1) := by positivity
      simp only [e]; linarith
    have a2 : u r ≤ |K| + 1 := h1.2.trans (by linarith [le_abs_self K])
    calc e * u r ≤ e * (|K| + 1) := mul_le_mul_of_nonneg_left a2 hε'.1.le
      _ < ε := by rwa [← lt_div_iff₀ hK]
  rw [Real.dist_eq, sub_zero, abs_lt]; constructor <;> nlinarith [h2.1, h2.2]

/-- **(H-b) is stable under conformal factors** that have a limit at each past end. -/
theorem obstructed_cmul (h𝔥 : ContinuousOn 𝔥 M)
    (hlen : ∀ x y : V n, ∃ B, ∀ γ, TL 𝔥 M γ x y → length 𝔥 (fun _ => 1) γ ≤ B)
    (hob : ∀ σ, PastEnd M 𝔥 σ → Obstructed M 𝔥 σ) {b : V n → ℝ} {c : ℝ} (hc : 0 < c)
    (hb : ∀ z ∈ M, c ≤ b z) (hbc : ContinuousOn b M)
    (hlim : ∀ (σ : ℝ → V n) (r₀ : ℝ), 0 < r₀ → (∀ s s' : ℝ, 0 < s → s < s' → s' < r₀ →
      TL 𝔥 M (fun τ => σ (s + (s' - s) * τ)) (σ s) (σ s')) → (¬ ∃ P ∈ M, Tendsto σ (𝓝[>] 0) (𝓝 P)) →
      ∃ b₀, ∀ ε > 0, ∀ᶠ r in 𝓝[>] (0 : ℝ), ∀ A ∈ endDia M 𝔥 σ r, |b A - b₀| ≤ ε)
    {σ : ℝ → V n} (hσ : PastEnd M (cmul b 𝔥) σ) : Obstructed M (cmul b 𝔥) σ := by
  have hb' : ∀ z ∈ M, 0 < b z := fun z hz => hc.trans_le (hb z hz)
  obtain ⟨r₀, hr₀, hcurve⟩ := hσ.curve
  have hcurve' : ∀ s s' : ℝ, 0 < s → s < s' → s' < r₀ →
      TL 𝔥 M (fun τ => σ (s + (s' - s) * τ)) (σ s) (σ s') := fun s s' a1 b1 c1 => (tl_cmul hb').1 (hcurve s s' a1 b1 c1)
  obtain ⟨b₀, hb₀⟩ := hlim σ r₀ hr₀ hcurve' hσ.inext
  have hmem : ∀ r ∈ Ioo 0 r₀, ∀ s ∈ Ioo 0 r, σ s ∈ endDia M 𝔥 σ r := fun r hr s hs =>
    ⟨⟨s / 2, ⟨by linarith [hs.1], by linarith [hs.1, hs.2]⟩, _,
      hcurve' (s / 2) s (by linarith [hs.1]) (by linarith [hs.1]) (hs.2.trans hr.2)⟩, _,
      hcurve' s r hs.1 hs.2 hr.2⟩
  have hmM : ∀ r, ∀ A ∈ endDia M 𝔥 σ r, A ∈ M := fun r A hA => by
    obtain ⟨_, γ, hγ⟩ := hA; exact hγ.src ▸ hγ.mem 0 (by simp)
  have hb₀c : c ≤ b₀ := by
    refine le_of_forall_pos_le_add fun ε hε => ?_
    obtain ⟨r, h1, hr⟩ := ((hb₀ ε hε).and (Ioo_mem_nhdsGT hr₀)).exists
    have h2 := hmem r hr (r / 2) ⟨by linarith [hr.1], by linarith [hr.1]⟩
    linarith [hb _ (hmM r _ h2), (abs_le.1 (h1 _ h2)).2]
  have hb₀p : 0 < b₀ := hc.trans_le hb₀c
  have hnn : ∀ x y, 0 ≤ tsep 𝔥 M x y := fun x y => Real.sSup_nonneg (by
    rintro _ ⟨γ, _, rfl⟩; exact length_nonneg γ)
  have hsep : ∀ ε ∈ Ioo 0 b₀, ∀ᶠ r in 𝓝[>] (0 : ℝ), ∀ A ∈ endDia M 𝔥 σ r, ∀ B ∈ endDia M 𝔥 σ r,
      (b₀ - ε) * tsep 𝔥 M A B ≤ tsep (cmul b 𝔥) M A B ∧
        tsep (cmul b 𝔥) M A B ≤ (b₀ + ε) * tsep 𝔥 M A B := by
    intro ε hε
    filter_upwards [hb₀ ε hε.1] with r hr A hA B hB
    rw [tsep_cmul hb']
    obtain ⟨K, hK⟩ := hlen A B
    refine sep_between (by linarith [hε.2]) (by linarith [hε.1]) hK fun γ hγ => ?_
    have hin : ∀ t ∈ Icc (0 : ℝ) 1, b (γ t) ∈ Icc (b₀ - ε) (b₀ + ε) := fun t ht => by
      have : γ t ∈ endDia M 𝔥 σ r := by
        rcases ht.1.eq_or_lt with h0 | h0
        · rw [← h0, hγ.src]; exact hA
        rcases ht.2.eq_or_lt with h1 | h1
        · rw [h1, hγ.tgt]; exact hB
        obtain ⟨⟨s, hs, a1, ha1⟩, _⟩ := hA
        obtain ⟨_, a2, ha2⟩ := hB
        have g1 := hγ.sub le_rfl h0 ht.2
        have g2 := hγ.sub ht.1 h1 le_rfl
        rw [hγ.src] at g1
        rw [hγ.tgt] at g2
        obtain ⟨β, hβ, _⟩ := ha1.trans g1
        obtain ⟨β', hβ', _⟩ := g2.trans ha2
        exact ⟨⟨s, hs, β, hβ⟩, β', hβ'⟩
      have := abs_le.1 (hr _ this)
      constructor <;> linarith [this.1, this.2]
    rw [← length_const (b₀ - ε), ← length_const (b₀ + ε)]
    exact ⟨length_mono hγ h𝔥 continuousOn_const hbc fun t ht => (hin t ht).1,
      length_mono hγ h𝔥 hbc continuousOn_const fun t ht => (hin t ht).2⟩
  -- the same end, parametrized for `𝔥`
  let σ' : ℝ → V n := fun r => σ (b₀ * r)
  have hmul : Tendsto (fun r : ℝ => b₀ * r) (𝓝[>] 0) (𝓝[>] 0) := by
    refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
    · have : Continuous fun r : ℝ => b₀ * r := by fun_prop
      simpa using (this.tendsto 0).mono_left (nhdsWithin_le_nhds (s := Ioi 0))
    · filter_upwards [self_mem_nhdsWithin] with r hr using mul_pos hb₀p hr
  have hσ' : PastEnd M 𝔥 σ' := by
    refine ⟨⟨r₀ / b₀, by positivity, fun s s' hs hss hs' => ?_⟩, ?_, fun x y hx hxy hy => ?_⟩
    · rw [lt_div_iff₀ hb₀p] at hs'
      have := hcurve' (b₀ * s) (b₀ * s') (by positivity) (by gcongr) (by linarith)
      convert this using 2
      simp only [σ']; congr 1; ring
    · rintro ⟨P, hP, h⟩
      refine hσ.inext ⟨P, hP, ?_⟩
      have h1 : Tendsto (fun r : ℝ => b₀⁻¹ * r) (𝓝[>] 0) (𝓝[>] 0) := by
        refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
        · have : Continuous fun r : ℝ => b₀⁻¹ * r := by fun_prop
          simpa using (this.tendsto 0).mono_left (nhdsWithin_le_nhds (s := Ioi 0))
        · filter_upwards [self_mem_nhdsWithin] with r hr using mul_pos (inv_pos.2 hb₀p) hr
      refine (h.comp h1).congr fun r => ?_
      simp only [σ', Function.comp]; rw [mul_inv_cancel_left₀ hb₀p.ne']
    · have hv := hσ.unit x y hx hxy hy
      let u : ℝ → ℝ := fun r => r⁻¹ * tsep 𝔥 M (σ (r * x)) (σ (r * y))
      let v : ℝ → ℝ := fun r => r⁻¹ * tsep (cmul b 𝔥) M (σ (r * x)) (σ (r * y))
      have hsep' : ∀ ε ∈ Ioo 0 b₀, ∀ᶠ r in 𝓝[>] (0 : ℝ), (b₀ - ε) * u r ≤ v r ∧ v r ≤ (b₀ + ε) * u r := by
        intro ε hε
        filter_upwards [hsep ε hε, Ioo_mem_nhdsGT hr₀] with r h1 hr
        obtain ⟨h2, h3⟩ := h1 _ (hmem r hr (r * x) ⟨mul_pos hr.1 hx, by nlinarith [hr.1]⟩) _
          (hmem r hr (r * y) ⟨mul_pos hr.1 (hx.trans hxy), by nlinarith [hr.1]⟩)
        have h4 := inv_pos.2 hr.1
        have h5 := mul_le_mul_of_nonneg_left h2 h4.le
        have h6 := mul_le_mul_of_nonneg_left h3 h4.le
        simp only [u, v]; constructor <;> linarith
      have hu : ∀ᶠ r in 𝓝[>] (0 : ℝ), 0 ≤ u r ∧ u r ≤ 2 / b₀ * (y - x + 1) := by
        filter_upwards [hsep' (b₀ / 2) ⟨by positivity, by linarith⟩, self_mem_nhdsWithin,
          hv.eventually (gt_mem_nhds (lt_add_one _))] with r h1 hr h2
        refine ⟨mul_nonneg (inv_pos.2 hr).le (hnn _ _), ?_⟩
        rw [div_mul_eq_mul_div, le_div_iff₀ hb₀p]
        have h2 : v r < y - x + 1 := h2
        linarith [h1.1]
      have h1 := hv.sub (ratio_lim hb₀p hu hsep')
      have h2 := h1.comp hmul
      rw [sub_zero] at h2
      refine h2.congr' ?_
      filter_upwards [self_mem_nhdsWithin] with r hr
      have hr : 0 < r := hr
      simp only [Function.comp, v, u, σ']
      rw [show b₀ * (r * x) = b₀ * r * x by ring, show b₀ * (r * y) = b₀ * r * y by ring]
      field_simp; ring
  obtain ⟨Z, l, G, ρ, d, δ, hl, hl0, hd, hρ, hG, hδ, hno⟩ := hob σ' hσ'
  have hG' : ∀ z, ∀ᶠ r in l, G r z ∈ endDia M 𝔥 σ (b₀ * r) := fun z => (hG z).mono fun r h => by
    obtain ⟨⟨s, hs, h1⟩, h2⟩ := h
    exact ⟨⟨b₀ * s, ⟨mul_pos hb₀p hs.1, by have := hs.2; gcongr⟩, h1⟩, h2⟩
  have hpos : ∀ᶠ r in l, 0 < r := hl0 self_mem_nhdsWithin
  have hinv : ∀ r : ℝ, b₀⁻¹ * (b₀ * r) = r := fun r => inv_mul_cancel_left₀ hb₀p.ne' r
  refine ⟨Z, l.map (fun r => b₀ * r), fun r => G (b₀⁻¹ * r), fun r => b₀ * ρ (b₀⁻¹ * r), d, δ, hl.map _,
    (map_mono hl0).trans hmul, hd, ?_, fun z => ?_, fun z w => ?_, hno⟩
  · rw [eventually_map]
    filter_upwards [hρ] with r h1
    rw [hinv]; nlinarith
  · rw [eventually_map]
    filter_upwards [hG' z] with r h1
    rw [hinv]
    obtain ⟨⟨s, hs, γ, hγ⟩, γ', hγ'⟩ := h1
    exact ⟨⟨s, hs, γ, (tl_cmul hb').2 hγ⟩, γ', (tl_cmul hb').2 hγ'⟩
  · rw [tendsto_map'_iff]
    let u : ℝ → ℝ := fun r => (ρ r)⁻¹ * tsep 𝔥 M (G r z) (G r w)
    let v : ℝ → ℝ := fun r => (ρ r)⁻¹ * tsep (cmul b 𝔥) M (G r z) (G r w)
    have hρp : ∀ᶠ r in l, 0 < ρ r := by
      filter_upwards [hρ, hpos] with r h1 h2 using (mul_pos hd h2).trans_le h1
    have hu : ∀ᶠ r in l, 0 ≤ u r ∧ u r ≤ δ z w + 1 := by
      filter_upwards [hρp, (hδ z w).eventually (gt_mem_nhds (lt_add_one _))] with r h1 h2
      exact ⟨mul_nonneg (inv_pos.2 h1).le (hnn _ _), h2.le⟩
    have h1 := ratio_lim hb₀p hu (v := v) fun ε hε => by
      filter_upwards [hρp, hG' z, hG' w, ((hmul.mono_left hl0).eventually (hsep ε hε))] with r h2 h3 h4 h5
      obtain ⟨h6, h7⟩ := h5 _ h3 _ h4
      have h8 := inv_pos.2 h2
      have h9 := mul_le_mul_of_nonneg_left h6 h8.le
      have h10 := mul_le_mul_of_nonneg_left h7 h8.le
      simp only [u, v]; constructor <;> linarith
    have h2 := (h1.add ((hδ z w).const_mul b₀)).const_mul b₀⁻¹
    rw [zero_add, inv_mul_cancel_left₀ hb₀p.ne'] at h2
    refine h2.congr fun r => ?_
    simp only [Function.comp, u, v, hinv, mul_inv]; ring

/-- The diamonds of a past end of the anisotropic metric converge to a point `(0,x₀)`. -/
theorem kas_endDia_near {p : Fin n → ℝ} (hp : ∀ i, p i < 1) {σ : ℝ → V n} {r₀ : ℝ} (hr₀ : 0 < r₀)
    (hσ : ∀ s s' : ℝ, 0 < s → s < s' → s' < r₀ → Chr p (σ s) (σ s'))
    (hinext : ¬ ∃ P ∈ pos n, Tendsto σ (𝓝[>] 0) (𝓝 P)) : ∃ x₀ : Fin n → ℝ, ∀ N ∈ 𝓝[pos n] (apex x₀),
      ∀ᶠ r in 𝓝[>] (0 : ℝ), ∀ A ∈ endDia (pos n) (kas p) σ r, A ∈ N := by
  obtain ⟨L, hL⟩ := kas_limit_past hp hr₀ hσ
  have hpos : ∀ s ∈ Ioo 0 r₀, 0 < σ s 0 := fun s hs =>
    (hσ (s / 2) s (by linarith [hs.1]) (by linarith [hs.1]) hs.2).pos_right
  have hL0 : L 0 = 0 := by
    refine le_antisymm (not_lt.1 fun h => hinext ⟨L, h, hL⟩) (ge_of_tendsto (tendsto_pi_nhds.1 hL 0) ?_)
    filter_upwards [Ioo_mem_nhdsGT hr₀] with s hs using (hpos s hs).le
  have e : apex (fun i => L i.succ) = L := by
    funext i; refine Fin.cases ?_ (fun i => rfl) i; rw [hL0]; rfl
  refine ⟨fun i => L i.succ, fun N hN => ?_⟩
  rw [e] at hN
  obtain ⟨N', hN', hsub⟩ := mem_nhdsWithin_iff_exists_mem_nhds_inter.1 hN
  obtain ⟨ε, hε, hball⟩ := Metric.mem_nhds_iff.1 hN'
  have h1 := tendsto_pi_nhds.1 hL
  have hc : ∀ i, Tendsto (fun r => ctime (p i) (σ r 0)) (𝓝[>] 0) (𝓝 0) := fun i => by
    have h2 : 0 < 1 - p i := by linarith [hp i]
    have h3 := ((h1 0).rpow_const (p := 1 - p i) (Or.inr h2.le)).div_const (1 - p i)
    rw [hL0, Real.zero_rpow h2.ne', zero_div] at h3
    exact h3
  have h2 : ∀ᶠ r in 𝓝[>] (0 : ℝ), ∀ i, ctime (p i) (σ r 0) + |σ r i.succ - L i.succ| < ε :=
    eventually_all.2 fun i => by
      have := (hc i).add ((h1 i.succ).sub_const (L i.succ)).abs
      rw [sub_self, abs_zero, add_zero] at this
      exact this.eventually (gt_mem_nhds hε)
  have h3 : ∀ᶠ r in 𝓝[>] (0 : ℝ), σ r 0 < ε := (h1 0).eventually (gt_mem_nhds (by rwa [hL0]))
  filter_upwards [h2, h3] with r h2 h3 A hA
  obtain ⟨_, γ, hγ⟩ := hA
  have hA0 : 0 < A 0 := hγ.src ▸ hγ.mem 0 (by simp)
  refine hsub ⟨hball ?_, hA0⟩
  rw [mem_ball_iff_norm, pi_norm_lt_iff hε]
  intro i
  refine Fin.cases ?_ (fun i => ?_) i
  · rw [Pi.sub_apply, hL0, sub_zero, Real.norm_eq_abs, abs_of_pos hA0]; exact hγ.time_lt.trans h3
  · have h4 := kas_dx_le hp hγ i
    have h5 := ctime_pos (hp i) hA0
    have h6 := h2 i
    rw [Pi.sub_apply, Real.norm_eq_abs]
    calc |A i.succ - L i.succ| ≤ |A i.succ - σ r i.succ| + |σ r i.succ - L i.succ| := abs_sub_le _ _ _
      _ < ε := by rw [abs_sub_comm (A i.succ)]; linarith

/-- **No continuous extension for `b² (-dt² + Σ t^{2pᵢ} dxᵢ²)`.** Let `n ≥ 2`, all `pᵢ` in `(0,1)`, and let `b`
be continuous on `t > 0`, with a positive lower bound and a limit at each point `(0,x₀)`. No symmetry of `b`
and no field equation is assumed. -/
theorem no_local_extension_cmul_kas {p : Fin n → ℝ} (hn : 2 ≤ n) (hp0 : ∀ i, 0 < p i) (hp : ∀ i, p i < 1)
    {b : V n → ℝ} {c : ℝ} (hc : 0 < c) (hb : ∀ z ∈ pos n, c ≤ b z) (hbc : ContinuousOn b (pos n))
    (hlim : ∀ x₀ : Fin n → ℝ, ∃ b₀, Tendsto b (𝓝[pos n] apex x₀) (𝓝 b₀)) :
    ¬ Nonempty (LocalExtension (pos n) (cmul b (kas p))) := by
  refine no_local_extension ((causal_kas hp0 hp).cmul (kas_continuousOn p) hc hb hbc) fun σ hσ => ?_
  refine obstructed_cmul (kas_continuousOn p) (fun x y => ⟨_, fun γ hγ => kas_length_le hp 0 hγ⟩)
    (fun σ hσ => obstructed_kas hn hp0 hp hσ) hc hb hbc ?_ hσ
  intro σ r₀ hr₀ h1 h2
  obtain ⟨x₀, hx₀⟩ := kas_endDia_near hp hr₀ (fun s s' a b c => ⟨_, h1 s s' a b c⟩) h2
  obtain ⟨b₀, hb₀⟩ := hlim x₀
  exact ⟨b₀, fun ε hε => hx₀ _ (hb₀ (Metric.closedBall_mem_nhds b₀ hε))⟩

end Flrw.Gen

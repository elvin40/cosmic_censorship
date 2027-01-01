import Horizon.Exterior
import Horizon.Observers

/-!
# The fields of `Exterior` and of `Observers` are consistent

Time line `M = ℝ`, `J = ≤`, `I = <`, `Σ = {0}`. This is not a model of gravity. With everything visible, (H1)
holds and (EX) fails. With `V = (-∞, 1)`, (EX) holds and `F` is not empty.

`plane` is the two-dimensional Minkowski plane in null coordinates `(u, v)`, with `Σ = {u + v = 0}`, `y = e^{-v}`,
`N = ∂_u`, and `X = ∂_u + ∂_v`. The sphere of directions is one point, and the area is trivial.
-/

open Set Filter Topology MeasureTheory
open scoped NNReal

namespace Horizon.Example

lemma sup_eq {p : ℝ} (hp : 0 ≤ p) :
    sSup ((fun _ : ℝ => (0 : ℝ)) '' {z : ℝ | z ≤ p ∧ z ∈ ({0} : Set ℝ)}) = 0 := by
  have : ({z : ℝ | z ≤ p ∧ z ∈ ({0} : Set ℝ)}).Nonempty := ⟨0, hp, rfl⟩
  rw [this.image_const, csSup_singleton]

/-- The time line with visible region `V`. -/
noncomputable def line (V : Set ℝ) (hV : IsOpen V) (hV' : IsLowerSet V) : Exterior ℝ where
  J p q := p ≤ q
  I p q := p < q
  Sig := {0}
  J_refl := le_refl
  J_trans := le_trans
  J_antisymm := le_antisymm
  J_closed := isClosed_le continuous_fst continuous_snd
  I_J := le_of_lt
  I_of_I_J := lt_of_lt_of_le
  I_future_open _ := isOpen_Ioi
  I_past_open _ := isOpen_Iio
  mem_closure_past p := by
    change p ∈ closure (Iio p); rw [closure_Iio]; exact le_refl p
  future_nonempty p := ⟨p + 1, lt_add_one p⟩
  Sig_closed := isClosed_singleton
  past_compact p := by
    have : {q : ℝ | q ≤ p ∧ ∃ z ∈ ({0} : Set ℝ), z ≤ q} = Icc 0 p := by ext; simp [and_comm]
    rw [this]; exact isCompact_Icc
  r _ := 0
  r_cont := continuousOn_const
  r_proper c := ((finite_singleton (0 : ℝ)).subset (t := {z | z ∈ ({0} : Set ℝ) ∧ (0 : ℝ) ≤ c}) fun _ h => h.1).isCompact
  rho_cont := by
    refine (continuousOn_const (c := (0 : ℝ))).congr fun p hp => ?_
    obtain ⟨z, rfl, hzp⟩ := hp
    exact sup_eq hzp
  limit_curve K p hK hKS hp hno := by
    have hK0 : ∀ z ∈ K, z = 0 := fun z hz => hKS hz
    have h0 : (0 : ℝ) ∈ K := by
      obtain ⟨z, hz, -⟩ := hp 0; exact hK0 z hz ▸ hz
    have hpos : ∀ n, 0 ≤ p n := fun n => by
      obtain ⟨z, hz, h⟩ := hp n; exact hK0 z hz ▸ h
    refine ⟨fun t => t, ⟨NNReal.continuous_coe, fun s t h => NNReal.coe_le_coe.2 h, fun x hx =>
      not_tendsto_nhds_of_tendsto_atTop (NNReal.tendsto_coe_atTop.2 tendsto_id) x hx⟩,
      fun t U hU => ?_⟩
    have : ∃ᶠ n in atTop, (t : ℝ) ≤ p n := by
      intro hev
      have hev' : ∃ᶠ n in atTop, p n ∈ Icc (0 : ℝ) t :=
        (hev.mono fun n hn => ⟨hpos n, (not_le.1 hn).le⟩).frequently
      obtain ⟨x, -, hx⟩ := isCompact_Icc.exists_mapClusterPt_of_frequently hev'
      exact hno x hx
    exact this.mono fun n hn => ⟨t, mem_of_mem_nhds hU, ⟨0, h0, t.2⟩, hn⟩
  V := V
  V_open := hV
  V_past h hq := hV' h hq

/-- Everything visible: (H1) holds and (EX) fails. -/
theorem h1_not_ex : (line univ isOpen_univ isLowerSet_univ).H1 ∧
    ¬ (line univ isOpen_univ isLowerSet_univ).EX := by
  have hF : (line univ isOpen_univ isLowerSet_univ).F = ∅ := by
    ext; simp [Exterior.F, line]
  have h1 : (line univ isOpen_univ isLowerSet_univ).H1 := fun c => by
    simp [Exterior.H, hF]
  refine ⟨h1, fun h => ?_⟩
  obtain ⟨t, ht⟩ := Exterior.ex_iff.1 h (fun t : ℝ≥0 => (t : ℝ)) 0
    ⟨⟨NNReal.continuous_coe, fun s t h => NNReal.coe_le_coe.2 h, fun x hx =>
      not_tendsto_nhds_of_tendsto_atTop (NNReal.tendsto_coe_atTop.2 tendsto_id) x hx⟩,
      fun t => ⟨⟨0, rfl, t.2⟩, (sup_eq t.2).le⟩⟩
  simp [hF] at ht

/-- Only `(-∞, 1)` visible: (EX) holds, and the black region is not empty. -/
theorem ex_and_black : (line (Iio 1) isOpen_Iio (IsLowerSet.Iio 1)).EX ∧
    (line (Iio 1) isOpen_Iio (IsLowerSet.Iio 1)).F.Nonempty := by
  have hF : ∀ x : ℝ, 1 ≤ x → x ∈ (line (Iio 1) isOpen_Iio (IsLowerSet.Iio 1)).F := fun x hx =>
    ⟨⟨0, rfl, zero_le_one.trans hx⟩, not_lt.2 hx⟩
  refine ⟨fun c => (isCompact_Icc (a := (0 : ℝ)) (b := 1)).of_isClosed_subset
    (Exterior.isClosed_E c) ?_, 1, hF 1 le_rfl⟩
  rintro x ⟨⟨⟨z, rfl, hx⟩, -⟩, hxF⟩
  refine ⟨hx, not_lt.1 fun h => hxF (mem_interior.2 ⟨Ioi 1, fun y hy => hF y (le_of_lt hy), isOpen_Ioi, h⟩)⟩

/-- The Minkowski plane with all fields of `Observers`. -/
noncomputable def plane : Observers (ℝ × ℝ) Unit (Measure.dirac ()) where
  J p q := p.1 ≤ q.1 ∧ p.2 ≤ q.2
  I p q := p.1 < q.1 ∧ p.2 < q.2
  Sig := {p | p.1 + p.2 = 0}
  J_refl _ := ⟨le_rfl, le_rfl⟩
  J_trans h h' := ⟨h.1.trans h'.1, h.2.trans h'.2⟩
  J_antisymm h h' := Prod.ext (le_antisymm h.1 h'.1) (le_antisymm h.2 h'.2)
  J_closed :=
    (isClosed_le (f := fun x : (ℝ × ℝ) × (ℝ × ℝ) => x.1.1) (g := fun x => x.2.1) (by fun_prop)
      (by fun_prop)).inter (isClosed_le (f := fun x : (ℝ × ℝ) × (ℝ × ℝ) => x.1.2) (g := fun x => x.2.2)
      (by fun_prop) (by fun_prop))
  I_J h := ⟨h.1.le, h.2.le⟩
  I_of_I_J h h' := ⟨h.1.trans_le h'.1, h.2.trans_le h'.2⟩
  I_future_open p := (isOpen_Ioi (a := p.1)).prod (isOpen_Ioi (a := p.2))
  I_past_open p := (isOpen_Iio (a := p.1)).prod (isOpen_Iio (a := p.2))
  mem_closure_past p := by
    change p ∈ closure (Iio p.1 ×ˢ Iio p.2)
    rw [closure_prod_eq, closure_Iio, closure_Iio]; exact ⟨le_refl p.1, le_refl p.2⟩
  future_nonempty p := ⟨(p.1 + 1, p.2 + 1), lt_add_one _, lt_add_one _⟩
  Sig_closed := isClosed_eq (by fun_prop) (by fun_prop)
  past_compact p := by
    have h : {q : ℝ × ℝ | (q.1 ≤ p.1 ∧ q.2 ≤ p.2) ∧ ∃ z ∈ {z : ℝ × ℝ | z.1 + z.2 = 0}, z.1 ≤ q.1 ∧ z.2 ≤ q.2}
        = (Icc (-p.2) p.1 ×ˢ Icc (-p.1) p.2) ∩ {q | 0 ≤ q.1 + q.2} := by
      ext q; constructor
      · rintro ⟨⟨h1, h2⟩, z, hz, h3, h4⟩
        have hz : z.1 + z.2 = 0 := hz
        exact ⟨⟨⟨by linarith, h1⟩, by linarith, h2⟩, show 0 ≤ q.1 + q.2 by linarith⟩
      · rintro ⟨⟨⟨_, h1⟩, _, h2⟩, h3⟩
        have h3 : 0 ≤ q.1 + q.2 := h3
        exact ⟨⟨h1, h2⟩, (q.1, -q.1), by simp, le_rfl, by simp only; linarith⟩
    rw [h]
    exact (isCompact_Icc.prod isCompact_Icc).inter_right (isClosed_le (by fun_prop) (by fun_prop))
  I_of_J_I h h' := ⟨h.1.trans_lt h'.1, h.2.trans_lt h'.2⟩
  achronal x hx z hz h := by
    have hx : x.1 + x.2 = 0 := hx
    have hz : z.1 + z.2 = 0 := hz
    linarith [h.1, h.2]
  Sig_conn := by
    have : {p : ℝ × ℝ | p.1 + p.2 = 0} = range fun t : ℝ => (t, -t) := by
      ext p; constructor
      · intro h; exact ⟨p.1, Prod.ext rfl (by have : p.1 + p.2 = 0 := h; simp only; linarith)⟩
      · rintro ⟨t, rfl⟩; simp
    rw [this]; exact isPreconnected_range (by fun_prop)
  y p := Real.exp (-p.2)
  u p := p.1
  y₀ := 2
  y₀_pos := two_pos
  y_pos _ _ := Real.exp_pos _
  y_cont := by fun_prop
  y_anti _ h := Real.exp_le_exp.2 (neg_le_neg h.2)
  u_below a ha := ⟨Real.log a, fun p hpD hp _ => by
    obtain ⟨z, hz, h1, h2⟩ := hpD
    have hz : z.1 + z.2 = 0 := hz
    have := (Real.log_le_log ha hp).trans_eq (Real.log_exp _)
    linarith⟩
  obs ε p s := (p.1 + (1 + ε) * s, p.2 + ε * s)
  foot ε p := (p.1 - (1 + ε) * ((p.1 + p.2) / (1 + 2 * ε)), p.2 - ε * ((p.1 + p.2) / (1 + 2 * ε)))
  obs_zero _ _ _ _ := by simp
  obs_chron ε hε _ _ s t h := by
    have h : (s : ℝ) < t := h
    exact ⟨by simp only; nlinarith [hε.1], by simp only; nlinarith [hε.1]⟩
  obs_cont _ _ _ _ := by fun_prop
  obs_cont_start _ _ _ := by fun_prop
  foot_obs ε hε x hx s := by
    have hx : x.1 + x.2 = 0 := hx
    have h0 : 1 + 2 * ε ≠ 0 := by linarith [hε.1]
    have h : (x.1 + (1 + ε) * s + (x.2 + ε * s)) / (1 + 2 * ε) = s := by
      rw [div_eq_iff h0]; linear_combination hx
    simp only [h]; ext <;> simp
  foot_mem ε hε p _ := by
    have h0 : 1 + 2 * ε ≠ 0 := by linarith [hε.1]
    change _ - _ + (_ - _) = (0 : ℝ)
    linear_combination -(div_mul_cancel₀ (p.1 + p.2) h0)
  obs_foot ε hε p hp := by
    obtain ⟨z, hz, h1, h2⟩ := hp
    have hz : z.1 + z.2 = 0 := hz
    exact ⟨⟨(p.1 + p.2) / (1 + 2 * ε), div_nonneg (by linarith) (by linarith [hε.1])⟩, by
      ext <;> exact sub_add_cancel _ _⟩
  foot_cont := by
    have h0 : ∀ x ∈ Icc (0 : ℝ) 1 ×ˢ {q : ℝ × ℝ | ∃ z ∈ {p : ℝ × ℝ | p.1 + p.2 = 0}, z.1 ≤ q.1 ∧ z.2 ≤ q.2},
        1 + 2 * x.1 ≠ 0 := fun x hx => by linarith [hx.1.1]
    exact ContinuousOn.prodMk
      ((by fun_prop : Continuous fun x : ℝ × ℝ × ℝ => x.2.1).continuousOn.sub
        ((by fun_prop : Continuous fun x : ℝ × ℝ × ℝ => 1 + x.1).continuousOn.mul
          ((by fun_prop : Continuous fun x : ℝ × ℝ × ℝ => x.2.1 + x.2.2).continuousOn.div
            (by fun_prop : Continuous fun x : ℝ × ℝ × ℝ => 1 + 2 * x.1).continuousOn h0)))
      ((by fun_prop : Continuous fun x : ℝ × ℝ × ℝ => x.2.2).continuousOn.sub
        ((by fun_prop : Continuous fun x : ℝ × ℝ × ℝ => x.1).continuousOn.mul
          ((by fun_prop : Continuous fun x : ℝ × ℝ × ℝ => x.2.1 + x.2.2).continuousOn.div
            (by fun_prop : Continuous fun x : ℝ × ℝ × ℝ => 1 + 2 * x.1).continuousOn h0)))
  C := 1
  C_nonneg := zero_le_one
  drift ε hε x _ s t h _ := by
    have h : (s : ℝ) ≤ t := h
    simp only [Real.log_exp]
    nlinarith [mul_nonneg (mul_nonneg hε.1.le hε.1.le) (sub_nonneg.2 h)]
  dir _ := ()
  dir_foot _ _ _ := rfl
  dir_surj a ha _ _ := ⟨(Real.log a, -Real.log a), by simp, by simp [Real.exp_log ha], rfl⟩
  σ_ne := by simp
  area _ _ := ⊤
  c₀ := 1
  c₀_pos := one_pos
  area_ge a ha _ _ _ := by
    rw [ENNReal.mul_top (by simpa using ha.ne')]; exact le_top

end Horizon.Example

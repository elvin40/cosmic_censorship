import Certificates.ConeDiff
import Certificates.SmallData

/-! # Existence and uniqueness for small data, by contraction

Unknown: `u = (K, h_i)` as a bounded continuous function on the plane, constant outside the triangle.
Set `S`: `|K| ≤ 1` and each `h_i(y,·)` Lipschitz with constant `Λ`. The integrated equations define a map of
`S` to itself, and it halves distances when `37500 N Λ ≤ 1/2`. The fixed point is differentiable in the
label `v` because `e^{−K} h_i` has an explicit integral formula. -/

open MeasureTheory Set Filter Topology intervalIntegral BoundedContinuousFunction

namespace Certificates

variable {ι : Type*} [Fintype ι]

/-! ## Continuity of functions built from integrals over cones -/

theorem par_prim {f : ℝ → ℝ → ℝ} (hf : Continuous (Function.uncurry f)) :
    Continuous fun p : ℝ × ℝ => ∫ t in (0 : ℝ)..p.2, f p.1 t :=
  continuous_parametric_primitive_of_continuous (μ := volume) (X := ℝ) (a₀ := 0) hf

theorem diag_cont {F : ℝ × ℝ → ℝ} (hF : Continuous F) : Continuous fun p : ℝ × ℝ => F (p.1, p.1) :=
  hF.comp (continuous_fst.prodMk continuous_fst)
theorem flip_cont {F : ℝ × ℝ → ℝ} (hF : Continuous F) : Continuous fun p : ℝ × ℝ => F (p.2, p.1) :=
  hF.comp (continuous_snd.prodMk continuous_fst)

/-- `∫_y^v f(y,w) dw` is jointly continuous. -/
theorem prim2 {f : ℝ → ℝ → ℝ} (hf : Continuous fun p : ℝ × ℝ => f p.1 p.2) :
    Continuous fun p : ℝ × ℝ => ∫ w in p.1..p.2, f p.1 w := by
  have hf' : Continuous (Function.uncurry f) := hf
  have a : Continuous fun p : ℝ × ℝ => ∫ t in (0 : ℝ)..p.2, f p.1 t := par_prim hf'
  have b : Continuous fun p : ℝ × ℝ => ∫ t in (0 : ℝ)..p.1, f p.1 t := by
    have b := diag_cont a
    dsimp only at b; exact b
  have e : (fun p : ℝ × ℝ => ∫ w in p.1..p.2, f p.1 w)
      = fun p => (∫ t in (0 : ℝ)..p.2, f p.1 t) - ∫ t in (0 : ℝ)..p.1, f p.1 t := by
    ext p
    have c : Continuous (f p.1) := hf.comp (by fun_prop : Continuous fun w : ℝ => (p.1, w))
    rw [eq_sub_iff_add_eq']
    exact integral_add_adjacent_intervals (c.intervalIntegrable _ _) (c.intervalIntegrable _ _)
  rw [e]; exact a.sub b

/-- Extension by `0` below the diagonal. -/
noncomputable def ex0 (l : ℝ × ℝ → ℝ) (p : ℝ × ℝ) : ℝ := if p.1 < p.2 then l p else 0

def Upp : Set (ℝ × ℝ) := {p | p.1 < p.2}

theorem Upp_open : IsOpen Upp := isOpen_lt continuous_fst continuous_snd

theorem ex0_eq (l : ℝ × ℝ → ℝ) {p : ℝ × ℝ} (h : p.1 < p.2) : ex0 l p = l p := if_pos h

/-- The extension is continuous if `l` tends to zero at the diagonal. -/
theorem ex0_cont {l : ℝ × ℝ → ℝ} (hl : ContinuousOn l Upp) {c : ℝ}
    (hb : ∀ p : ℝ × ℝ, p.1 < p.2 → p.2 ≤ p.1 + 1 → |l p| ≤ c * (p.2 - p.1)) : Continuous (ex0 l) := by
  rw [continuous_iff_continuousAt]
  intro p
  rcases lt_trichotomy p.1 p.2 with h | h | h
  · refine (hl.continuousAt (Upp_open.mem_nhds h)).congr ?_
    filter_upwards [Upp_open.mem_nhds h] with q hq
    exact (ex0_eq l hq).symm
  · have e : ex0 l p = 0 := if_neg (by rw [h]; exact lt_irrefl _)
    unfold ContinuousAt
    rw [e]
    have t : Tendsto (fun q : ℝ × ℝ => |c| * |q.2 - q.1|) (𝓝 p) (𝓝 0) := by
      have : Continuous fun q : ℝ × ℝ => |c| * |q.2 - q.1| := by fun_prop
      have := this.tendsto p
      rwa [h, sub_self, abs_zero, mul_zero] at this
    refine squeeze_zero_norm' ?_ t
    have o : IsOpen {q : ℝ × ℝ | q.2 < q.1 + 1} := isOpen_lt continuous_snd (by fun_prop)
    filter_upwards [o.mem_nhds (show p.2 < p.1 + 1 by linarith)] with q hq
    have hq : q.2 < q.1 + 1 := hq
    by_cases hq1 : q.1 < q.2
    · rw [ex0_eq l hq1, abs_of_pos (by linarith : 0 < q.2 - q.1)]
      refine (hb q hq1 hq.le).trans ?_
      have : 0 ≤ q.2 - q.1 := by linarith
      gcongr; exact le_abs_self c
    · rw [show ex0 l q = 0 from if_neg hq1, norm_zero]; positivity
  · have o : IsOpen {q : ℝ × ℝ | q.2 < q.1} := isOpen_lt continuous_snd continuous_fst
    refine (continuousAt_const (y := (0 : ℝ))).congr ?_
    filter_upwards [o.mem_nhds h] with q hq
    exact (if_neg (not_lt.2 (le_of_lt hq))).symm

/-- Jointly continuous unknowns in the class of `ConeData`. -/
structure Unk (k : ℝ → ℝ → ℝ) (η : ℝ → ι → ℝ → ℝ) (Λ : ℝ) : Prop where
  kc : Continuous fun p : ℝ × ℝ => k p.1 p.2
  ηc : ∀ i, Continuous fun p : ℝ × ℝ => η p.1 i p.2
  cd : ∀ y, ConeData (k y) (η y) Λ

variable {k : ℝ → ℝ → ℝ} {η : ℝ → ι → ℝ → ℝ} {Λ : ℝ}

section unk
variable (U : Unk k η Λ)
include U

theorem Unk.ec : Continuous fun p : ℝ × ℝ => Real.exp (-k p.1 p.2) := Real.continuous_exp.comp U.kc.neg

theorem Unk.rc : Continuous fun p : ℝ × ℝ => rr (k p.1) p.1 p.2 :=
  prim2 (f := fun y w => Real.exp (-k y w)) U.ec

theorem Unk.rne : ∀ p ∈ Upp, rr (k p.1) p.1 p.2 ≠ 0 := fun p hp => ((U.cd p.1).r_pos hp).ne'

theorem Unk.tc (i : ι) : ContinuousOn (fun p : ℝ × ℝ => tt (k p.1) (η p.1 i) p.1 p.2) Upp :=
  (U.ηc i).continuousOn.sub ((prim2 (f := fun y w => η y i w * Real.exp (-k y w))
    ((U.ηc i).mul U.ec)).continuousOn.div U.rc.continuousOn U.rne)

theorem Unk.T2c : ContinuousOn (fun p : ℝ × ℝ => T2 (k p.1) (η p.1) p.1 p.2) Upp :=
  continuousOn_finsetSum _ fun i _ => (U.tc i).pow 2

theorem Unk.Lc : ContinuousOn (fun p : ℝ × ℝ => LL (k p.1) (η p.1) p.1 p.2) Upp := by
  let l : ℝ × ℝ → ℝ := fun p => T2 (k p.1) (η p.1) p.1 p.2 * Real.exp (-k p.1 p.2) / rr (k p.1) p.1 p.2
  have c : Continuous (ex0 l) := ex0_cont ((U.T2c.mul U.ec.continuousOn).div U.rc.continuousOn U.rne)
    (c := 9 * (Fintype.card ι * Λ ^ 2)) fun p hp _ => (U.cd p.1).l_bd hp
  refine (prim2 (f := fun y w => ex0 l (y, w)) c).continuousOn.congr fun p hp => ?_
  have hp : p.1 < p.2 := hp
  refine integral_congr_ae (Eventually.of_forall fun z hz => ?_)
  rw [uIoc_of_le hp.le] at hz
  exact (ex0_eq l (show (p.1, z).1 < (p.1, z).2 from hz.1)).symm

theorem Unk.Ic : ContinuousOn (fun p : ℝ × ℝ => II (k p.1) (η p.1) p.1 p.2) Upp := by
  let l : ℝ × ℝ → ℝ := fun p => T2 (k p.1) (η p.1) p.1 p.2 * Real.exp (LL (k p.1) (η p.1) p.1 p.2)
    * Real.exp (-k p.1 p.2)
  have c : Continuous (ex0 l) := ex0_cont
    ((U.T2c.mul (Real.continuous_exp.comp_continuousOn U.Lc)).mul U.ec.continuousOn)
    (c := 9 * (Fintype.card ι * Λ ^ 2)) fun p hp h1 => ((U.cd p.1).i_bd hp h1).trans (by
      have a : 0 < p.2 - p.1 := by linarith
      have b : (p.2 - p.1) ^ 2 ≤ p.2 - p.1 := by nlinarith
      gcongr)
  refine (prim2 (f := fun y w => ex0 l (y, w)) c).continuousOn.congr fun p hp => ?_
  have hp : p.1 < p.2 := hp
  refine integral_congr_ae (Eventually.of_forall fun z hz => ?_)
  rw [uIoc_of_le hp.le] at hz
  exact (ex0_eq l (show (p.1, z).1 < (p.1, z).2 from hz.1)).symm

theorem Unk.Ac : ContinuousOn (fun p : ℝ × ℝ => AA (k p.1) (η p.1) p.1 p.2) Upp :=
  (((U.ec.comp (continuous_fst.prodMk continuous_fst)).continuousOn).div (U.rc.continuousOn.pow 2)
    fun p hp => pow_ne_zero 2 (U.rne p hp)).mul U.Ic

end unk

/-- The rate of `K`, extended by zero. -/
noncomputable def At (k : ℝ → ℝ → ℝ) (η : ℝ → ι → ℝ → ℝ) : ℝ × ℝ → ℝ :=
  ex0 fun p => AA (k p.1) (η p.1) p.1 p.2
/-- The rate of `h_i`, extended by zero. -/
noncomputable def Bt (k : ℝ → ℝ → ℝ) (η : ℝ → ι → ℝ → ℝ) (i : ι) : ℝ × ℝ → ℝ :=
  ex0 fun p => AA (k p.1) (η p.1) p.1 p.2 * tt (k p.1) (η p.1 i) p.1 p.2

theorem Unk.Atc (U : Unk k η Λ) : Continuous (At k η) :=
  ex0_cont U.Ac fun p hp h1 => (U.cd p.1).A_le hp h1

theorem Unk.Btc (U : Unk k η Λ) (i : ι) : Continuous (Bt k η i) :=
  ex0_cont (U.Ac.mul (U.tc i)) (c := 243 * (Fintype.card ι * Λ ^ 2) * Λ) fun p hp h1 => by
    have hL := (U.cd p.1).Λ_nonneg
    have a : 0 < p.2 - p.1 := by linarith
    rw [abs_mul]
    calc _ ≤ 243 * (Fintype.card ι * Λ ^ 2) * (p.2 - p.1) * (Λ * (p.2 - p.1)) := by
          have := (U.cd p.1).A_le hp h1; have := (U.cd p.1).t_le i hp; gcongr
      _ = 243 * (Fintype.card ι * Λ ^ 2) * Λ * (p.2 - p.1) * (p.2 - p.1) := by ring
      _ ≤ _ := mul_le_of_le_one_right (by positivity) (by linarith)

/-! ## The map -/

/-- Retraction of the plane to the triangle. -/
noncomputable def clampT (p : ℝ × ℝ) : ℝ × ℝ :=
  (max 0 (min p.1 1), max (max 0 (min p.1 1)) (min p.2 1))

theorem clampT_cont : Continuous clampT := by unfold clampT; fun_prop

theorem clampT_mem (p : ℝ × ℝ) : clampT p ∈ Tri :=
  ⟨le_max_left _ _, le_max_left _ _, max_le (max_le zero_le_one (min_le_right _ _)) (min_le_right _ _)⟩

theorem clampT_eq {p : ℝ × ℝ} (hp : p ∈ Tri) : clampT p = p := by
  obtain ⟨h0, h1, h2⟩ := hp
  have a : max 0 (min p.1 1) = p.1 := by rw [min_eq_left (h1.trans h2), max_eq_right h0]
  unfold clampT
  rw [a, min_eq_left h2, max_eq_right h1]

/-- Space of unknowns. -/
abbrev Sp (ι : Type*) [Fintype ι] := (ℝ × ℝ) →ᵇ (ℝ × (ι → ℝ))

def kO (u : Sp ι) (y w : ℝ) : ℝ := (u (y, w)).1
def ηO (u : Sp ι) (y : ℝ) (i : ι) (w : ℝ) : ℝ := (u (y, w)).2 i

/-- The admissible set. -/
def SS (ι : Type*) [Fintype ι] (Λ : ℝ) : Set (Sp ι) :=
  {u | (∀ p, |(u p).1| ≤ 1) ∧ ∀ y i w w', |(u (y, w)).2 i - (u (y, w')).2 i| ≤ Λ * |w - w'|}

theorem SS_closed (Λ : ℝ) : IsClosed (SS ι Λ) := by
  have ev : ∀ p, Continuous fun u : Sp ι => u p := fun p =>
    (continuous_apply p).comp BoundedContinuousFunction.continuous_coe
  unfold SS
  rw [setOf_and]
  refine IsClosed.inter ?_ ?_
  · simp only [setOf_forall]
    exact isClosed_iInter fun p => isClosed_le (continuous_fst.comp (ev p)).abs continuous_const
  · simp only [setOf_forall]
    exact isClosed_iInter fun y => isClosed_iInter fun i => isClosed_iInter fun w => isClosed_iInter fun w' =>
      isClosed_le (((continuous_apply i).comp (continuous_snd.comp (ev (y, w)))).sub
        ((continuous_apply i).comp (continuous_snd.comp (ev (y, w'))))).abs continuous_const

/-- Conditions on `Λ`. -/
structure SmallΛ (ι : Type*) [Fintype ι] (Λ : ℝ) : Prop where
  pos : 0 ≤ Λ
  le : Λ ≤ 1 / 200
  sq : Fintype.card ι * Λ ^ 2 ≤ (1 / 200) ^ 2
  lin : Fintype.card ι * Λ ≤ 1 / 75000

theorem unk_of (hΛ : SmallΛ ι Λ) {u : Sp ι} (hu : u ∈ SS ι Λ) : Unk (kO u) (ηO u) Λ where
  kc := continuous_fst.comp (u.continuous.comp (by fun_prop))
  ηc i := (continuous_apply i).comp (continuous_snd.comp (u.continuous.comp (by fun_prop)))
  cd y :=
    { kc := continuous_fst.comp (u.continuous.comp (by fun_prop))
      k1 := fun w => hu.1 (y, w)
      Λ0 := hΛ.pos
      lip := fun i w w' => hu.2 y i w w'
      small := by linarith [hΛ.le]
      smallN := by linarith [hΛ.sq] }

variable {h : ι → ℝ → ℝ} {L s : ℝ}

/-- The integrated equations. -/
noncomputable def Gm (h : ι → ℝ → ℝ) (s : ℝ) (u : Sp ι) (p : ℝ × ℝ) : ℝ × (ι → ℝ) :=
  (∫ x in (0 : ℝ)..(clampT p).1, At (kO u) (ηO u) (x, (clampT p).2),
    fun i => s * h i (clampT p).2 + ∫ x in (0 : ℝ)..(clampT p).1, Bt (kO u) (ηO u) i (x, (clampT p).2))

theorem line_int {l : ℝ × ℝ → ℝ} (hl : Continuous l) (v a b : ℝ) :
    IntervalIntegrable (fun x => l (x, v)) volume a b :=
  (hl.comp (continuous_id.prodMk continuous_const)).intervalIntegrable _ _

theorem prim_y {l : ℝ × ℝ → ℝ} (hl : Continuous l) : Continuous fun p : ℝ × ℝ => ∫ x in (0 : ℝ)..p.1, l (x, p.2) := by
  have a : Continuous fun p : ℝ × ℝ => ∫ x in (0 : ℝ)..p.2, l (x, p.1) := by
    have c : Continuous (Function.uncurry fun (v x : ℝ) => l (x, v)) :=
      hl.comp (continuous_snd.prodMk continuous_fst)
    exact par_prim c
  have b := flip_cont a
  dsimp only at b; exact b

theorem Gm_cont (hΛ : SmallΛ ι Λ) (hc : ∀ i, Continuous (h i)) {u : Sp ι} (hu : u ∈ SS ι Λ) :
    Continuous (Gm h s u) := by
  have U := unk_of hΛ hu
  exact ((prim_y U.Atc).comp clampT_cont).prodMk (continuous_pi fun i =>
    (continuous_const.mul ((hc i).comp (continuous_snd.comp clampT_cont))).add
      ((prim_y (U.Btc i)).comp clampT_cont))

theorem Gm_bdd (hΛ : SmallΛ ι Λ) (hc : ∀ i, Continuous (h i)) {u : Sp ι} (hu : u ∈ SS ι Λ) :
    ∃ C, ∀ p, ‖Gm h s u p‖ ≤ C := by
  obtain ⟨C, hC⟩ := Tri_compact.exists_bound_of_continuousOn (Gm_cont (s := s) hΛ hc hu).continuousOn
  refine ⟨C, fun p => ?_⟩
  have e : Gm h s u p = Gm h s u (clampT p) := by unfold Gm; rw [clampT_eq (clampT_mem p)]
  rw [e]; exact hC _ (clampT_mem p)

/-- Bound of an integral over `(0,y)` with `y ≤ 1`. -/
theorem int01 {l : ℝ → ℝ} {y C : ℝ} (h0 : 0 ≤ y) (h1 : y ≤ 1) (hC : 0 ≤ C) (hb : ∀ x ∈ Ioo 0 y, |l x| ≤ C) :
    |∫ x in (0 : ℝ)..y, l x| ≤ C := by
  rw [integral_of_le h0, integral_Ioc_eq_integral_Ioo]
  have := norm_setIntegral_le_of_norm_le_const (μ := volume) (s := Ioo 0 y) (C := C) (f := l) (by simp) hb
  refine this.trans ?_
  simp only [measureReal_def, Real.volume_Ioo, sub_zero, ENNReal.toReal_ofReal h0]
  exact mul_le_of_le_one_right hC h1

theorem Gm_maps (hΛ : SmallΛ ι Λ) (D : ∀ i, Data (h i) L) (hs : |s| * L ≤ Λ / 2) {u : Sp ι} (hu : u ∈ SS ι Λ) :
    (∀ p, |(Gm h s u p).1| ≤ 1) ∧
      ∀ y i w w', |(Gm h s u (y, w)).2 i - (Gm h s u (y, w')).2 i| ≤ Λ * |w - w'| := by
  have U := unk_of hΛ hu
  have N0 : (0 : ℝ) ≤ Fintype.card ι := Nat.cast_nonneg _
  have h1 := hΛ.le; have h2 := hΛ.sq; have h0 := hΛ.pos
  constructor
  · intro p
    obtain ⟨a0, a1, a2⟩ := clampT_mem p
    refine int01 a0 (a1.trans a2) zero_le_one fun x hx => ?_
    have hxv : x < (clampT p).2 := hx.2.trans_le a1
    rw [At, ex0_eq _ (show (x, (clampT p).2).1 < (x, (clampT p).2).2 from hxv)]
    refine ((U.cd x).A_le hxv (by linarith [hx.1])).trans ?_
    have : 0 ≤ (clampT p).2 - x := by linarith
    have : (clampT p).2 - x ≤ 1 := by linarith [hx.1]
    calc _ ≤ (243 : ℝ) * (1 / 200) ^ 2 * 1 := by gcongr
      _ ≤ 1 := by norm_num
  · intro y i w w'
    obtain ⟨a0, a1, a2⟩ := clampT_mem (y, w)
    obtain ⟨b0, b1, b2⟩ := clampT_mem (y, w')
    have ey : (clampT (y, w)).1 = (clampT (y, w')).1 := rfl
    have ew : |(clampT (y, w)).2 - (clampT (y, w')).2| ≤ |w - w'| := clamp_lip _ w w'
    set c := (clampT (y, w)).1 with hc
    set v := (clampT (y, w)).2 with hv
    set v' := (clampT (y, w')).2 with hv'
    rw [← ey] at b0 b1
    have cB := U.Btc i
    have e : (Gm h s u (y, w)).2 i - (Gm h s u (y, w')).2 i = s * (h i v - h i v')
        + ∫ x in (0 : ℝ)..c, (Bt (kO u) (ηO u) i (x, v) - Bt (kO u) (ηO u) i (x, v')) := by
      rw [integral_sub (line_int cB _ _ _) (line_int cB _ _ _)]
      show (s * h i v + ∫ x in (0 : ℝ)..c, Bt (kO u) (ηO u) i (x, v))
        - (s * h i v' + ∫ x in (0 : ℝ)..c, Bt (kO u) (ηO u) i (x, v')) = _
      ring
    rw [e]
    have p1 : |s * (h i v - h i v')| ≤ Λ / 2 * |v - v'| := by
      rw [abs_mul]
      calc _ ≤ |s| * (L * |v - v'|) := by
            have := (D i).lip v ⟨a0.trans a1, a2⟩ v' ⟨b0.trans b1, b2⟩; gcongr
        _ = |s| * L * |v - v'| := by ring
        _ ≤ _ := by gcongr
    have p2 : |∫ x in (0 : ℝ)..c, (Bt (kO u) (ηO u) i (x, v) - Bt (kO u) (ηO u) i (x, v'))|
        ≤ Λ / 2 * |v - v'| := by
      refine int01 a0 (a1.trans a2) (by positivity) fun x hx => ?_
      have x1 : x < v := hx.2.trans_le a1
      have x2 : x < v' := hx.2.trans_le b1
      rw [Bt, ex0_eq _ (show (x, v).1 < (x, v).2 from x1), ex0_eq _ (show (x, v').1 < (x, v').2 from x2)]
      refine ((U.cd x).At_lip i x2 x1 (by linarith [hx.1]) (by linarith [hx.1])).trans ?_
      have q : 7047 * (Fintype.card ι * Λ ^ 3) = 7047 * (Fintype.card ι * Λ ^ 2) * Λ := by ring
      rw [q]
      have : 7047 * (Fintype.card ι * Λ ^ 2) ≤ 1 / 2 := by linarith
      calc _ ≤ 1 / 2 * Λ * |v - v'| := by gcongr
        _ = _ := by ring
    calc _ ≤ Λ / 2 * |v - v'| + Λ / 2 * |v - v'| := (abs_add_le _ _).trans (add_le_add p1 p2)
      _ = Λ * |v - v'| := by ring
      _ ≤ _ := by gcongr

/-- The map on the admissible set. -/
noncomputable def Φ (hΛ : SmallΛ ι Λ) (D : ∀ i, Data (h i) L) (hs : |s| * L ≤ Λ / 2) (u : SS ι Λ) : SS ι Λ :=
  ⟨BoundedContinuousFunction.ofNormedAddCommGroup (Gm h s u.1) (Gm_cont hΛ (fun i => (D i).cont) u.2)
    (Gm_bdd (s := s) hΛ (fun i => (D i).cont) u.2).choose
    (Gm_bdd (s := s) hΛ (fun i => (D i).cont) u.2).choose_spec, Gm_maps hΛ D hs u.2⟩

theorem Φ_apply (hΛ : SmallΛ ι Λ) (D : ∀ i, Data (h i) L) (hs : |s| * L ≤ Λ / 2) (u : SS ι Λ) (p : ℝ × ℝ) :
    (Φ hΛ D hs u).1 p = Gm h s u.1 p := rfl

theorem Φ_contr (hΛ : SmallΛ ι Λ) (D : ∀ i, Data (h i) L) (hs : |s| * L ≤ Λ / 2) :
    ContractingWith (1 / 2) (Φ hΛ D hs) := by
  refine ⟨by norm_num, LipschitzWith.of_dist_le_mul fun u u' => ?_⟩
  have U := unk_of hΛ u.2
  have U' := unk_of hΛ u'.2
  set e := dist u.1 u'.1 with he
  have e0 : 0 ≤ e := dist_nonneg
  have de : ∀ p, dist (u.1 p) (u'.1 p) ≤ e := fun p => BoundedContinuousFunction.dist_coe_le_dist p
  have dk : ∀ y w, |kO u.1 y w - kO u'.1 y w| ≤ e := fun y w => (le_max_left _ _).trans (de (y, w))
  have dη : ∀ y i w, |ηO u.1 y i w - ηO u'.1 y i w| ≤ e := fun y i w =>
    ((dist_le_pi_dist (u.1 (y, w)).2 (u'.1 (y, w)).2 i).trans (le_max_right _ _)).trans (de (y, w))
  have q : 37500 * (Fintype.card ι * Λ) * e ≤ 1 / 2 * e := by
    have := hΛ.lin; gcongr; linarith
  show dist (Φ hΛ D hs u).1 (Φ hΛ D hs u').1 ≤ _
  rw [show ((1 / 2 : NNReal) : ℝ) = 1 / 2 by norm_num]
  refine (BoundedContinuousFunction.dist_le (by positivity)).2 fun p => ?_
  obtain ⟨a0, a1, a2⟩ := clampT_mem p
  rw [Φ_apply, Φ_apply, Prod.dist_eq]
  refine max_le ?_ ((dist_pi_le_iff (by positivity)).2 fun i => ?_)
  · rw [Real.dist_eq]
    unfold Gm
    dsimp only
    rw [← integral_sub (line_int U.Atc _ _ _) (line_int U'.Atc _ _ _)]
    refine (int01 a0 (a1.trans a2) (by positivity) fun x hx => ?_)
    have x1 : x < (clampT p).2 := hx.2.trans_le a1
    simp only [At]
    rw [ex0_eq _ (show (x, (clampT p).2).1 < (x, (clampT p).2).2 from x1), ex0_eq _ (show (x, (clampT p).2).1 < (x, (clampT p).2).2 from x1)]
    exact (d_AA (U.cd x) (U'.cd x) e0 (dk x) (dη x) x1 (by linarith [hx.1])).trans q
  · rw [Real.dist_eq]
    unfold Gm
    dsimp only
    rw [add_sub_add_left_eq_sub, ← integral_sub (line_int (U.Btc i) _ _ _) (line_int (U'.Btc i) _ _ _)]
    refine (int01 a0 (a1.trans a2) (by positivity) fun x hx => ?_)
    have x1 : x < (clampT p).2 := hx.2.trans_le a1
    simp only [Bt]
    rw [ex0_eq _ (show (x, (clampT p).2).1 < (x, (clampT p).2).2 from x1), ex0_eq _ (show (x, (clampT p).2).1 < (x, (clampT p).2).2 from x1)]
    exact (d_At (U.cd x) (U'.cd x) e0 (dk x) (dη x) i x1 (by linarith [hx.1])).trans q

/-! ## Regularity in the label `v` -/

/-- Pairs `0 ≤ x < v ≤ 1`. -/
def Low1 : Set (ℝ × ℝ) := {p | 0 ≤ p.1 ∧ p.1 < p.2 ∧ p.2 ≤ 1}

/-- `∫_0^y g(x,v) dx` is continuous on the triangle if `g` is bounded and continuous below the diagonal. -/
theorem tri_int_cont {g : ℝ × ℝ → ℝ} {c : ℝ} (hg : ContinuousOn g Low1) (hb : ∀ p ∈ Low1, |g p| ≤ c) :
    ContinuousOn (fun p : ℝ × ℝ => ∫ x in (0 : ℝ)..p.1, g (x, p.2)) Tri := by
  let F : ℝ × ℝ → ℝ → ℝ := fun p => (Iio p.1).indicator fun x => g (x, p.2)
  have eF : ∀ p ∈ Tri, ∫ x in (0 : ℝ)..p.1, g (x, p.2) = ∫ x in Ioo (0 : ℝ) 1, F p x := fun p hp => by
    rw [integral_of_le hp.1, integral_Ioc_eq_integral_Ioo, setIntegral_indicator measurableSet_Iio]
    congr 2; ext x
    exact ⟨fun hx => ⟨⟨hx.1, hx.2.trans_le (hp.2.1.trans hp.2.2)⟩, hx.2⟩, fun hx => ⟨hx.1.1, hx.2⟩⟩
  refine ContinuousOn.congr ?_ eF
  intro p₀ hp₀
  refine continuousWithinAt_of_dominated (bound := fun _ => |c|) ?_ ?_ (integrable_const _) ?_
  · filter_upwards [self_mem_nhdsWithin] with p hp
    rw [aestronglyMeasurable_indicator_iff measurableSet_Iio, Measure.restrict_restrict measurableSet_Iio]
    refine ContinuousOn.aestronglyMeasurable ?_ (measurableSet_Iio.inter measurableSet_Ioo)
    exact hg.comp (by fun_prop) fun x hx => ⟨hx.2.1.le, lt_of_lt_of_le hx.1 hp.2.1, hp.2.2⟩
  · filter_upwards [self_mem_nhdsWithin] with p hp
    refine (ae_restrict_iff' measurableSet_Ioo).2 (Eventually.of_forall fun x hx => ?_)
    by_cases h : x < p.1
    · rw [show F p x = g (x, p.2) from indicator_of_mem (mem_Iio.2 h) _]
      exact (hb (x, p.2) ⟨hx.1.le, h.trans_le hp.2.1, hp.2.2⟩).trans (le_abs_self c)
    · rw [show F p x = 0 from indicator_of_notMem (fun h' => h h') _, norm_zero]; positivity
  · have ne : ∀ᵐ x ∂(volume.restrict (Ioo (0 : ℝ) 1)), x ≠ p₀.1 := by
      refine ae_restrict_of_ae ?_
      filter_upwards [measure_eq_zero_iff_ae_notMem.1 (measure_singleton (μ := volume) p₀.1)] with x hx
      simpa using hx
    filter_upwards [ne, ae_restrict_mem measurableSet_Ioo] with x hx hx0
    rcases lt_or_gt_of_ne hx with h | h
    · have o : ∀ᶠ p in 𝓝[Tri] p₀, x < p.1 :=
        nhdsWithin_le_nhds ((isOpen_lt continuous_const continuous_fst).mem_nhds h)
      have m : (x, p₀.2) ∈ Low1 := ⟨hx0.1.le, h.trans_le hp₀.2.1, hp₀.2.2⟩
      have t : Tendsto (fun p : ℝ × ℝ => (x, p.2)) (𝓝[Tri] p₀) (𝓝[Low1] (x, p₀.2)) := by
        refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
        · exact ((by fun_prop : Continuous fun p : ℝ × ℝ => (x, p.2)).tendsto p₀).mono_left nhdsWithin_le_nhds
        · filter_upwards [o, self_mem_nhdsWithin] with p hp hpT
          exact ⟨hx0.1.le, hp.trans_le hpT.2.1, hpT.2.2⟩
      have g0 : Tendsto (fun p : ℝ × ℝ => g (x, p.2)) (𝓝[Tri] p₀) (𝓝 (g (x, p₀.2))) := (hg _ m).tendsto.comp t
      show Tendsto (fun p => F p x) _ (𝓝 (F p₀ x))
      rw [show F p₀ x = g (x, p₀.2) from indicator_of_mem (mem_Iio.2 h) _]
      refine g0.congr' ?_
      filter_upwards [o] with p hp
      exact (indicator_of_mem (mem_Iio.2 hp) (fun x => g (x, p.2))).symm
    · have o : ∀ᶠ p in 𝓝[Tri] p₀, p.1 < x :=
        nhdsWithin_le_nhds ((isOpen_lt continuous_fst continuous_const).mem_nhds h)
      show Tendsto (fun p => F p x) _ (𝓝 (F p₀ x))
      rw [show F p₀ x = 0 from indicator_of_notMem (fun h' => lt_asymm h h') _]
      refine tendsto_const_nhds.congr' ?_
      filter_upwards [o] with p hp
      exact (indicator_of_notMem (fun h' => lt_asymm hp h') (fun x => g (x, p.2))).symm

/-- Differentiation under `∫_0^y` with one-sided derivatives. -/
theorem deriv_under {F F' : ℝ → ℝ → ℝ} {y v₀ C : ℝ} (h0 : 0 ≤ y) (hv : v₀ ∈ Icc y 1)
    (hd : ∀ x ∈ Ioo 0 y, ∀ v ∈ Icc y 1, HasDerivWithinAt (F x) (F' x v) (Icc y 1) v)
    (hb : ∀ x ∈ Ioo 0 y, ∀ v ∈ Icc y 1, |F' x v| ≤ C)
    (hi : ∀ v ∈ Icc y 1, IntervalIntegrable (fun x => F x v) volume 0 y) :
    HasDerivWithinAt (fun v => ∫ x in (0 : ℝ)..y, F x v) (∫ x in (0 : ℝ)..y, F' x v₀) (Icc y 1) v₀ := by
  rw [hasDerivWithinAt_iff_tendsto_slope]
  have e : ∀ v ∈ Icc y 1 \ {v₀}, ∫ x in Ioo 0 y, _root_.slope (F x) v₀ v
      = _root_.slope (fun v => ∫ x in (0 : ℝ)..y, F x v) v₀ v := fun v hv' => by
    simp only [slope_def_field]
    rw [MeasureTheory.integral_div, ← integral_Ioc_eq_integral_Ioo, ← integral_of_le h0,
      integral_sub (hi v hv'.1) (hi v₀ hv)]
  rw [integral_of_le h0, integral_Ioc_eq_integral_Ioo]
  refine Tendsto.congr' (eventually_nhdsWithin_of_forall e) ?_
  refine tendsto_integral_filter_of_dominated_convergence (fun _ => C) ?_ ?_ (integrable_const _) ?_
  · filter_upwards [self_mem_nhdsWithin] with v hv'
    have i := ((intervalIntegrable_iff_integrableOn_Ioo_of_le h0).1 (hi v hv'.1)).sub
      ((intervalIntegrable_iff_integrableOn_Ioo_of_le h0).1 (hi v₀ hv))
    have := (i.div_const (v - v₀)).aestronglyMeasurable
    refine this.congr (Eventually.of_forall fun x => ?_)
    exact (slope_def_field _ _ _).symm
  · filter_upwards [self_mem_nhdsWithin] with v hv'
    refine (ae_restrict_iff' measurableSet_Ioo).2 (Eventually.of_forall fun x hx => ?_)
    have hn : v - v₀ ≠ 0 := sub_ne_zero.2 hv'.2
    rw [slope_def_field, norm_div, Real.norm_eq_abs (v - v₀), div_le_iff₀ (abs_pos.2 hn)]
    exact (convex_Icc y 1).norm_image_sub_le_of_norm_hasDerivWithin_le (hd x hx) (hb x hx) hv hv'.1
  · exact (ae_restrict_iff' measurableSet_Ioo).2 (Eventually.of_forall fun x hx =>
      hasDerivWithinAt_iff_tendsto_slope.1 (hd x hx v₀ hv))

section reg
variable (U : Unk k η Λ) (hΛ : SmallΛ ι Λ)
include U

theorem Unk.dAc : ContinuousOn (fun p : ℝ × ℝ => dA (k p.1) (η p.1) p.1 p.2) Upp := by
  have ey : Continuous fun p : ℝ × ℝ => Real.exp (-k p.1 p.1) := diag_cont U.ec
  have r := U.rc.continuousOn (s := Upp)
  have ec := U.ec.continuousOn (s := Upp)
  have g : ContinuousOn (fun p : ℝ × ℝ => Real.exp (LL (k p.1) (η p.1) p.1 p.2)) Upp :=
    Real.continuous_exp.comp_continuousOn U.Lc
  have x1 : ContinuousOn (fun p : ℝ × ℝ => T2 (k p.1) (η p.1) p.1 p.2 * Real.exp (LL (k p.1) (η p.1) p.1 p.2)
      * Real.exp (-k p.1 p.2) / rr (k p.1) p.1 p.2 ^ 2) Upp :=
    ((U.T2c.mul g).mul ec).div (r.pow 2) fun p hp => pow_ne_zero 2 (U.rne p hp)
  have x2 : ContinuousOn (fun p : ℝ × ℝ => 2 * II (k p.1) (η p.1) p.1 p.2 * Real.exp (-k p.1 p.2)
      / rr (k p.1) p.1 p.2 ^ 3) Upp :=
    ((continuousOn_const.mul U.Ic).mul ec).div (r.pow 3) fun p hp => pow_ne_zero 3 (U.rne p hp)
  have x := ey.continuousOn (s := Upp) |>.mul (x1.sub x2)
  unfold dA
  exact x

end reg

/-- `∂_v K` for the solution. -/
noncomputable def dK (k : ℝ → ℝ → ℝ) (η : ℝ → ι → ℝ → ℝ) (p : ℝ × ℝ) : ℝ :=
  ∫ x in (0 : ℝ)..p.1, dA (k x) (η x) x p.2

/-- `∂_v` of `e^{−K} · rate · φ_i`. -/
noncomputable def dQ (k : ℝ → ℝ → ℝ) (η : ℝ → ι → ℝ → ℝ) (i : ι) (p : ℝ × ℝ) : ℝ :=
  Real.exp (-k p.1 p.2) * (-dK k η p * (AA (k p.1) (η p.1) p.1 p.2 * (η p.1 i p.2 - tt (k p.1) (η p.1 i) p.1 p.2))
    + (dA (k p.1) (η p.1) p.1 p.2 * (η p.1 i p.2 - tt (k p.1) (η p.1 i) p.1 p.2)
      + AA (k p.1) (η p.1) p.1 p.2 * (Real.exp (-k p.1 p.2) * tt (k p.1) (η p.1 i) p.1 p.2 / rr (k p.1) p.1 p.2)))

/-- `∂_v h_i` for the solution. -/
noncomputable def hvO (h : ι → ℝ → ℝ) (s : ℝ) (k : ℝ → ℝ → ℝ) (η : ℝ → ι → ℝ → ℝ) (i : ι) (y v : ℝ) : ℝ :=
  dK k η (y, v) * η y i v + Real.exp (k y v) * (s * deriv (h i) v - ∫ x in (0 : ℝ)..y, dQ k η i (x, v))

/-- A continuous solution of the integrated equations is a regular solution. -/
theorem system_of_integral (hh : ∀ i, ContDiff ℝ 1 (h i)) (hΛ : SmallΛ ι Λ) (U : Unk k η Λ) {b : ℝ}
    (hb : ∀ i y v, |η y i v| ≤ b)
    (eK : ∀ y v, 0 ≤ y → y ≤ v → v ≤ 1 → k y v = ∫ x in (0 : ℝ)..y, At k η (x, v))
    (eH : ∀ i y v, 0 ≤ y → y ≤ v → v ≤ 1 → η y i v = s * h i v + ∫ x in (0 : ℝ)..y, Bt k η i (x, v)) :
    BondiSystem (fun i v => s * h i v) k (fun i y v => η y i v) (hvO h s k η) := by
  have N0 : (0 : ℝ) ≤ Fintype.card ι := Nat.cast_nonneg _
  have l1 := hΛ.le; have l2 := hΛ.sq; have l0 := hΛ.pos
  have sub : Low1 ⊆ Upp := fun p hp => hp.2.1
  have Kc := U.kc
  have Hc := U.ηc
  -- derivatives in `y`
  have cv : ∀ {l : ℝ × ℝ → ℝ}, Continuous l → ∀ v, Continuous fun x => l (x, v) := fun hl v =>
    hl.comp (continuous_id.prodMk continuous_const)
  have dy : ∀ {l : ℝ × ℝ → ℝ} {f : ℝ → ℝ} {c v : ℝ}, Continuous l → v ≤ 1 →
      (∀ y, 0 ≤ y → y ≤ v → f y = c + ∫ x in (0 : ℝ)..y, l (x, v)) → ∀ y, 0 ≤ y → y < v →
      HasDerivWithinAt f (l (y, v)) (Icc 0 v) y := fun {l f c v} hl _ hf y h0 hy => by
    have d := (((cv hl v).integral_hasStrictDerivAt 0 y).hasDerivAt.const_add c).hasDerivWithinAt (s := Icc 0 v)
    exact d.congr (fun x hx => hf x hx.1 hx.2) (hf y h0 hy.le)
  have dKy : ∀ y v, 0 ≤ y → y < v → v ≤ 1 → HasDerivWithinAt (fun y => k y v) (At k η (y, v)) (Icc 0 v) y :=
    fun y v h0 hy h1 => dy (c := 0) U.Atc h1 (fun x hx hxv => by rw [zero_add]; exact eK x v hx hxv h1) y h0 hy
  have dHy : ∀ i y v, 0 ≤ y → y < v → v ≤ 1 → HasDerivWithinAt (fun y => η y i v) (Bt k η i (y, v)) (Icc 0 v) y :=
    fun i y v h0 hy h1 => dy (U.Btc i) h1 (fun x hx hxv => eH i x v hx hxv h1) y h0 hy
  have A_eq : ∀ {x v : ℝ}, x < v → At k η (x, v) = AA (k x) (η x) x v := fun hx =>
    ex0_eq _ (show (_, _).1 < (_, _).2 from hx)
  have B_eq : ∀ i {x v : ℝ}, x < v → Bt k η i (x, v) = AA (k x) (η x) x v * tt (k x) (η x i) x v := fun i _ _ hx =>
    ex0_eq _ (show (_, _).1 < (_, _).2 from hx)
  -- bounds
  have bA : ∀ p ∈ Low1, |AA (k p.1) (η p.1) p.1 p.2| ≤ 1 := fun p hp => by
    refine ((U.cd p.1).A_le hp.2.1 (by linarith [hp.1, hp.2.2])).trans ?_
    have a : 0 ≤ p.2 - p.1 := by linarith [hp.2.1]
    have b : p.2 - p.1 ≤ 1 := by linarith [hp.1, hp.2.2]
    calc _ ≤ (243 : ℝ) * (1 / 200) ^ 2 * 1 := by gcongr
      _ ≤ 1 := by norm_num
  have bdA : ∀ p ∈ Low1, |dA (k p.1) (η p.1) p.1 p.2| ≤ 1 := fun p hp => by
    refine ((U.cd p.1).A_deriv' hp.2.1 (by linarith [hp.1, hp.2.2])).2.trans ?_
    linarith
  have bt : ∀ i, ∀ p ∈ Low1, |tt (k p.1) (η p.1 i) p.1 p.2| ≤ 1 := fun i p hp => by
    refine ((U.cd p.1).t_le i hp.2.1).trans ?_
    have a : 0 ≤ p.2 - p.1 := by linarith [hp.2.1]
    have b : p.2 - p.1 ≤ 1 := by linarith [hp.1, hp.2.2]
    calc _ ≤ (1 / 200 : ℝ) * 1 := by gcongr
      _ ≤ 1 := by norm_num
  have bphi : ∀ i, ∀ p ∈ Low1, |Real.exp (-k p.1 p.2) * tt (k p.1) (η p.1 i) p.1 p.2 / rr (k p.1) p.1 p.2| ≤ 1 :=
    fun i p hp => by
      have C := U.cd p.1
      have r := C.r_pos hp.2.1
      have lo := C.r_lo hp.2.1.le
      have d : 0 < p.2 - p.1 := by linarith [hp.2.1]
      rw [abs_div, abs_mul, abs_of_pos (Real.exp_pos _), abs_of_pos r]
      have e1 := (exp_bds (C.k1 p.2)).2
      have e2 := C.t_le i hp.2.1
      calc _ ≤ 3 * (1 / 200 * (p.2 - p.1)) / ((p.2 - p.1) / 3) := by gcongr; exact e2.trans (by gcongr)
        _ ≤ 1 := by rw [div_le_one (by positivity)]; linarith
  have bE : ∀ p : ℝ × ℝ, Real.exp (-k p.1 p.2) ≤ 3 := fun p => (exp_bds ((U.cd p.1).k1 p.2)).2
  have b0 : ∀ i : ι, 0 ≤ b := fun i => (abs_nonneg _).trans (hb i 0 0)
  -- `∂_v K`
  have cdK : ContinuousOn (dK k η) Tri := tri_int_cont (g := fun p => dA (k p.1) (η p.1) p.1 p.2)
    (U.dAc.mono sub) bdA
  have bdK : ∀ p ∈ Tri, |dK k η p| ≤ 1 := fun p hp =>
    int01 hp.1 (hp.2.1.trans hp.2.2) zero_le_one fun x hx => bdA (x, p.2) ⟨hx.1.le, hx.2.trans_le hp.2.1, hp.2.2⟩
  have dKv : ∀ y v, 0 ≤ y → y ≤ v → v ≤ 1 → HasDerivWithinAt (k y) (dK k η (y, v)) (Icc y 1) v :=
    fun y v h0 hyv h1 => by
      have := deriv_under (F := fun x v => At k η (x, v)) (F' := fun x v => dA (k x) (η x) x v) (C := 1) h0
        ⟨hyv, h1⟩ (fun x hx w hw => by
          have xw : x < w := hx.2.trans_le hw.1
          have d := ((U.cd x).A_deriv' xw (by linarith [hx.1, hw.2])).1.hasDerivWithinAt (s := Icc y 1)
          exact d.congr (fun z hz => A_eq (hx.2.trans_le hz.1)) (A_eq xw))
        (fun x hx w hw => bdA (x, w) ⟨hx.1.le, hx.2.trans_le hw.1, hw.2⟩) (fun w _ => line_int U.Atc _ _ _)
      exact this.congr (fun z hz => eK y z h0 hz.1 hz.2) (eK y v h0 hyv h1)
  -- the formula for `e^{−K} h_i`
  let Q : ι → ℝ × ℝ → ℝ := fun i p => Real.exp (-k p.1 p.2) * (At k η p * η p.1 i p.2 - Bt k η i p)
  have cQ : ∀ i, Continuous (Q i) := fun i => U.ec.mul ((U.Atc.mul (Hc i)).sub (U.Btc i))
  have form : ∀ i y v, 0 ≤ y → y ≤ v → v ≤ 1 →
      Real.exp (-k y v) * η y i v = s * h i v - ∫ x in (0 : ℝ)..y, Q i (x, v) := fun i y v h0 hyv h1 => by
    have d : ∀ x ∈ Ioo 0 y, HasDerivAt (fun x => Real.exp (-k x v) * η x i v) (-Q i (x, v)) x := fun x hx => by
      have xv := hx.2.trans_le hyv
      have m : Icc 0 v ∈ 𝓝 x := Icc_mem_nhds hx.1 xv
      have a := (dKy x v hx.1.le xv h1).hasDerivAt m
      have b := (dHy i x v hx.1.le xv h1).hasDerivAt m
      exact (a.fun_neg.exp.fun_mul b).congr_deriv (by simp only [Q]; ring)
    have c : ContinuousOn (fun x => Real.exp (-k x v) * η x i v) (Icc 0 y) :=
      ((cv U.ec v).mul (cv (Hc i) v)).continuousOn
    have := integral_eq_sub_of_hasDerivAt_of_le h0 c d (line_int (cQ i) v 0 y).neg
    rw [intervalIntegral.integral_neg] at this
    have k0 : k 0 v = 0 := by rw [eK 0 v le_rfl (h0.trans hyv) h1]; simp
    have η0 : η 0 i v = s * h i v := by rw [eH i 0 v le_rfl (h0.trans hyv) h1]; simp
    rw [k0, η0, neg_zero, Real.exp_zero, one_mul] at this
    linarith
  -- `∂_v` of `Q`
  have cφ : ∀ i, ContinuousOn (fun p : ℝ × ℝ => η p.1 i p.2 - tt (k p.1) (η p.1 i) p.1 p.2) Low1 := fun i =>
    (Hc i).continuousOn.sub ((U.tc i).mono sub)
  have cdQ : ∀ i, ContinuousOn (dQ k η i) Low1 := fun i => by
    have lT : Low1 ⊆ Tri := fun p hp => ⟨hp.1, hp.2.1.le, hp.2.2⟩
    exact U.ec.continuousOn.mul (((cdK.mono lT).neg.mul ((U.Ac.mono sub).mul (cφ i))).add
      (((U.dAc.mono sub).mul (cφ i)).add ((U.Ac.mono sub).mul ((U.ec.continuousOn.mul ((U.tc i).mono sub)).div
        U.rc.continuousOn fun p hp => U.rne p (sub hp)))))
  have bdQ : ∀ i, ∀ p ∈ Low1, |dQ k η i p| ≤ 3 * (1 * (1 * (b + 1)) + (1 * (b + 1) + 1 * 1)) := fun i p hp => by
    have B := b0 i
    have f : |η p.1 i p.2 - tt (k p.1) (η p.1 i) p.1 p.2| ≤ b + 1 :=
      (abs_sub _ _).trans (add_le_add (hb i _ _) (bt i p hp))
    unfold dQ
    rw [abs_mul, abs_of_pos (Real.exp_pos _)]
    refine mul_le_mul (bE p) ?_ (abs_nonneg _) (by norm_num)
    refine (abs_add_le _ _).trans (add_le_add ?_ ((abs_add_le _ _).trans (add_le_add ?_ ?_)))
    · rw [abs_mul, abs_neg, abs_mul]
      exact mul_le_mul (bdK p ⟨hp.1, hp.2.1.le, hp.2.2⟩) (mul_le_mul (bA p hp) f (abs_nonneg _) zero_le_one)
        (by positivity) zero_le_one
    · rw [abs_mul]; exact mul_le_mul (bdA p hp) f (abs_nonneg _) zero_le_one
    · rw [abs_mul]; exact mul_le_mul (bA p hp) (bphi i p hp) (abs_nonneg _) zero_le_one
  have dQv : ∀ i y v, 0 ≤ y → y ≤ v → v ≤ 1 → HasDerivWithinAt (fun v => ∫ x in (0 : ℝ)..y, Q i (x, v))
      (∫ x in (0 : ℝ)..y, dQ k η i (x, v)) (Icc y 1) v := fun i y v h0 hyv h1 => by
    refine deriv_under (F := fun x v => Q i (x, v)) (F' := fun x v => dQ k η i (x, v)) h0 ⟨hyv, h1⟩
      (fun x hx w hw => ?_) (fun x hx w hw => bdQ i (x, w) ⟨hx.1.le, hx.2.trans_le hw.1, hw.2⟩)
      (fun w _ => line_int (cQ i) _ _ _)
    have xw : x < w := hx.2.trans_le hw.1
    have C := U.cd x
    have q1 := (dKv x w hx.1.le xw.le hw.2).mono (Icc_subset_Icc_left hx.2.le : Icc y 1 ⊆ Icc x 1)
    have q2 := (C.A_deriv' xw (by linarith [hx.1, hw.2])).1.hasDerivWithinAt (s := Icc y 1)
    have q3 := (C.phi_deriv i xw).hasDerivWithinAt (s := Icc y 1)
    have q := q1.fun_neg.exp.fun_mul (q2.fun_mul q3)
    have eφ : ∀ z, (∫ w in x..z, η x i w * Real.exp (-k x w)) / rr (k x) x z = η x i z - tt (k x) (η x i) x z :=
      fun z => by unfold tt; ring
    have eQ : ∀ z ∈ Icc y 1, Q i (x, z) = Real.exp (-k x z) * (AA (k x) (η x) x z
        * ((∫ w in x..z, η x i w * Real.exp (-k x w)) / rr (k x) x z)) := fun z hz => by
      have xz := hx.2.trans_le hz.1
      simp only [Q]; rw [A_eq xz, B_eq i xz, eφ]; ring
    refine (q.congr eQ (eQ w hw)).congr_deriv ?_
    rw [eφ]; simp only [dQ]; ring
  -- `∂_v h_i`
  have ch' : ∀ i, Continuous (deriv (h i)) := fun i => (hh i).continuous_deriv le_rfl
  have form' : ∀ i y v, 0 ≤ y → y ≤ v → v ≤ 1 →
      η y i v = Real.exp (k y v) * (s * h i v - ∫ x in (0 : ℝ)..y, Q i (x, v)) := fun i y v h0 hyv h1 => by
    rw [← form i y v h0 hyv h1, ← mul_assoc, ← Real.exp_add, add_neg_cancel, Real.exp_zero, one_mul]
  refine ⟨Kc.continuousOn, fun i => (Hc i).continuousOn, fun i => ?_, ?_, ?_, ?_, ?_, ?_⟩
  · exact (cdK.mul (Hc i).continuousOn).add ((Real.continuous_exp.comp Kc).continuousOn.mul
      ((continuousOn_const.mul ((ch' i).comp continuous_snd).continuousOn).sub (tri_int_cont (cdQ i) (bdQ i))))
  · intro i y v h0 hyv h1 _
    have q1 := (dKv y v h0 hyv h1).exp
    have q2 := (((hh i).differentiable one_ne_zero v).hasDerivAt.hasDerivWithinAt (s := Icc y 1)).const_mul s
    have q := q1.fun_mul (q2.fun_sub (dQv i y v h0 hyv h1))
    refine (q.congr (fun z hz => form' i y z h0 hz.1 hz.2) (form' i y v h0 hyv h1)).congr_deriv ?_
    unfold hvO
    rw [form' i y v h0 hyv h1]; ring
  · intro v hv; rw [eK 0 v le_rfl hv.1 hv.2]; simp
  · intro i v hv; rw [eH i 0 v le_rfl hv.1 hv.2]; simp
  · intro y v h0 hy h1
    have := dKy y v h0 hy h1
    rwa [A_eq hy] at this
  · intro i y v h0 hy h1
    have := dHy i y v h0 hy h1
    rwa [B_eq i hy] at this

/-! ## Existence and uniqueness -/

/-- Amplitudes covered by the contraction: `|s| < 1/(200000 (N+1) (L+1))`. -/
noncomputable def sEx (ι : Type*) [Fintype ι] (L : ℝ) : ℝ := 1 / (200000 * (Fintype.card ι + 1) * (L + 1))

/-- The constant `Λ` used for the contraction. -/
noncomputable def Λx (ι : Type*) [Fintype ι] : ℝ := 1 / (75000 * (Fintype.card ι + 1))

theorem Λx_small : SmallΛ ι (Λx ι) ∧ 0 < Λx ι := by
  set N : ℝ := (Fintype.card ι : ℝ) with hN
  have N0 : 0 ≤ N := Nat.cast_nonneg _
  have p : 0 < Λx ι := by unfold Λx; positivity
  have l : N * Λx ι ≤ 1 / 75000 := by
    unfold Λx; rw [mul_one_div, div_le_div_iff₀ (by positivity) (by norm_num)]; linarith
  have m : Λx ι ≤ 1 / 75000 := by
    unfold Λx; rw [div_le_div_iff₀ (by positivity) (by norm_num)]; linarith
  refine ⟨⟨p.le, by linarith, ?_, l⟩, p⟩
  calc N * Λx ι ^ 2 = N * Λx ι * Λx ι := by ring
    _ ≤ 1 / 75000 * (1 / 75000) := by gcongr
    _ ≤ _ := by norm_num

theorem sEx_small (hL : 0 ≤ L) (hs : |s| < sEx ι L) : |s| * L ≤ Λx ι / 2 := by
  have N0 : (0 : ℝ) ≤ Fintype.card ι := Nat.cast_nonneg _
  have L1 : 0 < L + 1 := by linarith
  have a : |s| * (L + 1) ≤ 1 / (200000 * (Fintype.card ι + 1)) := by
    calc _ ≤ sEx ι L * (L + 1) := by gcongr
      _ = _ := by unfold sEx; field_simp
  have b : (1 : ℝ) / (200000 * (Fintype.card ι + 1)) ≤ Λx ι / 2 := by
    unfold Λx; rw [div_div, div_le_div_iff₀ (by positivity) (by positivity)]; nlinarith
  have := abs_nonneg s; nlinarith

/-- **Existence**, any number of fields. -/
theorem system_exists (hh : ∀ i, ContDiff ℝ 1 (h i)) (D : ∀ i, Data (h i) L) (hL : 0 ≤ L) (hs : |s| < sEx ι L) :
    ∃ K H hv, BondiSystem (fun i v => s * h i v) K H hv := by
  obtain ⟨hΛ, p⟩ := Λx_small (ι := ι)
  have hs' := sEx_small hL hs
  have : CompleteSpace (SS ι (Λx ι)) := (SS_closed _).completeSpace_coe
  have : Nonempty (SS ι (Λx ι)) := ⟨⟨0, fun _ => by simp, fun _ _ _ _ => by simp; positivity⟩⟩
  have C := Φ_contr hΛ D hs'
  set u := ContractingWith.fixedPoint _ C with hu
  have fx : Φ hΛ D hs' u = u := C.fixedPoint_isFixedPt
  have eq : ∀ p ∈ Tri, u.1 p = (∫ x in (0 : ℝ)..p.1, At (kO u.1) (ηO u.1) (x, p.2),
      fun i => s * h i p.2 + ∫ x in (0 : ℝ)..p.1, Bt (kO u.1) (ηO u.1) i (x, p.2)) := fun p hp => by
    conv_lhs => rw [← fx]
    rw [Φ_apply]; unfold Gm; rw [clampT_eq hp]
  refine ⟨_, _, _, system_of_integral hh hΛ (unk_of hΛ u.2) (b := ‖u.1‖) (fun i y v => ?_)
    (fun y v h0 hyv h1 => ?_) (fun i y v h0 hyv h1 => ?_)⟩
  · exact ((norm_le_pi_norm (u.1 (y, v)).2 i).trans (norm_snd_le (u.1 (y, v)))).trans (u.1.norm_coe_le_norm _)
  · exact congrArg Prod.fst (eq (y, v) ⟨h0, hyv, h1⟩)
  · exact congrFun (congrArg Prod.snd (eq (y, v) ⟨h0, hyv, h1⟩)) i

/-- **Uniqueness**, any number of fields, on the whole triangle. -/
theorem system_unique (D : ∀ i, Data (h i) L) (hL : 0 ≤ L) (hs : |s| < sEx ι L)
    {K K' : ℝ → ℝ → ℝ} {H H' hv hv' : ι → ℝ → ℝ → ℝ} (S : BondiSystem (fun i v => s * h i v) K H hv)
    (S' : BondiSystem (fun i v => s * h i v) K' H' hv') :
    ∀ p ∈ Tri, K p.1 p.2 = K' p.1 p.2 ∧ ∀ i, H i p.1 p.2 = H' i p.1 p.2 := by
  obtain ⟨hΛ, p0⟩ := Λx_small (ι := ι)
  have hs' := sEx_small hL hs
  have C := Φ_contr hΛ D hs'
  -- a solution gives a fixed point
  have key : ∀ {K : ℝ → ℝ → ℝ} {H hv : ι → ℝ → ℝ → ℝ}, BondiSystem (fun i v => s * h i v) K H hv →
      ∃ u : SS ι (Λx ι), Φ hΛ D hs' u = u ∧ ∀ p ∈ Tri, u.1 p = (K p.1 p.2, fun i => H i p.1 p.2) :=
    fun {K H hv} S => by
      let f : ℝ × ℝ → ℝ × (ι → ℝ) := fun p => (K p.1 p.2, fun i => H i p.1 p.2)
      have cf : ContinuousOn f Tri := S.K_cont.prodMk (continuousOn_pi.2 S.H_cont)
      have cF : Continuous fun p => f (clampT p) := cf.comp_continuous clampT_cont clampT_mem
      obtain ⟨B, hB⟩ := Tri_compact.exists_bound_of_continuousOn cf
      have good := S.good D hs' p0 hΛ.le hΛ.sq
      have cd : ∀ y ∈ Icc (0 : ℝ) 1, ConeData (ext (K y) y) (fun i => ext (H i y) y) (Λx ι) := fun y hy =>
        S.coneData hy.1 hy.2 p0.le (by linarith [hΛ.le]) (by linarith [hΛ.sq]) (good y hy)
      have cl : ∀ y, max 0 (min y 1) ∈ Icc (0 : ℝ) 1 := fun y =>
        ⟨le_max_left _ _, max_le zero_le_one (min_le_right _ _)⟩
      let w : Sp ι := BoundedContinuousFunction.ofNormedAddCommGroup (fun p => f (clampT p)) cF B
        fun p => hB _ (clampT_mem p)
      have wS : w ∈ SS ι (Λx ι) := ⟨fun p => (cd _ (cl p.1)).k1 p.2, fun y i a b => (cd _ (cl y)).lip i a b⟩
      have wT : ∀ p ∈ Tri, w p = f p := fun p hp => by show f (clampT p) = f p; rw [clampT_eq hp]
      refine ⟨⟨w, wS⟩, ?_, wT⟩
      refine Subtype.ext (BoundedContinuousFunction.ext fun p => ?_)
      rw [Φ_apply]
      show Gm h s w p = f (clampT p)
      obtain ⟨a0, a1, a2⟩ := clampT_mem p
      set c := clampT p with hc
      obtain ⟨⟨-, e1⟩, e2⟩ := S.integrated D hs' p0 hΛ.le hΛ.sq a0 a1 a2
      have kw : ∀ x ∈ Icc (0 : ℝ) 1, kO w x = ext (K x) x ∧ ηO w x = fun i => ext (H i x) x := fun x hx => by
        have : max 0 (min x 1) = x := by rw [min_eq_left hx.2, max_eq_right hx.1]
        constructor
        · ext z; show K (clampT (x, z)).1 (clampT (x, z)).2 = _
          unfold clampT ext; dsimp only; rw [this]
        · ext i z; show H i (clampT (x, z)).1 (clampT (x, z)).2 = _
          unfold clampT ext; dsimp only; rw [this]
      have cg : ∀ {F G : ℝ → ℝ}, (∀ x ∈ Ioo 0 c.1, F x = G x) → ∫ x in (0 : ℝ)..c.1, F x = ∫ x in (0 : ℝ)..c.1, G x :=
        fun hFG => by
          rw [integral_of_le a0, integral_of_le a0, integral_Ioc_eq_integral_Ioo, integral_Ioc_eq_integral_Ioo]
          exact setIntegral_congr_fun measurableSet_Ioo hFG
      unfold Gm
      rw [← hc]
      refine Prod.ext ?_ (funext fun i => ?_)
      · dsimp only [f]
        rw [e1]
        refine cg fun x hx => ?_
        obtain ⟨k1, k2⟩ := kw x ⟨hx.1.le, by linarith [hx.2]⟩
        rw [At, ex0_eq _ (show (x, c.2).1 < (x, c.2).2 from hx.2.trans_le a1)]
        dsimp only; rw [k1, k2]
      · dsimp only [f]
        rw [(e2 i).2]
        congr 1
        refine cg fun x hx => ?_
        obtain ⟨k1, k2⟩ := kw x ⟨hx.1.le, by linarith [hx.2]⟩
        rw [Bt, ex0_eq _ (show (x, c.2).1 < (x, c.2).2 from hx.2.trans_le a1)]
        dsimp only; rw [k1, k2]
  obtain ⟨u, fu, eu⟩ := key S
  obtain ⟨u', fu', eu'⟩ := key S'
  have : u = u' := C.fixedPoint_unique' fu fu'
  intro p hp
  have e := (eu p hp).symm.trans ((congrArg (fun u : SS ι (Λx ι) => u.1 p) this).trans (eu' p hp))
  exact ⟨congrArg Prod.fst e, fun i => congrFun (congrArg Prod.snd e) i⟩

#print axioms system_exists
#print axioms system_unique

end Certificates

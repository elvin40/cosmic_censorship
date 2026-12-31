import Spectral.Projection
import Interior.Levels2

/-! # The hypothesis "no multiplier of modulus `ρ`" holds for all but finitely many `ρ`

`Interior/Levels.lean` assumes, on each level, that `S` has no multiplier of modulus `ρ`
(`LevelHyp.noMult`). Here this field is removed: from the two-level estimate at `ρ₀` alone, the
field holds for all `ρ ≥ ρ₀` outside a finite set. -/

namespace Spectral
open Set Filter Topology Module Interior

section Lift
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]

omit [InnerProductSpace ℝ H] in
lemma CompactGauge.pos {p : H → ℝ} (hp : CompactGauge p) : CompactGauge (fun u => max (p u) 0) := by
  intro u hu
  obtain ⟨φ, hφ, h⟩ := hp u hu
  refine ⟨φ, hφ, fun δ hδ => ?_⟩
  obtain ⟨N, hN⟩ := h δ hδ
  exact ⟨N, fun m hm n hn => max_lt (hN m hm n hn) hδ⟩

/-- The estimate passes to the complexification. -/
theorem QCAt.lift {T : H →L[ℝ] H} {ρ : ℝ} (h : QCAt T ρ) : QCAt (Cx.lift T) ρ := by
  obtain ⟨h0, j, hj, a, ha, haρ, p, hp, hT⟩ := h
  refine ⟨h0, j, hj, a, ha, haρ, _, (hp.pos.comp Cx.reL).add (hp.pos.comp Cx.imL), fun w => ?_⟩
  rw [Cx.lift_pow]
  set A := T ^ j
  set x := max (p (Cx.re w)) 0 with hx
  set y := max (p (Cx.im w)) 0 with hy
  show ‖Cx.lift A w‖ ≤ a * ‖w‖ + (x + y)
  have hx0 : 0 ≤ x := le_max_right _ _
  have hy0 : 0 ≤ y := le_max_right _ _
  have h1 : ‖A (Cx.re w)‖ ≤ a * ‖Cx.re w‖ + x := (hT _).trans (by gcongr; exact le_max_left _ _)
  have h2 : ‖A (Cx.im w)‖ ≤ a * ‖Cx.im w‖ + y := (hT _).trans (by gcongr; exact le_max_left _ _)
  have k1 := mul_le_mul_of_nonneg_left (Cx.norm_re_le w) ha
  have k2 := mul_le_mul_of_nonneg_left (Cx.norm_im_le w) ha
  refine (sq_le_sq₀ (norm_nonneg _) (by positivity)).1 ?_
  rw [Cx.norm_sq, Cx.re_lift, Cx.im_lift]
  have e1 := pow_le_pow_left₀ (norm_nonneg _) h1 2
  have e2 := pow_le_pow_left₀ (norm_nonneg _) h2 2
  have e3 := Cx.norm_sq w
  have e4 := mul_le_mul_of_nonneg_right k1 hx0
  have e5 := mul_le_mul_of_nonneg_right k2 hy0
  have e6 : 0 ≤ a * ‖w‖ * x := by positivity
  have e7 : 0 ≤ a * ‖w‖ * y := by positivity
  have e8 : a ^ 2 * ‖w‖ ^ 2 = a ^ 2 * ‖Cx.re w‖ ^ 2 + a ^ 2 * ‖Cx.im w‖ ^ 2 := by rw [e3]; ring
  nlinarith [mul_nonneg hx0 hy0]

/-- **Discreteness for a real operator on a Hilbert space**: only finitely many moduli `r ≥ ρ₀` are
moduli of multipliers. -/
theorem finite_bad_radii {T : H →L[ℝ] H} {ρ₀ : ℝ} (h : QCAt T ρ₀) :
    {r : ℝ | ρ₀ ≤ r ∧ ¬ NoMultiplier T r}.Finite := by
  refine (h.lift.finite_eigenvalues.image fun z : ℂ => ‖z‖).subset ?_
  rintro r ⟨hr, hn⟩
  unfold NoMultiplier at hn
  push Not at hn
  obtain ⟨a, b, hab, x, y, hx, hy, hxy⟩ := hn
  have hr0 : 0 ≤ r := h.1.le.trans hr
  have hz : ‖(⟨a, b⟩ : ℂ)‖ = r := by
    refine (sq_eq_sq₀ (norm_nonneg _) hr0).1 ?_
    rw [Complex.sq_norm, Complex.normSq_apply, ← hab]; ring
  refine ⟨⟨a, b⟩, ⟨by rw [hz]; exact hr, End.hasEigenvalue_of_hasEigenvector
    (x := Cx.mk x y) ⟨End.mem_eigenspace_iff.2 (Cx.ext' hx hy), fun h0 => ?_⟩⟩, hz⟩
  have h1 : x = 0 := congrArg Cx.re h0
  exact hxy h1 (congrArg Cx.im h0)

end Lift

/-- `LevelHyp` without the field `noMult`. -/
structure LevelEst {V W : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [NormedAddCommGroup W] [NormedSpace ℝ W] (T Pr : V →L[ℝ] V) (ι : V →L[ℝ] W) (ρ₀ : ℝ) : Prop where
  idem : ∀ v, Pr (Pr v) = Pr v
  inv : ∀ v, Pr v = v → Pr (T v) = T v
  compact : IsCompactOperator ι
  two : ∃ n > 0, ∃ a ≥ 0, ∃ C ≥ 0, a < ρ₀ ^ n ∧ ∀ v, Pr v = v →
    ‖(T ^ n) v‖ ≤ a * ‖v‖ + C * ‖ι v‖

section Level
variable {V W : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] [CompleteSpace V]
    [NormedAddCommGroup W] [NormedSpace ℝ W] {T Pr : V →L[ℝ] V} {ι : V →L[ℝ] W} {ρ₀ : ℝ}

omit [CompleteSpace V] in
/-- **`LevelHyp` holds for all `ρ ≥ ρ₀` outside a finite set.** -/
theorem LevelEst.finite_bad (h : LevelEst T Pr ι ρ₀) (h0 : 0 < ρ₀) :
    {ρ : ℝ | ρ₀ ≤ ρ ∧ ¬ LevelHyp T Pr ι ρ}.Finite := by
  have mem : ∀ {v : V}, v ∈ Pr.range ↔ Pr v = v := fun {v} =>
    ⟨by rintro ⟨w, rfl⟩; exact h.idem w, fun hv => ⟨v, hv⟩⟩
  let R : Pr.range →L[ℝ] Pr.range := (T.comp Pr.range.subtypeL).codRestrict Pr.range fun v =>
    mem.2 (h.inv _ (mem.1 v.2))
  have hR : ∀ (m : ℕ) (z : Pr.range), (((R ^ m) z : Pr.range) : V) = (T ^ m) z := fun m => by
    induction m with
    | zero => exact fun z => rfl
    | succ m ih => exact fun z => by rw [pow_succ, pow_succ]; exact ih _
  obtain ⟨n, hn, a, ha, C, hC, haρ, h2⟩ := h.two
  have hq : QCAt R ρ₀ := ⟨h0, n, hn, a, ha, haρ,
    QuasiCompact.of_two_level (ι := ι.comp Pr.range.subtypeL) (h.compact.comp_clm _) hC fun u => by
      have := h2 u (mem.1 u.2)
      rwa [← hR] at this⟩
  refine (finite_bad_radii hq).subset ?_
  rintro ρ ⟨hρ, hbad⟩
  refine ⟨hρ, fun hgood => hbad ⟨h.idem, h.inv, h.compact, ?_, ?_⟩⟩
  · intro a b hab x y hx hy hTx hTy
    have := hgood a b hab ⟨x, mem.2 hx⟩ ⟨y, mem.2 hy⟩ (Subtype.ext hTx) (Subtype.ext hTy)
    exact ⟨congrArg Subtype.val this.1, congrArg Subtype.val this.2⟩
  · exact ⟨n, hn, a, ha, C, hC, haρ.trans_le (pow_le_pow_left₀ h0.le hρ n), h2⟩

end Level

/-- Outside a finite set there are good radii in every interval. -/
lemma exists_good {B : Set ℝ} (hB : B.Finite) {a b : ℝ} (hab : a < b) : ∃ ρ ∈ Ioo a b, ρ ∉ B := by
  obtain ⟨ρ, h1, h2⟩ := ((Ioo_infinite hab).sdiff hB).nonempty
  exact ⟨ρ, h1, h2⟩

section Red
variable {Y Y₁ Y₂ Q Q₁ : Type*} [NormedAddCommGroup Y] [InnerProductSpace ℝ Y]
    [NormedAddCommGroup Y₁] [InnerProductSpace ℝ Y₁] [NormedAddCommGroup Y₂] [NormedSpace ℝ Y₂]
    [NormedAddCommGroup Q] [NormedSpace ℝ Q] [NormedAddCommGroup Q₁] [NormedSpace ℝ Q₁]

/-- `Reduced` of `Interior/Levels.lean` at `ρ₀`, without "no multiplier of modulus `ρ`". -/
structure Reduced₀ (Φ : Y → Y) (T Pr : Y →L[ℝ] Y) (T₁ Pr₁ : Y₁ →L[ℝ] Y₁) (J : Y →L[ℝ] Y₁)
    (J₁ : Y₁ →L[ℝ] Y₂) (c : Y → Q) (R : Q →L[ℝ] Y) (c₁ : Y₁ → Q₁) (R₁ : Q₁ →L[ℝ] Y₁)
    (jQ : Q →L[ℝ] Q₁) (ρ₀ : ℝ) : Prop where
  ρ_pos : 0 < ρ₀
  J_inj : Function.Injective J
  J_norm : ∀ u, ‖J u‖ ≤ ‖u‖
  level : LevelEst T Pr J ρ₀
  level₁ : LevelEst T₁ Pr₁ J₁ ρ₀
  J_map : LevelMap T Pr T₁ Pr₁ J
  constr : ConstraintHyp c R Pr
  constr₁ : ConstraintHyp c₁ R₁ Pr₁
  c_comp : ∀ u, c₁ (J u) = jQ (c u)
  R_comp : ∀ q, J (R q) = R₁ (jQ q)
  top : ∀ᶠ n : ℕ in atTop, ∃ C ≥ 0, ∃ ε > 0, ∀ u, ‖u‖ ≤ ε →
    ‖Φ^[n] u‖ ≤ ρ₀ ^ n / 4 * ‖u‖ + C * ‖J u‖
  quad : ∀ n : ℕ, ∃ C ≥ 0, ∃ ε > 0, ∀ u, ‖u‖ ≤ ε →
    ‖J (Φ^[n] u - (T ^ n) u)‖ ≤ C * ‖J u‖ * ‖u‖
  cont : ∀ n : ℕ, ∃ ε > 0, ∀ u, ‖u‖ ≤ ε → ∀ η > 0, ∃ δ > 0, ∀ u', ‖u'‖ ≤ ε →
    ‖J (u' - u)‖ < δ → ‖J (Φ^[n] u' - Φ^[n] u)‖ < η
  inv : ∀ n : ℕ, ∃ ε > 0, ∀ u, c u = 0 → ‖u‖ ≤ ε → c (Φ^[n] u) = 0

variable {Φ : Y → Y} {T Pr : Y →L[ℝ] Y} {T₁ Pr₁ : Y₁ →L[ℝ] Y₁} {J : Y →L[ℝ] Y₁} {J₁ : Y₁ →L[ℝ] Y₂}
    {c : Y → Q} {R : Q →L[ℝ] Y} {c₁ : Y₁ → Q₁} {R₁ : Q₁ →L[ℝ] Y₁} {jQ : Q →L[ℝ] Q₁} {ρ₀ : ℝ}

/-- **The full reduced list holds for all `ρ ≥ ρ₀` outside a finite set.** -/
theorem Reduced₀.finite_bad (h : Reduced₀ Φ T Pr T₁ Pr₁ J J₁ c R c₁ R₁ jQ ρ₀) :
    {ρ : ℝ | ρ₀ ≤ ρ ∧ ¬ Reduced Φ T Pr T₁ Pr₁ J J₁ c R c₁ R₁ jQ ρ}.Finite := by
  refine ((h.level.finite_bad h.ρ_pos).union (h.level₁.finite_bad h.ρ_pos)).subset ?_
  rintro ρ ⟨hρ, hbad⟩
  by_contra hcon
  simp only [mem_union, Set.mem_ofPred_eq, not_or, not_and, not_not] at hcon
  refine hbad ⟨h.ρ_pos.trans_le hρ, h.J_inj, h.J_norm, hcon.1 hρ, hcon.2 hρ, h.J_map, h.constr,
    h.constr₁, h.c_comp, h.R_comp, h.top.mono ?_, h.quad, h.cont, h.inv⟩
  rintro n ⟨C, hC, ε, hε, h1⟩
  refine ⟨C, hC, ε, hε, fun u hu => (h1 u hu).trans (add_le_add ?_ le_rfl)⟩
  have := pow_le_pow_left₀ h.ρ_pos.le hρ n
  gcongr

/-- **Existence (Theorem 3 (i)) without the spectral hypothesis.** In every interval `(ρ₀, ρ₁)`,
`ρ₁ ≤ 1`, there is a rate `ρ` for which the conclusion of Theorem 3 (i) holds. -/
theorem Reduced₀.existence [CompleteSpace Y] [CompleteSpace Y₁]
    (h : Reduced₀ Φ T Pr T₁ Pr₁ J J₁ c R c₁ R₁ jQ ρ₀) {ρ₁ : ℝ} (h01 : ρ₀ < ρ₁) (h1 : ρ₁ ≤ 1) :
    ∃ ρ ∈ Ioo ρ₀ ρ₁, ∃ (P : Pr.range →L[ℝ] Pr.range) (Psi : Y → Y),
      FiniteDimensional ℝ (ESp J Pr P) ∧ ∀ᶠ n : ℕ in atTop, ∃ ε₁ > 0,
        Existence (mkSystem Φ T Pr J h.J_inj c Psi P n) (ρ ^ n) ε₁ := by
  obtain ⟨ρ, hρ, hgood⟩ := exists_good h.finite_bad h01
  have hR : Reduced Φ T Pr T₁ Pr₁ J J₁ c R c₁ R₁ jQ ρ := by_contra fun hb => hgood ⟨hρ.1.le, hb⟩
  exact ⟨ρ, hρ, hR.existence (hρ.2.trans_le h1)⟩

/-- **Theorem 3, all parts, without the spectral hypothesis.** `h₂` says that the additional reduced
list holds at `ρ` as soon as its only spectral field `LevelHyp T₂ Pr₂ J₂ ρ` holds; the other fields
of `Reduced₂` are monotone in `ρ`. -/
theorem Reduced₀.main {Y₂ Y₃ Q₂ : Type*} [NormedAddCommGroup Y₂] [InnerProductSpace ℝ Y₂]
    [NormedAddCommGroup Y₃] [NormedSpace ℝ Y₃] [NormedAddCommGroup Q₂] [NormedSpace ℝ Q₂]
    {J₁ : Y₁ →L[ℝ] Y₂} {T₂ Pr₂ : Y₂ →L[ℝ] Y₂} {J₂ : Y₂ →L[ℝ] Y₃} {c₂ : Y₂ → Q₂}
    {R₂ : Q₂ →L[ℝ] Y₂} {jQ₂ : Q →L[ℝ] Q₂}
    [CompleteSpace Y] [CompleteSpace Y₁] [CompleteSpace Y₂]
    (h : Reduced₀ Φ T Pr T₁ Pr₁ J J₁ c R c₁ R₁ jQ ρ₀) (hl : LevelEst T₂ Pr₂ J₂ ρ₀)
    (h₂ : ∀ ρ, ρ₀ ≤ ρ → LevelHyp T₂ Pr₂ J₂ ρ → Reduced₂ Φ T Pr T₂ Pr₂ J J₁ J₂ c R c₂ R₂ jQ₂ ρ)
    {ρ₁ : ℝ} (h01 : ρ₀ < ρ₁) (h1 : ρ₁ ≤ 1) :
    ∃ ρ ∈ Ioo ρ₀ ρ₁, ∃ (P : Pr.range →L[ℝ] Pr.range) (Psi : Y → Y), FiniteDimensional ℝ P.range ∧
      ∀ᶠ n : ℕ in atTop, ∃ ε₁ > 0, let D := mkSystem Φ T Pr J h.J_inj c Psi P n
        Existence D (ρ ^ n) ε₁ ∧ Lipschitz D (ρ ^ n) ∧ Graph D (ρ ^ n) := by
  obtain ⟨ρ, hρ, hgood⟩ := exists_good (h.finite_bad.union (hl.finite_bad h.ρ_pos)) h01
  simp only [mem_union, Set.mem_ofPred_eq, not_or, not_and, not_not] at hgood
  obtain ⟨P, Psi, -, hf, H⟩ := reduced_main (hρ.2.trans_le h1) (hgood.1 hρ.1.le)
    (h₂ ρ hρ.1.le (hgood.2 hρ.1.le))
  exact ⟨ρ, hρ, P, Psi, hf, H⟩

end Red
end Spectral

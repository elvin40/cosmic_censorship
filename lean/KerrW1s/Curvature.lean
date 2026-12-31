import KerrW1s.Holonomy

/-!
# Step 7 of VERIFY.md Section 3.4, last paragraphs: holonomy and curvature

A connection on an open set of a normed space `E` is a matrix-valued 1-form
`Γ : E → E →L[ℝ] 𝔸` (`Γ h a` is the connection matrix at the point `h` in the direction `a`).
Parallel transport along a path `c` solves `P' = -Γ(c)(c') P`, `P(0) = 1`.

Main result (`holonomy_expansion`): the holonomy of the rectangle with sides `λ a`, `λ b`
from the base point is `1 - λ² R(a,b) + O(λ³)`, where
`R(a,b) = A1 a b - A1 b a + A0 a * A0 b - A0 b * A0 a` is the curvature at the base point
(`A0` = value of `Γ`, `A1` = derivative of `Γ` at the base point).
`taylor_coeff_of_expands` then identifies the second Taylor coefficient of a `C³` holonomy.
The file also proves the pair symmetry of the curvature of a metric connection
(`curvOp_skew`, `curvOp_bianchi`, `pair_symm`).
-/

namespace KerrW1s

open MeasureTheory Set Filter Topology Asymptotics

section Dyson

variable {𝔸 : Type*} [NormedRing 𝔸] [NormedAlgebra ℝ 𝔸] [NormOneClass 𝔸] [CompleteSpace 𝔸]

/-- `P` is the parallel transport on `[0,1]` for the coefficient `B`:
`P` is continuous and `P t = 1 - ∫_0^t B P` (integral form of `P' = -B P`, `P(0) = 1`). -/
def IsTransport (B P : ℝ → 𝔸) : Prop :=
  ContinuousOn P (Icc 0 1) ∧ ∀ t ∈ Icc (0:ℝ) 1, P t = 1 - ∫ u in (0:ℝ)..t, B u * P u

private lemma ii_of_cont {V : Type*} [NormedAddCommGroup V] {F : ℝ → V}
    (hF : ContinuousOn F (Icc 0 1)) {t : ℝ} (ht : t ∈ Icc (0:ℝ) 1) :
    IntervalIntegrable F volume 0 t :=
  (hF.mono (Icc_subset_Icc le_rfl ht.2)).intervalIntegrable_of_Icc ht.1

omit [NormOneClass 𝔸] [CompleteSpace 𝔸] in
private lemma cont_primitive {B : ℝ → 𝔸} (hB : ContinuousOn B (Icc 0 1)) :
    ContinuousOn (fun t => ∫ u in (0:ℝ)..t, B u) (Icc 0 1) := by
  have h := intervalIntegral.continuousOn_primitive_interval (μ := volume) (f := B)
    (a := 0) (b := 1) (by rw [uIcc_of_le zero_le_one]; exact hB.integrableOn_Icc)
  rwa [uIcc_of_le zero_le_one] at h

/-- **Second-order Dyson expansion.** If `‖B‖ ≤ β ≤ 1/2` on `[0,1]` and `B` is continuous,
the transport satisfies `‖P(1) - (1 - ∫B + ∫ B(t) ∫_0^t B)‖ ≤ 2 β³`. -/
theorem dyson_second_order {B P : ℝ → 𝔸} {β : ℝ} (hB : ContinuousOn B (Icc 0 1))
    (hβ : ∀ u ∈ Icc (0:ℝ) 1, ‖B u‖ ≤ β) (hβ2 : β ≤ 1 / 2) (hP : IsTransport B P) :
    ‖P 1 - (1 - (∫ t in (0:ℝ)..1, B t) + ∫ t in (0:ℝ)..1, B t * ∫ u in (0:ℝ)..t, B u)‖
      ≤ 2 * β ^ 3 := by
  obtain ⟨hPc, hPeq⟩ := hP
  have h0 : (0:ℝ) ∈ Icc (0:ℝ) 1 := ⟨le_rfl, zero_le_one⟩
  have h1 : (1:ℝ) ∈ Icc (0:ℝ) 1 := ⟨zero_le_one, le_rfl⟩
  have hβ0 : 0 ≤ β := (norm_nonneg _).trans (hβ 0 h0)
  have hτ : ∫⁻ t in Ioc (0:ℝ) 1, ENNReal.ofReal ‖B t‖ ≤ ENNReal.ofReal β := by
    calc ∫⁻ t in Ioc (0:ℝ) 1, ENNReal.ofReal ‖B t‖
        ≤ ∫⁻ _t in Ioc (0:ℝ) 1, ENNReal.ofReal β :=
          setLIntegral_mono measurable_const
            (fun t ht => ENNReal.ofReal_le_ofReal (hβ t ⟨ht.1.le, ht.2⟩))
      _ = ENNReal.ofReal β := by simp
  have hPb : ∀ t ∈ Icc (0:ℝ) 1, ‖P t - 1‖ ≤ 2 * β :=
    holonomy_bound hτ hβ0 hβ2 hPc hPeq
  set I : ℝ → 𝔸 := fun t => ∫ u in (0:ℝ)..t, B u with hI
  have hIc : ContinuousOn I (Icc 0 1) := cont_primitive hB
  have hP1c : ContinuousOn (fun u => P u - 1) (Icc 0 1) := hPc.sub continuousOn_const
  -- the remainder `r = P - 1 + I`
  have hr : ∀ t ∈ Icc (0:ℝ) 1, P t - 1 + I t = -∫ u in (0:ℝ)..t, B u * (P u - 1) := by
    intro t ht
    have e : ∫ u in (0:ℝ)..t, B u * P u
        = (∫ u in (0:ℝ)..t, B u) + ∫ u in (0:ℝ)..t, B u * (P u - 1) := by
      have i2 : IntervalIntegrable (fun u => B u * (P u - 1)) volume 0 t :=
        ii_of_cont (hB.mul hP1c) ht
      rw [← intervalIntegral.integral_add (ii_of_cont hB ht) i2]
      refine intervalIntegral.integral_congr fun u _ => ?_
      show B u * P u = B u + B u * (P u - 1)
      rw [mul_sub, mul_one]; abel
    rw [hPeq t ht, e]; simp only [hI]; abel
  have hrb : ∀ t ∈ Icc (0:ℝ) 1, ‖P t - 1 + I t‖ ≤ 2 * β ^ 2 := by
    intro t ht
    rw [hr t ht, norm_neg]
    have hb : ∀ u ∈ Set.uIoc (0:ℝ) t, ‖B u * (P u - 1)‖ ≤ β * (2 * β) := by
      intro u hu
      rw [uIoc_of_le ht.1] at hu
      have hu' : u ∈ Icc (0:ℝ) 1 := ⟨hu.1.le, hu.2.trans ht.2⟩
      exact (norm_mul_le _ _).trans
        (mul_le_mul (hβ u hu') (hPb u hu') (norm_nonneg _) hβ0)
    have := intervalIntegral.norm_integral_le_of_norm_le_const hb
    rw [sub_zero, abs_of_nonneg ht.1] at this
    have h2 : β * (2 * β) * t ≤ β * (2 * β) * 1 :=
      mul_le_mul_of_nonneg_left ht.2 (by positivity)
    nlinarith
  have hrc : ContinuousOn (fun t => P t - 1 + I t) (Icc 0 1) := hP1c.add hIc
  have key : P 1 - (1 - (∫ t in (0:ℝ)..1, B t) + ∫ t in (0:ℝ)..1, B t * I t)
      = -∫ t in (0:ℝ)..1, B t * (P t - 1 + I t) := by
    have e : ∫ t in (0:ℝ)..1, B t * P t
        = (∫ t in (0:ℝ)..1, B t) - (∫ t in (0:ℝ)..1, B t * I t)
          + ∫ t in (0:ℝ)..1, B t * (P t - 1 + I t) := by
      have i2 : IntervalIntegrable (fun t => B t * I t) volume 0 1 :=
        ii_of_cont (hB.mul hIc) h1
      have i3 : IntervalIntegrable (fun t => B t * (P t - 1 + I t)) volume 0 1 :=
        ii_of_cont (hB.mul hrc) h1
      have i4 : IntervalIntegrable (fun t => B t - B t * I t) volume 0 1 :=
        (ii_of_cont hB h1).sub i2
      rw [← intervalIntegral.integral_sub (ii_of_cont hB h1) i2,
        ← intervalIntegral.integral_add i4 i3]
      refine intervalIntegral.integral_congr fun t _ => ?_
      show B t * P t = B t - B t * I t + B t * (P t - 1 + I t)
      rw [mul_add, mul_sub, mul_one]; abel
    rw [hPeq 1 h1, e]; abel
  show ‖P 1 - (1 - (∫ t in (0:ℝ)..1, B t) + ∫ t in (0:ℝ)..1, B t * I t)‖ ≤ 2 * β ^ 3
  rw [key, norm_neg]
  have hb : ∀ t ∈ Set.uIoc (0:ℝ) 1, ‖B t * (P t - 1 + I t)‖ ≤ β * (2 * β ^ 2) := by
    intro t ht
    rw [uIoc_of_le zero_le_one] at ht
    have ht' : t ∈ Icc (0:ℝ) 1 := ⟨ht.1.le, ht.2⟩
    exact (norm_mul_le _ _).trans
      (mul_le_mul (hβ t ht') (hrb t ht') (norm_nonneg _) hβ0)
  have := intervalIntegral.norm_integral_le_of_norm_le_const hb
  rw [sub_zero, abs_one, mul_one] at this
  calc _ ≤ β * (2 * β ^ 2) := this
    _ = 2 * β ^ 3 := by ring

private lemma isBigO_one_of_continuous {V : Type*} [NormedAddCommGroup V] {q : ℝ → V}
    (hq : Continuous q) : q =O[𝓝[>] (0:ℝ)] (fun _ : ℝ => (1:ℝ)) :=
  ((hq.tendsto 0).mono_left nhdsWithin_le_nhds).isBigO_one ℝ

/-- `f(λ) = 1 + λ α + λ² β + O(λ³)` as `λ → 0+`. -/
def Expands (f : ℝ → 𝔸) (α β : 𝔸) : Prop :=
  (fun lam : ℝ => f lam - (1 + lam • α + lam ^ 2 • β)) =O[𝓝[>] (0:ℝ)] (fun lam : ℝ => lam ^ 3)

omit [NormOneClass 𝔸] [CompleteSpace 𝔸] in
/-- The product of two second-order expansions. -/
theorem Expands.mul {f g : ℝ → 𝔸} {α β α' β' : 𝔸} (hg : Expands g α' β')
    (hf : Expands f α β) :
    Expands (fun lam => g lam * f lam) (α' + α) (β' + β + α' * α) := by
  unfold Expands at *
  obtain ⟨qf, hqf⟩ : ∃ q : ℝ → 𝔸, q = fun lam => 1 + lam • α + lam ^ 2 • β := ⟨_, rfl⟩
  obtain ⟨qg, hqg⟩ : ∃ q : ℝ → 𝔸, q = fun lam => 1 + lam • α' + lam ^ 2 • β' := ⟨_, rfl⟩
  have hf : (fun lam => f lam - qf lam) =O[𝓝[>] (0:ℝ)] (fun lam : ℝ => lam ^ 3) := by
    rw [hqf]; exact hf
  have hg : (fun lam => g lam - qg lam) =O[𝓝[>] (0:ℝ)] (fun lam : ℝ => lam ^ 3) := by
    rw [hqg]; exact hg
  have cqf : Continuous qf := by rw [hqf]; fun_prop
  have cqg : Continuous qg := by rw [hqg]; fun_prop
  have hqf1 : qf =O[𝓝[>] (0:ℝ)] (fun _ : ℝ => (1:ℝ)) := isBigO_one_of_continuous cqf
  have hqg1 : qg =O[𝓝[>] (0:ℝ)] (fun _ : ℝ => (1:ℝ)) := isBigO_one_of_continuous cqg
  have hcube : (fun lam : ℝ => lam ^ 3) =O[𝓝[>] (0:ℝ)] (fun _ : ℝ => (1:ℝ)) :=
    isBigO_one_of_continuous (q := fun lam : ℝ => lam ^ 3) (by fun_prop)
  have hf1 : f =O[𝓝[>] (0:ℝ)] (fun _ : ℝ => (1:ℝ)) :=
    ((hf.trans hcube).add hqf1).congr_left fun x => by simp
  have t1 : (fun lam => (g lam - qg lam) * f lam) =O[𝓝[>] (0:ℝ)] (fun lam : ℝ => lam ^ 3) :=
    (hg.mul hf1).congr_right fun x => mul_one _
  have t2 : (fun lam => qg lam * (f lam - qf lam)) =O[𝓝[>] (0:ℝ)] (fun lam : ℝ => lam ^ 3) :=
    (hqg1.mul hf).congr_right fun x => one_mul _
  have t3 : (fun lam => qg lam * qf lam
      - (1 + lam • (α' + α) + lam ^ 2 • (β' + β + α' * α)))
      =O[𝓝[>] (0:ℝ)] (fun lam : ℝ => lam ^ 3) := by
    refine IsBigO.of_bound (‖α'‖ * ‖β‖ + ‖β'‖ * ‖α‖ + ‖β'‖ * ‖β‖) ?_
    filter_upwards [Ioc_mem_nhdsGT (zero_lt_one' ℝ)] with lam hlam
    have hl0 : 0 ≤ lam := hlam.1.le
    have e : lam ^ 2 • (α' * α) = (lam • α') * (lam • α) := by
      rw [smul_mul_smul_comm, pow_two]
    have id : qg lam * qf lam - (1 + lam • (α' + α) + lam ^ 2 • (β' + β + α' * α))
        = (lam • α') * (lam ^ 2 • β) + (lam ^ 2 • β') * (lam • α)
          + (lam ^ 2 • β') * (lam ^ 2 • β) := by
      simp only [hqf, hqg, smul_add, e]
      generalize lam • α' = x1
      generalize lam • α = x2
      generalize lam ^ 2 • β' = x3
      generalize lam ^ 2 • β = x4
      noncomm_ring
    rw [id, Real.norm_of_nonneg (pow_nonneg hl0 3)]
    have n1 : ‖(lam • α') * (lam ^ 2 • β)‖ ≤ lam ^ 3 * (‖α'‖ * ‖β‖) := by
      refine (norm_mul_le _ _).trans ?_
      rw [norm_smul, norm_smul, Real.norm_of_nonneg hl0, Real.norm_of_nonneg (pow_nonneg hl0 2)]
      apply le_of_eq; ring
    have n2 : ‖(lam ^ 2 • β') * (lam • α)‖ ≤ lam ^ 3 * (‖β'‖ * ‖α‖) := by
      refine (norm_mul_le _ _).trans ?_
      rw [norm_smul, norm_smul, Real.norm_of_nonneg hl0, Real.norm_of_nonneg (pow_nonneg hl0 2)]
      apply le_of_eq; ring
    have n3 : ‖(lam ^ 2 • β') * (lam ^ 2 • β)‖ ≤ lam ^ 3 * (‖β'‖ * ‖β‖) := by
      refine (norm_mul_le _ _).trans ?_
      rw [norm_smul, norm_smul, Real.norm_of_nonneg (pow_nonneg hl0 2)]
      have h4 : lam ^ 4 ≤ lam ^ 3 := pow_le_pow_of_le_one hl0 hlam.2 (by norm_num)
      have hnn : 0 ≤ ‖β'‖ * ‖β‖ := by positivity
      calc lam ^ 2 * ‖β'‖ * (lam ^ 2 * ‖β‖) = lam ^ 4 * (‖β'‖ * ‖β‖) := by ring
        _ ≤ lam ^ 3 * (‖β'‖ * ‖β‖) := mul_le_mul_of_nonneg_right h4 hnn
    calc _ ≤ ‖(lam • α') * (lam ^ 2 • β)‖ + ‖(lam ^ 2 • β') * (lam • α)‖
          + ‖(lam ^ 2 • β') * (lam ^ 2 • β)‖ := norm_add₃_le
      _ ≤ _ := by linarith
  refine ((t1.add t2).add t3).congr_left fun lam => ?_
  simp only [hqf, hqg]
  noncomm_ring

omit [NormOneClass 𝔸] [CompleteSpace 𝔸] in
theorem Expands.congr {f : ℝ → 𝔸} {α β α' β' : 𝔸} (h : Expands f α β) (hα : α = α')
    (hβ : β = β') : Expands f α' β' := by
  subst hα; subst hβ; exact h

end Dyson

section Edge

variable {𝔸 : Type*} [NormedRing 𝔸] [NormedAlgebra ℝ 𝔸] [NormOneClass 𝔸] [CompleteSpace 𝔸]
variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- The curvature of a connection with value `A0` and derivative `A1` at a point:
`R(a,b) = (∂_a Γ)(b) - (∂_b Γ)(a) + [Γ(a), Γ(b)]`. -/
def curvOp (A0 : E →L[ℝ] 𝔸) (A1 : E →L[ℝ] E →L[ℝ] 𝔸) (a b : E) : 𝔸 :=
  A1 a b - A1 b a + A0 a * A0 b - A0 b * A0 a

omit [NormOneClass 𝔸] [CompleteSpace 𝔸] in
/-- The curvature is homogeneous of degree two. -/
theorem curvOp_smul_smul (A0 : E →L[ℝ] 𝔸) (A1 : E →L[ℝ] E →L[ℝ] 𝔸) (r : ℝ) (x y : E) :
    curvOp A0 A1 (r • x) (r • y) = r ^ 2 • curvOp A0 A1 x y := by
  simp only [curvOp, map_smul, smul_apply, smul_mul_smul_comm, smul_smul, smul_sub, smul_add,
    pow_two]

/-- The hypotheses on the connection near the base point `0`: `Γ` is continuous on the ball
of radius `ρ`, and `‖Γ h - A0 - A1 h‖ ≤ L ‖h‖²` there (first-order Taylor bound; it holds for
a `C²` connection, with `L` a bound for the second derivative). -/
structure ConnJet (Γ : E → E →L[ℝ] 𝔸) (A0 : E →L[ℝ] 𝔸) (A1 : E →L[ℝ] E →L[ℝ] 𝔸)
    (ρ L : ℝ) : Prop where
  ρ_pos : 0 < ρ
  L_nonneg : 0 ≤ L
  cont : ContinuousOn Γ (Metric.closedBall 0 ρ)
  taylor : ∀ h, ‖h‖ ≤ ρ → ‖Γ h - A0 - A1 h‖ ≤ L * ‖h‖ ^ 2

/-- The coefficient of the transport along the edge from `λ p` with velocity `λ v`. -/
def edgeCoeff (Γ : E → E →L[ℝ] 𝔸) (lam : ℝ) (p v : E) (u : ℝ) : 𝔸 :=
  Γ (lam • (p + u • v)) (lam • v)

/-- **Expansion of the transport along one edge** from `λ p` to `λ (p + v)`:
`P(1) = 1 - λ A0 v - λ² (A1 p v + ½ A1 v v) + ½ λ² (A0 v)² + O(λ³)`, with an explicit
constant, for all small `λ > 0`. -/
theorem edge_expansion {Γ : E → E →L[ℝ] 𝔸} {A0 : E →L[ℝ] 𝔸} {A1 : E →L[ℝ] E →L[ℝ] 𝔸}
    {ρ L : ℝ} (hJ : ConnJet Γ A0 A1 ρ L) (p v : E) :
    ∃ K δ : ℝ, 0 < δ ∧ ∀ lam ∈ Ioc (0:ℝ) δ, ∀ P : ℝ → 𝔸,
      IsTransport (edgeCoeff Γ lam p v) P →
      ‖P 1 - (1 + lam • (-(A0 v))
          + lam ^ 2 • (-(A1 p v + (2:ℝ)⁻¹ • A1 v v) + (2:ℝ)⁻¹ • (A0 v * A0 v)))‖
        ≤ K * lam ^ 3 := by
  obtain ⟨hρ, hL, hΓc, hT⟩ := hJ
  set m : ℝ := ‖p‖ + ‖v‖ with hm
  set c0 : 𝔸 := A0 v with hc0
  set c1 : 𝔸 := A1 p v with hc1
  set c2 : 𝔸 := A1 v v with hc2
  set e1 : ℝ := L * m ^ 2 * ‖v‖ with he1
  set k1 : ℝ := ‖c0‖ + ‖c1‖ + ‖c2‖ with hk1
  set k : ℝ := k1 + e1 with hk
  set k2 : ℝ := ‖c1‖ + ‖c2‖ + e1 with hk2
  have hm0 : 0 ≤ m := by positivity
  have he10 : 0 ≤ e1 := by positivity
  have hk10 : 0 ≤ k1 := by positivity
  have hk0 : 0 ≤ k := by positivity
  have hk20 : 0 ≤ k2 := by positivity
  refine ⟨2 * k ^ 3 + e1 + k2 * (k + ‖c0‖), min 1 (min (ρ / (m + 1)) (1 / (2 * k + 1))),
    by positivity, ?_⟩
  intro lam hlam P hP
  have hl0 : 0 < lam := hlam.1
  have hl1 : lam ≤ 1 := hlam.2.trans (min_le_left _ _)
  have hlρ : lam * m ≤ ρ := by
    have : lam ≤ ρ / (m + 1) := hlam.2.trans ((min_le_right _ _).trans (min_le_left _ _))
    rw [le_div_iff₀ (by positivity)] at this
    nlinarith
  have hlk : lam * k ≤ 1 / 2 := by
    have : lam ≤ 1 / (2 * k + 1) := hlam.2.trans ((min_le_right _ _).trans (min_le_right _ _))
    rw [le_div_iff₀ (by positivity)] at this
    nlinarith
  have hl2 : lam ^ 2 ≤ lam := by nlinarith
  have hl3 : lam ^ 3 ≤ lam ^ 2 := by nlinarith [sq_nonneg lam]
  set B : ℝ → 𝔸 := edgeCoeff Γ lam p v with hB
  set w : 𝔸 := lam • c0 with hw
  have h01 : (0:ℝ) ≤ 1 := zero_le_one
  have I1 : (1:ℝ) ∈ Icc (0:ℝ) 1 := ⟨zero_le_one, le_rfl⟩
  -- geometry of the edge
  have hpos : ∀ u ∈ Icc (0:ℝ) 1, ‖lam • (p + u • v)‖ ≤ lam * m := by
    intro u hu
    rw [norm_smul, Real.norm_of_nonneg hl0.le]
    refine mul_le_mul_of_nonneg_left ?_ hl0.le
    calc ‖p + u • v‖ ≤ ‖p‖ + ‖u • v‖ := norm_add_le _ _
      _ ≤ ‖p‖ + ‖v‖ := by
          rw [norm_smul, Real.norm_of_nonneg hu.1]
          have := mul_le_mul_of_nonneg_right hu.2 (norm_nonneg v)
          linarith
  have hBc : ContinuousOn B (Icc 0 1) := by
    have hmap : ContinuousOn (fun u : ℝ => lam • (p + u • v)) (Icc 0 1) :=
      (by fun_prop : Continuous fun u : ℝ => lam • (p + u • v)).continuousOn
    have hmaps : MapsTo (fun u : ℝ => lam • (p + u • v)) (Icc 0 1) (Metric.closedBall 0 ρ) :=
      fun u hu => mem_closedBall_zero_iff.mpr ((hpos u hu).trans hlρ)
    exact (hΓc.comp hmap hmaps).clm_apply continuousOn_const
  -- comparison with the affine coefficient
  have hBa : ∀ u ∈ Icc (0:ℝ) 1, ‖B u - (w + lam ^ 2 • (c1 + u • c2))‖ ≤ lam ^ 3 * e1 := by
    intro u hu
    have e : B u - (w + lam ^ 2 • (c1 + u • c2))
        = (Γ (lam • (p + u • v)) - A0 - A1 (lam • (p + u • v))) (lam • v) := by
      simp only [hB, edgeCoeff, hw, hc0, hc1, hc2, sub_apply, map_smul,
        map_add, add_apply, smul_apply]
      module
    rw [e]
    have hh := hpos u hu
    calc ‖(Γ (lam • (p + u • v)) - A0 - A1 (lam • (p + u • v))) (lam • v)‖
        ≤ ‖Γ (lam • (p + u • v)) - A0 - A1 (lam • (p + u • v))‖ * ‖lam • v‖ :=
          ContinuousLinearMap.le_opNorm _ _
      _ ≤ (L * (lam * m) ^ 2) * (lam * ‖v‖) := by
          refine mul_le_mul ((hT _ (hh.trans hlρ)).trans ?_) ?_ (norm_nonneg _) (by positivity)
          · exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (norm_nonneg _) hh 2) hL
          · rw [norm_smul, Real.norm_of_nonneg hl0.le]
      _ = lam ^ 3 * e1 := by rw [he1]; ring
  have haff : ∀ u ∈ Icc (0:ℝ) 1, ‖lam ^ 2 • (c1 + u • c2)‖ ≤ lam ^ 2 * (‖c1‖ + ‖c2‖) := by
    intro u hu
    rw [norm_smul, Real.norm_of_nonneg (by positivity)]
    refine mul_le_mul_of_nonneg_left ((norm_add_le _ _).trans ?_) (by positivity)
    rw [norm_smul, Real.norm_of_nonneg hu.1]
    have := mul_le_mul_of_nonneg_right hu.2 (norm_nonneg c2)
    linarith
  have hw_n : ‖w‖ = lam * ‖c0‖ := by rw [hw, norm_smul, Real.norm_of_nonneg hl0.le]
  have hBw : ∀ u ∈ Icc (0:ℝ) 1, ‖B u - w‖ ≤ lam ^ 2 * k2 := by
    intro u hu
    have e : B u - w = (B u - (w + lam ^ 2 • (c1 + u • c2))) + lam ^ 2 • (c1 + u • c2) := by
      abel
    rw [e]
    have a1 := hBa u hu
    have a2 := haff u hu
    have a3 : lam ^ 3 * e1 ≤ lam ^ 2 * e1 := mul_le_mul_of_nonneg_right hl3 he10
    calc _ ≤ ‖B u - (w + lam ^ 2 • (c1 + u • c2))‖ + ‖lam ^ 2 • (c1 + u • c2)‖ :=
          norm_add_le _ _
      _ ≤ lam ^ 2 * k2 := by rw [hk2]; nlinarith
  have hBn : ∀ u ∈ Icc (0:ℝ) 1, ‖B u‖ ≤ lam * k := by
    intro u hu
    have e : B u = (B u - w) + w := by abel
    rw [e]
    have a1 := hBw u hu
    have a2 : lam ^ 2 * k2 ≤ lam * k2 := mul_le_mul_of_nonneg_right hl2 hk20
    calc _ ≤ ‖B u - w‖ + ‖w‖ := norm_add_le _ _
      _ ≤ lam * k := by rw [hw_n, hk, hk1, hk2] at *; nlinarith
  -- Dyson
  have d1 := dyson_second_order hBc hBn hlk hP
  -- first integral
  have hBaC : Continuous fun u : ℝ => w + lam ^ 2 • (c1 + u • c2) := by fun_prop
  have hint1 : ∫ u in (0:ℝ)..1, (w + lam ^ 2 • (c1 + u • c2))
      = w + lam ^ 2 • (c1 + (2:ℝ)⁻¹ • c2) := by
    have e : (fun u : ℝ => w + lam ^ 2 • (c1 + u • c2))
        = fun u : ℝ => (w + lam ^ 2 • c1) + u • (lam ^ 2 • c2) := by
      funext u; module
    rw [e, intervalIntegral.integral_add intervalIntegrable_const
      ((by fun_prop : Continuous fun u : ℝ => u • (lam ^ 2 • c2)).intervalIntegrable _ _),
      intervalIntegral.integral_const, intervalIntegral.integral_smul_const, integral_id]
    simp only [sub_zero, one_smul, one_pow, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true,
      zero_pow]
    module
  have d2 : ‖(∫ u in (0:ℝ)..1, B u) - (w + lam ^ 2 • (c1 + (2:ℝ)⁻¹ • c2))‖ ≤ lam ^ 3 * e1 := by
    rw [← hint1, ← intervalIntegral.integral_sub (hBc.intervalIntegrable_of_Icc h01)
      (hBaC.intervalIntegrable _ _)]
    have hb : ∀ u ∈ Set.uIoc (0:ℝ) 1, ‖B u - (w + lam ^ 2 • (c1 + u • c2))‖ ≤ lam ^ 3 * e1 := by
      intro u hu
      rw [uIoc_of_le h01] at hu
      exact hBa u ⟨hu.1.le, hu.2⟩
    have := intervalIntegral.norm_integral_le_of_norm_le_const hb
    rwa [sub_zero, abs_one, mul_one] at this
  -- second integral
  set I : ℝ → 𝔸 := fun t => ∫ u in (0:ℝ)..t, B u with hI
  have hIc : ContinuousOn I (Icc 0 1) := cont_primitive hBc
  have hIw : ∀ t ∈ Icc (0:ℝ) 1, ‖I t - t • w‖ ≤ lam ^ 2 * k2 := by
    intro t ht
    have e : I t - t • w = ∫ u in (0:ℝ)..t, (B u - w) := by
      rw [intervalIntegral.integral_sub (ii_of_cont hBc ht) intervalIntegrable_const,
        intervalIntegral.integral_const, sub_zero]
    rw [e]
    have hb : ∀ u ∈ Set.uIoc (0:ℝ) t, ‖B u - w‖ ≤ lam ^ 2 * k2 := by
      intro u hu
      rw [uIoc_of_le ht.1] at hu
      exact hBw u ⟨hu.1.le, hu.2.trans ht.2⟩
    have := intervalIntegral.norm_integral_le_of_norm_le_const hb
    rw [sub_zero, abs_of_nonneg ht.1] at this
    have h2 : lam ^ 2 * k2 * t ≤ lam ^ 2 * k2 * 1 :=
      mul_le_mul_of_nonneg_left ht.2 (by positivity)
    linarith
  have hint2 : ∫ t in (0:ℝ)..1, t • (w * w) = (2:ℝ)⁻¹ • (w * w) := by
    rw [intervalIntegral.integral_smul_const, integral_id]
    norm_num
  have d3 : ‖(∫ t in (0:ℝ)..1, B t * I t) - (2:ℝ)⁻¹ • (w * w)‖
      ≤ lam ^ 3 * (k2 * (k + ‖c0‖)) := by
    have i2 : IntervalIntegrable (fun t => B t * I t) volume 0 1 :=
      (hBc.mul hIc).intervalIntegrable_of_Icc h01
    rw [← hint2, ← intervalIntegral.integral_sub i2
      ((by fun_prop : Continuous fun t : ℝ => t • (w * w)).intervalIntegrable _ _)]
    have hb : ∀ t ∈ Set.uIoc (0:ℝ) 1, ‖B t * I t - t • (w * w)‖ ≤ lam ^ 3 * (k2 * (k + ‖c0‖)) := by
      intro t ht
      rw [uIoc_of_le h01] at ht
      have ht' : t ∈ Icc (0:ℝ) 1 := ⟨ht.1.le, ht.2⟩
      have e : B t * I t - t • (w * w) = B t * (I t - t • w) + (B t - w) * (t • w) := by
        simp only [mul_sub, sub_mul, mul_smul_comm]; module
      rw [e]
      have a1 : ‖B t * (I t - t • w)‖ ≤ (lam * k) * (lam ^ 2 * k2) :=
        (norm_mul_le _ _).trans (mul_le_mul (hBn t ht') (hIw t ht') (norm_nonneg _)
          (by positivity))
      have a2 : ‖(B t - w) * (t • w)‖ ≤ (lam ^ 2 * k2) * (lam * ‖c0‖) := by
        refine (norm_mul_le _ _).trans (mul_le_mul (hBw t ht') ?_ (norm_nonneg _)
          (by positivity))
        rw [norm_smul, Real.norm_of_nonneg ht'.1, hw_n]
        have := mul_le_mul_of_nonneg_right ht'.2 (mul_nonneg hl0.le (norm_nonneg c0))
        linarith
      calc _ ≤ ‖B t * (I t - t • w)‖ + ‖(B t - w) * (t • w)‖ := norm_add_le _ _
        _ ≤ lam ^ 3 * (k2 * (k + ‖c0‖)) := by nlinarith
    have := intervalIntegral.norm_integral_le_of_norm_le_const hb
    rwa [sub_zero, abs_one, mul_one] at this
  -- assembly
  have hww : w * w = lam ^ 2 • (c0 * c0) := by rw [hw, smul_mul_smul_comm, pow_two]
  have e : P 1 - (1 + lam • (-c0) + lam ^ 2 • (-(c1 + (2:ℝ)⁻¹ • c2) + (2:ℝ)⁻¹ • (c0 * c0)))
      = (P 1 - (1 - (∫ t in (0:ℝ)..1, B t) + ∫ t in (0:ℝ)..1, B t * I t))
        - ((∫ u in (0:ℝ)..1, B u) - (w + lam ^ 2 • (c1 + (2:ℝ)⁻¹ • c2)))
        + ((∫ t in (0:ℝ)..1, B t * I t) - (2:ℝ)⁻¹ • (w * w)) := by
    rw [hww, hw]; module
  rw [e]
  have d1' : 2 * (lam * k) ^ 3 = lam ^ 3 * (2 * k ^ 3) := by ring
  calc _ ≤ ‖P 1 - (1 - (∫ t in (0:ℝ)..1, B t) + ∫ t in (0:ℝ)..1, B t * I t)‖
        + ‖(∫ u in (0:ℝ)..1, B u) - (w + lam ^ 2 • (c1 + (2:ℝ)⁻¹ • c2))‖
        + ‖(∫ t in (0:ℝ)..1, B t * I t) - (2:ℝ)⁻¹ • (w * w)‖ :=
        (norm_add_le _ _).trans (add_le_add (norm_sub_le _ _) le_rfl)
    _ ≤ (2 * k ^ 3 + e1 + k2 * (k + ‖c0‖)) * lam ^ 3 := by
        rw [d1'] at d1; nlinarith

/-- **Holonomy of a small rectangle (VERIFY.md 3.4, Step 7).**

`Γ` is a connection near the base point `0` with value `A0` and derivative `A1` there
(`ConnJet`). For each small `λ > 0`, `P λ e` is the parallel transport along edge `e` of the
rectangle `0 → λa → λa + λb → λb → 0`. Then the holonomy
`H(λ) = P₃(1) P₂(1) P₁(1) P₀(1)` satisfies `H(λ) = 1 - λ² R(a,b) + O(λ³)` as `λ → 0+`,
with `R(a,b) = curvOp A0 A1 a b`. -/
theorem holonomy_expansion {Γ : E → E →L[ℝ] 𝔸} {A0 : E →L[ℝ] 𝔸} {A1 : E →L[ℝ] E →L[ℝ] 𝔸}
    {ρ L : ℝ} (hJ : ConnJet Γ A0 A1 ρ L) (a b : E) {lam0 : ℝ} (hlam0 : 0 < lam0)
    (P : ℝ → Fin 4 → ℝ → 𝔸)
    (hP0 : ∀ lam ∈ Ioc (0:ℝ) lam0, IsTransport (edgeCoeff Γ lam 0 a) (P lam 0))
    (hP1 : ∀ lam ∈ Ioc (0:ℝ) lam0, IsTransport (edgeCoeff Γ lam a b) (P lam 1))
    (hP2 : ∀ lam ∈ Ioc (0:ℝ) lam0, IsTransport (edgeCoeff Γ lam (a + b) (-a)) (P lam 2))
    (hP3 : ∀ lam ∈ Ioc (0:ℝ) lam0, IsTransport (edgeCoeff Γ lam b (-b)) (P lam 3)) :
    Expands (fun lam => P lam 3 1 * P lam 2 1 * P lam 1 1 * P lam 0 1) 0
      (-curvOp A0 A1 a b) := by
  have edge : ∀ (p v : E) (e : Fin 4),
      (∀ lam ∈ Ioc (0:ℝ) lam0, IsTransport (edgeCoeff Γ lam p v) (P lam e)) →
      Expands (fun lam => P lam e 1) (-(A0 v))
        (-(A1 p v + (2:ℝ)⁻¹ • A1 v v) + (2:ℝ)⁻¹ • (A0 v * A0 v)) := by
    intro p v e h
    obtain ⟨K, δ, hδ, hK⟩ := edge_expansion hJ p v
    refine IsBigO.of_bound K ?_
    filter_upwards [Ioc_mem_nhdsGT (lt_min hδ hlam0)] with lam hlam
    have h1 : lam ∈ Ioc (0:ℝ) δ := ⟨hlam.1, hlam.2.trans (min_le_left _ _)⟩
    have h2 : lam ∈ Ioc (0:ℝ) lam0 := ⟨hlam.1, hlam.2.trans (min_le_right _ _)⟩
    rw [Real.norm_of_nonneg (pow_nonneg hlam.1.le 3)]
    exact hK lam h1 _ (h lam h2)
  have e0 := edge 0 a 0 hP0
  have e1 := edge a b 1 hP1
  have e2 := edge (a + b) (-a) 2 hP2
  have e3 := edge b (-b) 3 hP3
  refine (((e3.mul e2).mul e1).mul e0).congr ?_ ?_
  · simp only [map_neg]; abel
  · simp only [curvOp, map_neg, map_add, map_zero, neg_apply,
      add_apply, zero_apply, neg_neg, mul_neg, neg_mul,
      mul_add, add_mul, smul_neg, smul_add, neg_add_rev, neg_zero, zero_add, add_zero]
    generalize A0 a = X
    generalize A0 b = Y
    generalize A1 a a = g11
    generalize A1 a b = g12
    generalize A1 b a = g21
    generalize A1 b b = g22
    module

end Edge

section Taylor

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]

/-- **Uniqueness of the second Taylor coefficient.** If `H` is `C³` on `[0,b]` and
`H(λ) = c0 + λ c1 + λ² c2 + O(λ³)` as `λ → 0+`, then `H''(0)/2 = c2`
(one-sided derivative within `[0,b]`). -/
theorem taylor_coeff_of_expands {H : ℝ → V} {b : ℝ} (hb : 0 < b)
    (hH : ContDiffOn ℝ ((2:ℕ) + 1) H (Icc 0 b)) {c0 c1 c2 : V}
    (hO : (fun x : ℝ => H x - (c0 + x • c1 + x ^ 2 • c2)) =O[𝓝[>] (0:ℝ)]
      (fun x : ℝ => x ^ 3)) :
    (2:ℝ)⁻¹ • iteratedDerivWithin 2 H (Icc 0 b) 0 = c2 := by
  set S := Icc (0:ℝ) b with hS
  set d0 := iteratedDerivWithin 0 H S 0 with hd0
  set d1 := iteratedDerivWithin 1 H S 0 with hd1
  set d2 := iteratedDerivWithin 2 H S 0 with hd2
  -- bound of the third derivative
  have hcont : ContinuousOn (iteratedDerivWithin (2 + 1) H S) S :=
    hH.continuousOn_iteratedDerivWithin rfl.le (uniqueDiffOn_Icc hb)
  obtain ⟨C, hC⟩ := isCompact_Icc.exists_bound_of_continuousOn hcont
  have hT : ∀ x ∈ S, ‖H x - (d0 + x • d1 + x ^ 2 • ((2:ℝ)⁻¹ • d2))‖ ≤ |C| * x ^ 3 := by
    intro x hx
    have h := taylor_mean_remainder_bound hH hx hC
    have e : taylorWithinEval H 2 S 0 x = d0 + x • d1 + x ^ 2 • ((2:ℝ)⁻¹ • d2) := by
      rw [taylor_within_apply]
      simp only [Finset.sum_range_succ, Finset.sum_range_zero, sub_zero, zero_add,
        Nat.factorial, pow_zero, pow_one, Nat.cast_one, inv_one, one_mul, mul_one, one_smul,
        Nat.cast_ofNat, Nat.cast_mul, Nat.reduceAdd, Nat.reduceMul, Nat.cast_succ]
      module
    rw [e] at h
    refine h.trans ?_
    have hx0 : 0 ≤ x := hx.1
    have : C * (x - 0) ^ (2 + 1) / (Nat.factorial 2 : ℝ) ≤ |C| * x ^ 3 := by
      rw [sub_zero]
      have h2 : (Nat.factorial 2 : ℝ) = 2 := by norm_num [Nat.factorial]
      rw [h2, show x ^ (2 + 1) = x ^ 3 from rfl]
      have hx3 : 0 ≤ x ^ 3 := pow_nonneg hx0 3
      have : C * x ^ 3 ≤ |C| * x ^ 3 := mul_le_mul_of_nonneg_right (le_abs_self C) hx3
      have h3 : 0 ≤ |C| * x ^ 3 := mul_nonneg (abs_nonneg _) hx3
      rw [div_le_iff₀ (by norm_num)]
      nlinarith
    exact this
  obtain ⟨c, hc⟩ := hO.bound
  obtain ⟨ε, hε, hεs⟩ := mem_nhdsGT_iff_exists_Ioo_subset.mp hc
  have hε' : (0:ℝ) < ε := hε
  set e0 : V := d0 - c0 with he0
  set e1 : V := d1 - c1 with he1
  set e2 : V := (2:ℝ)⁻¹ • d2 - c2 with he2
  set K : ℝ := |c| + |C| with hK
  have hK0 : 0 ≤ K := by positivity
  set η : ℝ := min ε b with hη
  have hη0 : 0 < η := lt_min hε' hb
  have hD : ∀ x ∈ Ioo (0:ℝ) η, ‖e0 + x • e1 + x ^ 2 • e2‖ ≤ K * x ^ 3 := by
    intro x hx
    have hxS : x ∈ S := ⟨hx.1.le, (hx.2.trans_le (min_le_right _ _)).le⟩
    have h1 := hT x hxS
    have h2 : ‖H x - (c0 + x • c1 + x ^ 2 • c2)‖ ≤ c * ‖x ^ 3‖ :=
      hεs ⟨hx.1, hx.2.trans_le (min_le_left _ _)⟩
    rw [Real.norm_of_nonneg (pow_nonneg hx.1.le 3)] at h2
    have hx3 : 0 ≤ x ^ 3 := pow_nonneg hx.1.le 3
    have h2' : ‖H x - (c0 + x • c1 + x ^ 2 • c2)‖ ≤ |c| * x ^ 3 :=
      h2.trans (mul_le_mul_of_nonneg_right (le_abs_self c) hx3)
    have e : e0 + x • e1 + x ^ 2 • e2
        = (H x - (c0 + x • c1 + x ^ 2 • c2)) - (H x - (d0 + x • d1 + x ^ 2 • ((2:ℝ)⁻¹ • d2))) := by
      rw [he0, he1, he2]; module
    rw [e]
    calc _ ≤ ‖H x - (c0 + x • c1 + x ^ 2 • c2)‖
          + ‖H x - (d0 + x • d1 + x ^ 2 • ((2:ℝ)⁻¹ • d2))‖ := norm_sub_le _ _
      _ ≤ K * x ^ 3 := by rw [hK]; nlinarith
  have hsmall : ∀ x : ℝ, 0 < x → 3 * x < η → ‖e2‖ ≤ 22 * K * x := by
    intro x hx h3x
    have a1 := hD x ⟨hx, by linarith⟩
    have a2 := hD (2 * x) ⟨by linarith, by linarith⟩
    have a3 := hD (3 * x) ⟨by linarith, h3x⟩
    have e : (2 * x ^ 2) • e2 = (e0 + (3 * x) • e1 + (3 * x) ^ 2 • e2)
        - (2:ℝ) • (e0 + (2 * x) • e1 + (2 * x) ^ 2 • e2) + (e0 + x • e1 + x ^ 2 • e2) := by
      module
    have hn : ‖(2 * x ^ 2) • e2‖ ≤ K * (3 * x) ^ 3 + 2 * (K * (2 * x) ^ 3) + K * x ^ 3 := by
      rw [e]
      calc _ ≤ ‖e0 + (3 * x) • e1 + (3 * x) ^ 2 • e2‖
            + ‖(2:ℝ) • (e0 + (2 * x) • e1 + (2 * x) ^ 2 • e2)‖
            + ‖e0 + x • e1 + x ^ 2 • e2‖ :=
            (norm_add_le _ _).trans (add_le_add (norm_sub_le _ _) le_rfl)
        _ ≤ _ := by
            rw [norm_smul, Real.norm_of_nonneg (by norm_num : (0:ℝ) ≤ 2)]
            linarith
    rw [norm_smul, Real.norm_of_nonneg (by positivity)] at hn
    have hx2 : 0 < 2 * x ^ 2 := by positivity
    have : 2 * x ^ 2 * ‖e2‖ ≤ 2 * x ^ 2 * (22 * K * x) := by
      calc 2 * x ^ 2 * ‖e2‖ ≤ K * (3 * x) ^ 3 + 2 * (K * (2 * x) ^ 3) + K * x ^ 3 := hn
        _ = 2 * x ^ 2 * (22 * K * x) := by ring
    exact le_of_mul_le_mul_left this hx2
  have he2z : e2 = 0 := by
    by_contra hne
    have hpos : 0 < ‖e2‖ := norm_pos_iff.mpr hne
    set x : ℝ := min (η / 4) (‖e2‖ / (44 * K + 44)) with hx
    have hx0 : 0 < x := lt_min (by positivity) (by positivity)
    have hx1 : x ≤ η / 4 := min_le_left _ _
    have hx2 : x ≤ ‖e2‖ / (44 * K + 44) := min_le_right _ _
    have h := hsmall x hx0 (by linarith)
    rw [le_div_iff₀ (by positivity)] at hx2
    nlinarith
  rw [he2] at he2z
  exact sub_eq_zero.mp he2z

end Taylor

section PairSymmetry

open InnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem curvOp_apply (A0 : E →L[ℝ] E →L[ℝ] E) (A1 : E →L[ℝ] E →L[ℝ] E →L[ℝ] E) (a b z : E) :
    curvOp A0 A1 a b z = A1 a b z - A1 b a z + A0 a (A0 b z) - A0 b (A0 a z) := by
  simp [curvOp]

/-- **Metric compatibility at second order gives skewness.** `G` is the metric at the base
point, `G1 a = ∂_a G`, `G2 b a = ∂_b ∂_a G`. `c0` is metric compatibility
`∂_a G = Γ(a)ᵀ G + G Γ(a)` at the base point, `c1` is its derivative in the direction `b`, and
`hsym` is the symmetry of the second derivative of `G`. Then `G R(a,b)` is skew:
`g(R(a,b) z, w) = -g(R(a,b) w, z)`. -/
theorem curvOp_skew {G : E →L[ℝ] E} {A0 : E →L[ℝ] E →L[ℝ] E}
    {A1 : E →L[ℝ] E →L[ℝ] E →L[ℝ] E} {G1 : E → E →L[ℝ] E} {G2 : E → E → E →L[ℝ] E}
    (hGs : ∀ v w, ⟪v, G w⟫_ℝ = ⟪G v, w⟫_ℝ)
    (c0 : ∀ a v w, ⟪v, G1 a w⟫_ℝ = ⟪A0 a v, G w⟫_ℝ + ⟪v, G (A0 a w)⟫_ℝ)
    (c1 : ∀ b a v w, ⟪v, G2 b a w⟫_ℝ = ⟪A1 b a v, G w⟫_ℝ + ⟪A0 a v, G1 b w⟫_ℝ
      + ⟪v, G1 b (A0 a w)⟫_ℝ + ⟪v, G (A1 b a w)⟫_ℝ)
    (hsym : ∀ a b v w, ⟪v, G2 a b w⟫_ℝ = ⟪v, G2 b a w⟫_ℝ) (a b z w : E) :
    ⟪w, G (curvOp A0 A1 a b z)⟫_ℝ = -⟪z, G (curvOp A0 A1 a b w)⟫_ℝ := by
  have hsw : ∀ x y, ⟪x, G y⟫_ℝ = ⟪y, G x⟫_ℝ := fun x y => by rw [hGs, real_inner_comm]
  simp only [curvOp_apply, map_add, map_sub, inner_add_right, inner_sub_right]
  linarith [c1 b a z w, c1 a b z w, hsym a b z w,
    c0 b (A0 a z) w, c0 b z (A0 a w), c0 a (A0 b z) w, c0 a z (A0 b w),
    hsw (A1 b a z) w, hsw (A1 a b z) w, hsw (A0 b (A0 a z)) w, hsw (A0 a (A0 b z)) w,
    hsw (A0 a z) (A0 b w), hsw (A0 b z) (A0 a w)]

/-- **First Bianchi identity** for a torsion-free connection: `t0` is the symmetry of the
connection at the base point, `t1` the symmetry of its derivative. -/
theorem curvOp_bianchi {A0 : E →L[ℝ] E →L[ℝ] E} {A1 : E →L[ℝ] E →L[ℝ] E →L[ℝ] E}
    (t0 : ∀ a b, A0 a b = A0 b a) (t1 : ∀ c a b, A1 c a b = A1 c b a) (a b c : E) :
    curvOp A0 A1 a b c + curvOp A0 A1 b c a + curvOp A0 A1 c a b = 0 := by
  simp only [curvOp_apply]
  rw [t1 a b c, t1 b a c, t1 c a b, t0 b c, t0 a c, t0 a b]
  abel

omit [NormedAddCommGroup E] [InnerProductSpace ℝ E] in
/-- **Pair symmetry** from skewness in each pair and the first Bianchi identity. -/
theorem pair_symm (T : E → E → E → E → ℝ) (h1 : ∀ w z a b, T w z a b = -T z w a b)
    (h2 : ∀ w z a b, T w z a b = -T w z b a)
    (h3 : ∀ w z a b, T w z a b + T w a b z + T w b z a = 0) (w z a b : E) :
    T w z a b = T a b w z := by
  linarith [h3 w z a b, h3 z w a b, h3 a b w z, h3 b a w z, h1 w a b z, h2 a w b z,
    h1 w b z a, h1 z a b w, h1 z b w a, h2 b z w a, h1 z w a b, h1 b a w z]

end PairSymmetry

end KerrW1s

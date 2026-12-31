import KerrW1s.Holonomy
import KerrW1s.NoStop
import KerrW1s.Frame
import KerrW1s.Vandermonde
import KerrW1s.Jensen

/-!
# Tier 2: Lemma 3.2 of VERIFY.md for an abstract holonomy datum

`HolonomyDatum` lists the objects of the proof (parameter space, charts, frame matrices along
the loops, chart transport, frame holonomy, curvature component). `HolonomyDatum.Valid` lists
every property of these objects that Lean does **not** prove. `lemma_3_2` proves the two
conclusions (3.2) and (3.3) from them. Steps 1, 3 (Jensen and Tonelli), 4, 5, 6 and the
algebraic part of Step 7 are proved inside.
-/

namespace KerrW1s

open MeasureTheory Set InnerProductSpace

/-- `ℝ^4` with the Euclidean norm. Frame columns and chart columns are elements of `E4`. -/
abbrev E4 := EuclideanSpace ℝ (Fin 4)

/-- `4 × 4` matrices as operators on `ℝ^4`, with the operator norm. -/
abbrev Op := E4 →L[ℝ] E4

/-- The frame vector `F1 = r⁻¹ ∂_v` as a frame column: the basis vector with index 1. -/
noncomputable def F1 : E4 := EuclideanSpace.single 1 1

/-- The frame columns of the three fields `X = ∂_θ1, ∂_θ2, ∂_θ1 + ∂_θ2`. -/
noncomputable def Xvec (X : Fin 3) : E4 :=
  if X = 0 then EuclideanSpace.single 2 1
  else if X = 1 then EuclideanSpace.single 3 1
  else EuclideanSpace.single 2 1 + EuclideanSpace.single 3 1

theorem norm_F1 : ‖F1‖ = 1 := by simp [F1]

theorem norm_Xvec_le (X : Fin 3) : ‖Xvec X‖ ≤ Real.sqrt 2 := by
  have h1 : (1:ℝ) ≤ Real.sqrt 2 := Real.one_le_sqrt.mpr (by norm_num)
  fin_cases X
  · simp [Xvec]
  · simp [Xvec]
  · have : Xvec (2 : Fin 3) = EuclideanSpace.single 2 1 + EuclideanSpace.single 3 1 := by
      simp [Xvec]
    show ‖Xvec (2 : Fin 3)‖ ≤ _
    rw [this, EuclideanSpace.norm_eq]
    refine Real.sqrt_le_sqrt ?_
    simp [Fin.sum_univ_four]
    norm_num

/-- The parameters of Section 3.1 of VERIFY.md. The number of nodes is `N = n + 1`, and the
number of charts is `B = Bn`. -/
structure Params where
  /-- integrability exponent of the Christoffel array -/
  s : ℝ
  /-- `N - 1`, where `N` is the number of nodes -/
  n : ℕ
  /-- the number of charts, equal to the bound `B` -/
  Bn : ℕ
  C0 : ℝ
  Q : ℝ
  r : ℝ
  q0 : ℝ
  l : ℝ
  R : ℝ
  C2 : ℝ
  C3 : ℝ

namespace Params

variable (p : Params)

/-- The number of nodes `N`. -/
def N : ℕ := p.n + 1

/-- The bound `B` as a real number. -/
noncomputable def B : ℝ := p.Bn

/-- The constant `C1` of Section 3.1. -/
noncomputable def C1 : ℝ := KerrW1s.C1 p.C0 p.B

/-- The constant `K = 2 C1 + 1` of Section 3.1. -/
noncomputable def K : ℝ := 2 * p.C1 + 1

/-- The constant `v_N`: the `l¹` norm of the row `k = 2` of the inverse of the Vandermonde
matrix `(j^k)`, `0 ≤ j, k ≤ N - 1`. -/
noncomputable def vN : ℝ := if h : 2 < p.n + 1 then KerrW1s.vN (p.n + 1) ⟨2, h⟩ else 0

/-- The right side of (3.2). -/
noncomputable def measBound : ℝ :=
  12 * ((p.N : ℝ) - 1) * p.q0 * p.C0 ^ 2 * p.B ^ (3 + p.s) * p.r⁻¹ * p.R ^ (-p.s)

/-- The right side of (3.3). -/
noncomputable def curvBound : ℝ :=
  3 / 2 * Real.sqrt 2 * p.C0 * p.vN *
    (8 * Real.sqrt 2 * p.C1 ^ 2 * p.K * p.N * p.r * p.R / p.l
      + p.C3 * (p.N : ℝ) ^ p.N * p.Q ^ (2 * p.N) * p.l ^ (p.N - 2))

/-- The conditions on the parameters: Section 3.1 and (S1), (S2), (S3) of Lemma 3.2.
(S0) is used only to keep the loops inside the domain of the metric; it is geometric and does
not appear here. `s ≥ 1` is sufficient for the lemma; `s > 1` is needed only for the rates. -/
structure Admissible : Prop where
  hs : 1 ≤ p.s
  hn : 2 ≤ p.n
  hC0 : 1 ≤ p.C0
  hBn : 1 ≤ p.Bn
  hr : 0 < p.r
  hq0 : 0 ≤ p.q0
  hl : 0 < p.l
  hR : 0 < p.R
  hC2 : 0 ≤ p.C2
  S1 : 4 * p.C2 * p.K * p.N * p.l * p.Q ^ 2 ≤ 1 / 2
  S2 : 4 * Real.sqrt 2 * p.K ^ 2 * p.N * p.l * p.r * p.R ≤ 1 / 2
  S3 : 4 * Real.sqrt 2 * p.K * p.N * p.l * p.r < 1 / (2 * p.B)

end Params

/-- The objects of the proof of Lemma 3.2. A loop is indexed by a field `X : Fin 3` and a size
`j : Fin n` (the size is `(j+1) l`). The loop parameter is `t ∈ [0,4]`; edge `e` is
`[e, e+1]`. -/
structure HolonomyDatum (p : Params) where
  /-- the parameter space `P` (points `(x,m)`) -/
  Ω : Type
  [mΩ : MeasurableSpace Ω]
  /-- Lebesgue measure on the parameter space -/
  ν : Measure Ω
  [sfin : SFinite ν]
  /-- the good set `P_g` -/
  Pg : Set Ω
  /-- the null set of Step 3 (where the weak and the smooth Christoffel arrays differ) -/
  Nul : Set Ω
  /-- Lebesgue measure on the chart images -/
  μ : Measure E4
  /-- the selected chart of a parameter point -/
  chart : Ω → Fin p.Bn
  /-- the pointwise norm `|Γ~_c|` of the chart Christoffel array -/
  Γn : Fin p.Bn → E4 → ℝ
  /-- Gram matrix `G` of the frame at the base point -/
  G : Ω → Op
  Ginv : Ω → Op
  /-- matrix of the extended metric in the chart at the base point -/
  gt : Ω → Op
  gtinv : Ω → Op
  /-- chart components of the frame at the base point -/
  M0 : Ω → Op
  /-- frame column of the unit timelike vector -/
  U : Ω → E4
  /-- chart components of the frame along the loop -/
  M : Ω → Fin 3 → Fin p.n → ℝ → Op
  /-- frame connection matrix `A` along the loop -/
  A : Ω → Fin 3 → Fin p.n → ℝ → Op
  /-- chart Christoffel matrix `Γ~_c(M f)` along the loop -/
  Gc : Ω → Fin 3 → Fin p.n → ℝ → Op
  /-- chart parallel transport along the loop -/
  P : Ω → Fin 3 → Fin p.n → ℝ → Op
  /-- chart position along the loop -/
  y : Ω → Fin 3 → Fin p.n → ℝ → E4
  /-- frame velocity along the loop -/
  f : Ω → Fin 3 → Fin p.n → ℝ → E4
  /-- frame holonomy `H_{x,X}(λ)` of the rectangle of size `λ` -/
  Hol : Ω → Fin 3 → ℝ → Op
  /-- the curvature values `D(X,X)` for the three fields -/
  curv : Ω → Fin 3 → ℝ
  /-- the curvature component `D(∂_θA, ∂_θB)` -/
  D : Ω → Fin 2 → Fin 2 → ℝ

attribute [instance] HolonomyDatum.mΩ HolonomyDatum.sfin

namespace HolonomyDatum

variable {p : Params} (d : HolonomyDatum p)

/-- The stop was not reached on `[0,t)`: `‖M‖ < K` and the chart displacement is below
`1/(2B)`. -/
def Pre (ω : d.Ω) (X : Fin 3) (j : Fin p.n) (t : ℝ) : Prop :=
  PreStop (d.M ω X j) (d.y ω X j) p.K (1 / (2 * p.B)) t

open Classical in
/-- The stopped integrand `1{before the stop} |Γ~_c(y(t))|`, zero outside the good set. -/
noncomputable def stopped (X : Fin 3) (j : Fin p.n) (ω : d.Ω) (t : ℝ) : ENNReal :=
  if ω ∈ d.Pg ∧ d.Pre ω X j t then ENNReal.ofReal (d.Γn (d.chart ω) (d.y ω X j t)) else 0

/-- The good parameter points with selected chart `c` that are before the stop at time `t`. -/
def piece (X : Fin 3) (j : Fin p.n) (t : ℝ) (c : Fin p.Bn) : Set d.Ω :=
  {ω | ω ∈ d.Pg ∧ d.chart ω = c ∧ d.Pre ω X j t}

/-- The second Taylor coefficient `C_2` of the frame holonomy at `λ = 0`. -/
noncomputable def C₂ (ω : d.Ω) (X : Fin 3) : Op :=
  (2:ℝ)⁻¹ • iteratedDerivWithin 2 (d.Hol ω X) (Icc 0 (p.n * p.l)) 0

/-- The properties of a holonomy datum that are assumed at every level of the project. -/
structure ValidCore : Prop where
  -- Measure theory (Steps 2 and 3).
  /-- `P_g` is measurable. -/
  meas_Pg : MeasurableSet d.Pg
  /-- The stopped integrand is jointly measurable in the parameter point and the time. -/
  meas_stopped : ∀ X j, Measurable (Function.uncurry (d.stopped X j))
  /-- The pieces are measurable. -/
  meas_piece : ∀ X j, ∀ t ∈ Icc (0:ℝ) 4, ∀ c, MeasurableSet (d.piece X j t c)
  /-- The exceptional set of Step 3 is null. -/
  null_Nul : d.ν d.Nul = 0
  Γn_nonneg : ∀ c y, 0 ≤ d.Γn c y
  /-- (H2): `‖Γ~_c‖_{L^s(V_c)} ≤ B`. -/
  Γn_Ls : ∀ c, ∫⁻ y, ENNReal.ofReal (d.Γn c y) ^ p.s ∂d.μ ≤ ENNReal.ofReal (p.B ^ p.s)
  /-- Step 3, change of variables: `dx dm ≤ q0 C0² B² r⁻¹ dy` under the map
  `(x,m) ↦ chart position at time t`, on each piece, tested against `|Γ~_c|^s`. -/
  change_of_variables : ∀ X j c, ∀ t ∈ Icc (0:ℝ) 4,
    ∫⁻ ω in d.piece X j t c, ENNReal.ofReal (d.Γn c (d.y ω X j t)) ^ p.s ∂d.ν
      ≤ ENNReal.ofReal (p.q0 * p.C0 ^ 2 * p.B ^ 2 * p.r⁻¹)
        * ∫⁻ y, ENNReal.ofReal (d.Γn c y) ^ p.s ∂d.μ
  -- The base point (Step 1), for good parameter points.
  G_symm : ∀ ω ∈ d.Pg, ∀ v w, ⟪v, d.G ω w⟫_ℝ = ⟪d.G ω v, w⟫_ℝ
  gt_symm : ∀ ω ∈ d.Pg, ∀ v w, ⟪v, d.gt ω w⟫_ℝ = ⟪d.gt ω v, w⟫_ℝ
  G_inv : ∀ ω ∈ d.Pg, ∀ v, d.G ω (d.Ginv ω v) = v ∧ d.Ginv ω (d.G ω v) = v
  gt_inv : ∀ ω ∈ d.Pg, ∀ v, d.gt ω (d.gtinv ω v) = v
  /-- `G = M0ᵀ g~ M0`: the embedding is isometric. -/
  gram : ∀ ω ∈ d.Pg, ∀ v w, ⟪v, d.G ω w⟫_ℝ = ⟪d.M0 ω v, d.gt ω (d.M0 ω w)⟫_ℝ
  /-- `U` is unit timelike. -/
  U_unit : ∀ ω ∈ d.Pg, ⟪d.U ω, d.G ω (d.U ω)⟫_ℝ = -1
  /-- `g` is Lorentzian. -/
  lorentz : ∀ ω ∈ d.Pg, IsLorentzian (d.G ω)
  /-- (H1), (H3): `|G|, |G⁻¹|, |U| ≤ C0`. -/
  bound_C0 : ∀ ω ∈ d.Pg, ‖d.G ω‖ ≤ p.C0 ∧ ‖d.Ginv ω‖ ≤ p.C0 ∧ ‖d.U ω‖ ≤ p.C0
  /-- (H2), (H3): `|g~_c|, |g~_c⁻¹|, |U_c| ≤ B` at the base point. -/
  bound_B : ∀ ω ∈ d.Pg, ‖d.gt ω‖ ≤ p.B ∧ ‖d.gtinv ω‖ ≤ p.B ∧ ‖d.M0 ω (d.U ω)‖ ≤ p.B
  -- The loops (Steps 2, 5, 6), for good parameter points outside the null set.
  M_zero : ∀ ω ∈ d.Pg \ d.Nul, ∀ X j, d.M ω X j 0 = d.M0 ω
  /-- `M` and `y` are continuous on the whole loop. In the application they are the frame
  matrix and the chart position frozen at the stop time, so that they are defined on all of
  `[0,4]`. All other loop properties are required only before the stop. -/
  M_cont : ∀ ω ∈ d.Pg \ d.Nul, ∀ X j, ContinuousOn (d.M ω X j) (Icc 0 4)
  y_cont : ∀ ω ∈ d.Pg \ d.Nul, ∀ X j, ContinuousOn (d.y ω X j) (Icc 0 4)
  /-- (3.5) and `y' = M f` in integral form, `|A| ≤ N l C2 Q²`, `|f| ≤ √2 N l r`, and
  `|Γ~_c(M f)| ≤ |Γ~_c| |M f|` for almost every time; all before the stop. -/
  loop_ode : ∀ ω ∈ d.Pg \ d.Nul, ∀ X j, ∀ t ∈ Icc (0:ℝ) 4, d.Pre ω X j t →
    LoopODE (d.M ω X j) (d.A ω X j) (d.Gc ω X j) (d.y ω X j) (d.f ω X j)
      (fun u => d.Γn (d.chart ω) (d.y ω X j u))
      (p.N * p.l * p.C2 * p.Q ^ 2) (Real.sqrt 2 * p.N * p.l * p.r) t
  /-- Chart parallel transport `P' = -Γ~_c(M f) P`, `P(0) = 1`, in integral form, if the whole
  loop is before the stop. -/
  transport : ∀ ω ∈ d.Pg \ d.Nul, ∀ X j, d.Pre ω X j 4 →
    ContinuousOn (d.P ω X j) (Icc 0 4) ∧
      ∀ t ∈ Icc (0:ℝ) 4, d.P ω X j t = 1 - ∫ u in (0:ℝ)..t, d.Gc ω X j u * d.P ω X j u
  hol_zero : ∀ ω ∈ d.Pg \ d.Nul, ∀ X, d.Hol ω X 0 = 1
  -- Step 7: smoothness of the holonomy in the size of the rectangle.
  /-- `H_{x,X}(λ)` is `C^N` in `λ` on `[0, (N-1) l]`. -/
  hol_smooth : ∀ ω ∈ d.Pg \ d.Nul, ∀ X,
    ContDiffOn ℝ (p.n + 1) (d.Hol ω X) (Icc 0 (p.n * p.l))
  /-- `|∂_λ^N H| ≤ C3 Q^{2N}`. -/
  hol_deriv : ∀ ω ∈ d.Pg \ d.Nul, ∀ X, ∀ x ∈ Icc (0:ℝ) (p.n * p.l),
    ‖iteratedDerivWithin (p.n + 1) (d.Hol ω X) (Icc 0 (p.n * p.l)) x‖ ≤ p.C3 * p.Q ^ (2 * p.N)

/-- **Everything that `lemma_3_2` assumes.** `ValidCore` plus three geometric identities.
`GeomDatum.valid` (Geom.lean) proves the last two from the definition of the holonomy and of
the curvature. -/
structure Valid : Prop extends ValidCore d where
  /-- The loop closes: the frame holonomy of the loop of size `(j+1) l` is `M0⁻¹ P(4) M0`. -/
  hol_closed : ∀ ω ∈ d.Pg \ d.Nul, ∀ X j, d.Pre ω X j 4 → ∀ Minv : Op, Minv * d.M0 ω = 1 →
    d.Hol ω X ((((j : ℕ) : ℝ) + 1) * p.l) = Minv * d.P ω X j 4 * d.M0 ω
  /-- The quadratic holonomy coefficient is the curvature: `g(C_2 F1, X) = ± D(X,X)`. -/
  curv_ident : ∀ ω ∈ d.Pg \ d.Nul, ∀ X,
    |d.curv ω X| = |⟪Xvec X, d.G ω (d.C₂ ω X F1)⟫_ℝ|
  /-- `D` is symmetric and bilinear: `D(X,X)` for `X = ∂_θ1, ∂_θ2, ∂_θ1 + ∂_θ2`. -/
  polar : ∀ ω ∈ d.Pg \ d.Nul, d.D ω 0 0 = d.curv ω 0 ∧ d.D ω 1 1 = d.curv ω 1 ∧
    d.D ω 1 0 = d.D ω 0 1 ∧ d.curv ω 2 = d.D ω 0 0 + 2 * d.D ω 0 1 + d.D ω 1 1


end HolonomyDatum

/-- Translation of a unit interval in a lower integral. -/
theorem setLIntegral_Icc_shift (F : ℝ → ENNReal) (a : ℝ) :
    ∫⁻ σ in Icc (0:ℝ) 1, F (a + σ) = ∫⁻ u in Icc a (a + 1), F u := by
  rw [← lintegral_indicator measurableSet_Icc, ← lintegral_indicator measurableSet_Icc,
    ← lintegral_add_left_eq_self (fun u => (Icc a (a + 1)).indicator F u) a]
  refine lintegral_congr fun σ => ?_
  have hiff : σ ∈ Icc (0:ℝ) 1 ↔ a + σ ∈ Icc a (a + 1) := by
    simp only [mem_Icc]; constructor <;> rintro ⟨h1, h2⟩ <;> constructor <;> linarith
  by_cases h : σ ∈ Icc (0:ℝ) 1
  · rw [indicator_of_mem h, indicator_of_mem (hiff.mp h)]
  · rw [indicator_of_notMem h, indicator_of_notMem (fun h' => h (hiff.mpr h'))]

/-- **Lemma 3.2 of VERIFY.md (averaged holonomy obstruction in `L^s`) for an abstract
holonomy datum.**

`p` are the parameters with the conditions of Section 3.1 and (S1)–(S3). `d` is a holonomy
datum that satisfies the properties `HolonomyDatum.Valid`. Then there is a measurable set
`Z ⊆ P_g` with `ν(Z) ≤ 12 (N-1) q0 C0² B^{3+s} r⁻¹ R^{-s}` (3.2), and for every parameter point
in `P_g \ Z` every component of `D` is bounded by
`(3/2) √2 C0 v_N (8 √2 C1² K N r R / l + C3 N^N Q^{2N} l^{N-2})` (3.3). -/
theorem lemma_3_2 (p : Params) (hp : p.Admissible) (d : HolonomyDatum p) (hd : d.Valid) :
    ∃ Z : Set d.Ω, Z ⊆ d.Pg ∧ MeasurableSet Z ∧
      d.ν Z ≤ ENNReal.ofReal p.measBound ∧
      ∀ ω ∈ d.Pg \ Z, ∀ a b, |d.D ω a b| ≤ p.curvBound := by
  classical
  -- constants
  have hB1 : 1 ≤ p.B := by unfold Params.B; exact_mod_cast hp.hBn
  have hB0 : 0 < p.B := by linarith
  have hC1 : 1 ≤ p.C1 := one_le_C1 hp.hC0 hB1
  have hK1 : 1 ≤ p.K := by unfold Params.K; linarith
  have hK0 : 0 ≤ p.K := by linarith
  have hN : (p.N : ℝ) = p.n + 1 := by simp [Params.N]
  have hNpos : 0 < (p.N : ℝ) := by rw [hN]; positivity
  have hsqrt2 : 0 ≤ Real.sqrt 2 := Real.sqrt_nonneg _
  have hl := hp.hl
  have hr := hp.hr
  have hR := hp.hR
  set α : ℝ := p.N * p.l * p.C2 * p.Q ^ 2 with hαdef
  set φ : ℝ := Real.sqrt 2 * p.N * p.l * p.r with hφdef
  set ρ : ℝ := 4 * p.R with hρdef
  set τ : ℝ := p.K * φ * ρ with hτdef
  have hα : 0 ≤ α := by have := hp.hC2; positivity
  have hφ : 0 ≤ φ := by positivity
  have hρ : 0 ≤ ρ := by positivity
  have hKφ : 0 ≤ p.K * φ := mul_nonneg hK0 hφ
  have hτ0 : 0 ≤ τ := by positivity
  have hS12 : 4 * p.K * α + p.K ^ 2 * φ * ρ ≤ 1 := by
    have e1 : 4 * p.K * α = 4 * p.C2 * p.K * p.N * p.l * p.Q ^ 2 := by rw [hαdef]; ring
    have e2 : p.K ^ 2 * φ * ρ = 4 * Real.sqrt 2 * p.K ^ 2 * p.N * p.l * p.r * p.R := by
      rw [hφdef, hρdef]; ring
    rw [e1, e2]; linarith [hp.S1, hp.S2]
  have hS3 : 4 * p.K * φ < 1 / (2 * p.B) := by
    have e : 4 * p.K * φ = 4 * Real.sqrt 2 * p.K * p.N * p.l * p.r := by rw [hφdef]; ring
    rw [e]; exact hp.S3
  have hτhalf : τ ≤ 1 / 2 := by
    have e : τ * p.K = 4 * Real.sqrt 2 * p.K ^ 2 * p.N * p.l * p.r * p.R := by
      rw [hτdef, hφdef, hρdef]; ring
    have : τ ≤ τ * p.K := le_mul_of_one_le_right hτ0 hK1
    linarith [hp.S2]
  -- the edge integrands
  let fe : (Fin 3 × Fin p.n) × Fin 4 → d.Ω → ℝ → ENNReal :=
    fun e ω σ => d.stopped e.1.1 e.1.2 ω (((e.2 : ℕ) : ℝ) + σ)
  have hfe : ∀ e, Measurable (Function.uncurry (fe e)) := by
    intro e
    have hm : Measurable fun q : d.Ω × ℝ => (q.1, (((e.2 : ℕ) : ℝ) + q.2)) :=
      measurable_fst.prodMk (measurable_const.add measurable_snd)
    exact (hd.meas_stopped e.1.1 e.1.2).comp hm
  obtain ⟨Aen, hAen⟩ : ∃ A : ENNReal, A = (p.Bn : ENNReal) *
    (ENNReal.ofReal (p.q0 * p.C0 ^ 2 * p.B ^ 2 * p.r⁻¹) * ENNReal.ofReal (p.B ^ p.s)) :=
    ⟨_, rfl⟩
  have hslice : ∀ e, ∀ σ ∈ Icc (0:ℝ) 1, ∫⁻ ω, fe e ω σ ^ p.s ∂d.ν ≤ Aen := by
    rintro ⟨⟨X, j⟩, e⟩ σ hσ
    have ht : ((e : ℕ) : ℝ) + σ ∈ Icc (0:ℝ) 4 := by
      have h3 : ((e : ℕ) : ℝ) ≤ 3 := by exact_mod_cast Nat.lt_succ_iff.mp e.2
      have h0 : (0:ℝ) ≤ ((e : ℕ) : ℝ) := by positivity
      exact ⟨by linarith [hσ.1], by linarith [hσ.2]⟩
    rw [hAen]
    refine slice_bound_of_pushforward d.ν d.μ (d.piece X j (((e : ℕ) : ℝ) + σ))
      (hd.meas_piece X j _ ht) ?_ (fun ω => d.y ω X j (((e : ℕ) : ℝ) + σ))
      (fun c y => ENNReal.ofReal (d.Γn c y)) _ ?_
      (fun c => hd.change_of_variables X j c _ ht) hd.Γn_Ls (by linarith [hp.hs])
    · intro c c' hne
      rw [Set.disjoint_left]
      rintro ω ⟨-, h1, -⟩ ⟨-, h2, -⟩
      exact hne (h1.symm.trans h2)
    · intro ω
      show d.stopped X j ω (((e : ℕ) : ℝ) + σ) ≤ _
      unfold HolonomyDatum.stopped
      split_ifs with h
      · have hmem : ω ∈ d.piece X j (((e : ℕ) : ℝ) + σ) (d.chart ω) := ⟨h.1, rfl, h.2⟩
        calc ENNReal.ofReal (d.Γn (d.chart ω) (d.y ω X j (((e : ℕ) : ℝ) + σ)))
            = (d.piece X j (((e : ℕ) : ℝ) + σ) (d.chart ω)).indicator
                (fun ω' => ENNReal.ofReal (d.Γn (d.chart ω) (d.y ω' X j (((e : ℕ) : ℝ) + σ)))) ω := by
              rw [indicator_of_mem hmem]
          _ ≤ _ := Finset.single_le_sum
              (f := fun c => (d.piece X j (((e : ℕ) : ℝ) + σ) c).indicator
                (fun ω => ENNReal.ofReal (d.Γn c (d.y ω X j (((e : ℕ) : ℝ) + σ)))) ω)
              (fun _ _ => by simp) (Finset.mem_univ (d.chart ω))
      · simp
  have hRne : ENNReal.ofReal p.R ≠ 0 := (ENNReal.ofReal_pos.mpr hR).ne'
  have hexc := exceptional_set_bound d.ν hfe hp.hs hRne ENNReal.ofReal_ne_top hslice
  set Z0 : Set d.Ω := {ω | ∃ e, ENNReal.ofReal p.R < ∫⁻ σ in Icc (0:ℝ) 1, fe e ω σ} with hZ0
  have hZ0meas : MeasurableSet Z0 := by
    have : Z0 = ⋃ e, {ω | ENNReal.ofReal p.R < ∫⁻ σ in Icc (0:ℝ) 1, fe e ω σ} := by
      ext ω; simp [hZ0]
    rw [this]
    exact MeasurableSet.iUnion fun e =>
      measurableSet_lt measurable_const (hfe e).lintegral_prod_right'
  refine ⟨(Z0 ∪ toMeasurable d.ν d.Nul) ∩ d.Pg, inter_subset_right,
    (hZ0meas.union (measurableSet_toMeasurable _ _)).inter hd.meas_Pg, ?_, ?_⟩
  · -- the measure bound (3.2)
    have hcard : (Fintype.card ((Fin 3 × Fin p.n) × Fin 4) : ENNReal)
        = ENNReal.ofReal (12 * p.n) := by
      simp only [Fintype.card_prod, Fintype.card_fin]
      rw [← ENNReal.ofReal_natCast]
      congr 1; push_cast; ring
    have e1 : ENNReal.ofReal p.R ^ p.s = ENNReal.ofReal (p.R ^ p.s) :=
      ENNReal.ofReal_rpow_of_pos hR
    have e2 : (p.Bn : ENNReal) = ENNReal.ofReal p.B := by
      unfold Params.B; rw [ENNReal.ofReal_natCast]
    have hRs : 0 < p.R ^ p.s := Real.rpow_pos_of_pos hR _
    have hBs : 0 < p.B ^ p.s := Real.rpow_pos_of_pos hB0 _
    have hκ : 0 ≤ p.q0 * p.C0 ^ 2 * p.B ^ 2 * p.r⁻¹ := by
      have := hp.hq0; positivity
    have hreal : 12 * (p.n : ℝ) * (p.B * (p.q0 * p.C0 ^ 2 * p.B ^ 2 * p.r⁻¹ * p.B ^ p.s)
        / p.R ^ p.s) = p.measBound := by
      unfold Params.measBound
      have h3 : p.B ^ (3 + p.s) = p.B ^ 3 * p.B ^ p.s := by
        rw [Real.rpow_add hB0, show (3:ℝ) = ((3:ℕ):ℝ) by norm_num, Real.rpow_natCast]
      rw [h3, Real.rpow_neg hR.le, hN]
      field_simp
      ring
    calc d.ν ((Z0 ∪ toMeasurable d.ν d.Nul) ∩ d.Pg)
        ≤ d.ν (Z0 ∪ toMeasurable d.ν d.Nul) := measure_mono inter_subset_left
      _ ≤ d.ν Z0 + d.ν (toMeasurable d.ν d.Nul) := measure_union_le _ _
      _ = d.ν Z0 := by rw [measure_toMeasurable, hd.null_Nul, add_zero]
      _ ≤ Fintype.card ((Fin 3 × Fin p.n) × Fin 4) * (Aen / ENNReal.ofReal p.R ^ p.s) := hexc
      _ = ENNReal.ofReal p.measBound := by
          rw [hcard, hAen, e1, e2, ← ENNReal.ofReal_mul hκ, ← ENNReal.ofReal_mul hB0.le,
            ← ENNReal.ofReal_div_of_pos hRs, ← ENNReal.ofReal_mul (by positivity), hreal]
  · -- the curvature bound (3.3)
    rintro ω ⟨hωPg, hωZ⟩
    have hωN : ω ∉ d.Nul := fun h => hωZ ⟨Or.inr (subset_toMeasurable _ _ h), hωPg⟩
    have hω : ω ∈ d.Pg \ d.Nul := ⟨hωPg, hωN⟩
    have hI : ∀ e, ∫⁻ σ in Icc (0:ℝ) 1, fe e ω σ ≤ ENNReal.ofReal p.R := by
      intro e
      by_contra h
      exact hωZ ⟨Or.inl ⟨e, not_le.mp h⟩, hωPg⟩
    -- Step 1 at the base point
    obtain ⟨bG, bGinv, bU⟩ := hd.bound_C0 ω hωPg
    obtain ⟨bgt, bgtinv, bMU⟩ := hd.bound_B ω hωPg
    obtain ⟨hM0, Minv, hMinvL, -, hMinvn⟩ :=
      frame_comparison hp.hC0 hB1 (hd.G_symm ω hωPg) (hd.gt_symm ω hωPg)
        (fun v => (hd.G_inv ω hωPg v).1) (fun v => (hd.G_inv ω hωPg v).2) (hd.gt_inv ω hωPg)
        (hd.gram ω hωPg) (hd.U_unit ω hωPg)
        (isLorentzian_orthogonal_nonneg (hd.lorentz ω hωPg) (hd.U_unit ω hωPg))
        bG bGinv bU bgt bgtinv bMU
    set mm : ℝ := p.C1 ^ 2 * (2 * τ) with hmm
    have hmm0 : 0 ≤ mm := by positivity
    -- Steps 4, 5, 6 for one loop
    have hloopbound : ∀ (X : Fin 3) (j : Fin p.n),
        ‖d.Hol ω X ((((j : ℕ) : ℝ) + 1) * p.l) - 1‖ ≤ mm := by
      intro X j
      set γ : ℝ → ℝ := fun u => d.Γn (d.chart ω) (d.y ω X j u) with hγdef
      have hγint : ∀ t ∈ Icc (0:ℝ) 4, d.Pre ω X j t →
          ∫⁻ u in Ioc (0:ℝ) t, ENNReal.ofReal (γ u) ≤ ENNReal.ofReal ρ := by
        intro t ht hpre
        have hst : ∀ u ∈ Ioo (0:ℝ) t, ENNReal.ofReal (γ u) = d.stopped X j ω u := by
          intro u hu
          have hpu : d.Pre ω X j u := fun v hv => hpre v ⟨hv.1, hv.2.trans hu.2⟩
          simp [HolonomyDatum.stopped, hωPg, hpu, hγdef]
        have hsub : Ioo (0:ℝ) t ⊆ ⋃ e : Fin 4, Icc (((e : ℕ) : ℝ)) (((e : ℕ) : ℝ) + 1) := by
          intro u hu
          have hu4 : u < 4 := hu.2.trans_le ht.2
          have hfl : ⌊u⌋₊ < 4 := (Nat.floor_lt hu.1.le).mpr (by exact_mod_cast hu4)
          refine mem_iUnion.mpr ⟨⟨⌊u⌋₊, hfl⟩, ?_, ?_⟩
          · exact Nat.floor_le hu.1.le
          · exact (Nat.lt_floor_add_one u).le
        calc ∫⁻ u in Ioc (0:ℝ) t, ENNReal.ofReal (γ u)
            = ∫⁻ u in Ioo (0:ℝ) t, ENNReal.ofReal (γ u) :=
              setLIntegral_congr Ioo_ae_eq_Ioc.symm
          _ = ∫⁻ u in Ioo (0:ℝ) t, d.stopped X j ω u :=
              setLIntegral_congr_fun measurableSet_Ioo hst
          _ ≤ ∫⁻ u in ⋃ e : Fin 4, Icc (((e : ℕ) : ℝ)) (((e : ℕ) : ℝ) + 1),
                d.stopped X j ω u := lintegral_mono_set hsub
          _ ≤ ∑' e : Fin 4, ∫⁻ u in Icc (((e : ℕ) : ℝ)) (((e : ℕ) : ℝ) + 1),
                d.stopped X j ω u := lintegral_iUnion_le _ _
          _ = ∑ e : Fin 4, ∫⁻ σ in Icc (0:ℝ) 1, fe ((X, j), e) ω σ := by
              rw [tsum_fintype]
              refine Finset.sum_congr rfl fun e _ => ?_
              exact (setLIntegral_Icc_shift (d.stopped X j ω) _).symm
          _ ≤ ∑ _e : Fin 4, ENNReal.ofReal p.R := Finset.sum_le_sum fun e _ => hI _
          _ = ENNReal.ofReal ρ := by
              rw [hρdef, ENNReal.ofReal_mul (by norm_num)]
              simp
      have hns := no_stop (C1 := p.C1) (K := p.K) (d := 1 / (2 * p.B)) (T := 4) (α := α)
        (φ := φ) (ρ := ρ) (by linarith) rfl hα hφ hρ (hd.M_cont ω hω X j) (hd.y_cont ω hω X j)
        (by rw [hd.M_zero ω hω X j]; exact hM0)
        (fun t ht hpre => ⟨hd.loop_ode ω hω X j t ht hpre, hγint t ht hpre⟩) hS12 hS3
      have h4 : (4:ℝ) ∈ Icc (0:ℝ) 4 := right_mem_Icc.mpr (by norm_num)
      have hpre4 : d.Pre ω X j 4 := (hns 4 h4).1
      obtain ⟨hPc, hPeq⟩ := hd.transport ω hω X j hpre4
      have hode := hd.loop_ode ω hω X j 4 h4 hpre4
      have hae4 : ∀ᵐ u ∂(volume : Measure ℝ), u ≠ 4 := by rw [ae_iff]; simp
      have hτint : ∫⁻ t in Ioc (0:ℝ) 4, ENNReal.ofReal ‖d.Gc ω X j t‖ ≤ ENNReal.ofReal τ := by
        calc ∫⁻ t in Ioc (0:ℝ) 4, ENNReal.ofReal ‖d.Gc ω X j t‖
            ≤ ∫⁻ t in Ioc (0:ℝ) 4, ENNReal.ofReal (p.K * φ) * ENNReal.ofReal (γ t) := by
              apply lintegral_mono_ae
              rw [ae_restrict_iff' measurableSet_Ioc]
              filter_upwards [hae4, hode.bdG] with u hne hbdG hu
              have hu' : u ∈ Ico (0:ℝ) 4 := ⟨hu.1.le, lt_of_le_of_ne hu.2 hne⟩
              rw [← ENNReal.ofReal_mul hKφ]
              apply ENNReal.ofReal_le_ofReal
              calc ‖d.Gc ω X j u‖ ≤ γ u * ‖d.M ω X j u (d.f ω X j u)‖ := hbdG hu'
                _ ≤ γ u * (p.K * φ) :=
                    mul_le_mul_of_nonneg_left (((d.M ω X j u).le_opNorm _).trans
                      (mul_le_mul (hpre4 u hu').1.le (hode.bdf u hu') (norm_nonneg _) hK0))
                      (hode.γ_nonneg u hu')
                _ = p.K * φ * γ u := by ring
          _ = ENNReal.ofReal (p.K * φ) * ∫⁻ t in Ioc (0:ℝ) 4, ENNReal.ofReal (γ t) :=
              lintegral_const_mul' _ _ ENNReal.ofReal_ne_top
          _ ≤ ENNReal.ofReal (p.K * φ) * ENNReal.ofReal ρ :=
              mul_le_mul' le_rfl (hγint 4 h4 hpre4)
          _ = ENNReal.ofReal τ := by rw [← ENNReal.ofReal_mul hKφ]
      have hP4 := holonomy_bound hτint hτ0 hτhalf hPc hPeq 4 h4
      rw [hd.hol_closed ω hω X j hpre4 Minv hMinvL]
      exact conj_sub_one_bound hMinvL hM0 hMinvn hP4
    -- the nodes of Step 7
    have hnodes : ∀ (X : Fin 3) (i : Fin (p.n + 1)),
        ‖d.Hol ω X (((i : ℕ) : ℝ) * p.l) - 1‖ ≤ mm := by
      intro X i
      rcases Nat.eq_zero_or_pos (i : ℕ) with h0 | hpos
      · rw [h0]; simpa [hd.hol_zero ω hω X] using hmm0
      · have hj : (i : ℕ) - 1 < p.n := by have := i.2; omega
        have h := hloopbound X ⟨(i : ℕ) - 1, hj⟩
        have e : ((((⟨(i : ℕ) - 1, hj⟩ : Fin p.n) : ℕ) : ℝ) + 1) = ((i : ℕ) : ℝ) := by
          show (((i : ℕ) - 1 : ℕ) : ℝ) + 1 = _
          rw [Nat.cast_sub hpos]; simp
        rwa [e] at h
    have h2lt : 2 < p.n + 1 := by have := hp.hn; omega
    set Dd : ℝ := p.C3 * p.Q ^ (2 * p.N) with hDd
    set cb : ℝ := p.vN * (p.l ^ 2)⁻¹ * (mm + Dd * (((p.n : ℝ) + 1) * p.l) ^ (p.n + 1)) with hcb
    have hC2bound : ∀ X, ‖d.C₂ ω X‖ ≤ cb := by
      intro X
      have h := taylor_coeff_bound (d.Hol ω X) 1 hl (hd.hol_smooth ω hω X)
        (hd.hol_deriv ω hω X) (hnodes X) ⟨2, h2lt⟩ (by norm_num)
      simpa [Params.vN, h2lt, Nat.factorial, HolonomyDatum.C₂, hcb] using h
    have hcurv : ∀ X, |d.curv ω X| ≤ Real.sqrt 2 * p.C0 * cb := by
      intro X
      rw [hd.curv_ident ω hω X]
      have hC0 : (0:ℝ) ≤ p.C0 := by linarith [hp.hC0]
      calc |⟪Xvec X, d.G ω (d.C₂ ω X F1)⟫_ℝ|
          ≤ ‖Xvec X‖ * ‖d.G ω (d.C₂ ω X F1)‖ := abs_real_inner_le_norm _ _
        _ ≤ Real.sqrt 2 * (p.C0 * cb) := by
            refine mul_le_mul (norm_Xvec_le X) ?_ (norm_nonneg _) hsqrt2
            calc ‖d.G ω (d.C₂ ω X F1)‖ ≤ ‖d.G ω‖ * ‖d.C₂ ω X F1‖ := (d.G ω).le_opNorm _
              _ ≤ p.C0 * cb := by
                  refine mul_le_mul bG ?_ (norm_nonneg _) hC0
                  calc ‖d.C₂ ω X F1‖ ≤ ‖d.C₂ ω X‖ * ‖F1‖ := (d.C₂ ω X).le_opNorm _
                    _ = ‖d.C₂ ω X‖ := by rw [norm_F1, mul_one]
                    _ ≤ cb := hC2bound X
        _ = Real.sqrt 2 * p.C0 * cb := by ring
    -- the constant
    have hconst : 3 / 2 * (Real.sqrt 2 * p.C0 * cb) = p.curvBound := by
      unfold Params.curvBound
      have hpow : p.l ^ (p.n + 1) = p.l ^ (p.N - 2) * p.l ^ 2 := by
        rw [← pow_add]; congr 1; have := hp.hn; simp only [Params.N]; omega
      have hNn : p.n + 1 = p.N := rfl
      rw [hcb, hmm, hDd, hτdef, hφdef, hρdef, mul_pow (((p.n : ℝ) + 1)) p.l, hpow, ← hN, hNn]
      have hlne : p.l ≠ 0 := hl.ne'
      field_simp
      ring
    obtain ⟨p00, p11, p10, p2⟩ := hd.polar ω hω
    have hb0 : 0 ≤ Real.sqrt 2 * p.C0 * cb := (abs_nonneg _).trans (hcurv 0)
    have h0 := hcurv 0
    have h1 := hcurv 1
    have h2 := hcurv 2
    have hD01 : |d.D ω 0 1| ≤ 3 / 2 * (Real.sqrt 2 * p.C0 * cb) := by
      have e : d.D ω 0 1 = (d.curv ω 2 - d.curv ω 0 - d.curv ω 1) / 2 := by
        rw [p2, p00, p11]; ring
      rw [e, abs_le]
      rw [abs_le] at h0 h1 h2
      constructor <;> linarith [h0.1, h0.2, h1.1, h1.2, h2.1, h2.2]
    intro a b
    rw [← hconst]
    fin_cases a <;> fin_cases b
    · show |d.D ω 0 0| ≤ _
      rw [p00]; linarith
    · exact hD01
    · show |d.D ω 1 0| ≤ _
      rw [p10]; exact hD01
    · show |d.D ω 1 1| ≤ _
      rw [p11]; linarith

end KerrW1s

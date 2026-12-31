import KerrW1s.Assembly
import KerrW1s.Transport
import KerrW1s.Geometry

/-!
# Tier 3, first layer: the curvature is tied to the holonomy and to the metric

A `GeomDatum` is a `HolonomyDatum` together with, for each parameter point:
the metric `gF` in the frame coordinates centered at the base point, the frame connection
`Acon` near the base point with its value `A0` and derivative `A1` at the base point, and the
parallel transports `Pfr` along the four edges of each small rectangle.

In `GeomValid` the frame holonomy `Hol` is **defined** as the product of the four edge
transports, and `D`, `curv` are **defined** by the curvature formula of the connection.
The loop equations are stated on each edge with continuous coefficients.
`GeomDatum.valid` then **proves** the three identities `hol_closed`, `curv_ident` and `polar`
that `HolonomyDatum.Valid` assumes. `D_eq_riemann` shows that `D` is the formula `DcompFrame`
(built from `christoffel` and `riemann` of Geometry.lean) when `A0`, `A1` are the value and the
derivative of the Christoffel array of `gF`.
-/

namespace KerrW1s

open MeasureTheory Set InnerProductSpace Filter Topology Asymptotics

set_option synthInstance.maxHeartbeats 400000 in
instance instCompleteSpaceOp : CompleteSpace Op := inferInstance

/-- The standard basis vector `e_k` of `ℝ^4`. -/
noncomputable def eb (k : Fin 4) : E4 := EuclideanSpace.single k 1

/-- The frame columns of `∂_θ1`, `∂_θ2`. -/
noncomputable def θvec (A : Fin 2) : E4 := eb (θ A)

theorem F1_eq : F1 = eb 1 := rfl

theorem Xvec_zero : Xvec 0 = θvec 0 := by
  simp only [Xvec, θvec, eb, θ]; rfl

theorem Xvec_one : Xvec 1 = θvec 1 := by
  simp only [Xvec, θvec, eb, θ]; rfl

theorem Xvec_two : Xvec 2 = θvec 0 + θvec 1 := by
  simp only [Xvec, θvec, eb, θ]; rfl

/-- Expansion in the standard basis. -/
theorem inner_eb_apply (L : Op) (v : E4) (i : Fin 4) :
    ⟪eb i, L v⟫_ℝ = ∑ m, ⟪eb i, L (eb m)⟫_ℝ * ⟪eb m, v⟫_ℝ := by
  have hv : v = ∑ m, ⟪eb m, v⟫_ℝ • eb m := by
    have := (EuclideanSpace.basisFun (Fin 4) ℝ).sum_repr' v
    simpa [eb] using this.symm
  conv_lhs => rw [hv]
  simp only [map_sum, map_smul, inner_sum, real_inner_smul_right]
  exact Finset.sum_congr rfl fun m _ => mul_comm _ _

/-- **The curvature of the Christoffel connection is the Riemann tensor formula.**
If `A0` and `A1` are the value and the derivative of the Christoffel array of `g` at `x0`
(componentwise), then the components of `curvOp A0 A1` are `riemann g`. -/
theorem curvOp_eq_riemann {g : MetricField} {x0 : Fin 4 → ℝ} {A0 : E4 →L[ℝ] Op}
    {A1 : E4 →L[ℝ] E4 →L[ℝ] Op}
    (hA0 : ∀ i c j, ⟪eb i, A0 (eb c) (eb j)⟫_ℝ = christoffel g i c j x0)
    (hA1 : ∀ i k c j, ⟪eb i, A1 (eb k) (eb c) (eb j)⟫_ℝ = pd k (christoffel g i c j) x0)
    (i j c d : Fin 4) :
    ⟪eb i, curvOp A0 A1 (eb c) (eb d) (eb j)⟫_ℝ = riemann g i j c d x0 := by
  rw [curvOp_apply, inner_sub_right, inner_add_right, inner_sub_right, hA1, hA1,
    inner_eb_apply (A0 (eb c)), inner_eb_apply (A0 (eb d))]
  simp only [hA0]
  unfold riemann
  rw [Finset.sum_sub_distrib]
  ring

/-- The start points (in units of `λ`) of the four edges of the rectangle
`0 → a → a + b → b → 0`. -/
def rectP {E : Type*} [AddGroup E] (a b : E) : Fin 4 → E
  | 0 => 0
  | 1 => a
  | 2 => a + b
  | 3 => b

/-- The directions of the four edges of the rectangle. -/
def rectV {E : Type*} [AddGroup E] (a b : E) : Fin 4 → E
  | 0 => a
  | 1 => b
  | 2 => -a
  | 3 => -b

/-- A holonomy datum with the frame metric, the frame connection near the base point, and
the frame transports along the edges of the small rectangles. -/
structure GeomDatum (p : Params) extends HolonomyDatum p where
  /-- the metric in the frame coordinates `(u, r v, θ1, θ2)`, centered at the base point -/
  gF : Ω → MetricField
  /-- the frame connection: `Acon ω h a` is the connection matrix at the displacement `h`
  from the base point, in the direction `a` -/
  Acon : Ω → E4 → E4 →L[ℝ] Op
  /-- value of the frame connection at the base point -/
  A0 : Ω → E4 →L[ℝ] Op
  /-- derivative of the frame connection at the base point: `A1 c a = ∂_c (Γ(a))` -/
  A1 : Ω → E4 →L[ℝ] E4 →L[ℝ] Op
  /-- first derivative of the metric at the base point: `G1 a = ∂_a G` -/
  G1 : Ω → E4 → Op
  /-- second derivative of the metric at the base point: `G2 b a = ∂_b ∂_a G` -/
  G2 : Ω → E4 → E4 → Op
  /-- `Pfr ω X λ e` is the frame transport along edge `e` of the rectangle of size `λ` with
  sides `λ ∂_v = λ r F1` and `λ r X` -/
  Pfr : Ω → Fin 3 → ℝ → Fin 4 → ℝ → Op
  /-- `Gce ω X j e` is the chart Christoffel matrix `Γ~_c(M f)` along edge `e` of the loop
  `(X, j)`, as a continuous function of the edge parameter (the smooth array) -/
  Gce : Ω → Fin 3 → Fin p.n → Fin 4 → ℝ → Op

namespace GeomDatum

variable {p : Params} (d : GeomDatum p)

/-- The Riemann tensor at the base point: `Rm ω w z a b = g(R(a,b) z, w)`. -/
noncomputable def Rm (ω : d.Ω) (w z a b : E4) : ℝ :=
  ⟪w, d.G ω (curvOp (d.A0 ω) (d.A1 ω) a b z)⟫_ℝ

/-- The frame coefficient along edge `e` of the loop `(X, j)`: the frame connection at the
point of the edge, applied to the velocity. -/
noncomputable def Aedge (ω : d.Ω) (X : Fin 3) (j : Fin p.n) (e : Fin 4) : ℝ → Op :=
  edgeCoeff (d.Acon ω) ((((j : ℕ) : ℝ) + 1) * p.l)
    (rectP (p.r • F1) (p.r • Xvec X) e) (rectV (p.r • F1) (p.r • Xvec X) e)

/-- **The hypotheses of the first geometric layer.** -/
structure GeomValid : Prop where
  /-- the properties that are still assumed as in Tier 2 -/
  core : d.toHolonomyDatum.ValidCore
  -- The loop equations on each edge, with continuous coefficients.
  /-- the chart Christoffel matrix along each edge is continuous -/
  Gce_cont : ∀ ω ∈ d.Pg \ d.Nul, ∀ X j e, ContinuousOn (d.Gce ω X j e) (Icc 0 1)
  /-- the frame coefficient along each edge is continuous -/
  Aedge_cont : ∀ ω ∈ d.Pg \ d.Nul, ∀ X j e, ContinuousOn (d.Aedge ω X j e) (Icc 0 1)
  /-- identity (3.5) on edge `e`, in integral form: `M' = M A - Γ~_c(M f) M` -/
  edge_M : ∀ ω ∈ d.Pg \ d.Nul, ∀ X j, d.Pre ω X j 4 → ∀ e : Fin 4, ∀ u ∈ Icc (0:ℝ) 1,
    d.M ω X j (((e : ℕ) : ℝ) + u) = d.M ω X j ((e : ℕ) : ℝ)
      + ∫ s in (0:ℝ)..u, (d.M ω X j (((e : ℕ) : ℝ) + s) * d.Aedge ω X j e s
        - d.Gce ω X j e s * d.M ω X j (((e : ℕ) : ℝ) + s))
  /-- chart parallel transport on edge `e`, in integral form: `P' = -Γ~_c(M f) P` -/
  edge_P : ∀ ω ∈ d.Pg \ d.Nul, ∀ X j, d.Pre ω X j 4 → ∀ e : Fin 4, ∀ u ∈ Icc (0:ℝ) 1,
    d.P ω X j (((e : ℕ) : ℝ) + u) = d.P ω X j ((e : ℕ) : ℝ)
      - ∫ s in (0:ℝ)..u, d.Gce ω X j e s * d.P ω X j (((e : ℕ) : ℝ) + s)
  /-- the loop closes: the frame matrix at the end of the loop is the frame matrix at the
  base point -/
  M_closed : ∀ ω ∈ d.Pg \ d.Nul, ∀ X j, d.Pre ω X j 4 → d.M ω X j 4 = d.M0 ω
  -- Definitions of the curvature component and of the holonomy.
  /-- definition of `D`: `D(∂_θA, ∂_θB) = g(R(∂_v, ∂_θA) ∂_v, ∂_θB)` with `∂_v = r F1` -/
  D_def : ∀ ω ∈ d.Pg \ d.Nul, ∀ A B,
    d.D ω A B = p.r ^ 2 * d.Rm ω (θvec B) F1 F1 (θvec A)
  /-- definition of `curv`: `D(X,X)` for the three fields -/
  curv_def : ∀ ω ∈ d.Pg \ d.Nul, ∀ X,
    d.curv ω X = p.r ^ 2 * d.Rm ω (Xvec X) F1 F1 (Xvec X)
  /-- the frame connection is continuous near the base point and has the first-order Taylor
  expansion `A0 + A1 h` with a quadratic error -/
  conn : ∀ ω ∈ d.Pg \ d.Nul, ∃ ρ L, ConnJet (d.Acon ω) (d.A0 ω) (d.A1 ω) ρ L
  /-- parallel transport along the four edges `0 → λa → λa+λb → λb → 0`, `a = r F1`,
  `b = r X` -/
  transp0 : ∀ ω ∈ d.Pg \ d.Nul, ∀ X, ∀ lam ∈ Ioc (0:ℝ) (p.n * p.l),
    IsTransport (edgeCoeff (d.Acon ω) lam 0 (p.r • F1)) (d.Pfr ω X lam 0)
  transp1 : ∀ ω ∈ d.Pg \ d.Nul, ∀ X, ∀ lam ∈ Ioc (0:ℝ) (p.n * p.l),
    IsTransport (edgeCoeff (d.Acon ω) lam (p.r • F1) (p.r • Xvec X)) (d.Pfr ω X lam 1)
  transp2 : ∀ ω ∈ d.Pg \ d.Nul, ∀ X, ∀ lam ∈ Ioc (0:ℝ) (p.n * p.l),
    IsTransport (edgeCoeff (d.Acon ω) lam (p.r • F1 + p.r • Xvec X) (-(p.r • F1)))
      (d.Pfr ω X lam 2)
  transp3 : ∀ ω ∈ d.Pg \ d.Nul, ∀ X, ∀ lam ∈ Ioc (0:ℝ) (p.n * p.l),
    IsTransport (edgeCoeff (d.Acon ω) lam (p.r • Xvec X) (-(p.r • Xvec X))) (d.Pfr ω X lam 3)
  /-- definition of the frame holonomy: the product of the four edge transports -/
  hol_def : ∀ ω ∈ d.Pg \ d.Nul, ∀ X, ∀ lam ∈ Ioc (0:ℝ) (p.n * p.l),
    d.Hol ω X lam = d.Pfr ω X lam 3 1 * d.Pfr ω X lam 2 1 * d.Pfr ω X lam 1 1
      * d.Pfr ω X lam 0 1
  -- The connection is the Levi-Civita connection of the metric, to second order.
  /-- torsion-free at the base point -/
  torsion0 : ∀ ω ∈ d.Pg \ d.Nul, ∀ a b, d.A0 ω a b = d.A0 ω b a
  /-- derivative of the torsion-free condition -/
  torsion1 : ∀ ω ∈ d.Pg \ d.Nul, ∀ c a b, d.A1 ω c a b = d.A1 ω c b a
  /-- metric compatibility at the base point: `∂_a G = Γ(a)ᵀ G + G Γ(a)` -/
  compat0 : ∀ ω ∈ d.Pg \ d.Nul, ∀ a v w,
    ⟪v, d.G1 ω a w⟫_ℝ = ⟪d.A0 ω a v, d.G ω w⟫_ℝ + ⟪v, d.G ω (d.A0 ω a w)⟫_ℝ
  /-- derivative of metric compatibility in the direction `b` -/
  compat1 : ∀ ω ∈ d.Pg \ d.Nul, ∀ b a v w,
    ⟪v, d.G2 ω b a w⟫_ℝ = ⟪d.A1 ω b a v, d.G ω w⟫_ℝ + ⟪d.A0 ω a v, d.G1 ω b w⟫_ℝ
      + ⟪v, d.G1 ω b (d.A0 ω a w)⟫_ℝ + ⟪v, d.G ω (d.A1 ω b a w)⟫_ℝ
  /-- the second derivative of the metric is symmetric -/
  G2_symm : ∀ ω ∈ d.Pg \ d.Nul, ∀ a b v w, ⟪v, d.G2 ω a b w⟫_ℝ = ⟪v, d.G2 ω b a w⟫_ℝ
  -- The link with the coordinate formulas of Geometry.lean.
  /-- `G` is the matrix `gF` at the base point -/
  G_def : ∀ ω ∈ d.Pg \ d.Nul, ∀ i j, ⟪eb i, d.G ω (eb j)⟫_ℝ = d.gF ω 0 i j
  /-- `A0` is the Christoffel array of `gF` at the base point -/
  A0_def : ∀ ω ∈ d.Pg \ d.Nul, ∀ i c j,
    ⟪eb i, d.A0 ω (eb c) (eb j)⟫_ℝ = christoffel (d.gF ω) i c j 0
  /-- `A1` is the derivative of the Christoffel array of `gF` at the base point -/
  A1_def : ∀ ω ∈ d.Pg \ d.Nul, ∀ i k c j,
    ⟪eb i, d.A1 ω (eb k) (eb c) (eb j)⟫_ℝ = pd k (christoffel (d.gF ω) i c j) 0

variable {d}

theorem Rm_skew (hg : d.GeomValid) {ω : d.Ω} (hω : ω ∈ d.Pg \ d.Nul) (w z a b : E4) :
    d.Rm ω w z a b = -d.Rm ω z w a b :=
  curvOp_skew (hg.core.G_symm ω hω.1) (hg.compat0 ω hω) (hg.compat1 ω hω) (hg.G2_symm ω hω)
    a b z w

theorem Rm_antisymm (ω : d.Ω) (w z a b : E4) : d.Rm ω w z a b = -d.Rm ω w z b a := by
  unfold Rm
  have : curvOp (d.A0 ω) (d.A1 ω) a b z = -curvOp (d.A0 ω) (d.A1 ω) b a z := by
    simp only [curvOp_apply]; abel
  rw [this, map_neg, inner_neg_right]

theorem Rm_bianchi (hg : d.GeomValid) {ω : d.Ω} (hω : ω ∈ d.Pg \ d.Nul) (w z a b : E4) :
    d.Rm ω w z a b + d.Rm ω w a b z + d.Rm ω w b z a = 0 := by
  unfold Rm
  rw [← inner_add_right, ← inner_add_right, ← map_add, ← map_add,
    curvOp_bianchi (hg.torsion0 ω hω) (hg.torsion1 ω hω) a b z]
  simp

/-- **Pair symmetry of the Riemann tensor** of the datum. -/
theorem Rm_pair (hg : d.GeomValid) {ω : d.Ω} (hω : ω ∈ d.Pg \ d.Nul) (w z a b : E4) :
    d.Rm ω w z a b = d.Rm ω a b w z :=
  pair_symm (d.Rm ω) (Rm_skew hg hω) (Rm_antisymm ω) (Rm_bianchi hg hω) w z a b

theorem Rm_add_left (ω : d.Ω) (w w' z a b : E4) :
    d.Rm ω (w + w') z a b = d.Rm ω w z a b + d.Rm ω w' z a b := by
  unfold Rm; rw [inner_add_left]

theorem Rm_add_right (ω : d.Ω) (w z a b b' : E4) :
    d.Rm ω w z a (b + b') = d.Rm ω w z a b + d.Rm ω w z a b' := by
  unfold Rm
  have : curvOp (d.A0 ω) (d.A1 ω) a (b + b') z
      = curvOp (d.A0 ω) (d.A1 ω) a b z + curvOp (d.A0 ω) (d.A1 ω) a b' z := by
    simp only [curvOp_apply, map_add, add_apply]; abel
  rw [this, map_add, inner_add_right]

/-- **`D` is the Riemann tensor formula of the frame metric.** -/
theorem D_eq_riemann (hg : d.GeomValid) {ω : d.Ω} (hω : ω ∈ d.Pg \ d.Nul) (A B : Fin 2) :
    d.D ω A B = DcompFrame (d.gF ω) p.r A B 0 := by
  have h : d.Rm ω (θvec B) F1 F1 (θvec A)
      = ∑ a, d.gF ω 0 (θ B) a * riemann (d.gF ω) a 1 1 (θ A) 0 := by
    have e := inner_eb_apply (d.G ω)
      (curvOp (d.A0 ω) (d.A1 ω) (eb 1) (eb (θ A)) (eb 1)) (θ B)
    have e2 : ∀ a, ⟪eb (θ B), d.G ω (eb a)⟫_ℝ
        * ⟪eb a, curvOp (d.A0 ω) (d.A1 ω) (eb 1) (eb (θ A)) (eb 1)⟫_ℝ
        = d.gF ω 0 (θ B) a * riemann (d.gF ω) a 1 1 (θ A) 0 := fun a => by
      rw [hg.G_def ω hω, curvOp_eq_riemann (hg.A0_def ω hω) (hg.A1_def ω hω)]
    simp only [e2] at e
    exact e
  rw [hg.D_def ω hω, h]
  rfl

/-- **The first geometric layer.** A geometric datum with `GeomValid` gives a holonomy datum
with `Valid`. The identities `hol_closed` (`H = M0⁻¹ P M0`), `curv_ident` (the quadratic holonomy
coefficient is the curvature) and `polar` (symmetry of `D`) are proved here. -/
theorem valid (hp : p.Admissible) (hg : d.GeomValid) : d.toHolonomyDatum.Valid := by
  refine { toValidCore := hg.core, hol_closed := ?_, curv_ident := ?_, polar := ?_ }
  · intro ω hω X j hpre Minv hMinv
    obtain ⟨hPc, hPeq⟩ := hg.core.transport ω hω X j hpre
    have hP0 : d.P ω X j 0 = 1 := by
      rw [hPeq 0 ⟨le_rfl, by norm_num⟩]; simp
    have hj : ((j : ℕ) : ℝ) + 1 ≤ p.n := by exact_mod_cast j.2
    have hlam : (((j : ℕ) : ℝ) + 1) * p.l ∈ Ioc (0:ℝ) (p.n * p.l) :=
      ⟨mul_pos (by positivity) hp.hl, mul_le_mul_of_nonneg_right hj hp.hl.le⟩
    have hFr : ∀ e : Fin 4, IsTransport (d.Aedge ω X j e)
        (d.Pfr ω X ((((j : ℕ) : ℝ) + 1) * p.l) e) := by
      intro e
      fin_cases e
      · exact hg.transp0 ω hω X _ hlam
      · exact hg.transp1 ω hω X _ hlam
      · exact hg.transp2 ω hω X _ hlam
      · exact hg.transp3 ω hω X _ hlam
    have hloop := loop_conjugation (hg.Aedge_cont ω hω X j) (hg.Gce_cont ω hω X j)
      (hg.core.M_cont ω hω X j) hPc (hg.edge_M ω hω X j hpre) (hg.edge_P ω hω X j hpre) hFr
      (hg.core.M_zero ω hω X j) (hg.M_closed ω hω X j hpre) hP0
    rw [hg.hol_def ω hω X _ hlam, mul_assoc Minv, hloop, ← mul_assoc Minv, hMinv, one_mul]
  · intro ω hω X
    have hb : (0:ℝ) < p.n * p.l := by
      have : (0:ℝ) < p.n := by exact_mod_cast (lt_of_lt_of_le (by norm_num) hp.hn : 0 < p.n)
      exact mul_pos this hp.hl
    obtain ⟨ρ, L, hJ⟩ := hg.conn ω hω
    have hexp := holonomy_expansion hJ (p.r • F1) (p.r • Xvec X) hb (d.Pfr ω X)
      (hg.transp0 ω hω X) (hg.transp1 ω hω X) (hg.transp2 ω hω X) (hg.transp3 ω hω X)
    have hH : Expands (d.Hol ω X) 0
        (-curvOp (d.A0 ω) (d.A1 ω) (p.r • F1) (p.r • Xvec X)) := by
      refine IsBigO.congr' hexp ?_ EventuallyEq.rfl
      filter_upwards [Ioc_mem_nhdsGT hb] with lam hlam
      rw [hg.hol_def ω hω X lam hlam]
    have hsm : ContDiffOn ℝ ((2:ℕ) + 1) (d.Hol ω X) (Icc 0 (p.n * p.l)) :=
      (hg.core.hol_smooth ω hω X).of_le (by
        have : ((2:ℕ) : WithTop ℕ∞) ≤ (p.n : WithTop ℕ∞) := by exact_mod_cast hp.hn
        exact add_le_add this le_rfl)
    have hC2 : d.C₂ ω X = -curvOp (d.A0 ω) (d.A1 ω) (p.r • F1) (p.r • Xvec X) :=
      taylor_coeff_of_expands hb hsm hH
    rw [hC2, curvOp_smul_smul, hg.curv_def ω hω X]
    unfold Rm
    rw [neg_apply, smul_apply, map_neg, map_smul, inner_neg_right, real_inner_smul_right,
      abs_neg]
  · intro ω hω
    have h00 := hg.D_def ω hω 0 0
    have h11 := hg.D_def ω hω 1 1
    have h01 := hg.D_def ω hω 0 1
    have h10 := hg.D_def ω hω 1 0
    have c0 := hg.curv_def ω hω 0
    have c1 := hg.curv_def ω hω 1
    have c2 := hg.curv_def ω hω 2
    rw [Xvec_zero] at c0
    rw [Xvec_one] at c1
    rw [Xvec_two, Rm_add_left, Rm_add_right, Rm_add_right] at c2
    have hsym : d.Rm ω (θvec 0) F1 F1 (θvec 1) = d.Rm ω (θvec 1) F1 F1 (θvec 0) := by
      rw [Rm_pair hg hω, Rm_skew hg hω, Rm_antisymm, neg_neg]
    refine ⟨by rw [h00, c0], by rw [h11, c1], by rw [h10, h01, hsym], ?_⟩
    rw [c2, h00, h01, h11, hsym]; ring

end GeomDatum

/-- **Lemma 3.2 for a geometric datum.** The conclusion is the conclusion of `lemma_3_2`; the
hypotheses are `GeomValid`, in which `D` is the curvature of the frame connection and the
holonomy is the product of the edge transports. -/
theorem lemma_3_2_geom (p : Params) (hp : p.Admissible) (d : GeomDatum p) (hg : d.GeomValid) :
    ∃ Z : Set d.Ω, Z ⊆ d.Pg ∧ MeasurableSet Z ∧
      d.ν Z ≤ ENNReal.ofReal p.measBound ∧
      ∀ ω ∈ d.Pg \ Z, ∀ a b, |d.D ω a b| ≤ p.curvBound :=
  lemma_3_2 p hp d.toHolonomyDatum (GeomDatum.valid hp hg)

end KerrW1s

# Lean formalization of the general-s lemma (VERIFY.md Section 3), 2026-12-27

Project: `<repo>/lean` (library `KerrW1s`, Lean 4.38.0-rc2, Mathlib master `3b6ff0bc`).
Build: `LEAN_NUM_THREADS=4 lake build KerrW1s` (minute scale). The build runs `KerrW1s/Audit.lean`.
An independent review of the statements is in `STATEMENT_REVIEW.md`. This file includes the corrections that the review asked for.

## 1. Result

1. Lean has verified the estimates of Lemma 3.2 and Corollary 3.3, with every constant, **under stated geometric assumptions**. Lean has not verified the lemma from (H1)–(H3). The claim "Lean verified the lemma" is not correct.
2. Tier 1 (analytic steps) and Tier 2 (`lemma_3_2` for an abstract holonomy datum) are finished.
3. Tier 3 is partly finished. Three assumptions of Tier 2 are now theorems (`GeomDatum.valid`):
   - `curv_ident`: the quadratic holonomy coefficient is the curvature. The holonomy is now defined as a product of four edge transports, and `D` is defined by the curvature formula of the frame connection. `D` is no longer a free number.
   - `polar`: symmetry of `D` (pair symmetry of the Riemann tensor).
   - `hol_closed`: `H = M0⁻¹ P M0`.
4. `D` is tied to the formulas of Geometry.lean: `D_eq_riemann` proves `D = DcompFrame gF r` (built from `christoffel` and `riemann`), if `A0`, `A1` are the value and the derivative of the Christoffel array of the frame metric `gF`.
5. `corollary_3_3_combined` and `corollary_3_3_combined_geom` state the corollary with `D`, `Z`, and the datum: `|D| ≤ ε r^(ω/4)` outside a set whose measure bound tends to zero, for every valid datum at scale `r`.
6. Still assumed: 24 fields of `ValidCore` and 21 fields of `GeomValid` (Section 4). The largest are the derivative bound `hol_deriv` with one constant `C3` for all `r`, the change of variables, the loop equations, and measurability.
7. No `sorry`, `axiom`, `native_decide`, or `admit`. 50 audited theorems depend only on `propext`, `Classical.choice`, `Quot.sound`.
8. No error was found in the proof of Lemma 3.2 (Section 6).

## 2. Table: theorem ↔ step ↔ status

| Lean name | File | VERIFY.md step | Status |
|---|---|---|---|
| `lintegral_rpow_le_of_prob`, `edge_integral_rpow_le` | Jensen.lean | Step 3, Jensen + Tonelli, (3.4) | proved |
| `exceptional_set_bound` | Jensen.lean | Step 4, Chebyshev, (3.2) | proved |
| `slice_bound_of_pushforward` | Jensen.lean | Step 3, sum over charts | proved |
| `change_of_variables_le`, `change_of_variables_fiber` | Jensen.lean | Step 3, `dx dm ≤ q0 c⁻¹ dy` | proved; not connected to the datum |
| `abs_det_le_opNorm_pow`, `abs_det_jacobian_of_isometry` | Geometry.lean | Step 3, determinant bounds | proved; not connected to the datum |
| `holonomy_bound`, `conj_sub_one_bound` | Holonomy.lean | Step 6, (3.6) | proved |
| `no_stop` | NoStop.lean | Step 5 | proved |
| `frame_comparison`, `isLorentzian_orthogonal_nonneg` | Frame.lean | Step 1 | proved |
| `koszul_bound_C2`, `loop_connection_bound` | Koszul.lean | Step 5, `|A(W)| ≤ C2 Q²`, `C2 = 3√2` | proved; not connected to the datum |
| `lc_unique`, `frame_transformation_law` | Koszul.lean | Step 5, identity (3.5), pointwise form | proved; not connected to the datum |
| `edge_conjugation`, `loop_conjugation` | Transport.lean | Step 6, `H = M(0)⁻¹ P M(0)` | proved; used by `GeomDatum.valid` |
| `dyson_second_order`, `edge_expansion`, `holonomy_expansion` | Curvature.lean | Step 7, `H(λ) = 1 − λ² R(a,b) + O(λ³)` | proved; used by `GeomDatum.valid` |
| `taylor_coeff_of_expands` | Curvature.lean | Step 7, `C_2 = H''(0)/2` | proved; used |
| `curvOp_skew`, `curvOp_bianchi`, `pair_symm` | Curvature.lean | Step 7, pair symmetry | proved; used |
| `vandermonde_extract`, `taylor_coeff_bound` | Vandermonde.lean | Step 7, extraction | proved |
| `rate_identities`, `uniform_choice`, `corollary_rate`, `conditions_eventually`, `compatible_iff` | Rates.lean | Corollary 3.3, Remark 3.5.1 | proved |
| `lemma_3_2` | Assembly.lean | Lemma 3.2 for a `HolonomyDatum` | proved from `Valid` |
| `GeomDatum.valid`, `lemma_3_2_geom` | Geom.lean | Lemma 3.2 for a `GeomDatum` | proved from `GeomValid` |
| `curvOp_eq_riemann`, `GeomDatum.D_eq_riemann`, `GeomDatum.Rm_pair` | Geom.lean | `D` = Riemann tensor formula | proved |
| `corollary_3_3`, `corollary_3_3_uniform`, `lemma_3_2_family`, `corollary_3_3_combined`, `corollary_3_3_combined_geom` | Corollary.lean | Corollary 3.3 | proved |
| `flatDatum_valid`, `flatGeom_valid` | Example.lean | consistency (flat space) | proved |
| derivative bound `|∂_λ^N H| ≤ C3 Q^{2N}`, smoothness of `H` in λ | — | Step 7 | NOT formalized (assumed: `hol_smooth`, `hol_deriv`) |
| measurability, almost-everywhere equality of weak and smooth arrays | — | Steps 2, 3 | NOT formalized (assumed) |
| construction of the datum from (H1)–(H3) | — | Steps 2, 3, 5 | NOT formalized |

## 3. Exact Lean statements of the main theorems

Notation: `∫⁻` is the lower Lebesgue integral with values in `[0,∞]`. `ENNReal.ofReal` maps a real number to `[0,∞]`. `‖·‖` on operators is the operator norm. `𝓝[>] 0` is the limit `r → 0+`. `E4 = ℝ⁴` (Euclidean), `Op = E4 →L[ℝ] E4`.

### 3.1 Jensen, Tonelli, Chebyshev (Tier 1.1)

```lean
theorem exceptional_set_bound {Ω : Type*} [MeasurableSpace Ω] (ν : Measure Ω) [SFinite ν]
    {ι : Type*} [Fintype ι] {f : ι → Ω → ℝ → ℝ≥0∞}
    (hf : ∀ e, Measurable (Function.uncurry (f e))) {s : ℝ} (hs : 1 ≤ s) {A R : ℝ≥0∞}
    (hR0 : R ≠ 0) (hRtop : R ≠ ∞)
    (hslice : ∀ e, ∀ σ ∈ Icc (0:ℝ) 1, ∫⁻ ω, f e ω σ ^ s ∂ν ≤ A) :
    ν {ω | ∃ e, R < ∫⁻ σ in Icc (0:ℝ) 1, f e ω σ} ≤ Fintype.card ι * (A / R ^ s)
```

The hypothesis `hslice` is a bound for each fixed path parameter σ. It is the output of the change of variables. The integral over [0,1], Jensen, Tonelli, and Chebyshev are inside the proof. `edge_integral_rpow_le` is the intermediate bound (3.4): `∫⁻ ω, (∫⁻ σ in Icc 0 1, f ω σ) ^ s ∂ν ≤ A`.

```lean
theorem change_of_variables_le {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E] (μ : Measure E)
    [μ.IsAddHaarMeasure] {S : Set E} (hS : MeasurableSet S) {φ : E → E} {φ' : E → E →L[ℝ] E}
    (hφ : ∀ x ∈ S, HasFDerivWithinAt φ (φ' x) S x) (hinj : InjOn φ S) {c : ℝ} (hc : 0 < c)
    (hdet : ∀ x ∈ S, c ≤ |(φ' x).det|) (g : E → ℝ≥0∞) :
    ∫⁻ x in S, g (φ x) ∂μ ≤ ENNReal.ofReal c⁻¹ * ∫⁻ y, g y ∂μ
```

### 3.2 Holonomy ODE bound (Tier 1.2)

```lean
theorem holonomy_bound {Γ P : ℝ → 𝔸} {T τ : ℝ}
    (hτ : ∫⁻ t in Ioc (0:ℝ) T, ENNReal.ofReal ‖Γ t‖ ≤ ENNReal.ofReal τ)
    (hτ0 : 0 ≤ τ) (hτ2 : τ ≤ 1 / 2)
    (hP : ContinuousOn P (Icc 0 T))
    (hODE : ∀ t ∈ Icc (0:ℝ) T, P t = 1 - ∫ u in (0:ℝ)..t, Γ u * P u) :
    ∀ t ∈ Icc (0:ℝ) T, ‖P t - 1‖ ≤ 2 * τ
```

`𝔸` is a real normed algebra with `‖1‖ = 1` (the 4×4 matrices with the operator norm). `Γ` needs no continuity and no measurability. The equation is the integral form of `P' = −ΓP`, `P(0) = 1`. An absolutely continuous solution satisfies it.

### 3.3 No-stop step (Tier 1.3)

```lean
def PreStop (M : ℝ → E →L[ℝ] E) (y : ℝ → E) (K d t : ℝ) : Prop :=
  ∀ v ∈ Ico (0:ℝ) t, ‖M v‖ < K ∧ ‖y v - y 0‖ < d

structure LoopODE (M A Gc : ℝ → E →L[ℝ] E) (y f : ℝ → E) (γ : ℝ → ℝ) (α φ t : ℝ) : Prop where
  eqM : M t = M 0 + ∫ u in (0:ℝ)..t, (M u * A u - Gc u * M u)
  eqy : y t = y 0 + ∫ u in (0:ℝ)..t, M u (f u)
  bdA : ∀ u ∈ Ico (0:ℝ) t, ‖A u‖ ≤ α
  bdf : ∀ u ∈ Ico (0:ℝ) t, ‖f u‖ ≤ φ
  bdG : ∀ᵐ u ∂(volume : Measure ℝ), u ∈ Ico (0:ℝ) t → ‖Gc u‖ ≤ γ u * ‖M u (f u)‖
  γ_nonneg : ∀ u ∈ Ico (0:ℝ) t, 0 ≤ γ u

theorem no_stop {M A Gc : ℝ → E →L[ℝ] E} {y f : ℝ → E} {γ : ℝ → ℝ}
    {T C1 K d α φ ρ : ℝ} (hC1 : 0 < C1) (hK : K = 2 * C1 + 1) (hα : 0 ≤ α) (hφ : 0 ≤ φ)
    (hρ : 0 ≤ ρ)
    (hMc : ContinuousOn M (Icc 0 T)) (hyc : ContinuousOn y (Icc 0 T))
    (hM0 : ‖M 0‖ ≤ C1)
    (hloop : ∀ t ∈ Icc (0:ℝ) T, PreStop M y K d t → LoopODE M A Gc y f γ α φ t ∧
      ∫⁻ u in Ioc (0:ℝ) t, ENNReal.ofReal (γ u) ≤ ENNReal.ofReal ρ)
    (hS12 : T * K * α + K ^ 2 * φ * ρ ≤ 1) (hS3 : T * K * φ < d) :
    ∀ t ∈ Icc (0:ℝ) T, PreStop M y K d t ∧ ‖M t - M 0‖ ≤ 1 ∧ ‖M t‖ < K ∧
      ‖y t - y 0‖ ≤ T * K * φ ∧ ‖y t - y 0‖ < d
```

In the application `T = 4`, `α = N l C2 Q²`, `φ = √2 N l r`, `ρ = 4R`, `d = 1/(2B)`. Then `hS12` is (S1) + (S2) and `hS3` is (S3). The equations and the integral bound are required only before the stop.

### 3.4 Frame comparison (Tier 1.4)

```lean
noncomputable def C1sq (C0 B : ℝ) : ℝ :=
  max ((C0 + 2 * C0 ^ 4) * B ^ 4 * (B + 2 * B ^ 4) ^ 3)
    ((B + 2 * B ^ 4) * C0 ^ 4 * (C0 + 2 * C0 ^ 4) ^ 3)
noncomputable def C1 (C0 B : ℝ) : ℝ := Real.sqrt (C1sq C0 B)

theorem frame_comparison {G Ginv gt gtinv M : E →L[ℝ] E} {U : E} {C0 B : ℝ}
    (hC0 : 1 ≤ C0) (hB : 1 ≤ B)
    (hGs : ∀ v w, ⟪v, G w⟫_ℝ = ⟪G v, w⟫_ℝ) (hgts : ∀ v w, ⟪v, gt w⟫_ℝ = ⟪gt v, w⟫_ℝ)
    (hGinv : ∀ v, G (Ginv v) = v) (hGinv' : ∀ v, Ginv (G v) = v)
    (hgtinv : ∀ v, gt (gtinv v) = v)
    (hGram : ∀ v w, ⟪v, G w⟫_ℝ = ⟪M v, gt (M w)⟫_ℝ)
    (hU : ⟪U, G U⟫_ℝ = -1) (hLor : ∀ Z, ⟪U, G Z⟫_ℝ = 0 → 0 ≤ ⟪Z, G Z⟫_ℝ)
    (bG : ‖G‖ ≤ C0) (bGinv : ‖Ginv‖ ≤ C0) (bU : ‖U‖ ≤ C0)
    (bgt : ‖gt‖ ≤ B) (bgtinv : ‖gtinv‖ ≤ B) (bMU : ‖M U‖ ≤ B) :
    ‖M‖ ≤ C1 C0 B ∧ ∃ Minv : E →L[ℝ] E, Minv * M = 1 ∧ M * Minv = 1 ∧ ‖Minv‖ ≤ C1 C0 B
```

`E` is a finite-dimensional real inner product space. `hGram` is `G = Mᵀ g~ M`. `hLor` says that `G` is nonnegative on the `G`-orthogonal complement of `U`. `isLorentzian_orthogonal_nonneg` proves `hLor` for every `G` that is the Minkowski form `diag(−1,1,1,1)` in some linear coordinates.

### 3.5 Vandermonde extraction (Tier 1.5)

```lean
noncomputable def vander (N : ℕ) : Matrix (Fin N) (Fin N) ℝ :=
  Matrix.vandermonde (fun j : Fin N => (j : ℝ))
noncomputable def vN (N : ℕ) (k : Fin N) : ℝ := ∑ j, |(vander N)⁻¹ k j|

theorem taylor_coeff_bound {n : ℕ} (H : ℝ → V) (c : V) {l D m : ℝ} (hl : 0 < l)
    (hH : ContDiffOn ℝ (n + 1) H (Icc 0 (n * l)))
    (hD : ∀ x ∈ Icc (0:ℝ) (n * l), ‖iteratedDerivWithin (n + 1) H (Icc 0 (n * l)) x‖ ≤ D)
    (hm : ∀ j : Fin (n + 1), ‖H (((j : ℕ) : ℝ) * l) - c‖ ≤ m)
    (k : Fin (n + 1)) (hk : (k : ℕ) ≠ 0) :
    ‖((Nat.factorial k : ℝ))⁻¹ • iteratedDerivWithin k H (Icc 0 (n * l)) 0‖
      ≤ vN (n + 1) k * (l ^ (k : ℕ))⁻¹ * (m + D * (((n : ℝ) + 1) * l) ^ (n + 1))
```

Here `N = n + 1`. With `k = 2`, `c = Id`, `D = C3 Q^{2N}` this is the bound for `|C_2|` in Step 7.

### 3.6 Rates (Tier 1.6)

```lean
theorem compatible_iff {s : ℝ} (hs : 0 < s) :
    (∃ R : ℝ → ℝ, (∀ r, 0 < r → 0 < R r) ∧
      Tendsto (fun r => r⁻¹ * (R r) ^ (-s)) (𝓝[>] 0) (𝓝 0) ∧
      Tendsto (fun r => r * R r) (𝓝[>] 0) (𝓝 0)) ↔ 1 < s

theorem uniform_choice {s : ℝ} (hs : 1 < s) :
    let ω := 1 - 1 / s
    let a := ω / 4
    let δ := ω / 4
    let δ' := ω / 4
    0 < a ∧ a < ω ∧ 0 < δ ∧ 0 < δ' ∧ δ + δ' < ω - a ∧ a < ((4 : ℕ) - 2 : ℝ) * δ' ∧ δ < ω ∧
      ω - δ - δ' = ω / 2 ∧ ((4 : ℕ) - 2 : ℝ) * δ' = ω / 2 ∧ s * δ = (s - 1) / 4
```

`rate_identities` gives `r⁻¹ R^{−s} = r^{sδ}`, `r R / l = r^{ω−δ−δ'}`, `l r R = r^{δ'+ω−δ}` for `l = r^{δ'}`, `R = r^{−1/s−δ}`.

### 3.7 Lemma 3.2 for an abstract datum (Tier 2)

```lean
structure Params where
  s : ℝ   n : ℕ   Bn : ℕ   C0 : ℝ   Q : ℝ   r : ℝ   q0 : ℝ   l : ℝ   R : ℝ   C2 : ℝ   C3 : ℝ
-- N = n + 1,  B = Bn,  C1 = C1 C0 B,  K = 2 C1 + 1,  vN = vN (n+1) 2
noncomputable def Params.measBound : ℝ :=
  12 * ((p.N : ℝ) - 1) * p.q0 * p.C0 ^ 2 * p.B ^ (3 + p.s) * p.r⁻¹ * p.R ^ (-p.s)
noncomputable def Params.curvBound : ℝ :=
  3 / 2 * Real.sqrt 2 * p.C0 * p.vN *
    (8 * Real.sqrt 2 * p.C1 ^ 2 * p.K * p.N * p.r * p.R / p.l
      + p.C3 * (p.N : ℝ) ^ p.N * p.Q ^ (2 * p.N) * p.l ^ (p.N - 2))

structure Params.Admissible : Prop where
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

theorem lemma_3_2 (p : Params) (hp : p.Admissible) (d : HolonomyDatum p) (hd : d.Valid) :
    ∃ Z : Set d.Ω, Z ⊆ d.Pg ∧ MeasurableSet Z ∧
      d.ν Z ≤ ENNReal.ofReal p.measBound ∧
      ∀ ω ∈ d.Pg \ Z, ∀ a b, |d.D ω a b| ≤ p.curvBound
```

`measBound` is the right side of (3.2). `curvBound` is the right side of (3.3). `Valid` is `ValidCore` (24 fields, Section 4.2) plus `hol_closed`, `curv_ident`, `polar`.

### 3.8 Holonomy and curvature (Tier 3, item 1)

```lean
def IsTransport (B P : ℝ → 𝔸) : Prop :=
  ContinuousOn P (Icc 0 1) ∧ ∀ t ∈ Icc (0:ℝ) 1, P t = 1 - ∫ u in (0:ℝ)..t, B u * P u
def curvOp (A0 : E →L[ℝ] 𝔸) (A1 : E →L[ℝ] E →L[ℝ] 𝔸) (a b : E) : 𝔸 :=
  A1 a b - A1 b a + A0 a * A0 b - A0 b * A0 a
structure ConnJet (Γ : E → E →L[ℝ] 𝔸) (A0 : E →L[ℝ] 𝔸) (A1 : E →L[ℝ] E →L[ℝ] 𝔸)
    (ρ L : ℝ) : Prop where
  ρ_pos : 0 < ρ
  L_nonneg : 0 ≤ L
  cont : ContinuousOn Γ (Metric.closedBall 0 ρ)
  taylor : ∀ h, ‖h‖ ≤ ρ → ‖Γ h - A0 - A1 h‖ ≤ L * ‖h‖ ^ 2
def edgeCoeff (Γ : E → E →L[ℝ] 𝔸) (lam : ℝ) (p v : E) (u : ℝ) : 𝔸 :=
  Γ (lam • (p + u • v)) (lam • v)
def Expands (f : ℝ → 𝔸) (α β : 𝔸) : Prop :=
  (fun lam : ℝ => f lam - (1 + lam • α + lam ^ 2 • β)) =O[𝓝[>] (0:ℝ)] (fun lam : ℝ => lam ^ 3)

theorem holonomy_expansion {Γ : E → E →L[ℝ] 𝔸} {A0 : E →L[ℝ] 𝔸} {A1 : E →L[ℝ] E →L[ℝ] 𝔸}
    {ρ L : ℝ} (hJ : ConnJet Γ A0 A1 ρ L) (a b : E) {lam0 : ℝ} (hlam0 : 0 < lam0)
    (P : ℝ → Fin 4 → ℝ → 𝔸)
    (hP0 : ∀ lam ∈ Ioc (0:ℝ) lam0, IsTransport (edgeCoeff Γ lam 0 a) (P lam 0))
    (hP1 : ∀ lam ∈ Ioc (0:ℝ) lam0, IsTransport (edgeCoeff Γ lam a b) (P lam 1))
    (hP2 : ∀ lam ∈ Ioc (0:ℝ) lam0, IsTransport (edgeCoeff Γ lam (a + b) (-a)) (P lam 2))
    (hP3 : ∀ lam ∈ Ioc (0:ℝ) lam0, IsTransport (edgeCoeff Γ lam b (-b)) (P lam 3)) :
    Expands (fun lam => P lam 3 1 * P lam 2 1 * P lam 1 1 * P lam 0 1) 0
      (-curvOp A0 A1 a b)

theorem taylor_coeff_of_expands {H : ℝ → V} {b : ℝ} (hb : 0 < b)
    (hH : ContDiffOn ℝ ((2:ℕ) + 1) H (Icc 0 b)) {c0 c1 c2 : V}
    (hO : (fun x : ℝ => H x - (c0 + x • c1 + x ^ 2 • c2)) =O[𝓝[>] (0:ℝ)]
      (fun x : ℝ => x ^ 3)) :
    (2:ℝ)⁻¹ • iteratedDerivWithin 2 H (Icc 0 b) 0 = c2
```

In words: `Γ h a` is the connection matrix at the point `h` (displacement from the base point) in the direction `a`. `A0`, `A1` are its value and derivative at the base point, with a quadratic Taylor error. The holonomy of the rectangle `0 → λa → λa+λb → λb → 0` is `1 − λ² R(a,b) + O(λ³)`, `R = curvOp`. Existence of the transports is not needed: the theorem holds for every solution.

### 3.9 Holonomy conjugation (Tier 3, item 3)

```lean
theorem loop_conjugation [NormOneClass 𝔸] {M P : ℝ → 𝔸} {Fr Ae Ge : Fin 4 → ℝ → 𝔸} {M0 : 𝔸}
    (hAe : ∀ e, ContinuousOn (Ae e) (Icc 0 1)) (hGe : ∀ e, ContinuousOn (Ge e) (Icc 0 1))
    (hMc : ContinuousOn M (Icc 0 4)) (hPc : ContinuousOn P (Icc 0 4))
    (hM : ∀ e : Fin 4, ∀ u ∈ Icc (0:ℝ) 1, M (((e : ℕ) : ℝ) + u) = M ((e : ℕ) : ℝ)
      + ∫ s in (0:ℝ)..u, (M (((e : ℕ) : ℝ) + s) * Ae e s - Ge e s * M (((e : ℕ) : ℝ) + s)))
    (hP : ∀ e : Fin 4, ∀ u ∈ Icc (0:ℝ) 1, P (((e : ℕ) : ℝ) + u) = P ((e : ℕ) : ℝ)
      - ∫ s in (0:ℝ)..u, Ge e s * P (((e : ℕ) : ℝ) + s))
    (hFr : ∀ e, IsTransport (Ae e) (Fr e))
    (hM0 : M 0 = M0) (hM4 : M 4 = M0) (hP0 : P 0 = 1) :
    P 4 * M0 = M0 * (Fr 3 1 * Fr 2 1 * Fr 1 1 * Fr 0 1)
```

### 3.10 Koszul bound and identity (3.5), pointwise (Tier 3, item 2)

```lean
theorem koszul_bound_C2 {G Ginv : E →L[ℝ] E} {T : E →L[ℝ] E →L[ℝ] E} {A : E → E → E}
    {r C0 Q : ℝ} (hGinv : ∀ v, Ginv (G v) = v)
    (hK : ∀ a y z, ⟪z, G (A a y)⟫_ℝ
      = 1 / 2 * (⟪z, T a y⟫_ℝ + ⟪z, T y a⟫_ℝ - ⟪a, T z y⟫_ℝ))
    (hT : ∀ y, ‖T (r • y)‖ ≤ 2 * Q * ‖y‖) (hC0 : ‖Ginv‖ ≤ C0) (hQ : C0 ≤ Q) (hQ0 : 0 ≤ Q)
    {V : E} (hV : ‖V‖ ≤ Real.sqrt 2) (y : E) :
    ‖A (r • V) y‖ ≤ 3 * Real.sqrt 2 * Q ^ 2 * ‖y‖

theorem frame_transformation_law {G Ginv gt M Minv : E →L[ℝ] E} {A0 Γt S : E → E → E}
    {G1 gt1 : E → E →L[ℝ] E}
    (hGs : ∀ v w, ⟪v, G w⟫_ℝ = ⟪G v, w⟫_ℝ)
    (hGinv : ∀ v, G (Ginv v) = v)
    (hM : ∀ v, M (Minv v) = v)
    (hGram : ∀ v w, ⟪v, G w⟫_ℝ = ⟪M v, gt (M w)⟫_ℝ)
    (hS : ∀ a b, S a b = S b a) (hΓt : ∀ c u, Γt c u = Γt u c) (t0 : ∀ a b, A0 a b = A0 b a)
    (c0 : ∀ a v w, ⟪v, G1 a w⟫_ℝ = ⟪A0 a v, G w⟫_ℝ + ⟪v, G (A0 a w)⟫_ℝ)
    (ct : ∀ c u w, ⟪u, gt1 c w⟫_ℝ = ⟪Γt c u, gt w⟫_ℝ + ⟪u, gt (Γt c w)⟫_ℝ)
    (dGram : ∀ a y z, ⟪y, G1 a z⟫_ℝ = ⟪S a y, gt (M z)⟫_ℝ + ⟪M y, gt (S a z)⟫_ℝ
      + ⟪M y, gt1 (M a) (M z)⟫_ℝ) (a b : E) :
    S a b = M (A0 a b) - Γt (M a) (M b)
```

`T a = ∂_a G` in the frame direction `a`; `hK` is Koszul's formula; `hT` is the bound of the derivative of `G` along the rescaled directions `r F_i`. The result is `|A(W)| ≤ C2 Q²` with `C2 = 3√2`, a pure number. In `frame_transformation_law`, `M` is the Jacobian matrix of the isometry, `S` its second derivative, `Γt` the chart Christoffel array.

### 3.11 Change of variables with the parameter `m` (Tier 3, item 5)

```lean
theorem change_of_variables_fiber {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E] (μ : Measure E)
    [μ.IsAddHaarMeasure] [MeasurableSpace F] (η : Measure F) [SFinite η]
    {S : Set (E × F)} (hS : MeasurableSet S) {Q0 : Set F} (hQ0 : MeasurableSet Q0)
    {q0 : ℝ≥0∞} (hη : η Q0 ≤ q0) (hSQ : ∀ z ∈ S, z.2 ∈ Q0)
    {U : Set E} (hU : MeasurableSet U) (hSU : ∀ z ∈ S, z.1 ∈ U)
    {φ : E → E} {φ' : E → E →L[ℝ] E} (hφ : ∀ x ∈ U, HasFDerivWithinAt φ (φ' x) U x)
    (hinj : InjOn φ U) {c : ℝ} (hc : 0 < c) (hdet : ∀ x ∈ U, c ≤ |(φ' x).det|)
    (g : E → ℝ≥0∞) :
    ∫⁻ z in S, g (φ z.1) ∂(μ.prod η) ≤ q0 * (ENNReal.ofReal c⁻¹ * ∫⁻ y, g y ∂μ)
```

### 3.12 Lemma 3.2 for a geometric datum, and the combined corollary

```lean
theorem GeomDatum.valid (hp : p.Admissible) (hg : d.GeomValid) : d.toHolonomyDatum.Valid

theorem lemma_3_2_geom (p : Params) (hp : p.Admissible) (d : GeomDatum p) (hg : d.GeomValid) :
    ∃ Z : Set d.Ω, Z ⊆ d.Pg ∧ MeasurableSet Z ∧
      d.ν Z ≤ ENNReal.ofReal p.measBound ∧
      ∀ ω ∈ d.Pg \ Z, ∀ a b, |d.D ω a b| ≤ p.curvBound

theorem GeomDatum.D_eq_riemann (hg : d.GeomValid) {ω : d.Ω} (hω : ω ∈ d.Pg \ d.Nul)
    (A B : Fin 2) : d.D ω A B = DcompFrame (d.gF ω) p.r A B 0
-- DcompFrame g r A B x = r ^ 2 * ∑ a, g x (θ B) a * riemann g a 1 1 (θ A) x

theorem corollary_3_3_combined_geom {s : ℝ} {Bn : ℕ} {C0 q0 C2 C3 : ℝ} {Q : ℝ → ℝ}
    (hs : 1 < s) (hBn : 1 ≤ Bn) (hC0 : 1 ≤ C0) (hq0 : 0 ≤ q0) (hC2 : 0 ≤ C2)
    (hQ : SlowGrowth Q) :
    Tendsto (fun r =>
      (famParams s 3 Bn C0 q0 C2 C3 ((1 - 1 / s) / 4) ((1 - 1 / s) / 4) Q r).measBound)
      (𝓝[>] 0) (𝓝 0) ∧
    ∀ ε : ℝ, 0 < ε → ∀ᶠ r in 𝓝[>] (0:ℝ),
      ∀ d : GeomDatum
        (famParams s 3 Bn C0 q0 C2 C3 ((1 - 1 / s) / 4) ((1 - 1 / s) / 4) Q r), d.GeomValid →
      ∃ Z : Set d.Ω, Z ⊆ d.Pg ∧ MeasurableSet Z ∧
        d.ν Z ≤ ENNReal.ofReal
          (famParams s 3 Bn C0 q0 C2 C3 ((1 - 1 / s) / 4) ((1 - 1 / s) / 4) Q r).measBound ∧
        ∀ ω ∈ d.Pg \ Z, ∀ i j, |d.D ω i j| ≤ ε * r ^ ((1 - 1 / s) / 4)
-- famParams … r = { s, n, Bn, C0, Q := Q r, r, q0, l := r ^ δ', R := r ^ (-1 / s - δ), C2, C3 }
-- SlowGrowth Q : Q ≥ 0 and Q r ≤ C_ε r^(-ε) on (0,1] for every ε > 0
```

`corollary_3_3_combined` is the same statement for `HolonomyDatum` and `Valid`. The threshold for `r` depends on `s, B, C0, q0, C2, C3, Q, ε`, not on the datum. `corollary_3_3` and `corollary_3_3_uniform` (unchanged) are statements about the two bound formulas only; they have no conclusion about `D`.

## 4. Assumed in Lean versus proved in Lean (current state)

### 4.1 Proved (was assumed in Tier 2)

| Former assumption | Now | By |
|---|---|---|
| `curv_ident`: `|D(X,X)| = |g(C_2 F1, X)|` | theorem | `holonomy_expansion`, `taylor_coeff_of_expands` |
| `polar`: `D` symmetric, polarization | theorem | `curvOp_skew`, `curvOp_bianchi`, `pair_symm` |
| `hol_closed`: `H((j+1) l) = M0⁻¹ P(4) M0` | theorem | `loop_conjugation` |
| `loop_ode.bdG` at every time | weakened to almost every time | review Section 4.2 |
| "`D` is a free number" | `D = DcompFrame gF r` | `D_eq_riemann` |
| `C2` is a free parameter | `C2 = 3√2` works (`koszul_bound_C2`); not yet connected to `loop_ode` | Koszul.lean |

### 4.2 Assumed: the 24 fields of `ValidCore` (unchanged from Tier 2)

| Field | Meaning | Source |
|---|---|---|
| `meas_Pg`, `meas_stopped`, `meas_piece` | measurability of `P_g`, of the stopped integrand, of the pieces | Step 2 |
| `null_Nul` | the exceptional set of Step 3 is null | Step 3 |
| `Γn_nonneg`, `Γn_Ls` | `∫ |Γ~_c|^s ≤ B^s` | (H2) |
| `change_of_variables` | `∫_{piece} |Γ~_c(y_t)|^s dν ≤ q0 C0² B² r⁻¹ ∫ |Γ~_c|^s dy` | Step 3 |
| `G_symm`, `gt_symm`, `G_inv`, `gt_inv`, `gram`, `U_unit`, `lorentz` | linear algebra of the isometric embedding at the base point | (H1)–(H3) |
| `bound_C0`, `bound_B` | `|G|,|G⁻¹|,|U| ≤ C0`; `|g~|,|g~⁻¹|,|U_c| ≤ B` | (H1)–(H3) |
| `M_zero`, `M_cont`, `y_cont` | `M(0) = M0`; `M`, `y` (frozen at the stop) continuous on `[0,4]` | Step 2 |
| `loop_ode` | before the stop, on `[0,4]`: (3.5) and `y' = Mf` in integral form, `|A| ≤ N l C2 Q²`, `|f| ≤ √2 N l r`, `|Γ~_c(Mf)| ≤ |Γ~_c||Mf|` for almost every time | Step 5 |
| `transport` | if no stop: `P' = −Γ~_c(Mf) P`, `P(0) = 1` on `[0,4]` | Step 6 |
| `hol_zero` | `H(0) = Id` | Step 6 |
| `hol_smooth` | `H` is `C^N` in λ on `[0,(N−1) l]` | Step 7 |
| `hol_deriv` | `|∂_λ^N H| ≤ C3 Q^{2N}`; **one `C3` for all `r` is assumed, not proved** | Step 7 |

### 4.3 Assumed: the 21 further fields of `GeomValid`

| Field | Meaning | Kind |
|---|---|---|
| `D_def`, `curv_def` | `D(∂_θA, ∂_θB) = r² g(R(F1, ∂_θA) F1, ∂_θB)`, `R = curvOp A0 A1` | definition |
| `hol_def` | `H(λ)` = product of the four edge transports, `0 < λ ≤ (N−1) l` | definition |
| `transp0`–`transp3` | each `Pfr` solves the transport equation of the frame connection on its edge | definition (existence of solutions is not proved) |
| `conn` | the frame connection is continuous near the base point, `‖Γ(h) − A0 − A1 h‖ ≤ L‖h‖²` | smoothness (true for a `C²` connection; not derived from (H1)) |
| `torsion0`, `torsion1` | the connection and its derivative are symmetric | Levi-Civita |
| `compat0`, `compat1`, `G2_symm` | metric compatibility at the base point, its derivative, symmetry of `∂²G` | Levi-Civita |
| `G_def`, `A0_def`, `A1_def` | `G`, `A0`, `A1` are `gF`, `christoffel gF`, `∂ christoffel gF` at the base point | link to Geometry.lean |
| `Gce_cont`, `Aedge_cont` | continuity of the chart and frame coefficients along each edge | smoothness |
| `edge_M`, `edge_P` | (3.5) and the chart transport on each edge, with the continuous coefficients | loop equations, second form |
| `M_closed` | the frame matrix at the end of the loop equals the frame matrix at the start | the loop closes |

Notes:
1. `torsion0`, `torsion1`, `compat0`, `compat1` follow from `A0_def`, `A1_def`, and the Christoffel formula for a `C²` metric. Lean does not derive them. If they are false for the real metric, `polar` is not proved; a real Levi-Civita connection satisfies them.
2. `loop_ode`/`transport` (on `[0,4]`) and `edge_M`/`edge_P` (on each edge) state the same equations in two forms. Lean does not derive one form from the other. `edge_M` uses the frame connection `Acon` and the continuous array `Gce`; `loop_ode` uses free functions `A`, `Gc`.
3. `frame_transformation_law` proves the pointwise identity behind `edge_M`. The chain rule along the path is not formalized, so `edge_M` stays an assumption.

### 4.4 Hypotheses of VERIFY.md that are absent in Lean

(S0) (`5 N l ≤ ρ0`), `r ≤ 1`, `l ≤ 1`, and `Q ≥ C0` are not in `Params.Admissible`. The estimates do not use them. A construction of a datum needs them: (S0) keeps the loops in the domain; `r ≤ 1` and `Q ≥ C0` are used in the Koszul bound (`koszul_bound_C2` has `hQ : C0 ≤ Q`); `l ≤ 1`, (S0), (S1) are used for `hol_deriv`. In `corollary_3_3` the constant for (S0) is set to 0, so (S0) is not asserted there; `conditions_eventually` proves that (S0) holds for small `r`.

Index conventions: Geometry.lean `Dcomp` uses the coordinates `(v, u, θ1, θ2)` (`∂_v` has index 0). The datum uses the frame coordinates `(u, r v, θ1, θ2)`, in which the frame is the coordinate frame (`F1 = r⁻¹∂_v` has index 1) and the metric is the Gram matrix `G` of (H1). `DcompFrame` is `D` in the frame coordinates. Lean does not prove `Dcomp = DcompFrame` under the linear change of coordinates.

## 5. Deviations from VERIFY.md, with reasons

1. **Integral form of the ODEs.** All transport equations are integral equations with continuous solutions. Reason: the coefficient is only L¹ along the path in Steps 5 and 6.
2. **L¹ bound as a lower Lebesgue integral** in `holonomy_bound` and `no_stop`. No measurability of `Γ` along the path is assumed. `bdG` is required for almost every time.
3. **Step 6.** Absorption `m ≤ τ(1 + m)` in place of `e^τ − 1 ≤ 2τ`. Same bound.
4. **Step 1.** Explicit inverse `K(G,U)⁻¹ = G⁻¹ + 2UUᵀ` in place of the determinant. Smaller constants; the paper `C1` follows.
5. **Lorentzian hypothesis** as "`G ≥ 0` on the `G`-complement of `U`"; proved for `diag(−1,1,1,1)` in linear coordinates.
6. **Stopped processes.** `M`, `y` are frozen at the stop time.
7. **`N = n + 1`**, loop sizes `(j+1) l`, bounds with `N l`.
8. **Step 7, curvature.** The paper uses a frame with vanishing connection form at `x` and Stokes' theorem. Lean uses a second-order Dyson expansion of the four edge transports and the first-order Taylor expansion of the connection. The result `C_2 = −R(∂_v, rX)` is the same (the paper writes `±`).
9. **Step 7, frame coordinates.** Lean works in the coordinates `(u, r v, θ1, θ2)`, where the frame `F` is a coordinate frame. The rectangle has sides `λ r F1 = λ∂_v` and `λ r X`.
10. **Step 6, conjugation.** Lean proves `P(4) M0 = M0 H` edge by edge with the uniqueness theorem for linear ODEs (Mathlib `ODE_solution_unique`), with continuous coefficients. Reason: for a parameter point outside the null set the chart array along the loop is the smooth array for almost every time; `Gce` is this continuous array.
11. **Corollary 3.3.** Lean assumes `a ≥ 0` and `Q ≥ 0`.

## 6. Discrepancies found in the paper proof

No error was found. Findings:

1. Lemma 3.2 holds for `s = 1` also; `s > 1` is needed only for the rates.
2. `C1` is not sharp (`frame_comparison_sharp`).
3. Step 5 needs `C1 > 0`; (S2) in Corollary 3.3 needs `a ≥ −δ'`. The paper satisfies both.
4. `C2 = 3√2` is sufficient (`koszul_bound_C2`), given `‖∂_{rF_i} G‖` bounds from (H1), `r ≤ 1`, and `Q ≥ C0`. This confirms that `C2` is universal.
5. Step 7: the sign is definite. `C_2 = −R(∂_v, rX)` for the loop order `∂_v, rX, −∂_v, −rX` and the convention `R(a,b) = ∂_aΓ(b) − ∂_bΓ(a) + [Γ(a),Γ(b)]`.
6. Step 7 needs `H ∈ C³` near `λ = 0` to identify `C_2` with the Taylor coefficient; `N ≥ 3` gives this. Lean uses `C³`; the paper assumes `N ≥ 3`, so this is satisfied.
7. Review item (Section 4.2 of the review): an arbitrary Borel representative gives `|Γ~_c(Mf)| ≤ |Γ~_c||Mf|` only for almost every time. Lean now needs it only almost everywhere.
8. Measurability (Step 2) and the uniform constant `C3` (Step 7) are assumed, not checked.

## 7. Items of Tier 3 that are not closed, with reasons

1. **Item 2, connection to the datum.** The pointwise statements are proved (`koszul_bound_C2`, `loop_connection_bound`, `frame_transformation_law`). They are not connected to `loop_ode`, because that needs the chart map as a `C²` function, the chain rule for `M(t) = Dφ(x(t))` along each edge, and the derivative of the Gram identity. This is routine calculus, but it is long in Lean. Not done.
2. **Item 4, `|∂_λ^N H| ≤ C3 Q^{2N}`.** Not feasible with reasonable effort. It needs differentiability of order `N` of the solution of a linear ODE with respect to a parameter, with quantitative bounds. Mathlib (`Mathlib/Analysis/ODE`) has existence, uniqueness, Gronwall, and regularity in time, but no theorem on differentiable dependence on a parameter. The proof would be an induction on the order with a Gronwall estimate at each order (the argument of Step 7), for a general linear system; I estimate several hundred lines. So `hol_smooth`, `hol_deriv`, and the existence and `r`-independence of `C3` remain assumptions. The review ranks this field second in concern.
3. **Item 5, connection to the datum.** `change_of_variables_fiber`, `abs_det_le_opNorm_pow`, and `abs_det_jacobian_of_isometry` are proved. Connection to `change_of_variables` needs the parameter space as a concrete product `ℝ⁴ × ℝ³` with Lebesgue measure and the chart map as an injective differentiable map; the datum has an abstract `Ω`. Not done.
4. **Item 6, measurability and the almost-everywhere equality.** Not feasible in the abstract setting: the statements are about the Borel structure of the stop time on the concrete parameter space and about a weak derivative on the manifold `M~`. The datum has no object for `M~`, the charts, or the weak Christoffel array as a function on a chart. A formalization needs first a Lean definition of a continuous metric with `W^{1,s}_loc` components on a manifold; Mathlib has no such definition.

## 8. Consistency checks

`flatDatum_valid` and `flatGeom_valid` (Example.lean): flat Minkowski space satisfies `Valid` and `GeomValid` for admissible parameters. These examples are trivial as geometry (zero connection, zero curvature). The reviewer constructed a `Valid` datum with flat metric data and `D ≠ 0`; this is not possible for `GeomValid`: for a zero connection, `conn` forces `A0 = 0` and `A1 = 0`, and then `D_def` gives `D = 0` (argument on paper, three lines). No Lean example has nonzero curvature.

## 9. Axiom audit

`KerrW1s/Audit.lean` prints the axioms of 50 theorems. Every line ends with `[propext, Classical.choice, Quot.sound]`. The list: `lintegral_rpow_le_of_prob`, `edge_integral_rpow_le`, `exceptional_set_bound`, `slice_bound_of_pushforward`, `change_of_variables_le`, `holonomy_bound`, `conj_sub_one_bound`, `no_stop`, `frame_comparison_sharp`, `frame_comparison`, `isLorentzian_orthogonal_nonneg`, `vandermonde_extract`, `taylor_coeff_bound`, `rate_identities`, `uniform_choice`, `compatible_iff`, `corollary_rate`, `conditions_eventually`, `lemma_3_2`, `corollary_3_3`, `corollary_3_3_uniform`, `exParams_admissible`, `flatDatum_valid`, `christoffel_symm`, `Dcomp_const`, `abs_det_jacobian_of_isometry`, `lemma_3_2_family`, `corollary_3_3_combined`, `dyson_second_order`, `edge_expansion`, `holonomy_expansion`, `taylor_coeff_of_expands`, `curvOp_skew`, `curvOp_bianchi`, `pair_symm`, `curvOp_eq_riemann`, `GeomDatum.Rm_pair`, `GeomDatum.D_eq_riemann`, `GeomDatum.valid`, `lemma_3_2_geom`, `flatGeom_valid`, `koszul_bound_C2`, `loop_connection_bound`, `lc_unique`, `frame_transformation_law`, `edge_conjugation`, `loop_conjugation`, `change_of_variables_fiber`, `abs_det_le_opNorm_pow`, `corollary_3_3_combined_geom`.

`grep -rnE "sorry|axiom|native_decide|admit" KerrW1s KerrW1s.lean` matches only the `#print axioms` lines and the title comment of Audit.lean.

## 10. Limits of this check

1. Lean checks the proofs, not the choice of the statements. The Tier 1–2 statements were reviewed by an independent agent (`STATEMENT_REVIEW.md`). The Tier 3 statements (Curvature.lean, Transport.lean, Koszul.lean, Geom.lean) were compared with VERIFY.md only by the agent that wrote them.
2. A wrong assumption in `ValidCore` or `GeomValid` (one that the real geometry does not satisfy) would not be detected by Lean.
3. The larger theorem (generic inextendibility) is not formalized, and it depends on unrefereed preprints.

## 11. Setup notes

1. The toolchain archive and the Mathlib cache were fetched with parallel connections. Mathlib and its eight dependencies are shallow clones at the revisions of Mathlib's manifest; `lake-manifest.json` was written to match. No Mathlib file was compiled from source.
2. Size: `.lake` is 7.8 GB, `~/.cache/mathlib` is 0.5 GB (compressed cache; it can be deleted, `lake exe cache get` downloads it again).

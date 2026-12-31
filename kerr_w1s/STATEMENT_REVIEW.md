# Review of the Lean statements against VERIFY.md Section 3 (2026-12-27)

Scope: the statements, not the proofs. I read the Lean files first and wrote the translations. Then I read VERIFY.md Section 3 and LEAN.md. I did not read the main paper (family 264). `lake build KerrW1s` succeeds; all 26 audited theorems use only `propext`, `Classical.choice`, `Quot.sound`. No project file was changed.

## 1. Result

1. No statement is vacuous. No wrong constant or exponent was found in (3.2) or (3.3).
2. Lean does not prove the paper Lemma 3.2. Lean proves: **if** a list of objects has the properties `Valid`, **then** (3.2) and (3.3) hold. No Lean theorem derives `Valid` from a metric.
3. The number `D` in Lean is a free variable. It is not the curvature of a metric in Lean. The probe in Section 5.1 confirms this.
4. `corollary_3_3` and `corollary_3_3_uniform` do not mention `D`, `Z`, or a datum. They are statements about two formulas in `r`. A short proof connects them to the lemma (Section 5.2), but it is not in the project.

### 1.1 Defects by severity

| No. | Severity | Defect |
|---|---|---|
| 1 | High (scope; LEAN.md states it) | The geometric half of the proof is in `Valid` as assumptions: `loop_ode`, `transport`, `hol_closed`, `hol_deriv`, `curv_ident`, `change_of_variables`, `polar`. |
| 2 | High (scope; LEAN.md states only that the definitions are not used) | `D`, `curv`, and `Hol` are free. `riemann` and `Dcomp` of Geometry.lean do not occur in `Valid` or in `lemma_3_2`. |
| 3 | Medium | The corollaries have no conclusion about `D`. The paper statement "`D = o(r^a)` off a set of measure → 0" is not a theorem in the project. |
| 4 | Medium | `C2` and `C3` are free parameters. The paper claims that `C2` is universal and `C3 = C3(N, C0)`. Lean does not prove that such constants exist. For one fixed `r`, every smooth `Hol` has some `C3`. The content is that one `C3` serves all `r`, and that is assumed. |
| 5 | Medium | `flatDatum_valid` is the only example in the project. It has zero curvature and zero connection. See Section 5.3. |
| 6 | Low | LEAN.md Section 6 (list of open items) omits some assumed fields: the base-point fields (`gram`, `lorentz`, `bound_C0`, `bound_B`, and others), `Γn_Ls`, `M_zero`, `M_cont`, `y_cont`, `hol_zero`. Section 3.8 of LEAN.md lists them. |
| 7 | Low | `loop_ode` requires `bdG` at every time `u`. An arbitrary Borel representative of the weak Christoffel array gives it only for almost every `u`. Section 4.2 gives two repairs. |
| 8 | Low | (S0), `r ≤ 1`, `l ≤ 1`, and `Q ≥ C0` are absent from `Admissible`. A person who constructs a datum needs them. For the corollary they hold for small `r` (`Q ≥ C0` is a separate choice of `Q`). |
| 9 | Low | Index conventions differ. `∂_v` has coordinate index 0 in Geometry.lean, but `F1 = r⁻¹∂_v` has frame index 1 in Assembly.lean. Both agree with VERIFY.md. A future connection of the two files must convert the index. |

## 2. Translations and verdicts

Notation: in the tables, `‖x‖` is the absolute value or the norm of `x`. `N = n+1`, `B = Bn` (a natural number), `K = 2 C1 + 1`, `ω = 1 − 1/s`.

### 2.1 `lemma_3_2`

Translation. Let `s ≥ 1`, `N ≥ 3`, `C0 ≥ 1`, `B ≥ 1`, `r, l, R > 0`, `q0, C2 ≥ 0`, and
`4 C2 K N l Q² ≤ 1/2`, `4√2 K² N l r R ≤ 1/2`, `4√2 K N l r < 1/(2B)`. Let `d` be a datum with `Valid`. Then a measurable `Z ⊆ P_g` exists with `ν(Z) ≤ 12 (N−1) q0 C0² B^{3+s} r⁻¹ R^{−s}`. For every `ω ∈ P_g \ Z` and all `a, b ∈ {1,2}`:
`|D(ω)_{ab}| ≤ (3/2)√2 C0 v_N (8√2 C1² K N r R / l + C3 N^N Q^{2N} l^{N−2})`.

Deciding lines:
```lean
theorem lemma_3_2 (p : Params) (hp : p.Admissible) (d : HolonomyDatum p) (hd : d.Valid) :
    ∃ Z : Set d.Ω, Z ⊆ d.Pg ∧ MeasurableSet Z ∧ d.ν Z ≤ ENNReal.ofReal p.measBound ∧
      ∀ ω ∈ d.Pg \ Z, ∀ a b, |d.D ω a b| ≤ p.curvBound
```

Checks:
1. (3.2): equal to the paper, factor by factor. `measBound ≥ 0`, so `ENNReal.ofReal` does not truncate. The bound is finite.
2. (3.3): equal to the paper, factor by factor. `p.N - 2` is subtraction of natural numbers, and `N ≥ 3`, so it is exact. `l > 0`, so there is no division by zero. The branch `else 0` of `vN` does not occur, because `n ≥ 2`.
3. `R ^ (-s)` and `B ^ (3+s)` have positive bases.
4. `Z` can be all of `P_g` if the right side of (3.2) is at least `ν(P_g)`. The paper has the same property. It is excluded only by the rates.
5. The order of quantifiers is correct. The bounds depend on `p` only, not on `d`. This gives the uniformity of Remark 3.5.4.
6. Lean allows `s = 1`. This is stronger than the paper.

Verdict as an abstract implication: **FAITHFUL**. Verdict as the paper Lemma 3.2: **STRONGER HYPOTHESES** (`Valid` in place of (H1)–(H3)).

### 2.2 `corollary_3_3`

Translation. Fix `s > 1`, `N ≥ 3`, `B ≥ 1`, `C0 ≥ 1`, `q0, C2 ≥ 0`, real `C3`, `a ≥ 0`, `δ, δ' > 0`, `δ + δ' < ω − a`, `(N−2)δ' > a`. Let `Q ≥ 0` with `Q(r) ≤ C_ε r^{−ε}` on `(0,1]` for every `ε > 0`. Put `l = r^{δ'}`, `R = r^{−1/s−δ}`. As `r → 0+`: the conditions of the lemma hold for all small `r`; the right side of (3.2) tends to 0; the right side of (3.3) divided by `r^a` tends to 0.

Checks: `-1 / s - δ` is `(−1/s) − δ`. All constants are chosen before `r`. `SlowGrowth` permits powers of `log(1/r)`; it is not a trivial class. The paper also gives the rate `ν(Z) ≤ C r^{sδ}`; the corollary gives only the limit 0 (`rate_identities` contains the rate).

Verdict: **WEAKER** than the paper corollary, because `D`, `Z`, and the datum are absent. The arithmetic is faithful.

### 2.3 `corollary_3_3_uniform`

Translation: Section 2.2 with `a = δ = δ' = ω/4` and `N = 4` (`famParams s 3 …`), for every `s > 1`. The measure formula tends to 0 and the curvature formula is `o(r^{ω/4})`.

Verdict: **WEAKER**, for the same reason. Section 5.2 shows that the missing step is short. The combined statement is uniform over all valid data at scale `r`, as the paper needs. The threshold for `r` depends on `s, B, C0, q0, C2, C3`, the function `Q`, and the chosen `ε`, and not on the datum. If two data are compared (Theorem 7.4), both must satisfy the bounds with the same `B, C0, q0, C2, C3, Q`.

### 2.4 The other theorems

| Theorem | Translation | Verdict and reason |
|---|---|---|
| `edge_integral_rpow_le` | `ν` s-finite, `f(ω,σ) ∈ [0,∞]` jointly measurable, `s ≥ 1`. If `∫ f(·,σ)^s dν ≤ A` for each `σ ∈ [0,1]`, then `∫ (∫_0^1 f dσ)^s dν ≤ A`. | FAITHFUL to the Jensen and Tonelli part of (3.4). Trivial only if `A = ∞`; the lemma uses a finite `A`. |
| `exceptional_set_bound` | Same hypotheses for finitely many `f_e`, and `0 < R < ∞`. Then `ν{ω : some ∫_0^1 f_e > R} ≤ (number of e) · A / R^s`. | FAITHFUL to Step 4. `hR0`, `hRtop` exclude the division conventions of `[0,∞]`. |
| `change_of_variables_le` | `φ` injective and differentiable on a measurable `S`, `‖det φ'‖ ≥ c > 0`. Then `∫_S g∘φ ≤ c⁻¹ ∫ g` for each `g ≥ 0`. | FAITHFUL to Step 3 for one fixed `m`. **Not used by `lemma_3_2`.** The integration over `m` (factor `q0`) is not in Lean. |
| `holonomy_bound` | `∫_0^T ‖Γ‖ ≤ τ ≤ 1/2`, `P` continuous, `P(t) = 1 − ∫_0^t ΓP`. Then `‖P(t) − 1‖ ≤ 2τ`. | FAITHFUL to Step 6. Lean sets a non-integrable integral to 0; then `P(t) = 1` and the bound is still true. In the application the integrand is bounded and piecewise smooth. |
| `no_stop` | `M, y` continuous on `[0,T]`, `‖M(0)‖ ≤ C1`, `K = 2C1+1`. At each `t` before which no stop occurred, the loop equations hold and `∫_0^t γ ≤ ρ`. If `TKα + K²φρ ≤ 1` and `TKφ < d`, no stop occurs on `[0,T]`, `‖M − M(0)‖ ≤ 1`, `‖M‖ < K`, `‖y − y(0)‖ ≤ TKφ < d`. | FAITHFUL to Step 5. The hypothesis is required only before the stop, so it does not assume the conclusion. |
| `frame_comparison` | `G, g~` symmetric and invertible, `G = Mᵀg~M`, `g(U,U) = −1`, `G ≥ 0` on the `G`-complement of `U`, norms `≤ C0` and `≤ B`. Then `‖M‖ ≤ C1` and `M` has a two-sided inverse with norm `≤ C1`. | FAITHFUL to Step 1, with the paper `C1`. `isLorentzian_orthogonal_nonneg` supplies the sign condition. |
| `vandermonde_extract` | If `h_j = Σ_i (jl)^i C_i + rem_j` for `0 ≤ j < N`, `‖h_j‖ ≤ m`, `‖rem_j‖ ≤ ρ`, `l > 0`, then `‖C_k‖ ≤ v_{N,k} l^{−k}(m + ρ)`. | FAITHFUL to Step 7. `v_{N,k}` uses a true inverse (`vander_inv_mul`). |
| `taylor_coeff_bound` | `H` is `C^{n+1}` on `[0,nl]`, `‖H^{(n+1)}‖ ≤ D`, `‖H(jl) − c‖ ≤ m` at the nodes. For `1 ≤ k ≤ n`: `‖H^{(k)}(0)/k!‖ ≤ v_{N,k} l^{−k}(m + D(Nl)^N)`. | FAITHFUL. Derivatives at the end points are one-sided; the interval is not degenerate where the lemma uses it (`n ≥ 2`). |
| `compatible_iff` | For `s > 0`: a positive `R(r)` with `r⁻¹R^{−s} → 0` and `rR → 0` exists if and only if `s > 1`. | FAITHFUL to Remark 3.5.1. It does not say that the lemma is false for `s ≤ 1`. |
| `corollary_rate` | `(c1 r R/l + c2 Q^{2N} l^{N−2})/r^a → 0` for arbitrary constants `c1, c2`. | FAITHFUL (arithmetic only). |
| `conditions_eventually` | (S0)–(S3) hold for all small `r` with arbitrary fixed constants, and `r⁻¹R^{−s} → 0`. | FAITHFUL (arithmetic only). `corollary_3_3` uses it with constant 0 for (S0), so (S0) is lost there. |

## 3. `HolonomyDatum`: translation

A datum contains: a measurable space `Ω` with an s-finite measure `ν`; sets `Pg`, `Nul`; a measure `μ` on `ℝ⁴`; a function `chart : Ω → {1..B}`; functions `Γn_c : ℝ⁴ → ℝ`; matrices `G, Ginv, gt, gtinv, M0` and a vector `U` at each `ω`; for each `ω`, each field `X` (3 values), and each size `j` (`n` values) the functions `M, A, Gc, P, y, f` of `t ∈ ℝ`; matrices `Hol(ω,X,λ)`; numbers `curv(ω,X)` and `D(ω,a,b)`.

All of these are free. Lean does not say that `ν` or `μ` is Lebesgue measure, that a loop is a rectangle, that `gt` is the metric that produces `Γn`, or that `Hol(λ)` is a holonomy for `λ` that is not a node. The free choice makes the theorem more general. It also means that the application must supply each identification.

## 4. `Valid`, field by field

"Geometry" means: a smooth Lorentzian metric on the box with the extension of (H2). My answers in that column are arguments on paper, not Lean proofs.

| Field | What it assumes | Can geometry supply it? | Does it hide part of the conclusion? |
|---|---|---|---|
| `meas_Pg` | `P_g` is measurable | Yes. Finite union of Borel conditions. | No |
| `meas_stopped` | `(ω,t) ↦ 1{good, before stop}·Γn(y(t))` is jointly measurable on `Ω × ℝ` | Yes, with a Borel `Γn`, the least admissible chart, and paths frozen after the stop and constant outside `[0,4]`. The path must be frozen; an undefined path does not fit. | No |
| `meas_piece` | The set of good `ω` with chart `c` before the stop at `t` is measurable | Yes. `Pre` is a condition on a supremum over rational times of continuous functions. | No |
| `null_Nul` | `ν(Nul) = 0` | Yes (Fubini). With a good representative, `Nul = ∅` is possible. | No |
| `Γn_nonneg`, `Γn_Ls` | `Γn ≥ 0`, `∫ Γn_c^s dμ ≤ B^s` | Yes. This is (H2), with `Γn_c = 0` outside `V_c`. | No |
| `change_of_variables` | For each `t`: `∫_{piece} Γn_c(y_t)^s dν ≤ q0 C0² B² r⁻¹ ∫ Γn_c^s dμ` | Yes. Before the stop, `y_t` is the true position; for fixed `m` the map is injective; (3.1) and `‖det g~‖^{1/2} ≤ B²` give the factor. | Partly. This is the main step of (3.2), including the factor `r⁻¹`. It says nothing about `D`. |
| `G_symm`, `gt_symm`, `G_inv`, `gt_inv`, `gram`, `U_unit`, `lorentz` | Linear algebra of an isometric embedding at one point | Yes. Definitions and (H1)–(H3). | No |
| `bound_C0`, `bound_B` | `‖G‖, ‖G⁻¹‖, ‖U‖ ≤ C0`; `‖g~‖, ‖g~⁻¹‖, ‖U_c‖ ≤ B` | Yes. (H1)–(H3) and the definition of `P_g`. | No |
| `M_zero` | `M(0) = M0` | Yes | No |
| `M_cont`, `y_cont` | `M, y` continuous on all of `[0,4]` | Yes, for the frozen path. The path cannot leave `U_c` before the stop (Step 2). | No. The field does not say that no stop occurs. |
| `loop_ode` | Before the stop: `M' = MA − Γ(Mf)M`, `y' = Mf` (integral form), `‖A‖ ≤ N l C2 Q²`, `‖f‖ ≤ √2 N l r`, `‖Gc‖ ≤ Γn·‖Mf‖` | Yes, see Section 4.2. | Partly. The bound on `A` is the Koszul estimate, in which the factor `r⁻¹` is cancelled. It is assumed. |
| `transport` | If no stop occurs: `P' = −Γ(Mf)P`, `P(0) = 1` | Yes. Smooth linear ODE. | No |
| `hol_closed` | At the nodes: `H((j+1)l) = M0⁻¹ P(4) M0` | Yes. The loop closes. | No |
| `hol_zero` | `H(0) = 1` | Yes | No |
| `hol_smooth` | `H` is `C^N` on `[0,(N−1)l]` | Yes. Smooth dependence on `λ`; needs (S0). | No |
| `hol_deriv` | `‖∂_λ^N H‖ ≤ C3 Q^{2N}` on the interval | Yes, if the induction in Step 7 is correct. It needs (S0), (S1), `l ≤ 1`, `Q ≥ C0`, and one `C3` for all `r`. | Partly. It becomes the second term of (3.3). It bounds the derivative of order `N ≥ 3`, not the second derivative, so it does not bound the curvature. |
| `curv_ident` | `‖curv(X)‖ = ‖g(C_2 F1, X)‖` with `C_2 = H''(0)/2` | Yes. `C_2 = ±R(∂_v, rX)`, and `F1 = r⁻¹∂_v` cancels `r`. | It is the only link between `D` and the holonomy. It is an identity, not a bound. |
| `polar` | `D11 = curv1`, `D22 = curv2`, `D` symmetric, `curv3 = D11 + 2D12 + D22` | Yes. Pair symmetry of `R`. | No |

### 4.1 Fields of most concern

1. `curv_ident`: without it, `D` has no relation to the loops. If it is wrong for the real metric, the Lean result says nothing about curvature.
2. `hol_deriv`: one constant `C3` for all `r`. The corollary has no value without this uniformity.
3. `loop_ode`: contains the Koszul bound with the cancelled `r⁻¹`.
4. `change_of_variables`: contains the factor `r⁻¹` that decides the threshold `s > 1`.

No single field bounds `D`, and no field bounds the size of `H − 1`. Lean derives the smallness of `H − 1` at the nodes.

### 4.2 The pointwise bound `bdG`

VERIFY.md fixes an arbitrary Borel representative of the weak Christoffel array. Lean needs `|Gc(u)| ≤ Γn(y(u))·|M f|` for every `u` before the stop. With an arbitrary representative this can fail on a null set of `u`. Repair 1: use the smooth array on the open image `ψ_c(ι(E') ∩ U_c)`. Repair 2: set `Gc(u) = 0` on the null set of `u`; the integral equations do not change. So the field can be satisfied, but the construction must do one of the two.

## 5. Probes (scratch Lean, compiled, standard axioms only, then deleted)

### 5.1 `Valid` permits `D ≠ 0`, and `D` is not tied to the metric

I proved: parameters `p` with `Admissible` and a datum with `Valid`, `ν(P_g) ≠ 0`, and `D ω 0 0 ≠ 0` exist. The construction changes `flatDatum`: `C3 = 6‖E‖`, `Hol(λ) = 1 + λ(λ−l)(λ−2l)·E` with `E F1 = e_2`, `curv = (−3l, 0, −3l)`, `D11 = −3l`. All other objects are the flat objects: Minkowski matrix, zero connection, constant loops.

Two consequences:
1. `Valid` does not force zero curvature. The lemma is not limited to data with `D = 0`.
2. A datum with flat metric data can have `D ≠ 0`. So `Valid` does not make `D` the curvature of the metric in the datum. `Hol` is tied to the loops only at the nodes.

### 5.2 The lemma and the corollary combine

I proved this from `lemma_3_2` and `corollary_3_3_uniform`, with `p r = famParams s 3 Bn C0 q0 C2 C3 ((1-1/s)/4) ((1-1/s)/4) Q r`:
```lean
Tendsto (fun r => (p r).measBound) (𝓝[>] 0) (𝓝 0) ∧
∀ ε : ℝ, 0 < ε → ∀ᶠ r in 𝓝[>] (0:ℝ), ∀ d : HolonomyDatum (p r), d.Valid →
  ∃ Z ⊆ d.Pg, MeasurableSet Z ∧ d.ν Z ≤ ENNReal.ofReal (p r).measBound ∧
    ∀ ω ∈ d.Pg \ Z, ∀ i j, |d.D ω i j| ≤ ε * r ^ ((1-1/s)/4)
```
Proof: `filter_upwards` with the first and third parts of the corollary and `self_mem_nhdsWithin`; then `lemma_3_2`; then `div_lt_iff₀`. State it for a general `p : ℝ → Params` first; the direct form exceeded the elaboration limit. Recommendation: add this theorem to Corollary.lean. It removes defect 3.

### 5.3 How serious is the single flat example?

Moderate. The flat example and the probe exclude a contradiction in the hypotheses and exclude that `D = 0` is forced. Neither has a nonzero connection, moving loops, or a real curved metric. No Lean example shows that a curved spacetime satisfies `Valid`. Section 4 argues on paper that each field can be supplied, and I found no field that a real metric must violate. A Lean example with a curved metric would be stronger evidence, but it needs most of the missing geometry.

## 6. Comparison with LEAN.md

LEAN.md is accurate on the main limit: Sections 1.6, 6, and 7 say that the geometry is not formalized and that the flat example is trivial. Corrections that I recommend:
1. Say that `corollary_3_3` has no conclusion about `D` (Sections 1.2 and 3.9).
2. Say that the existence and the `r`-independence of `C2` and `C3` are assumed.
3. Complete the list in Section 6 with the fields of defect 6.
4. Do not write "Lemma 3.2 is verified in Lean" without the words "for an abstract datum".

## 7. What Lean has verified, in plain language

The argument has two halves. The first half is geometry: it takes a curved spacetime, sends small closed loops through it, and says how measurements along these loops relate to the curvature. The second half is estimation: it takes these relations and calculates that the curvature must be small except on a small set of points. Lean has verified the second half completely, with every constant. Lean has not verified the first half. The first half enters as a list of 27 assumptions, and Lean accepts them without proof. In Lean, the "curvature" is only a number that satisfies these assumptions; Lean does not know that it comes from a spacetime. I compared the assumptions with the written proof and found none that a real spacetime must violate, but that is a judgment by a reader, not a computer proof. Lean has also verified that the formulas for the bounds tend to zero at the claimed rates for every s > 1. Lean has not verified the larger theorem about black holes, which also depends on a long paper without peer review. A correct short claim is: "Lean verified the estimates of the lemma, under stated geometric assumptions." The claim "Lean verified the lemma" or "Lean verified the theorem" is not correct.

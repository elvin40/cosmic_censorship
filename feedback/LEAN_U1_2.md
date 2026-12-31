# Lean: polarized U(1)-symmetric vacuum data near every nonflat Kasner solution; Lemma U (2026-12-31)

One author (AI). No second reader. Continues LEAN_U1.md; uses the repairs of REVIEW_LEAN_U1.md.

**Link to WCC/SCC.** Strong cosmic censorship asserts that maximal developments of generic vacuum data cannot be extended in a weak class. This run concerns vacuum data on T³ with one symmetry (polarized U(1)), near a Kasner solution, for extensions with continuous metric, in the direction of the singularity only. The theorem now covers every nonflat vacuum Kasner background, conditional only on the quoted estimates of [FRS]. The hypothesis on coordinates (`KasnerUpToCoord`) is removed. It gives no statement on data without symmetry, on t → ∞, or on weak censorship.

[FRS] = Fournodavlos, Rodnianski, Speck, arXiv:2012.05888v2. I read the TeX source of v2 again. The numbers are those of REVIEW_LEAN_U1.md. A = Cα̊.

## 1. Result

```lean
theorem Flrw.Gen.no_big_bang_point_U1_all (X : FRSBounds₂ Λ p q σ A N e ω k) (hA : ∀ I, 3600 * A ≤ |p I| ∧ 3600 * A ≤ 1 - p I)
    (hΛ : ∀ j, 0 < Λ j) {I : Set ℝ} (hI1 : I ⊆ Ioc 0 1) {c : ℝ} (hc : 0 < c) (hI : Ioc 0 c ⊆ I)
    (E : TorusChart Λ I (frsMet N ω)) {q₀ : V 3} (hq : q₀ ∈ E.U) (hqW : q₀ ∉ E.W) :
    ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q₀, z ∈ E.W ∧ (E.φ z).1 < ε

theorem Flrw.Gen.no_big_bang_point_U1_all' (h1 : ∑ I, p I = 1) (h2 : ∑ I, p I ^ 2 = 1) (h3 : ∀ I, p I < 1) :
    ∃ A₀ > 0, ∀ {Λ q σ A N e ω k}, FRSBounds₂ Λ p q σ A N e ω k → A ≤ A₀ → …   -- same conclusion

theorem Flrw.Gen.FRSBounds₂.kasnerUpToCoord (X : FRSBounds₂ Λ p q σ A N e ω k)     -- Lemma U
    (hA : ∀ I, 3600 * A ≤ |p I| ∧ 3600 * A ≤ 1 - p I) (h : 0 ≤ p 2) (x₀ : Fin 3 → ℝ) : KasnerUpToCoord (frsMet N ω) x₀
```
`#print axioms` for these three, for `no_big_bang_point_U1_neg`, and for `frsBounds₂_kasner`: `[propext, Classical.choice, Quot.sound]`. No `sorry`, no new axiom, no `native_decide`. No step is left as a named hypothesis.

**In words.** *Let q̃ be the exponents of a nonflat vacuum Kasner solution. Let (g̊,k̊) be vacuum data on T³, tr k̊ = −1, independent of x³, with g̊₁₃ = g̊₂₃ = k̊₁₃ = k̊₂₃ = 0, sufficiently close in H^{N+1}×H^N (N large, depending on q̃) to the data of the Kasner solution. Then in each extension with continuous Lorentzian metric of the solution on (0,1]×T³, no point outside is a limit of points with t → 0.*

| input | status |
|---|---|
| [FRS] Theorem 6.6 with N₀ = 2, Lemmas 2.3, 2.4, (2.5), (2.23b) | published; hypothesis in Lean (`FRSBounds₂`) |
| 3600 A ≤ min(\|q̃_I\|, 1−q̃_I) | follows from "α̊ sufficiently small": C does not depend on α̊. The right-hand side is positive for each nonflat vacuum solution (`exp_ne_zero`) |
| chart of an extension → `TorusChart` | definition; checked in REVIEW_LEAN_U1.md, Section 3 |
| all other steps | proved in Lean |

The set of data is relatively open in the class of CMC vacuum data of the stated coordinate form. It is not open in all vacuum data. Permitted short form (REVIEW_LEAN_U1.md 6.1): "machine-checked, conditional on the published stability theorem of Fournodavlos, Rodnianski, and Speck".

## 2. The added fields

### 2.1 Quotations (TeX source of v2)
- Theorem 6.1, assumptions: "N₀ ≥ 1 is a fixed positive integer (we are free to choose N₀)." "N is sufficiently large in a manner that depends on N₀, A, D, q, and σ." "α̊ is sufficiently small in a manner that depends on N, N₀, A, D, q, and σ." Here A is the exponent of the time weight of the source, not the A of this report.
- Theorem 6.6: "Assume that the parameters N, N₀, A, q, σ, α̊ satisfy the assumptions of Theorem 6.1 … Then the conclusions stated in Theorem 6.1 hold".
- (6.3a), the terms used here, for t ∈ (0,1]: "Σ_{I,i} t^q‖ω_i^I − ω̃_i^I‖_{W^{N₀,∞}(Σ_t)} + … + Σ_{I,J} t‖k_IJ − k̃_IJ‖_{W^{N₀+1,∞}(Σ_t)} + … + t^{−σ}‖n−1‖_{W^{N₀+1,∞}(Σ_t)} + … ≤ Cα̊".
- (6.3b), the terms used here: "Σ t^{A+q}‖ω_i^I − ω̃_i^I‖_{Ḣ^N(Σ_t)} + … + Σ t^{A+1}‖k_IJ‖_{Ḣ^N(Σ_t)} + … + t^A‖n‖_{Ḣ^N(Σ_t)} + … ≤ Cα̊".
- Norm: "‖v‖_{W^{M,∞}(Σ_t)} := Σ_{|ι|≤M}‖∂^ι v‖_{L^∞(Σ_t)}", "where ι is a spatial multi-index, ∂^ι is the corresponding operator involving repeated differentiation with respect to the transported spatial coordinate vectorfields {∂_i}".
- Background (Section 2): ω̃_i^I = t^{q̃_I}δ_i^I, k̃_IJ = −(q̃_I/t)δ_IJ, ñ = 1. They do not depend on x.

### 2.2 Comparison table
`pd j f` is ∂_j f. All fields hold for t ∈ (0,1] and all x.

| field | content | derivation from the source | verdict |
|---|---|---|---|
| `reg_ω` | ω_i^I(t,·) ∈ C² | (6.3a), (6.3b): finite H^N norm; H^N(T³) ⊂ C² for N ≥ 4, and N is large | implied |
| `reg_k` | k_IJ(t,·) ∈ C² | the same | implied |
| `reg_N` | n(t,·) ∈ C² | the same | implied |
| `ω_bd1` | t^q\|∂_jω_i^I\| ≤ A | (6.3a), second term, \|ι\| = 1, N₀ ≥ 1; ∂_jω̃ = 0 | implied |
| `ω_bd2` | t^q\|∂_l∂_jω_i^I\| ≤ A | (6.3a), second term, \|ι\| = 2, **N₀ ≥ 2** | implied for N₀ = 2 |
| `k_bd1` | t\|∂_jk_IJ\| ≤ A | (6.3a), fourth term, \|ι\| = 1; ∂_jk̃ = 0 | implied |
| `k_bd2` | t\|∂_l∂_jk_IJ\| ≤ A | (6.3a), fourth term, \|ι\| = 2 ≤ N₀+1 | implied |
| `N_bd1` | t^{−σ}\|∂_jn\| ≤ A | (6.3a), term of the lapse, \|ι\| = 1 | implied |
| `N_bd2` | t^{−σ}\|∂_l∂_jn\| ≤ A | (6.3a), term of the lapse, \|ι\| = 2 ≤ N₀+1 | implied |

- The left side of (6.3a) is a sum of nonnegative terms, so each term is ≤ Cα̊ = A. For C² functions the essential supremum is the supremum, and the weak derivatives are the derivatives.
- N₀ = 2 enters through `ω_bd2` only. `ω_bd1` and `ω_bd2` are used at t = 1 only. There ω depends on the data only.
- No field states regularity in t beyond (2.23b), which is the older field `ev`. So no statement on ∂_t∂_xω is assumed.
- *Not used:* e with derivatives, γ, e_In, the limits (6.4a), the curvature (6.8), the field equations.
- *The hypotheses can be satisfied*: `frsBounds₂_kasner`, the exact Kasner solutions with A = 0. Lean has no example with A > 0. The solutions of [FRS] are the examples.

## 3. The Lean proof and its changes relative to the paper proof of Lemma U
Notation: a is the direction of the negative exponent, b the other direction in the plane (x¹,x²). ε is a margin: 150 ε ≤ min(|q̃_a|, 1−q̃_I), 24 A ≤ ε.

| step of Lemma U | Lean | change |
|---|---|---|
| set-up, −tnk = diag(q̃)+E | `dev`: \|E\| ≤ 3A; `dev_Bd1` | none |
| repair (a), negative exponent q̃₂ | statements with a general pair (a,b) | no exchange of indices needed |
| repair (b), smallness | explicit: 3600 A ≤ min(\|q̃_I\|, 1−q̃_I) | the constants are explicit |
| 1. Riccati equation for p = ω²₁/ω¹₁ | `ode_lower`: (ω^a_a)² − (ω^b_a)² grows at least like t^{2(q̃_a+ε)}; `ode_upper`: energy estimate for the upper bound | no Riccati equation, no logarithms. Result: \|ω^a_a\| ≥ ½t^{q̃_a+ε} |
| 1, 2. derivatives ∂^β, repair (d) | class `Bd1`: Lipschitz bounds in x for a function **and for its difference quotients in direction a**, uniform in the increment. Differences of solutions satisfy a system of the same form | derivatives in t and x are not exchanged. Only one difference quotient, in one direction, is needed |
| 2. m_t = ω^a_b/ω^a_a → m | `system_decay`: t∂_tm_t = E_ab d/(ω^a_a)², d = det; \|m_t−m\| ≤ Ct^{q̃_b−q̃_a−22ε} | the bounds are for the columns ω_b − mω_a = O(t^{q̃_b−24ε}) |
| 3. differentiability of m | `exists_deriv`: the difference quotients of m are Lipschitz, uniformly. Rademacher's theorem gives points of differentiability near each point, so m is differentiable in x^a and ∂_am is Lipschitz | new route. The paper proof uses convergence in C^{N₀} |
| 3. y¹ constant on the integral curves of ∂₂−m∂₁, repair (c) | `exists_flow`: X(r,y) solves ∂_rX = −m, X(x₀^b,y) = y. The function (X(r,y′)−X(r,y))·exp∫∂_am − (y′−y) is O(\|y′−y\|²), so ∂_yX = g = exp(−∫∂_am) | the C¹ dependence on the initial value, missing in Mathlib, is proved for a scalar equation. y¹ has the prescribed values on x^b = x₀^b |
| 3. coordinates | `KasnerUpToCoord.of_localDiffeo`: Ψ(t,x) = (t, x^a → X(x^b,x^a)), Φ = Ψ^{−1} by the inverse function theorem | the metric is the pullback by Ψ; the function y¹ is not written. g = 1/f of the paper. Φ is C¹; the paper has C². C¹ is sufficient for `KasnerUpToCoord` |
| 4. columns and inverse matrix | `coord_of_columns`, `dual_bound`: columns gω_a and ω_b − mω_a, Cramer's rule, lower bounds for d and ω³₃ | the bounds of e are not used |
| 5. `KasnerOn` | `kasnerOn_of_columns`, `cone_change` | with ε′ = 24ε: a_j = q̃_j+2ε′, e = ε′, κ = \|q̃_a\|−2ε′. The relative change of the cones is ≤ Ct^{−3ε′}Σ\|Δx_j\| |

`exists_neg_exp`: a nonflat Kasner solution has a negative exponent. So for q̃₃ ≥ 0 it is q̃₁ or q̃₂. If q̃₃ < 0 the older proof (`no_big_bang_point_U1_neg`, translation symmetry) is used. Repeated positive exponents are included: only q̃_b − q̃_a > 0 is used.

*Where the symmetry is used for q̃₃ > 0.* (1) ω³ is separate from ω¹, ω² (polarized form). (2) m does not depend on x³, so the line field is a line field in a plane.

## 4. Concurrent and prior work
No priority is claimed, and no new literature search was made in this run. From REVIEW_LEAN_U1.md 6.4:
- Gunara, arXiv:2607.14741v2, Lemma 3.11 ("Confinement of a short orbit"): the mechanism of the case q̃₃ < 0. His Theorem 1.1 does not contain the metrics (2.37).
- Li, hexagon:2612.05769, Theorem 10.3: no accumulation point of a past inextendible causal curve, under local hypotheses and distinct exponents. With [FRS] this gives a version of the statement for causal curves and distinct exponents, for both signs of q̃₃.
- Tanaka, hexagon:2612.08052, Theorem 1.6: Kasner-like collars with α₁ < 0, repeated positive exponents permitted; reported as verified in Lean 4.

I did not open these three texts in this run. The content here is the application to the solutions of [FRS] and its machine check.

## 5. Files, build, memory
`LEAN_NUM_THREADS=2`, `/usr/bin/time -l`. 1 GB = 10⁹ bytes.

| file | content | lines | largest resident size |
|---|---|---|---|
| `Flrw/U1Symbol.lean` | `Bd`, `Bd1`, `ode_upper`, `ode_lower` | 367 | 3.38 GB |
| `Flrw/U1Decay.lean` | `Bd1.ode`, limits, `system_decay` | 354 | 3.42 GB |
| `Flrw/U1Flow.lean` | `exists_deriv`, `exists_flow` | 232 | 3.31 GB |
| `Flrw/U1Columns.lean` | `kasnerOn_of_columns` | 240 | 3.36 GB |
| `Flrw/U1Coord.lean` | local diffeomorphisms, shear map | 149 | 3.29 GB |
| `Flrw/U1Adapted.lean` | `coord_of_columns` | 168 | 3.30 GB |
| `Flrw/U1All.lean` | `FRSBounds₂`, Lemma U, final theorems | 386 | 3.43 GB (3.54 GB in a failed attempt) |
| `lake build Flrw` | "Build completed successfully (18646 jobs)" | | 3.42 GB |
| `lake build Censorship.Flrw` | "Build completed successfully (18655 jobs)", 165 s | | 3.56 GB |
| `lake build Censorship` | "Build completed successfully (18976 jobs)"; "8303 project declarations; axioms used: [propext, Classical.choice, Quot.sound]" | | 3.74 GB |

**Memory limit.** All builds were below 4 GB. One extra test, `lake env lean` on a five-line file with `#print axioms`, had a largest resident size of 4.09 GB (3.81 GiB). This is above 4 GB in decimal units. I did not repeat it; the axioms are also printed by the build of `Censorship/Flrw.lean`.


No existing theorem was changed. `Flrw.lean`, `Censorship/Flrw.lean`, and `INDEX.md` 5.7.10 were extended. One comment in `U1Frame.lean` now points to the Lean proof of Lemma U. The downloaded source file was deleted. No git command was run.

## 6. Not covered
- The published theorem [FRS]. That `frsMet` solves the vacuum equations.
- The direction t → ∞. So "inextendible" without "at t = 0" is not proved.
- Data without symmetry; polarized data on sheared lattices (REVIEW_LEAN_U1.md, Section 5).
- A second reader for the table in 2.2.

**Implication:** the singularity half of strong censorship in the continuous class is machine-checked, conditional on one published theorem, for polarized U(1) vacuum data near each nonflat Kasner solution. **Verdict: good for this symmetry class; neutral for the conjecture without symmetry.**
